# snd.py: voice pieces placed on the timeline, my own beat, game audio during the plays, whooshes on cuts -> mix.wav + tl.json
import json,subprocess,numpy as np,scipy.io.wavfile as wf
from scipy.ndimage import maximum_filter1d,uniform_filter1d
rng=np.random.default_rng(2)
exec(open('syn.py').read().replace('import os,','import ')); SR=48000
rd=lambda f,ss=0,d=99:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-t',str(d),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
W=json.load(open('vo/A.w.json')); v=rd('vo/A.mp3'); v*=.125/np.sqrt((v[np.abs(v)>.01]**2).mean())
P=dict(hook=(0,7),now=(7,11),last=(11,14),g1=(14,15),g2=(15,16),g3=(16,17),g4=(17,18),rank=(18,25),rec=(25,35),still=(35,38),like=(38,41))
def edge(t0,t1): i,j=int((t0-.02)*SR),int((t1+.02)*SR); i=max(0,i); j=max(j,i+960); e=np.convolve(v[i:j]**2,np.ones(480)/480,'same'); return i+int(np.argmin(e))
def piece(k):
    a,b=P[k]; s=0 if a==0 else edge(W[a-1][2],W[a][1]); e=len(v) if b==len(W) else edge(W[b-1][2],W[b][1]); x=v[s:e].copy(); m=int(.008*SR); x[:m]*=np.linspace(0,1,m); x[-m:]*=np.linspace(1,0,m)
    q=np.where(np.convolve(np.abs(x),np.ones(960)/960,'same')>.006)[0]; lo,hi=max(0,q[0]-960),min(len(x),q[-1]+2400); return x[lo:hi],[(w[0],w[1]-(s+lo)/SR,w[2]-(s+lo)/SR) for w in W[a:b]]
AT=dict(hook=.05,now=1.98,last=7.42,g1=8.62,g2=9.52,g3=10.42,g4=13.15,rank=16.5,rec=18.9,still=21.9,like=23.2)
END=24.6; N=int(END*SR); vo=np.zeros(N); WD=[]
for k,t in AT.items():
    x,w=piece(k); i=int(t*SR); x=x[:N-i]; vo[i:i+len(x)]+=x; WD+=[[a,round(b+t,3),round(c+t,3),k] for a,b,c in w]; print(k,'%.2f-%.2f'%(t,t+len(x)/SR))
json.dump(dict(at=AT,end=END,words=WD),open('tl.json','w'))
# beat
dry=np.zeros(N+SR*2); wet=dry.copy(); K_,C_,H_=kick(),clap(),hat(); n=int(1.8*SR); t=np.arange(n)/SR; boom=np.tanh(2.5*np.sin(2*np.pi*(38*t+9*(1-np.exp(-t*9)))))*np.exp(-t/.5); cr=filt(rng.normal(0,1,n),3500,'high')*np.exp(-t/.5)
def hit(t,g=1.): put(dry,boom,t,.8*g); put(dry,cr,t,.12*g); put(wet,cr,t,.10*g)
def swell(t,L=.6,g=.3): n=int(min(L,t)*SR); q=np.arange(n)/SR; put(dry,filt(rng.normal(0,1,n),[500,7000],'band')*(q/q[-1])**3.2,t-n/SR,g)
D=1.93; B=.4; rf=[(38,62),(34,58),(41,65),(36,60)]; mel=[74,None,77,74,None,81,None,79,77,None,74,None,72,None,69,72]; b=0
S0,S1=7.45,8.6
while D+(b-8)*B<END:
    t=D+(b-8)*B; q=b%8; r_,p_=rf[(b//8)%4]; pre=t<D-.02; soft=S0<=t<S1 or 21.85<=t<22.9
    if t>=0:
        if q==0: put(wet,pad((p_,p_+(4 if p_!=62 else 3),p_+7),B*8+.3),t,.45)
        x=mel[b%16]
        if x: y=pluck(x,.28,900 if pre or soft else 2800); put(dry,y,t,.18 if pre or soft else .24); put(wet,y,t,.20)
        if pre or soft:
            if q in (0,4): put(dry,bass(r_,B*2.2),t,.28)
        else:
            if q in (0,3): put(dry,K_,t,.75); put(dry,bass(r_,B*(2.6 if q==0 else 1.)),t,.48)
            if q==6: put(dry,K_,t+B/2,.55); put(dry,bass(r_,B*1.2),t+B/2,.34)
            if q==4: put(dry,C_,t,.42); put(wet,C_,t,.25)
            nh=4 if q in (3,7) else 2
            for h in range(nh): put(dry,H_,t+h*B/nh,.16 if h%2==0 else .10)
    b+=1
hit(0,.5); swell(D,.5); hit(D)
for k in ('g1','g2','g3','g4'): hit(AT[k],.42)
hit(AT['rank'],.6); hit(AT['rec'],.5); swell(AT['still'],.5,.22); hit(AT['still'],.8)
n=int(1.6*SR); t=np.arange(n)/SR; ir=lambda s:filt(np.random.default_rng(s).normal(0,1,n),[250,6000],'band')*np.exp(-t/.38)*np.clip(t/.008,0,1); L_,R_=[fftconvolve(wet,ir(s))[:len(dry)]*.020 for s in (11,12)]
M=np.stack([dry+wet*.35+L_,dry+wet*.35+R_],1); M=np.stack([filt(M[:,i],38,'high') for i in (0,1)],1)[:N]; M/=np.abs(M).max(); M=np.tanh(M*1.6)/np.tanh(1.6); f=int(.15*SR); M[-f:]*=np.linspace(1,0,f)[:,None]
# game audio
G=np.zeros(N)
def game(f,ss,t,d,g):
    x=rd(f,ss,d); x*=.09/np.sqrt((x**2).mean()); m=int(.05*SR); x[:m]*=np.linspace(0,1,m); x[-m*3:]*=np.linspace(1,0,m*3); i=int(t*SR); G[i:i+len(x)]+=x[:N-i]*g
game('../yt/x/2124635264018772035.mp4',4.05,1.93,5.55,1.25); game('../jt/Jeanty_TD_vs_Broncos.mp4',6.5,10.37,2.75,.95); game('../jt/Jeanty_TD_vs_Titans.mp4',2.9,13.10,3.45,1.0)
n=SR//100; e=np.sqrt(np.clip(uniform_filter1d(vo**2,n*4),0,None)); e=maximum_filter1d(e[::n],25); e=uniform_filter1d(np.clip(e/.06,0,1),12); d=np.interp(np.arange(N),np.arange(len(e))*n,e)
gl=uniform_filter1d((np.abs(G)>0).astype(float),SR//5); o=np.stack([vo,vo],1)+(G*(1-.80*d))[:,None]+M*(.40*(1-.45*d)*(1-.35*gl))[:,None]
w=rd('../tp5/whoosh.wav'); w/=np.abs(w).max(); pk=int(np.argmax(np.convolve(np.abs(w),np.ones(480)/480,'same')))
for t,a in ((1.93,.15),(7.5,.11),(10.37,.10),(13.10,.10),(16.35,.11),(18.85,.10),(21.85,.13)): i=int(t*SR)-pk; s=w[:max(0,N-i)]; o[i:i+len(s)]+=s[:,None]*a
wf.write('mix.wav',SR,np.tanh(o*.95).astype(np.float32))
