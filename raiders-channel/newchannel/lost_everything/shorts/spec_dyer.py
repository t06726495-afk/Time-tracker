# Dyer: "Look at this play"
t=0; c0=C('aubrep',[(0,10),(1.1,25)]); S(t,c0,[low(),slam('IS HE DOWN?',210,1215,-.12,WHT,k0=.4)],fx=[shake([.02],16)])
t=s0('70.1'); c1=C('aub',[(0,12),(3.2,50)],flow=True); S(t,c1,[low(.55,1190),lab('NATIONAL CHAMPIONSHIP',1085,t+.05,46),slam('19 - 19',200,1215,w('70.1','tied')-.05)],tr='flash')
t=s0('70.2'); d_=s0('71.0')-t; c2=C('aub',[(0,50),(w('70.2','tackled')-t,66),(d_,100)],flow=True); S(t,c2,[track('aub',c2,t,{50:(420,420),60:(374,395),70:(405,412),80:(439,439),90:(462,510),100:(481,575)},w('70.2','tackled')-.12,1e9,150,135),low(.5,1215,240,w('70.2',"he's")-.1),slam('HE LOOKS DOWN',170,1215,w('70.2',"he's")-.05)])
t=s0('71.0'); c3=C('aubrep',[(0,20),(w('71.0','knee')-t,29),(w('71.0','touched')-t,38),(w('71.0','ground',0,2)-t+.4,49)],flow=True); S(t,c3,[track('aubrep',c3,t,{20:(300,705),24:(290,715),28:(300,715),32:(335,712),36:(355,722),40:(395,730),44:(425,740),48:(470,752),52:(530,790)},w('71.0','knee')-.05,1e9,135,95,AC),low(.6,1210),slam('KNEE NEVER TOUCHED',170,1225,w('71.0','never')-.05,AC)],tr='zoom',fx=[shake([w('71.0','touched')],18)])
t=s0('71.1'); c4=C('aubrun',[(0,10),(1.9,58),(s0('71.3')-t,108)]); S(t,c4,[low(.6,1190,320,w('71.2','37')-.4),num_(0,37,w('71.2','37')-.38,.5,300,1130),slam('YARDS',110,1283,w('71.2','yards')-.05,snd=False)],tr='flash')
t=s0('71.3'); ta=w('71.3','as'); c5=C('aubkick',[(0,54),(w('71.3','kicks')-t+.1,78),(ta-t,130)])
def clk(F,q): f=c5.src(q-t5)*c5.fr; blit(F,T('0:02' if f<77 else '0:01' if f<100 else '0:00',230,WHT if f<100 else AC,'An',sh=.95),540,400,1,0,clamp((q-t5)/.12))
t5=t; S(t,c5,[low(.45,400,240),clk],tr='whip')
S(ta,C('aubwin',[(0,8),(1.6,46)]),[low(.6,400,300),slam('AUBURN 22',180,340,ta+.02,AC),slam('OREGON 19',130,490,ta+.2,(210,208,204),snd=False)],tr='flash')
t=s0('72.0'); S(t,Ph('dyjumbo',fx=.37,z=(1.0,1.06),par=0),[low(.7,1190,320),num_(0,143,w('72.0','143')-.4,.6,300,1130),lab('RUSHING YARDS',1290,w('72.0','yards')-.05,56)])
t=w('72.0','was'); S(t,Ph('dyclose',fx=.68),[low(.6,1190),lab('NATIONAL TITLE GAME',1090,t+.05,46),slam('OFFENSIVE MVP' if 0 else 'PLAYER OF THE GAME',170,1215,w('72.0','player')-.05,AC)],tr='zoom')
def ladder(F,q):   # the three schools, crossed off one at a time
    for i,(n,a,x) in enumerate((('AUBURN',w('73.0','one')-.05,w('73.1','suspended')),('ARKANSAS STATE',w('73.0','one')+.13,w('73.3','dismissed')),('LOUISVILLE',w('73.0','one')+.31,1e9))):
        u=q-a
        if u<0: continue
        y=930+i*130; blit(F,box(820,112,16,(20,22,30),225,(96,98,110),3),540+240*(1-ease(u/.25)),y,1,0,clamp(u/.1)); blit(F,T(n,72,WHT,'An',.03,sh=0),540+240*(1-ease(u/.25)),y,1,0,clamp(u/.1))
t=s0('73.0'); [ev('tick',w('73.0','one')+.18*i) for i in range(3)]; S(t,Ph('dyface',fx=.6,dark=.72,gray=.7),[ladder],tr='whip')
t=s0('73.1'); S(t,Ph('dyrun1',fx=.62,gray=.55,dark=.85),[low(.6,1190),st('SUSPENDED',540,1080,w('73.1','suspended')-.05,150),lab('BROKE TEAM RULES',1275,w('73.1','breaking')-.05,50)])
t=w('73.1','he'); S(t,Room(7),[slam('AUBURN',170,620,t,(176,174,170),snd=False),path([(540,730),(540,900)],w('73.1','transferred')-.05,.35,AC,12),slam('ARKANSAS STATE',190,1020,w('73.1','arkansas')-.05,AC)],tr='whip')
t=s0('73.2'); S(t,Road(stop=w('73.2','pulled')),[lab('MARCH 2012',330,t+.05,60),slam('PULLED OVER',190,1190,w('73.2','pulled')-.05)],tr='flash')
t=w('73.2','reported'); S(t,Road(stop=t-3),[low(.7,860,420),lab('THE TROOPER REPORTED',640,t,50),slam('MARIJUANA',180,810,w('73.2','marijuana')-.05),slam('AND A GUN',180,1010,w('73.2','gun')-.12,RED)])
t=s0('73.3'); S(t,Room(7),[spr2(report([], 'dyv','INCIDENT REPORT',980,900),540,800,t-.1,.88,-1.5),st('NOT CHARGED',540,690,w('73.3','charged')-.08,150,(36,140,76),5),st('DISMISSED ANYWAY',540,980,w('73.3','dismissed')-.05,150,RED,-7)],tr='zoom')
t=s0('74.0'); S(t,Ph('dylou1',fx=.45),[low(.62,1190),lab('LAST CHANCE',1090,t+.1,46,t1=w('74.0','undrafted')-.1),slam('LOUISVILLE',190,1215,w('74.0','louisville')-.25,t1=w('74.0','undrafted')-.1),st('UNDRAFTED',540,1160,w('74.0','undrafted')-.08,160)],tr='whip')
t=s0('74.1'); S(t,Ph('dyface',fx=.60,z=(1.12,1.22)),[low(.62,1190),slam('RAIDERS',220,1130,w('74.1','raiders')-.05,(214,218,224),t1=w('74.1','cut')-.08),lab('SIGNED  /  MAY 2015',1275,w('74.1','signed')-.03,48,t1=w('74.1','cut')-.08),st('CUT',540,1060,w('74.1','cut')-.05,260),lab('BEFORE THE SEASON',1285,w('74.1','before')-.03,48),btns(w('74.1','tryout')-.1,330)],tr='zoom')
t=s0('74.2'); S(t,Ph('dyhang',fx=.50,z=(1.25,1.36),fy=.45),[low(.62,1190),slam("WOULDN'T GO DOWN",150,1215,w('74.2',"wouldn't")-.05,t1=w('74.2','never')-.1),num_(5,0,w('74.2','single')-.1,.3,330,1120),lab('CARRIES IN A REAL NFL GAME',1300,w('74.2','carry')-.05,50)],tr='flash')
