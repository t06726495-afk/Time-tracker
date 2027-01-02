# smix.py: sound for one Short (SHORT=name): Liam's lines + fresh music cut to the story + effects + the announcer's closing line -> NAME.wav
import os,sys,json,subprocess,numpy as np,scipy.io.wavfile as wf
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from scipy.signal import butter,sosfilt,fftconvolve
import short as Q; NM=Q.NM; TOT,TC,s0,w=Q.TOT,Q.TC,Q.s0,Q.w
SR=48000; N=int(round(TOT*SR))
M=np.load(f'mus_{NM}.npy')[:N].astype(np.float32); M=np.pad(M,((0,N-len(M)),(0,0))); M/=np.percentile(np.abs(M),99.9); M=(np.tanh(M*1.05)*.7).astype(np.float32)
_,v=wf.read(f'{NM}_v.wav'); v=np.pad(v.astype(np.float32),(0,max(0,N-len(v))))[:N]; rm=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean()); v*=.125/rm(v)
h=SR//10; q=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,int(.8*SR)),0,None))[::h]; v*=np.interp(np.arange(N),np.arange(len(q))*h,uniform_filter1d(np.clip(.135/np.maximum(q,1e-6),.6,1),5))
sys.path.insert(0,'../lost/ed'); from sfx import get; F=np.zeros((N,2),np.float32); LOG=[]
quiet=(lambda t:s0('62.2')-.1<t<s0('63.3')-.15) if NM=='prothro' else (lambda t:False)   # nothing on the injury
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
    if k_=='flick' and NM=='picks' and t>.1: fx('mechanical-shutter-light',t+.01,-25,.3*(1 if c%2 else -1),1+.04*(c%5)); c+=1
    if k_=='flick2': fx('mechanical-shutter-heavy',t+.01,-20,0,1+.03*(c%4)); c+=1
    if k_ in('ring2','phone'): fx('phone-ring-classic',t+.02,-22,cutoff=.95)
    if k_=='type': fx('keyboard-typing-quick-medium',t+.02,-21,cutoff=e[2])
    if k_=='card': fx('foley-card-slide',t+.04,-17,0,1+.05*(c%5)); c+=1
    if k_=='win': fx('foley-card-touch',t+.06,-17,0,1+.05*(c%6)); c+=1
    if k_=='whistle': fx('mechanical-lock-heavy',t+.05,-20)
    if k_=='ring': fx('writing-marker-draw',t+.02,-23,cutoff=.45)
    if k_=='tick': fx('click-latch-firm',t+.02,-20)
    if k_=='bars': fx('mechanical-slider-heavy',t+.1,-20); fx('cinematic-metal-big',t+.35,-18)
    if k_ in('like','sub'): fx('click-mouse-firm',t+.02,-17); k_=='sub' and fx('tone-ding-high',t+.10,-24)
if NM!='prothro': fx('riser-1s-strong',TC,-22,end=True)
fx('swish-medium',TC,-30); fx('cinematic-slam-big',TC+.03,-13,cutoff=.45); fx('boom-drop-medium',TC+.03,-18)
AN=np.zeros(N,np.float32); p='end.wav' ; an=Q.ENDW
if os.path.exists(an):
    z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',an,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).mean(1); i0=int((TC+.16)*SR); m=min(len(z),N-i0); AN[i0:i0+m]=z[:m]*(.125/rm(z)); print('announcer ends',round(TC+.16+len(z)/SR,2),'of',round(TOT,2))
A=v+AN; n=SR//100; e=np.sqrt(np.clip(uniform_filter1d(A.astype(np.float64)**2,n*4),0,None)); e=maximum_filter1d(e[::n],35); e=uniform_filter1d(np.clip(e/.06,0,1),18); d=np.interp(np.arange(N),np.arange(len(e))*n,e); mm=M*(.225*(1-.58*d))[:,None]
lo=sosfilt(butter(2,220,'low',fs=SR,output='sos'),F,axis=0).astype(np.float32); hi=(F-lo)*(1-.48*d)[:,None]; F=lo*.8+hi
o=np.tanh((A[:,None]+mm+F)*.95); j=int(.18*SR); o[-j:]*=np.linspace(1,0,j)[:,None]; OUT=NM; wf.write(f'{OUT}.wav',SR,o.astype(np.float32))
r=lambda x:round(float(10*np.log10((x**2).mean()+1e-12)),1); k=int(TC*SR); print(NM,'effects',len(LOG),'voice',r(v[:k]),'music',r(mm[:k]),'fx',r(F[:k]),'nan',int(np.isnan(o).sum()))
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{OUT}.wav','-af','volume=4.6dB,alimiter=limit=0.70:attack=2:release=60:level=false','-ar','48000','-c:a','aac','-b:a','256k',f'{OUT}.m4a']); print(subprocess.run(f"ffmpeg -hide_banner -i {OUT}.m4a -af ebur128=peak=true -f null - 2>&1 | grep -E ' I:|Peak:' | tail -2",shell=True,capture_output=True,text=True).stdout)
