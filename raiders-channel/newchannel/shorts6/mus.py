# mus.py: my own music, made from scratch (no samples). Every story gets a style from its own time.
# sec(style,a,b,**k) describes a piece of music; build(list,out) renders the pieces in parallel, levels them, adds a room and writes stereo
import numpy as np,sys,os
from multiprocessing import Pool
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; C={}
filt=lambda x,f,kind='low',o=2: sosfilt(butter(o,f,kind,fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
T_=lambda d:np.arange(int(d*SR))/SR
def memo(k,f):
    if k not in C: C[k]=f()
    return C[k]
def put(b,x,t,g=1.):
    i=int(round(t*SR))
    if i<0: x=x[-i:]; i=0
    if i>=len(b): return
    j=min(len(b),i+len(x)); b[i:j]+=x[:j-i]*g
ns=lambda s,n:np.random.default_rng(s).normal(0,1,n)
# ---- instruments
def piano(m,d,v=1.):
    def mk():
        n=int(min(5.,d*1.6+1.2)*SR); t=np.arange(n)/SR; f=hz(m); x=np.zeros(n)
        for k in range(1,13):
            fk=f*k*np.sqrt(1+.00035*k*k)
            if fk>9000: break
            x+=np.sin(2*np.pi*fk*t+.7*k)*(1/k**(1.35+.5*(1-v)))*(.7*np.exp(-t*(1.1+.55*k)*(f/260)**.35)+.3*np.exp(-t*(.35+.18*k)))
        x+=filt(ns(m,n),[300,2200],'band')*np.exp(-t/.012)*.10; return x*np.clip(t/.002,0,1)*np.clip((n/SR-t)/.4,0,1)*np.where(t>d*1.3,np.exp(-(t-d*1.3)*3.2),1)
    return memo(('p',m,round(d,2),v),mk)
def strings(ms,d,a=.9,cut=1100):
    def mk():
        t=T_(d+.9); n=len(t); x=np.zeros(n); r=np.random.default_rng(sum(ms))
        for m in ms:
            for dt in (-.09,-.03,.04,.10): f=hz(m+dt); vib=.0035*np.sin(2*np.pi*(4.6+r.random())*t+r.random()*6); ph=np.cumsum(f*(1+vib))/SR+r.random(); x+=2*(ph%1)-1
        return filt(x,cut)*np.clip(t/a,0,1)**1.3*np.clip((d+.9-t)/.9,0,1)*.075
    return memo(('s',tuple(ms),round(d,2),a,cut),mk)
def spic(ms,d=.16,cut=2400):   # short bowed notes that push things forward
    def mk():
        t=T_(d+.16); x=np.zeros(len(t))
        for m in ms:
            for dt in (-.08,.0,.07): x+=2*((hz(m+dt)*t+dt*5+.31*m)%1)-1
        return filt(x,[120,cut],'band')*np.clip(t/.012,0,1)*np.exp(-t/(d*.75))*.10
    return memo(('sp',tuple(ms),round(d,2),cut),mk)
def bass(m,d): return memo(('b',m,round(d,2)),lambda:(lambda t:np.tanh(1.7*(np.sin(2*np.pi*hz(m)*t+.7*np.exp(-t*26))+.22*np.sin(4*np.pi*hz(m)*t)))*np.clip(t/.006,0,1)*np.clip((d-t)/.08,0,1)*np.exp(-t/(d*1.2)))(T_(d)))
def b808(m,d): return memo(('8',m,round(d,2)),lambda:(lambda t:np.tanh(2.6*np.sin(2*np.pi*np.cumsum(hz(m)*(1+1.6*np.exp(-t*38)))/SR))*np.clip(t/.003,0,1)*np.exp(-t/(d*.8))*np.clip((d-t)/.05,0,1))(T_(d)))
def upright(m,d):   # plucked double bass
    def mk():
        t=T_(d+.1); f=hz(m); x=sum(np.sin(2*np.pi*f*k*t*(1+.0002*k*k)+k)*a*np.exp(-t*(2.2+1.6*k)) for k,a in ((1,1.),(2,.55),(3,.30),(4,.16),(5,.08))); x+=filt(ns(m,len(t)),[500,2400],'band')*np.exp(-t/.008)*.25; return np.tanh(x*1.2)*np.clip(t/.003,0,1)*np.clip((d+.1-t)/.08,0,1)
    return memo(('ub',m,round(d,2)),mk)
def saw(m,d,cut=900,env=1800,dk=.12,det=.06,q=1.):   # analog-style synth note, filter closes as it rings
    def mk():
        t=T_(d+.05); x=sum(2*((hz(m+k)*t+k*3.7)%1)-1 for k in (-det,0,det))/3; lo=filt(x,cut,o=2); hi=filt(x,min(12000,cut+env),o=2); e=np.exp(-t/dk); return (lo*(1-e)+hi*e)*np.clip(t/.003,0,1)*np.clip((d+.05-t)/.05,0,1)*np.exp(-t/(d*1.6))
    return memo(('sw',m,round(d,3),cut,env,dk,det),mk)
def clav(m,d,v=1.):   # funky clavinet pluck
    def mk():
        t=T_(d+.08); f=hz(m); x=np.where((f*t)%1<.18,1.,-.22); x=x-x.mean(); w_=filt(x,[500,1400],'band')*np.exp(-t/.06)+filt(x,[900,3600],'band')*np.exp(-t/.11)*.8+filt(x,500)*.4; return w_*np.clip(t/.0015,0,1)*np.clip((d+.08-t)/.05,0,1)*np.exp(-t/(.16+.3*d))*v
    return memo(('cv',m,round(d,3),v),mk)
def epiano(ms,d):
    def mk():
        t=T_(d+.5); x=np.zeros(len(t))
        for m in ms: f=hz(m); x+=np.sin(2*np.pi*f*t+1.3*np.exp(-t*5)*np.sin(2*np.pi*f*t))+.20*np.sin(2*np.pi*f*7.0*t)*np.exp(-t/.05)
        return x*(1+.22*np.sin(2*np.pi*5.2*t))*np.clip(t/.004,0,1)*np.exp(-t/(.9*d+.2))*np.clip((d+.5-t)/.3,0,1)*.24
    return memo(('ep',tuple(ms),round(d,2)),mk)
def brass(ms,d,cut=2600,a=.008):
    def mk():
        t=T_(d+.25); x=np.zeros(len(t))
        for m in ms:
            for dt in (-.12,0,.11): x+=2*((hz(m+dt)*t+dt*3.1+.37*m)%1)-1
        e=np.clip(t/a,0,1)*np.exp(-t/(d*.55))*np.clip((d+.25-t)/.05,0,1); lo=filt(x,[90,cut*.45],'band'); hi=filt(x,[90,cut],'band'); k=np.exp(-t/(d*.35)); return np.tanh((lo*(1-k)+hi*k)*.16)*e
    return memo(('br',tuple(ms),round(d,2),cut,a),mk)
def horns(ms,d,cut=1800):   # held brass, swells in
    def mk():
        t=T_(d+.25); x=np.zeros(len(t))
        for m in ms:
            for dt in (-.07,0,.08): x+=2*((hz(m+dt)*t*(1)+dt*3.1+.37*m+.0006*np.sin(2*np.pi*5*t))%1)-1
        s=np.clip(t/(.25*d+.05),0,1); lo=filt(x,[90,cut*.5],'band'); hi=filt(x,[90,cut],'band'); return np.tanh((lo*(1-.7*s)+hi*.7*s)*.13)*np.clip(t/.05,0,1)*np.clip((d+.25-t)/.25,0,1)
    return memo(('hn',tuple(ms),round(d,2),cut),mk)
def kick(): return memo('k',lambda:(lambda t:np.tanh(1.7*np.sin(2*np.pi*np.cumsum(44+78*np.exp(-t*32))/SR))*np.exp(-t/.13)+filt(ns(1,len(t)),[1500,5000],'band')*np.exp(-t/.004)*.25)(T_(.34)))
def snap(): return memo('c',lambda:(lambda t:filt(ns(5,len(t)),[1100,6000],'band')*(np.exp(-t/.05)+.6*np.exp(-np.abs(t-.012)/.004))*.5)(T_(.25)))
def clap(): return memo('clp',lambda:(lambda t:filt(ns(9,len(t)),[900,7500],'band')*(np.exp(-t/.07)+.8*np.exp(-np.abs(t-.010)/.003)+.7*np.exp(-np.abs(t-.022)/.003)))(T_(.3)))
def hat(): return memo('h',lambda:(lambda t:filt(ns(6,len(t)),7800,'high')*np.exp(-t/.03)*.42)(T_(.12)))
def ohat(): return memo('oh',lambda:(lambda t:filt(ns(16,len(t)),7000,'high')*np.exp(-t/.13)*.36)(T_(.4)))
def tick(): return memo('t',lambda:(lambda t:(np.sin(2*np.pi*2100*t)+.5*np.sin(2*np.pi*3350*t))*np.exp(-t/.010)*.30)(T_(.08)))
def boom(): return memo('bm',lambda:(lambda t:np.tanh(2.2*np.sin(2*np.pi*(36*t+8*(1-np.exp(-t*8)))))*np.exp(-t/.7))(T_(2.4)))
def msnare(v=1.,s=0):   # marching snare: tight, high, lots of crack
    def mk():
        t=T_(.16); r=filt(ns(20+s,len(t)),[1800,9000],'band')*np.exp(-t/.034)*.75; b=(np.sin(2*np.pi*345*t)+.6*np.sin(2*np.pi*512*t))*np.exp(-t/.018)*.55; c=filt(ns(40+s,len(t)),[2500,7000],'band')*np.exp(-t/.0035)*.8; return (r+b+c*v)*np.clip(t/.0008,0,1)
    return memo(('ms',round(v,1),s),mk)
def mbass(p):   # one of five tuned marching bass drums
    f=(118,98,82,68,54)[p]; return memo(('mb',p),lambda:(lambda t:np.tanh(1.5*np.sin(2*np.pi*np.cumsum(f*(1+.5*np.exp(-t*45)))/SR))*np.exp(-t/(.07+.022*p))+filt(ns(60+p,len(t)),[700,3000],'band')*np.exp(-t/.005)*.2)(T_(.45)))
def quads(p): f=(300,240,195,160)[p]; return memo(('qd',p),lambda:(lambda t:np.sin(2*np.pi*np.cumsum(f*(1+.25*np.exp(-t*60)))/SR)*np.exp(-t/.075)+filt(ns(70+p,len(t)),[900,4500],'band')*np.exp(-t/.004)*.35)(T_(.3)))
def crash(d=1.6): return memo(('cr',d),lambda:(lambda t:filt(ns(8,len(t)),[3200,14000],'band')*np.exp(-t/(d*.32))*.5*np.clip(t/.002,0,1))(T_(d)))
def ride(v=1.):   # many short, uneven partials so it splashes instead of ringing like a whistle
    def mk():
        t=T_(.55); r=np.random.default_rng(31); x=sum(np.sin(2*np.pi*f*t+r.random()*6)*a*np.exp(-t/k) for f,a,k in zip(r.uniform(2600,11000,26),r.uniform(.4,1,26),r.uniform(.03,.11,26)))*.030; return (x+filt(ns(12,len(t)),7500,'high')*(np.exp(-t/.03)*.22+np.exp(-t/.16)*.07))*v
    return memo(('rd',v),mk)
def brush(): return memo('bh',lambda:(lambda t:filt(ns(13,len(t)),[1500,7000],'band')*np.sin(np.pi*np.clip(t/.18,0,1))**1.5*.25)(T_(.18)))
def gsnare(): return memo('gs',lambda:(lambda t:(filt(ns(14,len(t)),[300,6500],'band')*.55*np.where(t<.24,1.,np.exp(-(t-.24)/.012))*(.45+.55*np.exp(-t/.05))+np.sin(2*np.pi*185*t)*np.exp(-t/.07)*.6))(T_(.32)))
def rise(d): t=T_(d); return filt(ns(int(d*100),len(t)),[400,5000],'band')*(t/d)**3
# ---- chords: (bass note, four notes)
Dm=((38,(50,57,62,65)),(34,(46,53,58,62)),(41,(53,57,60,65)),(36,(48,55,60,64)))
Am=((33,(45,52,57,60)),(41,(53,57,60,65)),(36,(48,55,60,64)),(43,(50,55,59,62)))
Dk=((38,(50,57,62,65)),(38,(50,56,62,65)),(34,(46,53,58,62)),(33,(45,52,57,61)))
E5=((38,(50,57,62,65)),(38,(50,57,62,65)),(34,(46,53,58,62)),(36,(48,55,60,64)))
Hp=((41,(53,57,60,65)),(43,(55,59,62,67)),(45,(57,60,64,69)),(41,(53,57,60,65)))
Mj=((36,(48,55,60,64)),(43,(50,55,59,62)),(45,(52,57,60,64)),(41,(53,57,60,65)))
SL=((33,(55,60,64,67)),(38,(53,57,60,64)),(31,(53,57,59,65)),(36,(52,55,59,64)))   # minor soul: Am7 Dm9 G13 Cmaj7
SW=((41,(57,60,64,67)),(40,(55,59,62,66)),(38,(53,57,60,64)),(36,(52,55,59,62)))   # warm soul: Fmaj9 Em9 Dm9 Cmaj9
tr_=lambda ch,k:tuple((b+k,tuple(m+k for m in c)) for b,c in ch)
RY=dict(dry=None)
# ---- styles: each fills dry D and wet Wt for d seconds (time 0 = start of the piece). p = options
def st_trap(D,Wt,d,bpm,ch,p):   # modern: 808, claps, fast hats, brass stabs
    B=60/bpm; n=int(np.ceil(d/(B/4)-1e-6)); L=p.get('L',{'808','clap','hat','br','str'})
    for i in range(n):
        t=i*B/4; s=i%16; bar=i//16; r_,no=ch[bar%len(ch)]; left=d-t
        if '808' in L and s in (0,6,10): put(D,b808(r_-12 if r_>36 else r_,min(left,B*(1.4 if s!=6 else .9))),t,.20); put(D,kick(),t,.34)
        if 'clap' in L and s in (4,12): put(D,clap(),t,.26); put(Wt,clap(),t,.10)
        if 'hat' in L:
            if s%2==0: put(D,hat(),t,.17 if s%4==0 else .11)
            if s in (13,15) or (bar%2 and s==7): put(D,hat(),t,.10)
            if bar%4==3 and s==14: [put(D,hat(),t+j*B/24,.10) for j in range(1,6)]
        if 'br' in L and s in (0,3,6,11): x=brass([no[0],no[1],no[3]],B*.55); put(D,x,t,.55 if s==0 else .36); put(Wt,x,t,.30)
        if 'arp' in L and s%2==0: x=brass([no[(s//2)%4]+12],B*.3,3800); put(D,x,t,.20); put(Wt,x,t,.18)
        if 'pno' in L and s in (0,3,6,8,11,14): x=piano(no[(0,2,3,1,2,3)[(0,3,6,8,11,14).index(s)]]+12,B*.7,.9); put(D,x,t,.26); put(Wt,x,t,.20)
        if 'str' in L and s==0: put(Wt,strings(tuple(no),min(left,B*4),.08,1500),t,.55)
        if 'spc' in L and s%2==0: x=spic((no[0],no[1] if s%4==0 else no[2]),B*.25); put(D,x,t,.9 if s%8==0 else .6); put(Wt,x,t,.4)
def st_march(D,Wt,d,bpm,ch,p):   # college drumline + brass
    B=60/bpm; n=int(np.ceil(d/(B/4)-1e-6)); L=p.get('L',{'sn','bd','qd','br','cr'}); A1='X.gxg.Xgx.gXgxgx'; A2='XgxgX.gxgxXgXxXX'
    for i in range(n):
        t=i*B/4; s=i%16; bar=i//16; r_,no=ch[bar%len(ch)]; left=d-t; pt=(A2 if bar%4==3 else A1)[s]; h=np.random.default_rng(i).normal(0,.003)
        if 'sn' in L and pt!='.': v={'X':.52,'x':.26,'g':.10}[pt]; put(D,msnare(1. if pt=='X' else .5,i%3),max(0,t+h),v); put(Wt,msnare(1.,i%3),t,v*.35); pt=='X' and bar%2 and s==12 and [put(D,msnare(.4,j%3),t+j*B/8,.13) for j in (1,2,3)]
        if 'bd' in L:
            q={0:4,3:2,4:3,6:1,7:0,8:4,10:2,11:3,12:1,13:0,14:3}.get(s) if bar%2==0 else {0:4,2:3,4:2,5:1,6:0,8:4,11:3,12:4,14:4}.get(s)
            if q is not None: put(D,mbass(q),t,.50 if q==4 else .34); put(Wt,mbass(q),t,.10)
        if 'qd' in L and bar%4 in (1,3) and s>=8: put(D,quads((0,0,1,1,2,2,3,3)[s-8]),t,.18); put(Wt,quads((0,0,1,1,2,2,3,3)[s-8]),t,.10)
        if 'cr' in L and s==0 and bar%4==0: put(D,crash(),t,.22); put(Wt,crash(),t,.14)
        if 'br' in L and s in (0,3,6): x=brass([no[0],no[1],no[2],no[3]],B*(.6 if s!=6 else 1.4),3200); put(D,x,t,.50); put(Wt,x,t,.34)
        if 'mel' in L and s in (0,4,7,8,12,14): m=no[(3,2,3,1,2,3)[(0,4,7,8,12,14).index(s)]]+12; x=horns((m,m-12),B*(.8 if s in (0,8) else .45),2600); put(D,x,t,.55); put(Wt,x,t,.40)
        if 'bas' in L and s in (0,8): put(D,bass(r_,B*1.5),t,.26)
        if 'str' in L and s==0: put(Wt,strings(tuple(no),min(left,B*4),.15,1500),t,.45)
def st_rag(D,Wt,d,bpm,ch,p):   # 1903: bouncy saloon piano on an old record
    B=60/bpm; n=int(np.ceil(d/(B/4)-1e-6)); X=np.zeros_like(D); CH=((36,(52,55,60)),(33,(49,55,57)),(38,(50,54,57,60)),(31,(53,55,59)),(36,(52,55,60)),(40,(52,56,59,62)),(41,(53,57,60)),(31,(53,55,59)))
    ME=((76,0),(75,1),(76,2),(72,3),(79,5),(76,6)),((73,0),(76,2),(79,3),(81,5),(79,6)),((78,0),(81,2),(84,3),(81,5),(78,6)),((79,0),(77,1),(74,3),(71,5),(74,6)),((76,0),(79,2),(84,3),(83,4),(84,6)),((80,0),(83,2),(86,3),(83,5),(80,6)),((81,0),(84,2),(81,3),(77,5),(81,6)),((79,0),(83,1),(86,3),(83,5),(79,6))
    sl=p.get('slow',0)
    for i in range(n):
        t=i*B/4; s=i%8; bar=i//8; r_,no=CH[bar%8]
        if s in (0,4): m=r_ if s==0 else r_+(7 if r_<38 else -5); put(X,piano(m,B*.5,1.),t,.42); put(X,piano(m+12,B*.5,1.),t,.26)
        if s in (2,6): [put(X,piano(m,B*.3,1.),t,.20) for m in no]
        if not sl:
            for m,q in ME[bar%8]:
                if q==s: put(X,piano(m,B*.35,1.),t+.004,.40); put(X,piano(m+12,B*.3,1.),t,.16)
        if p.get('tap') and s in (0,2,4,6): put(X,tick(),t,.10 if s%4 else .2)
    t=np.arange(len(X))/SR; wow=(np.sin(2*np.pi*.9*t)*.0016+np.sin(2*np.pi*6.3*t)*.00022)*SR; X=np.interp(np.arange(len(X))+wow,np.arange(len(X)),X); X=filt(filt(X,[230,3600],'band'),1500,'low',1)*.9+filt(X,[230,3600],'band')*.6; X=np.tanh(X*1.3)
    r=np.random.default_rng(4); k=int(d*26); cr=np.zeros_like(X); idx=r.integers(0,int(d*SR),k); cr[idx]=r.exponential(.35,k)*r.choice([-1,1],k); cr=filt(cr,[900,6000],'band')*1.2; hs=filt(ns(3,len(X)),[1500,7000],'band')*.0055; e=(np.arange(len(X))<d*SR); D+=X*1.25+(cr+hs)*e; Wt+=X*.10
def st_swing(D,Wt,d,bpm,ch,p):   # 1941: walking bass, brushes, cool chords
    B=60/bpm; n=int(np.ceil(d/B-1e-6)); L=p.get('L',{'bs','rd','pn'}); CH=((38,(53,57,60,64)),(43,(53,58,62,65)),(38,(53,57,60,64)),(33,(49,55,58,61))); WK=((0,3,7,9),(0,3,7,10),(12,9,7,3),(0,4,7,1)); sw=B*2/3
    for i in range(n):
        t=i*B; s=i%4; bar=i//4; r_,no=CH[bar%4]
        if 'bs' in L: put(D,upright(r_+WK[bar%4][s],B*.92),t,.50); put(Wt,upright(r_+WK[bar%4][s],B*.92),t,.05)
        if 'rd' in L: put(D,ride(),t,.30); s%2==1 and put(D,ride(),t+sw,.20); s%2==1 and put(D,hat(),t,.12); put(D,brush(),t,.22 if s%2 else .12)
        if 'pn' in L and ((bar%2==0 and s==0) or (bar%2==1 and s==2)):
            for m in no: x=piano(m,B*.5,.8); put(D,x,t+sw,.17); put(Wt,x,t+sw,.14)
        if 'hn' in L and bar%2==0 and s in (0,2): m=(69,65)[s//2] if bar%4==0 else (67,64)[s//2]; x=horns((m,),B*1.1,1500); put(D,x,t+(sw if s==0 else 0),.30); put(Wt,x,t+(sw if s==0 else 0),.35)
        if 'kk' in L and s%2==0: put(D,kick(),t,.16)
def st_funk(D,Wt,d,bpm,ch,p):   # 1973: clav, rubber bass, tight drums
    B=60/bpm; n=int(np.ceil(d/(B/4)-1e-6)); L=p.get('L',{'cl','bs','dr','ep'}); CH=((40,(52,55,59,62)),(40,(52,55,59,62)),(45,(49,55,57,61)),(45,(49,55,57,61)))
    for i in range(n):
        t=i*B/4; s=i%16; bar=i//16; r_,no=CH[bar%4]; t+=B*.035 if s%2 else 0
        if 'cl' in L and s in (0,2,3,5,6,8,10,11,13,14,15): a=s in (0,3,6,10,13); m=(no[0]+12 if s%3 else no[3])+(0 if s%5 else 12); put(D,clav(m,B*.14 if not a else B*.24),t,.30 if a else .14); put(D,clav(m-5 if a else m,B*.14),t,.14 if a else .07)
        if 'bs' in L:
            q={0:0,3:12,5:10,6:12,8:0,10:3,11:4 if r_==45 else 5,14:7}.get(s)
            if q is not None: put(D,saw(r_-12+q,B*(.38 if s else .6),260,900,.07),t,.62); put(D,bass(r_-12+q,B*.4),t,.18)
        if 'dr' in L:
            if s in (0,3,8,10) or (bar%2 and s==7): put(D,kick(),t,.40 if s in(0,8) else .26)
            if s in (4,12): put(D,snap(),t,.42); put(D,msnare(.4),t,.10); put(Wt,snap(),t,.14)
            if s in (7,9,15): put(D,snap(),t,.07)
            put(D,hat(),t,.14 if s%4==0 else .08 if s%2==0 else .05); s==14 and put(D,ohat(),t,.14)
        if 'ep' in L and s in (0,7): x=epiano([m+12 for m in no],B*(1.0 if s==0 else .5)); put(D,x,t,.22); put(Wt,x,t,.20)
        if 'br' in L and bar%4==3 and s in (8,10,11,14): x=brass([m+12 for m in no],B*.3,3400); put(D,x,t,.36); put(Wt,x,t,.2)
def st_synth(D,Wt,d,bpm,ch,p):   # 1984: arpeggio, gated snare, saw bass
    B=60/bpm; n=int(np.ceil(d/(B/4)-1e-6)); L=p.get('L',{'bs','arp','dr','pad'}); ch=ch or Am
    for i in range(n):
        t=i*B/4; s=i%16; bar=i//16; r_,no=ch[bar%len(ch)]; left=d-t
        if 'bs' in L and s%2==0: put(D,saw(r_ if s%4==0 else r_+12 if s%8==6 else r_,B*.40,420,1400,.08),t,.55); s%8==0 and put(D,bass(r_,B*.9),t,.18)
        if 'arp' in L: m=no[(0,1,2,3,2,1,3,2)[i%8]]+(12 if (i//8)%2 else 12); x=saw(m,B*.22,1300,3800,.07,.05); put(D,x,t,.20); put(Wt,x,t,.20); put(D,x,t+B*.75,.07)
        if 'dr' in L: s in (0,8,10) and put(D,kick(),t,.44); s in (4,12) and (put(D,gsnare(),t,.44),put(Wt,gsnare(),t,.14)); s%2==0 and put(D,hat(),t,.13)
        if 'dr' in L and bar%4==3 and s>=12: put(D,quads(s-12),t,.30); put(Wt,quads(s-12),t,.18)
        if 'pad' in L and s==0: put(Wt,strings(tuple(m+0 for m in no)+(no[3]+12,),min(left,B*4),.25,1900),t,.62)
        if 'led' in L and s in (0,6,12): m=no[(3,2,1)[(0,6,12).index(s)]]+12; x=saw(m,B*(1.3 if s<12 else .9),1500,1800,.3,.09); put(D,x,t,.24); put(Wt,x,t,.30)
def st_low(D,Wt,d,bpm,ch,p):   # tension: low strings, clock, heartbeat, piano, bass
    B=60/bpm; i=0; L=p.get('L',{'low','tik'}); bars=p.get('bars',1); ch=ch or Dk
    while i*B<d-.05:
        t=i*B; q=i%4; c=ch[(i//(4*bars))%len(ch)]; r_=c[0]; no=c[1]; left=d-t
        if q==0 and (i//4)%bars==0:
            e=min(B*4*bars,left)
            if 'str' in L: put(Wt,strings(tuple(no),e,min(.9,e*.4),1100),t,.62)
            if 'low' in L: put(Wt,strings((r_,r_+12),e,min(.9,e*.4),420),t,.80)
            if 'hi' in L: put(Wt,strings((no[2]+12,no[3]+12),e,min(1.2,e*.4),2100),t,.34)
        if 'pno' in L:
            for h,(j,v) in enumerate(((0,.9),(2,.6)) if q%2==0 else ((1,.65),(3,.75))): x=piano(no[j],B*1.4,.7); put(D,x,t+h*B/2,.30*v); put(Wt,x,t+h*B/2,.22*v)
        if 'slow' in L and q in (0,2):
            if q==0: x=piano(r_+12,B*3,.6); put(D,x,t,.30); put(Wt,x,t,.24)
            m=(no[3] if (i//4)%2==0 else no[2])+12 if q==0 else no[1]+12; x=piano(m,B*2.2,.6); u=t+(B/2 if q==2 else 0); put(D,x,u,.30); put(Wt,x,u,.32)
        if 'pul' in L: [put(D,bass(r_,B*.42),t+h*B/2,.20 if (q or h) else .30) for h in range(2)]
        if 'spc' in L: [put(D,spic((no[0],no[1 if h%2==0 else 2]),B*.25),t+h*B/2,.9 if h==0 and q==0 else .6) or put(Wt,spic((no[0],no[1 if h%2==0 else 2]),B*.25),t+h*B/2,.4) for h in range(2)]
        if 'bas' in L and q==0: put(D,bass(r_,B*2.6),t,.34)
        if 'bas' in L and q==2: put(D,bass(r_,B*1.2),t+B/2,.24)
        if 'kik' in L and q in (0,2): put(D,kick(),t,.52)
        if 'kik' in L and q==3: put(D,kick(),t+B/2,.30)
        if 'hrt' in L and q in (0,2): put(D,kick(),t,.30); put(D,kick(),t+.21,.16)
        if 'snp' in L and q in (1,3): put(D,snap(),t,.20); put(Wt,snap(),t,.10)
        if 'hat' in L: [put(D,hat(),t+h*B,.10 if h else .14) for h in (0,.5)]
        if 'tik' in L: [put(D,tick(),t+h*B,.12 if h==0 else .06) for h in (0,.5)]
        i+=1
def st_soul(D,Wt,d,bpm,ch,p):   # dusty soul: electric piano, upright bass, lazy drums, like a record sampled off an old tape
    B=60/bpm; n=int(np.ceil(d/(B/4)-1e-6)); L=p.get('L',{'ep','ub','dr'}); ch=ch or SL; sw=B*.055
    for i in range(n):
        t=i*B/4+(sw if i%2 else 0); s=i%16; bar=i//16; r_,no=ch[bar%len(ch)]; left=max(.1,d-t)
        if 'ep' in L and s in (0,7,10): x=epiano(no,min(left,B*(1.6 if s==0 else .6 if s==7 else 1.3))); put(D,x,t,.42 if s==0 else .28); put(Wt,x,t,.30)
        if 'pd' in L and s==0: x=epiano(no,min(left,B*3.6)); put(D,x,t,.40); put(Wt,x,t,.42)
        if 'ub' in L:
            q={0:0,6:0,8:7,11:12,14:10}.get(s) if bar%2==0 else {0:0,3:12,6:7,10:5,14:-2}.get(s)
            if q is not None: put(D,upright(r_+q,min(left,B*(.9 if s in(0,8) else .55))),t,.52)
        if 'dr' in L:
            if s in (0,7,10) or (bar%2 and s==3): put(D,kick(),t,.44 if s==0 else .30)
            if s in (4,12): put(D,snap(),t,.36); put(D,msnare(.3),t,.16); put(Wt,snap(),t,.16)
            if s in (9,15): put(D,snap(),t,.06)
            if s%2==0: put(D,hat(),t,.13 if s%4==0 else .09)
            if s==14 and bar%2: put(D,ohat(),t,.12)
        if 'br' in L and s%4==0: put(D,brush(),t,.20 if s%8 else .12); s in (0,8) and put(D,ride(),t,.12)
        if 'pn' in L and s in (2,5,8,13): m=no[(3,2,3,1)[(2,5,8,13).index(s)]]+12+(0 if bar%4<3 else 2*(s==8)); x=piano(m,B*.9,.75); put(D,x,t,.26); put(Wt,x,t,.30)
        if 'hn' in L and s in (0,10): x=horns((no[1]+12,no[3]+12) if s==0 else (no[2]+12,no[3]+12),min(left,B*(2.1 if s==0 else 1.1)),2100); put(D,x,t,.36); put(Wt,x,t,.34)
        if 'str' in L and s==0: put(Wt,strings(tuple(m+12 for m in no),min(left,B*4),.5,1700),t,.50)
def st_drone(D,Wt,d,bpm,ch,p): x=strings(p.get('ms',(38,45)),max(.2,d-.3),.12,380)[:int(d*SR)]; put(Wt,x,0,1.); put(D,x,0,.5)
ST={k[3:]:v for k,v in list(globals().items()) if k.startswith('st_')}
def one(a_):   # render one piece -> (start sample, stereo), already levelled
    st,a,b,bpm,ch,g,p=a_; d=b-a; n=int((d+3)*SR); D=np.zeros(n); Wt=np.zeros(n); ST[st](D,Wt,d,bpm,ch,p); rl=p.get('tail',.10); k=int(d*SR); f=int(rl*SR); D[k:k+f]*=np.linspace(1,0,f)[:len(D[k:k+f])]; D[k+f:]=0; f2=int(p.get('wt',.9)*SR); Wt[k:k+f2]*=np.linspace(1,0,f2)[:len(Wt[k:k+f2])]**2; Wt[k+f2:]=0
    q=int(2.6*SR); t=np.arange(q)/SR; ir=lambda s:filt(ns(s,q),[220,5200],'band')*np.exp(-t/p.get('room',.62))*np.clip(t/.012,0,1); L_,R_=[fftconvolve(Wt,ir(s))[:n]*.020 for s in (11,12)]; o=np.stack([filt(D+Wt*.45+L_,32,'high'),filt(D+Wt*.45+R_,32,'high')],1)
    if p.get('fin'): z=int(p['fin']*SR); o[:z]*=np.linspace(0,1,z)[:,None]
    x=filt(o[:k].mean(1),[150,6000],'band'); r=np.sqrt((x**2).mean())+1e-9; x2=filt(o[:k].mean(1),150); r2=np.sqrt((x2**2).mean())+1e-9; G=g*min(.085/r,.17/r2); o=np.tanh(o*G*1.25)/1.25; return int(a*SR),o.astype(np.float32),(round(20*np.log10(r),1),round(20*np.log10(r2),1))
def sec(st,a,b,bpm=90,ch=None,g=1.,tr=0,**p): ch=tr_(ch,tr) if ch and tr else ch; return (st,float(a),float(b),bpm,ch,g,p)
def build(S,TOT,out,hits=(),ups=(),cuts=()):   # cuts: (t0,t1) silence, the room still rings a little
    N=int(TOT*SR)+SR; M=np.zeros((N,2),np.float32); S=[s for s in S if s[2]-s[1]>.15]
    with Pool(int(os.environ.get('NP','2'))) as po:
        for s,(i,o,r) in zip(S,po.imap(one,S)): m=min(len(o),N-i); M[i:i+m]+=o[:m]; print(f'{s[0]:6s} {s[1]:6.1f}-{s[2]:6.1f}',r,flush=True)
    for a,b in cuts:
        i,j=int(a*SR),int(b*SR); f=int(.35*SR); e=np.ones(j-i); e[:]=0; q=min(f,j-i); e[:q]=np.linspace(1,0,q)**3*.5; M[i:j]*=e[:,None]
    for t,g in hits: x=boom()*g*.34; i=int(t*SR); m=min(len(x),N-i); M[i:i+m]+=x[:m,None]
    for t,d_,g in ups: x=rise(d_)*g; i=int((t-d_)*SR); M[i:i+len(x)]+=x[:,None]
    z=int(TOT*SR); f=int(2.2*SR); M[z-f:z]*=np.linspace(1,0,f)[:,None]; M=M[:z]; np.save(out,M); print(out,len(M)/SR,'peak',round(float(np.abs(M).max()),2)); return M
