# voice.py: one track per Short from Liam's long-video lines (old) + the new lines (new) -> voice_K.wav + words_K.json [[word,start,end,piece]]
import json,subprocess,numpy as np,scipy.io.wavfile as wf
SR=48000; NEW=json.load(open('new.json')); nm=lambda s:s.lower().strip('.,?!:"'); W3=json.load(open('w3.json')); V3=wf.read('v3voice.wav')[1].astype(np.float32); LK=(json.load(open('../v3/vo/S.w.json')),'../v3/vo/S')
load=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def edge(a,t0,t1): i,j=int(max(0,t0-.03)*SR),int((t1+.03)*SR); j=min(max(j,i+960),len(a)); e=np.convolve(a[i:j]**2,np.ones(480)/480,'same'); return i+int(np.argmin(e))
def cutw(a,w,i,j): s0=0 if i==0 else edge(a,w[i-1][2],w[i][1]); s1=len(a) if j==len(w) else edge(a,w[j-1][2],w[j][1]); return a[s0:s1],[(x[0],x[1]-s0/SR,x[2]-s0/SR) for x in w[i:j]]
def tight(x,w,cap):   # trim the edges and shorten pauses longer than .15 s
    n=SR//100; r=20*np.log10(np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1))+1e-6); q=r<np.percentile(r,95)-30; nz=np.where(~q)[0]; lo,hi=max(0,nz[0]-3),min(len(q),nz[-1]+8); seg=[];u=lo;st=lo/100
    while u<hi:
        if q[u]:
            v=u
            while v<hi and q[v]: v+=1
            d=(v-u)/100
            if d>=.15 and v<hi: h=min(.17+.22*min(d,1),d,cap)/2; seg.append((st,u/100+h)); st=v/100-h
            u=v
        else: u+=1
    seg.append((st,hi/100)); out=[];mp=[];T=0
    for a,b in seg: y=x[int(a*SR):int(b*SR)].copy(); m=int(.006*SR); y[:m]*=np.linspace(0,1,m); y[-m:]*=np.linspace(1,0,m); mp.append((a,b,T)); out.append(y); T+=len(y)/SR
    def m2(t):
        for a,b,o in mp:
            if t<a: return o
            if t<=b: return o+t-a
        return T
    return np.concatenate(out),[(z,m2(s),m2(e)) for z,s,e in w]
def tempo(x,w,k): p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={k}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True); return np.frombuffer(p.stdout,np.float32).copy(),[(z,s/k,e/k) for z,s,e in w]
def norm(x): return x*(.1/np.sqrt((x[np.abs(x)>.01]**2).mean()))
def old(piece,a,b):   # words from phrase a to phrase b inside a piece of the long video
    I=[i for i,x in enumerate(W3) if x[4]==piece]; z=[nm(W3[i][0]) for i in I]
    def f(p,st=0): p=[nm(q) for q in p.split()]; return next(i for i in range(st,len(z)) if z[i:i+len(p)]==p),len(p)
    i=f(a)[0]; j,n=f(b,i); x,w=cutw(V3,[(q[0],q[1],q[2]) for q in W3],I[0]+i,I[0]+j+n); return tight(norm(x),w,.32)
def new(k,p,sp): a=load('vo/'+k); w=[tuple(q) for q in json.load(open(f'vo/{k}.w.json'))]; L=[len(x.split()) for x in NEW[k]]; i=sum(L[:p]); x,w=cutw(a,w,i,i+L[p]); x,w=tight(norm(x),w,.34); return tempo(x,w,sp)
def like(sp=1.03): a=load(LK[1]); x,w=cutw(a,[tuple(q) for q in LK[0]],2,9); x,w=tight(norm(x),w,.3); return tempo(x,w,sp)
SEQ={'B':[('hook',0,old('O.0','saquon','backwards')),('how',.38,old('2.0','saquon','see')),('coach',.36,old('2.1','his','that')),('tease',.42,new('B',0,.98)),('like',.30,like())],
 'J':[('hook',0,new('J',0,1.05)),('who',.34,old('4.2','jordan','three sixty-five')),('rugby',.34,old('4.3','he','sport')),('pay',.36,new('J',1,1.05)),('ring',.28,old('4.2','now','ring')),('tease',.45,new('J',2,1.05)),('like',.30,like())],
 'M':[('hook',0,new('M',0,.96)),('pick',.36,old('1.2','budda','points')),('chase',.40,old('1.2','except','down')),('zero',.32,old('1.2','and arizona','of it')),('tease',.42,new('M',1,.96)),('like',.30,like())]}
for K,P in SEQ.items():
    out=[];T=0;W=[]
    for n,g,(x,w) in P: out+=[np.zeros(int(g*SR),np.float32),x]; T+=int(g*SR)/SR; W+=[[z,s+T,e+T,n] for z,s,e in w]; T+=len(x)/SR
    v=np.concatenate(out); wf.write(f'voice_{K}.wav',SR,v); json.dump(W,open(f'words_{K}.json','w')); s={}
    for z in W: s.setdefault(z[3],round(z[1],2))
    print(K,'%.1fs %d words %.0f wpm'%(T,len(W),len(W)/T*60),s,'like at %.0f%%'%(100*s['like']/T))
