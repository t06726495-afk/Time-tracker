# plan_i.py: the new fast opening (its own little timeline); ends exactly where the first title card lands
from G import *
WD=json.load(open(D+'words_i.json')); nz=lambda x:x.lower().strip('.,?!"“”').replace('’',"'"); TI=30.25
def w(x,n=0): L=[q for q in WD if nz(q[0])==x]; return L[n][1]
def we(x,n=0): L=[q for q in WD if nz(q[0])==x]; return L[n][2]
SH=[]
def S(t,bg,els=(),k=0,tr='cut',cap=True,fx=()): SH.append(dict(t=max(0.,float(t)),bg=bg,els=[e for e in els if e],k=k,tr=tr,cap=cap,lab=False,fx=list(fx)))
# ---- punchy extras
def slam(t,s,cx,cy,t0,col=WHT,t1=1e9,rot=0,mw=None,glow=None,k0=1.5,tr=0,drift=.02):   # word flies in from the camera and stops dead
    s=fit(t,s,mw,'An',tr) if mw else s; Q=T(t,s,col,'An',tr,glow=glow,sh=.85)
    def f(F,t_):
        u=t_-t0
        if u<0 or t_>=t1: return
        e=ease(u/.13); blit(F,Q,cx,cy,1+k0*(1-e)+drift*u,rot,clamp(u/.05+.25)*clamp((t1-t_)/.06))
    return f
def shake(ts,a=22,z=1.03):   # the whole picture jolts
    def f(F,t):
        u=min([t-q for q in ts if t>=q] or [9])
        if u<.42: q=a*math.exp(-u*11); zz=1+(z-1)*math.exp(-u*7); M=np.float32([[zz,0,W/2*(1-zz)+q*math.sin(u*95)],[0,zz,H/2*(1-zz)+q*math.cos(u*83)]]); F[:]=cv2.warpAffine(F,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    return f
def split(ts,a=16,dur=.16):   # red and blue pull apart for a moment
    def f(F,t):
        u=min([t-q for q in ts if t>=q] or [9])
        if u<dur: d=int(a*(1-u/dur)); d and (F.__setitem__((slice(None),slice(d,None),2),F[:,:-d,2].copy()),F.__setitem__((slice(None),slice(None,-d),0),F[:,d:,0].copy()))
    return f
def rays(t0,dur=.55,c=(255,246,226),cx=960,cy=480,n=90,seed=1,op=.8):   # speed lines shooting out from the middle
    r=np.random.default_rng(seed); A=r.random(n)*2*np.pi; R0=430+r.random(n)*380; Wd=.004+r.random(n)*.012; L_=500+r.random(n)*900
    def f(F,t):
        u=t-t0
        if not 0<=u<dur: return
        e=ease(u/dur); G=np.zeros((H//2,W//2,3),np.uint8)
        for a,r0,w_,l in zip(A,R0,Wd,L_):
            q=r0+700*e; P=[(cx+math.cos(a+s)*rr,cy+math.sin(a+s)*rr) for s,rr in ((0,q),(w_,q+l),(-w_,q+l))]; cv2.fillPoly(G,[np.int32(np.array(P)/2)],bgr(c),cv2.LINE_AA)
        cv2.add(F,cv2.convertScaleAbs(cv2.resize(G,(W,H)),alpha=op*(1-u/dur)**1.3),F)
    return f
def fl(ts,k=.8,d=.13,c=WHT):
    def f(F,t):
        u=min([t-q for q in ts if t>=q] or [9])
        if u<d: flash(F,k*(1-u/d)**1.6,c)
    return f
def zcut(ts,d=.12,k=.30):   # every hard cut lands with a quick push-in
    def f(F,t):
        u=min([t-q for q in ts if t>=q] or [9])
        if u<d: z=1+k*(1-u/d)**2; s=cv2.resize(F,(W//2,H//2),interpolation=cv2.INTER_AREA); A=np.zeros((H//2,W//2,3),np.uint16); 
        else: return
        for i in range(5): zz=z*(1+.07*(z-1)/k*i); A+=cv2.warpAffine(s,np.float32([[zz,0,W/4*(1-zz)],[0,zz,H/4*(1-zz)]]),(W//2,H//2),borderMode=cv2.BORDER_REFLECT_101)
        F[:]=cv2.resize((A//5).astype(np.uint8),(W,H))
    return f
def mag(z,cx,cy): return lambda F,t:F.__setitem__(slice(None),cv2.warpAffine(F,np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101))
def push(t0,z0,z1,d,cx,cy): return lambda F,t:mag(z0+(z1-z0)*eio((t-t0)/d),cx,cy)(F,t)
CUTS=[]; HITS=[]
# ---- 1. seven players in three and a half seconds
P7=[('dyrun1',dict(z=(1.55,1.72),fx=.605,fy=.50)),('laball',dict(z=(1.05,1.14))),('petenn',dict(z=(1.05,1.14))),('clcut',dict(z=(1.62,1.74),fx=.46,fy=.29)),('prrun',dict(z=(1.05,1.15))),('dupoint',dict(z=(1.02,1.10),fy=.34)),('darun',dict(z=(1.04,1.14),gray=1.))]
ts=[0,w('seven')-.03,w('college')+.03,w('were'),w('supposed')+.22,w('take')-.03,w('nfl')-.50]; KS=[7,4,5,3,6,2,1]; tN=w('nfl')-.03
sv=[slam('7',560,960,430,w('seven')-.03,t1=w('college')+.03,k0=.8),slam('COLLEGE',330,960,330,w('college')-.02,t1=w('were')),slam('STARS',330,960,620,w('stars')-.05,GLD,t1=w('were')),slam('TAKE OVER',250,960,215,w('take')-.03,t1=w('heisman')-.72)]
for (n,a),t,k in zip(P7,ts,KS): S(t,Photo(n,k=k,punch=.10,low=.45,dark=.86,**a),sv+([slam('THE NFL',430,960,575,tN,GLD,glow=(120,70,0)),rays(tN)] if k==1 else []),k=0,fx=[shake([tN],26),split([t,tN])])
CUTS+=ts[1:]; HITS+=[tN]
# ---- 2. Heisman
t=w('one')-.05; th=w('heisman')-.04
S(t,Photo('heisman',z=(2.1,2.25),fx=.60,fy=.30,punch=.12,low=.5),[],fx=[zcut([t])])
S(th,Room(0),[rays(th,.7,(255,214,120),cx=1340,cy=520),spr(cutspr('heisman',1010,(255,190,70),fb=.0),1370,560,-1,z=(1.0,1.10),d=2.2),slam('HEISMAN',300,560,400,th,GLD,mw=880,glow=(130,80,0)),slam('TROPHY WINNER',120,560,590,th+.22,WHT,mw=840,k0=.5)],fx=[fl([th],.8,.16,(255,226,150)),shake([th],18)])
CUTS+=[t]; HITS+=[th]
# ---- 3. the catch
t=w('one',1)-.05; tc=w('nobody')-.05; tb=w('believe')-.04
S(t,Clip('catch',[(0,3.75),(tc-t,5.05)],full=True,z=(1.0,1.18),fx=.40,fy=.62),[],fx=[zcut([t])])
S(tc,Clip('catch',[(0,5.10),(tb-tc,6.70)],full=True,z=(1.22,1.42),fx=.63,fy=.69,flow=True),[],fx=[split([tc],12)])
S(tb,Photo('prcatch',z=(1.10,1.24),fx=.5,low=.45,punch=.14),[slam('NO WAY',330,960,250,tb+.02,WHT,k0=.9)],fx=[fl([tb],.9,.14),shake([tb],24),split([tb])])
CUTS+=[t,tc]; HITS+=[tb]
# ---- 4. the freshman (still a dark figure: his face is saved for his own story)
t=w('one',2)-.05; tw_=w('won',1)-.05; tf=w('freshman')-.04; sil=lambda h,c=(255,90,84):cutspr('clcut',h,c,box_=(.02,0,.98,.68),mode='sil',fb=.2)
S(t,Clip('osucrowd',[(0,0),(4.2,1.4)],full=True,bright=.60,gray=.35,z=(1.0,1.08)),[spr(sil(860),1340,1090,t-1,z=(1.02,1.12),ay=1),slam('TITLE-WINNING',170,520,400,w('scored')-.04,mw=820,k0=.6),slam('TOUCHDOWN',230,520,600,w('touchdown')-.04,(255,96,88),mw=820,k0=.8)],k=3,fx=[zcut([t])])
S(tw_,Clip('osucrowd',[(0,.5),(4.2,1.9)],full=True,bright=.60,gray=.35,z=(1.5,1.7),fx=.7),[spr(sil(1240),1180,1500,t-1,z=(1.02,1.12),ay=1),slam('NATIONAL',250,470,330,w('national')-.04,mw=800,k0=.7),slam('CHAMPIONS',250,470,560,w('title')-.04,GLD,mw=800,k0=.7)],k=3,fx=[zcut([tw_])])
def redbg(F,t,u,d): Room(3)(F,t,u,d); tint(F,(200,20,24),.42)
S(tf,redbg,[rays(tf,.8,(255,170,150)),slam('FRESHMAN',470,960,400,tf,WHT,mw=1780,k0=1.6),spr(sil(700,(255,150,140)),960,1120,t-1,z=(1.02,1.10),ay=1)],k=3,fx=[fl([tf],.9,.14),shake([tf],34,1.05),split([tf],24,.22)])
CUTS+=[t,tw_]; HITS+=[tf]
# ---- 5. six million, and a locked door
t=w('and')-.04; t6=w('six')-.05; tb=w('before')-.05; tl=w('let')-.05
S(t,Room(2),[spr(contract('??????????','5 YEARS',0,who='??????????'),960,520,t-.05,dy=260,rot=4,z=(1.12,1.22),d=2.2,fade=.10),sign(960-250*1.15,520+390*1.12,w('signed')-.02,s=1.05)],k=2,fx=[zcut([t])])
S(t6,Room(2),[rays(t6+.95,.7,(255,226,150),cy=470),slam('UP TO',130,960,190,t6,WHT,k0=.4),count(0,6e6,t6,.95,lambda v:f'${v:,.0f}',330,GLD,960,470,ax=.5,mw=1700,glow=(120,70,0))],k=2,fx=[shake([t6+.95],24),fl([t6+.95],.5,.12,(255,226,150))])
S(tb,Room(2),[doors(tb-.1,[('THE NFL',"NOT YET",tl,'shut')],cy=390),push(tb,1.20,1.42,2.3,960,350)],k=2,fx=[zcut([tb]),shake([tl],24)])
CUTS+=[t,t6,tb]; HITS+=[t6+.95,tl]
# ---- 6. then they lost it all: seven pictures pop up, then go dark one after another
tg=we('in')+.10; tA=w('all')-.05; tT=w('they')
FX={7:('dyclose',.66,.0,1.),6:('prcut',.45,.05,.60),5:('petenn',.44,.0,1.),4:('larun',.37,.0,1.),3:('clcut',.465,.0,.60),2:('dupoint',.57,.0,.95),1:('dahcolor',.47,.0,1.)}   # photo, middle of the strip, top, part of the height
def strip(k):
    def mk():
        n,fx,yt,q=FX[k]; a=img(n); h,w_=a.shape[:2]; bw=W//7+1; ch=int(h*q); cw=int(ch*bw/H); y0=int(min(h-ch,h*yt)); x0=int(clamp(w_*fx-cw/2,0,w_-cw)); a=cv2.resize(a[y0:y0+ch,x0:x0+cw],(bw,H),interpolation=cv2.INTER_AREA if ch>H else cv2.INTER_CUBIC).astype(np.float32); g=a@np.array([.114,.587,.299],np.float32); c=np.array(bgr(ACC[k]),np.float32)
        if k==1: a=np.repeat(g[...,None],3,2)
        y=np.linspace(0,1,H)[:,None,None]; col=a*1.04*(1-.55*np.clip((y-.72)/.28,0,1))+c*.16*np.clip((y-.5)/.5,0,1); dk=np.repeat(g[...,None],3,2)*np.array((.30,.26,.26),np.float32)*(1-.6*np.clip((y-.72)/.28,0,1))
        return [v.clip(0,255).astype(np.uint8) for v in (col,dk)]
    return memo(('st7',k),mk)
TP=[tg+.075*i for i in range(7)]; TD=[tT+.02+(tA-tT-.02)*i/6 for i in range(7)]
def strips(F,t,u,d):
    F[:]=7; bw=W/7
    for i,k in enumerate(ORD):
        q=t-TP[i]
        if q<0: continue
        c,dk=strip(k); X0=int(i*bw); X1=min(W,int((i+1)*bw)-6 if i<6 else W); y=int((1-ease(q/.12))*(H if i%2 else -H)); b=clamp((t-TD[i])/.07); a=cv2.addWeighted(c,1-b,dk,b,0) if b<1 else dk; fl_=max(0,1-(t-TD[i])/.09) if t>=TD[i] else max(0,.7-q/.16)
        if fl_>0: a=cv2.addWeighted(a,1-fl_*.8,np.full_like(a,250),fl_*.8,0)
        y0,y1=max(0,y),min(H,H+y); y1>y0 and F.__setitem__((slice(y0,y1),slice(X0,X1)),a[y0-y:y1-y,:X1-X0])
S(tg-.02,strips,[shade(tA,.55),slam('THEY LOST',190,960,165,w('lost')-.04,WHT,k0=.4),slam('IT ALL',560,960,565,tA,RED,k0=1.4,glow=(90,0,0)),rays(tA,.7,(255,120,110))],fx=[shake([tA],40,1.06),fl([tA],.8,.12),split([tA],28,.25)])
HITS+=[tA]
# ---- 7. fifteen games
t=w('put')-.06; t15=w('15')-.04; tF=w('fifteen')-.05; ta=w('played')-.2
def games17(F,t_,u,d):
    Room(0)(F,t_,u,d); n=17; g=96; x0=960-(n-1)/2*g; v=round(15*ease((t_-ta)/(t15-ta)))
    for i in range(n):
        x=x0+i*g; on=v>=i+1; tx_=ta+(t15-ta)*(1-(1-min(1,(i+.5)/15))**(1/3)); blit(F,box(78,112,12,(30,31,40),255,(92,92,104),3),x,760,ease((u-.018*i)/.2),0,clamp((u-.018*i)/.1))
        if on: a=memo(('on',i),lambda:t_); q=clamp((t_-tx_)/.14); blit(F,box(78,112,12,GLD,255),x,760,1+.35*(1-ease(q))); blit(F,T(str(i+1),50,INK,'An',sh=0),x,760)
    label('ONE NFL REGULAR SEASON TODAY: 17 GAMES',x0-39,868,t_-u+.15,0,42)(F,t_)
S(t,games17,[slam('ALL SEVEN, COMBINED',96,960,140,w('seven',1)-.04,k0=.4),count(0,15,ta,t15-ta,lambda v:f'{v:.0f}',400,GLD,960,385,ax=.5,glow=(120,70,0)),slam('NOT EVEN ONE FULL SEASON',92,960,632,w('games')-.04,(255,84,74),k0=.6)],fx=[zcut([t]),shake([t15],26),fl([t15],.5,.12,(255,226,150))])
S(tF,Black,[rays(tF,.9,(255,214,120)),slam('15',1150,960,520,tF,GLD,glow=(140,80,0),k0=2.2,drift=.05)],cap=False,fx=[fl([tF],.9,.15,(255,226,150)),shake([tF],44,1.06),split([tF],30,.25)])
CUTS+=[t]; HITS+=[t15,tF]
# ---- 8. the lineup: seven dark figures land one by one, then the light goes looking
t=w('and',2)-.06; TL=[t+.10+.155*i for i in range(7)]; tg2=w('guy')-.05; tq=w('guess')-.05
LN=Lineup(z=(1.,1.0))
def slamline(F,t_,u,d):
    B=stagebg(); x=int(40+20*math.sin(t_*.2)); F[:]=B[:,x:x+W]
    for i,k in enumerate(ORD):
        q=t_-TL[i]
        if q<0: continue
        X=LX(k); n,h,dx,*_=FIG[k]; e=ease(q/.13); L=max(0,1-q/.30)
        if L>0: blitadd(F,beam(k),X,H/2-77,L)
        Q=fig(k,'sil'); Q=cv2.convertScaleAbs(Q,alpha=1+1.0*L) if L>0 and q>.04 else Q; Q=np.dstack([np.minimum(Q[...,:3],Q[...,3:]),Q[...,3]]) if L>0 and q>.04 else Q; blit(F,Q,X+dx,838,1+1.1*(1-e),0,clamp(q/.05),.5,1); blit(F,T(str(k),46,(120,118,114),'An',sh=.4),X,884,1,0,clamp(q/.1))
S(t,slamline,[slam('ALL 15 =',130,960,110,w('every')-.04,WHT,k0=.4) if 0 else None],fx=[zcut([t])]+[shake([q+.10 for q in TL],13,1.012)])
ts_=TL[6]+.34; tend=tq+.42
RT=[]; q_=ts_; g_=.085
while q_<tend-.12: RT.append(q_); q_+=g_; g_*=1.105
RO=[3,6,1,5,2,7,4]; RK=[RO[i%7] if i//7%2==0 else RO[(i*3+2)%7] for i in range(len(RT))]
RK=[k if i==0 or k!=RK[i-1] else ORD[(ORD.index(k)+3)%7] for i,k in enumerate(RK)]
if RK[-1]==2: RK[-1]=5   # the light must not stop on the answer
def roulette(F,t_,u,d):   # the light jumps from player to player, slower and slower, and goes out before it settles
    slamline(F,t_,u,d); i=max(0,sum(1 for q in RT if q<=t_)-1); k=RK[i]; X=LX(k); n,h,dx,*_=FIG[k]; a=.35+.65*math.exp(-(t_-RT[i])*2.2)*1.; blitadd(F,beam(k),X,H/2-77,a); blit(F,fig(k),X+dx,838,1+.05*math.exp(-(t_-RT[i])*14),0,1,.5,1); blit(F,T(str(k),60,ACC[k],'An',sh=.4),X,884)
    p=(t_-ts_)/max(.1,tend-ts_); mag(1+.10*eio(p),960,900)(F,t_)
# sw=lambda q:clamp((q-ts_)/.75)*6 if q<ts_+.8 else 6-5*eio((q-ts_-.8)/1.0)+.9*math.sin((q-ts_)*7)*.4
S(ts_,roulette,[slam('WHO IS IT?',190,960,130,tg2,GLD,k0=.6,glow=(110,60,0))],fx=[])
S(tq+.42,Black,[],cap=False)
SH.sort(key=lambda s:s['t']); TOT=TI+99; END=TI
for a,b in zip(SH,SH[1:]+[dict(t=TI)]): a['d']=b['t']-a['t']
if __name__=='__main__':
    for i,x in enumerate(SH): print(i,round(x['t'],2),round(x['d'],2),'|',' '.join(q[0] for q in WD if x['t']-.06<=q[1]<x['t']+x['d']-.06))
