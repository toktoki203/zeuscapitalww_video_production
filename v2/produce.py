"""Assemble an episode from approved script, narration takes and music."""
import argparse,subprocess,sys,json
from pathlib import Path
from build import build,validate
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--script',type=Path,default=here/'example.json')
p.add_argument('--out',type=Path,default=Path('runs/gold'))
p.add_argument('--music',type=Path,required=True)
p.add_argument('--tts-preview',action='store_true',help='Send script to Google Translate only in a fresh take directory')
p.add_argument('--mix-only',action='store_true')
args=p.parse_args()
validate(json.loads(args.script.read_text(encoding='utf-8')))
if not args.music.is_file():p.error('Missing music')
if args.tts_preview:
 if list(args.out.glob('*.mp3')):p.error('Use a new folder to protect existing takes')
 subprocess.run([sys.executable,here/'narrate.py',args.script,args.out],check=True)
build(args.script,args.out,args.music)
if not args.mix_only:subprocess.run([sys.executable,here/'render.py',args.out],check=True)
