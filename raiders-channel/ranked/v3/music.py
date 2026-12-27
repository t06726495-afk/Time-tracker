# music.py: my own soundtrack, made from scratch (no samples): tense bed for 8 to 2, silence, then the drop on "speed"
import numpy as np,json,scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; WD=json.load(open('words.json')); nm=lambda s:s.lower().strip('.,?!:'); sec=lambda k:[x for x in WD if x[3]==k][0][1]
def w(s,t,n=0): return [x for x in WD if x[3]==s and nm(x[0])==t][n][1]
LE=[x for x in WD if x[3]=='E'][-1][2]; END=LE+8.75; N=int(END*SR)+SR; rng=np.random.default_rng(2)
def filt(x,f,kind='low',o=2): return sosfilt(butter(o,f,kind,fs=SR,output='sos'),x)
def env(n,a,d): t=np.arange(n)/SR; return np.clip(t/a,0,1)*np.exp(-t/d)
def hz(m): return 440*2**((m-69)/12)
def kick(d=.28,f0=125,f1=46): t=np.arange(int(d*SR))/SR; f=f1+(f0-f1)*np.exp(-t*34); return np.tanh(1.8*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t/.11)
def clap(): n=int(.22*SR); x=filt(rng.normal(0,1,n),[900,6500],'band'); e=sum(np.where(np.arange(n)/SR>=o,np.exp(-(np.arange(n)/SR-o)/(.012 if o<.02 else .06)),0) for o in (0,.011,.022)); return x*e*.6
def hat(d=.035): n=int(.12*SR); return filt(rng.normal(0,1,n),7500,'high')*env(n,.0008,d)*.5
def pluck(m,d=.32,b=1500):
    n=int(d*2.6*SR); t=np.arange(n)/SR; f=hz(m); x=sum(np.sin(2*np.pi*f*k*t)/k**1.25*np.exp(-t*k*1.6/d) for k in range(1,9)); return filt(x,b)*np.clip(t/.003,0,1)*.5
def bass(m,d,drive=2.2): n=int(d*SR); t=np.arange(n)/SR; f=hz(m); x=np.tanh(drive*(np.sin(2*np.pi*f*t+.9*np.exp(-t*30))+.18*np.sin(4*np.pi*f*t))); return x*np.clip(t/.004,0,1)*np.clip((d-t)/.05,0,1)*np.exp(-t/(d*1.1))
def pad(ms,d):
    n=int(d*SR); t=np.arange(n)/SR; x=np.zeros(n)
    for m in ms:
        for dt in (-.07,.06): f=hz(m+dt); x+=2*((t*f+rng.random())%1)-1
    return filt(x,650)*np.clip(t/.5,0,1)*np.clip((d-t)/.5,0,1)*.12
def add(b,x,t,g): i=int(t*SR); j=min(len(b),i+len(x)); 
def put(b,x,t,g=1.):
    i=int(t*SR)
    if i<0 or i>=len(b): return
    j=min(len(b),i+len(x)); b[i:j]+=x[:j-i]*g
dry=np.zeros(N); wet=np.zeros(N); KS=[]
# ---- bed: 100 bpm, D minor, one more layer every couple of ranks
CUT=sec('1')-.02; B=.6; ch=[(38,(50,57,62,65)),(34,(46,53,58,62)),(31,(43,50,58,62)),(33,(45,52,57,61))]; arp=[0,2,3,2,1,2,3,1]
P=lambda p:[x for x in WD if x[4]==p][0][1]   # start of a script piece
QUIET=[(P('8.2'),sec('7')),(P('7.1'),P('7.2')),(P('6.1'),P('6.1')+9.2),(P('5.3'),P('5.3')+5.5),(P('4.5'),P('4.5')+8.2),(P('3.3'),P('3.3')+7.3),(P('2.4'),sec('1'))]   # breakdowns: drums drop out under the turn in each story
KEY={8:0,7:0,6:-2,5:0,4:3,3:-2,2:0}   # the bed changes key with the ranks
rank=lambda t:next((k for k in range(2,9) if t>=sec(str(k))),8)
def lv(t): L=2 if t<sec('8') else 1 if t<sec('6') else 2 if t<sec('4') else 3 if t<sec('2') else 4; return 0 if any(a-.05<=t<b-.6 for a,b in QUIET) else L
K_,C_,H_=kick(),clap(),hat(); b=0
while b*B<CUT:
    t=b*B; L=lv(t); tr=KEY[rank(t)]; c=ch[(b//4)%4]; c=(c[0]+tr,tuple(m+tr for m in c[1]))
    if b%4==0: put(wet,pad(c[1],B*4+.4),t,.55); put(dry,bass(c[0],B*1.7),t,.30)
    if b%4==2: put(dry,bass(c[0],B*.8),t+B*.5,.20)
    for h in range(2):
        m=c[1][arp[(b%4)*2+h]]; g=(.20,.24,.28,.32,.36)[L]; x=pluck(m,.22,(900,1100,1400,1800,2300)[L]); put(dry,x,t+h*B/2,g); put(wet,x,t+h*B/2,g*.5)
    if L>=1 and b%2==0: put(dry,K_,t,.50); KS.append(t)
    if L>=2 and b%4==2: put(dry,C_,t,.20); put(wet,C_,t,.12)
    if L>=3:
        for h in range(2): put(dry,H_,t+h*B/2,.14 if h else .08)
    if L>=4:
        for h in (.25,.75): put(dry,H_,t+h*B,.07)
        if b%4==3: put(dry,K_,t+B/2,.38)
    b+=1
n0=int(CUT*SR); f=int(.03*SR); dry[n0-f:n0]*=np.linspace(1,0,f); dry[n0:]=0; wet[n0:]=0
# ---- reverse swell in the silence, then the drop
T1=w('1','speed'); n=int(.62*SR); t=np.arange(n)/SR; sw=filt(rng.normal(0,1,n),[500,7000],'band')*(t/t[-1])**3.2; put(dry,sw,T1-.62,.34)
n=int(1.8*SR); t=np.arange(n)/SR; boom=np.tanh(2.5*np.sin(2*np.pi*(38*t+ 9*(1-np.exp(-t*9)))))*np.exp(-t/.55); cr=filt(rng.normal(0,1,n),3500,'high')*np.exp(-t/.5); put(dry,boom,T1,.9); put(dry,cr,T1,.16); put(wet,cr,T1,.12)
# ---- number one: 150 bpm half-time
B2=.4; Q1,Q2=P('1.3'),P('1.5'); Q0=P('1.1'); Q3=P('1.8'); TE=sec('E'); rf=[(38,62),(38,65),(34,58),(36,60)]; mel=[74,None,77,None,76,74,None,69,70,None,74,None,72,70,None,69]; b=0
def soft(t): return Q0-.03<=t<P('1.2')-.03 or Q1-.03<=t<Q2-.03 or P('1.6')-.03<=t<P('1.7')-.03 or Q3-.03<=t<P('1.9')-.03
while T1+b*B2<TE-.02:
    t=T1+b*B2; q=b%8; bar=(b//8)%4; r_=rf[bar][0]; s=soft(t)
    if q==0: put(wet,pad((rf[bar][1],rf[bar][1]+3 if bar in (0,1) else rf[bar][1]+4,rf[bar][1]+7),B2*8+.3),t,.40)
    x=mel[(b)%16]
    if x: y=pluck(x,.30,900 if s else 3200); put(dry,y,t,.20 if s else .26); put(wet,y,t,.20)
    if s:
        if q in (0,4): put(dry,bass(r_,B2*2.2),t,.26)
    else:
        if q in (0,3): put(dry,K_,t,.72); put(dry,bass(r_-0,B2*(2.6 if q==0 else 1.0)),t,.46); KS.append(t)
        if q==6: put(dry,K_,t+B2/2,.55); put(dry,bass(r_,B2*1.2),t+B2/2,.34)
        if q==4: put(dry,C_,t,.42); put(wet,C_,t,.25)
        for h in range(4 if q==7 else 2): put(dry,H_,t+h*B2/(4 if q==7 else 2),.17 if h%2==0 else .10)
    b+=1
put(dry,boom,Q2,.6); put(dry,cr,Q2,.10); put(wet,cr,Q2,.08); n0=int(TE*SR); dry[n0:]*=0; put(dry,boom,TE,.8); put(dry,cr,TE,.12); put(wet,pad((50,57,62,65),3.0),TE,.8)
# end screen: a short groove under the question
b=0
while LE+.35+b*B2<END-.9:
    t=LE+.35+b*B2; q=b%8; bar=(b//8)%4; x=mel[b%16]
    if q==0: put(wet,pad((rf[bar][1],rf[bar][1]+3 if bar in (0,1) else rf[bar][1]+4,rf[bar][1]+7),B2*8+.3),t,.40)
    if x: y=pluck(x,.30,2600); put(dry,y,t,.24); put(wet,y,t,.20)
    if q in (0,3): put(dry,K_,t,.62); put(dry,bass(rf[bar][0],B2*(2.6 if q==0 else 1.0)),t,.40)
    if q==4: put(dry,C_,t,.36); put(wet,C_,t,.22)
    put(dry,H_,t,.14); b+=1
n1=int((END-1.6)*SR); f=np.clip((END*SR-np.arange(n1,N))/(1.6*SR),0,1); dry[n1:]*=f; wet[n1:]*=f
n=int(1.6*SR); t=np.arange(n)/SR; ir=lambda s:filt(np.random.default_rng(s).normal(0,1,n),[250,6000],'band')*np.exp(-t/.38)*np.clip(t/.008,0,1); L,R=[fftconvolve(wet,ir(s))[:N]*.020 for s in (11,12)]
gate=np.ones(N); g0,g1=int((CUT+.25)*SR),int(T1*SR); gate[g0:g1]=0; gate[int(CUT*SR):g0]=np.linspace(1,0,g0-int(CUT*SR)); M=np.stack([dry+wet*.35+L*gate,dry+wet*.35+R*gate],1); M=np.stack([filt(M[:,i],38,'high') for i in (0,1)],1); M/=np.abs(M).max(); M=np.tanh(M*1.6)/np.tanh(1.6)
np.save('music.npy',M[:int(END*SR)].astype(np.float32)); wf.write('music.wav',SR,(M[:int(END*SR)]*.8).astype(np.float32)); r=lambda a,b:20*np.log10(np.sqrt((M[int(a*SR):int(b*SR)]**2).mean())+1e-9); print('levels dB intro %.1f'%r(0,28),*['r%d %.1f'%(k,r(sec(str(k)),sec(str(k))+18)) for k in range(8,1,-1)],'hush %.1f drop %.1f soft %.1f sb54 %.1f end %.1f'%(r(T1-.8,T1-.65),r(T1,T1+8),r(Q1,Q2),r(Q2,TE),r(TE+6,END-2)))
