import argparse, subprocess, json
from pathlib import Path
a=argparse.ArgumentParser()
a.add_argument('folder',type=Path);a.add_argument('--audio');args=a.parse_args();args.audio=args.audio or str(args.folder/'mix.wav')
p=args.folder; duration=json.loads((p/'plan.json').read_text())['duration']
cmd=['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','30','-i','-']
if args.audio:
 length=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',args.audio]))
 if abs(length-duration)>.1: raise ValueError('Cần căn lại timeline theo audio')
 cmd+=['-i',args.audio,'-c:a','aac','-b:a','192k']
cmd+=['-c:v','libx264','-threads','4','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(p/'preview.mp4')]
with subprocess.Popen(['node',str(Path(__file__).with_name('render.cjs')),str(p)],stdout=subprocess.PIPE) as src:
 try: subprocess.run(cmd,stdin=src.stdout,check=True)
 finally: src.stdout.close()
 if src.wait(): raise RuntimeError('Canvas')
