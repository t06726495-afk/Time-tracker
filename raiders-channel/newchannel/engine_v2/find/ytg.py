# ytg.py SET: search words -> stills of the top videos. writes yt/KEY__ID__n.jpg and SET.json
import subprocess,sys,os,json,concurrent.futures as cf
S_=sys.argv[1]; T={}
for l in open(S_+'.q'):
    l=l.strip()
    if l: k,q=l.split(' ',1); T[k]=q
os.makedirs('yt',exist_ok=True)
def job(k):
    try: r=subprocess.run(['yt-dlp','--flat-playlist','--print','%(id)s|%(channel)s|%(duration_string)s|%(title)s','ytsearch6:'+T[k]],capture_output=True,text=True,timeout=45).stdout.strip().split('\n')
    except subprocess.TimeoutExpired: return k,[],[]
    r=[x.split('|',3) for x in r if x.count('|')>=3]; L=[]
    for x in r[:6]:
        for n in('maxresdefault','maxres1','maxres2','maxres3'):
            f=f'yt/{k}__{x[0]}__{n}.jpg'
            if not os.path.exists(f):
                c=subprocess.run(['curl','-s','-m','8','-o',f,'-w','%{http_code}',f'https://i.ytimg.com/vi/{x[0]}/{n}.jpg'],capture_output=True,text=True).stdout
                if c!='200': os.path.exists(f) and os.remove(f); continue
            L.append(f)
    return k,r[:6],L
S={}
with cf.ThreadPoolExecutor(6) as ex:
    for k,r,L in ex.map(job,list(T)): S[k]=dict(v=r,f=L); json.dump(S,open(S_+'.json','w'),indent=0); print(k,len(L),[v[1]+': '+v[3][:30] for v in r][:2],flush=True)
