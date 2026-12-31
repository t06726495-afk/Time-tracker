# music2.py: music for the whole video with the new opening: story music comes from music.py (its old opening left out), the opening gets a fast beat of its own
import re,numpy as np
src=open('music.py').read(); L=src.split('\n'); L=[l for l in L if not l.startswith("seg(0,s0('O1')")]; assert len(L)==len(src.split('\n'))-1
import os; J_='\n'.join(L).replace("np.save('music.npy'","np.save('music_b.npy'")
exec(J_ if not os.path.exists('music_b.npy') else J_[:J_.index('X=lambda k')]+"\nn=int(2.6*SR); t=np.arange(n)/SR; ir=lambda s:filt(np.random.default_rng(s).normal(0,1,n),[220,5200],'band')*np.exp(-t/.62)*np.clip(t/.012,0,1); hp=lambda x:filt(x,32,'high')")
import plan_i as P
TI=P.TI; wi=P.w; D0=0
dry=np.zeros(int((TI+1)*SR)); wet=np.zeros_like(dry)
def brass(ms,d,cut=2600):   # short, loud stab
    def mk():
        n=int((d+.25)*SR); t=np.arange(n)/SR; x=np.zeros(n)
        for m in ms:
            for dt in (-.12,0,.11): x+=2*((hz(m+dt)*t+dt*3.1+.37*m)%1)-1
        env=np.clip(t/.008,0,1)*np.exp(-t/(d*.55))*np.clip((n/SR-t)/.05,0,1); return np.tanh(filt(x,[90,cut],'band')*.16*(1+.0*t))*env
    return memo(('br',tuple(ms),round(d,2)),mk)
def clap(): return memo('clp',lambda:(lambda t:filt(np.random.default_rng(9).normal(0,1,len(t)),[900,7500],'band')*(np.exp(-t/.07)+.8*np.exp(-np.abs(t-.010)/.003)+.7*np.exp(-np.abs(t-.022)/.003)))(np.arange(int(.3*SR))/SR))
def b808(m,d): return memo(('8',m,round(d,2)),lambda:(lambda t:np.tanh(2.6*np.sin(2*np.pi*np.cumsum(hz(m)*(1+1.6*np.exp(-t*38)))/SR))*np.clip(t/.003,0,1)*np.exp(-t/(d*.8))*np.clip((d-t)/.05,0,1))(np.arange(int(d*SR))/SR))
def beat(a,b,bpm,ch,g=1.,full=True):
    B=60/bpm; n=int(np.ceil((b-a)/(B/4)-1e-6)); A=np.zeros(int((b-a+3)*SR)); Wt=np.zeros_like(A)
    for i in range(n):   # sixteenths
        t=i*B/4; s=i%16; bar=i//16; r_,no=ch[bar%len(ch)]; left=b-a-t
        if s in (0,6,10): put(A,b808(r_-12 if r_>36 else r_,min(left,B*(1.4 if s!=6 else .9))),t,.20); put(A,kick(),t,.34)
        if s in (4,12) and full: put(A,clap(),t,.26); put(Wt,clap(),t,.10)
        if s%2==0: put(A,hat(),t,.17 if s%4==0 else .11)
        if s in (13,15) or (bar%2 and s in (7,)): put(A,hat(),t,.10)
        if s in (0,3,6,11): x=brass([no[0],no[1],no[3]-12+12],B*.55); put(A,x,t,.55 if s==0 else .36); put(Wt,x,t,.30)
        if s%2==0: x=brass([no[(s//2)%4]+12],B*.3,3800); put(A,x,t,.20); put(Wt,x,t,.18)
        if s==0: put(Wt,strings(tuple(no),min(left,B*4),.08,1500),t,.55)
    k=int((b-a)*SR); f=int(.03*SR); A[k:k+f]*=np.linspace(1,0,f); A[k+f:]=0; f=int(.35*SR); Wt[k:k+f]*=np.linspace(1,0,f)**2; Wt[k+f:]=0; put(dry,A,a,g); put(wet,Wt,a,g)
def drone(a,b,ms,g=1.): x=strings(ms,b-a-.3,.12,380); put(wet,x[:int((b-a)*SR)],a,g); put(dry,x[:int((b-a)*SR)],a,g*.5)
tg=P.tg; tA=P.tA; tput=wi('put')-.06; t15=P.t15; tF=P.tF; tL=wi('and',2)-.06; tE=P.tq+.42
E5=((38,(50,57,62,65)),(38,(50,57,62,65)),(34,(46,53,58,62)),(36,(48,55,60,64)))
bp=60*10/P.th   # ten beats to the Heisman hit
beat(0,tg-.02,bp,E5,.95); drone(tg,tA+.02,(38,45),.55)
for i in range(3): put(dry,kick(),tg+.75+i*.75,.36); put(dry,kick(),tg+.75+i*.75+.2,.18)
drone(tput,tF,(38,41,45),.75)
B=(t15-tput)/8
for i in range(8): put(dry,kick(),tput+i*B,.25+.04*i)
for i in range(int((tF-t15-.35)/B)): put(dry,kick(),t15+i*B,.30); put(dry,tick(),t15+i*B+B/2,.14)
beat(tL,tE-.02,bp,Dk,.92,False)
n=int(2.6*SR); L_,R_=[fftconvolve(wet,ir(s))[:len(dry)]*.020 for s in (11,12)]
oi=np.stack([hp(dry+wet*.45+L_),hp(dry+wet*.45+R_)],1); oi/=np.percentile(np.abs(oi),99.9); oi=np.tanh(oi*1.05)*.7
k=int(tE*SR); oi[k:k+int(.05*SR)]*=np.linspace(1,0,int(.05*SR))[:,None]; oi[k+int(.05*SR):]=0
for i in (tg-.02,): j=int(i*SR); 
np.save('music_i.npy',oi[:int(TI*SR)].astype(np.float32)); r=lambda a,b:round(float(20*np.log10(np.sqrt((oi[int(a*SR):int(b*SR)]**2).mean())+1e-9)),1)
print('bpm',round(bp,1),'intro music',{k:r(a,b) for k,a,b in (('beat',0,8),('beat2',8,16),('drop',tg+.1,tA),('build',tput,t15),('hold',t15,tF),('line',tL,tE),('end',tE+.06,TI))})
