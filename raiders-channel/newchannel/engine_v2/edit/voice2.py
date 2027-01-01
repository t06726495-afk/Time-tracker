# voice2.py o|n: join the chosen takes, tighten long pauses, keep a time for every script word -> voice_X.wav, words_X.json [[word,start,end,section,paragraph]]
import json,subprocess,numpy as np,scipy.io.wavfile as wf,re,difflib,sys
V=sys.argv[1]; R=f'../{V}/'; SR=48000; C=json.load(open(R+'chunks.json')); C=list(C.items()) if isinstance(C,dict) else C; nz=lambda s:re.sub(r"[^a-z0-9']",'',s.lower())
TAKE=dict(o=dict(a2='a2_b',e1='e1_b',f1='f1_d',f2='f2_d',Z1='Z1_b'),n=dict(L1='L1_c',h2='h2_d',h3='h3_d',Z2='Z2_c'))[V]
NM={'Beelema':'Bielema','Loo-poy':'Lupoi','Varri-kee-oh-nee':'Varrichione','Stine-kooler':'Steinkuhler'}
GAP=dict(o=dict(a=2.0,b=2.15,c=2.0,d=2.4,e=1.9,f=2.0,g=2.1,L=.75,h=2.1,i=1.9,Z=1.5),n=dict(a=2.0,b=2.9,c=2.5,d=2.3,e=2.4,f=2.7,L=.9,g=2.2,h=1.9,Z=1.6))[V]   # silence before a new part: room for the title card and the announcer
CAP=.58; PARA=.74; INN={('o','N2'):1.0,('n','N2'):1.3}
KEEP=dict(o={('N','exist'):.9},n={('N','one'):.75,('N','over'):.9})[V]
try: KEEP.update({tuple(k):v for k,v in json.load(open(f'keep_{V}.json'))})
except FileNotFoundError: pass
out=[];T=0.;W=[]
def sil(g):
    global T
    n=int(round(g*SR)); out.append(np.zeros(n,np.float32)); T+=n/SR
last=None; NP={}
for key,P in C:
    P=[re.sub(r'\[[a-z ]+\]\s*','',p) for p in (P if isinstance(P,list) else [P])]; sec=key[0]; f0=TAKE.get(key,key); a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',R+f'vo/{f0}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); a*=.1/np.sqrt((a[np.abs(a)>.01]**2).mean())
    sw=[(w,pi) for pi,p in enumerate(P) for w in p.split()]; wh=json.load(open(R+f'vo/{f0}.wh.json')); el=json.load(open(R+f'vo/{f0}.w.json')); el=[x for x in el if not re.fullmatch(r'\[?[a-z ]+\]',x[0])]
    if len(el)!=len(sw): print(key,'word lists differ',len(el),len(sw)); sm=difflib.SequenceMatcher(None,[nz(x[0]) for x in el],[nz(x[0]) for x in sw],autojunk=False); el2=[None]*len(sw); [el2.__setitem__(m.b+q,el[m.a+q]) for m in sm.get_matching_blocks() for q in range(m.size)]; el=[x or [sw[i][0],0,0] for i,x in enumerate(el2)]
    A=[nz(x[0]) for x in sw]; B=[nz(x[0]) for x in wh]; t0=[None]*len(sw); t1=[None]*len(sw); FILL=set()
    for m in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for q in range(m.size): t0[m.a+q],t1[m.a+q]=wh[m.b+q][1],wh[m.b+q][2]
    for i in range(len(sw)):
        if t0[i] is None:
            p=max([j for j in range(i) if t0[j] is not None and j not in FILL] or [-1]); q=min([j for j in range(i+1,len(sw)) if t0[j] is not None] or [len(sw)]); A0,A1=(min(t1[p],t0[p]+1.15*(el[p][2]-el[p][1])),el[p][2]) if p>=0 else (el[0][1],el[0][1]); B0,B1=(t0[q],el[q][1]) if q<len(sw) else (A0+el[-1][2]-A1,el[-1][2])
            f=lambda x:A0+(x-A1)*(B0-A0)/max(.01,B1-A1); t0[i],t1[i]=f(el[i][1]),f(el[i][2]); FILL.add(i)
    for i in range(1,len(sw)): t0[i]=max(t0[i],t0[i-1]+.02)
    n=SR//100; r=20*np.log10(np.sqrt((a[:len(a)//n*n].reshape(-1,n)**2).mean(1))+1e-6); th=np.percentile(r,95)-32; q=r<th; nzr=np.where(~q)[0]; lo,hi=max(0,nzr[0]-4),min(len(q),nzr[-1]+10)
    if last!=sec: sil(GAP[sec]) if last else sil(.25)
    else: sil(INN.get((V,key),PARA))
    segs=[];st=lo;u=lo
    while u<hi:
        if q[u]:
            v=u
            while v<hi and q[v]: v+=1
            d=(v-u)/100
            if d>=.30 and v<hi:
                i=max([j for j in range(len(sw)) if t0[j]<(u+v)/200] or [0]); para=i+1<len(sw) and sw[i+1][1]!=sw[i][1]; tgt=min(d,PARA if para else CAP)
                kk=(sec,nz(sw[i][0])); 
                if kk in KEEP and sw[i][0][-1] in '.?!': tgt=max(tgt,KEEP[kk])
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
    for (w,pi),s,e in zip(sw,t0,t1):
        for x,y in NM.items(): w=w.replace(x,y)
        W.append([w,round(m2(s),3),round(max(m2(e),m2(s)+.05),3),sec,base+pi])
    NP[sec]=base+len(P); last=sec
sil(.4); v=np.concatenate(out); wf.write(f'voice_{V}.wav',SR,v); json.dump(W,open(f'words_{V}.json','w')); print(V,'%d:%04.1f'%(T//60,T%60),len(W),'words'); S={}
for w in W: S.setdefault((w[3],w[4]),w[1])
print({k[0]+str(k[1]):round(x,1) for k,x in S.items()})
