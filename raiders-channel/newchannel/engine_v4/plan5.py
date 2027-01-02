# plan5.py: every shot, tied to the spoken words (and to the real voices between them)
from qt import *
from film import _ell,_line
WD=json.load(open(D+'words_l.json')); PA={}
for q in WD: PA.setdefault(q[3]+str(q[4]),[]).append(q)
nz=lambda x:x.lower().strip('.,?!"“”').replace('’',"'")
def hit(p,x,n=0):   # a capital letter asks for the word exactly as written
    L=[q for q in PA[p] if (nz(q[0])==x.lower() if x[0]==x[0].lower() else q[0].strip('.,?!"“”').replace('’',"'")==x)]
    if len(L)<=n: raise SystemExit(f'word not found: {p} {x} {n}')
    return L[n]
w=lambda p,x,n=0:hit(p,x,n)[1]
s0=lambda p:PA[p][0][1]
e0=lambda p:PA[p][-1][2]
SH=[]; KK=[0]; CT={}
def S(t,bg,els=(),tr='cut',lab=True,film=False):
    SH.append(dict(t=max(0.,float(t)-.05),bg=bg,els=[e for e in els if e],k=KK[0],tr=tr,lab=lab,film=film))
    if getattr(bg,'card',0): CT[bg.k]=float(t)-.05
num=lambda a='',b='':(lambda v:f'{a}{v:,.0f}{b}')
LX=120; DONE=lambda k:{j:-9 for j in ORD if j>k}; POS=lambda k:{j:-9 for j in ORD if j>=k}; NG=lambda k:{j:('0 games',-9) for j in ORD if j>k and j!=2}
def nxt(k,t,tn,to=None,z=1.02):   # he is crossed out, the strip moves one frame, the next one turns into a picture
    return Strip(pos={**POS(k),k-1:tn+.42},x_={**DONE(k),k:t+.25},note={**NG(k),k:('0 games',t+.75)},ring_={} ,cam=((t-.1,k-.0,z),(tn-.25,k-.0,z*1.04),(tn+.35,k-1,z*1.0),(tn+3,k-1,z*1.06)),blank=(2,1))
# ================= the opening
t=0; c0=63.9-.9
S(0,Vid('ra',[(0,cs('feet',0,55.9)),(5,cs('feet',0,55.9)+5)],fy=[(0,.36),(1.2,.34),(3,.40)]),[quote('feet','Auburn radio, January 10, 2011')],lab=False)
t=s0('N0'); q=[w('N0',x) for x in ('seven','college','stars','take','nfl')]
S(t,Strip(pos=dict(zip((7,6,5,4,3),q)),cam=((t-.3,7.2,.92),(e0('N0') if 0 else w('N0','nfl')+.3,2.9,.92)),cy=.5),[],tr='flash',lab=False)
t=w('N0','One'); S(t,Pic('heisman',z=(1.04,1.14),fx=.52,sh='L',op=.5),[head('The Heisman',170,LX,800,w('N0','heisman')-.1)],lab=False)
t=w('N0','One',1); S(t,Vid('ct2',[(0,3.9),(2.8,6.6)],fx=.5,fy=.5,z=(1.,1.05)),[],lab=False)
t=w('N0','One',2); S(t,Vid('ostd',[(0,2.35),(3,5.1)],fy=.60),[],lab=False)
t=w('N0','as'); S(t,Pic('clbig',z=(1.10,1.02),fx=.5,fy=.35,sh='B',op=.4),[head('Freshman.',230,W/2,860,w('N0','freshman')-.05,ax=.5)],lab=False,tr='flash')
t=w('N0','And'); tb=w('N0','before')-.1; n6=cnt(0,6e6,w('N0','six')-.35,.8,num('$'),230,LX,470,mw=1200); S(t,Vid('hl3',[(0,2.2),(6,7.6)],fy=.45,sh='L'),[n6],lab=False,film=True)
S(tb,Vid('hl5',[(0,.7),(4,4.4)],fy=.45,sh='L'),[n6,head('before the NFL would let him in',74,LX,650,tb+.05)],lab=False,film=True)
t=s0('N1'); tx=w('N1','lost'); ta=w('N1','all'); X5={k:tx-.1+(ta-tx+.15)*i/4 for i,k in enumerate((7,6,5,4,3))}
S(t,Sheet7(pos=POS(3),x_=X5),[],lab=False)
t=w('N1','Put'); t15=w('N1','15')-.25
S(t,Tab(),[cnt(0,15,t15,.9,num(),560,150,430,col=INK2),globals()['lab']('NFL games, all seven combined',172,740,w('N1','games')-.1,col=INK2,s=42),sheet15(t15,.9,t+.05)],lab=False,tr='adv')
def _stop(u,d,i=7,z=1.5):   # the film spins like a slot machine and lands on a frame with nobody in it
    x1=i*PIT*z-(W-FW*z)/2; T_=max(.5,w('N1','same')-.15-w('N1','And')); q=clamp(u/T_); return x1-5200*(1-q)**2.6+x1*0
t=w('N1','And'); S(t,Run(['clbig','petenn','dyclose','larun','prrun','petenn','clbig',None,'dyclose','prrun','larun','petenn'],z=1.5,ez=_stop),[head('One guy.',190,W/2,540,w('N1','same')-.1,ax=.5,dur=.2)],lab=False,tr='flash')
t=w('N1',"He's"); S(t,Run([None,'clbig',None,'petenn','dyclose',None,'larun','prrun'],z=1.7,ez=lambda u,d:9000*ease(u/2.4)),[],lab=False)
KK[0]=7; S(e0('N1')+.24,Title(7,'dyclose','Michael','Dyer','Auburn, 2010','L',fx=.9),tr='cut',lab=False)
# ================= 7 Michael Dyer
t=B_('spun')-.30; a=cs('spun',t+.05,55.9,0); S(t,Vid('ra',[(0,a),(8,a+8)],fy=[(0,.42),(3.2,.52),(4.4,.50),(6,.38)]),[quote('spun','Auburn radio call')],tr='flash')
t=s0('70'); a7=Vid('aub2',[(0,.27),(2.6,.95),(5.4,2.0),(7.2,2.45),(10.8,3.15)],flow=True); at_=lambda x,y,mid:(x*1920/1171,y*1920/1171-(1080*mid*1920/1171-540))
def dyring(c,ts,a):
    def f(F,q):
        if q<a or q>a+3.4: return
        fr=c.src(q-ts)*c.fr; x,y=[float(np.interp(fr,[60,70,80,90,100],k)) for k in ([374,405,439,462,481],[395,412,439,510,575])]; X,Y=at_(x,y,.39); wax(F,part_(_ell(X,Y,150,118),eio((q-a)/.4)),9)
    f.pen=a; return f
S(t,a7,[lab('BCS national championship, January 10, 2011'.replace('BCS n','BCS N'),LX,310,t+.3,w('70','tackled')-.2),head('Tied, 19 to 19',150,LX,210,w('70','tied')-.05,w('70','tackled')-.2),dyring(a7,t-.05,w('70','tackled')-.1)])
KN={20:(300,705),24:(290,715),28:(300,715),32:(335,712),36:(355,722),40:(395,730),44:(425,740),48:(470,752),52:(530,790)}
def kneering(c,ts,a):
    def f(F,q):
        if q<a: return
        fr=c.src(q-ts)*c.fr; x,y=[float(np.interp(fr,list(KN),[v[i] for v in KN.values()])) for i in (0,1)]; X,Y=at_(x,y,.62); wax(F,part_(_ell(X,Y,125,92),eio((q-a)/.4)),10)
    f.pen=a; return f
t=s0('71'); ck=Vid('aubrep2',[(0,.62),(.52,.97),(1.44,1.27),(2.3,1.50),(3.6,1.70)],flow=True); S(t,ck,[kneering(ck,t-.05,w('71','knee')+.05),head('Never down.',150,LX,190,w('71','touched')-.05)])
t=w('71','So'); S(t,Vid('aubrun2',[(0,.35),(4,4.2)]),[cnt(0,37,w('71','37')-.35,.6,num('',' yards'),170,LX,850,mw=900)])
t=B_('dead')-.1; a=cs('dead',t+.05,55.9,0); S(t,Vid('ra',[(0,a),(3,a+3)],fy=[(0,.30),(11.25-a,.30),(11.29-a,.62)]),[quote('dead','Auburn radio call')])
t=w('71','A'); S(t,Vid('aubkick2',[(0,1.25),(4.4,4.75)]),[])
t=B_('wins')-.25; a=cs('wins',t+.05,121.5,0); S(t,Vid('rk',[(0,a),(6,a+6)],fy=[(0,.35),(1,.3)]),[quote('wins','Auburn 22, Oregon 19')],tr='flash')
t=s0('72'); S(t,Pic('dyhang',z=(1.02,1.10),fx=.5,sh='L',op=.5),[cnt(0,143,w('72','143')-.4,.6,num(),330,LX,420),head('rushing yards',110,LX+6,650,w('72','yards')-.05)])
t=w('72','was'); S(t,Pic('dyjumbo',z=(1.30,1.62),fx=.34,fy=.40,to=(.30,.46),par=0),[])
t=w('72','That'); S(t,Pic('dybo',z=(1.02,1.10),sh='L',op=.5),[head("Bo Jackson's",140,LX,700,w('72','bo')-.05),head('freshman record. Gone.',100,LX+4,850,w('72','freshman')-.05)])
t=s0('73'); S(t,Pic('dyface',z=(1.16,1.04),fx=.5,fy=.3,sh='A',op=.15),[],tr='flash'); t=w('73','Auburn')-.15; P1=dict(rot=-3,no='1'); pa=prt('dyface',760,560,420,t+.05,**P1)
S(t,Tab(),[pa,lab('Auburn',232,790,t+.4,col=INK2,s=46),pen('suspended',130,470,760,w('73','suspended')-.05),prt(None,720,1420,470,w('73','transferred')-.1,3,no='2'),lab('Arkansas State',1068,842,w('73','Arkansas')-.1,col=INK2,s=46),arrow((900,905),(1130,905),w('73','transferred')+.2,50)],tr='adv')
t=w('73','That'); S(t,Seq(['dc1','dc2','dc1','dc2'],1.25,z=(1.02,1.10),par=0,fx=.46,fy=.5,sh='B',op=.45),[head('March 2012',150,LX,830,t+.25),lab('Stock dashcam stills',1800,64,t+.1,ax=1,s=26)],tr='flash')
t=w('73','Dyer'); S(t,Pic('dyclose',z=(1.04,1.14),fx=.9,gray=1.,sh='L',op=.5),[head('Not charged.',170,LX,420,w('73',"wasn't")+.1),head('Dismissed.',170,LX,620,w('73','dismissed')-.05)])
t=w('73','He'); S(t,Tab(),[prt(None,980,W/2,450,t,-2,no='2'),lab('Arkansas State',W/2,930,t+.15,col=INK2,s=46,ax=.5),pen('0 games',200,W/2,450,w('73','never')-.05,ax=.5)],tr='adv')
t=s0('74'); S(t,Pic('dylou1',z=(1.12,1.18),sh='R',op=.86,fx=0.),[head('Louisville',170,1100,300,w('74','Louisville')-.05),head('Undrafted.',120,1104,470,w('74','undrafted')-.05)],tr='adv')
t=w('74','The'); S(t,Pic('dylou2',z=(1.10,1.02),sh='L',op=.88,fx=1.),[lab('Las Vegas? No. Oakland Raiders, 2015',LX,300,t+9999),head('Signed in May.',130,LX,420,w('74','signed')-.05),head('Cut in September.',130,LX,590,w('74','cut')-.05)])
t=w('74','The',1); S(t,Pic('dyrun1',z=(1.32,1.14),fx=.66,sh='L',op=.6),[cnt(9,0,w('74','single')-.3,.4,num(),430,LX,430),head('NFL carries',130,LX+8,730,w('74','carry')-.05)])
t=s0('75'); S(t,nxt(7,t,w('75','next')),[],lab=False,tr='adv')
# ================= 6 Tyrone Prothro
KK[0]=6; S(e0('75')+.14,Title(6,'prrun','Tyrone','Prothro','Alabama, 2005','L',fx=0.,fy=.08,box_=(0,0,.74,1)),lab=False)
t=s0('60'); S(t,Vid('ct',[(0,0),(w('60','They')-t,1.0),(w('60','So')-t,5.5)],fy=[(0,.50),(w('60','They')-t,.50),(w('60','So')-t,.60)],fx=.5,flow=False),[lab('September 10, 2005',LX,905,t+.1,w('60','They')-.1),head('4th and 12',170,LX,790,w('60','fourth')-.05,w('60','They')-.1)],tr='flash')
t=w('60','So'); S(t,Pic('prcatch',z=(1.03,1.24),fx=.42,fy=.42,par=.02),[])
t=w('60','Then'); S(t,Vid('ct',[(0,5.3),(3,7.6)],fx=.6,fy=.62,z=(1.0,1.06)),[])
t=w('60','People'); S(t,Pic('prcel',z=(1.02,1.08),sh='B',op=.5,par=.02),[head('The Catch',230,W/2,820,w('60','Catch')-.3,ax=.5)])
t=B_('back')-.25; a=cs('back',t+.05,21.2,0); S(t,Vid('ct2',[(0,a),(6,a+6)],fx=.5,fy=.5),[quote('back','ESPN2 broadcast')],tr='flash')
t=s0('61'); S(t,Pic('bryant2',z=(1.0,1.1),par=0,sh='L',op=.5),[lab('October 1, 2005',LX,300,t+.1,s=40),head('Florida',210,LX,440,w('61','Florida')-.05),head('at Alabama',120,LX+4,620,w('61','comes')-.05)],tr='adv')
t=w('61','On'); S(t,Pic('croyle',z=(1.06,1.14),fx=.8,sh='',par=0),[])
t=w('61','Prothro'); S(t,Pic('prtd2',z=(1.02,1.10),sh='L',op=.45,to=(.7,.4)),[cnt(0,87,w('61','87')-.4,.6,num('',' yards'),250,LX,500)],tr='flash')
t=w('61','By'); S(t,Pic('prtd',z=(1.12,1.0),par=.02,sh='R',op=.62),[head('134 yards',150,1080,330,w('61','134')-.05),head('2 touchdowns',124,1080,510,w('61','touchdowns')-.3)])
t=w('61','and',1); S(t,Pic('prsb',z=(1.45,1.6),fx=.5,fy=1.,par=0,sh='L',op=.6),[head('Alabama 31',118,LX,420,w('61','31')-.1),head('Florida 3',118,LX,560,w('61','3')-.1)])
t=s0('62'); S(t,Pic('prsb2',z=(1.42,1.52),par=0,fx=.25,fy=.95),[])
t=w('62','But'); S(t,Pic('prrun',z=(1.02,1.14),fx=.6,fy=.3,sh='B',op=.5),[head('4th down. Deep ball.',130,LX,850,w('62','throw')-.05)])
t=w('62','He'); S(t,Pic('bryant',z=(1.25,1.02),par=0,dim_=(t+.2,w('62','breaks')-.05,.86)),[])
t=w('62',"I'm"); S(t,Blk,[head("I'm not going to show it.",92,W/2,500,t,ax=.5)],lab=False)
t=s0('63'); S(t,Pic('hall2',z=(1.0,1.16),par=0,sh='L',op=.5),[head('About 25 days',150,LX,420,w('63','about')-.05),head('in the hospital',100,LX+4,570,w('63','hospital')+.7),lab('Stock photo',1800,64,t+.1,ax=1,s=26)],tr='fade')
t=w('63','and'); S(t,Pic('bed',z=(1.0,1.12),par=0,sh='L',op=.72,fx=.6),[head('10 surgeries.',160,LX,420,w('63','ten')-.05),head('At least.',110,LX+4,600,w('63','surgeries')+.3),lab('Stock photo',1800,64,t-9,ax=1,s=26)])
t=w('63','The',1); S(t,Pic('prcatch',z=(1.10,1.02),fx=.3,sh='R',op=.62),[head('Best play',160,1210,330,w('63','best')-.05),head('in all of sports',96,1214,480,w('63','all')-.05),lab('ESPY Award, 2006',1216,590,w('63','ESPY')-.05,s=40)],tr='flash')
t=w('63','He',1); S(t,Pic('prtd2',z=(1.25,1.02),fy=.4,fx=.8,gray=.85),[])
t=s0('64'); S(t,Pic('prnow',z=(1.0,1.08),fy=.28,sh='L',op=.5),[lab('As of late 2025',LX,300,t+.1,s=40)],tr='x')
t=w('64','at'); S(t,Pic('jasper',z=(1.02,1.14),fx=.45,par=0),[lab('High school football in Jasper, Alabama',1800,960,t+.1,s=36,ax=1)])
t=w('64','But'); S(t,Pic('bryant',z=(1.14,1.02),par=0),[])
t=w('64','They'); S(t,Pic('prsb',z=(1.7,1.42),fx=.5,fy=1.,par=0,sh='A',op=.35),[head('Up 28.',300,W/2,540,w('64','28')-.05,ax=.5)])
t=w('64','Why'); S(t,Pic('prrun',z=(1.05,1.55),fx=.62,fy=.22),[])
t=s0('65'); S(t,nxt(6,t,w('65','next')),[],lab=False,tr='adv')
# ================= 5 Ryan Perrilloux
KK[0]=5; S(e0('65')+.14,Title(5,'petenn','Ryan','Perrilloux','LSU, 2007','R',fx=.0,box_=(.16,0,1,1),mw=700),lab=False)
t=s0('50'); S(t,Pic('petd',z=(1.32,1.5),fx=.56,fy=.52,sh='L',op=.45),[head('Three numbers',150,LX,860,w('50','three')-.1)],tr='adv'); t=w('50','first')-.15; S(t,Leader('1',w('50','one')-.05,t),[],lab=False,tr='flash')
t=s0('51'); S(t,Tab(),[prt('pethrow',860,580,450,t,-3,no='5',fx=.5),lab('Class of 2005',1124,300,w('51','top')-.3,s=42,col=INK2),head('No. 1',250,1112,450,w('51','top')-.05,col=INK2),head('quarterback recruit',84,1124,630,w('51','quarterback')-.05,col=INK2),arrow((1100,760),(900,690),w('51','country')-.2,40)])
t=w('51','He'); S(t,Tab(),[head('Texas',260,LX+40,330,w('51','Texas')-.1,col=INK2),lab('committed for months',LX+52,520,w('51','months')-.2,col=INK2,s=42),strike(LX+30,350,LX+700,318,w('51','switched')-.05,th=20),prt('pel1',840,1410,430,w('51','lsu')-.25,3,ar=1.5,fx=.5,no='LSU'),lab('LSU, on signing day',1010,800,w('51','signing')-.1,col=INK2,s=42)],tr='adv')
t=w('51','Texas',1); tm=w('51','That'); S(t,Pic('mccoyrun',z=(1.35,1.75),fx=.52,fy=.66,par=0),[lab("Texas' other quarterback",LX,300,t+.3,s=42),head('just in case',130,LX,420,w('51','just')-.05)])
S(tm,Pic('mccoy',z=(1.12,1.20),fx=.5,fy=.75,sh='B',op=.5),[head('Colt McCoy',230,W/2,850,w('51','Colt')-.05,ax=.5)],tr='flash')
t=s0('52'); S(t,Pic('sec07',z=(1.0,1.1),par=0),[],tr='adv')
t=w('52','starter'); S(t,Pic('flynn',z=(1.02,1.10),sh='L',op=.35),[lab("LSU's starter, hurt",LX,905,w('52','hurt')-.05,s=44)])
t=w('52','Perrilloux'); S(t,Pic('petenn',z=(1.24,1.32),fx=1.,sh='R',op=.72,fy=.3),[head('LSU 21',150,1230,300,w('52','won')-.05),head('Tennessee 14',110,1230,450,w('52','won')+.15),head('Game MVP',110,1230,610,w('52','MVP')-.1)])
t=w('52','A'); S(t,Pic('bcs07',z=(1.0,1.08),par=0),[],tr='flash')
t=w('52','national'); S(t,Pic('trophy',z=(1.12,1.0),par=.02),[head('National champions',150,LX,850,t+.05)])
t=w('52','The'); S(t,Pic('miles',z=(1.0,1.10),par=.02),[lab('Les Miles, LSU head coach',LX,905,t+.3,w('52','Perrilloux',1),s=50)])
t=w('52','The',1); S(t,Pic('pethrow',z=(1.35,1.15),fx=.55,fy=.30),[])
t=s0('53'); S(t,Leader('3',w('53','three')-.05,t),[],lab=False,tr='flash')
t=w('53',"That's"); q=w('53','suspended'); qs=(t+.3,(t+.3+q)/2,q-.02); S(t,Tab(),[*[prt(n,560,400+560*i,410+(12,-18,16)[i],t-.6+.12*i,(-3,2,-2)[i],ar=1.2,fx=f,no=str(i+1)) for i,(n,f) in enumerate((('petd',.62),('pethrow',.35),('petenn',.25)))],*[xx(400+560*i,410,150,x,th=17) for i,x in enumerate(qs)],head('Suspended',120,W/2,840,q-.05,col=INK2,ax=.5)])
t=w('53','In'); S(t,Pic('pepost',z=(1.02,1.14),sh='L',op=.45,gray=.5),[lab('May 2008',LX,640,t+.15,s=44),head('Dismissed',190,LX,780,w('53','dismissed')-.05)])
t=s0('54'); S(t,Pic('pejsu',z=(1.02,1.10),sh='L',op=.3),[lab('One level down',LX,760,w('54','level')-.1,s=42),head('Jacksonville State',92,LX,865,w('54','Jacksonville')-.05)],tr='adv')
t=w('54','and'); S(t,Pic('pejsu2',z=(1.02,1.14),fy=.3,sh='R',op=.4),[head('Best offensive',90,1290,690,w('54','best')-.05),head('player',90,1290,790,w('54','offensive')+.1),lab('in his conference',1294,880,w('54','conference')-.1,s=40)])
t=w('54','Nobody'); S(t,Pic('pepost',z=(1.5,1.4),fx=.5,fy=.25),[])
t=w('54','The'); S(t,Pic('peeli',z=(1.0,1.08),par=0,fy=.3,sh='B',op=.6),[head('New York Giants',150,LX,820,w('54','Giants')-.1),lab('With Eli Manning',LX+6,930,w('54','shot'),s=46)],tr='adv'); t=w('54','almost')-.3; tt=w('54','kept')-.2; te=e0('54'); S(t,Tab(),[prt('peeli',900,600,430,t,-3,no='5'),lab('With Eli Manning',250,812,t,s=42,col=INK2),head('New York Giants',104,1120,230,t-9,mw=680,col=INK2)]+[pen(('cut','signed')[i%2],130,1150+330*(i%2),420+160*(i//2),tt+(te-tt-.25)*i/3) for i in range(4)])
t=s0('55'); S(t,Pic('peint',z=(1.04,1.16),fx=.5,fy=.35),[],tr='adv'); t=w('55','Regular')-.1; S(t,Leader('0',w('55','Zero')-.05,t),[lab('Regular season NFL games',W/2,930,w('55','Regular')+.1,col=INK2,s=46,ax=.5)],lab=False,tr='flash')
t=s0('56'); S(t,nxt(5,t,w('56','next')),[],lab=False,tr='adv')
# ================= 4 Marcus Lattimore
KK[0]=4; S(e0('56')+.14,Title(4,'larun','Marcus','Lattimore','South Carolina, 2010 to 2012','R',fx=0.,fy=.18,box_=(.0,0,1,.9),mw=760),lab=False)
t=s0('40'); S(t,Pic('field2',z=(1.0,1.12),par=.02),[],tr='flash')
t=w('41',"That's"); S(t,Pic('field3',z=(1.12,1.0),par=.02),[lab('Tennessee at South Carolina, October 27, 2012',LX,905,w('41','Tennessee')-.05,s=38)])
t=w('41',"They're"); S(t,Pic('field4',z=(1.02,1.14),par=.02),[])
t=B_('foot')-.15; a=cs('foot',t+.05,0,0); S(t,Vid('pod',[(0,a),(3.3,a+3.25)],fy=0.,fx=.4,z=(1.16,1.16)),[quote('foot','Marcus Lattimore, on the Glory Daze podcast')])
t=s0('42'); S(t,Pic('lafresh',z=(1.0,1.08),fy=.4,par=0),[],tr='adv')
t=w('42','The'); S(t,Pic('lagrab',z=(1.02,1.10),sh='L',op=.5),[lab('2011',LX,660,t+.15,s=46),head('Left knee',170,LX,790,w('42','left')-.05)])
t=w('42','He'); S(t,Pic('lahud',z=(1.04,1.14),par=0),[head('He came back.',140,LX,850,w('42','came')-.05)])
t=w('42','Now'); S(t,Pic('lagold',z=(1.02,1.10),sh='L',op=.5),[lab('2012',LX,660,t+.1,s=46),head('Right knee',170,LX,790,w('42','right')-.05)])
t=w('42','The',1); tk=w('42','three'); S(t,Tab(1),[*[(lambda i,t=t:(lambda F,q:wax(F,part_(_line((600+240*i,230),(604+240*i,640),seed=i+3),(q-t-.1-.1*i)/.25),26,CRM) if q>t+.1+.1*i else None))(i) for i in range(4)],*[strike(520+240*i,500,690+240*i,370,tk-.05+.22*i,th=22) for i in range(3)],head('3 of 4 major knee ligaments',104,W/2,810,tk-.05,ax=.5)])
t=w('42','ESPN'); S(t,Pic('field1',z=(1.14,1.02),par=0,sh='A',op=.55),[cnt(100,20,w('42','20')-.35,.6,num('','%'),420,W/2,420,ax=.5),lab('chance of ever walking normally again',W/2,690,w('42','chance')-.05,s=50,ax=.5),lab('What doctors told him, according to ESPN',W/2,770,t+.2,s=44,ax=.5,col=SOFT)])
t=B_('mom')-.12; a=cs('mom',t+.05,41.5,0); S(t,Vid('pod2',[(0,a),(6,a+6)],fy=0.,fx=.4,z=(1.16,1.16)),[quote('mom','Marcus Lattimore, on the X-ray room')])
t=s0('43'); S(t,Pic('ladraft',z=(1.12,1.22),fy=.0,par=0,sh='L',op=.35),[head('49ers, round 4',130,LX,150 if 0 else 860,w('43','49ers')-.05,w('43','He'))],tr='adv')
t=w('43','He'); S(t,Pic('lapress',z=(1.02,1.12),fy=.3,sh='R',op=.5),[head('A year and a half',92,1130,330,w('43','year')-.05),lab('of rehab',1134,425,w('43','knee')-.05,s=44)])
t=w('43','Then'); S(t,Pic('lart',z=(1.0,1.10),fy=.2,sh='L',op=.72,gray=.7),[lab('One week after he got back to practice',LX,690,w('43','finally')-.05,s=46),head('Retired.',200,LX,860,w('43','retired')-.05)])
t=w('43','He',1); S(t,Pic('lahug',z=(1.02,1.12),sh='L',op=.45),[head('23 years old',140,LX,690,w('43','23')-.05),head('0 NFL snaps',140,LX,850,w('43','snap')-.3)])
t=s0('44'); S(t,Pic('lasmile',z=(1.0,1.08)),[],tr='flash')
t=w('44','He'); S(t,Pic('portland',z=(1.0,1.12),par=0,to=(.56,.42)),[head('Portland',230,LX,830,w('44','Portland')-.05)],tr='x')
t=w('44','writing')-.35; S(t,Pic('latype',z=(1.0,1.06),fy=.30,to=(.5,.78)),[],tr='x')
t=w('44','In'); S(t,Pic('lapoem',z=(1.0,1.10),fy=.28,sh='L',op=.45),[lab('Oregon, 2024',LX,560,w('44','2024')-.05,s=42),head('Grand slam',150,LX,680,w('44','grand')-.05),head('poetry champion',110,LX+4,830,w('44','poetry')-.05)],tr='x')
t=w('44','He',1); S(t,Pic('larun',z=(1.0,1.08),fy=.25,sh='R',op=.45),[head('Most touchdowns',96,1110,230,w('44','more')-.05,mw=780),lab('in school history when he left',1114,320,w('44','school')-.05,s=38)])
t=w('44','Then'); S(t,Tab(),[prt('lamic1',430,420,470,t,-4,ar=.78,no='1'),prt('lalec',430,960,450,t+.35,2,ar=.78,no='2'),prt('lamic2',430,1500,475,t+.7,4,ar=.78,no='3')],tr='adv')
t=B_('gat1')-.12; a=cs('gat1',t+.05,57.,0); ag=cs('gat1',0,57.,0)
class Phone:   # his own phone video, upright, next to the words
    light=1
    def __init__(s,m): s.c=Clip('gat',m); s.T=Tab(0)
    def __call__(s,F,t,u,d): s.T(F,t,u,d); im=s.c.at(s.c.src(u)); q=np.full((1000,760,3),(20,20,22),np.uint8); q[20:980,20:740]=cv2.resize(im,None,fx=960/1080,fy=960/1080,interpolation=cv2.INTER_AREA)[:960,:][:,-0:][:, (int(795*960/1080)-720)//2 if int(795*960/1080)>720 else 0:][:, :720] if 795*960/1080>=720 else cv2.resize(im,(720,960)); F[40:1040,150:910]=q
S(t,Phone([(0,a),(BE('gat1')-t+.02,a+BE('gat1')-t+.02),(BE('gat1')-t+.03,cs('gat2',BE('gat1')+.08,57.)),(9,cs('gat2',BE('gat1')+.08,57.)+9-(BE('gat1')-t+.03))]),[quote('gat1','Marcus Lattimore, reading his own poem',cy=470,x=1010,mw=820,ax=0,lg=False,mx=16,col=INK2,z=120),quote('gat2','Marcus Lattimore, reading his own poem',cy=470,x=1010,mw=820,ax=0,lg=False,mx=16,col=INK2,z=120)],tr='x',lab=False)
t=s0('45'); S(t,nxt(4,t,w('45','next')),[head('National champion.',110,W/2,925,w('45','national')-.05,w('45','ended')-.05,col=INK2,ax=.5),head('Prison.',130,W/2,925,w('45','prison')-.05,w('45','And')-.02,col=INK2,ax=.5),head('Not the ending.',110,W/2,925,w('45',"that's")-.05,col=INK2,ax=.5)],lab=False,tr='adv')
# ================= 3 Maurice Clarett
KK[0]=3; S(e0('45')+.14,Title(3,'clbig','Maurice','Clarett','Ohio State, 2002','R',fx=.0,fy=.3,box_=(.20,0,1,1),mw=660),lab=False)
t=s0('30'); S(t,Seq(['dc3','dc4'],1.35,z=(1.02,1.12),par=0,fx=.46,fy=.5,sh='B',op=.45),[head('August 9, 2006',150,LX,800,w('30','August')-.05,w('30','Police')-.1),lab('Columbus, Ohio',LX+4,905,w('30','Columbus')-.05,w('30','Police')-.1,s=42),lab('Stock dashcam stills',1800,64,t+.1,ax=1,s=26)],tr='flash')
t=w('30','Inside'); S(t,Pic('dc4',z=(1.5,1.65),par=0,fx=.5,sh='A',op=.5),[head('Four loaded guns',190,W/2,500,w('30','four')-.05,ax=.5),lab('Stock dashcam still',1800,64,t-9,ax=1,s=26)])
t=w('30','And'); S(t,Pic('cllook',z=(1.02,1.16),par=.02,fy=.4),[])
t=s0('31'); S(t,Run(['cltt','clbig','cllook',None,'cllook','clrun'],z=1.5,ez=lambda u,d:-5200*(u/2)**1.5 if u<1.6 else -5200*.8**1.5-3000*(1-(1-min(1,(u-1.6)/.8))**2)),[(lambda F,q,t=t:blit(F,T(str(2006-int(3*clamp((q-t)/2.1)+.02)),420,CRM,'Dm',sh=.8),W/2,540))],lab=False,tr='flash')
t=w('31','Ohio'); tp=B_('pick'); a=cs('pick',tp+.05,2.0,0); TRK_=[(230,1189,555),(245,973,524),(255,809,485),(265,727,491),(272,671,458),(280,629,442),(290,700,470)]
S(t,Vid('osucrowd',[(0,0),(4,.70)],z=(1.,1.05)),[lab('National championship, January 3, 2003',LX,905,t+.15,s=40)])
ti=tp-.6; dO=54/29.97; tx_=tp-.05+(105/29.97+dO-a); c3=Vid('osint',[(0,a-.55-dO),(8,a-.55-dO+8)],fy=.60); S(ti,c3,[quote('pick','ABC broadcast')],tr='flash')   # the same broadcast, sharper; old clip and new clip are 54 frames apart
S(tx_,Vid('strip',[(0,105/29.97+dO-.05),(w('31','and',1)-tx_,7.72)],fy=.45,flow=True),[quote('pick','ABC broadcast')])
t=w('31','and',1); S(t,Pic('clrun',z=(1.10,1.24),fx=.6,fy=.35,sh='L',op=.5),[head('Freshman',150,LX,760,w('31','freshman')-.05),head('running back',110,LX+4,895,w('31','running')-.05)])
def track(c,ts,K,a,b):
    def f(F,q):
        if not a<=q<b: return
        fr=c.src(q-ts)*c.fr; x,y=[float(np.interp(fr,[k[0] for k in K],[k[i] for k in K])) for i in (1,2)]; X,Y=c.pt(x,y); wax(F,part_(_ell(X,Y,118,138),eio((q-a)/.3)),10)
    f.pen=a; return f
t=w('31','chases')-.05; c4=Vid('osrip',[(0,0),(w('31','rips')-t,.50),(w('31','hands')-t+.4,1.77)],fy=.60,flow=True); TRK_=[(0,773,478),(2,735,466),(4,698,462),(6,675,452),(9,643,450),(13,638,450),(15,628,450),(18,628,452),(22,628,440)]
S(t,c4,[track(c4,t-.05,TRK_,t+.05,w('31','rips')+.25)],tr='flash')
t=B_('play')-.2; a=cs('play',t+.05,20.6,0); S(t,Vid('cj',[(0,a),(4,a+4)],fy=.45),[quote('play','ABC broadcast')])
t=w('31','Then'); S(t,Vid('ostd',[(0,.95),(w('31','scores')-t,2.95),(4.9,5.75)],fy=.60,sh='L',op=.5),[lab('Double overtime',LX,700,w('31','double')-.05,s=46),head('Game over.',180,LX,830,w('31','wins')-.05)])
t=s0('32'); S(t,Vid('oswin',[(0,.12),(2.9,2.8)],fy=.40),[])
t=w('32','Ohio'); S(t,Pic('osustad',z=(2.0,2.12),fx=.5,fy=0,par=0,sh='B',op=.9),[shade(w('32','suspended')-.1,.45),head('Suspended',190,LX,780,w('32','suspended')-.05),lab('for the 2003 season',LX+6,900,w('32','season')-.1,s=46)])
t=w('32','The'); S(t,Tab(),[prt('clcut',860,580,440,t,-3,no='3',box_=(0,0,1,.64),fx=.5),lab('What the school said',1090,290,t+.1,s=42,col=INK2),head('Took thousands',104,1084,410,w('32','took')-.05,col=INK2,mw=740),head('Misled investigators',104,1084,550,w('32','misled')-.05,col=INK2,mw=740)])
t=w('32','Clarett'); S(t,Pic('clint1',z=(1.02,1.10),par=0,sh='L',op=.3),[head('He disputed it.',120,LX,850,w('32','disputed')-.05)])
t=s0('33'); S(t,Vid('cj',[(0,3.8),(2.7,4.5)],z=(1.04,1.1),fx=.6,fy=.4,sh='L'),[head('Clarett v. NFL',170,LX,800,w('33','sued')-.05)],tr='adv'); t=w('33','And')-.1; S(t,Tab(),[head('Clarett v. NFL',230,W/2,330,t+.1,col=INK2,ax=.5),pen('he won',190,W/2-20,600,w('33','won')-.1,ax=.5),strike(600,640,1330,560,w('33','back')-.2,th=22),lab('reversed on appeal',W/2,800,w('33','back')-.05,col=INK2,s=52,ax=.5)],tr='adv')
t=w('33','The'); S(t,Pic('soto',z=(1.0,1.12),fy=.35,par=.02,sh='L',op=.35),[lab('The judge who wrote it',LX,760,w('33','judge')-.05,s=40),head('Sonia Sotomayor',130,LX,860,w('33','Sonia')-.05,mw=650)])
t=w('33','That'); S(t,Tab(),[head('2003',330,540,440,t+.05,col=INK2,ax=.5),head('2004',330,1380,440,t+.25,col=INK2,ax=.5),strike(230,500,850,380,w('33','two')-.05,th=24),strike(1070,500,1690,380,w('33','seasons')-.1,th=24),lab('two seasons, no football',W/2,760,w('33','without')-.05,col=INK2,s=52,ax=.5)])
t=s0('34'); S(t,Pic('cltt',z=(1.15,1.28),fx=.55,par=0,sh='L',op=.5),[lab('2005 NFL draft, Denver',LX,560,w('34','Denver')-.05,s=42),head('Round 3',190,LX,690,w('34','third')-.05),head('pick 101',120,LX+4,850,w('34','round')-.05)],tr='adv')
t=w('34','He'); S(t,Pic('clbig',z=(1.5,1.62),fx=0.,fy=.2,gray=.8,par=0,sh='L',op=.7),[cnt(0,410000,w('34','410')-.45,.6,num('$'),190,LX,760,mw=900),lab('guaranteed',LX+6,890,w('34','guaranteed')-.1,s=50)]); t=w('34','He',1)-.1; S(t,Tab(),[lab('guaranteed',160,300,t-9,col=INK2,s=46),cnt(0,410000,t-9,.6,num('$'),170,150,430,col=INK2,mw=760),strike(130,470,840,400,w('34','turned')-.05,th=20),lab('if he played well',1070,300,w('34','if')-.05,col=INK2,s=46),cnt(0,7e6,w('34','seven')-.4,.6,num('$'),170,1060,430,col=INK2,mw=760),pen('he picked this one',100,1130,660,w('34','million')+.1)])
t=w('34','The'); S(t,Tab(),[prt('clcard',860,580,440,t,3,no='3',box_=(.22,.22,1,.8),gray=.5),head('Cut.',330,1100,400,w('34','cut')-.05,col=INK2),lab('before a single preseason game',1108,640,w('34','before')-.05,s=44,col=INK2)])
t=s0('35'); S(t,Seq(['dc4','dc3'],1.3,z=(1.1,1.2),par=0,fx=.46,fy=.5),[lab('Stock dashcam stills',1800,64,t+.1,ax=1,s=26)],tr='flash')
t=w('35','He'); S(t,Pic('clduo',z=(1.3,1.42),fx=.80,fy=.3,gray=1.,par=0,sh='L',op=.7),[head('Guilty.',200,LX,300,w('35','guilty')-.05),lab('Aggravated robbery',LX+4,450,w('35','aggravated')-.05,s=46),lab('Weapons charge',LX+4,520,w('35','weapons')-.05,s=46),head('About 3½ years'.replace('½','.5') if 0 else 'Three and a half years',96,LX,680,w('35','three')-.05,mw=650)])
t=s0('36'); S(t,Blk,[],lab=False)
t=w('36','He'); S(t,Pic('clgd',z=(1.24,1.32),fx=.25,fy=.3,sh='B',op=.35),[head('Out in 2010',130,LX,960,w('36','2010')-.05,mw=760)],tr='flash')
t=w('36','and'); S(t,Pic('clcbs2',z=(1.0,1.08),par=0,sh='L',op=.3),[lab('Youngstown, Ohio',LX,905,w('36','Youngstown')-.6,s=42),head('His own company',110,LX,800,w('36','company')-.1)])
t=w('36','And'); S(t,Vid('clwalk',[(0,1.55),(2.8,3.5)],z=(1.,1.06)),[head('September 2026',150,LX,830,w('36','September')-.05)],tr='adv')
t=w('36','before'); S(t,Pic('osu',z=(1.0,1.12),par=0),[])
t=w('36','they'); S(t,Pic('belltower',z=(1.02,1.16),par=0),[lab('The Victory Bell',LX,905,w('36','victory')-.05,s=44)])
t=w('36','They'); S(t,Vid('bell',[(0,.1),(9,8.2)],fy=.35,z=(1,1.05),sh='L',op=.5),[head('Maurice Clarett',170,LX,850,w('36','Maurice')-.05)],tr='flash')
def likesub(tl,ts,cx,cy,t0,t1=1e9,sc=1.,dk=0):   # two plain buttons, pressed on the words
    def btn(t,on,c,k):
        def mk():
            f=font(108,'Lk'); wd=int(f.getlength(t))+150; im=Image.new('RGBA',(wd+20,240),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((10,20,wd+10,220),100,fill=c+(255,)); d.text((wd/2+10,120),t,font=f,fill=(255,255,255,255) if on or c==GP else (28,27,25,255),anchor='mm'); return pm(im.resize((im.size[0]//2,120),Image.LANCZOS))
        return memo(('bt',t,on),mk)
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        o=clamp((t1-t)/.2); pr=lambda q:1-.12*math.exp(-((t-q)/.06)**2)+.05*math.exp(-((t-q-.18)/.09)**2); L=btn('Liked' if t>=tl else 'Like',t>=tl,(44,104,214) if t>=tl else (255,255,255),0); R=btn('Subscribed' if t>=ts else 'Subscribe',t>=ts,(88,86,82) if t>=ts else GP,1); g=btn('Subscribe',False,GP,1).shape[1]; l=btn('Liked',True,(44,104,214),0).shape[1]; X0=cx-(g+l+20)*sc/2
        blit(F,L,X0+l*sc/2,cy+50*(1-ease(u/.35)),sc*pr(tl),0,o*clamp(u/.15)); blit(F,R,X0+(l+20+g/2)*sc,cy+50*(1-ease((u-.08)/.35)),sc*pr(ts),0,o*clamp((u-.08)/.15))
    f.press=(tl,ts); return f
t=s0('37'); tb=w('37','But'); S(t,Strip(pos=POS(3),x_={**DONE(3),3:t+.1},note={**NG(3),3:('0 games',t+.5)},cam=((t-.1,2.9,.80),(w('37','And')-.2,2.0,.86),(w('37','subscribe')+1,1.6,.92)),cy=.42),[pen('15 games?',150,W/2-40 if 0 else 1250,800,w('37','15')-.05,tb-.1),likesub(w('37','like'),w('37','subscribe'),W/2,880,tb+.2)],lab=False,tr='adv')
# ================= 2 Marcus Dupree
KK[0]=2; S(e0('37')+.24,Title(2,'dupoint','Marcus','Dupree','Oklahoma, 1982','R',fx=.0,fy=.1,box_=(.26,0,1,.72),mw=640),lab=False)
t=s0('20'); S(t,Vid('hl',[(0,1.2),(4.9,6.0)],fy=.45),[lab('Philadelphia, Mississippi, 1981',LX,905,t+.2,s=40)],tr='flash',film=True)
t=w('20','He'); S(t,Vid('hl4',[(0,2.2),(5,7.0)],fy=.45,sh='L',op=.5),[cnt(0,87,w('20',"Herschel")-.1,.7,num(),330,LX,420),head('touchdowns',130,LX+6,640,w('20','touchdowns')-.05),lab("passing Herschel Walker's national record",LX+8,760,w('20','national')-.05,s=36)],film=True)
t=B_('soon')-.2; a=cs('soon',t+.05,0,0); S(t,Vid('dup',[(0,a),(BE('soon')-t+.3,a+BE('soon')-t+.3)],fy=.5),[quote('soon','Marcus Dupree, February 12, 1982',cy=890)])
t=w('20','Then'); S(t,Pic('dupn_',z=(1.0,1.06),par=0) if os.path.exists(D+'pp/dupn_.jpg') else Vid('dupn',[(0,.2),(3,1.6)],z=(1.04,1.10)),[])
t=w('20','and'); S(t,Pic('dusoon',z=(1.14,1.20),fx=.62,fy=.22,sh='R',op=.86),[cnt(0,905,w('20','set')-.1,.7,num(),300,1230,380),head('yards',130,1236,590,w('20','freshman')-.05),lab('Oklahoma freshman record',1238,710,w('20','rushing')-.05,s=40)])
t=s0('21'); S(t,Pic('ducard',z=(1.0,1.04),fy=.9,par=0),[],tr='flash')
t=w('21',"That's"); S(t,Tab(),[hops(t+.15,5,14),head('14 yards a carry',150,W/2,880,w('21','fourteen')-.05,col=INK2,ax=.5)],tr='adv')
t=s0('22'); S(t,Pic('dusi',z=(1.0,1.12),fy=.22),[])
t=B_('mis1')-.1; a=cs('mis1',t+.05,57.8,0); S(t,Vid('mis',[(0,a),(BE('mis1')-t+.04,a+BE('mis1')-t+.04),(BE('mis1')-t+.05,cs('mis2',BE('mis1')+.05,57.8)),(12,cs('mis2',BE('mis1')+.05,57.8)+12-(BE('mis1')-t+.05))]),[quote('mis1','A call three days after he signed (ESPN, 30 for 30)',cy=890),quote('mis2','A call three days after he signed (ESPN, 30 for 30)',cy=890)],lab=False)
t=w('22','During'); S(t,Pic('duswitz',z=(1.02,1.12),par=.02),[lab('With head coach Barry Switzer',LX,905,t+.3,s=40)],tr='adv')
t=w('22','he',1); S(t,Pic('dutv',z=(1.0,1.14),par=0,sh='B',op=.45),[head("Didn't come back.",150,LX,850,w('22',"didn't")-.05)])
t=w('22','He'); S(t,Pic('dupoint',z=(1.26,1.36),fx=.0,fy=.12,par=0,gray=.6,sh='L',op=.78),[head('Southern Miss',138,LX,730,w('22','Southern')-.05),lab('not allowed to play until 1985',LX+6,850,w('22','play')-.05,s=50)],tr='flash')
t=w('22','The',3) if 0 else w('22','NFL')-.18; DX=[head('Southern Miss',120,LX+40,250,t-9,col=INK2),pen('not until 1985',104,1090,250,t-9),head('The NFL',120,LX+40,450,w('22','NFL')-.05,col=INK2),pen('too young',104,1090,450,w('22','young')-.25),head('The USFL',120,LX+40,650,w('23','league')-.05,col=INK2),circ(470,650,390,105,w('23','usfl')-.05,th=13)]; S(t,Tab(),DX,tr='adv')
t=w('23','had'); S(t,Tab(),[prt('duusfl',1380,W/2,470,t,-1.5,ar=2.1,no='2')])
t=w('23','So'); S(t,Pic('canz',z=(1.0,1.03),fy=1.,par=0),[])
t=w('23','gave'); S(t,Pic('dubrk',z=(1.0,1.08),par=0,fx=.45),[])
t=w('23','deal')-.05; S(t,Pic('dujersey',z=(1.0,1.08),fx=.4,sh='B',op=.6),[lab('5 years, up to',LX+6,690,t+.1,s=46),cnt(0,6e6,w('23','six')-.4,.7,num('$'),210,LX,840,mw=1000)])
t=s0('24'); S(t,Pic('durun84',z=(1.0,1.10),par=.02),[lab('New Orleans Breakers, 1984',LX,905,t+.15,s=40)],tr='flash')
t=w('24','Then'); S(t,Pic('durun84',z=(1.5,1.7),fx=.55,par=0,dim_=(w('24','1985'),w('24','wrecked')-.05,.60)),[])
t=w('24','Most'); S(t,Tab(1),[head('$6,000,000',260,W/2,430,t+.02,ax=.5),strike(430,480,1500,390,w('24','never')-.02,th=24),lab('never guaranteed',W/2,670,w('24','guaranteed')-.1,s=54,ax=.5)])
t=s0('25'); S(t,Run([None]*6,z=1.5,ez=lambda u,d:900*u),[*[head(str(1985+i),330,W/2,540,t+.1+.5*i,t+.1+.5*(i+1) if i<4 else 1e9,ax=.5,dur=.2) for i in range(5)]],lab=False,tr='adv')
t=w('25','Then'); S(t,Pic('payton1',z=(1.02,1.12)),[head('Walter Payton',170,LX,840,w('25','Walter')-.05)],tr='flash')
t=w('25','He'); S(t,Pic('payton2',z=(1.12,1.02)),[])
t=w('25','got',1); S(t,Pic('duramcard',z=(1.0,1.08),fy=.5,par=0),[])
t=w('25','in',1); S(t,Pic('durams',z=(1.14,1.02),fx=.5,sh='L',op=.35),[head('1990',260,LX,760,w('25','1990')-.05,w('25','finally')-.1),lab('eight years later',LX+6,905,w('25','eight')-.05,w('25','finally')-.1,s=44),head('He made it.',190,LX,820,w('25','played')-.05)])
t=w('25','Over'); S(t,Pic('du22r',z=(1.02,1.12),sh='L',op=.5),[cnt(0,15,w('25','15')-.35,.5,num('',' games'),170,LX,660),cnt(0,251,w('25','251')-.3,.5,num('',' yards'),170,LX,830)])
t=w('25','It'); S(t,Strip(pos=POS(2),x_=DONE(2),note={**NG(2),2:('15 games',w('25','made')-.25)},ring_={2:w('25','only')-.1},cam=((t-.1,3.2,.72),(w('25',"he's")-.1,2.9,.76),(w('25','only')+.5,2,1.02)),cy=.43),[],lab=False,tr='adv')
t=s0('26'); S(t,Strip(pos=POS(2),x_=DONE(2),note={**NG(2),2:('15 games',-9)},ring_={2:-9},cam=((t-.1,2,1.02),(w('26','Number')-.3,2,1.04),(w('26','Number')+.4,1,1.04),(w('26','Number')+4,1,1.10)),cy=.43),[],lab=False)
# ================= 1 Ernie Davis
KK[0]=1; S(e0('26')+.34,Title(1,'dahcolor','Ernie','Davis','Syracuse, 1959 to 1961','R',gray=1.,fx=.0,fy=.2),lab=False)
t=s0('10'); S(t,Pic('dasit',z=(1.0,1.08),gray=1,fy=.14,par=.02),[],tr='fade')
t=w('10','Ernie'); S(t,Pic('dahelm',z=(1.02,1.14),gray=1),[],tr='x')
t=s0('11'); S(t,Pic('das1',z=(1.04,1.12),gray=1,par=0),[lab('Syracuse game film',LX,905,t+.2,s=38)],tr='x',film=True)
t=w('11','most'); S(t,Pic('jb',z=(1.02,1.10),gray=1,fy=.3),[lab('Jim Brown',LX,905,w('11','Jim')-.05,s=42)],tr='x')
t=w('11','In'); S(t,Pic('dasmile',z=(1.14,1.22),gray=1,fx=0.,fy=.3,par=.02,sh='L',op=.55),[lab('1961',LX,250,w('11','1961')-.05,s=48),head('The first',100,LX,370,w('11','first')-.05),head('Black player',100,LX,485,w('11','Black')-.05),head('to win',100,LX,600,w('11','win')-.05),head('the Heisman',100,LX,715,w('11','Heisman')-.1)],tr='x')
t=w('11','Then'); S(t,Pic('dashake',z=(1.02,1.12),gray=1,par=0),[head('First overall',140,LX,850,w('11','first',1)-.05,w('11','and')-.05)],tr='x')
t=w('11','and'); S(t,Pic('dasign2',z=(1.0,1.08),gray=1,fy=.42,par=.02,sh='L',op=.3),[head('Cleveland',170,LX,900,w('11','Cleveland')-.05)],tr='x')
t=w('11','That'); S(t,Pic('dabrown',z=(1.02,1.12),gray=1,sh='B',op=.75),[lab('Jim Brown and Ernie Davis',LX,905,w('11','Jim',1)-.05,s=42)],tr='x')
t=s0('12'); S(t,Pic('dasign',z=(1.0,1.08),gray=1,fy=.3),[cnt(0,80000,w('12','80')-.4,.7,num('$'),190,LX,200,col=INK2),lab('over three years',LX+6,330,w('12','three')-.05,s=46,col=INK2)],tr='x')
t=s0('13'); S(t,Pic('dastiff',z=(1.0,1.10),gray=1),[lab('July 1962',LX,905,w('13','July')-.05,s=42)],tr='x')
t=w('13','he',1); S(t,Pic('dastiff',z=(1.55,1.75),fx=.36,fy=.12,gray=1,par=0,dim_=(w('13','hospital')-.3,w('13','It')-.05,.9)),[],tr='x')
t=w('13','It'); S(t,Blk,[head('Leukemia.',150,W/2,500,w('13','leukemia')-.05,ax=.5)],lab=False)
t=s0('14'); S(t,Pic('clestad',z=(1.14,1.28),gray=1,par=0,fx=.6,sh='L',op=.5),[lab('Cleveland, August 18, 1962',LX,680,t+.2,s=42),head('More than 70,000',120,LX,800,w('14','70')-.1)],tr='fade')
def glow(t0,x=960,y=470):   # the house lights drop, one light comes up on him
    yy,xx_=np.mgrid[0:H,0:W].astype(np.float32); q=np.clip(1-np.hypot((xx_-x)/820,(yy-y)/640),0,1); g=.10+.95*sm(q); G=np.repeat((g.clip(0,1)*255).astype(np.uint8)[...,None],3,2)
    def f(F,t):
        u=t-t0
        if u<0: cv2.convertScaleAbs(F,F,1-.86*clamp((u+1.2)/.8)); return
        a=1. if u>.35 else .35+.65*abs(math.sin(u*38)); cv2.multiply(F,G,F,a/255.)
    f.on=t0; return f
t=w('14','They'); S(t,Pic('dastiff',z=(1.0,1.04),gray=1,par=.02) if 0 else Pic('clestad',z=(1.14,1.19),gray=1,par=0),[glow(w('14','spotlight')-.05,960,560)],lab=False)
t=w('14','Ernie')-.05; S(t,Pic('da45',z=(1.0,1.10),gray=1,fx=.72,fy=.25,par=0) if 0 else Pic('dahelm',z=(1.14,1.02),gray=1,fx=.5),[glow(t-9,900,430)],lab=False)
t=w('14','He'); S(t,Pic('clestad',z=(1.28,1.14),gray=1,par=0,fx=.6),[],tr='x')
t=w('14','It'); S(t,Pic('dahelm',z=(1.02,1.12),gray=1,sh='L',op=.35),[head('The only time.',150,LX,850,w('14','only')-.05)],tr='x')
t=s0('15'); S(t,Pic('dahei',z=(1.0,1.06),gray=1,fy=.40,par=0),[lab('The Saturday Evening Post, March 1963',LX,905,w('15','Saturday')-.05,s=40)],tr='x')
t=w('15','The',1); S(t,Pic('dasit',z=(1.08,1.16),gray=1,fy=.12,par=0,sh='A',op=.62),[head("“I'm Not Unlucky.”",210,W/2,500,w('15',"I'm")-.05,ax=.5),lab('Ernie Davis',W/2,690,w('15','unlucky')+.4,s=44,ax=.5)],lab=False)
t=s0('16'); S(t,Pic('darun',z=(1.0,1.08),gray=1,sh='B',op=.8),[lab('1939 to 1963',LX,905,w('16','months')-.05,w('16','The')-.1,s=44)],tr='fade')
t=w('16','The'); S(t,Pic('dastatue',z=(1.02,1.10),gray=1,par=.02) if 0 else Pic('da45',z=(1.9,1.6),gray=1,fx=.5,fy=.80,par=0),[],tr='x')
t=w('16','He',1); S(t,Pic('dastatue',z=(1.24,1.32),gray=.35,par=0,fx=.75,fy=.3,sh='B',op=.8),[lab('Ernie Davis statue, Syracuse, New York',LX,905,t+.3,s=36)],tr='x')
# ================= the end
KK[0]=0; t=s0('E0'); S(t,Pic('prnow',z=(1.0,1.08),fy=.28),[],tr='fade',lab=False)
t=w('E0','A',1); S(t,Pic('lapoem',z=(1.0,1.08),fy=.28),[],lab=False)
t=w('E0','A',2); S(t,Vid('bell',[(0,2.0),(5,6.6)],fy=.35,z=(1.04,1.08)),[],lab=False)
t=w('E0','They'); S(t,Pic('clfam',z=(1.0,1.10),par=0),[],lab=False,tr='x')
t=w('E0','and'); S(t,Pic('penow',z=(1.0,1.08),par=.02),[lab('Ryan Perrilloux today',LX,905,t+.15,s=38)],lab=False,tr='x')
t=s0('E1'); tp=w('E1',"I'd"); tm=w('E1','Marcus'); t2=w('E1','And')
S(t,Sheet7(pos=POS(1),blank=(),name={k:w('E1','one')-.1+.12*i for i,k in enumerate(ORD)},ring_={2:tm-.1} ,cy=470),[head('Who are you picking?',92,W/2,960,w('E1','who')-.1,tp-.1,col=INK2,ax=.5)],lab=False,tr='adv')
t=w('E1','take')-.3; S(t,Pic('dupoint',z=(1.0,1.14),fy=.1,par=.02,sh='B',op=.7),[head('Marcus Dupree',190,W/2,880,w('E1','Marcus')-.05,ax=.5)],lab=False,tr='flash')
t=w('E1','Tell')-.12; S(t,Sheet7(pos=POS(1),blank=(),name={k:-9 for k in ORD},ring_={2:t+.1},cy=470),[head("Tell me why I'm wrong.",92,W/2,960,w('E1','Tell')-.05,t2-.1,col=INK2,ax=.5),likesub(w('E1','like'),w('E1','subscribe'),W/2,965,t2)],lab=False)
t=e0('E1')+.9; TOT=e0('E1')+9.5; S(t,Run(['dyclose','prrun','petenn','larun','clbig','dupoint','dastiff'],z=1.25,ez=lambda u,d:320*u),[],lab=False,tr='x')
def endshots():
    SH.sort(key=lambda x:x['t'])
    for i,x in enumerate(SH): x['d']=(SH[i+1]['t'] if i+1<len(SH) else TOT)-x['t']
    return [(i,round(x['t'],2),round(x['d'],2)) for i,x in enumerate(SH) if x['d']<.45],[(i,round(x['t'],1),round(x['d'],1)) for i,x in enumerate(SH) if x['d']>6.5]
if __name__=='__main__': a,b=endshots(); print(len(SH),'shots',round(TOT,1)); print('short',a); print('long',b); print({k:round(v,2) for k,v in CT.items()})
