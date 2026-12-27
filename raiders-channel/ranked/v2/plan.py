# plan.py: every shot. S(start, background, on-top elements, caption on/off, transition, rank)
from gfx import *
import string
WD=json.load(open(D+'words.json')); nm=lambda s:s.lower().strip('.,?!:"')
def w(sec,word,n=0,end=False):
    m=[x for x in WD if x[3]==str(sec) and nm(x[0])==word.lower()]; return m[n][2 if end else 1]
def sec(k): return [x for x in WD if x[3]==str(k)][0][1]
SH=[]; HIDE=[]; HIT=[]
def S(t,bg,els=(),cap=True,tr='cut',k=None,slam=False): SH.append(dict(t=max(0,t-.03),bg=bg,els=list(els),cap=cap,tr=tr,k=k,slam=slam)); return t
class Mix:    # plate + a drawing function that needs (F,t)
    def __init__(s,k,*f): s.k=k; s.f=f; s.p=Plate(k)
    def __call__(s,F,t,u,d): s.p(F,t,u,d); [g(F,t) for g in s.f]
class Dark:
    def __init__(s,*f,c=(6,6,9)): s.c=c; s.f=f
    def __call__(s,F,t,u,d): F[:]=bgr(s.c); [g(F,t) for g in s.f]
def cut(n,h,cx,by,t0,glow=None,dx=0,dy=300,flip=False,rot=0,rot1=None,zoom=.05,gray=False,box_=None,dur=.4,fb=.16):   # cutout that rushes in; by = bottom edge
    def f(F,t):
        u=t-t0
        if u<0: return
        P=cutspr(n,h,glow,flip,gray,box_,fb); e=1-ease(u/dur); r=rot if rot1 is None else rot+(rot1-rot)*eio(u/1.2); blit(F,P,cx+dx*e,by+dy*e+(70 if glow else 0),1+zoom*u,r,clamp(u/.08),.5,1)
    return f
def big(t,s,cx,cy,t0,c=WHT,g=None,mw=900,rot=0,t1=1e9,st=0,**kw): cx,mw=(528,min(mw,765)) if cx in (510,520) else (cx,mw); s=fit(t,s,mw); return pop(T(t,s,c,glow=g,stroke=st,**kw),cx,cy,t0,t1,rot,big=True)
def small(t,s,cx,cy,t0,c=WHT,mw=765,t1=1e9): cx=528 if cx==510 else cx; s=fit(t,s,mw,False); return slide(T(t,s,c,False,sh=.85,stroke=5),cx,cy,t0,0,60,t1)
def hide(a,b): HIDE.append((a,b))
A=ACC; R_=(255,60,60)
# ======================================================= OPENING
S(0,Photo('hurdle',1500,0,.42,.45,(1.02,1.16),punch=.10,par=.07,k=0),[])
S(w('O','jumped'),Photo('hurdle',1500,0,.42,.40,(1.20,1.32),punch=.22,par=.07,k=0),[],tr='zoom')
t=S(w('O','backwards'),Photo('hurdle',1500,0,.36,.30,(1.42,1.60),punch=.35,par=.05,k=0,shake=26,rot=(0,-3)),[big('BACKWARDS',190,520,1235,w('O','backwards'),WHT,R_,800,-6,st=6)],cap=False,tr='flash'); HIT.append(t)
t=w('O','and'); S(t,Mix(2,big('#2',620,540,1120,w('O','only')+.12,A[2],None,1000,0)),[cut('hcut',640,540,800,t,A[2],0,-260,fb=0),small("AND THAT'S ONLY",84,540,850,t,WHT)],cap=False,k=0,tr='whip')
t=w('O','this'); a=w('O','physical'); b=w('O','in'); c=w('O','ranked')
S(t,Photo('stiff',1420,0,.40,.5,(1.02,1.12),k=0),[],tr='whip',cap=False); S(a-.02,Photo('strip',1000,40,.46,.5,(1.02,1.10),k=0),[],cap=False); S(b,Photo('elow',1420,0,.40,.35,(1.05,1.15),k=0),[],cap=False)
title=[big('EVERY',150,510,960,t,WHT,None,800,0,st=8),big('PHYSICAL ADVANTAGE',130,510,1080,a,(255,222,0),None,800,0,st=8),big('IN THE NFL',150,510,1200,b,WHT,None,800,0,st=8),big('RANKED',200,510,1355,c,R_,None,800,-3,st=8)]
for s in SH[-3:]: s['els']+=title
t=w('O','from'); S(t,Mix(8,lambda F,q,t=t:blit(F,handspr(900,(150,150,160)),560,640,1+.03*(q-t),0,1)),[pop(T('#8',330,(170,170,178),sh=.8),540,1010,t+.1),tag('BARELY MATTERS',520,1200,w('O','barely'),(150,150,158),58)],cap=False,k=0,tr='whip')
t2=w('O','to',0); m1=w('O','breaks')
def sil(F,q,t2=t2):   # who is number one? a black shape on a glow
    u=q-t2; g=memo('silg',lambda:(lambda yy,xx:np.clip(1-np.hypot((xx-560)/620,(yy-640)/800),0,1)**1.3)(*np.mgrid[0:H,0:W].astype(np.float32))); k=clamp(u/.3)*(1+.06*math.sin(q*9)); F[:]=(g[...,None]*np.array((0,190,255),np.float32)*k).clip(0,255).astype(np.uint8)
    P=memo('silh',lambda:(lambda s:np.dstack([np.zeros_like(s[...,:3]),s[...,3]]))(cutspr('hstar',1180))); blit(F,P,560,1500,1+.05*u,0,1,.5,1)
S(t2,Dark(sil),[big('#1',420,540,800,w('O','one',1)+.05,(255,222,0),None,900,0,st=0),big('BREAKS THE GAME',150,510,1180,m1,WHT,R_,800,-3,st=6)],cap=False,k=0,tr='flash')
# ======================================================= 8 BIG HANDS
t=sec(8); n=w(8,'big')
S(t,Mix(8,pop(T('8',1050,A[8],sh=0,grad=.6),560,560,t,big=True)),[cut('bhand',1300,560,1960,t+.05,(255,190,80),0,700,dur=.5),big('BIG HANDS',200,510,1290,n,WHT,A[8],800,-3,st=8)],cap=False,tr='flash',slam=True); HIT.append(t)
S(w(8,'every'),Photo('tape',1200,60,.36,.5,(1.0,1.10),pan=(-120,0),par=.03,k=8)); S(w(8,'measure'),Photo('qb',1420,0,.55,.4,(1.0,1.10),k=8),tr='whip')
t=w(8,'panic'); S(t,Mix(8,handruler(t,8.6,'',(255,80,60),red=(9,.55),cnt=False,cy=600)),[big('UNDER 9"',165,510,1195,w(8,'under'),WHT,R_,700,0,st=6),tag('= PANIC',528,1345,w(8,'nine'),R_,92,WHT,rot=-4)],cap=False)
t=w(8,'joe'); S(t,Photo('bface',1420,0,.45,.42,(1.0,1.12),k=8),[],tr='whip'); t=w(8,'measured'); S(t,Mix(8,handruler(t-.1,9.0,'JOE BURROW · 2020 COMBINE',A[8],cy=600)),[],cap=False)
hide(w(8,'exactly')-.4,w(8,'he'))
t=w(8,'he'); S(t,Photo('bjoke',1420,0,.45,.35,(1.0,1.10),k=8),[quote('“Considering retirement after I was informed the football will be slipping out of my tiny hands.”','JOE BURROW, 2020',t+.15,A[8],1165,800,48)],cap=False)
t=w(8,'two'); S(t,Photo('bthrow',1420,0,.52,.38,(1.02,1.14),k=8),[tag('2 YEARS LATER',510,1130,t+.1,A[8],56),big('SUPER BOWL',150,510,1250,w(8,'super'),WHT,A[8],800,0,st=6)],cap=False,tr='whip')
t=w(8,'patrick'); S(t,Photo('rings',1420,0,.45,.35,(1.0,1.10),k=8),[count(0,9.25,w(8,'nine',1),.5,lambda v:'9¼"' if v>9.2 else f'{v:.1f}"',240,WHT,510,1080,glow=A[8],t1=1e9),rings3([w(8,'three'),w(8,'three')+.13,w(8,'three')+.26],[380,510,640],1255,s=130)],tr='whip')
t=w(8,'so'); S(t,Photo('msb',1420,0,.50,.45,(1.04,1.12),k=8,gray=True),[big('LAST PLACE',190,510,1140,w(8,'last'),WHT,R_,800,-7,st=8)])
# ======================================================= 7 LONG ARMS
t=sec(7); n=w(7,'long')
S(t,Mix(7,pop(T('7',1000,A[7],sh=0,grad=.5),560,520,t,big=True)),[cut('gup',1180,540,1700,t+.05,A[7],0,600),lambda F,q,n=n:blit(F,T('LONG',210,WHT,glow=A[7],stroke=6),528,1250,back((q-n)/.25)) if q>=n else None,
  lambda F,q,n=n:(lambda k:letters('ARMS',210,WHT,528,1440,n+.42,lambda i,m,u:(0,0,back(u/.2),0,1),gap=int(5+95*k),glow=A[7],stroke=6)(F,q))(ease((q-n-.5)/.7))],cap=False,tr='flash',slam=True); HIT.append(t)
S(w(7,'in'),Photo('trench',1420,0,.50,.45,(1.0,1.10),par=0,k=7)); t=w(7,'hands'); S(t,Photo('trench',1420,0,.62,.52,(1.40,1.55),par=0,k=7),[ring(620,760,250,190,w(7,'on')-.1,A[7],16)],tr='zoom')
t=w(7,'teams'); S(t,Mix(7,armbars(t,[('IDEAL ARM',34,' ',A[7],t+.1)],A[7],y0=560)),[big('34"',330,510,1080,w(7,'thirty-four'),WHT,A[7],700)],tr='whip'); hide(w(7,'thirty-four')-.05,w(7,'will'))
t=w(7,'will'); S(t,Photo('cface',1420,0,.47,.40,(1.0,1.10),k=7),[count(28,32.625,w(7,'measured'),.65,lambda v:'32⅝"' if v>32.6 else f'{v:.1f}"',270,WHT,520,1110,glow=R_),small('WILL CAMPBELL · TOO SHORT?',46,510,1275,w(7,'measured')+.2,WHT)])
hide(w(7,'thirty-two')-.05,w(7,'and',1))
t=w(7,'and',1); f14=w(7,'fourteen'); P14=[count(0,14,f14,.6,lambda v:str(int(round(v))),430,WHT,510,970,glow=R_),small('PRESSURES ALLOWED',64,510,1185,f14+.25,WHT)]
S(t,Photo('csb1',1420,0,.45,.5,(1.0,1.12),par=0,k=7,dark=.85),P14,tr='whip'); t=w(7,'the',2); S(t,Photo('sea',1420,0,.40,.45,(1.0,1.10),k=7,dark=.85),P14+[tag('MOST BY ANYBODY ALL SEASON',528,1285,w(7,'most'),R_,42,WHT)])
t=w(7,"myles"); S(t,Mix(7,armbars(t-.2,[('WILL CAMPBELL',32.625,'32⅝"',(255,92,72),t),('MYLES GARRETT',35.25,'35¼"',A[7],w(7,"garrett's"))],A[7],y0=470,dy=320)),[],tr='whip')
t=w(7,'that'); f23=w(7,'twenty-three'); P23=[count(0,23,f23,.7,lambda v:str(int(round(v))),430,WHT,510,1010,glow=A[7]),small('SACKS IN ONE SEASON',64,510,1225,f23+.25,WHT)]
S(t,Photo('gsack',1300,0,.28,.45,(1.04,1.16),k=7,par=0),[]); S(f23,Photo('grun',1480,0,.50,.35,(1.0,1.10),k=7),P23,tr='whip'); t=w(7,'nobody'); S(t,Photo('gup',1260,60,.50,.45,(1.0,1.08),k=7),[big('MOST EVER',200,510,1150,w(7,'ever'),WHT,A[7],800,-3,st=8),small('23 SACKS · 2025',54,510,1285,w(7,'ever')+.15,A[7])],cap=False)
# ======================================================= 6 HEIGHT
t=sec(6); n=w(6,'height')
def tall(F,q,t=t,n=n):
    if q>=n: k=back((q-n)/.45,1.2); stretch(F,T('HEIGHT',fit('HEIGHT',260,780),WHT,False,glow=A[6],stroke=6),510,1330,1,.25+1.9*k)
S(t,Mix(6,lambda F,q,t=t:stretch(F,T('6',620,A[6],sh=0,grad=.5),560,1080,1.25,.3+1.45*back((q-t)/.4,1.1)) ),[cut('ehand',900,570,1150,t+.05,A[6],-500,200,fb=0),tall],cap=False,tr='flash',slam=True); HIT.append(t)
t=w(6,'mike'); ft=lambda v:f"{int(v//12)}'{int(round(v%12))}"
S(t,Photo('eport',1420,0,.55,.40,(1.0,1.08),k=6),[vruler(790,330,1190,60,84,1,ft,t,every=6,col=A[6],mark=(77,w(6,'six-five')-.15,.4,' ',40,300),mc=A[6]),big('6\'5"',250,440,1150,w(6,'six-five'),WHT,A[6],560,0,st=8)],tr='cut'); hide(w(6,'six-five')-.05,w(6,'so'))
S(w(6,'so'),Photo('eover',1420,0,.50,.38,(1.0,1.12),k=6),tr='whip'); t=w(6,"he'll"); S(t,Photo('elow',1420,0,.42,.32,(1.12,1.28),k=6),[])
t=w(6,'he'); S(t,Mix(6,bars11(t+.1,A[6])),[small('MIKE EVANS, RECEIVING YARDS, 2014-24',36,505,1200,t+.3,(200,200,206))],tr='whip'); hide(w(6,'eleven')-.1,w(6,'which'))
t=w(6,'which'); S(t,Photo('rice',1150,110,.66,.42,(1.0,1.08),k=6),[big('TIED JERRY RICE',170,510,1240,w(6,'tied'),WHT,A[6],800,-3,st=8)],cap=False)
# ======================================================= 5 JUMPING
t=sec(5); n=w(5,'jumping')
JV=lambda:memo('jv1',lambda:(lambda P:(P*np.concatenate([np.ones(P.shape[0]-130),np.linspace(1,0,130)])[:,None,None]).astype(np.uint8))(pm(Image.open(D+'../cut/jefferson.png'))))
def jj(F,q,t=t): blit(F,JV(),500,1330-200*math.sin(min(1,(q-t)/.9)*math.pi)+260*(1-ease((q-t)/.35)),1.62,-6+6*ease((q-t)/.9),1,.5,1)
S(t,Mix(5,pop(T('5',1000,A[5],sh=0,grad=.5),640,480,t,big=True)),[jj,letters('JUMPING',185,WHT,528,1260,n,lambda i,m,u:(0,-210*abs(math.sin(clamp((u-.05*i)/.42)*math.pi)) if u>.05*i else 0,1 if u>.05*i else 0,0,1),glow=A[5],stroke=6)],cap=False,tr='flash',slam=True); HIT.append(t)
S(w(5,'because'),Photo('jleap',1420,0,.5,.40,(1.0,1.14),k=5,par=0))
t=w(5,'buffalo'); S(t,Photo('j418',1200,120,.42,.5,(1.0,1.12),par=0,k=5),[small('BUFFALO · 2022',56,620,270,t+.05,WHT),big('4TH & 18',230,510,1130,w(5,'fourth'),WHT,A[5],800,-3,st=8)],cap=False,tr='whip')
S(w(5,'the'),Photo('jthrow',1420,0,.5,.5,(1.0,1.14),par=0,k=5)); t=w(5,'justin'); S(t,Photo('jcatch',1400,170,.42,.0,(1.02,1.16),par=0,k=5),[]); t=w(5,'with'); S(t,Photo('jcatch',1400,170,.36,.0,(1.6,1.75),par=0,k=5,punch=.3),[ring(455,300,185,165,t+.05,A[5],18),big('ONE HAND',210,510,1130,w(5,'one'),WHT,A[5],800,-3,st=8)],cap=False,tr='zoom')
t=w(5,'thirty-two'); S(t,Photo('jball',1420,0,.50,.45,(1.0,1.12),k=5),[big('32 YARDS',210,510,1140,t,WHT,A[5],800,0,st=8)],cap=False,tr='whip'); t=w(5,'and',2); S(t,Photo('jlook',1420,0,.52,.40,(1.04,1.12),k=5),[big('WIN IN OT',190,510,1140,w(5,'win'),WHT,A[5],800,0,st=8)],cap=False)
t=w(5,'height'); t3=w(5,'nobody')
YY=lambda ft:1210-(ft-4)*130
def jr(F,q,t=t,t3=t3):   # standing = 6 feet; in the air he plays about 3 feet higher
    u=q-t; k=eio((q-t3-.30)/.5); y=lambda k:YY(6.1)-10+3*130*k
    for j in range(4):
        if 0<k: blit(F,JV(),620,YY(6.1)-10-390*max(0,k-.14*(j+1)),.95,0,.13,.5,0)
    blit(F,JV(),620,YY(6.1)-10-390*k+150*(1-ease(u/.35)),.95,0,clamp(u/.1),.5,0)
S(t,Mix(5,jr),[vruler(300,300,1210,4,11,1,lambda v:f"{int(v)}'",t,right=True,col=A[5]),lambda F,q,t3=t3:[line(F,(316,YY(6.1)),(930,YY(6.1)),(255,255,255),7,5)]+([line(F,(316,YY(6.1)-390*eio((q-t3-.3)/.5)),(930,YY(6.1)-390*eio((q-t3-.3)/.5)),A[5],12,7)] if q>t3+.3 else [])],tr='cut')
# ======================================================= 4 SIZE + STRENGTH
t=sec(4); n=w(4,'size'); n2=w(4,'strength')
S(t,Mix(4,pop(T('4',1000,A[4],sh=0,grad=.5),560,520,t,big=True)),[cut('mline',1100,560,1420,t+.05,A[4],0,900,dur=.35,zoom=.03),big('SIZE',330,510,1030,n,WHT,A[4],800,0,st=8),big('+ STRENGTH',190,510,1250,n2,WHT,A[4],800,0,st=8)],cap=False,tr='flash',slam=True); HIT+=[t]
t=w(4,'derrick'); S(t,Photo('hrun',1420,0,.45,.35,(1.0,1.12),k=4),[big('6\'3"',210,300,1120,w(4,'six-three'),WHT,A[4],320,0,st=8),big('247',210,735,1120,w(4,'two'),WHT,A[4],380,0,st=8),small('POUNDS',46,735,1240,w(4,'two')+.15,A[4])]); hide(w(4,'six-three')-.05,w(4,"that's"))
t=w(4,"that's"); S(t,Photo('hrav',1420,0,.50,.35,(1.0,1.10),k=4),[big('LINEBACKER?',170,510,1140,w(4,'linebacker'),WHT,A[4],800,-3,st=8)],tr='whip'); hide(w(4,"that's"),w(4,'and',1))
t=w(4,'in'); S(t,Photo('hgone',1420,0,.33,.40,(1.05,1.18),k=4,par=.03),[count(0,2000,w(4,'ran'),.95,lambda v:f'{int(round(v)):,}'+('+' if v>1999 else ''),250,WHT,510,1110,glow=A[4]),small('RUSHING YARDS · 2020',54,510,1255,w(4,'ran')+.2,A[4])],tr='whip'); hide(w(4,'two',1)-.6,w(4,'and',2))
t=w(4,'and',2); S(t,Photo('harm',1420,0,.45,.40,(1.05,1.18),k=4,par=0)); t=w(4,'look'); S(t,Photo('stiff',1050,170,.66,.5,(1.0,1.06),k=4),[tag('LITTLE COUSIN',560,1290,w(4,'little'),WHT,56,BLK,rot=3),path([(720,1225),(850,1200),(880,1110)],w(4,'little')+.1,.3,WHT,16)],tr='zoom')
t=w(4,'jordan'); S(t,Photo('mline',1420,0,.52,.40,(1.0,1.10),k=4),[big('6\'8"',210,300,1120,w(4,'six-eight'),WHT,A[4],320,0,st=8),big('365',210,735,1120,w(4,'three'),WHT,A[4],380,0,st=8),small('POUNDS',46,735,1240,w(4,'three')+.15,A[4])],tr='whip'); hide(w(4,'six-eight')-.05,w(4,"he'd"))
t=w(4,"he'd"); S(t,Photo('mrug',1420,0,.50,.45,(1.0,1.12),k=4,par=0),[big('0 DOWNS PLAYED',170,510,1140,w(4,'played'),WHT,R_,800,0,st=8)]); hide(w(4,'played')-.1,w(4,'when'))
t=w(4,'now'); S(t,Photo('mconf',1420,0,.66,.38,(1.0,1.10),k=4),[rings3([w(4,'ring')-.1],[528],1180,s=260)],tr='whip'); t=w(4,'sometimes'); S(t,Photo('mwhite',1420,0,.47,.40,(1.0,1.26),k=4)) 
# ======================================================= 3 FLEXIBILITY
t=sec(3); n=w(3,'flexibility')
def flex(F,q,n=n):
    u=q-n
    if u<0: return
    b=.62*back(u/.9,1.4); X=780; t_='FLEXIBILITY'; s=fit(t_,190,840); 
    for i,c in enumerate(t_):
        v=(i-(len(t_)-1)/2)/((len(t_)-1)/2); blit(F,T(c,s,WHT,False,glow=A[3],stroke=6),510+v*385,1150+170*b*v*v,back((u-.02*i)/.2),v*30*b)
S(t,Mix(3,pop(T('3',1000,A[3],sh=0,grad=.5),560,520,t,big=True)),[cut('vbend',1080,560,1240,t+.05,A[3],500,100,rot=14,rot1=-9,fb=0),flex],cap=False,tr='flash',slam=True); HIT.append(t)
S(w(3,'and'),Photo('vedge',1420,0,.55,.40,(1.0,1.12),k=3)); t=w(3,'the'); S(t,Mix(3,benddiag(t-.05,A[3])),[],tr='whip')
t=w(3,'von'); S(t,Photo('vbend',1420,0,.52,.42,(1.06,1.20),k=3,rot=(2,-11),par=.04),[]); 
t=w(3,'super'); L3=[(w(3,'two'),'2½ SACKS'),(w(3,'two',1),'2 FORCED FUMBLES'),(w(3,'mvp'),'MVP')]
def stk(F,q):
    for i,(a,tx) in enumerate(L3): pop(T(tx,fit(tx,100 if i<2 else 190,740),WHT,glow=A[3],stroke=6),528,1120+i*118+(34 if i==2 else 0),a)(F,q)
S(t,Photo('strip',1000,60,.44,.45,(1.0,1.08),k=3),[tag('SUPER BOWL 50',528,1000,t+.05,A[3],58),stk],cap=False,tr='flash'); S(w(3,'two',1),Photo('vball',1420,0,.55,.35,(1.0,1.10),k=3),[tag('SUPER BOWL 50',528,1000,t-9,A[3],58),stk],cap=False); S(w(3,'mvp'),Photo('vmvp',1420,0,.55,.35,(1.0,1.08),k=3),[tag('SUPER BOWL 50',528,1000,t-9,A[3],58),stk],cap=False,tr='whip')
S(w(3,'you',2),Photo('vsack',1420,0,.45,.45,(1.0,1.12),k=3)); t=w(3,"can't"); S(w(3,'you',4),Photo('vgrin',1300,40,.42,.42,(1.0,1.10),k=3),tr='whip')
# ======================================================= 2 EXPLOSIVENESS
t=sec(2); n=w(2,'explosiveness')
def burst(F,q,n=n):
    u=q-n
    if u<0: return
    k=ease(u/.6); rng=np.random.default_rng(3)
    for i in range(46): a=rng.uniform(0,6.28); r=rng.uniform(300,1150)*k; l=rng.uniform(30,130)*(1-k*.7); x,y=540+r*math.cos(a),700+r*math.sin(a); line(F,(x,y),(x+l*math.cos(a),y+l*math.sin(a)),A[2] if i%3 else WHT,int(rng.integers(6,16)))
S(t,Mix(2,pop(T('2',1000,A[2],sh=0,grad=.5),560,520,t,big=True),burst),[cut('srun',1330,540,1640,t+.05,A[2],0,500,zoom=.06),big('EXPLOSIVENESS',200,510,1240,n,WHT,A[2],820,-3,st=8)],cap=False,tr='flash',slam=True); HIT.append(t)
t=w(2,'zero'); S(t,Mix(2,gauge(t+.05,100,w(2,'hundred',end=True)-t-.1,lambda v:str(int(round(v))),'IN ONE STEP',A[2],cx=540,cy=690,R=350,vmax=100,red=80,s=240)),[],cap=False,tr='zoom')
t=w(2,'remember'); S(t,Photo('hurdle',1500,0,.42,.40,(1.30,1.10),k=2),[tag('REMEMBER THIS?',510,1130,t+.1,A[2],60)],cap=False,tr='flash')
stp=lambda n_,tx,t0:[big(str(n_),270,215,1110,t0,A[2],None,400,0,st=8),big(tx,150,610,1125,t0+.05,WHT,A[2],560,0,st=8)]
t=w(2,'saquon'); S(t,Photo('scatch',1420,0,.60,.60,(1.0,1.12),k=2,par=0),stp(1,'CATCH',w(2,'caught')),cap=False,tr='whip'); t=w(2,'spun'); S(t,Photo('sspin',1420,0,.66,.45,(1.05,1.18),k=2,par=0),stp(2,'SPIN',t),cap=False,tr='whip')
t=w(2,'and'); S(t,Photo('sair',1420,0,.50,.35,(1.05,1.20),k=2,par=0),stp(3,'BLIND HURDLE',w(2,'cleared')),cap=True,tr='whip'); hide(t,w(2,'guy'))
t=w(2,'that',1); S(t,Photo('srun',1420,0,.45,.38,(1.0,1.12),k=2),[count(0,2005,w(2,'ran'),1.3,lambda v:f'{int(round(v)):,}',290,WHT,510,1110,glow=A[2]),small('RUSHING YARDS THAT SEASON',50,510,1270,w(2,'ran')+.2,A[2])]); hide(w(2,'two',1)-.05,w(2,'and',2))
t=w(2,'and',2); S(t,Photo('gcomb',1420,0,.40,.35,(1.0,1.12),k=2),[count(180,272,w(2,'weighed'),.7,lambda v:str(int(round(v))),300,WHT,510,1100,glow=A[2]),small('POUNDS',60,510,1260,w(2,'weighed')+.2,A[2])],tr='whip'); hide(w(2,'two',2)-.05,w(2,'and',3))
t=w(2,'and',3); S(t,Photo('gdl',1420,0,.42,.42,(1.0,1.10),k=2),[vruler(800,330,1190,0,48,3,lambda v:f'{int(v)}"',t,every=4,col=A[2],mark=(41,w(2,'jumped')+.1,.45,' ',40,300),mc=A[2]),big('41"',300,440,1110,w(2,'forty-one'),WHT,A[2],560,0,st=8),small('STRAIGHT UP',54,440,1275,w(2,'forty-one')+.25,A[2],560)]); hide(w(2,'forty-one')-.05,w(2,"that's"))
t=w(2,"that's"); S(t,Photo('gdunk',1300,40,.46,.42,(1.0,1.10),k=2),[big('NOT FAIR',230,510,1130,w(2,'not'),WHT,A[2],800,-3,st=8)],cap=False)
# ======================================================= 1 SPEED
t=sec(1); T1=w(1,'speed'); Y=(255,222,0); K=(10,10,10); RD=(255,40,30)
def black(F,q,t=t): blit(F,T('#1',300,(70,70,76),sh=0),540,760,1+.05*(q-t),0,clamp((q-t)/.5)*clamp((T1-.55-q)/.25))
S(t,Dark(black),[],cap=False,tr='cut',k=2)
def streak(F,q):
    u=q-T1; rng=np.random.default_rng(5)
    for i in range(26): y=rng.uniform(200,1500); L=rng.uniform(300,900); x=((rng.uniform(0,2000)+u*rng.uniform(2600,5200))%2400)-900; line(F,(x,y),(x+L,y-L*.10),WHT if i%3 else RD,int(rng.integers(5,13)))
def spd(F,q):
    u=q-T1; e=1-ease(u/.28)
    for j in range(4,0,-1): blit(F,T('SPEED',fit('SPEED',330,850),RD,sh=0),515-1100*e-34*j*(1-.5*clamp(u)),1130,1,-5,.30*(1-j/6))
    blit(F,T('SPEED',fit('SPEED',330,850),K,sh=0,stroke=12,sc=WHT),515-1100*e,1130,1+.1*max(0,1-abs(u-.3)/.12),-5)
S(T1,Mix(1,pop(T('1',1150,WHT,sh=0),330,520,T1,big=True),streak),[cut('hstar',1560,650,1760,T1,WHT,-900,60,zoom=.08,dur=.3),spd],cap=False,tr='flash',slam=True,k=1); HIT.append(T1)
t=w(1,'hit'); S(t,Mix(1,gauge(t,23.24,w(1,'four',end=True)-t,lambda v:f'{v:.2f}','MPH',RD,cx=540,cy=640,R=360,red=20,s=200),cut('hrun2',1000,560,2165,t+.05,WHT,-500,0,zoom=.03)),[tag('TYREEK HILL',600,238,t+.05,K,52,Y)],cap=False,tr='zoom',k=1)
t=w(1,'in'); S(t,Photo('hstar',1420,0,.50,.35,(1.05,1.18),k=1),[big('IN A REAL GAME',170,510,1140,w(1,'real'),WHT,None,800,-3,st=12),small('2016 kick return · Next Gen Stats tracking',34,510,1260,t+.2,WHT)],cap=False,tr='whip',k=1)
t=w(1,"nobody's"); S(t,Photo('haway',1420,0,.50,.45,(1.05,1.22),k=1),[count(20,23.24,t,.4,lambda v:f'{v:.2f} MPH',240,Y,510,1110,stroke=12,sh=0),small('FASTEST BALL CARRIER EVER TRACKED',42,510,1250,t+.3,WHT)],tr='cut',k=1)
t=w(1,'but'); S(t,Photo('rgo',1420,0,.47,.42,(1.0,1.10),k=1,gray=True,dark=.85),[big('NOT ENOUGH',190,510,1140,w(1,"isn't"),WHT,RD,800,-3,st=8)],cap=False,tr='flash',k=1)
t=w(1,'john'); S(t,Photo('rface',1420,0,.60,.42,(1.0,1.12),k=1,gray=True),[count(0,4.22,w(1,'ran'),.75,lambda v:f'{v:.2f}',300,WHT,510,1100,glow=RD),small('JOHN ROSS · 40-YARD DASH',50,510,1265,w(1,'ran')+.2,WHT)],k=1); hide(w(1,'ran')-.05,w(1,'got'))
def picks(t0,t2):
    def card(n,num,name,c,gray):
        def mk():
            a=img(n).copy(); h=round(1254*820/410); a=a[:min(a.shape[0],h)]; a=cv2.resize(a,(410,820)) if a.shape[0]>=h else cv2.resize(a[:, (a.shape[1]-a.shape[0]//2)//2:(a.shape[1]+a.shape[0]//2)//2],(410,820)); 
            if gray: g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); a=cv2.merge((g,g,g))
            a=(a*np.concatenate([np.ones(480),np.linspace(1,.12,340)])[:,None,None]).astype(np.uint8); im=Image.fromarray(a[...,::-1]).convert('RGBA'); d=ImageDraw.Draw(im); d.rectangle((0,0,409,819),outline=c+(255,),width=10); d.text((205,640),num,font=font(150,'900i'),fill=c+(255,),anchor='mm'); d.text((205,755),name,font=font(50,'900'),fill=(255,255,255,255),anchor='mm'); return pm(im)
        return memo(('card',n),mk)
    A_=card('rpick','#9','ROSS',(200,200,206),True); B_=card('mpick','#10','MAHOMES',Y,False)
    return lambda F,q:(slide(A_,350,740,t0,-500,0,rot=-2)(F,q),slide(B_,785,760,t2,500,0,rot=2)(F,q))
t=w(1,'got'); S(t,Mix(9,picks(t,w(1,'before'))),[small('2017 NFL DRAFT',58,600,268,t+.1,WHT)],tr='whip',k=1)
t=w(1,'and',1); S(t,Photo('rdrop',1420,0,.50,.38,(1.0,1.12),k=1,gray=True),[count(0,11,w(1,'eleven')-.1,.4,lambda v:str(int(round(v))),380,WHT,510,1080,glow=RD),small('CAREER TOUCHDOWNS',60,510,1270,w(1,'eleven'),WHT)],k=1); hide(w(1,'eleven')-.05,w(1,'so'))
t=w(1,'so'); S(t,Photo('hface',1420,0,.50,.40,(1.0,1.26),k=1,punch=0,par=.06),[],tr='flash',k=1)
t=w(1,'super'); S(t,Mix(1,streak,cut('mroar',1380,560,1760,t,WHT,0,500,zoom=.05)),[big('SUPER BOWL 54',190,510,1200,t,Y,None,800,-3,st=12)],cap=False,tr='flash',k=1); HIT.append(t)
t=w(1,'the',2); f3=w(1,'third'); sc=score([(t,20,10,'4TH QTR'),(f3,20,10,'4TH QTR|3RD & 15')],t,1160)
S(t,Photo('mdown',1420,0,.45,.42,(1.0,1.12),k=1),[sc],tr='whip',k=1); S(f3,Photo('sbdef',1420,0,.5,.35,(1.0,1.10),k=1,par=0),[sc],k=1)
t=w(1,'hill',1); y44=w(1,'forty-four'); S(t,Photo('hcatch',1460,0,.60,.45,(1.0,1.18),k=1),[field(w(1,'deep')-.2,44,Y,y=1080),big('44 YARDS',230,510,1290,y44,Y,None,765,0,st=12)],tr='whip',k=1); hide(w(1,'forty-four')-.05,w(1,'the',3))
t=w(1,'the',3); fl=w(1,'flips'); S(t,Photo('kelce',1420,0,.50,.45,(1.0,1.12),k=1),[score([(t-1,20,10,'4TH QTR'),(w(1,'score')+.1,20,31,'21|STRAIGHT')],t-9,1160),big('FLIPS',230,510,930,fl,Y,None,800,-6,t1=w(1,'chiefs',1),st=12)],tr='zoom',k=1)
t=w(1,'and',4); S(t,Photo('champ',1180,60,.42,.45,(1.0,1.10),k=1),[big('CHAMPIONS',200,510,1200,w(1,'win'),Y,None,800,-3,st=12)],cap=False,tr='flash',k=1); HIT.append(t)
t=w(1,'you'); t2=w(1,'you',1); t3=w(1,'you',2)
def chk(x,y,a): return lambda F,q:[line(F,*L) for L in (((x,y),(x+55*ease((q-a)/.1),y+55*ease((q-a)/.1)),BLK,54),((x+55,y+55),(x+55+125*ease((q-a-.09)/.13),y+55-150*ease((q-a-.09)/.13)),BLK,54),((x,y),(x+55*ease((q-a)/.1),y+55*ease((q-a)/.1)),(60,230,110),32),((x+55,y+55),(x+55+125*ease((q-a-.09)/.13),y+55-150*ease((q-a-.09)/.13)),(60,230,110),32))] if q>a+.1 else ([line(F,(x,y),(x+55*ease((q-a)/.1),y+55*ease((q-a)/.1)),(60,230,110),32)] if q>a else None)
S(t,Photo('hcov',1420,0,.62,.45,(1.0,1.10),k=1),[small('YOU CAN TEACH A',70,510,1010,t,WHT),big('ROUTE',230,440,1170,w(1,'route')-.05,WHT,None,620,0,st=12),chk(790,1160,w(1,'route')+.12)],cap=False,tr='whip',k=1)
S(t2,Photo('mline',1420,0,.52,.40,(1.0,1.10),k=1),[small('YOU CAN TEACH A',70,510,1010,t2,WHT),big('BLOCK',230,440,1170,w(1,'block')-.05,WHT,None,620,0,st=12),chk(790,1160,w(1,'block')+.12)],cap=False,tr='whip',k=1)
S(t3,Mix(1,streak,cut('mill',1420,560,1780,t3,WHT,-900,0,zoom=.06,dur=.3)),[big("YOU CAN'T TEACH",200,510,1110,w(1,"can't"),WHT,None,765,-3,st=12),big('THAT',300,510,1300,w(1,'that'),Y,None,765,-3,st=14)],cap=False,tr='flash',k=1)
# ======================================================= END CARD
t=sec('E'); END=WD[-1][2]+2.25
def endbg(F,q,t=t):
    P,Q=plate(4),plate(1); F[:]=P[80:80+H,80:80+W]; m=memo('endm',lambda:(lambda a:(cv2.fillConvexPoly(a,np.array([(640,0),(1080,0),(1080,1920),(430,1920)]),255,cv2.LINE_AA),cv2.merge((a,a,a)))[1])(np.zeros((H,W),np.uint8))); cv2.copyTo(Q[80:80+H,80:80+W],m[...,0],F); line(F,(640,-10),(430,1930),WHT,14)
S(t,Dark(endbg,cut('hrav',1090,270,1330,t,A[4],-500,0,zoom=.012),cut('hstar',1290,800,1440,t,WHT,500,0,zoom=.012)),[big('SIZE',230,225,1150,w('E','size'),WHT,A[4],330,0,st=10),big('SPEED',230,735,1150,w('E','speed'),Y,None,420,0,st=14),pop(T('OR',70,WHT,False,stroke=10),455,1155,w('E','beats')),tag('TELL ME WHY ↓',500,1345,w('E','tell'),RD,80,WHT)],cap=False,tr='flash',k=1); HIT.append(t)
SH.sort(key=lambda s:s['t']); N=int(END*FPS)
for i,s in enumerate(SH):
    s['d']=(SH[i+1]['t'] if i+1<len(SH) else END)-s['t']
    if s['k'] is None: x=s['t']+.05; q=[k for k in S_ if k[0]<=x][-1][1] if (S_:=[(sec(k),k) for k in ('O','8','7','6','5','4','3','2','1','E')]) else 0; s['k']=0 if q=='O' else 1 if q=='E' else int(q)
