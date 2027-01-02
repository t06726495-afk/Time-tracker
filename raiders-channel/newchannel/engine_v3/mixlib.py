# mixlib.py: voice + score + announcer + effects. Effects come from ev.py (what the graphics really do); mix_o / mix_n add the special ones
import os,sys,json,subprocess,numpy as np,scipy.io.wavfile as wf
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from scipy.signal import butter,sosfiltfilt,sosfilt
from ev import EV,Q,VID
from sfx import get
PENS=['writing-pen-write','writing-pencil-write','writing-pen-draw']
import mus
SR=48000; TOT=Q.TOT; N=int(TOT*SR); w,s0,e0,CT=Q.w,Q.s0,Q.e0,Q.CT; OPEN=min(CT.values())
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
F=np.zeros((N,2),np.float32); LOG=[]; HARD=[]
SMALL=('chalk','foley-card-touch','foley-card-slide','foley-paper-touch','foley-glass-touch','writing-marker-draw','writing-marker-tick','writing-highlighter','click-latch-firm','click-snap-firm','click-tap-firm','data-tick','appear-poof','impact-light-firm','mechanical-slider-heavy','foley-paper-slide'); SEEN=[]; FREE=[False]
def addf(z,t,db,pan=0.,name=''):
    if name in SMALL and not FREE[0]:   # small sounds need air around them: one every 0.9 s at most, except inside a title
        if any(abs(t-q)<.9 for q in SEEN): return
        SEEN.append(t)
    i0=int(t*SR); z=z if z.ndim==2 else np.stack([z,z],1); z=z[max(0,-i0):]; i0=max(0,i0); m=min(len(z),N-i0)
    if m>0: F[i0:i0+m]+=(z[:m]*10**(db/20)*np.array([1-pan,1+pan])).astype(np.float32); LOG.append((round(t,2),name,db))
def fx(i,t,db,pan=0.,rate=1.,cutoff=None,end=False):   # t: when it lands; db: loudness of its loudest moment (the voice sits near -18)
    s,at=get(i,rate)
    if cutoff: n_=int((cutoff+at)*SR); s=s[:n_].copy(); f=min(len(s),int(min(.22,cutoff*.5)*SR)); s[-f:]*=np.linspace(1,0,f)[:,None]
    at=len(s)/SR if end else at; addf(s,t-at,db,pan,i)
nz_=lambda x:x/max(1e-6,np.sqrt(np.convolve(x**2,np.ones(2400)/2400,'same')).max())
def whistle(t,d=.42,db=-27):   # referee's whistle, made from scratch: two beating tones and a rattling pea
    n=int(d*SR); u=np.arange(n)/SR; r=.5+.5*np.sign(np.sin(2*np.pi*41*u))*.55; f=2870+70*np.sin(2*np.pi*41*u); x=np.sin(2*np.pi*np.cumsum(f)/SR)+.6*np.sin(2*np.pi*np.cumsum(f*1.045)/SR)+.10*np.random.default_rng(1).normal(0,1,n); x*=r*np.clip(u/.012,0,1)*np.clip((d-u)/.05,0,1); x=sosfilt(butter(2,[1800,6000],'band',fs=SR,output='sos'),x); y=np.zeros(n+SR//2); y[:n]=x; [y.__setitem__(slice(q,q+n),y[q:q+n]+x*g) for q,g in ((int(.061*SR),.25),(int(.113*SR),.14),(int(.19*SR),.08))]; addf(nz_(y),t,db,.12,'whistle')
def chalk(t,d=.45,db=-25,pan=0.,strokes=None,seed=None):   # chalk on a board, made from scratch: a tap, then short dry scrapes
    if VID!='o': return pen(t,d,db,pan)
    r=np.random.default_rng(int(t*1000)%99991 if seed is None else seed); n=int((d+.1)*SR); y=np.zeros(n); k=strokes or max(2,int(d*6.5)); ed=np.sort(r.uniform(0,d*.92,k-1)); ed=np.r_[0,ed]
    for i,a in enumerate(ed):
        b=ed[i+1] if i+1<k else d; L_=max(.035,min(.17,(b-a)*.8)); m=int(L_*SR); x=r.normal(0,1,m); f0=r.uniform(2300,3600); x=sosfilt(butter(2,[f0*.6,min(9000,f0*2.1)],'band',fs=SR,output='sos'),x); u=np.arange(m)/SR; x*=(.55+.45*np.sign(np.sin(2*np.pi*r.uniform(140,260)*u+2*np.sin(2*np.pi*23*u))))*np.sin(np.pi*np.clip(u/L_,0,1))**.5
        tp=np.exp(-u/.004)*(np.sin(2*np.pi*r.uniform(900,1500)*u)*.8+r.normal(0,.5,m)); j=int(a*SR); q=min(m,n-j); y[j:j+q]+=(x*.5+tp*.9)[:q]*r.uniform(.6,1)
    y/=max(1e-6,np.abs(y).max()); addf(y*.5,t,db+6,pan,'chalk')
def pen(t,d=.45,db=-25,pan=0.): fx('writing-marker-draw',t,db,pan,cutoff=max(.25,min(.9,d)))
def projector(t0,t1,db=-33):   # an old film projector: claws on sprocket holes and a small motor
    d=t1-t0; n=int(d*SR); u=np.arange(n)/SR; r=np.random.default_rng(5); y=np.zeros(n); c=np.exp(-np.arange(int(.02*SR))/SR/.003)*r.normal(0,1,int(.02*SR)); c=sosfilt(butter(2,[700,4200],'band',fs=SR,output='sos'),c)
    for i,a in enumerate(np.arange(0,d-.03,1/17.)): j=int((a+r.normal(0,.0012))*SR); j=max(0,j); q=min(len(c),n-j); y[j:j+q]+=c[:q]*(1. if i%2 else .7)*r.uniform(.85,1.1)
    y+=.10*sosfilt(butter(2,[90,420],'band',fs=SR,output='sos'),r.normal(0,1,n)); y*=np.clip(u/.25,0,1)*np.clip((d-u)/.3,0,1); addf(y/max(1e-6,np.abs(y).max()),t0,db,0,'projector')
_cr={}
def crowd(t0,t1,db=-27,rise=.35,fall=.8,seed=0,pan=0.):   # a stadium: breathing noise shaped like open mouths plus whoops
    d=t1-t0+fall; n=int(d*SR); u=np.arange(n)/SR; r=np.random.default_rng(100+seed); o=[]
    for ch in (0,1):
        x=r.normal(0,1,n); y=sum(sosfilt(butter(2,b,'band',fs=SR,output='sos'),x)*g for b,g in (([320,700],1.),([800,1400],.75),([1900,3200],.32),([150,300],.35))); m=int(d*7)+3; wob=np.interp(u,np.arange(m)/7.,1+.28*r.normal(0,1,m)); y=y*np.clip(wob,.3,2)
        for _ in range(int(d*9)): a=r.uniform(0,d); l=r.uniform(.25,.7); k=np.arange(int(l*SR))/SR; f0=r.uniform(380,900); g=np.sin(2*np.pi*np.cumsum(f0*(1+.35*np.sin(np.pi*k/l)))/SR)*np.sin(np.pi*k/l)**2*r.uniform(.02,.10); i=int(a*SR); j=min(n,i+len(g)); y[i:j]+=g[:j-i]
        o.append(y)
    z=np.stack(o,1)*(np.clip(u/rise,0,1)**1.5*np.clip((d-u)/fall,0,1))[:,None]; z=z/max(1e-6,np.sqrt(uniform_filter1d(z.mean(1)**2,4800)).max()); addf(z,t0,db,pan,'crowd')
def ticks(t0,t1,n,db,rise=.0,k='data-tick'): [fx(k,t0+(t1-t0)*i/max(1,n-1),db,0,1+rise*i/max(1,n)) for i in range(n)]
def auto(quiet=lambda t:False,soft=lambda t:False):   # one pass over the plan: cuts, then graphics
    last=-9; c=0; BIG=[]
    hard=lambda t,g=.30:all(abs(t-q)>g for q in BIG)
    def big(t,lv):   # lv 2 = a real hit, 1 = a thump, 0 = a tap. Two hits never pile up
        if not hard(t): return
        BIG.append(t); c_=.5
        if lv==2: fx('boom-hit-strong',t,-16.5,cutoff=c_); fx('impact-heavy-firm',t,-19,cutoff=c_)
        elif lv==1: fx('boom-hit-medium',t,-19,cutoff=c_); fx('impact-medium-firm',t,-23)
        else: fx('impact-deep-soft',t,-22,cutoff=c_)
    for x in Q.SH:
        t=x['t']; tr=x['tr']
        if t<.2 or quiet(t) or getattr(x['bg'],'card',False): continue
        if t<OPEN and t-last>1.1 and c<9: fx(('whoosh-fast-medium','swish-medium','whoosh-medium-medium')[c%3],t+.03,-24,.25*(1 if c%2 else -1),1+.04*(c%4)); c+=1; last=t
    for e in [e for e in EV if e[0]=='stamp']: quiet(e[1]) or (chalk(e[1]+.02,.38,-22) if VID=='o' else (fx('foley-paper-touch',e[1]+.05,-20),fx('foley-card-touch',e[1]+.06,-21)))
    for e in EV:
        k,t=e[0],e[1]
        if quiet(t): continue
        if k=='slam' and not soft(t): (big(t+.03,1 if e[2]>=430 else 0) if e[2]>=300 else None, chalk(t+.02,.35,-26) if VID=='o' and t>OPEN else None)
        elif k=='count': (e[3]>0) and ticks(t+.03,e[2]-.08,4,-29,.4); fx('data-number-land',e[2],-24)
        elif k=='typed': fx('keyboard-typing-quick-medium',t,-30,cutoff=max(.25,min(1.8,e[2]-t)))
        elif k in('ring','pring','follow'): chalk(t+.02,.35,-25)
        elif k=='path': chalk(t+.02,.35,-25)
        elif k=='calflip': e[2] and fx('foley-paper-slide',t+.03,-22,0,1.15+.05*(e[2]%4))
        elif k=='calpg': fx('foley-paper-slide',t+.03,-24)
        elif k=='board': fx('mechanical-switch-heavy',t+.04,-23)
        elif k=='clk': chalk(t+.02,.3,-27) if VID=='o' else fx('mechanical-latch-light',t+.04,-25)
        elif k=='vault':
            fx('mechanical-latch-heavy',t+.02,-23); big(t+.33,2); e[2] and fx('mechanical-lock-heavy',e[2]+.02,-19)
        elif k=='swap': fx('foley-card-slide',t+.03,-23); fx('click-latch-firm',e[2]+.03,-21)
        elif k=='tmo': fx('mechanical-switch-heavy',t+.01,-20); soft(t) or big(t+.02,1)
        elif k=='posts': fx('impact-deep-firm',t,-18,cutoff=.4); fx('whoosh-medium-soft',t+.35,-26)
        elif k=='mcard': fx('foley-card-slide',t+.05,-23); e[2] and (fx('props-book-close',e[2]+.09,-21),big(e[2]+.09,1))
        elif k=='wins': fx('foley-card-touch',t+.02,-27,(e[2]%5-2)*.1,1+.02*(e[2]%6))
        elif k=='jwall': [fx('foley-card-touch',t+e[2]*i/8,-25,(i%3-1)*.25,1+.05*i) for i in range(8)]
        elif k=='drop': big(t,2); fx('bass-808-short',t,-20,cutoff=.5)
        elif k=='poof': fx('appear-poof',t,-28,0,1+.04*(len(LOG)%5))
        elif k=='hlp' and len(e)>2 and e[2]=='pen': chalk(t+.02,.55,-25,(e[3]%3-1)*.15)
        elif k=='hlpc': chalk(t+.02,.5 if len(e)>2 else .3,-24)
        elif k in('hilite','hlp'): fx('writing-highlighter',t+.02,-23,cutoff=.5)
        elif k=='pins': fx('click-latch-firm',t+.01,-22,(e[2]%5-2)*.12,1+.035*e[2])
        elif k=='xmarks': fx('click-snap-firm',t+.01,-24,(e[2]%3-1)*.2,1-.03*e[2])
        elif k=='xlist': chalk(t+.02,.30,-26); chalk(t+.30,.16,-22,strokes=2)
        elif k=='kick2': fx('impact-deep-firm',t,-17,cutoff=.35); fx('click-clap-soft',t,-24); fx('whoosh-medium-soft',t+.3,-26)
        elif k in('span','decade'): fx('data-progress-long',t+.1,-33,cutoff=max(.4,min(2.6,e[2])))
        elif k=='likesub': fx('click-mouse-firm',t+.02,-22)
        elif k=='montage': None
        elif k=='Grid9': fx('props-book-close',t+.06,-20,0,.94+.03*(e[2]%5)) if len(e)<4 and e[2]!='st' and False else None
        elif k=='spr' and e[2]>=60: fx('swish-soft',t+.06,-27)
        elif k=='flag': fx('foley-fabric-slide',t+.10,-27); whistle(t+e[2]*.55,.36,-29)
        # ---- the #1 pick
        elif k=='Wall':
            if e[2]=='in' and t>.2: fx('foley-card-touch',t+.02,-24,((e[3]%7)-3)*.10,1+.012*e[3])
            elif e[2]=='dark': fx('mechanical-switch-heavy',t+.02,-16,0,.85); big(t+.03,2)
            elif e[2]=='q': fx('foley-card-slide',t,-22); fx('shimmer-short-bright',t+.05,-28)
        elif k=='teams': fx('foley-card-slide',t+.03,-22) if e[2]=='in' else fx('foley-glass-touch',t+.02,-23,0,1+.04*(e[3]%4)) if e[2]=='tro' else (fx('foley-card-touch',t,-20),big(t+.03,1))
        elif k=='coaches': fx('foley-card-touch',t+.02,-25) if e[2]=='in' else (pen(t,.25,-23))
        elif k=='pricetag': fx('foley-card-slide',t+.05,-22); e[2] and (ticks(e[2]+.02,e[2]+e[3],7,-25,-.35),fx('impact-deep-soft',e[2]+e[3],-20))
        elif k=='token': fx('foley-card-touch' if e[2]==0 else 'foley-card-slide',t,-22,cutoff=.7)
        elif k=='stack': fx('foley-card-slide',t+.05,-22,(e[2]%3-1)*.1,1+.03*e[2]); fx('impact-light-firm',t+.33,-24)
        elif k=='checks': fx('writing-marker-tick',t+.02,-20); fx('click-latch-firm',t+.02,-22)
        elif k=='standings': fx('foley-card-slide',t+.05,-23)
        elif k=='drafts': ticks(t,t+e[2],14,-27,.5)
        elif k=='curves': fx('writing-marker-draw',t+.15,-26,cutoff=.7); fx('writing-marker-draw',e[2],-26,cutoff=.7)
        elif k=='doorbtn': fx('mechanical-latch-heavy',t+.02,-21); big(t+.03,1)
        elif k=='trophies': fx('foley-glass-touch',t+.02,-22,(e[2]%7-3)*.08,1+.03*e[2])
        elif k=='sign': fx('writing-pen-write',t+.05,-24,cutoff=.8)
        elif k=='keys': fx('click-tap-firm' if e[2]<8 else 'click-toggle-firm',t+.01,-22,(e[2]%5-2)*.1,1+.05*e[2])
        elif k=='flipnum': fx('foley-card-slide',t+.03,-22) if e[2]=='in' else (fx('mechanical-switch-heavy',t+.10,-18),big(t+.12,1))
        elif k=='trapcards': fx('foley-card-touch',t+.02,-23,(e[3]-2)*.15,1+.04*e[3]) if e[2]=='in' else fx('writing-marker-tick',t+.03,-20) if e[2]=='fix' else None
        elif k=='plane': fx('whoosh-medium-soft',t+e[2]*.45,-23,0,.7); fx('faller-1s-soft',t+e[2]*.5,-29,0,.6)
        elif k=='forsale': fx('mechanical-ratchet-heavy',t+.02,-27,cutoff=.35); fx('impact-light-firm',t+.22,-20); fx('foley-wood-touch',t+.22,-22)
        elif k=='plates': fx('mechanical-slider-heavy',t+.03,-26,-.2)
        elif k=='meter': fx('data-progress-long',t+.05,-25,0,.8,cutoff=max(.4,min(2.4,e[2])))
        elif k=='mover': e[2]>0 and fx('swish-medium',t,-24,.2*(1 if e[2]%2 else -1))
        elif k=='confetti': fx('appear-poof',t+.05,-22); fx('celebration-applause-small',t+.1,-31,cutoff=2.2)
        elif k=='qbgrid': fx('foley-card-touch',t+.02,-25,((e[3]%7)-3)*.10,1+.012*e[3]) if e[2]=='in' else (fx('mechanical-switch-heavy',t+.02,-17,0,.85),big(t+.03,2)) if e[2]=='dark' else fx('click-latch-firm',t+.02,-21,(e[3]-1.5)*.15,1+.05*e[3]) if e[2]=='hi' else (fx('mechanical-switch-heavy',t+.02,-17,0,.8),big(t+.03,2))
        elif k=='silo': fx('foley-fabric-slide',t+.05,-26) if e[2]=='in' else (fx('mechanical-latch-heavy',t,-18,0,.9),fx('faller-1s-strong',t+.3,-26,cutoff=.9),big(t+.04,1))
        elif k=='comment': fx('click-mouse-firm',t+.03,-20) if e[2]=='box' else fx('keyboard-typing-quick-medium',t,-24,cutoff=1.6)
        elif k=='mystery': fx('foley-card-slide',t+.02,-23) if e[2]=='in' else (fx('reverse-whoosh-short-strong',t,-23,end=True),fx('foley-card-slide',t+.05,-19)) if e[2]=='turn' else fx('foley-card-slide',t+.03,-25)
    for a in [e[1] for e in EV if e[0]=='Grid9' and e[2]=='st']: quiet(a) or chalk(a+.02,.2,-24)
    return BIG
def clockticks(t0,t1,db=-29,bpm=60.,k='click-toggle-soft'): [fx(k,t,db+(1.5 if i%2==0 else 0),0,1. if i%2==0 else .9) for i,t in enumerate(np.arange(t0,t1,60./bpm))]
def titles(AN,offs,riser=True,quietk=(),page=True):   # a title is written, not slammed: a soft low note under it, then the hand
    FREE[0]=True
    for k,t in CT.items():
        d=Q.w if 0 else None; VID=='o' and fx('whoosh-medium-soft',t+.08,-28); HARD.append(t)
        if k not in quietk: fx('boom-drop-medium',t+.05,-20,cutoff=1.1)
        if VID=='o': chalk(t+.02,.34,-22); chalk(t+.40,.85,-21); chalk(t+1.3,.7,-25,.25)
        else: fx('click-latch-firm',t+.05,-20); fx('foley-card-touch',t+.05,-18); pen(t+.28,.45,-20); pen(t+.64,.5,-20)
    FREE[0]=False; SEEN.extend(t+x for t in CT.values() for x in (0,.7,1.5))
ZERO=('fooled','fisher','remember')   # the music stops and lets these be heard
def finish(AN,offs,music,out,mg=.30,quietk=(),sub_f=.90,sub_open=.55,base='../ann/out/'):
    v=rd(f'voice_{VID}.wav')[:N]; v=np.pad(v,(0,N-len(v))); rm=np.sqrt((v[np.abs(v)>.01]**2).mean()); v*=.125/rm; h=SR//10; q=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,int(.8*SR)),0,None))[::h]; v*=np.interp(np.arange(N),np.arange(len(q))*h,uniform_filter1d(np.clip(.135/np.maximum(q,1e-6),.6,1),5))
    M=np.load(music)[:N]; M=np.pad(M,((0,N-len(M)),(0,0)))
    n=SR//100; e=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,n*4),0,None)); e=maximum_filter1d(e[::n],35); e=uniform_filter1d(np.clip(e/.06,0,1),18); d=np.interp(np.arange(N),np.arange(len(e))*n,e); mm=M*(mg*(1-.60*d))[:,None]
    global F
    # effects make room for the voice: everything above the deep bass drops while he talks; the deep bass is kept in check
    lo=sosfiltfilt(butter(2,220,'low',fs=SR,output='sos'),F,axis=0).astype(np.float32); e2=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,int(.05*SR)),0,None)); e2=uniform_filter1d(np.clip(maximum_filter1d(e2[::480],7)/.07,0,1),5); op=np.arange(N)<OPEN*SR; dk=1-np.where(op,.60,.48)*np.interp(np.arange(N),np.arange(len(e2))*480,e2); FF=(lo*np.where(op,sub_open,sub_f)[:,None]+(F-lo)*dk[:,None]).astype(np.float32); hp=butter(2,30,'high',fs=SR,output='sos'); FF=sosfilt(hp,FF,axis=0).astype(np.float32)
    sys.path.insert(0,'REPO/raiders-channel/newchannel/announcer'); from sample import style
    A=np.zeros((N,2),np.float32); ga=np.ones(N,np.float32); rep=[]
    for k,(take,lv) in AN.items():
        z=rd(f'{base}{take}_cut.wav').astype(np.float64); L_=int(len(z)/.93); z=style(z,'deep')*(lv/.155); t=CT[k]+offs.get(k,.20); i0=int(t*SR); m=min(len(z),N-i0); A[i0:i0+m]+=z[:m]; f=int(.05*SR); ga[i0-f:i0]=np.linspace(1,.42,f); ga[i0:i0+L_]=.42; ga[i0+L_:i0+L_+5*f]=np.linspace(.42,1,5*f); nx=min(q[1] for q in Q.WD if q[1]>CT[k]+.05); rep.append((k,round(t,2),round(t+L_/SR,2),'next line',round(nx,2),'ROOM' if nx-t-L_/SR>.05 else 'TOO LONG'))
    gm=np.ones(N,np.float32); gf=np.ones(N,np.float32)   # the real quotes: same loudness as the narration, music and effects step back while they play
    for b in (json.load(open(f'bites_{VID}.json')) if os.path.exists(f'bites_{VID}.json') else []):
        z=rd(f"bt/{b['k']}.wav"); i0=int((b['t']-b['lead'])*SR); m=min(len(z),N-i0); A[i0:i0+m]+=z[:m,None]; a_,c_=int((b['t']-.05)*SR),int((b['t']+b['d']+.03)*SR)
        for g_,lo_,up in ((gm,0. if b['k'] in ZERO else .34,2.2 if b['k'] in ZERO else .30),(gf,.30,.08)): f1,f2=min(int(.07*SR),max(0,a_)),int(up*SR); g_[max(0,a_)-f1:max(0,a_)]=np.minimum(g_[max(0,a_)-f1:max(0,a_)],np.linspace(1,lo_,f1)); g_[max(0,a_):c_]=lo_; g_[c_:c_+f2]=np.minimum(g_[c_:c_+f2],np.linspace(lo_,1,f2))
        nx=min(q[1] for q in Q.WD if q[1]>b['t']); pv=max([0.]+[q[2] for q in Q.WD if q[2]<=b['t']+.02]); rep.append(('quote',b['k'],b['t'],'after the voice by',round(b['t']-pv,2),'next word in',round(nx-b['t']-b['d'],2)))
    mm=mm*(ga*gm)[:,None]; FF=FF*(ga*gf)[:,None]; o=np.stack([v,v],1)+mm+FF+A; o=np.tanh(o*.95); wf.write(out,SR,o.astype(np.float32)); json.dump(sorted(LOG),open(out.replace('.wav','_log.json'),'w'))
    r_=lambda x:round(float(10*np.log10((x**2).mean()+1e-12)),1); B=lambda x:r_(sosfiltfilt(butter(4,[25,75],'band',fs=SR,output='sos'),x)); [print('announcer',*r) for r in rep]
    print('length',round(TOT,2),'effects',len(LOG),'in the opening',sum(l[0]<OPEN for l in LOG)); P=[p for p in Q.PA]; print('music minus voice',{p:round(r_(mm[int(s0(p)*SR):int((s0(p)+6)*SR)].mean(1))-r_(v[int(s0(p)*SR):int((s0(p)+6)*SR)]),1) for p in P[::4]}); print('effects minus voice',{p:round(r_(FF[int(s0(p)*SR):int(e0(p)*SR)].mean(1))-r_(v[int(s0(p)*SR):int(e0(p)*SR)]),1) for p in P[::4]})
    a=int(OPEN*SR); print('25-75 Hz: opening',B(o[:a].mean(1)),'of',r_(o[:a].mean(1)),'| rest',B(o[a:a+300*SR].mean(1)),'of',r_(o[a:a+300*SR].mean(1)))
    for nm,x in (('voice',v),('music',mm),('fx',FF),('ann',A)): np.save(f'mu/stem_{VID}_{nm}.npy',(x if x.ndim==1 else x.mean(1))[::3].astype(np.float32))
