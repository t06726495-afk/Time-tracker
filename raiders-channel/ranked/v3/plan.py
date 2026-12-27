# plan.py: every shot of the 8-minute version. S(start, background, on-top elements, captions on/off, transition, rank, title slam)
from gfx2 import *
WD=json.load(open(D+'words.json')); nm=lambda s:s.lower().strip('.,?!:"')
def w(p,word,n=0,end=False):   # p: a rank ('8') or one piece of it ('8.1')
    m=[x for x in WD if (x[4] if '.' in str(p) else x[3])==str(p) and nm(x[0])==word.lower()]; return m[n][2 if end else 1]
def sec(k): return [x for x in WD if x[3]==str(k)][0][1]
NAMES={8:'BIG HANDS',7:'LONG ARMS',6:'HEIGHT',5:'JUMPING',4:'SIZE + STRENGTH',3:'FLEXIBILITY',2:'EXPLOSIVENESS',1:'SPEED'}
SH=[]; HIDE=[]; HIT=[]; A=ACC; RED=(255,60,60); Y=(255,222,0); K=(10,10,10); RD=(255,40,30)
def S(t,bg,els=(),cap=True,tr='cut',k=None,slam=False): SH.append(dict(t=max(0,t-.03),bg=bg,els=list(els),cap=cap,tr=tr,k=k,slam=slam)); return t
class Mix:    # rank plate + drawing functions
    def __init__(s,k,*f): s.k=k; s.f=f; s.p=Plate(k)
    def __call__(s,F,t,u,d): s.p(F,t,u,d); [g(F,t) for g in s.f]
class Dark:
    def __init__(s,*f,c=(6,6,9)): s.c=c; s.f=f
    def __call__(s,F,t,u,d): F[:]=bgr(s.c); [g(F,t) for g in s.f]
def cut(n,h,cx,by,t0,glow=None,dx=0,dy=300,flip=False,rot=0,rot1=None,zoom=.03,gray=False,box_=None,dur=.4,fb=.0):   # cutout that rushes in; by = bottom edge
    def f(F,t):
        u=t-t0
        if u<0: return
        P=cutspr(n,h,glow,flip,gray,box_,fb); e=1-ease(u/dur); r=rot if rot1 is None else rot+(rot1-rot)*eio(u/1.2); blit(F,P,cx+dx*e,by+dy*e+(70 if glow else 0),1+zoom*u,r,clamp(u/.08),.5,1)
    return f
LC,RC=490,1500     # text columns: left (ladder side) and right
def big(t,s,cx,cy,t0,c=WHT,g=None,mw=700,rot=0,t1=1e9,st=8,**kw): s=fit(t,s,mw); return pop(T(t,s,c,glow=g,stroke=st,**kw),cx,cy,t0,t1,rot,big=True)
def small(t,s,cx,cy,t0,c=WHT,mw=700,t1=1e9): s=fit(t,s,mw,False); return slide(T(t,s,c,False,sh=.85,stroke=6),cx,cy,t0,0,60,t1)
def hide(a,b): HIDE.append((a-.02,b))
TX=lambda k,sz,x,y,t:pop(T(str(k),sz,A[k],sh=0,grad=.55),x,y,t,big=True)     # giant rank number behind the title
num=lambda v:str(int(round(v)))
# ======================================================= OPENING
S(0,Photo('Whurdle',fy=.40,z=(1.0,1.08),punch=.12,par=.07),[])
S(w('O','jumped'),Photo('Whurdle',fx=.42,fy=.30,z=(1.22,1.34),punch=.22,par=.07),[],tr='zoom')
t=S(w('O','backwards'),Photo('Whurdle',fx=.36,fy=.25,z=(1.55,1.75),punch=.35,par=.05,shake=26,rot=(0,-3)),[big('BACKWARDS',250,1000,800,w('O','backwards'),WHT,RED,1500,-4)],cap=False,tr='flash'); HIT.append(t)
t=w('O','and'); S(t,Mix(2),[cut('hcut',720,600,900,t,A[2],0,-260),small("AND THAT'S ONLY",86,1500,270,t),big('#2',540,1510,580,w('O','only')+.12,A[2],None,900)],cap=False,k=0,tr='whip')
t=w('O','this'); a,b,c=w('O','physical'),w('O','in'),w('O','ranked')
S(t,Photo('Wstiff',fy=.4,scrim='B',z=(1.0,1.08)),[],tr='whip',cap=False); S(a-.02,Photo('Wstrip',fy=.4,scrim='B',z=(1.0,1.08)),[],cap=False); S(b,Photo('Wjleap',fy=.4,scrim='B',z=(1.0,1.08)),[],cap=False); S(c,Photo('Wsrun',fy=.4,scrim='B',z=(1.0,1.08)),[],cap=False)
for s in SH[-4:]: s['els']+=[big('EVERY PHYSICAL',180,1000,560,w('O','every'),WHT,None,1500),big('ADVANTAGE IN THE NFL',180,1000,715,w('O','advantage'),Y,None,1500),big('RANKED',260,1000,905,c,RED,None,1500,-2)]
t=w('O','from'); S(t,Mix(8,lambda F,q,t=t:blit(F,handspr(860,(150,150,160)),620,520,1+.03*(q-t),0,1)),[pop(T('#8',420,(176,176,186),sh=.8),1400,420,t+.1),tag('BARELY MATTERS',1400,700,w('O','barely'),(150,150,158),74)],cap=False,k=0,tr='whip')
t2=w('O','to')
def glowbg(F,q,t2): g=memo('silg',lambda:(lambda yy,xx:np.clip(1-np.hypot((xx-620)/900,(yy-480)/640),0,1)**1.3)(*np.mgrid[0:H,0:W].astype(np.float32))); k=clamp((q-t2)/.3)*(1+.06*math.sin(q*9)); F[:]=(g[...,None]*np.array((0,190,255),np.float32)*k).clip(0,255).astype(np.uint8)
def sil(t2):   # who is number one? a black shape on a glow
    def f(F,q): glowbg(F,q,t2); P=memo('silh',lambda:(lambda s:np.dstack([np.zeros_like(s[...,:3]),s[...,3]]))(cutspr('hstar',1060,fb=0))); blit(F,P,620,1090,1+.05*(q-t2),0,1,.5,1)
    return f
S(t2,Dark(sil(t2)),[big('#1',520,1400,420,w('O','one',1)+.05,Y,None,900,st=0),big('BREAKS THE GAME',150,1380,740,w('O','breaks'),WHT,RED,880,-3)],cap=False,k=0,tr='flash')
S(w('O.1','some'),Photo('Wfan',fx=.5,fy=.22,z=(1.0,1.06)),[],tr='whip')
S(w('O.1','one'),Photo('Wrgo',fx=.52,fy=.32,z=(1.15,1.40),par=0),[]); S(w('O.1','speed'),Photo('Wross',fy=.4,z=(1.0,1.08)),[tag('COMBINE SPEED RECORD',1000,850,w('O.1','record'),Y,66)],cap=False)
t=w('O.1','and'); S(t,Photo('Wross',fx=.58,fy=.32,z=(1.35,1.48),gray=True,punch=.3),[big('FLAMED OUT',230,1000,820,w('O.1','flamed'),WHT,RED,1400,-5)],cap=False,tr='zoom')
S(w('O.1','another'),Photo('Wrug2',fx=.60,z=(1.02,1.14),par=0,scrim='L'),[big('0 DOWNS',220,560,480,w('O.1','never'),WHT,RED,820),small('OF FOOTBALL. EVER.',62,560,630,w('O.1','football'))],tr='whip'); hide(w('O.1','never'),w('O.1','and',1))
t=w('O.1','and',1); S(t,Photo('mstory',z=(1.0,1.08),scrim='R'),[rings3([w('O.1','ring')-.12],[1480],430,s=460)],tr='flash')
t=w('O.1','and',2); S(t,Dark(sil(t)),[big('#1',520,1400,460,w('O.1','number'),Y,None,900,st=0)],cap=True,k=0,tr='cut')
t=w('O.1','it'); f=w('O.1','flipped'); S(t,Mix(1),[big('SUPER BOWL',190,1000,215,w('O.1','super'),K,None,1300,sc=WHT,st=12),score([(t-1,20,10,'4TH QTR'),(f+.15,20,31,'FINAL')],t-9,1000,455),big('ONE PLAY',300,1000,740,w('O.1','one',2),K,None,1300,-3,sc=WHT,st=12)],cap=False,k=0,tr='flash'); HIT.append(t)
# ======================================================= 8 BIG HANDS
t=sec(8); n=w(8,'big')
S(t,Mix(8,TX(8,980,560,500,t)),[cut('bhand',1180,1330,1240,t+.05,(255,190,80),0,700,dur=.5),big('BIG HANDS',230,700,850,n,WHT,A[8],1100,-3)],cap=False,tr='flash',slam=True); HIT.append(t)
S(w(8,'every'),Photo('Wtape',z=(1.0,1.10),pan=(-150,0),par=.03)); S(w(8,'measure'),Photo('Wqb',fy=.42,z=(1.0,1.10)),tr='whip')
t=w(8,'panic'); S(t,Mix(8,handruler(t,8.6,(255,80,60),red=(9,.55))),[big('UNDER 9"',230,1470,400,w(8,'under'),WHT,RED,740),tag('= PANIC',1470,600,w(8,'inches'),RED,110,WHT,rot=-4)],cap=False)
S(w(8,'joe'),Photo('Wbhand',fy=.45,z=(1.0,1.12)),tr='whip')
t=w(8,'exactly'); S(t,Mix(8,handruler(t-.25,9.0,A[8])),[count(6,9,w(8,'nine')-.1,.35,lambda v:f'{v:.0f}"',430,WHT,1470,400,glow=A[8]),small('JOE BURROW',76,1470,640,t),small('2020 COMBINE',50,1470,725,t+.1,A[8])],cap=False)
t=w(8,'he'); S(t,Photo('Wbjoke',at='L',fx=.22,z=(1.0,1.08)),[quote('“Considering retirement after I was informed the football will be slipping out of my tiny hands.”','JOE BURROW, 2020',t+.15,A[8],1420,470,820,54)],cap=False)
t=w(8,'two'); S(t,Photo('Wbthrow',fx=.47,fy=.4,z=(1.0,1.12),scrim='R'),[tag('2 YEARS LATER',1500,360,t+.1,A[8],64),big('SUPER BOWL',170,1500,510,w(8,'super'),WHT,A[8],720)],cap=False,tr='whip')
t=w(8,'patrick'); S(t,Photo('Wrings',at='L',fx=.52,fy=.45,z=(1.0,1.08)),[big('9¼"',310,1540,360,w(8,'nine',1),WHT,A[8],600),rings3([w(8,'three')+.13*i for i in range(3)],[1380,1560,1740],640,s=190)],tr='whip'); hide(w(8,'nine',1),w('8.1','and'))
t=w('8.1','and'); S(t,Photo('pkste',fx=.42,z=(1.0,1.10),scrim='R',dark=.92),[small('KENNY PICKETT',86,1490,480,w('8.1','kenny'),WHT,700)])
t=w('8.1','eight'); S(t,Mix(8,handruler(t-.2,8.5,(255,110,70),red=(9,1.1))),[big('8½"',400,1470,380,t+.1,WHT,(255,110,70),740),small('SMALLER THAN EVERY',64,1470,620,w('8.1','smaller'),WHT,740),small('QB IN THE NFL',64,1470,700,w('8.1','quarterback'),A[8],740)],tr='zoom'); hide(t,w('8.1','some'))
t=w('8.1','some'); S(t,Mix(8,board(t,w('8.1','took'),w('8.1','off'),A[8])),[],tr='whip')
S(w('8.1','he'),Photo('pkglove',at='L',fx=.5,fy=.45,z=(1.0,1.08)),[big('ROUND 1',200,1530,440,w('8.1','first'),WHT,A[8],700)]); hide(w('8.1','first'),w('8.1','anyway'))
S(w('8.1','and',2),Photo('pkeag',fx=.45,fy=.45,z=(1.0,1.12)),[tag('SUPER BOWL 59',1520,160,w('8.1','super'),A[8],58)],tr='whip')
t=w('8.1','and',3); S(t,Photo('pkface',fx=.42,fy=.4,z=(1.05,1.14)),[big('WON IT',300,1000,800,w('8.1','won'),WHT,A[8],1300,-3)],cap=False,tr='flash')
S(w('8.2','now'),Photo('Wmsb',fx=.55,fy=.4,z=(1.0,1.06))); S(w('8.2','when'),Photo('snow',fy=.5,z=(1.0,1.12),dark=.72,par=.03),tr='whip'); S(w('8.2','and'),Photo('wet',fy=.4,z=(1.0,1.08),par=.03))
t=w('8.2','but'); S(t,Mix(8,scatter(t+.1,w('8.2','found'),A[8])),[big('BASICALLY',150,1560,400,w('8.2','basically'),WHT,None,600),big('NOTHING',190,1560,560,w('8.2','nothing'),RED,None,620)],tr='whip'); hide(w('8.2','basically'),w('8.3','so'))
t=w('8.3','so'); S(t,Photo('Wbhand',fx=.5,fy=.4,z=(1.0,1.06),gray=True),[big('LAST',300,560,400,w('8.3','last'),WHT,RED,760,-5),big('PLACE',300,590,680,w('8.3','last')+.12,WHT,RED,800,-5)],cap=False)
# ======================================================= 7 LONG ARMS
t=sec(7); n=w(7,'long')
S(t,Mix(7,TX(7,980,560,490,t)),[cut('gup',1000,1350,1090,t+.05,A[7],0,600),big('LONG',240,640,700,n,WHT,A[7],1000,0),lambda F,q,n=n:(lambda k:letters('ARMS',240,WHT,800,920,n+.42,lambda i,m,u:(0,0,back(u/.2),0,1),gap=int(5+170*k),glow=A[7],stroke=8)(F,q))(ease((q-n-.5)/.7))],cap=False,tr='flash',slam=True); HIT.append(t)
S(w(7,'in'),Photo('Wtrench',fy=.45,z=(1.0,1.08),par=0)); t=w(7,'hands'); S(t,Photo('Wtrench',fx=.55,fy=.58,z=(1.45,1.60),par=0),[ring(1010,560,330,220,w(7,'on')-.1,A[7],16)],tr='zoom')
t=w(7,'and'); S(t,Mix(7,armbars(t,[('THE IDEAL ARM',34,' ',A[7],t+.15)],y0=560,dy=230)),[big('34"',420,1000,300,w(7,'thirty-four'),WHT,A[7],900)],tr='whip'); hide(w(7,'thirty-four'),w('7.1','because'))
t=w('7.1','because'); S(t,Mix(7,reach(t-.1,w('7.1','and'),A[7],(150,152,165))),[]); S(w('7.1',"you're"),Photo('gdbl',fx=.48,fy=.35,z=(1.05,1.18)),[big('IN MY WAY',230,1000,800,w('7.1','in'),WHT,A[7],1300,-3)],tr='whip'); hide(w('7.1',"you're",1),w('7.2','will'))
t=w('7.2','will'); S(t,Photo('cback',at='R',fy=.45,z=(1.0,1.08)),[count(28,32.625,w('7.2','measured'),.65,lambda v:'32⅝"' if v>32.6 else f'{v:.1f}"',270,WHT,LC-10,430,glow=RED,mw=600),small('WILL CAMPBELL',66,LC+10,610,w('7.2','measured')+.2),small('TOO SHORT?',66,LC+10,695,w('7.2','measured')+.35,RED)]); hide(w('7.2','thirty-two'),w('7.2','and',1))
t=w('7.2','and',1); S(t,Photo('camdraft',at='L',fx=.55,fy=.35,z=(1.0,1.06)),[big('4TH PICK',240,RC,470,w('7.2','fourth'),WHT,A[7],740)],tr='whip'); hide(w('7.2','fourth'),w('7.2','then'))
S(w('7.2','then'),Photo('Wcsb3',z=(1.0,1.10),par=0))
f14=w('7.2','fourteen'); P14=[count(0,14,f14,.6,num,480,WHT,1000,420,glow=RED),small('PRESSURES ALLOWED',84,1000,690,f14+.25,WHT,1200)]
S(w('7.2','he'),Photo('Wcsb1',fx=.45,z=(1.0,1.10),par=0,dark=.55),P14,cap=False); S(w('7.2','the',2),Photo('Wsea',fy=.42,z=(1.0,1.10),dark=.55),P14+[tag('MOST IN ANY GAME ALL SEASON',1000,840,w('7.2','most'),RED,62,WHT)],cap=False)
t=w('7.2','to'); S(t,Photo('cback',fx=.5,fy=.4,z=(1.05,1.12),gray=True),[tag('KNEE LIGAMENT TEAR',1000,850,w('7.2','ligament'),WHT,66,BLK)],cap=False,tr='whip')
t=w('7.2','but'); S(t,Photo('Wcsb2',fx=.55,fy=.4,z=(1.15,1.30),par=0,gray=True,dark=.45),[big('14.',560,1000,480,w('7.2','fourteen',1),WHT,RED,1200)],cap=False,tr='cut')
t=w('7.3','myles'); g35=('MYLES GARRETT',35.25,'35¼"',A[7]); c32=('WILL CAMPBELL',32.625,'32⅝"',(255,92,72)); S(t,Mix(7,armbars(t-.2,[c32+(t,),g35+(w('7.3',"garrett's"),)],y0=250,dy=290)),[],tr='whip')
S(w('7.3','that'),Photo('Wgsack',fx=.45,z=(1.05,1.20),par=0)); f23=w('7.3','twenty-three'); S(f23,Photo('Wgrun',at='R',fy=.35,z=(1.0,1.08)),[count(0,23,f23,.6,num,460,WHT,LC+20,420,glow=A[7],mw=620),small('SACKS IN ONE SEASON',66,LC+20,660,f23+.25,WHT,700)],tr='whip'); hide(f23,w('7.3','nobody'))
S(w('7.3','nobody'),Photo('gport',at='R',fy=.40,z=(1.0,1.08)),[big('MOST EVER',210,LC+20,470,w('7.3','ever'),WHT,A[7],740,-3),small('2025 SEASON',60,LC+20,620,w('7.3','ever')+.15,A[7])]); hide(w('7.3','ever'),w('7.4','but'))
S(w('7.4','but'),Photo('gdak',fx=.45,z=(1.0,1.10),par=0),tr='whip')
t=w('7.4','penei'); S(t,Mix(7,armbars(t-9,[c32+(t-9,),('PENEI SEWELL',33.25,'33¼"',(255,190,60),t+.3),g35+(t-9,)],y0=190,dy=232)),[])
t=w('7.4','so'); S(t,Photo('sewface',fx=.52,fy=.42,z=(1.0,1.08)),[tag('ALSO "TOO SHORT"',1000,860,w('7.4','too'),RED,66,WHT)],cap=False)
t=w('7.4','and',1); S(t,Photo('sewblk',at='R',fx=.55,fy=.4,z=(1.0,1.12),par=0),[big('3×',330,430,420,w('7.4','three'),WHT,A[7],600),small('FIRST-TEAM ALL-PRO',62,460,620,w('7.4','first-team'),WHT,640)],tr='whip')
S(w('7.4','so',1),Photo('sewpan',fx=.6,z=(1.0,1.12),par=0)); t=w('7.4',"you're"); S(t,Photo('sewyell',at='R',fx=.5,fy=.42,z=(1.0,1.10)),[big('REALLY',190,LC+10,410,w('7.4','really'),WHT,A[7],700),big('REALLY GOOD',190,LC+10,570,w('7.4','really',1),WHT,A[7],740)],cap=False,tr='zoom')
# ======================================================= 6 HEIGHT
t=sec(6); n=w(6,'height')
def tall(F,q,t=t,n=n):
    if q>=n: stretch(F,T('HEIGHT',250,WHT,False,glow=A[6],stroke=8),700,1000,1,.25+1.55*back((q-n)/.45,1.2))
S(t,Mix(6,lambda F,q,t=t:stretch(F,T('6',560,A[6],sh=0,grad=.5),560,900,1.25,.3+1.10*back((q-t)/.4,1.1)) ),[cut('ehand',900,1370,960,t+.05,A[6],500,200),tall],cap=False,tr='flash',slam=True); HIT.append(t)
t=w(6,'mike'); ft=lambda v:f"{int(v//12)}'{int(round(v%12))}"
S(t,Photo('Weport',at='L',fx=.52,fy=.40,z=(1.0,1.06)),[vruler(1150,110,900,60,80,1,ft,t,every=2,mark=(77,w(6,'six-five')-.15,.4),mc=A[6],reach=420),big('6\'5"',300,1600,430,w(6,'six-five'),WHT,A[6],520),small('MIKE EVANS',70,1600,630,w(6,'six-five')+.2)]); hide(w(6,'six-five'),w(6,'so'))
S(w(6,'so'),Photo('Weover',fy=.42,z=(1.0,1.12)),tr='whip'); S(w(6,"he'll"),Photo('Welow',fx=.36,fy=.36,z=(1.35,1.55),par=0),[],tr='zoom')
t=w(6,'he'); S(t,Mix(6,bars11(t+.15,A[6])),[],tr='whip',cap=False)
S(w(6,'which'),Photo('Wrice',fx=.5,fy=.4,z=(1.0,1.08)),[big('TIED JERRY RICE',210,1000,810,w(6,'tied'),WHT,A[6],1400,-3)],cap=False)
t=w(6,'the'); S(t,Photo('echase',fx=.45,fy=.45,z=(1.0,1.12),par=0),[ring(640,560,330,360,w(6,'bigger'),A[6],16)],tr='whip')
t=w(6,'nobody'); S(t,Photo('gkcatch',fx=.5,fy=.4,z=(1.0,1.06)),[path([(560,300),(700,560),(870,800)],w(6,'legs')-.15,.35,A[6],20)])
t=w('6.1','ask'); S(t,Photo('gkyell',at='R',fx=.5,fy=.42,z=(1.0,1.08)),[big('6\'6"',250,LC-10,400,w('6.1','six-six'),WHT,A[6],560),big('265 LBS',180,LC-10,600,w('6.1','two'),WHT,A[6],600)],tr='flash'); hide(w('6.1','six-six'),w('6.1','basically'))
t=w('6.1','basically'); S(t,Photo('gktd',at='L',fx=.47,fy=.40,z=(1.0,1.08)),[fridge(1560,440,w('6.1','refrigerator')-.15,620)],tr='whip')
t=w('6.1','in'); S(t,Photo('gkhit',fx=.6,fy=.6,z=(1.0,1.22),par=0),[ring(1150,640,330,230,w('6.1','low')+.1,A[6],16),tag('2013',1660,160,w('6.1','twenty'),A[6],72)],tr='cut')
t=w('6.1','and'); S(t,Photo('gkhead',z=(1.0,1.10),par=.03,gray=True),[big('TORN ACL',270,1000,700,w('6.1','torn'),WHT,RED,1300,0),big('SEASON OVER',170,1000,890,w('6.1','season'),RED,None,1300)],cap=False,tr='flash')
t=w('6.1','and',1); S(t,Photo('gkward',fx=.52,fy=.4,z=(1.0,1.14)),[tag('THE SAFETY: T.J. WARD',1450,890,w('6.1','safety'),WHT,50,BLK)],tr='whip')
t=w('6.1','so'); S(t,Photo('gkcatch',fx=.48,fy=.22,z=(1.35,1.5)),[big('GETS THE BALL',170,1330,800,w('6.1','gets'),WHT,A[6],1000)],cap=False); t=w('6.1','it',1); S(t,Photo('gkhurt',fx=.45,fy=.55,z=(1.0,1.12),gray=True,par=0),[big("NOT BACK UP",220,1000,830,w('6.1','back'),WHT,RED,1300,-3)],cap=False,tr='cut')
# ======================================================= 5 JUMPING
t=sec(5); n=w(5,'jumping')
JV=lambda:memo('jv1',lambda:(lambda P:(P*np.concatenate([np.ones(P.shape[0]-130),np.linspace(1,0,130)])[:,None,None]).astype(np.uint8))(pm(Image.open(D+'../cut/jefferson.png'))))
def jj(F,q,t=t): blit(F,JV(),1340,1130-150*math.sin(min(1,(q-t)/.9)*math.pi)+260*(1-ease((q-t)/.35)),1.30,-6+6*ease((q-t)/.9),1,.5,1)
S(t,Mix(5,TX(5,980,560,480,t)),[jj,letters('JUMPING',230,WHT,720,880,n,lambda i,m,u:(0,-230*abs(math.sin(clamp((u-.05*i)/.42)*math.pi)) if u>.05*i else 0,1 if u>.05*i else 0,0,1),glow=A[5],stroke=8)],cap=False,tr='flash',slam=True); HIT.append(t)
S(w(5,'because'),Photo('Wjleap',fy=.35,z=(1.0,1.12)))
t=w(5,'buffalo'); S(t,Photo('Wj418',fx=.4,z=(1.0,1.10),par=0,scrim='R'),[small('BUFFALO · 2022',62,1510,300,t+.05),big('4TH & 18',250,1500,480,w(5,'fourth'),WHT,A[5],720,-3)],cap=False,tr='whip')
S(w(5,'the'),Photo('Wjthrow',z=(1.0,1.12),par=0)); t=w(5,'justin'); S(t,Photo('Wjcatch',fx=.35,fy=.30,z=(1.0,1.12),par=0)); t=w(5,'with'); S(t,Photo('Wjcatch',fx=.27,fy=.12,z=(1.75,1.95),par=0,punch=.3),[big('ONE HAND',280,1230,790,w(5,'one'),WHT,A[5],1100,-3)],cap=False,tr='zoom')
S(w('5.1','and'),Photo('Wjcatch',fx=.33,fy=.2,z=(1.0,1.30),par=0,punch=0),[])
t=w('5.1','the'); S(t,Photo('Wjcatch',fx=.30,fy=.0,z=(2.0,2.12),par=0,punch=.2),[big('2 HANDS',170,1500,330,w('5.1','two'),(120,170,255),None,680),small('THE DEFENDER',58,1500,215,w('5.1','defender')),big('1 HAND',170,1500,690,w('5.1','one'),(196,130,255),None,680),small('JEFFERSON',58,1500,575,w('5.1','jefferson'))],cap=False,tr='zoom')
S(w('5.1','and',1),Photo('Wjball',fx=.45,fy=.45,z=(1.0,1.12))); 
t=w('5.2','thirty-two'); S(t,Photo('Wjlook',at='R',fx=.72,fy=.45,z=(1.0,1.08)),[big('32 YARDS',210,LC,400,t,WHT,A[5],720),big('WIN IN OT',190,LC,580,w('5.2','win'),WHT,A[5],720)],cap=False,tr='whip')
t=w('5.3','and'); S(t,Photo('Wjball',fx=.45,fy=.45,z=(1.05,1.15),gray=True),[big('NOT A TOUCHDOWN',220,1000,820,w('5.3',"didn't"),WHT,RED,1500,-3)]); hide(w('5.3',"didn't"),w('5.3','the',1))
t=w('5.3','the',1); S(t,Dark(onecard(t+.15,A[5])),[],tr='whip'); t=w('5.3','game'); S(t,Photo('jallen',fx=.5,fy=.4,z=(1.0,1.10)),[big('GAME OVER?',250,1000,820,t,WHT,A[5],1400,-3)],cap=False)
S(w('5.3','very'),Photo('ksnap',fx=.45,z=(1.0,1.20),par=0),[],tr='cut'); t=w('5.3','fumbles'); S(t,Photo('kpile',fx=.5,z=(1.02,1.16),par=0,shake=22),[big('FUMBLE!',300,1000,800,t+.05,WHT,RED,1400,-4)],cap=False,tr='zoom')
S(w('5.3','and',1),Photo('kend',fx=.48,fy=.4,z=(1.0,1.10)),[big('TOUCHDOWN',270,1000,800,w('5.3','touchdown'),WHT,A[5],1500,-3)],tr='flash'); hide(w('5.3','touchdown'),w('5.3','none'))
S(w('5.3','none'),Photo('Wjcatch',fx=.35,fy=.12,z=(1.55,1.10),par=0,punch=0))
S(w('5.4','or'),Photo('bjsmile',fy=.4,z=(1.0,1.10)),[small('BYRON JONES · 2015 COMBINE',64,1000,870,w('5.4','byron'),WHT,1100)],cap=False,tr='whip'); t=w('5.4','at'); S(t,Photo('bjleap',z=(1.0,1.12)),[])
t=w('5.4','twelve'); S(t,Mix(5,broad(t-.2,w('5.4','feet')-.1,w('5.4','basketball')-.2,A[5],cutspr('bjsmile',330,WHT,fb=.12))),[big('12\'3"',230,1000,150,w('5.4','three'),WHT,A[5],520)],tr='cut')
S(w('5.4',"nobody's"),Photo('bjland',fy=.30,z=(1.20,1.28),par=0),[tag('STILL THE RECORD',1000,840,w('5.4','beaten'),A[5],74)],cap=False)
t=w('5.5','height'); t3=w('5.5','nobody'); YY=lambda ft_:900-(ft_-2)*98.75
def jr(F,q,t=t,t3=t3):   # standing about 6 feet; in the air he plays about 3 feet higher
    u=q-t; k=eio((q-t3-.30)/.5); y=YY(6.1)-10; dy=296*k
    for j in range(4):
        if k>0: blit(F,JV(),1200,y-296*max(0,k-.14*(j+1)),.80,0,.13,.5,0)
    blit(F,JV(),1200,y-dy+150*(1-ease(u/.35)),.80,0,clamp(u/.1),.5,0); line(F,(616,YY(6.1)),(1700,YY(6.1)),WHT,7,5)
    if q>t3+.3: line(F,(616,YY(6.1)-dy),(1700,YY(6.1)-dy),A[5],12,7)
S(t,Mix(5,jr),[vruler(600,110,900,2,10,1,lambda v:f"{int(v)}'",t,right=True,reach=0,fs=40),small('STANDING',56,330,YY(6.1),t+.3,WHT,340),small('JUMPING',56,330,YY(9.1),t3+.7,A[5],340)],tr='whip')
# ======================================================= 4 SIZE + STRENGTH
t=sec(4); n=w(4,'size'); n2=w(4,'strength')
S(t,Mix(4,TX(4,980,560,480,t)),[cut('Wmline',1060,1350,1110,t+.05,A[4],0,900,dur=.35),big('SIZE',330,620,650,n,WHT,A[4],900),big('+ STRENGTH',200,700,880,n2,WHT,A[4],1000)],cap=False,tr='flash',slam=True); HIT.append(t)
stats=lambda a,b,ta,tb,c,x=LC-10:[big(a,280,x,350,ta,WHT,c,620),big(b,280,x,600,tb,WHT,c,620),small('POUNDS',56,x,745,tb+.15,c)]
t=w(4,'derrick'); S(t,Photo('Whrav',at='R',fy=.40,z=(1.0,1.08)),stats('6\'3"','247',w(4,'six-three'),w(4,'two'),A[4])); hide(w(4,'six-three'),w(4,"that's"))
S(w(4,"that's"),Photo('hfal',fx=.45,fy=.4,z=(1.0,1.10)),[big("THAT'S A LINEBACKER",200,1000,830,w(4,'linebacker'),WHT,A[4],1500,-2)],cap=False,tr='whip')
t=w(4,'in'); S(t,Photo('hstf',at='L',fx=.42,fy=.4,z=(1.0,1.08)),[count(0,2000,w(4,'ran'),.95,lambda v:f'{int(round(v)):,}'+('+' if v>1999 else ''),300,WHT,1510,430,glow=A[4],mw=640),small('RUSHING YARDS · 2020',60,1500,600,w(4,'ran')+.2,A[4],720)],tr='whip'); hide(w(4,'two',1)-.6,w(4,'and',2))
t=w(4,'and',2); S(t,Photo('Wstiff',fx=.55,fy=.5,z=(1.0,1.10)),[tag('LITTLE COUSIN',1570,300,w(4,'little'),WHT,64,BLK,rot=3),path([(1640,360),(1690,430),(1700,540)],w(4,'little')+.1,.3,WHT,16)])
S(w('4.1',"there's"),Photo('Wh1',fx=.45,fy=.45,z=(1.0,1.12),par=0),tr='whip'); S(w('4.1','grabs'),Photo('Wharm',fx=.48,fy=.4,z=(1.05,1.22),par=0),[]); 
t=w('4.1','just'); S(t,Photo('Wstiff',fx=.45,fy=.30,z=(1.22,1.34),punch=.3,shake=18),[big('ONE ARM',300,1000,810,w('4.1','one',1),WHT,A[4],1300,-3)],tr='zoom'); hide(w('4.1','one',1),w('4.1','like'))
S(w('4.1','like'),Photo('Whgone',fx=.55,fy=.45,z=(1.0,1.12)),[tag('TRASH DAY',1600,200,w('4.1','trash'),A[4],70,BLK,rot=4)])
t=w('4.2','jordan'); S(t,Photo('Wmline',at='R',fx=.50,fy=.42,z=(1.0,1.08)),stats('6\'8"','365',w('4.2','six-eight'),w('4.2','three'),A[4]),tr='whip'); hide(w('4.2','six-eight'),w('4.2',"he'd"))
S(w('4.2',"he'd"),Photo('Wrug',fx=.55,z=(1.0,1.12),par=0),[big('0 DOWNS PLAYED',210,1000,810,w('4.2','played'),WHT,RED,1500)],cap=False); S(w('4.2','now'),Photo('Wconf',fx=.45,fy=.42,z=(1.0,1.08)),[rings3([w('4.2','ring')-.12],[1180],620,s=360)],tr='flash')
S(w('4.3','he'),Photo('Wrug2',fx=.6,z=(1.05,1.18),par=0),[tag('AUSTRALIA',1600,170,w('4.3','australia'),A[4],66)]); t=w('4.3','they'); S(t,Mix(4,rounds(t,w('4.3','seventh'),A[4])),[big('ROUND 7',230,1000,780,w('4.3','seventh'),WHT,A[4],1200)],cap=False,tr='whip'); S(w('4.3','and'),Photo('mtrain',fx=.55,fy=.2,z=(1.12,1.22)))
S(w('4.4','sometimes'),Photo('Wmwhite',fy=.42,z=(1.0,1.18)),tr='whip')
t=w('4.5','but'); S(t,Photo('donst',fx=.5,fy=.45,z=(1.0,1.06),dark=.8),[big('SIZE BY ITSELF?',220,1000,810,w('4.5','size'),WHT,A[4],1500)],cap=False,tr='cut')
t=w('4.5','aaron'); S(t,Photo('donsmile',at='R',fx=.5,fy=.4,z=(1.0,1.10)),stats('6\'1"','280',w('4.5','six-one'),w('4.5','two'),A[4])); hide(w('4.5','six-one'),w('4.5','for'))
t=w('4.5','he'); S(t,Photo('donrun',at='L',fx=.50,fy=.4,z=(1.0,1.08)),[big('3×',360,1540,390,w('4.5','three'),WHT,A[4],600),small('DEFENSIVE PLAYER',64,1540,610,w('4.5','defensive'),WHT,640),small('OF THE YEAR',64,1540,690,w('4.5','year'),WHT,640)],tr='whip')
S(w('4.5','and'),Photo('donb',fx=.55,fy=.5,z=(1.0,1.14),par=0),[tag('SUPER BOWL 56 · 4TH DOWN',1000,850,w('4.5','fourth'),WHT,62,BLK)],cap=False); S(w('4.5','he',1),Photo('donsack',fx=.42,fy=.4,z=(1.0,1.18)),[],tr='zoom')
S(w('4.5','so'),Photo('donarms',fx=.5,fy=.4,z=(1.0,1.10)),[big('HAS TO GET THERE',200,1000,830,w('4.5','has'),WHT,A[4],1500,-2)]); hide(w('4.5','has'),w('4.5','and',1))
t=w('4.5','and',1); S(t,Mix(9),[pop(T(str(3-i),520,A[3-i],stroke=10),540+i*460,470,w('4.5','top')+.16*i,big=True) for i in range(3)]+[small('THE TOP THREE',80,1000,800,w('4.5','top'),WHT,1000)],cap=False,tr='whip')
# ======================================================= 3 FLEXIBILITY
t=sec(3); n=w(3,'flexibility')
def flex(F,q,n=n):
    u=q-n
    if u<0: return
    b=.62*back(u/.9,1.4); t_='FLEXIBILITY'; s=fit(t_,220,1180)
    for i,c in enumerate(t_): v=(i-(len(t_)-1)/2)/((len(t_)-1)/2); blit(F,T(c,s,WHT,False,glow=A[3],stroke=8),800+v*570,790+190*b*v*v,back((u-.02*i)/.2),v*28*b)
S(t,Mix(3,TX(3,980,560,470,t)),[cut('vbend',1000,1370,1090,t+.05,A[3],500,100,rot=12,rot1=-8),flex],cap=False,tr='flash',slam=True); HIT.append(t)
S(w(3,'and'),Photo('Wvedge',fy=.40,z=(1.0,1.12))); t=w(3,'the'); S(t,Mix(3,benddiag(w(3,'they')-1.15,A[3])),[],tr='whip')
S(w(3,'von'),Photo('Wvbend',fx=.5,fy=.45,z=(1.06,1.20),rot=(2,-9),par=.04),[]); t=w(3,'super'); TG=lambda a:tag('SUPER BOWL 50',RC,250,a,A[3],64)
L3=[big('2½ SACKS',180,RC,420,w(3,'two'),WHT,A[3],720),big('2 FORCED FUMBLES',180,RC,580,w(3,'two',1),WHT,A[3],720),big('MVP',330,RC,790,w(3,'mvp'),Y,A[3],720)]
S(t,Photo('Wvsack',at='L',fx=.40,fy=.4,z=(1.0,1.08)),[TG(t+.05)]+L3,cap=False,tr='flash'); S(w(3,'two',1),Photo('Wvball',at='L',fx=.55,fy=.4,z=(1.0,1.08)),[TG(t-9)]+L3,cap=False); S(w(3,'mvp'),Photo('Wvmvp',at='L',fx=.55,fy=.35,z=(1.0,1.05)),[TG(t-9)]+L3,cap=False,tr='whip')
S(w('3.1','go'),Photo('vsb5',fx=.55,z=(1.0,1.10),par=0)); S(w('3.1','the',1),Photo('vsb5',fx=.65,fy=.5,z=(1.5,1.75),par=0),[],tr='zoom')
S(w('3.1',"miller's"),Photo('Wstrip',fx=.35,fy=.45,z=(1.0,1.12)),tr='whip'); t=w('3.1','rips'); S(t,Photo('Wstrip',fx=.42,fy=.95,z=(1.55,1.75),punch=.3,shake=16),[ring(1085,735,250,215,w('3.1','ball'),A[3],16)],tr='zoom')
S(w('3.1','it'),Photo('vrec',fx=.5,fy=.5,z=(1.0,1.18),par=0)); S(w('3.1','and',2),Photo('vrec3',z=(1.0,1.12),par=0),[big('TOUCHDOWN',280,1000,810,w('3.1','touchdown'),WHT,A[3],1500,-3)],tr='whip'); hide(w('3.1','touchdown'),w('3.1','then'))
S(w('3.1','then'),Photo('cam',fy=.45,z=(1.0,1.12)),[big('AGAIN.',300,1000,790,w('3.1','again'),WHT,A[3],1300)],tr='cut'); hide(w('3.1','again'),w('3.2','you'))
S(w('3.2','you'),Photo('Wvsack',fx=.45,fy=.4,z=(1.05,1.16)),tr='whip'); S(w('3.2','you',2),Photo('Wvgrin',fx=.5,fy=.42,z=(1.0,1.10)))
S(w('3.3','and'),Photo('tb402',fx=.5,z=(1.0,1.10),par=0),tr='whip'); t=w('3.3','tom'); S(t,Photo('tb40',fx=.45,fy=.45,z=(1.0,1.10),scrim='R',par=.03),[count(0,5.28,w('3.3','five'),.7,lambda v:f'{v:.2f}',330,WHT,1500,420,glow=A[3],mw=700),small('TOM BRADY',70,1500,620,t+.2),small('40-YARD DASH',56,1500,705,t+.3,A[3])]); hide(w('3.3','five'),w('3.3','penei'))
t=w('3.3','penei'); S(t,Mix(3,race40(t+.1,1.5,('TOM BRADY',5.28,'211 LBS'),('PENEI SEWELL',5.09,'331 LBS'),(150,152,165),A[3])),[],tr='whip')
S(w('3.3','but'),Photo('tbband',fy=.45,z=(1.0,1.08))); S(w('3.3','muscles'),Photo('tbpush',fy=.45,z=(1.0,1.10)),tr='whip'); t=w('3.3','and',2); S(t,Photo('tbtro',at='R',fx=.5,fy=.35,z=(1.0,1.08)),[small('SUPER BOWL WIN AT AGE',62,LC,280,w('3.3','super'),WHT,700),big('43',520,LC,520,w('3.3','forty-three'),WHT,A[3],700)],tr='flash'); hide(w('3.3','super'),w('3.3','most'))
S(w('3.3','most'),Photo('tbsmile',fy=.4,z=(1.0,1.14)))
# ======================================================= LIKE AND SUBSCRIBE (about two thirds in)
t=sec('S'); S(t,Photo('efly',fx=.55,fy=.35,z=(1.0,1.10),punch=.14),[small('ENJOYING THIS?',104,590,170,w('S','enjoying')-.1,WHT,860),likesub(t+.05,w('S','like'),w('S','subscribe'),1000,850,k=1.25)],cap=False,tr='whip',k=3)
# ======================================================= 2 EXPLOSIVENESS
t=sec(2); n=w(2,'explosiveness')
def burst(F,q,n=n):
    u=q-n
    if u<0: return
    k=ease(u/.6); rng=np.random.default_rng(3)
    for i in range(46): a=rng.uniform(0,6.28); r=rng.uniform(300,1300)*k; l=rng.uniform(30,130)*(1-k*.7); x,y=1000+r*math.cos(a),520+r*.7*math.sin(a); line(F,(x,y),(x+l*math.cos(a),y+l*math.sin(a)),A[2] if i%3 else WHT,int(rng.integers(6,16)))
S(t,Mix(2,TX(2,980,560,470,t),burst),[cut('srun',1040,1360,1090,t+.05,A[2],0,500,zoom=.05),big('EXPLOSIVENESS',220,780,860,n,WHT,A[2],1200,-3)],cap=False,tr='flash',slam=True); HIT.append(t)
t=w(2,'zero'); S(t,Mix(2,gauge(t+.05,100,w(2,'hundred',end=True)-t-.1,num,'',A[2],cx=600,cy=450,R=360,vmax=100,red=80,s=220)),[big('0 TO 100',230,1440,400,t+.1,WHT,A[2],760),big('IN ONE STEP',150,1440,590,w(2,'one'),A[2],None,760)],cap=False,tr='zoom')
t=w(2,'remember'); S(t,Photo('Whurdle',fx=.42,fy=.3,z=(1.30,1.12)),[tag('REMEMBER THIS?',1000,840,t+.1,A[2],76)],cap=False,tr='flash')
stp=lambda n_,tx,t0:[big(str(n_),330,330,760,t0,A[2],None,400,0,st=10),big(tx,190,480+min(1150,tw(tx,190))/2,780,t0+.05,WHT,A[2],1150,0,st=10)]
S(w(2,'saquon'),Photo('Wscatch',fx=.6,fy=.58,z=(1.15,1.30),par=0),stp(1,'CATCH',w(2,'caught')),cap=False,tr='whip'); t=w(2,'spun'); S(t,Photo('Wsspin',fx=.6,z=(1.05,1.18),par=0),stp(2,'SPIN',t),cap=False,tr='whip'); t=w(2,'and'); S(t,Photo('Wsair',fx=.45,fy=.35,z=(1.05,1.30),par=0),stp(3,'BACKWARDS HURDLE',w(2,'cleared')),cap=False,tr='whip')
t=w('2.1','his'); S(t,Photo('sir',fy=.4,z=(1.0,1.12)),[tag('COACH NICK SIRIANNI',1000,880,t+.2,WHT,48,BLK)],tr='cut')
t=w('2.2','that'); S(t,Photo('Wsrun',at='R',fx=.55,fy=.4,z=(1.0,1.10)),[count(0,2005,w('2.2','ran'),1.3,lambda v:f'{int(round(v)):,}',290,WHT,LC,430,glow=A[2],mw=640),small('RUSHING YARDS',70,LC,600,w('2.2','ran')+.2,A[2])],tr='whip'); hide(w('2.2','two'),w('2.2','and',1))
t=w('2.2','and',1); S(t,Photo('Wgdl',at='L',fx=.5,fy=.4,z=(1.0,1.10)),[small('MYLES GARRETT · COMBINE',58,RC,230,t+.3,WHT,740),count(180,272,w('2.2','weighed'),.7,num,400,WHT,RC,450,glow=A[2]),small('POUNDS',80,RC,660,w('2.2','weighed')+.2,A[2])],tr='whip'); hide(w('2.2','two',1),w('2.2','and',2))
t=w('2.2','and',2); S(t,Photo('Wgdunk',at='L',x0=1420,fx=.52,fy=.4,z=(1.0,1.06)),[vruler(1330,110,900,0,48,3,lambda v:f'{int(v)}"',t,every=4,mark=(41,w('2.2','jumped')+.1,.45),mc=A[2],reach=330),big('41"',320,1670,400,w('2.2','forty-one'),WHT,A[2],440),small('STRAIGHT UP',58,1670,570,w('2.2','forty-one')+.25,A[2],440),big('NOT FAIR',150,1670,740,w('2.2','not'),WHT,RED,440,-4)]); hide(w('2.2','forty-one'),w('2.3','and'))
S(w('2.3','and'),Photo('grun3',fx=.48,fy=.4,z=(1.0,1.12)),tr='whip'); S(w('2.3','twenty'),Photo('gleap',fx=.45,fy=.72,z=(1.25,1.38),par=0),[tag('OCT 22, 2023 · AT INDIANAPOLIS',1000,130,w('2.3','twenty')+.1,WHT,46,BLK)])
t=w('2.3','jumps'); S(t,Photo('gleap',fx=.70,fy=.35,z=(1.0,1.45),punch=0),[ring(1150,430,290,350,w('2.3','entire'),A[2],16)],tr='flash'); HIT.append(t); S(w('2.3',"doesn't",1),Photo('gleap',fx=.72,fy=.38,z=(1.75,2.0)),[],tr='zoom')
S(w('2.3','lands'),Photo('gwide',at='R',fx=.5,fy=.4,z=(1.0,1.08)),[big('KICK',250,LC,400,w('2.3','blocks'),WHT,A[2],700),big('BLOCKED',230,LC,600,w('2.3','kick'),A[2],None,740)],tr='whip'); hide(w('2.3','blocks'),w('2.4','so'))
S(w('2.4','so'),Photo('Wsdal',fx=.5,fy=.42,z=(1.0,1.12)),[big('THE FIRST STEP',200,1000,820,w('2.4','first'),WHT,A[2],1300)]); hide(w('2.4','first'),w('2.4','but')); t=w('2.4','but'); S(t,Mix(2,wholefield(w('2.4','whole')-.75,A[2])),[big('THE WHOLE FIELD',190,1000,840,w('2.4','whole'),WHT,A[2],1400)],tr='whip'); hide(w('2.4','whole'),sec(1))
# ======================================================= 1 SPEED
t=sec(1); T1=w('1.0','speed')
def black(F,q,t=t): blit(F,T('#1',420,(74,74,80),sh=0),1000,520,1+.05*(q-t),0,clamp((q-t)/.5)*clamp((T1-.55-q)/.25))
S(t,Dark(black),[],cap=False,tr='cut',k=2)
def streak(F,q):
    u=q-T1; rng=np.random.default_rng(5)
    for i in range(24): y=rng.uniform(80,1000); L=rng.uniform(400,1200); x=((rng.uniform(0,3400)+u*rng.uniform(3200,6400))%3800)-1300; line(F,(x,y),(x+L,y-L*.06),WHT if i%3 else RD,int(rng.integers(5,13)))
def spd(F,q):
    u=q-T1; e=1-ease(u/.28); s=fit('SPEED',420,1150)
    for j in range(4,0,-1): blit(F,T('SPEED',s,RD,sh=0),760-1700*e-44*j*(1-.5*clamp(u)),800,1,-4,.30*(1-j/6))
    blit(F,T('SPEED',s,K,sh=0,stroke=14,sc=WHT),760-1700*e,800,1+.1*max(0,1-abs(u-.3)/.12),-4)
S(T1,Mix(1,pop(T('1',1050,WHT,sh=0),420,470,T1,big=True),streak),[cut('hstar',1040,1400,1100,T1,WHT,-900,60,zoom=.03,dur=.3),spd],cap=False,tr='flash',slam=True,k=1); HIT.append(T1)
t=w('1.0','hit'); S(t,Mix(1,gauge(t,23.24,w('1.0','four',end=True)-t,lambda v:f'{v:.2f}','MPH',RD,cx=610,cy=420,R=350,red=20,s=200),cut('hrun2',1000,1440,1190,t+.05,WHT,500,0,zoom=.02)),[tag('TYREEK HILL',1440,110,t+.05,K,64,Y)],cap=False,tr='zoom',k=1)
t=w('1.0','in'); S(t,Photo('Whstar',fy=.42,z=(1.0,1.10),scrim='R'),[big('IN A REAL GAME',170,1500,430,w('1.0','real'),WHT,None,740,-3,st=12),small('2016 · Next Gen Stats tracking',46,1500,560,t+.2,Y)],cap=False,tr='whip',k=1)
t=w('1.0',"nobody's"); S(t,Photo('Whaway',fx=.45,fy=.45,z=(1.0,1.16),scrim='B',par=0),[count(20,23.24,t,.4,lambda v:f'{v:.2f} MPH',230,Y,1000,720,stroke=12,sh=0),small('FASTEST BALL CARRIER EVER TRACKED',58,1000,870,t+.3,WHT,1300)],cap=False,k=1)
t=w('1.1','and'); S(t,Photo('hflag',at='R',fx=.5,fy=.30,z=(1.12,1.20)),[big("DIDN'T",230,LC,390,w('1.1',"didn't"),K,None,740,st=12,sc=WHT),big('COUNT',250,LC,590,w('1.1','count'),RD,None,740,st=12,sc=WHT)],tr='whip',k=1); hide(w('1.1',"didn't"),w('1.1','he'))
t=w('1.1','he'); S(t,Mix(1,kickret(t-.2,w('1.1','yards'),w('1.1','there')+.1,RD)),[],k=1); 
S(w('1.2','and'),Photo('dkface',fy=.4,z=(1.0,1.10)),tr='whip',k=1); t=w('1.2','seattle'); S(t,Photo('dkint',z=(1.0,1.18),par=0),[tag('SEATTLE AT ARIZONA · 2020',1000,130,t+.1,Y,52)],k=1)
t=w('1.2','and',1); S(t,Photo('dkwide',z=(1.0,1.14),par=0),[big('SIX POINTS?',230,1330,830,w('1.2','six'),Y,None,1020,-3,st=12)],k=1); hide(w('1.2','six'),w('1.2','except'))
S(w('1.2','except'),Photo('dkbench',fy=.42,z=(1.02,1.14)),tr='flash',k=1); t=w('1.2','starts'); S(t,Dark(chase(t-.1,w('1.2','behind')+.2,w('1.2','down',end=True)+.8,(151,35,63),(110,220,60),440),c=(18,16,6)),[small('BAKER HAS A 10-YARD HEAD START',62,1000,180,t+.1,Y,1300)],tr='whip',k=1)
t=w('1.2','hits'); S(t,Photo('dkchase',at='R',x0=880,fx=.74,fy=.45,z=(1.0,1.10)),[gauge(t,22.64,w('1.2','six',1,True)-t,lambda v:f'{v:.2f}','MPH',RD,cx=560,cy=420,R=350,red=20,s=200),tag('D.K. METCALF',1400,900,t+.05,K,64,Y)],cap=False,tr='zoom',k=1)
S(w('1.2','and',2),Photo('dktack',fx=.5,z=(1.0,1.18),par=0),tr='whip',k=1); t=w('1.2','and',3); S(t,Mix(1,streak),[big('ARIZONA',190,1000,250,w('1.2','arizona',1),(151,35,63),None,1300,st=12,sc=WHT),big('0 POINTS',400,1000,560,w('1.2','nothing'),K,None,1500,-3,st=14,sc=WHT)],k=1)
S(w('1.2','speed'),Photo('dkchase',fx=.5,fy=.45,z=(1.0,1.12)),[],tr='flash',k=1); S(w('1.2','it',2),Photo('dk14',z=(1.0,1.12),par=0),[big('IT ERASES THEM',230,1000,820,w('1.2','erases'),Y,None,1500,-3,st=12)],cap=False,tr='whip',k=1)
S(w('1.3','but'),Photo('Wrgo',fx=.5,fy=.4,z=(1.05,1.25),gray=True,dark=.85,par=0),[big('NOT ENOUGH',240,1000,810,w('1.3',"isn't"),WHT,RD,1400,-3)],cap=False,tr='cut',k=1)
t=w('1.3','john'); S(t,Photo('Wross',at='R',fx=.58,fy=.4,z=(1.0,1.10),gray=True),[count(0,4.22,w('1.3','ran'),.75,lambda v:f'{v:.2f}',330,WHT,LC,420,glow=RD,mw=720),small('JOHN ROSS',72,LC,600,w('1.3','ran')+.2),small('40-YARD DASH',56,LC,685,w('1.3','ran')+.3,Y)],k=1); hide(w('1.3','ran'),w('1.3','got'))
def picks(t0,t2):
    def card(n,num_,name,c,gray,fr=.62):
        def mk():
            a=img(n); h,w_=a.shape[:2]; q=int(h*fr); a=a[:q]; ww=int(q*560/700); x0=max(0,(w_-ww)//2); a=cv2.resize(a[:,x0:x0+ww],(560,700),interpolation=cv2.INTER_AREA)
            if gray: g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); a=cv2.merge((g,g,g))
            a=(a*np.concatenate([np.ones(400),np.linspace(1,.10,300)])[:,None,None]).astype(np.uint8); im=Image.fromarray(a[...,::-1]).convert('RGBA'); d=ImageDraw.Draw(im); d.rectangle((0,0,559,699),outline=c+(255,),width=12); d.text((34,30),num_,font=font(140,'900i'),fill=c+(255,),anchor='lt',stroke_width=9,stroke_fill=(0,0,0,255)); d.text((280,638),name,font=font(64,'900'),fill=(255,255,255,255),anchor='mm'); return pm(im)
        return memo(('card',n),mk)
    A_=card('rpick','#9','ROSS',(200,200,206),True); B_=card('mpick','#10','MAHOMES',Y,False,.87)
    return lambda F,q:(slide(A_,640,540,t0,-700,0,rot=-2)(F,q),slide(B_,1330,540,t2,700,0,rot=2)(F,q))
t=w('1.3','got'); S(t,Mix(9,picks(t,w('1.3','before'))),[small('2017 NFL DRAFT',64,1000,130,t+.1)],tr='whip',k=1)
t=w('1.3','and'); S(t,Photo('Wrdrop',fx=.5,fy=.42,z=(1.0,1.12),gray=True,scrim='R',par=0),[count(0,11,w('1.3','eleven')-.1,.4,num,440,WHT,1510,400,glow=RD),small('CAREER TOUCHDOWNS',62,1500,630,w('1.3','eleven'),WHT,700)],k=1); hide(w('1.3','eleven'),w('1.3','so'))
S(w('1.3','so'),Photo('hface',at='R',fx=.5,fy=.42,z=(1.0,1.16),punch=0,par=.06),[big('FAST GUY',190,LC,400,w('1.3','fast'),K,None,740,st=12,sc=WHT),big('+ CAN PLAY',190,LC,570,w('1.3','actually'),RD,None,740,st=12,sc=WHT)],tr='flash',k=1); hide(w('1.3','fast'),w('1.3','super'))
t=w('1.3','super'); S(t,Mix(1,streak,cut('mroar',1100,1380,1110,t,WHT,0,500,zoom=.04)),[big('SUPER',260,640,420,t,K,None,900,-3,st=14,sc=WHT),big('BOWL 54',260,680,660,w('1.3','bowl'),RD,None,1000,-3,st=14,sc=WHT)],cap=False,tr='flash',k=1); HIT.append(t)
t=w('1.3','the',1); f3=w('1.3','third'); sc_=score([(t,20,10,'4TH QTR'),(f3,20,10,'4TH QTR|3RD & 15')],t,560,800)
S(t,Photo('Wmdown',fx=.45,fy=.4,z=(1.0,1.06)),[sc_],tr='whip',k=1); S(f3,Photo('sb15',fx=.45,fy=.4,z=(1.0,1.10),par=0),[sc_],k=1)
S(w('1.4','and'),Photo('wasp',fx=.5,fy=.45,z=(1.0,1.12),par=.03),tr='whip',k=1); t=w('1.4','do'); S(t,Photo('waspm',at='R',x0=860,fx=.45,fy=.4,z=(1.0,1.08)),[quote('“Do we have time to run Wasp?”','PATRICK MAHOMES, 3RD & 15',t,Y,520,470,760,88)],cap=False,k=1)
t=w('1.4','see'); S(t,Dark(route(t,w('1.4','there'),Y)),[tag('WASP',1680,150,w('1.4','wasp',1),Y,84)],tr='zoom',k=1); S(w('1.4','before'),Photo('sbdef2',fx=.45,fy=0,z=(1.0,1.10),par=0),k=1)
t=w('1.5','and'); S(t,Photo('hcatch',at='R',fx=.5,fy=.42,z=(1.0,1.12)),[big('44',480,LC,380,w('1.5','forty-four'),K,None,740,st=16,sc=WHT),big('YARDS',220,LC,660,w('1.5','yards'),RD,None,740,st=12,sc=WHT)],tr='flash',k=1); HIT.append(t); hide(w('1.5','forty-four'),w('1.6','that'))
t=w('1.6','that'); S(t,Mix(1,throw(t-.1,57,44,RD,760)),[big('57 YARDS',250,1000,200,w('1.6','fifty-seven'),K,None,1200,st=14,sc=WHT),small('IN THE AIR',80,1000,350,w('1.6','fifty-seven')+.2,WHT)],tr='whip',k=1); hide(w('1.6','fifty-seven'),w('1.6','and'))
S(w('1.6','and'),Photo('Whstar',at='L',fx=.42,fy=.42,z=(1.0,1.10)),[big('NOBODY',210,RC,420,w('1.6','nobody'),K,None,740,st=14,sc=WHT),big('AROUND HIM',170,RC,580,w('1.6','around'),RD,None,740,st=12,sc=WHT)],tr='whip',k=1); hide(w('1.6','nobody'),w('1.7','the'))
t=w('1.7','the'); fl=w('1.7','flips'); S(t,Photo('kelce',at='R',fx=.5,fy=.42,z=(1.0,1.10)),[big('FLIPS',260,LC,400,fl,K,None,740,-6,st=14,sc=WHT),score([(t-1,20,10,'4TH QTR'),(w('1.7','score')+.1,20,31,'21|STRAIGHT')],t-9,560,780)],cap=False,tr='zoom',k=1)
t=w('1.7','and'); S(t,Photo('Wchamp',at='R',fx=.60,fy=.42,z=(1.0,1.06)),[big('SUPER BOWL',170,LC,370,w('1.7','super'),K,None,680,-3,sc=WHT,st=12),big('CHAMPS',260,LC,570,w('1.7','bowl'),RD,None,700,-3,st=14,sc=WHT)],cap=False,tr='flash',k=1); HIT.append(t)
S(w('1.8','and'),Photo('Whaway',fx=.36,fy=.42,z=(1.12,1.30),par=0),tr='whip',k=1); t=w('1.8','the',1); S(t,Dark(space(t-.1,w('1.8','safeties'),w('1.8','corners'),w('1.8','everybody')-.2,Y)),[],tr='whip',k=1)
S(w('1.8','he'),Photo('Whcov',fx=.62,fy=.45,z=(1.0,1.16),par=0),[big('WITHOUT THE BALL',230,1000,820,w('1.8','without'),Y,None,1500,-2,st=12)],tr='cut',k=1); hide(w('1.8','without'),w('1.9','you'))
t=w('1.9','you'); t2=w('1.9','you',1); t3=w('1.9','you',2)
def chk(x,y,a):
    def f(F,q):
        k1,k2=ease((q-a)/.1),ease((q-a-.09)/.13)
        if q<a: return
        L=[((x,y),(x+75*k1,y+75*k1))]+([((x+75,y+75),(x+75+170*k2,y+75-205*k2))] if q>a+.1 else [])
        for c,th in ((BLK,66),((60,230,110),40)): [line(F,*l,c,th) for l in L]
    return f
teach=lambda x,a,b:[small('YOU CAN TEACH A',68,LC-10,330,a,WHT,620),big(x,220,LC-10,490,b-.05,WHT,None,620,st=14),chk(420,720,b+.12)]
S(t,Photo('Weover',at='R',fx=.48,fy=.35,z=(1.05,1.12)),teach('ROUTE',t,w('1.9','route')),cap=False,tr='whip',k=1); S(t2,Photo('Wmline',at='R',fx=.5,fy=.4,z=(1.0,1.08)),teach('BLOCK',t2,w('1.9','block')),cap=False,tr='whip',k=1)
S(t3,Mix(1,streak,cut('mill',1100,1400,1110,t3,WHT,900,0,zoom=.04,dur=.3)),[big("YOU CAN'T TEACH",200,680,470,w('1.9',"can't"),K,None,960,-3,st=14,sc=WHT),big('THAT',420,680,740,w('1.9','that'),RD,None,960,-3,st=16,sc=WHT)],cap=False,tr='flash',k=1); HIT.append(t3)
# ======================================================= THE QUESTION + END SCREEN
t=sec('E'); LAST=[x for x in WD if x[3]=='E'][-1][2]; TE2=LAST+.55; END=LAST+8.75
def endbg(F,q):
    P,Q=plate(4),plate(1); F[:]=P[80:80+H,80:80+W]; m=memo('endm',lambda:(lambda a:cv2.fillConvexPoly(a,np.array([(1080,0),(1920,0),(1920,1080),(840,1080)]),255,cv2.LINE_AA))(np.zeros((H,W),np.uint8))); cv2.copyTo(Q[80:80+H,80:80+W],m,F); line(F,(1080,-10),(840,1090),WHT,14)
S(t,Dark(endbg,cut('Whrav',980,440,1090,t,A[4],-500,0,zoom=.010),cut('hstar',1010,1440,1090,t,WHT,500,0,zoom=.010)),[big('SIZE',320,440,790,w('E.0','size'),WHT,A[4],700,st=12),big('SPEED',320,1440,790,w('E.1','speed'),K,None,860,st=16,sc=WHT),pop(T('OR',110,WHT,False,stroke=14),935,520,w('E.1','beats')),tag('TELL ME WHY ↓',960,985,w('E.1','tell'),RD,90,WHT)],cap=False,tr='flash',k=1); HIT.append(t)
def frames(F,q):   # empty slots for the two YouTube end-screen elements
    u=q-TE2; e=ease(u/.4); x0,y0,x1,y1=960,300,1800,772; b=box(x1-x0,y1-y0,18,(10,10,14),215,(255,222,0),7); blit(F,b,(x0+x1)/2+600*(1-e),(y0+y1)/2); blit(F,T('WATCH THIS NEXT',62,WHT,sh=.8),(x0+x1)/2+600*(1-e),y0-52)
    cx,cy,r=480,520+500*(1-e),165; cv2.circle(F,(cx,int(cy)),r+8,(12,12,16),-1,cv2.LINE_AA); cv2.circle(F,(cx,int(cy)),r+int(5*math.sin(u*4)),bgr((255,40,30)),10,cv2.LINE_AA); blit(F,T('SUBSCRIBE',66,WHT,sh=.8),cx,cy+r+70)
S(TE2,Mix(4,frames),[small('SIZE OR SPEED?',110,480,150,TE2+.1,Y,760),small('TELL ME WHY IN THE COMMENTS',56,1000,1022,TE2+.35,WHT,1300),likesub(TE2+.45,w('Z','like'),1e9,1380,872,k=.9,both=False)],cap=False,tr='whip',k=9)
SH.sort(key=lambda s:s['t']); N=int(END*FPS); S_=[(sec(k),k) for k in ('O','8','7','6','5','4','3','2','1','E')]
for i,s in enumerate(SH):
    s['d']=(SH[i+1]['t'] if i+1<len(SH) else END)-s['t']
    if s['k'] is None: q=[k for k in S_ if k[0]<=s['t']+.05][-1][1]; s['k']=0 if q=='O' else int(q)
    if isinstance(s['bg'],Photo): s['bg'].k=s['k']
