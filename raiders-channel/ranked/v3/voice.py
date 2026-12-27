# voice.py: weave the earlier Liam takes and the new pieces into one long-form track -> voice.wav (48k mono) + words.json [[word,start,end,section,piece]]
import json,subprocess,numpy as np,scipy.io.wavfile as wf,sys
SR=48000; TEMPO=float(sys.argv[1]) if len(sys.argv)>1 else 1.05; NEW=json.load(open('new.json')); nm=lambda s:s.lower().strip('.,?!:"')
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy(),json.load(open(f+'.w.json'))
_c={}
def src(f):
    if f not in _c: a,w=load(f); a=a*(.1/np.sqrt((a[np.abs(a)>.01]**2).mean())); _c[f]=(a,w)
    return _c[f]
def old(k,a=None,b=None):    # from phrase a to phrase b (inclusive) in the earlier take
    f='../v2/vo/'+('O_b' if k=='O' else k); w=[nm(x[0]) for x in src(f)[1]]
    def find(p,st=0):
        p=[nm(x) for x in p.split()]
        return next(i for i in range(st,len(w)) if w[i:i+len(p)]==p),len(p)
    i=find(a)[0] if a else 0; j,n=find(b,i) if b else (len(w)-1,1); return f,i,j+n
def new(k,p,f=None):         # piece p of the new take
    f=f or 'vo/'+k; L=[len(x.split()) for x in NEW[k]]; n=len(src(f)[1]); i=0 if f.endswith('_0') else n-sum(L[p:]); return f,i,i+L[p]
G=.34                        # normal gap between pieces (before tempo)
SEQ=[('O',[old('O'),(.42,new('O',0))]),
 ('8',[old('8',None,'three rings'),(.45,new('8',0,'vo/8_0')),(.42,new('8',1)),(.40,old('8','so yeah'))]),
 ('7',[old('7',None,'thirty-four inches'),(.30,new('7',0)),(.50,new('7',1)),(.60,old('7',"myles garrett's")),(.55,new('7',2))]),
 ('6',[old('6'),(.42,new('6',0))]),
 ('5',[old('5',None,'one hand'),(.45,new('5',0)),(.38,old('5','thirty-two yards','overtime')),(.42,new('5',1)),(.55,new('5',2)),(.48,old('5','height only'))]),
 ('4',[old('4',None,'little cousins'),(.40,new('4',0)),(.50,old('4','jordan mailata','a ring')),(.34,new('4',1)),(.40,old('4','sometimes')),(.55,new('4',2))]),
 ('3',[old('3',None,'mvp'),(.45,new('3',0)),(.50,old('3','you can be')),(.55,new('3',1))]),
 ('S',[new('S',0)]),   # like and subscribe, about two thirds in
 ('2',[old('2',None,'even see'),(.36,new('2',0)),(.42,old('2','that same')),(.42,new('2',1)),(.55,new('2',2))]),
 ('1',[old('1',None,'the ball'),(.36,new('1',0)),(.55,new('1',1)),(.60,old('1','but speed','and fifteen')),(.34,new('1',2)),(.70,old('1','and hill','forty-four yards')),(.34,new('1',3)),(.50,old('1','the whole','super bowl')),(.60,new('1',4)),(.60,old('1','you can teach'))]),
 ('E',[new('E',0),(.34,old('E'))]),
 ('Z',[new('Z',0)])]   # like and subscribe over the end screen
GAPB={'8':.80,'7':.95,'6':.95,'5':.95,'4':.95,'3':.95,'2':.95,'1':1.0,'E':.80,'S':.95,'Z':1.15}
KEEP={('O','man...'):.42,('O','two.'):.42,('7','still...'):.55,('4','trash.'):.3,('5','hand.'):.4,('1','one...'):1.15,('1','question.'):.55,('1','wasp?'):.50,('8','bowl...'):.50}
def edge(a,t0,t1):           # quietest point between two words
    i,j=int(max(0,t0-.03)*SR),int((t1+.03)*SR); j=min(max(j,i+960),len(a)); e=np.convolve(a[i:j]**2,np.ones(480)/480,'same'); return i+int(np.argmin(e))
out=[];T=0;W=[];n=SR//100
def sil(g):
    global T
    out.append(np.zeros(int(g*SR),np.float32)); T+=int(g*SR)/SR
for sec,P in SEQ:
    if sec in GAPB: sil(GAPB[sec])
    for pi,p in enumerate(P):
        if isinstance(p[0],float): sil(p[0]); p=p[1]
        f,i,j=p; a,ws=src(f); s0=0 if i==0 else edge(a,ws[i-1][2],ws[i][1]); s1=len(a) if j==len(ws) else edge(a,ws[j-1][2],ws[j][1]); x=a[s0:s1]; off=s0/SR; w=[(q[0],q[1]-off,q[2]-off) for q in ws[i:j]]
        r=20*np.log10(np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1))+1e-6); q=r<np.percentile(r,95)-30; nz=np.where(~q)[0]; lo,hi=max(0,nz[0]-3),min(len(q),nz[-1]+8); segs=[];u=lo;st=lo/100
        while u<hi:
            if q[u]:
                v=u
                while v<hi and q[v]: v+=1
                d=(v-u)/100
                if d>=.15 and v<hi:
                    prev=[z for z in w if z[1]<(u+v)/200]; tgt=KEEP.get((sec,prev[-1][0].lower()) if prev else None,min(d,.17+.22*min(d,1)))
                    h=min(tgt,d)/2; segs.append((st,u/100+h,max(0,tgt-d))); st=v/100-h
                u=v
            else: u+=1
        segs.append((st,hi/100,0)); mp=[]
        for a0,b0,ex in segs:
            y=x[int(a0*SR):int(b0*SR)].copy(); m=int(.006*SR); y[:m]*=np.linspace(0,1,m); y[-m:]*=np.linspace(1,0,m); mp.append((a0,b0,T)); out.append(y); T+=len(y)/SR
            if ex: sil(ex)
        def m2(t):
            for a0,b0,b in mp:
                if t<a0: return b
                if t<=b0: return b+t-a0
            return mp[-1][2]+mp[-1][1]-mp[-1][0]
        W+=[[z,m2(s)/TEMPO,m2(e)/TEMPO,sec,f'{sec}.{pi}'] for z,s,e in w]
sil(.5); v=np.concatenate(out); p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={TEMPO}','-f','f32le','-'],input=v.tobytes(),capture_output=True); v=np.frombuffer(p.stdout,np.float32)
# real silence before "speed." so the music can stop and drop
GAP=1.05; i=[j for j,w in enumerate(W) if w[3]=='1' and w[0]=='speed.'][0]; c=edge(v,W[i][1]-.25,W[i][1]); m=int(.012*SR); x,y=v[:c].copy(),v[c:].copy(); x[-m:]*=np.linspace(1,0,m); y[:m]*=np.linspace(0,1,m)
v=np.concatenate([x,np.zeros(int(GAP*SR),np.float32),y]); W=[[w,s+(GAP if j>=i else 0),f+(GAP if j>=i else 0),k,p] for j,(w,s,f,k,p) in enumerate(W)]
wf.write('voice.wav',SR,v); json.dump(W,open('words.json','w')); print('voice %.1fs = %d:%02d'%(len(v)/SR,len(v)/SR//60,len(v)/SR%60),len(W),'words, %.0f wpm'%(len(W)/(len(v)/SR)*60)); print({k:round([w for w in W if w[3]==k][0][1],1) for k,_ in SEQ})
