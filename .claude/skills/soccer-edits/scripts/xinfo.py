# what is in an X post: who posted it, when, how long, best size. usage: xinfo.py ytdlp ID...
import sys,subprocess,json
from concurrent.futures import ThreadPoolExecutor
Y=sys.argv[1]
def one(i):
    r=subprocess.run([Y,'--no-warnings','-J',i if i.startswith('http') else f'https://x.com/i/status/{i}'],capture_output=True,text=True)
    if r.returncode: return i,'-- '+r.stderr.strip().split('\n')[-1][:110]
    d=json.loads(r.stdout); o=[]
    for e in d.get('entries') or [d]:
        b=max((f for f in e['formats'] if f.get('height')),key=lambda f:(f['width']*f['height'],f.get('tbr') or 0),default={})
        o.append(f"@{e.get('uploader_id')} {e.get('upload_date')} {e.get('duration')}s {b.get('width')}x{b.get('height')} {int(b.get('tbr') or 0)}k | {(e.get('description') or '')[:110]!r}")
    return i,'\n      '.join(o)
with ThreadPoolExecutor(3) as p:
    for i,o in p.map(one,sys.argv[2:]): print(i,o,flush=True)
