# music.py: my own soundtrack made from scratch (no samples): piano, strings, bass and light drums; every story has its own mood and the music gets out of the way for the heavy parts
import numpy as np,sys
from scipy.signal import butter,sosfilt,fftconvolve
from plan import w,s0,e0,TOT,END
SR=48000; N=int(TOT*SR); rng=np.random.default_rng(2)
filt=lambda x,f,kind='low',o=2: sosfilt(butter(o,f,kind,fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12); C={}
def memo(k,f):
    if k not in C: C[k]=f()
    return C[k]
def put(b,x,t,g=1.):
    i=int(t*SR)
    if i<0 or i>=len(b): return
    j=min(len(b),i+len(x)); b[i:j]+=x[:j-i]*g
def piano(m,d,v=1.):   # struck string: stretched overtones that die at different speeds, plus a soft hammer
    def mk():
        n=int(min(5.,d*1.6+1.2)*SR); t=np.arange(n)/SR; f=hz(m); x=np.zeros(n)
        for k in range(1,13):
            fk=f*k*np.sqrt(1+.00035*k*k)
            if fk>9000: break
            x+=np.sin(2*np.pi*fk*t+.7*k)*(1/k**(1.35+.5*(1-v)))*(.7*np.exp(-t*(1.1+.55*k)*(f/260)**.35)+.3*np.exp(-t*(.35+.18*k)))
        x+=filt(np.random.default_rng(m).normal(0,1,n),[300,2200],'band')*np.exp(-t/.012)*.10; return x*np.clip(t/.002,0,1)*np.clip((n/SR-t)/.4,0,1)*np.where(t>d*1.3,np.exp(-(t-d*1.3)*3.2),1)
    return memo(('p',m,round(d,2),v),mk)
def strings(ms,d,a=.9,cut=1100):   # slow bowed pad
    def mk():
        n=int((d+.9)*SR); t=np.arange(n)/SR; x=np.zeros(n); r=np.random.default_rng(sum(ms))
        for m in ms:
            for dt in (-.09,-.03,.04,.10): f=hz(m+dt); vib=.0035*np.sin(2*np.pi*(4.6+r.random())*t+r.random()*6); ph=np.cumsum(f*(1+vib))/SR+r.random(); x+=2*(ph%1)-1
        return filt(x,cut)*np.clip(t/a,0,1)**1.3*np.clip((d+.9-t)/.9,0,1)*.075
    return memo(('s',ms,round(d,2),a,cut),mk)
def bass(m,d): return memo(('b',m,round(d,2)),lambda:(lambda t:np.tanh(1.7*(np.sin(2*np.pi*hz(m)*t+.7*np.exp(-t*26))+.22*np.sin(4*np.pi*hz(m)*t)))*np.clip(t/.006,0,1)*np.clip((d-t)/.08,0,1)*np.exp(-t/(d*1.2)))(np.arange(int(d*SR))/SR))
def kick(): return memo('k',lambda:(lambda t:np.tanh(1.7*np.sin(2*np.pi*np.cumsum(44+78*np.exp(-t*32))/SR))*np.exp(-t/.13))(np.arange(int(.34*SR))/SR))
def snap(): return memo('c',lambda:(lambda t:filt(np.random.default_rng(5).normal(0,1,len(t)),[1100,6000],'band')*(np.exp(-t/.05)+.6*np.exp(-np.abs(t-.012)/.004))*.5)(np.arange(int(.25*SR))/SR))
def hat(): return memo('h',lambda:(lambda t:filt(np.random.default_rng(6).normal(0,1,len(t)),7800,'high')*np.exp(-t/.03)*.42)(np.arange(int(.12*SR))/SR))
def tick(): return memo('t',lambda:(lambda t:(np.sin(2*np.pi*2100*t)+.5*np.sin(2*np.pi*3350*t))*np.exp(-t/.010)*.30)(np.arange(int(.08*SR))/SR))
def boom(): return memo('bm',lambda:(lambda t:np.tanh(2.2*np.sin(2*np.pi*(36*t+8*(1-np.exp(-t*8)))))*np.exp(-t/.7))(np.arange(int(2.4*SR))/SR))
def rise(d): t=np.arange(int(d*SR))/SR; return filt(rng.normal(0,1,len(t)),[400,5000],'band')*(t/d)**3
dry=np.zeros(N); wet=np.zeros(N)
Dm=((38,(50,57,62,65)),(34,(46,53,58,62)),(41,(53,57,60,65)),(36,(48,55,60,64)))          # Dm Bb F C
Am=((33,(45,52,57,60)),(41,(53,57,60,65)),(36,(48,55,60,64)),(43,(50,55,59,62)))          # Am F C G
Dk=((38,(50,57,62,65)),(38,(50,56,62,65)),(34,(46,53,58,62)),(33,(45,52,57,61)))          # darker
Hp=((41,(53,57,60,65)),(43,(55,59,62,67)),(45,(57,60,64,69)),(41,(53,57,60,65)))          # F G Am F, hopeful
Mj=((36,(48,55,60,64)),(43,(50,55,59,62)),(45,(52,57,60,64)),(41,(53,57,60,65)))          # C G Am F
def seg(a,b,bpm,ch,L,g=1.,tr=0,mel=None,bars=1):   # L: set of layers
    B=60/bpm; i=0; e=b-.02; D=np.zeros(int((b-a+6)*SR)); Wt=np.zeros_like(D)
    while i*B<b-a-.05:
        t=i*B; q=i%4; c=ch[(i//(4*bars))%len(ch)]; r_=c[0]+tr; no=[m+tr for m in c[1]]; left=b-a-t
        if q==0 and (i//4)%bars==0:
            d=min(B*4*bars,left)
            if 'str' in L: put(Wt,strings(tuple(no),d,min(.9,d*.4),1100),t,.62)
            if 'low' in L: put(Wt,strings((r_,r_+12),d,min(.9,d*.4),420),t,.80)
            if 'hi' in L: put(Wt,strings((no[2]+12,no[3]+12),d,min(1.2,d*.4),2100),t,.34)
        if 'pno' in L:   # broken chord
            for h,(j,v) in enumerate(((0,.9),(2,.6)) if q%2==0 else ((1,.65),(3,.75))): x=piano(no[j]+(12 if 'pup' in L else 0),B*1.4,.7); put(D,x,t+h*B/2,.30*v); put(Wt,x,t+h*B/2,.22*v)
        if 'slow' in L and q in (0,2):   # single sad notes over a low one
            if q==0: x=piano(r_+12,B*3,.6); put(D,x,t,.30); put(Wt,x,t,.24)
            m=no[3] if (i//4)%2==0 else no[2]; m=m+12 if q==0 else no[1]+12; x=piano(m,B*2.2,.6); put(D,x,t+(B/2 if q==2 else 0),.30); put(Wt,x,t+(B/2 if q==2 else 0),.32)
        if 'pul' in L:
            for h in range(2): put(D,bass(r_,B*.42),t+h*B/2,.20 if (q or h) else .30)
        if 'bas' in L and q in (0,): put(D,bass(r_,B*2.6),t,.34)
        if 'bas' in L and q==2: put(D,bass(r_,B*1.2),t+B/2,.24)
        if 'kik' in L and q in (0,2): put(D,kick(),t,.52); 
        if 'kik' in L and q==3: put(D,kick(),t+B/2,.30)
        if 'hrt' in L and q in (0,2): put(D,kick(),t,.30); put(D,kick(),t+.21,.16)
        if 'snp' in L and q in (1,3): put(D,snap(),t,.20); put(Wt,snap(),t,.10)
        if 'hat' in L:
            for h in (0,.5): put(D,hat(),t+h*B,.10 if h else .14)
        if 'tik' in L:
            for h in (0,.5): put(D,tick(),t+h*B,.12 if h==0 else .06)
        i+=1
    f=int(.12*SR); n0=int((b-a)*SR); D[n0:n0+f]*=np.linspace(1,0,f); D[n0+f:]=0; h=int(1.4*SR); Wt[n0:n0+h]*=np.linspace(1,0,h)**2; Wt[n0+h:]=0; put(dry,D,a,g); put(wet,Wt,a,g)
hit=lambda t,g=.55:(put(dry,boom(),t,g),put(wet,boom(),t,g*.3))
up=lambda t,d=1.2,g=.10:put(dry,rise(d),t-d,g)
X=lambda k:e0(k)+.32-.05   # when a title card lands
T7,T6,T5,T4,T3=X('O1'),X('75'),X('65'),X('56'),X('45'); T2=e0('37')+.30; T1_=e0('26')+.35
# opening
seg(0,s0('O1'),92,Dk,{'low','str','pul','tik','hrt'},1.35); seg(s0('O1'),w('O1','And'),92,Dm,{'low','str','pul','tik','kik'},1.); seg(w('O1','And'),T7,92,Dk,{'low','tik','pul'},1.2); hit(0,.3); up(T7)
# 7
hit(T7,.7); seg(T7,s0('73'),100,Dm,{'str','pul','kik','hat','pno'},.92); hit(s0('73'),.45); seg(s0('73'),w('74','The',1),84,Dk,{'low','pno','tik'},1.); seg(w('74','The',1),s0('75'),84,Dk,{'low','slow'},1.); seg(s0('75'),T6,84,Dk,{'low','pul','tik'},1.); up(T6)
# 6
hit(T6,.7); seg(T6,w('61','Prothro'),96,Am,{'str','pno','bas','hat'},.92); seg(w('61','Prothro'),s0('62'),96,Am,{'str','pno','bas','kik','snp','hat'},.92); seg(s0('62'),w('62','lands'),80,Dk,{'low','hrt'},1.); hit(w('62','breaks'),.55)
seg(s0('63'),w('64','But'),70,Am,{'slow','low'},1.); seg(w('64','But'),s0('65'),70,Dk,{'low','hrt','slow'},1.); seg(s0('65'),T5,84,Dk,{'low','pul','tik'},1.); up(T5)
# 5
hit(T5,.7); seg(T5,s0('51'),92,Dk,{'tik','bas','low'},.95,-2); seg(s0('51'),s0('53'),92,Dm,{'pul','kik','snp','hat','pno'},.88,-2); hit(s0('53'),.4); seg(s0('53'),s0('54'),92,Dk,{'low','tik','hrt'},1.,-2); seg(s0('54'),s0('55'),92,Dm,{'pno','bas','tik','low'},.92,-2); seg(s0('55'),w('55','Zero'),92,Dk,{'low','tik'},1.,-2); hit(w('55','Zero'),.6); seg(s0('56'),T4,84,Dk,{'low','pul','tik'},1.); up(T4)
# 4
hit(T4,.55); seg(T4,s0('42'),66,Am,{'slow','str'},1.,3); seg(s0('42'),w('42','The'),84,Am,{'pno','str','bas'},.95,3); seg(w('42','The'),s0('43'),66,Dk,{'slow','low'},1.); seg(s0('43'),s0('44'),66,Am,{'slow','low'},1.); seg(s0('44'),s0('45'),84,Mj,{'pno','str','hi','bas'},1.); seg(s0('45'),T3,84,Dk,{'low','pul','tik'},1.); up(T3)
# 3
hit(T3,.7); seg(T3,s0('31'),88,Dk,{'low','pul','hrt'},1.,-2); up(w('31','Ohio'),1.6,.13); hit(w('31','Ohio'),.5); seg(w('31','Ohio'),s0('32'),104,Dm,{'str','pul','kik','snp','hat','pno'},.90); hit(s0('32'),.4); seg(s0('32'),s0('34'),84,Dk,{'low','pno','tik'},1.); seg(s0('34'),s0('35'),92,Dm,{'pno','bas','kik','hat','low'},.88); seg(s0('35'),s0('36'),72,Dk,{'low','slow','hrt'},1.); seg(s0('36')+.6,w('36','And'),84,Mj,{'pno','str'},1.); seg(w('36','And'),s0('37'),84,Hp,{'pno','str','hi','bas','kik'},1.); seg(s0('37'),T2,84,Dk,{'low','pul','tik'},1.); up(T2)
# 2
hit(T2,.7); seg(T2,s0('22'),92,Am,{'str','pno','bas','kik','snp','hat'},.92,-2); seg(s0('22'),s0('23'),76,Dk,{'low','slow','tik'},1.); seg(s0('23'),s0('24'),92,Am,{'pno','bas','hat','kik','low'},.92,-2); seg(s0('24'),w('24','wrecked'),76,Dk,{'low','hrt'},1.); hit(w('24','wrecked'),.5); seg(w('24','Most'),w('25','Then'),70,Am,{'slow','low'},1.,-2); seg(w('25','Then'),w('25','he',2) if 0 else w('25','finally')-.18,88,Hp,{'pno','str','bas','kik'},.95); hit(w('25','finally')-.18,.5); seg(w('25','finally')-.18,s0('26'),88,Hp,{'pno','str','hi','bas','kik','snp','hat'},.95); seg(s0('26'),T1_-.3,66,Dk,{'low','tik'},1.)
# 1: piano and strings only
seg(T1_,s0('11'),60,Am,{'slow','low'},1.); seg(s0('11'),s0('13'),72,Mj,{'pno','str'},.95); seg(s0('13'),w('13','It')-.1,60,Am,{'low','slow'},.95); seg(s0('14'),w('14','They'),60,Am,{'slow','low'},1.); seg(w('14','spotlight')-.05,s0('15'),72,Hp,{'pno','str','hi','low'},1.15); seg(s0('15'),w('15','The',1),60,Mj,{'slow','str'},1.); seg(w('16','The'),s0('E0'),60,Mj,{'slow','str'},.95)
# ending
seg(s0('E0'),s0('E1'),80,Mj,{'pno','str','bas'},1.); hit(s0('E1'),.4); seg(s0('E1'),w('E1',"I'd"),88,Hp,{'pno','str','bas','kik'},.95); hit(w('E1',"I'd"),.5); seg(w('E1',"I'd"),END,88,Hp,{'pno','str','bas','kik','hat','snp'},.92); hit(END,.5); seg(END,TOT-.4,88,Hp,{'pno','str','hi','bas','kik','snp','hat'},1.25)
n1=int((TOT-2.2)*SR); f=np.clip((TOT*SR-200-np.arange(n1,N))/(2.*SR),0,1); dry[n1:]*=f; wet[n1:]*=f
n=int(2.6*SR); t=np.arange(n)/SR; ir=lambda s:filt(np.random.default_rng(s).normal(0,1,n),[220,5200],'band')*np.exp(-t/.62)*np.clip(t/.012,0,1); L,R=[fftconvolve(wet,ir(s))[:N]*.020 for s in (11,12)]
hp=lambda x:filt(x,32,'high'); o=np.stack([hp(dry+wet*.45+L),hp(dry+wet*.45+R)],1); o/=np.percentile(np.abs(o),99.9); o=np.tanh(o*1.05)*.7; np.save('music.npy',o.astype(np.float32)); r=lambda a,b:round(float(20*np.log10(np.sqrt((o[int(a*SR):int(b*SR)]**2).mean())+1e-9)),1)
print('len',round(len(o)/SR,1),{k:r(a,b) for k,a,b in (('open',1,14),('7',28,58),('7b',60,85),('6',100,130),('6b',146,164),('5',186,220),('4',258,266),('4b',303,318),('3',349,364),('3b',428,437),('2',449,468),('2b',523,535),('1',545,551),('1b',592,601),('E',626,638),('end',655,665))})
