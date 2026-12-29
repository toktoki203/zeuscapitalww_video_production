"""Compile spoken takes into a frame-aligned motion plan and a stereo mix."""
import json,sys,subprocess,math
from pathlib import Path
import numpy as np
from scipy.io.wavfile import write
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000
def read(path,fx='anull',channels=1):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-af',fx,'-ar',str(SR),'-ac',str(channels),'-f','f32le','-']),'<f4').copy()
def stamp(t):
 ms=round(1000*t);return f'00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}'
def validate(d):
 # The current comparison draws five identical wins against one loss.
 for fx in d.get('actors',{}):
  if fx not in ('chart','risk','compare','end'):raise ValueError('No safe actor slot for '+fx)
 if any(scene[0]=='week' for scene in d['scenes']) and not (d.get('days') and set(d['days'])<=set(range(2,7))):raise ValueError('Weekdays')
 if not d['scenes'] or any(not title.strip() or not line.strip() for fx,title,line in d['scenes']):raise ValueError('Empty scene')
 kinds={s[0] for s in d['scenes']}
 if not kinds<=set('score week ledger calendar clock chart risk compare columns equity formula end'.split()):raise ValueError('Unknown scene')
 trades=d['trades']
 if kinds<={'ledger','week','end'} and ('end' not in kinds or d.get('actors',{}).get('end')):
  if not 1<=len(trades)<=10 or any(type(x)!=int or abs(x)>999 for x in trades):raise ValueError('Expected 1-10 integer results')
  return
 if len(trades)!=10 or set(trades)!={1,-5}:raise ValueError('Expected 10 trades, both +1 and -5')
 if len(d['months'])!=10 or d['months']!=sorted(set(d['months'])) or not set(d['months'])<=set(range(1,13)):raise ValueError('Months')
 a,b=d['hours']
 if not 0<=a<b<=23 or b-a>12:raise ValueError('Clock window')
 bars,loss=d['bars'],d['lossBars']
 if len(bars)!=5 or len(loss)!=9 or bars[:4]!=loss[:4]:raise ValueError('Shared entry')
 entry=bars[3][3]
 if bars[-1][3]!=entry+1 or loss[-1][2]!=entry-5:raise ValueError('P&L mismatch')
 for o,h,l,c in bars+loss:
  if not entry-5<=l<=min(o,c)<=max(o,c)<=h<=entry+3:raise ValueError('OHLC or range')
def build(src,out,music):
 d=json.loads(src.read_text(encoding="utf-8"));validate(d);takes=[];srt=[];time=0;scenes=[];events=[]
 for i,(fx,title,line) in enumerate(d['scenes']):
  v=read(out/f'{i}.mp3','atempo=1.14')
  ids=np.flatnonzero(abs(v)>.008)
  if not len(ids):raise ValueError('silent take '+str(i))
  v=v[max(0,ids[0]-1800):ids[-1]+3200]
  v*=min(.85/max(abs(v)),.14/np.sqrt(np.mean(v*v)))
  dur=len(v)/SR;length=math.ceil((dur+.22)*30)*1600
  takes.append(np.pad(v,(0,length-len(v))))
  words=line.split();rows=[];row=[];captions=[]
  def finish(end):
   nonlocal rows
   captions.append(dict(lines=rows,end=end))
   start=captions[-2]['end'] if len(captions)>1 else 0
   srt.append(f'{len(srt)+1}\n{stamp(time+start)} --> {stamp(time+end)}\n'+'\n'.join(' '.join(w['text'] for w in r) for r in rows)+'\n')
   rows=[]
  for j,w in enumerate(words):
   at=j*dur/len(words)
   if sum(len(a['text'])+1 for a in row)+len(w)>25:
    rows.append(row);row=[]
    if len(rows)==2:finish(at)
   row.append(dict(text=w,time=at))
  rows.append(row);finish(dur)
  end=time+length/SR
  cues={'week':[(.33,'tick'),(.75,'chime')],'ledger':[(0,'tick'),(.75,'hit')],'score':[(.04,'pop'),(.43,'hit')],'clock':[(.13,'sweep'),(.8,'tick')],'calendar':[(x*.075,'tick') for x in range(0,10,3)],'chart':[(.12,'tick'),(.68,'chime')],'risk':[(.27,'sweep'),(.68,'hit')],'compare':[(0,'hit'),(.29,'pop'),(.77,'tick')],'columns':[(0,'pop'),(.49,'hit')],'equity':[(.035,'sweep'),(.755,'hit')],'formula':[(0,'tick'),(.32,'tick')],'end':[(0,'chime')]}
  for offset,sound in cues[fx]:events.append([round((time+(end-time)*offset)*30),sound])
  scenes.append(dict(fx=fx,title=title,line=line,start=time,end=end,captions=captions));time=end
 d.update(scenes=scenes,duration=round(time*30)/30,events=events)
 (out/'plan.json').write_text(json.dumps(d,ensure_ascii=False,indent=2))
 (out/'captions.srt').write_text('\n'.join(srt))
 (out/'guide.md').write_text('\n\n'.join(f"**{s['start']:.2f}–{s['end']:.2f}s · {s['fx']}**  \n{s['line']}  \n"+' · '.join(f'{name} @ f{frame}' for frame,name in events if round(s['start']*30)<=frame<round(s['end']*30)) for s in scenes))
 voice=np.concatenate(takes);N=len(voice);sfx=np.zeros(N);rng=np.random.default_rng(72)
 for frame,kind in events:
  start=frame*1600;x=np.arange(min(N-start,SR//2))/SR
  freq={'tick':1100,'chime':660,'pop':360,'hit':132,'sweep':240}[kind]
  a=np.sin(2*np.pi*freq*x*(1-.68*x))*np.exp(-x*(6 if kind=='chime' else 23))
  if kind=='sweep':a=uniform_filter1d(rng.normal(size=len(x)),15)*np.sin(2*np.pi*x)**3
  sfx[start:start+len(x)]+=.12*a*np.minimum(1,x*500)
 bed=read(music,channels=2).reshape(-1,2)
 if len(bed)<N:raise ValueError('Music too short')
 bed=bed[:N]
 if np.max(abs(bed))<.0001:raise ValueError('Silent music')
 bed*=.045/max(.0001,np.sqrt(np.mean(bed**2)))
 duck=uniform_filter1d(maximum_filter1d(abs(voice),14400),9600)
 bed*=(np.clip(1-duck*2,.42,1)*np.clip((N-np.arange(N))/48000,0,1))[:,None]
 mix=bed+(voice+sfx)[:,None];mix*=.88/np.max(abs(mix))
 for label,w in [('voice',voice),('bgm',bed),('sfx',sfx),('mix',mix)]:write(out/(label+'.wav'),SR,(np.clip(w,-1,1)*32767).astype('int16'))
 print(d['duration'],len(events))
if __name__=='__main__':build(*map(Path,sys.argv[1:]))
