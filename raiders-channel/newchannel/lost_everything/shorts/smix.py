# smix.py: sound for one Short (SHORT=name): Liam's lines + fresh music cut to the story + effects + the announcer's closing line -> NAME.wav
import os,sys,json,subprocess,numpy as np,scipy.io.wavfile as wf
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from scipy.signal import butter,sosfilt,fftconvolve
import short as Q; NM=Q.NM; TOT,TC,s0,w=Q.TOT,Q.TC,Q.s0,Q.w
src=open('../ed/music.py').read(); a=src.index("SR=48000"); b=src.index("X=lambda k:e0"); src=src[a:b]; exec(src)   # the synth only: no old shot list
if NM=='dyer':
    k,f,l=s0('71.0'),s0('73.0'),s0('74.2'); hit(0,.6); seg(0,k,104,Dm,{'str','pul','kik','hat','pno'},.95); hit(k,.5); seg(k,f,104,Dm,{'str','pul','kik','hat','snp','pno'},1.); hit(f,.6); seg(f,l,84,Dk,{'low','pno','tik','hrt'},1.); seg(l,TC,84,Dk,{'low','slow'},1.05)
if NM=='prothro':
    c,f,o,h,e,n=[s0(x) for x in ('60.1','61.0','62.0','62.2','63.2','63.3')]; hit(0,.6); seg(0,c,96,Dk,{'low','hrt','tik'},1.2); up(c,1.,.08); hit(c,.45); seg(c,f,104,Am,{'str','pno','bas','kik','hat'},.95); hit(f,.35); seg(f,o,104,Am,{'str','pno','bas','kik','snp','hat'},.95); hit(o,.6); seg(o,h,80,Dk,{'low','tik','hrt'},1.); seg(h,e,60,Dk,{'low'},.6); seg(e,TC,72,Am,{'slow','low'},1.05)
if NM=='clarett':
    g,l,v,n,b_=[s0(x) for x in ('31.0','32.1','35.0','36.0','36.2')]; hit(0,.6); seg(0,g,96,Dk,{'low','pul','tik','hrt'},1.2); up(g,1.,.08); hit(g,.45); seg(g,l,108,Dm,{'str','pul','kik','hat','snp','pno'},.95); hit(l,.6); seg(l,v,84,Dk,{'low','pno','tik'},1.); seg(v,n,84,Dk,{'low','hrt','slow'},1.); seg(n,b_,60,Dk,{'low'},.5); seg(b_,TC,92,Hp,{'pno','str','bas','kik','hat'},1.05)
hit(TC,.7); seg(TC,TOT,96,Dk,{'low','pul','tik','kik'},1.15)
n=int(2.6*SR); t=np.arange(n)/SR; ir=lambda s:filt(np.random.default_rng(s).normal(0,1,n),[220,5200],'band')*np.exp(-t/.62)*np.clip(t/.012,0,1); hp=lambda x:filt(x,32,'high'); M=np.stack([hp(dry+wet*.45+fftconvolve(wet,ir(s))[:N]*.020) for s in (11,12)],1); M/=np.percentile(np.abs(M),99.9); M=(np.tanh(M*1.05)*.7).astype(np.float32); j=int(.25*SR); M[-j:]*=np.linspace(1,0,j)[:,None]
_,v=wf.read(f'{NM}_v.wav'); v=np.pad(v.astype(np.float32),(0,max(0,N-len(v))))[:N]; rm=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean()); v*=.125/rm(v)
h=SR//10; q=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,int(.8*SR)),0,None))[::h]; v*=np.interp(np.arange(N),np.arange(len(q))*h,uniform_filter1d(np.clip(.135/np.maximum(q,1e-6),.6,1),5))
sys.path.insert(0,'../ed'); from sfx import get; F=np.zeros((N,2),np.float32); LOG=[]
quiet=(lambda t:s0('62.2')-.1<t<s0('63.2')-.15) if NM=='prothro' else (lambda t:False)   # nothing on the injury
def fx(i,t,db,pan=0.,rate=1.,cutoff=None,end=False):
    if quiet(t): return
    s,at=get(i,rate); s=s*10**(db/20)
    if cutoff: n_=int((cutoff+at)*SR) if cutoff==.45 else int(cutoff*SR); s=s[:n_].copy(); n_=len(s); f=min(n_,int((.22 if cutoff==.45 else .03)*SR)); s[-f:]*=np.linspace(1,0,f)[:,None]
    at=len(s)/SR if end else at; i0=int((t-at)*SR); z=s[max(0,-i0):]; i0=max(0,i0); m=min(len(z),N-i0)
    if m>0: F[i0:i0+m]+=z[:m]*np.array([1-pan,1+pan]); LOG.append((round(t,2),i))
fx('cinematic-slam-massive',.03,-14,cutoff=.45); fx('whoosh-fast-hard',.05,-20); last=-9; c=0
for x in Q.SH[1:-1]:
    t=x['t']+.04
    if x['tr']=='cut' or t-last<1.1: continue
    nm_,db={'whip':('whoosh-medium-medium',-20),'zoom':('whoosh-fast-medium',-19.5),'flash':('swish-medium',-21)}[x['tr']]; fx(nm_,t+.02,db,.25*(1 if c%2 else -1),1+.05*(c%3-1)); last=t; c+=1
lh=-9
for e in sorted(Q.EV,key=lambda e:e[1]):
    k_,t=e[0],e[1]
    if k_=='slam' and t>.2 and t<TC-.1:
        if t-lh>1.6: fx('impact-heavy-firm',t+.08,-18.5,0,.95+.03*(c%4)); lh=t; c+=1
        else: fx('swish-medium',t+.06,-26)
    if k_=='stamp': fx('impact-heavy-firm',t+.10,-15,0,.93); fx('foley-paper-touch',t+.10,-23); lh=t
    if k_=='count':
        [fx('data-tick',t+.03+(e[2]-.1-t)*i/4,-26,0,1+.1*i) for i in range(5) if e[3]>0]; fx('data-number-land' if e[3] else 'impact-deep-soft',e[2],-19); lh=e[2]
    if k_=='ring': fx('writing-marker-draw',t+.02,-23,cutoff=.45)
    if k_=='tick': fx('click-latch-firm',t+.02,-20)
    if k_=='bars': fx('mechanical-slider-heavy',t+.1,-20); fx('cinematic-metal-big',t+.35,-18)
    if k_ in('like','sub'): fx('click-mouse-firm',t+.02,-17); k_=='sub' and fx('tone-ding-high',t+.10,-24)
fx('riser-1s-strong',TC,-22,end=True); fx('cinematic-slam-big',TC+.03,-13,cutoff=.45); fx('boom-drop-medium',TC+.03,-18)
AN=np.zeros(N,np.float32); p='end.wav' ; an=f'end_{Q.NUM}.wav'
if os.path.exists(an):
    z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',an,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).mean(1); i0=int((TC+.16)*SR); m=min(len(z),N-i0); AN[i0:i0+m]=z[:m]*(.125/rm(z)); print('announcer ends',round(TC+.16+len(z)/SR,2),'of',round(TOT,2))
A=v+AN; n=SR//100; e=np.sqrt(np.clip(uniform_filter1d(A.astype(np.float64)**2,n*4),0,None)); e=maximum_filter1d(e[::n],35); e=uniform_filter1d(np.clip(e/.06,0,1),18); d=np.interp(np.arange(N),np.arange(len(e))*n,e); mm=M*(.225*(1-.58*d))[:,None]
lo=sosfilt(butter(2,220,'low',fs=SR,output='sos'),F,axis=0).astype(np.float32); hi=(F-lo)*(1-.48*d)[:,None]; F=lo*.8+hi
o=np.tanh((A[:,None]+mm+F)*.95); j=int(.18*SR); o[-j:]*=np.linspace(1,0,j)[:,None]; wf.write(f'{NM}.wav',SR,o.astype(np.float32))
r=lambda x:round(float(10*np.log10((x**2).mean()+1e-12)),1); k=int(TC*SR); print(NM,'effects',len(LOG),'voice',r(v[:k]),'music',r(mm[:k]),'fx',r(F[:k]),'nan',int(np.isnan(o).sum()))
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{NM}.wav','-af','volume=4.6dB,alimiter=limit=0.70:attack=2:release=60:level=false','-ar','48000','-c:a','aac','-b:a','256k',f'{NM}.m4a']); print(subprocess.run(f"ffmpeg -hide_banner -i {NM}.m4a -af ebur128=peak=true -f null - 2>&1 | grep -E ' I:|Peak:' | tail -2",shell=True,capture_output=True,text=True).stdout)
