# ph.py: shared plan helpers. words -> times, shots, and short names for the things used most
import json,os
VID=os.environ.get('VID','o')
if VID=='o': from Go2 import *
else: from Gn2 import *
WD=json.load(open(D+f'words_{VID}.json')); PA={}
for q in WD: PA.setdefault(q[3]+str(q[4]),[]).append(q)
nz=lambda x:x.lower().strip('.,?!"“”:;').replace('’',"'")
def hit(p,x,n=0):
    L=[q for q in PA[p] if (nz(q[0])==x.lower() if x[0]==x[0].lower() else q[0].strip('.,?!"“”:;').replace('’',"'")==x)]
    if len(L)<=n: raise SystemExit(f'word not found: {p} {x} {n} in '+' '.join(q[0] for q in PA[p]))
    return L[n]
w=lambda p,x,n=0:hit(p,x,n)[1]
we=lambda p,x,n=0:hit(p,x,n)[2]
s0=lambda p:PA[p][0][1]
e0=lambda p:PA[p][-1][2]
TOT=WD[-1][2]+16.
SH=[]; KK=['N']; CUTS=[]; HITS=[]; EV=[]
def S(t,bg,els=(),k=None,tr='cut',cap=True,lab=True,fx=(),film=False,early=.05): SH.append(dict(t=max(0.,float(t)-early) if t>0 else 0.,bg=bg,els=[e for e in els if e],k=KK[0] if k is None else k,tr=tr,cap=cap,lab=lab,fx=list(fx),film=film))
def Ph(n,at='F',**a): return Photo(n,at,k=KK[0],**a)
def Dm(n,**a): a.setdefault('k',KK[0]); return Bk(n,**a)   # dim photo behind a graphic
def Dc(n,a=0.,sp=1.,op=.50,mix=.78,blur=2.,k=None,**z): return BkC(Cl(n,a,sp,**z),k or KK[0],op,blur,mix)   # dim moving footage behind a graphic
def Cl(n,a=0.,sp=1.,**k):   # a clip from second a at speed sp, full screen
    zk=k.pop('zk',None); k.setdefault('full',True); c=Clip(n,[(0,a),(60,a+60*sp)],**k); c.zk=zk; return c
def Cm(n,m,**k): zk=k.pop('zk',None); k.setdefault('full',True); c=Clip(n,m,**k); c.zk=zk; return c
LX=120
num=lambda a='',b='':(lambda v:f'{a}{v:,.0f}{b}')
TRK=json.load(open(D+'tracks.json')) if os.path.exists(D+'tracks.json') else {}
def low(t,lab_,big_,t2=None,sz=150,col=None,mw=1100,t1=1e9,y=None,k=None,dark=.80):   # lower-left block: small label, big words sitting just above the captions
    kk=KK[0] if k is None else k; z=fit(big_,sz,mw); y=y or 938-.43*z; return [dark and corner(t,dark,w=1250,h=760),lab_ and label(lab_,LX,y-z*.50-40,t,kk,38,t1),words(big_,sz,LX,y,t2 or t+.08,col or WHT,t1=t1,mw=mw)]
def trk(c_,name,t0,T0,r=85,col=(255,206,84),t1=1e9): return follow(c_,[tuple(q) for q in TRK[name]['K']],t0,r,col,t1,T0=T0-.05)
def endshots():
    SH.sort(key=lambda x:x['t'])
    for i,x in enumerate(SH): x['d']=(SH[i+1]['t'] if i+1<len(SH) else TOT)-x['t']
    short=[(i,round(x['t'],2),round(x['d'],2)) for i,x in enumerate(SH) if x['d']<.25]; long=[(i,round(x['t'],1),round(x['d'],1)) for i,x in enumerate(SH) if x['d']>6.5 and x['t']<TOT-20]
    return short,long
