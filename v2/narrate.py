"""Optional Google Translate speech preview. Supply your own licensed takes for publication."""
import json,urllib.parse,urllib.request,sys,concurrent.futures
from pathlib import Path
out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
def take(item):
 i,(_,_,line)=item
 url='https://translate.google.com/translate_tts?'+urllib.parse.urlencode(dict(ie='UTF-8',tl='vi',client='tw-ob',q=line))
 with urllib.request.urlopen(url,timeout=25) as r:
  if 'audio' not in r.headers.get_content_type():raise ValueError(r.headers.get_content_type())
  (out/f'{i}.mp3').write_bytes(r.read())
with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(take,enumerate(json.loads(Path(sys.argv[1]).read_text())['scenes'])))
