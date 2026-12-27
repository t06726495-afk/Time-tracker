# photos.py: name -> (set, index, crop box in source pixels)
import json,os
B=os.path.dirname(os.path.abspath(__file__))+'/../'
S={}
for f in 'abcd': S.update(json.load(open(B+f'yt_{f}.json')))
P=dict(
hurdle=('bk1',4,(520,0,1180,720)), stiff=('henry2',4,(150,0,1010,530)), jcatch=('jf1',0,(180,0,800,640)), strip=('miller',0,(330,0,1240,470)), hface=('hs1',10,(520,0,1240,720)),
bhand=('burrow_hands',0,(0,40,400,526)), bface=('burrow_hands',0,(560,0,1200,526)), tape=('combine',0,(150,0,1000,470)), qb=('combine',6,(40,0,700,720)), bjoke=('bu1',11,(345,0,1080,720)), bthrow=('burrow',12,(150,0,850,720)), rings=('mahomes',4,(560,0,1200,720)), msb=('mahomes',0,(430,0,1010,720)),
trench=('campbell_draft',14,(280,0,960,560)), cface=('campbell_sb',4,(650,70,1240,440)), csb1=('campbell',11,(280,80,1160,640)), csb2=('campbell',12,(60,40,1000,640)), sea=('campbell_sb',0,(380,60,1080,720)), gsack=('garrett',3,(420,60,1100,660)), gup=('garrett',8,(480,0,1130,565)), grun=('garrett2',4,(400,0,960,720)), gsmile=('ga2',9,(660,0,1280,720)), gtackle=('garms',12,(500,0,1080,720)),
ehand=('ev3',12,(430,0,1230,720)), eover=('evans',3,(400,0,960,720)), eport=('ev2',0,(330,0,1010,720)), elow=('evans',12,(180,60,920,690)), rice=('rice',8,(250,0,1130,720)),
jball=('jefjump',12,(0,0,800,720)), j418=('jefferson',9,(230,100,1150,640)), jthrow=('jf3',8,(230,60,1080,640)), jlook=('jefferson',10,(420,0,1040,620)), jleap=('jefjump',4,None),
hrun=('henry',4,(640,0,1220,720)), harm=('henry2',8,(60,0,880,720)), hgone=('henry2',11,(350,20,1100,680)), h1=('nm2',2,(330,120,960,640)), hrav=('dh2',0,(330,0,1010,720)), mline=('mailata',4,(280,0,960,720)), mwhite=('ml1',1,(330,0,1000,720)), mrug=('rugby',4,(300,80,1080,680)), mring=('mailata3',5,(420,0,1100,640)), mconf=('mailata',3,(60,0,800,720)), mpan=('ml1',6,(430,140,1130,700)),
vbend=('mbend',8,(230,0,900,720)), vedge=('miller2',4,(330,0,1060,720)), vball=('miller',12,(420,0,1080,440)), vsack=('miller',4,(300,0,960,495)), vmvp=('miller3',9,(420,0,1060,720)), vgrin=('miller3',11,(420,0,1100,720)),
scatch=('bk1',1,(560,200,1100,640)), sspin=('sq1',6,(80,40,780,640)), sair=('sq1',0,(240,40,980,650)), srun=('saquon2',0,(330,0,1130,720)), sdal=('saquon2',14,(300,0,1000,720)), scool=('sq2',7,(60,0,590,720)), gcomb=('gcomb',0,(560,0,1130,560)), gdunk=('gcomb2',12,(430,0,1110,720)), gdl=('gcomb',10,(300,0,1140,720)),
hstar=('hret',12,(220,0,860,720)), haway=('hill',0,(200,0,860,720)), hrun2=('hr1',4,(560,0,1060,720)), hcov=('hs2',19,(330,60,1030,720)), rface=('jr1',4,(180,0,900,720)), rgo=('ross',6,(330,60,980,720)), rpick=('roster',4,(600,0,1270,720)), mpick=('mahdraft',10,(0,0,420,600)), rdrop=('ross2',2,(300,60,1000,720)), hcatch=('wa1',0,(620,0,1270,720)), mdown=('wa6',5,(300,0,1060,612)), sbdef=('wa1',12,(330,60,1050,720)), champ=('wa5',1,(330,0,1200,720)), kelce=('wa6',8,(620,0,1270,720)), mroar=('wa3',4,(620,0,1270,720)), hpeace=('hill3',11,(200,60,1100,720)), mill=('wa4',4,(640,0,1230,720)))
def path(n): s,i,b=P[n]; return B+S[s]['f'][i],b
