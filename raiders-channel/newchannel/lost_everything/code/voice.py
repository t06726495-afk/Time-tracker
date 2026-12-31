# voice.py: join the takes, tighten long pauses, keep a time for every script word -> voice.wav, words.json [[word,start,end,section,paragraph]]
import json,subprocess,numpy as np,scipy.io.wavfile as wf,re,difflib
SR=48000; C=json.load(open('chunks.json')); nz=lambda s:re.sub(r"[^a-z0-9']",'',s.lower())
GAP={'7':1.7,'6':1.8,'5':1.8,'4':1.9,'3':1.9,'2':1.6,'1':2.5,'E':1.6}   # silence before a new story: room for the title card
CAP=.62; PARA=.80
KEEP={('1','leukemia'):1.3,('1','unlucky'):1.2,('3','won'):.7,('5','zero'):.9,('6','there'):.9}
out=[];T=0.;W=[]
def sil(g):
    global T
    n=int(g*SR); out.append(np.zeros(n,np.float32)); T+=n/SR
last=None; NP={}
for key,P in C:
    sec=key[0]; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/{key}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean())
    sw=[(w,pi) for pi,p in enumerate(P) for w in p.split()]; wh=json.load(open(f'vo/{key}.wh.json')); el=json.load(open(f'vo/{key}.w.json'))
    # word times: whisper where it matches, ElevenLabs times (shifted) elsewhere
    A=[nz(x[0]) for x in sw]; B=[nz(x[0]) for x in wh]; t0=[None]*len(sw); t1=[None]*len(sw)
    for m in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for q in range(m.size): t0[m.a+q],t1[m.a+q]=wh[m.b+q][1],wh[m.b+q][2]
    for i in range(len(sw)):   # words the checker missed: place them between their matched neighbours, spaced like the ElevenLabs times
        if t0[i] is None:
            p=max([j for j in range(i) if t0[j] is not None and j not in FILL] or [-1]) if (FILL:=globals().setdefault('FILL_'+key,set())) is not None else -1
            q=min([j for j in range(i+1,len(sw)) if t0[j] is not None] or [len(sw)]); A0,A1=(min(t1[p],t0[p]+1.15*(el[p][2]-el[p][1])),el[p][2]) if p>=0 else (el[0][1],el[0][1]); B0,B1=(t0[q],el[q][1]) if q<len(sw) else (A0+el[-1][2]-A1,el[-1][2])
            f=lambda x:A0+(x-A1)*(B0-A0)/max(.01,B1-A1); t0[i],t1[i]=f(el[i][1]),f(el[i][2]); FILL.add(i)
    for i in range(1,len(sw)): t0[i]=max(t0[i],t0[i-1]+.02)
    # find pauses in the sound itself
    n=SR//100; r=20*np.log10(np.sqrt((a[:len(a)//n*n].reshape(-1,n)**2).mean(1))+1e-6); th=np.percentile(r,95)-32; q=r<th; nzr=np.where(~q)[0]; lo,hi=max(0,nzr[0]-4),min(len(q),nzr[-1]+10)
    if last!=sec: sil(GAP[sec]) if last else sil(.25)
    else: sil(PARA)
    segs=[];st=lo;u=lo
    while u<hi:
        if q[u]:
            v=u
            while v<hi and q[v]: v+=1
            d=(v-u)/100
            if d>=.30 and v<hi:
                i=max([j for j in range(len(sw)) if t0[j]<(u+v)/200] or [0]); para=i+1<len(sw) and sw[i+1][1]!=sw[i][1]; tgt=min(d,PARA if para else CAP)
                if (sec,nz(sw[i][0])) in KEEP: tgt=max(tgt,KEEP[(sec,nz(sw[i][0]))])
                segs.append((st/100,u/100+min(tgt,d)/2,max(0,tgt-d))); st=v-int(min(tgt,d)*50)
            u=v
        else: u+=1
    segs.append((st/100,hi/100,0)); mp=[]
    for x,y,ex in segs:
        z=a[int(x*SR):int(y*SR)].copy(); k=int(.005*SR); z[:k]*=np.linspace(0,1,k); z[-k:]*=np.linspace(1,0,k); mp.append((x,y,T)); out.append(z); T+=len(z)/SR
        if ex: sil(ex)
    def m2(t):
        for x,y,b in mp:
            if t<x: return b
            if t<=y: return b+t-x
        return mp[-1][2]+mp[-1][1]-mp[-1][0]
    base=NP.get(sec,0)
    for (w,pi),s,e in zip(sw,t0,t1): W.append([w.replace('Perraloo','Perrilloux'),round(m2(s),3),round(max(m2(e),m2(s)+.05),3),sec,base+pi])
    NP[sec]=base+len(P); last=sec
sil(.4); v=np.concatenate(out); wf.write('voice.wav',SR,v); json.dump(W,open('words.json','w')); print('%d:%04.1f'%(T//60,T%60),len(W),'words'); S={}
for w in W: S.setdefault(w[3],w[1])
print({k:'%d:%04.1f'%(x//60,x%60) for k,x in S.items()})
