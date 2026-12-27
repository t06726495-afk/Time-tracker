# music.py: my own soundtrack for each Short, made from scratch (no samples). SK=B|J|M
import os,numpy as np,json,scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; WD=json.load(open(f"words_{os.environ['SK']}.json")); nm=lambda s:s.lower().strip('.,?!:'); sec=lambda k:[x for x in WD if x[3]==k][0][1]
def w(s,t,n=0): return [x for x in WD if x[3]==s and nm(x[0])==t][n][1]
END=WD[-1][2]+.42; N=int(END*SR)+SR; rng=np.random.default_rng(2)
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
SK=os.environ['SK']; dry=np.zeros(N); wet=np.zeros(N); P=lambda p:[x for x in WD if x[3]==p][0][1]
D={'B':w('hook','backwards') if SK=='B' else 0,'J':w('hook','never') if SK=='J' else 0,'M':w('hook','behind') if SK=='M' else 0}[SK]; TE=P('tease'); R=w('tease',{'B':'second','J':'fourth','M':"didn't"}[SK]); tr={'B':0,'J':3,'M':-2}[SK]; B=.4
rf=[(38,62),(34,58),(31,62),(33,60)] if SK=='J' else [(38,62),(38,65),(34,58),(36,60)]; mel={'B':[74,None,77,None,76,74,None,69,70,None,74,None,72,70,None,69],'J':[74,None,69,None,70,None,72,None,74,None,77,None,76,None,72,None],'M':[74,74,None,77,None,74,72,None,70,70,None,74,None,69,72,None]}[SK]
K_,C_,H_=kick(),clap(),hat(); n=int(1.8*SR); t=np.arange(n)/SR; boom=np.tanh(2.5*np.sin(2*np.pi*(38*t+9*(1-np.exp(-t*9)))))*np.exp(-t/.55); cr=filt(rng.normal(0,1,n),3500,'high')*np.exp(-t/.5)
def hit(t,g=1.): put(dry,boom,t,.8*g); put(dry,cr,t,.13*g); put(wet,cr,t,.10*g)
def swell(t,L=.6,g=.3): n=int(min(L,t)*SR); q=np.arange(n)/SR; put(dry,filt(rng.normal(0,1,n),[500,7000],'band')*(q/q[-1])**3.2,t-n/SR,g)
b=0
while D+(b-32)*B<END+.1:      # one grid for the whole Short, locked to the drop
    t=D+(b-32)*B; q=b%8; bar=(b//8)%4; r_=rf[bar][0]+tr; pre=t<D-.02; soft=TE-.05<=t<R-.05
    if t>=0:
        if q==0: put(wet,pad((rf[bar][1]+tr,rf[bar][1]+3+tr if bar in (0,1) else rf[bar][1]+4+tr,rf[bar][1]+7+tr),B*8+.3),t,.42)
        x=mel[b%16]
        if x: y=pluck(x+tr,.30,1000 if pre or soft else 3000); put(dry,y,t,.20 if pre or soft else .26); put(wet,y,t,.20)
        if pre or soft:
            if q in (0,4): put(dry,bass(r_,B*2.2),t,.28)
            if pre and q%2==0: put(dry,K_,t,.30)
        else:
            if q in (0,3): put(dry,K_,t,.72); put(dry,bass(r_,B*(2.6 if q==0 else 1.0)),t,.46)
            if q==6: put(dry,K_,t+B/2,.55); put(dry,bass(r_,B*1.2),t+B/2,.34)
            if q==4: put(dry,C_,t,.42); put(wet,C_,t,.25)
            for h in range(4 if q==7 else 2): put(dry,H_,t+h*B/(4 if q==7 else 2),.16 if h%2==0 else .10)
    b+=1
hit(0,.45); swell(D); hit(D); swell(R); hit(R); n=int(1.6*SR); t=np.arange(n)/SR; ir=lambda s:filt(np.random.default_rng(s).normal(0,1,n),[250,6000],'band')*np.exp(-t/.38)*np.clip(t/.008,0,1); L_,R_=[fftconvolve(wet,ir(s))[:N]*.020 for s in (11,12)]
M=np.stack([dry+wet*.35+L_,dry+wet*.35+R_],1); M=np.stack([filt(M[:,i],38,'high') for i in (0,1)],1); M/=np.abs(M).max(); M=np.tanh(M*1.6)/np.tanh(1.6); M=M[:int(END*SR)]; f=int(.12*SR); M[-f:]*=np.linspace(1,0,f)[:,None]
np.save(f'music_{SK}.npy',M.astype(np.float32)); r=lambda a,b:20*np.log10(np.sqrt((M[int(a*SR):int(b*SR)]**2).mean())+1e-9); print(SK,'music dB: hook %.1f body %.1f tease %.1f end %.1f'%(r(0,max(.4,D-.1)),r(D,TE),r(TE,R),r(R,END)))
