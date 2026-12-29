import argparse, json, math, unicodedata
from pathlib import Path

FX = {
 'print': ('Nến xuất hiện từ trái sang phải, giữ OHLC cuối.', 'tick nến đầu'),
 'zone': ('Quét dải ngang qua mức đang xét, nền 14%, giữ tới khi đổi ý.', 'draw'),
 'wick': ('Khoanh cực trị của râu nến vừa xuất hiện.', 'click'),
 'close': ('Chuyển vòng sáng về Close, kẻ ngang từ mép thân.', 'soft hit'),
 'gap': ('Sau khi đủ ba nến, mở dải từ High 1 tới Low 3.', 'chime'),
 'fold': ('Thu 12 nến về một nến giờ cùng OHLC tổng hợp.', 'whoosh'),
 'measure': ('Đo từ Close tới đầu râu, cập nhật chênh lệch.', 'tick'),
 'hold': ('Giữ hình chứng cứ, chỉ đổi câu kết và phụ đề.', 'im lặng')
}
def norm(s):
 return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('đ','d')) if not unicodedata.combining(c))
def candles(prices):
 return [[a,max(a,b)+.6,min(a,b)-.5,b] for a,b in zip(prices,prices[1:])]
def make(desc,seconds):
 s=norm(desc)
 if 'fvg' in s:
  if any(w in s for w in ('bearish','giam','stop','entry','take profit')): raise ValueError('Dùng skill để viết riêng nội dung FVG này')
  bars=[[99,103,98,102],[102,110,101,109],[109,112,107,111],[111,115,110,114],[114,116,112,113]]
  rows=[('Ba nến có gì lạ?', 'Hãy nhìn ba cây nến này. Bạn thấy khoảng trống ở đâu?', 'print',3),('Đỉnh nến một','Đỉnh nến một nằm ở mức một trăm linh ba.', 'zone',3),('Đáy nến ba','Đáy nến ba là một trăm linh bảy, cao hơn đỉnh nến một.', 'wick',3),('Bullish FVG','Khoảng giữa hai mức này gọi là vùng FVG tăng.', 'gap',3),('Chưa lấp vùng','Hai nến tiếp theo vẫn nằm phía trên vùng vừa đánh dấu.', 'print',5),('Đừng vội vào lệnh','Giá không nhất thiết quay lại ngay. Hãy xem thêm bối cảnh.', 'hold',5)]
  zone=[103,103]; side='low'
 elif 'm5' in s and 'h1' in s:
  bars=candles([110,108,104,100,101,103,102,104,105,104,106,107,108])
  rows=[('M5 tăng, H1 đỏ?', 'Cùng một giờ, vì sao nhiều nến xanh mà nến giờ lại đỏ?', 'print',12),('Một giờ liên tục','Đây là mười hai nến năm phút liên tiếp đã đóng.', 'zone',12),('Nhịp tăng cuối giờ','Cuối giờ giá hồi lên, nhưng vẫn dưới giá mở đầu giờ.', 'close',12),('12 M5 thành 1 H1','Gom lại, lấy giá mở đầu tiên và giá đóng cuối cùng.', 'fold',12),('Giữ cả hai râu','Đỉnh cao nhất và đáy thấp nhất tạo hai đầu râu nến giờ.', 'wick',12),('Màu nến chưa đủ','Muốn đọc xu hướng, hãy so sánh thêm các đỉnh và đáy.', 'hold',12)]
  zone=[110,110];side='both'
 else:
  resist=any(x in s for x in ('khang cu','pha dinh','breakout','vuot dinh')) and 'ho tro' not in s
  if not resist and not any(x in s for x in ('ho tro','thủng day','thung day')): raise ValueError('Chủ đề cần kịch bản riêng. Dùng $zeus-shorts và --plan.')
  bars=candles([110,108,105,102,100,103,106,108,105,103,101,104,106,103,102])
  bars.append([102,103,97,101.5])
  zone=[99,101];side='low'
  if resist:
   bars=[[210-o,210-l,210-h,210-c] for o,h,l,c in bars];zone=[109,111];side='high'
  z='kháng cự' if resist else 'hỗ trợ'
  rows=[('Phá đỉnh rồi sao?' if resist else 'Thủng đáy rồi sao?',f'Giá vừa xuyên vùng {z}. Vậy đã phá vùng chưa?', 'print',15),('Nhìn lại vùng cũ',f'Ở đây, giá từng phản ứng hai lần quanh vùng {z}.','zone',15),('Râu nến vượt vùng','Nhìn đầu râu nến cuối. Giá đã đi ra ngoài vùng.','wick',15),('Nến đóng ở đâu?', 'Nhưng nến lại đóng phía '+('dưới kháng cự.' if resist else 'trên hỗ trợ.'),'close',15),('Chưa đủ bằng chứng','Chỉ nhìn râu nến thì chưa thể kết luận giá đã phá vùng.','measure',15),('Quan sát tiếp','Cũng chưa thể khẳng định đảo chiều. Hãy theo dõi phản ứng tiếp theo.','hold',15)]
  if 'ho tro' in s and 'khang cu' in s:
   rows[0]=('Hỗ trợ và kháng cự','Vì sao giá cứ bật lên rồi lại quay đầu trong vùng này?', 'print',14)
   rows[1]=('Hỗ trợ','Ở vùng dưới, giá từng bật lên. Đây là hỗ trợ.', 'zone',14)
   rows[2]=('Kháng cự','Ở vùng trên, giá từng quay đầu. Đây là kháng cự.', 'zone',14)
   rows[3]=('Trở lại hỗ trợ','Lần này râu nến xuyên hỗ trợ, nhưng giá đóng lại phía trên.', 'close',15)
 if not 15<=seconds<=60: raise ValueError('15–60 giây')
 weights=[len(r[1].split()) for r in rows]; beats=[];t=0
 for i,(title,line,fx,n) in enumerate(rows):
  end=round(seconds*sum(weights[:i+1])/sum(weights),3)
  beats.append(dict(start=t,end=end,title=title,line=line,fx=fx,count=n,anchor=0 if fx=='print' else .18,zone=[107,109] if title=='Kháng cự' else zone,side=side))
  t=end
 return dict(description=desc,bars=bars,beats=beats)
def check(p):
 bars=p['bars']; prev=0; count=0; folded=False
 if not p['beats']: raise ValueError('Thiếu cảnh')
 for o,h,l,c in bars:
  if not all(map(math.isfinite,[o,h,l,c])) or not l<=min(o,c)<=max(o,c)<=h: raise ValueError('OHLC')
 for b in p['beats']:
  n=b['count']; f=b['fx']; a,z=b['zone']
  if not (isinstance(n,int) and 0<n<=len(bars) and n>=count and b['start']==prev and math.isfinite(b['end']) and b['end']-prev>=.6 and 0<=b['anchor']<=.8 and f in FX and a<=z and b['side'] in ['high','low','both'] and b['line'].strip() and b['title'].strip()): raise ValueError(b)
  if f=='print' and b['anchor']!=0: raise ValueError('print bắt đầu tại 0')
  if f=='gap' and not (n==3 and bars[0][1]<bars[2][2]): raise ValueError('FVG')
  if f=='fold' and n!=12 or folded and n!=12: raise ValueError('H1')
  folded |= f=='fold';prev=b['end'];count=n
def stamp(t):
 m=round(t*1000);return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'
def export(p,out):
 check(p);out.mkdir(exist_ok=True,parents=True)
 raw=json.dumps(p,ensure_ascii=False,indent=2,allow_nan=False)
 guide=['# '+p['description'],'','Thời gian dự kiến • 30 fps • dữ liệu mô phỏng','']
 subs=[]
 for i,b in enumerate(p['beats']):
  t,e=b['start'],b['end'];cue=t+(e-t)*b['anchor'];effect,sound=FX[b['fx']]
  guide.extend([f"## {t:.2f}–{e:.2f}s · {b['title']}",b['line'],f"\nFrame {round(cue*30)} · {effect} Nến số {b['count']} · {b['side']} · biên {b['zone']} · SFX {sound}.",''])
  subs.append(f"{i+1}\n{stamp(t)} --> {stamp(e)}\n{b['line']}\n")
 template=Path(__file__).with_name('player.html').read_text()
 for name,data in [('plan.json',raw),('voice.txt','\n'.join(b['line'] for b in p['beats'])),('guide.md','\n'.join(guide)),('captions.srt','\n'.join(subs)),('index.html',template.replace('__PLAN__',raw.replace('<',r'\u003c')))]:
  (out/name).write_text(data,encoding='utf8')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('description',nargs='?');ap.add_argument('--seconds',type=int,default=24);ap.add_argument('--out',default='build');ap.add_argument('--plan',type=Path);ap.add_argument('--timings',type=Path);a=ap.parse_args()
 p=json.loads(a.plan.read_text()) if a.plan else make(a.description or '',a.seconds)
 if a.timings:
  times=json.loads(a.timings.read_text())
  if len(times)!=len(p['beats']): ap.error('Thiếu mốc')
  for b,(s,e) in zip(p['beats'],times): b.update(start=s,end=e)
 export(p,Path(a.out))
