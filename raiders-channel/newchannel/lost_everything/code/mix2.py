# mix2.py: voice + music + sound effects for the finished video (new opening, then the stories 4.75 s later) -> mix.wav
import numpy as np,scipy.io.wavfile as wf,subprocess,json,sys
from scipy.ndimage import maximum_filter1d,uniform_filter1d
import events; from events import EV
import plan as Q,plan_i as P; from sfx import get
from G import Title,Lineup
SR=48000; TI=P.TI; CUT=25.5; D=TI-CUT; TOT=Q.TOT+D; N=int(TOT*SR); w,s0,e0=Q.w,Q.s0,Q.e0
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
a=rd('voice.wav'); b=rd('intro3.wav'); rm=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean()); v=np.zeros(N,np.float32); b*=rm(a)/rm(b); v[:len(b)]=b[:N]; c=int(CUT*SR); i=int(TI*SR); q=a[c:c+N-i]; v[i:i+len(q)]+=q
v*=.125/rm(v); h=SR//10; q=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,int(.8*SR)),0,None))[::h]; v*=np.interp(np.arange(N),np.arange(len(q))*h,uniform_filter1d(np.clip(.135/np.maximum(q,1e-6),.6,1),5))
M=np.zeros((N,2),np.float32); mi=np.load('music_i.npy'); mb=np.load('music_b.npy'); M[:len(mi)]=mi*.88; j=int((CUT-.03)*SR); x=mb[j:]; k=int((TI-.03)*SR); n=min(len(x),N-k); M[k:k+n]+=x[:n]
n=SR//100; e=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,n*4),0,None)); e=maximum_filter1d(e[::n],35); e=uniform_filter1d(np.clip(e/.06,0,1),18); d=np.interp(np.arange(N),np.arange(len(e))*n,e); g=1-.58*d; g[:int(TI*SR)]=1-.62*d[:int(TI*SR)]; mm=M*(.175*g)[:,None]
F=np.zeros((N,2),np.float32); LOG=[]
def fx(i,t,db,pan=0.,rate=1.,cutoff=None,end=False):   # t: when it should land (final timeline); db: loudness of its loudest moment, voice is about -18
    s,at=get(i,rate); s=s*10**(db/20)
    if cutoff: n_=int((cutoff+at)*SR) if cutoff==.45 else int(cutoff*SR); s=s[:n_].copy(); n_=len(s); f=min(n_,int((.22 if cutoff==.45 else .03)*SR)); s[-f:]*=np.linspace(1,0,f)[:,None]
    at=len(s)/SR if end else at; i0=int((t-at)*SR); z=s[max(0,-i0):]; i0=max(0,i0); m=min(len(z),N-i0)
    if m<=0: return
    F[i0:i0+m]+=z[:m]*np.array([1-pan,1+pan]); LOG.append((round(t,2),i,db))
# ---------------- the new opening
p=P.w
fx('cinematic-drum-big',.03,-15,cutoff=.45); fx('whoosh-fast-hard',.05,-18)
for n_,t in enumerate(P.CUTS): fx(('whoosh-fast-hard','whoosh-fast-medium','swish-hard')[n_%3],t+.03,-19,.3*(1 if n_%2 else -1),1+.04*(n_%4))
for t in P.ts[1:]: fx('mechanical-shutter-light',t+.01,-24)
fx('riser-1s-strong',P.tN,-24,end=True); fx('cinematic-slam-massive',P.tN+.02,-14,cutoff=.45)
fx('reverse-whoosh-short-strong',P.th,-21,end=True); fx('cinematic-metal-big',P.th+.02,-16,cutoff=.45); fx('shimmer-medium-bright',P.th+.10,-25)
tb=P.HITS[2]; fx('reverse-whoosh-medium-strong',tb,-20,end=True); fx('boom-hit-strong',tb+.02,-14,cutoff=.45); fx('mechanical-shutter-heavy',tb+.02,-20)
fx('boom-hit-soft',p('touchdown'),-20,cutoff=.45); fx('riser-1s-strong',P.tf,-21,end=True); fx('cinematic-slam-massive',P.tf+.02,-13,cutoff=.45); fx('bass-808-medium',P.tf+.02,-18,cutoff=.45)
t=p('and'); fx('foley-paper-slide',t+.05,-22); fx('writing-pen-write',p('signed')+.05,-23,cutoff=.75)
def ticks(t0,t1,n,db,rise=.0,k='data-tick'): [fx(k,t0+(t1-t0)*i/max(1,n-1),db,0,1+rise*i/n) for i in range(n)]
t6=P.t6; ticks(t6+.04,t6+.85,8,-27,.5); fx('money-register',t6+.97,-19); fx('cinematic-drum-big',t6+.97,-15,cutoff=.45)
fx('mechanical-lock-heavy',P.tl,-18); fx('impact-deep-hard',P.tl+.02,-14,cutoff=.45); fx('cinematic-metal-big',P.tl+.02,-22,cutoff=.45)
for n_,t in enumerate(P.TP): fx('click-mouse-firm',t+.02,-19); fx('swish-medium',t+.02,-25,(n_-3)*.12)
for n_,t in enumerate(P.TD[:-1]): fx('mechanical-switch-heavy',t+.01,-19,(n_-3)*.12,1-.03*n_)
fx('cinematic-thunder-big',P.tA-.01,-18); fx('cinematic-slam-massive',P.tA-.02,-13.5); pass
fx('riser-2s-strong',P.t15,-22,end=True); [fx('data-tick',P.ta+(P.t15-P.ta)*(1-(1-(i+.5)/15)**(1/3)),-26,0,1+.04*i) for i in range(15)]; fx('boom-hit-strong',P.t15+.02,-15,cutoff=.45); fx('tone-ding-high',P.t15+.02,-26)
fx('reverse-whoosh-long-strong',P.tF,-19,end=True); fx('cinematic-drum-massive',P.tF+.02,-11); fx('boom-drop-strong',P.tF+.02,-15)
for n_,t in enumerate(P.TL): fx('whoosh-fast-medium',t+.04,-22,(n_-3)*.14); fx('impact-heavy-firm',t+.10,-16,(n_-3)*.14,1-.03*n_,cutoff=.25)
[fx('click-latch-firm',t,-19.5,(4-k)*.12,1+.03*(n_%5)) for n_,(t,k) in enumerate(zip(P.RT,P.RK))]; fx('boom-hit-soft',p('games')+.02,-18,cutoff=.45); fx('boom-hit-medium',P.tg2+.02,-17,cutoff=.45); fx('riser-2s-strong',P.tq+.42,-23,end=True)
fx('riser-1s-strong',P.tq+.42,-24,end=True)
# ---------------- the stories
quiet=lambda t:(s0('62')-.3<t<s0('63')+6) or (s0('10') if '10' in Q.PA else 542)-.2<t<s0('E0')-.4 or w('42','three')-3<t<w('42','three')+2   # his broken leg, the torn knee, and Ernie Davis: no effects
A=lambda t:t+D; TT=[x['t'] for x in Q.SH if isinstance(x['bg'],Title)]
for x in Q.SH:
    if isinstance(x['bg'],Title):
        t=A(x['t'])
        if x['bg'].k==1: fx('boom-drop-soft',t+.05,-18); continue
        if x['bg'].k!=7: fx('riser-2s-strong',t+.02,-23,end=True)
        fx('whoosh-fast-hard',t+.05,-18); fx('cinematic-slam-massive' if x['bg'].k in (7,3,2) else 'cinematic-slam-big',t+.05,-12.5); fx('boom-drop-medium',t+.05,-17); fx('swish-medium',t+.26,-24)
last=-9; c=0
for x in Q.SH:   # moving cuts
    t=x['t']+.04
    if t<27 or x['tr'] not in ('whip','zoom','flash') or quiet(t) or min(abs(t-q) for q in TT)<1.2: continue
    if x['tr']=='flash' and t-last<4 or t-last<2.5: continue
    nm,db={'whip':('whoosh-medium-medium',-21),'zoom':('whoosh-fast-medium',-20.5),'flash':('swish-medium',-23)}[x['tr']]; fx(nm,A(t+.02),db,.25*(1 if c%2 else -1),1+.05*(c%3-1)); last=t; c+=1
seen=[]
for x in Q.SH:   # lineup: lamp clunks off, zero games thuds, next lamp comes on
    b_=x['bg']
    if not isinstance(b_,Lineup) or quiet(x['t']): continue
    for k_,t in list(b_.done.items())+[(-1,q[1]) for q in b_.games.values()]+[(-2,t) for t in b_.on.values()]:
        if t<27 or t>Q.END or any(abs(t-z)<.05 for z in seen): continue
        seen.append(t); 
        if k_==-1: fx('impact-deep-soft',A(t),-19)
        else: fx('mechanical-switch-heavy',A(t),-20,0,.92 if k_>0 else 1.08)
for e_ in EV:
    k_,t=e_[0],e_[1]
    if t<27 or t>Q.TOT or quiet(t): continue
    T=A(t)
    if k_=='stamp': fx('impact-heavy-firm',T+.10,-15.5,0,.95); fx('foley-paper-touch',T+.10,-24)
    if k_=='typed': fx('keyboard-typing-quick-medium',T,-24,cutoff=max(.25,min(1.6,e_[2]-t)))
    if k_=='count':
        n_=4; (e_[3]>0) and ticks(T+.03,A(e_[2])-.08,n_,-28,.4)
        if e_[3]==6e6: fx('money-register',A(e_[2]),-19); fx('boom-hit-medium',A(e_[2]),-17)
        elif e_[3]==0: fx('impact-deep-soft',T+.05,-18)
        else: fx('data-number-land',A(e_[2]),-22)
    if k_=='calflip': fx('props-page-turn',T+.05,-22)
    if k_=='scoreboard': fx('mechanical-switch-heavy',T+.05,-20); fx('boom-hit-soft',T+.05,-20)
    if k_=='pin': fx('impact-light-firm',T+.05,-20)
    if k_=='slots': fx('foley-card-slide',T-.05,-21); fx('boom-hit-medium',T+.12,-17.5)
    if k_=='doors':
        if e_[2]=='shut': fx('mechanical-lock-heavy',T+.02,-20); fx('impact-deep-hard',T+.02,-16)
        else: fx('mechanical-latch-heavy',T,-20); fx('whoosh-slow-soft',T+.35,-24); fx('shimmer-medium-soft',T+.25,-27)
    if k_=='cross': fx('impact-medium-firm',T+.03,-18)
    if k_=='bars':
        fx('mechanical-slider-heavy',T+.1,-20); fx('cinematic-metal-big',T+.35,-18)
    if k_=='twodeals': fx('foley-card-touch',T+.03,-19)
    if k_=='ring': fx('writing-marker-draw',T+.02,-25,cutoff=.45)
    if k_=='depth': fx('foley-card-touch' if e_[2]=='d2' else 'swish-soft',T+.04,-22)
    if k_=='yards': fx('swish-soft',T+.05,-24)
    if k_=='likesub': fx('click-mouse-firm',T+.02,-16); e_[2]=='sub' and fx('tone-ding-high',T+.10,-23)
fx('whoosh-medium-hard',A(w('60','Catch')-.2),-20); fx('boom-hit-strong',A(w('60','Catch')-.10),-15)
fx('riser-1s-strong',A(w('55','Zero')),-23,end=True); fx('riser-1s-strong',A(Q.END),-22,end=True); fx('boom-hit-medium',A(Q.END)+.04,-15)
from scipy.signal import butter,sosfiltfilt   # effects make room for the voice: everything above the deep bass drops while he talks
lo=sosfiltfilt(butter(2,220,'low',fs=SR,output='sos'),F,axis=0).astype(np.float32); e2=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,int(.05*SR)),0,None)); e2=uniform_filter1d(np.clip(maximum_filter1d(e2[::480],7)/.07,0,1),5); dk=1-np.where(np.arange(N)<TI*SR,.62,.48)*np.interp(np.arange(N),np.arange(len(e2))*480,e2); hi_=(F-lo)*dk[:,None]; lo[:int(TI*SR)]*=.50; lo[int(TI*SR):]*=.90; F=(lo+hi_).astype(np.float32)
# ---------------- the announcer: voice B reads the name on every title card; music and effects step back under him
sys.path.insert(0,'../../announcer'); from sample import style; TK=json.load(open('../../announcer/takes.json'))['p345']; AN=np.zeros((N,2),np.float32); ga=np.ones(N,np.float32)
for x in Q.SH:
    if isinstance(x['bg'],Title):
        k_=x['bg'].k; z=rd(f"../../announcer/out/p345_{k_}_s{TK[str(k_)]}_name.wav").astype(np.float64); L_=int(len(z)/.93); z=style(z,'deep')*((.085 if k_==1 else .115)/.155); i0=int((A(x['t'])+(.45 if k_==1 else .20))*SR); m=min(len(z),N-i0); AN[i0:i0+m]+=z[:m]; f=int(.05*SR); ga[i0-f:i0]=np.linspace(1,.42,f); ga[i0:i0+L_]=.42; ga[i0+L_:i0+L_+5*f]=np.linspace(.42,1,5*f); print('name',k_,'at %.2f to %.2f, next line starts %.2f'%(i0/SR,(i0+L_)/SR,min(A(q[1]) for q in Q.WD if q[1]>x['t']-.1)))
mm=mm*ga[:,None]; F=F*ga[:,None]
o=np.stack([v,v],1)+mm+F+AN; o=np.tanh(o*.95); wf.write('mix.wav',SR,o.astype(np.float32)); wf.write('fx_only.wav',SR,F); json.dump(sorted(LOG),open('fxlog.json','w'))
r=lambda q,a,b:round(float(20*np.log10(np.sqrt((q[int(a*SR):int(b*SR)]**2).mean())+1e-9)),1)
print('length',round(TOT,2),'effects',len(LOG),'opening',sum(l[0]<TI for l in LOG),'nan',np.isnan(o).sum()); print('music minus voice',{p_:round(r(mm,A(s0(p_)),A(s0(p_))+8)-r(v,A(s0(p_)),A(s0(p_))+8),1) for p_ in ('70','60','51','40','30','20','14','E0')},'opening',round(r(mm,0,16)-r(v,0,16),1))
sec=[r(o,i,i+1) for i in range(int(TOT)-1)]; print('quietest seconds',sorted((x,i) for i,x in enumerate(sec))[:5]); print('gap before the first title',r(o,TI-.40,TI-.08))

B25=lambda x:r_(sosfiltfilt(butter(4,[25,75],'band',fs=SR,output='sos'),x)); r_=lambda x:round(float(10*np.log10((x**2).mean()+1e-12)),1); n30=int(TI*SR)   # STEMS
print('opening, 25-75 Hz: voice',B25(v[:n30]),'music',B25(mm[:n30].mean(1)),'effects',B25(F[:n30].mean(1)),'all',B25(o[:n30].mean(1)),'| full range all',r_(o[:n30].mean(1)))
