# plan.py: the three Shorts, picked with SK=B, J or M. S(start, background, on-top elements, caption on/off, transition, colour)
import os
from gs import *
SK=os.environ['SK']
WD=json.load(open(D+f'words_{SK}.json')); nm=lambda s:s.lower().strip('.,?!:"')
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
def big(t,s,cx,cy,t0,c=WHT,g=None,mw=900,rot=0,t1=1e9,st=0,**kw): s=fit(t,s,mw); return pop(T(t,s,c,glow=g,stroke=st,**kw),cx,cy,t0,t1,rot,big=True)
def small(t,s,cx,cy,t0,c=WHT,mw=765,t1=1e9): s=fit(t,s,mw,False); return slide(T(t,s,c,False,sh=.85,stroke=5),cx,cy,t0,0,60,t1)
def hide(a,b): HIDE.append((a,b))
A=ACC; R_=(255,60,60)

LAST=WD[-1][2]; END=LAST+.42; MIDY=196; Y=(255,222,0); G=(110,220,60); step=lambda n,tx,t:[tag(f'{n}  {tx}',540,1232,t,ACC[2],66,BLK)]
def endcard(k,t,els,tf):   # the pitch: full video first, then like and subscribe on the spoken words
    S(t,Mix(k,*els),[full(tf,Y),likesub(w('like','if')-.05,w('like','like'),w('like','subscribe'),cx=490,cy=1432,k=.78)],cap=False,tr='whip')
if SK=='B':
    KK=2; MID=(w('tease','second')-.05,2.3)
    S(0,Photo('hA',fx=.44,fy=.42,z=(1.0,1.07),punch=.10,par=0),[])
    S(w('hook','jumped'),Photo('hA',fx=.40,fy=.36,z=(1.16,1.26),punch=.2,par=0),tr='zoom')
    t=w('hook','backwards'); S(t,Photo('hB',fx=.42,fy=.38,z=(1.08,1.30),punch=.35,par=0,shake=28),[big('BACKWARDS',220,540,1290,t,WHT,R_,960,-5,st=12)],cap=False,tr='flash',slam=True); HIT.append(t)
    t=w('how','saquon'); S(t,Photo('hcat',rh=1180,fx=.55,fy=.9,z=(1.0,1.10),par=0,fade=150),step(1,'CATCH',w('how','caught'))+[ring(548,900,120,170,t+.25,Y,12)],tr='whip')
    t=w('how','spun'); S(t,Photo('hspin',fx=.53,fy=.36,z=(1.10,1.22),par=0),step(2,'SPIN',t),tr='whip')
    t=w('how','and'); S(t,Photo('hC',fx=.58,fy=.20,z=(1.12,1.30),par=0),step(3,'BLIND HURDLE',t),tr='whip')
    t=w('how','he'); S(t,Photo('hB',fx=.50,fy=.45,z=(1.02,1.12),par=0),[],tr='zoom')
    t=w('coach','his'); S(t,Photo('coach',fx=.50,fy=.4,z=(1.0,1.08),par=0),[tag('HIS COACH, NICK SIRIANNI',540,1215,t+.25,WHT,54,BLK)],tr='whip')
    t=w('coach','only'); S(t,Photo('sqsm',fx=.48,fy=.35,z=(1.0,1.12)),[big('THE ONLY ONE',170,540,1130,t,WHT,ACC[2],920,-3,st=10),big('IN THE WORLD',170,540,1300,w('coach','world')-.12,ACC[2],None,920,-3,st=10)],cap=False,tr='flash')
    t=w('tease','and'); S(t,Photo('sqpt',fx=.45,fy=.4,z=(1.0,1.10)),[])
    t=w('tease','only'); S(t,Mix(2,cut('srun',960,600,1500,t,ACC[2],0,420,zoom=.02)),[big('ONLY',210,290,420,t,WHT,None,470,-4,st=12),big('#2',560,560,1200,w('tease','second'),WHT,None,900,-4,st=24,sc=(12,60,32))],cap=False,tr='flash',slam=True); HIT.append(w('tease','second'))
    t=w('tease','watch'); endcard(2,t,[board(t,2,ACC[2],{1},w('tease','what')-.1)],w('tease','full')-.15)
if SK=='J':
    KK=4; MID=(w('tease','size')-.05,2.3)
    S(0,Photo('jA2',rh=1320,fx=.52,fy=.45,z=(1.0,1.07),punch=.10,fade=260),[]); S(w('hook','guy')-.12,Photo('jA2',rh=1320,fx=.52,fy=.40,z=(1.18,1.26),punch=.18,fade=260),tr='zoom')
    t=w('hook','never'); S(t,Photo('jrug',fx=.62,fy=.42,z=(1.0,1.12),par=0),[big('0 DOWNS',250,540,1130,t+.12,WHT,R_,960,-3,st=12),big('OF FOOTBALL. EVER.',120,540,1300,w('hook','football')-.1,Y,None,940,-3,st=10)],cap=False,tr='flash',slam=True); HIT.append(t)
    t=w('who','jordan'); S(t,Photo('mline',fx=.50,fy=.4,z=(1.0,1.08),par=0),[big('6\'8"',250,290,1220,w('who','six-eight'),WHT,ACC[4],440,-3,st=12),big('365',250,780,1220,w('who','three'),WHT,ACC[4],440,-3,st=12),small('POUNDS',56,780,1360,w('who','three')+.15,ACC[4])],tr='whip'); hide(w('who','six-eight')-.05,t+9)
    HIDE[-1]=(w('who','six-eight')-.05,w('rugby','he')-.06)
    t=w('rugby','he'); S(t,Photo('jrug2',fx=.52,fy=.36,z=(1.0,1.12),par=0),[tag('RUGBY · AUSTRALIA',540,1232,t+.15,ACC[4],66,WHT)],tr='whip')
    t=w('rugby','they'); S(t,Mix(4,rounds(t,w('rugby','seventh'),ACC[4])),[big('ROUND 7',240,540,1120,w('rugby','seventh'),WHT,ACC[4],920,-3,st=10)],tr='whip'); hide(w('rugby','seventh')-.05,w('rugby','and')-.06)
    t=w('rugby','and'); S(t,Photo('jk',rh=1240,fx=.50,fy=.4,z=(1.0,1.12),par=0,fade=170))
    t=w('pay','six'); S(t,Photo('jwh',fx=.45,fy=.4,z=(1.0,1.10)),[tag('6 YEARS LATER',540,985,t+.1,ACC[4],66,WHT),count(0,66,w('pay','sixty-six')-.1,.7,lambda v:f'${int(round(v))}M',430,WHT,540,1230,glow=(60,230,110),mw=880)],tr='whip'); hide(w('pay','sixty-six')-.12,w('ring','now')-.06)
    t=w('ring','now'); S(t,Photo('jsb',fx=.47,fy=.36,z=(1.0,1.10)),[rings3([w('ring','ring')-.15],[540],1120,s=410)],tr='flash'); HIT.append(t)
    t=w('tease','and'); S(t,Mix(4,cut('jwh',940,580,1500,t,ACC[4],0,420,zoom=.02)),[big('SIZE',300,540,430,w('tease','size'),WHT,ACC[4],900,-4,st=14)],cap=False,tr='whip')
    t=w('tease','only'); S(t,Mix(4,cut('jwh',940,580,1500,t-w('tease','only')+w('tease','and'),ACC[4],0,420,zoom=.02)),[big('ONLY',210,290,420,t,WHT,None,470,-4,st=12),big('#4',560,560,1200,w('tease','fourth'),WHT,None,900,-4,st=24,sc=(14,48,96))],cap=False,tr='flash',slam=True); HIT.append(w('tease','fourth'))
    t=w('tease','guess'); endcard(4,t,[board(t,4,ACC[4],{1,2,3},w('tease','what')-.1)],w('tease','full')-.15)
if SK=='M':
    KK=0; MIDY=1238; MID=(w('tease','not')-.1,2.3)
    S(0,Photo('mA',fx=.44,fy=.36,z=(1.0,1.08),punch=.12),[big('TOUCHDOWN',190,540,1250,w('hook','touchdown'),Y,None,940,-3,st=12)]); hide(w('hook','touchdown')-.04,w('hook','now')-.06)
    t=w('hook','now'); S(t,Photo('mB',fx=.44,fy=.36,z=(1.0,1.16),punch=.10),[],tr='whip',slam=True); HIT.append(w('hook','behind'))
    t=w('pick','budda'); S(t,Photo('mint',fx=.48,fy=.85,z=(1.38,1.52),par=0),[tag('SEATTLE AT ARIZONA · 2020',540,212,t+.1,Y,52,BLK)],tr='whip')
    t=w('pick','and'); S(t,Photo('mwide',fx=.50,fy=.6,z=(1.0,1.12),par=0),[path([(470,1010),(300,1090),(120,1190)],w('pick','nobody')-.1,.4,Y,22)])
    t=w('pick',"that's"); S(t,Photo('mA',fx=.44,fy=.32,z=(1.18,1.28)),[big('6 POINTS',250,540,1240,w('pick','six'),WHT,R_,940,-3,st=12)],tr='zoom'); hide(w('pick','six')-.05,w('chase','except')-.06)
    t=w('chase','except'); S(t,Photo('mface',fx=.52,fy=.32,z=(1.0,1.10)),[tag('D.K. METCALF',540,1240,w('chase','d.k')-.02,Y,86,BLK)],cap=False,tr='flash',slam=True); HIT.append(t)
    t=w('chase','starts'); S(t,Dark(chase(t,w('chase','ten')+.3,w('chase','hits')+.4)),[],tr='whip')
    t=w('chase','hits'); S(t,Mix(1,cut('mB',700,540,1555,t,WHT,500,0,zoom=.02,dur=.3)),[gauge(t,22.64,w('chase','six',0,True)-t+.05,lambda v:f'{v:.2f}','MPH',(230,30,30),cx=540,cy=420,R=290,red=20,s=180)],cap=False,tr='zoom')
    t=w('chase','and'); S(t,Photo('mgrab',fx=.52,fy=.42,z=(1.0,1.14),punch=.25,shake=24),[big('RUNS HIM DOWN',190,540,1290,w('chase','runs'),WHT,None,940,-3,st=14)],cap=False,tr='flash',slam=True); HIT.append(t)
    t=w('zero','and'); S(t,Photo('mpyl',rh=1200,fx=.56,fy=.45,z=(1.0,1.10),par=0,fade=170),[big('0 POINTS',280,540,1240,w('zero','nothing'),WHT,R_,960,-3,st=14)],tr='whip'); hide(w('zero','nothing')-.05,w('tease','and')-.06)
    t=w('tease','and'); S(t,Photo('mrun',rh=1200,fx=.48,fy=.42,z=(1.0,1.09),fade=170),[],tr='whip')
    t=[x for x in WD if x[3]=='tease' and x[0].startswith("That")][0][1]
    def shadow():   # the mystery man: only his outline
        a=cutspr('hstar',1180,None); al=a[...,3]; P=90; al=cv2.copyMakeBorder(al,P,P,P,P,cv2.BORDER_CONSTANT); g=cv2.GaussianBlur(cv2.dilate(al,np.ones((9,9),np.uint8)),(0,0),16); f=al.astype(np.float32)/255; o=np.dstack([14*f]*3+[al]).astype(np.float32); e=np.clip(cv2.GaussianBlur(cv2.dilate(al,np.ones((13,13),np.uint8)),(0,0),2).astype(np.float32)/255-f,0,1)[...,None]; o[...,:3]+=e*255; o[...,3:]+=e*255; return o.clip(0,255).astype(np.uint8)
    def mystery(F,q,t=t):
        u=q-t; S_=memo('shd',shadow); blit(F,S_,540+700*(1-ease(u/.3)),1530,1+.02*u,0,1,.5,1); blit(F,T('?',330,Y,False,sh=0),540+700*(1-ease(u/.3)),760,1+.06*math.sin(u*7))
    fl=w('tease',"didn't"); flg=lambda F,q:(lambda u:blit(F,flagspr(430),800,430-700*(1-ease(u/.28)),1,-8+30*(1-ease(u/.35))) if u>=0 else None)(q-fl+.1)
    S(t,Mix(1,mystery),[flg,big("DIDN'T COUNT",210,540,1260,fl,R_,None,960,-3,st=14,sc=WHT)],cap=False,tr='zoom',slam=True); HIT.append(fl)
    t=w('tease','watch'); endcard(9,t,[topspeed(t,t+.1,w('tease','see')-.1,Y)],w('tease','full')-.15)
SH.sort(key=lambda s:s['t']); N=int(END*FPS)
for i,s in enumerate(SH):
    s['d']=(SH[i+1]['t'] if i+1<len(SH) else END)-s['t']; s['k']=KK if s['k'] is None else s['k']
    if isinstance(s['bg'],Photo): s['bg'].k=s['k']
