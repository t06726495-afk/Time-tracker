# find.py TAG N "search" ["search" ...] [--ch REGEX]: the four full-size stills YouTube keeps for each video (cover + three frames), drawn on contact sheets
import sys,json,subprocess,os,re
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
a=sys.argv[1:]; tag=a.pop(0); N=int(a.pop(0)); ch=None
if '--ch' in a: i=a.index('--ch'); ch=re.compile(a[i+1],re.I); del a[i:i+2]
os.makedirs('fr',exist_ok=True)
def s(q):
    u=q if q.startswith('http') else f'ytsearch{N}:{q}'
    r=subprocess.run(['yt-dlp','--flat-playlist','--no-warnings','--playlist-end',str(N),'-J',u],capture_output=True,text=True,timeout=55)
    try: return [e for e in json.loads(r.stdout).get('entries',[]) if e]
    except Exception: print('no answer',q,r.stderr[-120:]); return []
with ThreadPoolExecutor(5) as X: V={e['id']:e for L in X.map(s,a) for e in L}
E=[e for e in V.values() if not ch or ch.search((e.get('channel') or e.get('uploader') or '')+' '+(e.get('title') or ''))]
L=[(e,k) for e in E for k in('maxresdefault','maxres1','maxres2','maxres3')]
open(f'fr/{tag}.u','w').write('\n'.join(f'url = "https://i.ytimg.com/vi/{e["id"]}/{k}.jpg"\noutput = "fr/{e["id"]}__{k}.jpg"' for e,k in L if not os.path.exists(f'fr/{e["id"]}__{k}.jpg')))
subprocess.run(['curl','-s','-f','-Z','--parallel-max','12','-K',f'fr/{tag}.u'])
ok=[]
for e,k in L:
    p=f'fr/{e["id"]}__{k}.jpg'
    try:
        if Image.open(p).size[0]>=1280: ok.append((p,e,k))
    except Exception: pass
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',13); C=6; w,h=314,177; per=42
for s0 in range(0,len(ok),per):
    n=ok[s0:s0+per]; S=Image.new('RGB',(C*w,-(-len(n)//C)*(h+18)),(20,20,20)); d=ImageDraw.Draw(S)
    for i,(p,e,k) in enumerate(n):
        x,y=i%C*w,i//C*(h+18); S.paste(Image.open(p).convert('RGB').resize((w-4,h-2),Image.LANCZOS),(x+2,y+17)); d.text((x+3,y+1),f'{s0+i} {(e.get("channel") or "")[:12]} {(e.get("title") or "")[:26]}',font=f,fill=(255,230,90))
    S.save(f'{tag}_{s0//per}.png')
json.dump([p for p,_,_ in ok],open(f'fr/{tag}.json','w')); print(tag,len(E),'videos',len(ok),'stills',-(-len(ok)//per),'sheets')
