# plan.py: every shot, tied to the spoken words
from G import *
WD=json.load(open(D+'words.json')); PA={}
for q in WD: PA.setdefault(q[3]+str(q[4]),[]).append(q)
nz=lambda x:x.lower().strip('.,?!"“”').replace('’',"'")
def hit(p,x,n=0):   # a capital letter asks for the word at the start of a sentence (or a name)
    L=[q for q in PA[p] if (nz(q[0])==x.lower() if x[0]==x[0].lower() else q[0].strip('.,?!"“”').replace('’',"'")==x)]
    if len(L)<=n: raise SystemExit(f'word not found: {p} {x} {n}')
    return L[n]
w=lambda p,x,n=0:hit(p,x,n)[1]
we=lambda p,x,n=0:hit(p,x,n)[2]
s0=lambda p:PA[p][0][1]
e0=lambda p:PA[p][-1][2]
SH=[]; KK=[0]
def S(t,bg,els=(),k=None,tr='cut',cap=True,lab=True): SH.append(dict(t=float(t)-.05 if t>0 else 0.,bg=bg,els=[e for e in els if e],k=KK[0] if k is None else k,tr=tr,cap=cap,lab=lab))
def Ph(n,at='F',**a): return Photo(n,at,k=KK[0],**a)
def C_(n,m,**a): return Clip(n,m,**a)
LTX=130
ld={}   # what the lineup looks like as players finish
def games(k,t): return ('15 GAMES' if k==2 else '0 GAMES',t)
def LU(upto,t0,nxt=None,tn=None,**a):   # finished players dark, the next one lights up at tn
    dn={k:(-9 if k>upto else t0+.15) for k in ORD if k>=upto}; gm={k:games(k,-9 if k>upto else t0+.45) for k in ORD if k>=upto}; return Lineup(done=dn,games=gm,on={nxt:tn} if nxt else {},**a)
num=lambda a,b='':(lambda v:f'{a}{v:,.0f}{b}')
# ================= opening
KK[0]=0
S(0,Ph('field4',dark=.0) if 0 else Room(0),[spr(cutspr('heisman',1000,(236,170,60),fb=.0),1330,560,-1,z=(1.0,1.10),d=3.2),label('ONE OF THEM',LTX,330,.05,0,40),words('WON THE',170,LTX,455,.55),words('HEISMAN',230,LTX,650,w('O0','Heisman')-.05,ACC[0])],lab=False)
t=w('O0','One',1); S(t,Clip('osucrowd',[(0,0),(4.2,.92)],full=True,bright=.30,gray=.5),[spr(cutspr('clcut',860,(255,90,84),box_=(.02,0,.98,.68),mode='sil',fb=.2),1330,1090,t-1,z=(1.02,1.09),ay=1),label('ANOTHER ONE',LTX,330,t+.05,3,40),words('TITLE-WINNING',150,LTX,450,w('O0','winning')-.05,mw=760),words('TOUCHDOWN',206,LTX,625,w('O0','touchdown')-.05,ACC[3],mw=760),stamp('AS A FRESHMAN',500,810,w('O0','freshman')-.12,76,WHT,-3)],k=3,lab=False,tr='zoom')
t=w('O0','One',2); S(t,Room(2),[spr(contract('??????????','5 YEARS',0,who='??????????'),1400,500,t-.1,dy=140,rot=4,z=(.92,.96),d=6),sign(1160,772,t+.9,s=.92),label('ANOTHER ONE',LTX,330,t+.05,2,40),words('SIGNED FOR UP TO',96,LTX,430,w('O0','worth')-.05),count(0,6e6,w('O0','six')-.35,.8,num('$'),220,GLD,LTX,610,mw=800),stamp('NOT ELIGIBLE',1390,560,w('O0','let')-.05,120,RED,-10),words('NFL SAID NO',96,LTX,790,w('O0','him')-.1,RED)],k=2,lab=False,tr='zoom')
t=s0('O1'); S(t,Lineup(rim=1.,z=(1.12,1.0)),[],lab=False,tr='flash')
t=w('O1','Put'); S(t,Lineup(z=(1.,1.03)),[shade(t,.55),label('NFL GAMES, ALL SEVEN COMBINED',960-330,250,t+.5,0,40),count(0,15,w('O1','15')-.35,.5,num(''),470,ACC[0],960,520,ax=.5)],lab=False)
t=w('O1','And'); te=e0('O1'); sw=lambda q:2.6+2.7*math.sin((q-t)*2.05-1.2)+.7*math.sin((q-t)*4.7)
S(t,Lineup(sweep=sw,z=(1.,1.03)),[words('ALL 15 BELONG TO ONE GUY',88,960,100,w('O1','15',1)-.05,WHT,ax=.5)],lab=False,tr='flash')
# ================= 7 Dyer
KK[0]=7; S(te+.32,Title(7,'dyclose',980,1440),k=7,tr='whip',lab=False,cap=False)
t=s0('70'); FS=lambda n,m,**a:C_(n+'2',m,full=True,z=(1,1.0),**a); at_=lambda x,y,mid:(x*1920/1171,y*1920/1171-(1080*mid*1920/1171-540)); tx=w('70','tied')   # FS: full-screen clips made by wide.py; at_: old clip pixel -> screen
a7=FS('aub',[(0,.27),(2.6,.95),(5.4,2.15),(7.2,2.62),(10,3.35)],flow=True)
def dyring(c,ts,a):   # the circle stays on Dyer while the camera moves
    def f(F,q):
        fr=c.src(q-ts)*c.fr; x,y=[float(np.interp(fr,[60,70,80,90,100],k)) for k in ([374,405,439,462,481],[395,412,439,510,575])]; ring(*at_(x,y,.39),150,118,a,th=9)(F,q)
    return f
S(t,a7,[corner(t),label('BCS NATIONAL CHAMPIONSHIP',80,655,t+.35,7,34),words('19 - 19',190,80,775,tx-.05,WHT),words('2 MINUTES LEFT',84,80,908,w('70','two')-.05,ACC[7]),dyring(a7,t,w('70','tackled')-.1)],tr='flash')
KN={20:(300,705),24:(290,715),28:(300,715),32:(335,712),36:(355,722),40:(395,730),44:(425,740),48:(470,752),52:(530,790)}   # his near knee, clip pixels
def kneering(c,ts,a):   # the circle stays on the knee
    def f(F,q):
        fr=c.src(q-ts)*c.fr; x,y=[float(np.interp(fr,list(KN),[v[i] for v in KN.values()])) for i in (0,1)]; ring(*at_(x,y,.62),120,88,a,ACC[7],11)(F,q)
    return f
t=s0('71'); kx,ky=at_(410,718,.62)
ck=FS('aubrep',[(0,.62),(.52,.97),(1.44,1.27),(2.3,1.50),(3.6,1.70)],flow=True); ring(-900,-900,1,1,w('71','knee')+.05); S(t,ck,[words('HIS KNEE',180,1185,235,w('71','knee')-.05),kneering(ck,t,w('71','knee')+.05),words('NEVER TOUCHED',122,1185,405,w('71','never')-.05,ACC[7])],tr='zoom')
t=w('71','So'); S(t,FS('aubrun',[(0,.35),(4,4.35)]),[corner(t),label('STILL RUNNING',80,620,w('71','keeps')-.05,7,40),count(0,37,w('71','37')-.4,.9,num(''),300,ACC[7],80,775),words('YARDS',120,392,820,w('71','yards'))])
def tvclock(F,t_,a=w('71','A')): u=1.3+(t_-a)*1.25; blit(F,T('0:02' if u<2.57 else '0:01' if u<3.34 else '0:00',260,WHT if u<3.34 else ACC[7],'An'),80-pads(260),770,1,0,clamp((t_-a-.15)/.12),0,.5)   # ticks when the TV clock ticks
t=w('71','A'); S(t,FS('aubkick',[(0,1.3),(2.76,4.75)]),[corner(t),tvclock,label('ON THE CLOCK',80,915,t+.3,7,40)])
t=w('71','as'); S(t,FS('aubwin',[(0,.2),(2,2.0)]),[scrimL(t,900,.6),words('AUBURN 22',150,80,300,t,ACC[7]),words('OREGON 19',150,80,455,t+.2,(205,203,198))],tr='flash')
t=s0('72'); S(t,Ph('dyjumbo',z=(1.0,1.08),par=0,fx=.4),[scrimL(t,1150,.90,right=True),count(0,143,w('72','143')-.45,.7,num(''),420,ACC[7],1170,440),words('RUSHING YARDS',110,1170,700,w('72','yards')-.05)])
t=w('72','was'); S(t,Room(7),[spr(cutspr('dyclose',1000,ACC[7]),1430,1090,t,dx=160,z=(1,1.05),ay=1),label('NATIONAL CHAMPIONSHIP GAME',LTX,330,t+.1,7,38),words('OFFENSIVE PLAYER',140,LTX,450,w('72','offensive')-.1),words('OF THE GAME',190,LTX,620,w('72','game')-.35,ACC[7])],tr='whip')
t=w('72','That'); S(t,Ph('dybo',z=(1.02,1.12)),[scrimL(t,950,.75),label("AUBURN'S FRESHMAN RUSHING RECORD",LTX,560,w('72','broke')-.05,7,36),words("BO JACKSON",130,LTX,680,w('72','bo')-.05,(200,198,194),t1=99999),lambda F,q:line(F,(LTX,680),(LTX+(tw('BO JACKSON',130))*ease((q-w('72','record'))/.25),680),RED,12) if q>=w('72','record') else None,words('MICHAEL DYER',150,LTX,830,w('72','record')+.1,ACC[7])])
m7=Map(7,(650,372),5.2,('Alabama','Arkansas','Kentucky')); A,J_,Lo=[m7.pt(*PLACE[x]) for x in ('auburn','jonesboro','louisville')]
t=s0('73'); S(t,m7,[pin(A,t+.2,'AUBURN',7),stamp('SUSPENDED',A[0]-10,A[1]-150,w('73','suspended')-.05,84),path([A,((A[0]+J_[0])/2-60,300),J_],w('73','transferred')-.1,.8,ACC[7]),pin(J_,w('73','Arkansas')-.1,'ARKANSAS STATE',7,1,None)],tr='zoom')
t=w('73','That'); S(t,Road(stop=w('73','pulled')),[typed('MARCH 2012',72,LTX,190,t+.1),label('TRAFFIC STOP',LTX,290,w('73','pulled'),7,36)],tr='flash')
t=w('73','Dyer'); S(t,Room(7),[spr(report([], 'dy','INCIDENT REPORT',980,740),960,470,t-.1,dy=90,rot=-1.5),*[typed(x,54,560,340+100*i,t+.05+.3*i,(40,38,36),60,cur=False) for i,x in enumerate(('Marijuana reported','Gun reported'))],stamp('NOT CHARGED',1210,440,w('73','charged')-.08,84,(36,140,76),5),stamp('DISMISSED ANYWAY',960,665,w('73','dismissed')-.05,100,RED,-7)])
t=w('73','He'); S(t,Ph('dyback',z=(1.14,1.2),dark=.8,fy=.3),[scrimL(t,1000,.8),count(9,0,t+.2,.5,num(''),420,ACC[7],LTX,480),words('GAMES FOR ARKANSAS STATE',84,LTX,720,t+.5)])
t=s0('74'); S(t,Ph('dylou1','R',x0=560),[label('LAST COLLEGE STOP',LTX,340,t+.3,7,38),words('LOUISVILLE',190,LTX,460,w('74','Louisville')-.3,mw=720),stamp('UNDRAFTED',430,680,w('74','undrafted')-.08,118)])
t=w('74','The'); S(t,Ph('dyface','R',x0=700,dark=.9),[words('RAIDERS',200,LTX,330,w('74','Raiders')-.05,(210,214,220)),label('SIGNED  /  MAY 2015',LTX,480,w('74','signed')-.05,7,46),label('CUT  /  SEPTEMBER 5, 2015',LTX,570,w('74','cut')-.05,3,46),stamp('CUT',390,740,w('74','cut'),150,RED,-6)],tr='whip')
t=w('74','The',1); S(t,Ph('dyhang',z=(1.22,1.36),fx=.36),[scrimL(t,1000,.78),words("WOULDN'T GO DOWN",104,LTX,300,w('74',"wouldn't")-.05,t1=w('74','never')-.1),count(5,0,w('74','single')-.1,.4,num(''),430,ACC[7],LTX,480),words('NFL CARRIES',150,LTX,740,w('74','carry')-.05)])
t=s0('75'); tn=w('75','next'); S(t,LU(7,t,6,tn,z=(1,1.03)),[words('1 1/2 YEARS',110,960,105,w('75','year')-.3,(180,178,174),ax=.5,t1=tn-.05),words('3 WEEKS',120,960,105,w('75','three')-.05,ACC[6],ax=.5)],tr='zoom',lab=False)
# ================= 6 Prothro
KK[0]=6; S(e0('75')+.32,Title(6,'prcut',930,1400),tr='whip',lab=False,cap=False)
t=s0('60'); S(t,Room(6),[calflip([('SEPTEMBER',10,2005)],960,470,[t],6,600)],tr='flash')
t=w('60','Alabama'); S(t,C_('catch',[(0,0),(3.5,2.55),(5.2,3.9),(6.4,4.75),(7.6,5.35)],full=True,z=(1,1.0),fy=[(0,.52),(3.5,.52),(6.4,.60)]),[corner(t,t1=w('60','deep')),words('4TH & 12',200,80,775,w('60','fourth')-.05,mw=620,t1=w('60','deep')),label('RIGHT BEFORE HALFTIME',80,905,w('60','right')-.05,6,34,t1=w('60','deep'))],tr='zoom')
t=w('60','So'); S(t,Ph('prcatch',z=(1.05,1.22),par=.02,fx=.5),[words('BEHIND THE DEFENDER',100,960,130,w('60','around')-.05,ax=.5)],tr='flash')
t=w('60','Then'); S(t,C_('catch',[(0,5.4),(1.8,6.75),(3,8.0)],full=True,z=(1.02,1.12),fx=.6,fy=.62),[])
t=w('60','People'); S(t,Ph('prcel',z=(1.02,1.12)),[shade(t+.6,.45),words('THE CATCH',300,960,470,w('60','Catch')-.25,WHT,ax=.5)])
t=s0('61'); S(t,Room(6),[calflip([('SEPTEMBER',10,2005),('SEPTEMBER',17,2005),('SEPTEMBER',24,2005),('OCTOBER',1,2005)],700,470,[t-1,t+.12,t+.42,t+.72],6,560),words('3 WEEKS',170,1070,420,w('61','weeks')-.1,ACC[6]),words('LATER',170,1070,600,w('61','later')-.05)],tr='whip')
t=w('61','Florida')-.0; S(t,Ph('bryant2',z=(1.0,1.1),par=0,dark=.8),[scrimL(t,1200,.8),label('OCTOBER 1, 2005',LTX,740,t+.1,6,40),words('FLORIDA AT ALABAMA',120,LTX,850,t+.15)])
t=w('61','On'); S(t,Ph('croyle','R',x0=640,fx=.86,fy=.45),[words('FIRST PLAY',190,LTX,440,t+.15),label('ALABAMA ON OFFENSE',LTX,600,t+.35,6,40)])
t=w('61','Prothro'); S(t,Ph('prtd2',z=(1.02,1.14)),[scrimL(t,1000,.75),count(0,87,w('61','87')-.5,.9,num(''),420,ACC[6],LTX,470),words('YARD TOUCHDOWN',118,LTX,730,w('61','yards')-.05)],tr='zoom')
t=w('61','By'); S(t,Ph('prrun','R'),[label('BY THE 4TH QUARTER',LTX,270,w('61','fourth')-.05,6,40),count(0,134,w('61','134')-.4,.6,num(''),290,ACC[6],LTX,440),words('YARDS',110,LTX+tw('134',290)+34,490,w('61','yards',1)-.05),words('2 TOUCHDOWNS',130,LTX,680,w('61','touchdowns')-.25)])
t=w('61','and',1); S(t,Room(6),[scoreboard('ALABAMA',31,'FLORIDA',3,ACC[6],(110,150,240),t-.1,q='4TH')])
t=s0('62'); S(t,Ph('prsb',fx=.45,fy=.98,z=(1.42,1.5),par=0,dark=.75),[words('GAME OVER',220,960,450,w('62','over')-.1,ax=.5,t1=w('62','But')-.05)])
t=w('62','But'); S(t,Ph('prrun',z=(1.0,1.25),fx=.6,dark=.75),[label('STILL IN THE GAME',LTX,740,t+.3,6,40),words('4TH DOWN. DEEP BALL.',120,LTX,850,w('62','throw')-.05)],tr='whip')
t=w('62','He'); S(t,Ph('bryant',z=(1.05,1.25),par=0,dark=.62),[shade(w('62','breaks')-.1,.80,dur=.18)])
t=s0('63') if 0 else w('62',"I'm"); S(t,Black,[],lab=False)
t=s0('63'); S(t,Ph('bed','R',x0=700,fx=.66,z=(1.02,1.16),par=0,dark=.75,sat=.45),[scrimL(t,10,.1),count(0,25,w('63','25')-.7,1.,num(''),380,WHT,LTX,430),words('DAYS IN THE HOSPITAL',90,LTX,660,w('63','days')-.05),label('ABOUT',LTX,210,w('63','about')-.05,6,40),words('10+ SURGERIES',130,LTX,820,w('63','ten')-.05,ACC[6])],tr='flash')
t=w('63','The',1); S(t,Ph('prcatch','R',x0=600),[label('ESPY AWARD  /  2006',LTX,320,w('63','Catch')-.05,6,40),words('BEST PLAY',210,LTX,450,w('63','best')-.1,GLD,mw=760),words('IN ALL OF SPORTS',110,LTX,640,w('63','all')-.05)],tr='whip')
t=w('63','He',1); S(t,Ph('bryant',z=(1.3,1.08),par=0,dark=.55),[count(9,0,t+.15,.5,num(''),360,ACC[6],960,420,ax=.5),words('MORE DOWNS',120,960,680,t+.4,ax=.5)])
t=s0('64'); S(t,Ph('prnow','R',x0=560),[label('AS OF LATE 2025',LTX,300,t+.1,6,40),words('MARRIED',150,LTX,430,w('64','married')-.05),words('3 KIDS',150,LTX,600,w('64','three')-.05,ACC[6])],tr='flash')
t=w('64','and'); S(t,Ph('jasper',fx=.45,fy=.46,z=(1.52,1.58)),[scrimL(t,1000,.7),words('COACHING',150,LTX,650,w('64','coaching')-.05),words('RECEIVERS',150,LTX,820,w('64','receivers')-.05,ACC[6])])
t=w('64','But'); S(t,Room(6),[scoreboard('ALABAMA',31,'FLORIDA',3,ACC[6],(110,150,240),t-.2,cy=330),words('UP 28 POINTS',210,960,740,w('64','28')-.15,ACC[6],ax=.5)])
t=w('64','Why'); S(t,Ph('prrun',z=(1.15,1.35),fx=.72,fy=.3,dark=.7),[words('WHY?',400,LTX,480,t,WHT)],tr='zoom')
t=s0('65'); tn=w('65','next'); S(t,LU(6,t,5,tn,focus=(5,tn+.5,1.22)),[],tr='zoom',lab=False)
# ================= 5 Perrilloux
KK[0]=5; S(e0('65')+.32,Title(5,'petenn',980,1430,box_=(.08,0,.70,1)),tr='whip',lab=False,cap=False)
t=s0('50'); S(t,Room(5),[slots(t,[(1,w('50','one')-.05),(3,None),(0,None)],5)],tr='flash')
t=s0('51'); S(t,Ph('pethrow','R'),[label('CLASS OF 2005',LTX,270,t+.2,5,40),words('NO. 1',330,LTX,460,w('51','top')-.05,ACC[5]),words('QB RECRUIT',140,LTX,690,w('51','quarterback')-.05),label('IN THE COUNTRY',LTX,810,w('51','country')-.1,5,40)])
def switch(t0,ts):   # commitment cards: Texas face up, then LSU
    def f(F,q):
        u=q-t0
        if u<0: return
        v=(q-ts)/.36; e=back(u/.35); sx=abs(math.cos(clamp(v)*math.pi)); lsu=v>=.5; A=memo(('sw',lsu),lambda:mkcard('LSU' if lsu else 'TEXAS',(92,40,150) if lsu else (196,92,24),'SIGNED' if lsu else 'COMMITTED')); a=cv2.resize(A,(max(2,int(A.shape[1]*max(.03,sx))),A.shape[0])); blit(F,a,960,450,.7+.3*e,0,clamp(u/.12))
    return f
def mkcard(a,c,b):
    im=Image.new('RGBA',(1120,660),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,1100,640),40,fill=c+(255,),outline=(250,246,236,255),width=10); d.text((560,280),a,font=font(330,'An'),fill=(252,248,240,255),anchor='mm'); d.text((560,545),b,font=font(84,'B8'),fill=(252,248,240,255),anchor='mm'); return pm(im)
t=w('51','He'); S(t,Room(5),[switch(t,w('51','switched')),label('SIGNING DAY 2005',760,850,w('51','signing')-.05,5,44)],tr='whip')
t=w('51','Texas',1); tm=w('51','That'); S(t,Ph('mccoy','R',x0=500,dark=.16,gray=1,z=(1.14,1.18),fy=.62),[label("TEXAS' OTHER QB",LTX,350,t+.2,5,40),words('JUST IN CASE',170,LTX,480,w('51','just')-.05,mw=800)])
S(tm,Ph('mccoy','R',x0=500,z=(1.18,1.24),fy=.62),[label("TEXAS' OTHER QB",LTX,350,-1,5,40),words('COLT',210,LTX,480,w('51','Colt')-.05),words('McCOY',250,LTX,690,w('51','McCoy')-.05,(232,120,40))],tr='flash')
t=s0('52'); S(t,Ph('flynn',z=(1.02,1.12)),[scrimL(t,900,.6),label('2007 SEC CHAMPIONSHIP WEEK',LTX,740,t+.2,5,40),words('LSU STARTER HURT',130,LTX,850,w('52','hurt')-.1,RED)])
t=w('52','Perrilloux'); S(t,Ph('petenn','L',x0=1250),[label('SEC CHAMPIONSHIP GAME',1290,250,t+.15,5,38),words('LSU 21',170,1290,370,w('52','won')-.05,ACC[5]),words('TENN 14',170,1290,540,w('52','won')+.1,(190,188,184)),stamp('GAME MVP',1570,760,w('52','MVP')-.1,110,GLD,-6)],tr='zoom')
t=w('52','A'); S(t,Ph('trophy',z=(1.02,1.14)),[scrimL(t,1000,.75),label('JANUARY 2008',LTX,650,t+.15,5,40),words('NATIONAL CHAMPIONS',130,LTX,780,w('52','national')-.05,GLD)])
t=w('52','The'); S(t,Room(5),[spr(cutspr('pethrow',880,ACC[5]),500,1090,t-.1,dx=-120,z=(1,1.05),ay=1),depth(t,w('52','senior')+.1,w('52','projected'),5),words('RIGHT THERE',150,1330,830,w('52','right',1)-.05,ACC[5],ax=.5)])
t=s0('53'); S(t,Room(5),[slots(t-2,[(1,-9),(3,w('53','three')-.05),(0,None)],5)],tr='flash')
t=w('53',"That's"); q=w('53','suspended'); S(t,Ph('pethrow',z=(1.04,1.14),dark=.42,gray=.8),[stamp('SUSPENDED',560,300,t+.35,130,RED,-7),stamp('SUSPENDED',1330,440,(t+.35+q)/2,130,RED,5),stamp('SUSPENDED',800,680,q-.02,150,RED,-4)])
t=w('53','In'); S(t,Room(5),[calflip([('MAY',2,2008)],560,470,[t],5,560),label('4 MONTHS AFTER THE TITLE',960,360,w('53','four')-.05,5,40),stamp('DISMISSED',1330,540,w('53','dismissed')-.06,140,RED,-6)])
t=s0('54'); S(t,Ph('pejsu',z=(1.02,1.12)),[scrimL(t,1000,.75),label('ONE LEVEL DOWN',LTX,640,w('54','level')-.1,5,40),words('JACKSONVILLE STATE',130,LTX,770,w('54','Jacksonville')-.05)],tr='whip')
t=w('54','and'); S(t,Ph('pejsu2','R'),[label('IN HIS CONFERENCE',LTX,330,w('54','conference')-.35,5,40),words('BEST OFFENSIVE',130,LTX,450,w('54','best')-.05),words('PLAYER',220,LTX,630,w('54','player')-.05,ACC[5])])
t=w('54','Nobody'); S(t,Ph('pepost','R',dark=.85),[stamp('UNDRAFTED',480,460,w('54','drafted')-.05,150)])
t=w('54','The'); tt=w('54','almost'); S(t,Ph('peeli','R',x0=600,z=(1.02,1.12)),[words('GIANTS',190,LTX,260,w('54','Giants')-.05,(96,140,240)),label('PRACTICE WITH ELI MANNING, 2011-12',LTX,390,w('54','shot'),5,34) if 0 else label('2011 - 2012',LTX,390,w('54','2011')-.05,5,44)]+[stamp(('CUT','SIGNED')[i%2],300+330*(i%2)+20*i,560+85*i,x,96,RED if i%2==0 else (60,170,100),(-7,5)[i%2]) for i,x in enumerate((w('54','cutting')-.35,w('54','cutting')+.05,w('54','bringing')-.35,w('54','bringing')+.05))])
t=s0('55'); S(t,Room(5),[slots(t-2,[(1,-9),(3,-9),(0,w('55','Zero')-.05)],5),label('LAST NUMBER',860,150,w('55','last')-.05,5,44),label('NFL GAMES',870,770,w('55','games')-.05,5,48)],tr='flash')
t=s0('56'); tn=w('56','next'); S(t,LU(5,t,4,tn,focus=(4,tn+.6,1.22)),[],tr='zoom',lab=False)
# ================= 4 Lattimore
KK[0]=4; S(e0('56')+.32,Title(4,'larun',990,1430),tr='whip',lab=False,cap=False)
t=s0('40'); S(t,Ph('field2',z=(1.0,1.10),par=.02),[],tr='flash')
t=w('41',"That's"); S(t,Ph('field3',z=(1.12,1.0),par=.02),[scrimL(t,1000,.65),label('OCTOBER 27, 2012',LTX,700,w('41','2012')-.4,4,42),words('BOTH TEAMS',160,LTX,830,w('41','Tennessee')-.05)])
t=w('41',"They're"); S(t,Ph('field4',z=(1.02,1.14),par=0,dark=.8),[])
t=s0('42'); S(t,Room(4),[spr(cutspr('lafresh',1010,ACC[4],box_=(.40,0,.86,1),fb=.05),1420,1095,t,dx=150,z=(1,1.05),ay=1),label('2010',LTX,260,w('42','two')-.05,4,44),words('1,197 YARDS',150,LTX,380,w('42','earlier')-.05),words('17 TOUCHDOWNS',150,LTX,550,w('42','national')-.05,ACC[4]),label('NATIONAL FRESHMAN OF THE YEAR',LTX,680,w('42','freshman')-.05,4,40)],tr='whip')
kn=w('42','knee'); t=w('42','The'); S(t,Room(4),[knees(kn-.1,9999),label('THE NEXT SEASON',LTX,330,t+.2,4,40),words('LEFT KNEE',170,LTX,460,w('42','left')-.05,RED)])
t=w('42','He'); S(t,Ph('laball',z=(1.0,1.08),fy=.1),[scrimL(t,1000,.7),words('MONTHS OF REHAB',120,LTX,700,w('42','rehabbed')-.05),words('HE CAME BACK',160,LTX,850,w('42','came')-.05,ACC[4])])
t=w('42','Now'); S(t,Room(4),[knees(-9,w('42','right')-.05),words('RIGHT KNEE',170,LTX,460,w('42','right')-.05,RED)],tr='zoom')
t=w('42','The',1); S(t,Room(4),[ligs(t,w('42','three')-.05),label('THE 4 MAJOR LIGAMENTS IN A KNEE',LTX,300,t+.1,4,34),words('KNEE DISLOCATED',104,LTX,420,w('42','dislocated')-.05),words('3 OF 4 TORN',150,LTX,590,w('42','three')+.45,RED)])
t=w('42','ESPN'); S(t,Room(4),[pct(20,w('42','20')-.3,.9,1370,430,230,RED),label('ESPN: WHAT DOCTORS TOLD HIM',LTX,300,t+.15,4,38),words('CHANCE OF EVER',120,LTX,430,w('42','chance')-.05),words('WALKING NORMALLY',120,LTX,580,w('42','walking')-.05,ACC[4])])
t=s0('43'); S(t,Ph('ladraft',fx=.5,fy=.15,z=(1.14,1.2),par=.02),[scrimL(t,1000,.7),label('2013 NFL DRAFT',LTX,620,t+.15,4,40),words('49ERS',200,LTX,750,w('43','49ers')-.05,(226,60,50)),label('ROUND 4',LTX,880,w('43','fourth')-.05,4,44)],tr='whip')
t=w('43','He'); S(t,Ph('lapress',z=(1.02,1.1),dark=.72,fy=.2),[shade(-1,.25),progress(260,800,1400,t+.2,w('43','right')-t,ACC[4],'18 MONTHS OF REHAB',((0,'DRAFTED'),(1,'FIRST PRACTICE')))])
t=w('43','Then'); S(t,Room(4),[calflip([('OCTOBER',29,2014),('NOVEMBER',5,2014)],560,470,[t,w('43','retired')-.35],4,560),label('ONE WEEK AFTER HE GOT BACK',940,350,w('43','week')-.05,4,40),stamp('RETIRED',1290,540,w('43','retired')-.02,170,RED,-6)] if 0 else [calflip([('NOVEMBER',5,2014)],560,470,[t],4,560),label('ONE WEEK AFTER HE GOT BACK',940,350,w('43','week')-.05,4,40),stamp('RETIRED',1290,540,w('43','retired')-.05,170,RED,-6)])
t=w('43','He',1); S(t,Ph('lart','R',x0=560),[words('23 YEARS OLD',140,LTX,330,w('43','23')-.05),count(9,0,w('43','never')-.05,.45,num(''),340,ACC[4],LTX,560),words('NFL SNAPS',130,LTX+tw('0',340)+40,600,w('43','snap')-.3)])
t=s0('44'); S(t,Ph('lapod',z=(1.02,1.1)),[],tr='flash')
t=w('44','He'); S(t,Ph('portland',z=(1.0,1.12),par=0),[words('PORTLAND',220,LTX,790,w('44','Portland')-.05)],tr='whip')
t=w('44','writing')-.35; S(t,Ph('latype',z=(1.0,1.14)),[])
t=w('44','In'); S(t,Ph('lapoem','R',x0=600),[label('OREGON  /  2024',LTX,290,w('44','2024')-.05,4,44),words('GRAND SLAM',160,LTX,420,w('44','grand')-.05),words('POETRY',200,LTX,590,w('44','poetry',1)-.05,ACC[4]),words('CHAMPION',160,LTX,760,w('44','champion')-.05)])
t=w('44','He',1); S(t,Room(4),[spr(cutspr('larun',980,ACC[4]),1420,1090,t,dx=140,z=(1,1.06),ay=1),label('SOUTH CAROLINA',LTX,310,t+.2,4,40),words('MOST TOUCHDOWNS',130,LTX,430,w('44','more')-.05),words('IN SCHOOL HISTORY',130,LTX,590,w('44','school')-.05,ACC[4]),label('WHEN HE LEFT IN 2012',LTX,710,w('44','history'),4,34)],tr='zoom')
t=w('44','Then'); S(t,Ph('lasmile',z=(1.02,1.14)),[])
t=s0('45'); tn=w('45','next'); S(t,LU(4,t,3,tn,focus=(3,tn+.8,1.12)),[words('NATIONAL CHAMPION',96,960,120,w('45','national')-.05,ax=.5,t1=w('45','ended')),words('PRISON',170,960,130,w('45','prison')-.05,RED,ax=.5,t1=w('45','And')),words("NOT HOW IT ENDS",120,960,130,w('45','ends')-.35,ACC[3],ax=.5)],tr='zoom',lab=False)
# ================= 3 Clarett
KK[0]=3; S(e0('45')+.32,Title(3,'clrun',1130,1500,box_=(.16,0,1,.86),solid=1,by=1150),tr='whip',lab=False,cap=False)
t=s0('30'); S(t,Road(stop=w('30','down')),[typed('AUGUST 9, 2006',72,LTX,170,t+.1),label('COLUMBUS, OHIO',LTX,270,w('30','Columbus')-.05,3,40)],tr='flash')
t=w('30','Inside'); S(t,Road(stop=-9,car=True),[shade(t,.62),words('4',560,560,460,w('30','four')-.05,RED,ax=.5),words('LOADED',190,790,370,w('30','loaded')-.05),words('GUNS',190,790,570,w('30','guns')-.05)])
t=w('30','And'); S(t,Ph('clport',z=(1.05,1.25),dark=.62,gray=.6),[shade(-1,.0)])
def rewind(t0,t1,a,b):   # the picture runs backwards, the date spins
    def f(F,q):
        u=clamp((q-t0)/(t1-t0)); r=np.random.default_rng(int(q*30)); 
        for i in range(5): y=int(r.integers(0,H-60)); h_=int(r.integers(6,46)); F[y:y+h_]=np.roll(F[y:y+h_],int(r.integers(-90,90)),axis=1); rect(F,0,y,W,y+2,(220,220,230),.35)
        yr=2006-3*eio(u); m=int((yr%1)*12); mo=('JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC')[m]; blit(F,T(f'{int(yr) if u<1 else 2003}',330,WHT,'An'),960,480); blit(F,T(mo if u<1 else 'JAN',110,ACC[3],'B8',.2),960,240); blit(F,T('<<',150,WHT,'An'),960,730,1,0,.5+.5*math.sin(q*14))
    return f
t=s0('31'); S(t,Road(stop=9999,rev=True,car=False),[shade(-1,.35),rewind(t,w('31','half')+.15,0,0)],tr='flash')
def track(c,ts,K,a,b,col):   # ring that follows a player; K: clip frame -> x,y in clip pixels
    def f(F,q):
        if not a<=q<b: return
        fr=c.src(q-ts)*c.fr; x,y=[float(np.interp(fr,[k[0] for k in K],[k[i] for k in K])) for i in (1,2)]; X,Y=c.pt(x,y); u=ease((q-a)/.3); cv2.ellipse(F,(int(X),int(Y)),(int(74*(2-u)),int(92*(2-u))),0,0,360,(0,0,0),13,cv2.LINE_AA); cv2.ellipse(F,(int(X),int(Y)),(int(74*(2-u)),int(92*(2-u))),0,0,360,bgr((255,214,60)),7,cv2.LINE_AA)
    return f
TRK=[(230,1189,555),(245,973,524),(255,809,485),(265,727,491),(272,671,458),(280,629,442),(290,700,470)]
t=w('31','Ohio'); c3=C_('strip',[(0,.35),(w('31','intercepts')-t,4.55),(w('31','chases')-t+.4,7.9),(w('31','rips')-t,9.0),(w('31','hands')-t+.2,10.5),(w('31','Then')-t+.2,11.7)],full=True,z=(1,1.0),fy=.45)
S(t,c3,[label('NATIONAL CHAMPIONSHIP  /  JANUARY 3, 2003',80,905,t+.2,3,36,t1=w('31','Miami',1)),track(c3,t,TRK,w('31','chases')-.05,w('31','rips')+.35,ACC[3])],tr='flash')
t=w('31','Then'); tc=w('31','Clarett',1); S(t,Clip('osucrowd',[(0,0),(4.4,.92)],full=True,bright=.34,gray=.4),[spr(cutspr('clcut',860,(255,90,84),box_=(.02,0,.98,.68),mode='sil',fb=.2),1470,1090,t-1,z=(1.02,1.05),ay=1),spr(cutspr('clcut',860,ACC[3],box_=(.02,0,.98,.68),solid=1),1470,1090,tc-.05,z=(1.035,1.08),ay=1),label('DOUBLE OVERTIME',LTX,330,w('31','double')-.05,3,46),words('CLARETT',200,LTX,460,tc-.05,ACC[3]),words('OHIO STATE 31',112,LTX,640,w('31','wins')-.05),words('MIAMI 24',112,LTX,775,w('31','wins')+.12,(190,190,190))],tr='zoom')
t=s0('32'); S(t,Ph('clcard',z=(1.32,1.38),fy=.12,fx=.42),[scrimL(t,1000,.8,right=True),words('LAST',190,1290,250,w('32','last')-.05),words('COLLEGE GAME',120,1290,430,w('32','college')-.05,ACC[3],mw=560)])
t=w('32','Ohio'); S(t,Ph('osustad',z=(1.0,1.1),par=0,dark=.6),[words('2003 SEASON',150,960,300,w('32','season')-.4,ax=.5),stamp('SUSPENDED',960,560,w('32','suspended')-.05,190,RED,-5)],tr='whip')
t=w('32','The'); S(t,Room(3),[spr(report([],'os','WHAT THE SCHOOL SAID',1080,740),960,470,t-.1,dy=90,rot=1.2),typed('Took thousands in benefits',52,500,350,w('32','took')-.05,(40,38,36),26,cur=False),typed('Misled investigators',52,500,460,w('32','misled')-.05,(40,38,36),26,cur=False),stamp('CLARETT DISPUTED IT',980,640,w('32','disputed')-.05,86,(50,90,190),-5)])
t=s0('33'); S(t,Room(3),[spr(courtdoc('CLARETT v. NFL','Can he enter the draft early?','c1'),960,480,t-.1,dy=120,rot=-1.5,z=(1,1.04),d=5),stamp('HE WON',960,610,w('33','won')-.05,170,(36,150,80),-7,t1=w('33','Then')-.02),stamp('REVERSED',960,610,w('33','back')-.15,170,RED,6)],tr='whip')
t=w('33','The'); S(t,Ph('soto','R',x0=600),[label('SHE WROTE THE OPINION',LTX,320,w('33','judge')-.05,3,38),words('SONIA',150,LTX,440,w('33','Sonia')-.05),words('SOTOMAYOR',190,LTX,610,w('33','Sotomayor')-.05,ACC[3]),label('SUPREME COURT JUSTICE SINCE 2009',LTX,740,w('33','supreme')-.05,3,34)])
t=w('33','That'); S(t,Room(3),[words('2003',370,530,430,t,WHT,ax=.5),words('2004',370,1390,430,t+.15,WHT,ax=.5),cross(530,440,220,w('33','two')-.05),cross(1390,440,220,w('33','seasons')-.1),label('2 SEASONS WITHOUT FOOTBALL',680,760,w('33','without')-.05,3,46)])
t=s0('34'); S(t,Ph('clgd',z=(1.22,1.3),fx=.36),[scrimL(t,1000,.75),label('2005 NFL DRAFT  /  DENVER',LTX,560,w('34','Denver')-.05,3,40),words('ROUND 3',150,LTX,680,w('34','third')-.05),words('PICK 101',190,LTX,850,w('34','round')-.05,ACC[3])],tr='whip')
t=w('34','He'); S(t,Room(3),[twodeals(w('34','410')-.5,w('34','deal')-.05,w('34','turned')+.3 if 0 else w('34','deal')+.4,3)])
t=w('34','The'); S(t,Ph('clnow',dark=0) if 0 else Ph('clgd','R',x0=760,fx=.42,z=(1.2,1.3),dark=.6,gray=.8),[stamp('CUT',460,360,w('34','cut')-.05,230,RED,-7),words('0 PRESEASON',130,LTX,650,w('34','single')-.05),words('GAMES',130,LTX,800,w('34','preseason')-.05)])
t=s0('35'); S(t,Road(stop=-9,off=w('35','SUV')+.3),[typed('AUGUST 2006',72,LTX,170,t+.1)],tr='flash')
t=w('35','He'); S(t,Room(3),[bars(w('35','served')-.05),words('GUILTY',240,960,300,w('35','guilty')-.05,RED,ax=.5),label('AGGRAVATED ROBBERY  +  WEAPONS CHARGE',560,460,w('35','aggravated')-.05,3,44),words('3 1/2 YEARS',250,960,680,w('35','three')-.05,ax=.5)])
t=s0('36'); S(t,Black,[bars(t-3,w('36',"isn't")-.05)],lab=False)
t=w('36','He'); S(t,Ph('clred',z=(1.02,1.12)),[scrimL(t,900,.6),words('OUT IN 2010',150,LTX,820,w('36','2010')-.05)],tr='flash')
t=w('36','and'); S(t,Ph('clnow','R',x0=760,fx=.45),[label('YOUNGSTOWN, OHIO',LTX,330,t+.2,3,40),words('STARTED A',120,LTX,440,w('36','started')-.05),words('BEHAVIORAL',150,LTX,590,w('36','behavioral')-.05,ACC[3]),words('HEALTH COMPANY',120,LTX,740,w('36','company')-.35)])
t=w('36','And'); S(t,Clip('clwalk',[(0,1.55),(2.8,3.5)],full=True,z=(1.,1.08)),[scrimL(t,1000,.7),words('SEPTEMBER 2026',130,LTX,840,w('36','September')-.05)],tr='whip')
t=w('36','before'); S(t,Ph('osu',z=(1.0,1.12),par=0),[words("SEASON OPENER",150,LTX,820,w('36','first')-.05)])
t=w('36','they'  ); S(t,Ph('belltower',z=(1.02,1.16),par=0),[])
t=w('36','They'); S(t,Clip('bell',[(0,.1),(9,8.2)],full=True,z=(1,1.05),fy=.35),[scrimL(t,1200,.75),words('MAURICE CLARETT',150,LTX,850,w('36','Maurice')-.05)],tr='flash')
t=s0('37'); tb=w('37','But'); S(t,LU(3,t,None,None,z=(1.,1.06)),[lambda F,q:[blitadd(F,beam(k),LX(k),H/2-77,clamp((q-w('37','left'))/.2)*(.5+.5*abs(math.sin(q*2.6+k)))) for k in (2,1)] if q>=w('37','left')-.05 and q<tb else None,words('2 LEFT',170,960,130,w('37','left')-.05,ax=.5,t1=w('37','And')),words('ONE PLAYED ALL 15',110,960,130,w('37','played')-.05,GLD,ax=.5,t1=tb),shade(tb,.55),likesub(w('37','like')-.02,w('37','subscribe')-.02,cy=470,t0=tb-.05)],tr='zoom',lab=False)
# ================= 2 Dupree
KK[0]=2; S(e0('37')+.35,Title(2,'dupoint',1000,1440,box_=(0,0,1,.92)),tr='whip',lab=False,cap=False)
t=s0('20'); S(t,Clip('hs1',[(0,.2),(2,2.2)],full=True,film=True),[label('PHILADELPHIA, MISSISSIPPI  /  1981',LTX,190,t+.2,2,38)] ,tr='flash')
t=w('20',"you'd"); S(t,Clip('hs3',[(0,.2),(3,3.4)],full=True,film=True),[])
t=w('20','He'); S(t,Ph('herschel','R',x0=620),[label('NATIONAL HIGH SCHOOL RECORD',LTX,280,t+.15,2,38),count(0,87,w('20','record')-.4,.7,num(''),400,ACC[2],LTX,480),words('TOUCHDOWNS',150,LTX,740,w('20','touchdowns')-.1)])
t=w('20','Then'); S(t,Clip('paper',[(0,1.75),(2,3.3)],full=True,z=(1.02,1.1),fy=.3) if 0 else Clip('sign',[(0,2.3),(2,4.3)],full=True,z=(1,1.06)),[words('OKLAHOMA',180,LTX,830,w('20','Oklahoma')-.05,ACC[2])],tr='whip')
t=w('20','and'); S(t,Ph('dusoon','L',x0=1240,fx=.46,fy=.44,z=(1.3,1.36)),[count(0,905,w('20','freshman')-.3,.7,num(''),330,ACC[2],1200,400),words('YARDS',130,1200,620,w('20','freshman')),label('OKLAHOMA FRESHMAN RECORD',1200,750,w('20','rushing')-.05,2,38)])
t=s0('21'); S(t,Room(2),[spr(printspr('ducard',770),960,522,t-.1,z=(1,1.05),d=6),label('FIESTA BOWL  /  JANUARY 1, 1983',640,54,t+.2,2,40)],tr='zoom')
t=w('21',"That's"); S(t,Room(2),[yards(t+.1,5,14.06,2,cy=480),words('14 YARDS A CARRY',170,960,770,w('21','fourteen')-.05,ACC[2],ax=.5)])
t=s0('22'); S(t,Ph('dusi','L',x0=1150),[words('NOT HAPPY',170,1150,470,w('22',"wasn't")-.05,RED)],tr='whip',lab=False)
m2=Map(2,(552,404),6.2,('Oklahoma','Mississippi')); N_,Pm=m2.pt(*PLACE['norman']),m2.pt(*PLACE['philms'])
t=w('22','During'); S(t,m2,[pin(N_,-9,'OKLAHOMA',2,1),label('SEASON 2',LTX,150,t+.1,2,44),path([N_,(960,250),Pm],w('22','home')-.2,1.,ACC[2]),pin(Pm,w('22','home')+.5,'HOME',2,1),words("DIDN'T COME BACK",130,960,860,w('22',"didn't")-.05,ax=.5)])
t=w('22','He'); S(t,Room(2),[doors(t,[('SOUTHERN MISS','NOT UNTIL 1985',w('22','until')-.1,'shut'),('THE NFL','TOO YOUNG',w('22','young')-.3,'shut'),('THE USFL','',w('23','league')-.1,'open')],cy=400)])
t=w('23','had'); S(t,Room(2),[spr(courtdoc('USFL RULING','Can the league keep out underclassmen?','u1'),960,480,t-.1,dy=120,rot=1.5,z=(1,1.04),d=5),stamp('LEAGUE LOST',960,610,w('23','lost')-.02,150,RED,-6)],tr='whip')
t=w('23','So'); S(t,Ph('dujersey',z=(1.0,1.1),fx=.4,dark=.8),[scrimL(t,1300,.96,right=True),label('NEW ORLEANS BREAKERS',1160,300,w('23','New')-.05,2,38),label('5 YEARS',1160,380,w('23','five-year')-.05,2,38),label('UP TO',1160,460,w('23','much')-.05,2,38),count(0,6e6,w('23','six')-.5,.8,num('$'),190,GLD,1160,610,mw=700)])
t=s0('24'); S(t,Room(2),[spr(printspr('duusfl',420),1380,470,t-.1,dx=120,rot=2.5),words('1 SEASON',200,LTX,480,w('24','season')-.35)],tr='flash')
t=w('24','in'); S(t,Ph('durun84',z=(1.02,1.2),dark=.85),[label('1985 OPENER',LTX,840,w('24','1985')-.05,2,44),shade(w('24','wrecked')-.08,.93,dur=.12)])
t=w('24','Most'); S(t,Room(2),[spr(contract('NEW ORLEANS BREAKERS','5 YEARS',0),1420,500,t-.1,dy=90,rot=3,z=(.92,.95),d=4),label('MOST OF IT',LTX,280,t+.1,2,44),words('$6,000,000',200,LTX,420,t+.05,GLD),lambda F,q:line(F,(LTX,425),(LTX+tw('$6,000,000',200)*ease((q-w('24','never'))/.25),425),RED,16) if q>=w('24','never') else None,words('NEVER GUARANTEED',112,LTX,620,w('24','never')+.1,RED)])
def whatif(t0,t1):
    def f(F,q):
        if q<t0: return
        for i in range(6): blit(F,T(str(1985+i),130,ACC[2] if (q-t0)>(t1-t0)*i/6 else (70,66,60),'An'),310+260*i,760,1,0,clamp((q-t0-.06*i)/.15))
    return f
t=s0('25'); S(t,Room(2),[spr(cutspr('dupoint',900,ACC[2],box_=(0,0,1,.92),mode='sil'),960,900,t-.1,z=(1,1.05),ay=1),words('WHAT IF?',360,960,420,w('25','what-if')-.05,ax=.5),whatif(t+.1,w('25','Then'))])
t=w('25','Then'); S(t,Ph('payton1',z=(1.02,1.12)),[words('WALTER PAYTON',160,LTX,830,w('25','Walter')-.05)],tr='whip')
t=w('25','He'); S(t,Ph('payton2',z=(1.12,1.02)),[label('8 YEARS LATER',LTX,820,w('25','eight')-.05,2,46,t1=99999)] if 0 else [])
t=w('25','got',1); S(t,Room(2),[spr(cutspr('durams',990,ACC[2]),1420,1090,t,dx=150,z=(1,1.07),d=7,ay=1),label('LOS ANGELES RAMS',LTX,280,w('25','Rams')-.1,2,44),words('1990',330,LTX,460,w('25','1990')-.05,ACC[2]),words('8 YEARS LATER',130,LTX,700,w('25','eight')-.05)],tr='zoom')
t=w('25','finally')-.18; S(t,Ph('du22r',z=(1.02,1.12)),[words('HE MADE IT',190,LTX,820,w('25','played')-.05)],tr='flash')
t=w('25','Over'); S(t,Ph('duramcard','R',x0=640),[label('1990 - 1991',LTX,270,t+.15,2,44),count(0,15,w('25','15')-.4,.6,num(''),330,ACC[2],LTX,440),words('GAMES',130,LTX+tw('15',330)+36,490,w('25','games')-.05),words('251 YARDS',170,LTX,700,w('25','251')-.05)])
t=w('25','It'); S(t,Lineup(done={k:-9 for k in ORD if k>2},games={**{k:games(k,-9) for k in ORD if k>2},2:('15 GAMES',w('25','made')-.1)},on={2:w('25','But')},face={2:w('25','But')+.1},z=(1,1.03),focus=(2,w('25','But')+.8,1.2),f0=e0('25')-t),[],tr='zoom',lab=False)
t=s0('26'); S(t,Lineup(done={k:-9 for k in ORD if k>1},games={k:games(k,-9) for k in ORD if k>1},on={1:w('26','Number')},z=(1,1.02),focus=(1,w('26','Number')+.7,1.22)),[],lab=False)
# ================= 1 Davis
KK[0]=1; S(e0('26')+.40,Title(1,'dacolor',1000,1430,gray=1.),tr='whip',lab=False,cap=False)
t=s0('10'); S(t,Ph('dasit',z=(1.03,1.0),gray=1,fy=.0,dark=.8,punch=0),[],tr='flash')
t=w('10','Ernie'); S(t,Ph('dahelm',z=(1.02,1.14),gray=1),[])
t=s0('11'); S(t,Ph('darun',z=(1.02,1.12),gray=1),[scrimL(t,1000,.75),label('SYRACUSE  /  1959 - 1961',LTX,840,t+.15,1,42)],tr='whip')
t=w('11','most'); S(t,Ph('jb',z=(1.02,1.12),gray=1),[label("JIM BROWN'S RECORDS",LTX,720,w('11',"Brown's")-.1,1,42),stamp('BROKEN',470,840,w('11','records')-.05,110,WHT,-4)])
t=w('11','In'); S(t,Ph('dahei','R',x0=560,gray=1),[words('1961',260,LTX,330,w('11','1961')-.05),label('FIRST BLACK PLAYER',LTX,520,w('11','first')-.05,1,44),words('TO WIN THE HEISMAN',100,LTX,630,w('11','win')-.05)],tr='zoom')
t=w('11','Then'); S(t,Ph('dasmile','R',x0=640,z=(1.02,1.1),gray=1,fx=.56),[label('1962 NFL DRAFT',LTX,280,t+.1,1,42),words('PICK 1',250,LTX,430,w('11','first',1)-.05),words('WASHINGTON',120,LTX,640,w('11','overall')-.05,(170,166,158)),lambda F,q:line(F,(LTX,640),(LTX+tw('WASHINGTON',120)*ease((q-w('11','trade'))/.25),640),RED,10) if q>=w('11','trade') else None,words('CLEVELAND',160,LTX,800,w('11','Cleveland')-.05)])
t=w('11','That'); S(t,Ph('dabrown',z=(1.02,1.12),gray=1,dark=.8,low=.8),[words('JIM BROWN  +  ERNIE DAVIS',110,960,840,w('11','Jim',1)-.05,ax=.5)])
t=s0('12'); S(t,Ph('dasign','R',x0=640,z=(1.0,1.08),gray=1,fy=.3,fx=.66),[label('REPORTED: BIGGEST ROOKIE DEAL EVER',LTX,330,w('12','biggest')-.05,1,34),count(0,80000,w('12','80')-.5,.8,num('$'),230,WHT,LTX,490),words('OVER 3 YEARS',130,LTX,690,w('12','three')-.05,(190,186,176))])
t=s0('13'); S(t,Room(1),[calflip([('JULY',28,1962)],960,470,[t],1,600)],tr='whip')
t=w('13','he',1); S(t,Ph('hall2',z=(1.02,1.18),par=0,gray=1,dark=.75),[])
t=w('13','It'); S(t,Black,[typed('leukemia',110,960,470,w('13','leukemia')-.05,WHT,14,ax=.5)],lab=False,cap=False)
t=s0('14'); S(t,Ph('clestad',z=(1.2,1.32),par=0,gray=1,fx=.62,fy=.5),[scrimL(t,1000,.75),label('CLEVELAND  /  AUGUST 18, 1962',LTX,720,t+.3,1,42),count(0,70000,w('14','70')-.4,.9,num('','+'),190,WHT,LTX,850)],tr='flash')
t=w('14','They'); S(t,Spot(w('14','spotlight')-.05,far=True),[],lab=False)
t=w('14','ran')-.1; S(t,Spot(t-1),[],lab=False)
t=w('14','It'); S(t,Ph('dahelm',z=(1.12,1.02),gray=1),[scrimL(t,1000,.7),words('THE ONLY TIME',170,LTX,840,w('14','only')-.05)])
t=s0('15'); S(t,Room(1),[spr(magazine(),960,500,t-.1,dy=120,z=(.90,.97),d=7)],tr='whip')
t=w('15','He'); S(t,Ph('dahcolor',z=(1.02,1.12),fy=.3,gray=1,dark=.9),[scrimL(t,1000,.6),words('23 YEARS OLD',170,LTX,840,w('15','23')-.05)])
t=w('15','The',1); S(t,Black,[spr(magazine(),960,690,t-1,z=(1.14,1.3),d=6)],lab=False)
t=s0('16'); S(t,Black,[typed('May 18, 1963',90,960,470,t+.15,WHT,18,ax=.5)],lab=False,tr='fade')
t=w('16','The'); S(t,Room(1),[jersey45(960,470,t),label('RETIRED',850,920,w('16','retired')-.05,1,44) if 0 else None],tr='fade')
t=w('16','He',1); S(t,Ph('dasmile',z=(1.0,1.12),gray=1,fx=.6),[],tr='fade')
# ================= ending
KK[0]=0; t=s0('E0'); S(t,Ph('prnow',z=(1.02,1.08),dark=.9),[scrimL(t,1200,.75),words('TYRONE PROTHRO',120,LTX,850,t+.05,WHT)],tr='flash',lab=False)
S(w('E0','A',1),Ph('lapoem',z=(1.02,1.08),fy=.3),[scrimL(0,1200,.6),words('MARCUS LATTIMORE',110,LTX,850,w('E0','A',1)+.05,WHT)],lab=False)
S(w('E0','A',2),Clip('bell',[(0,3.2),(5,7.6)],full=True,fy=.35),[scrimL(0,1200,.75),words('MAURICE CLARETT',110,LTX,850,w('E0','A',2)+.05,WHT)],lab=False)
t=w('E0','They'); S(t,Ph('dybo',z=(1.1,1.0)),[],lab=False,k=7,tr='whip')
S(w('E0','everybody'),Ph('larun',z=(1.0,1.12)),[],lab=False,k=4)
S(w('E0','and'),Clip('cl24',[(0,.95),(2.4,1.66)],full=True,fy=.2),[],lab=False,k=3)
S(w('E0','build')-.5,Ph('jasper',fx=.45,fy=.46,z=(1.52,1.58)),[],lab=False,k=6)
t=s0('E1'); al={k:t+.25+.18*(7-k) for k in ORD}; S(t,Lineup(on=al,face=al,z=(1.06,1.0)),[],lab=False,tr='zoom')
t=w('E1',"I'd"); S(t,Lineup(done={k:t for k in ORD if k!=2},on={2:-9},face={2:-9},focus=(2,t,1.2)),[],lab=False)
t=w('E1','Tell'); S(t,Room(2),[spr(cutspr('dupoint',1000,ACC[2],box_=(0,0,1,.92)),1440,1085,t,dx=120,z=(1,1.05),ay=1),words('PROVE ME',170,LTX,380,t+.1),words('WRONG',300,LTX,610,w('E1','wrong')-.1,ACC[2]),label('IN THE COMMENTS',LTX,810,w('E1','wrong')+.2,2,44)],lab=False,tr='whip')
t=w('E1','And'); S(t,Room(0),[likesub(w('E1','like')-.02,w('E1','subscribe')-.02,cy=450,t0=t+.1)],lab=False)
END=e0('E1')+.6; TOT=END+15.4
def endscreen(F,t,u,d):
    Lineup(on={k:-9 for k in ORD},face={k:-9 for k in ORD},z=(1.0,1.04),names=False)(F,t,u,d); dim(F,.34); a=ease(u/.5); im=memo(('es',),lambda:box(860,490,20,(16,16,20),200,WHT,5,14)); blit(F,im,1290,500+60*(1-a),1,0,a); label('UP NEXT',880,200,t-u+.2,0,46)(F,t); blit(F,T('MORE STORIES COMING',58,(150,146,138),'B8',.08,sh=0),1290,500,1,0,a)
    c=(430,470); cv2.circle(F,c,int(190*back(u/.45)),bgr((30,30,36)),-1,cv2.LINE_AA); cv2.circle(F,c,int(190*back(u/.45)),bgr(ACC[0]),8,cv2.LINE_AA); blit(F,T('SUBSCRIBE',72,WHT,'An',.02,sh=0),430,470,1,0,a); blit(F,T('one new football story every week',44,(214,210,204),'M7'),430,760,1,0,a)
S(END,endscreen,[],lab=False,cap=False,tr='zoom')
SH.sort(key=lambda s:s['t'])
for a,b in zip(SH,SH[1:]+[dict(t=TOT)]): a['d']=b['t']-a['t']
if __name__=='__main__':
    
    for i,x in enumerate(SH): print(i,round(x['t'],1),round(x['d'],1),x['k'],getattr(x['bg'],'n',type(x['bg']).__name__),'|',' '.join(q[0] for q in WD if x['t']-.02<=q[1]<x['t']+x['d']-.02)[:150])
    print(len(SH),'shots, total',round(TOT,1)); print('short',[(round(s['t'],1),round(s['d'],2)) for s in SH if s['d']<1.1]); print('long',[(round(s['t'],1),round(s['d'],1)) for s in SH if s['d']>7])
