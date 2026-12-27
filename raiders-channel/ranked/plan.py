# plan.py: builds the voice track + word times from the chosen takes, then the scene list SC
import json, os, re, difflib, numpy as np, scipy.io.wavfile as wf
from eng import *
import eng
S_={**json.load(open(D+'yt_a.json')),**json.load(open(D+'yt_b.json'))}
def P(name,k,i,box=None): PH[name]=(D+S_[k]['f'][i],box)
P('b_hand','burrow_hands',0,(0,0,1280,526)); P('b_throw','burrow',12); P('b_sb','burrow',8,(520,0,1280,720)); P('b_press','burrow_sb',5,(200,40,1200,600)); P('tape','combine',0,(0,0,1280,470)); P('qbcomb','combine',6,(0,0,880,720))
P('m_rings','mahomes',4,(560,0,1280,720)); P('m_sb','mahomes',0); P('snow','allen',8)
P('c_hands','campbell_draft',14,(0,0,1280,560)); P('c_draft','campbell_draft',8,(395,0,1280,512)); P('c_sb1','campbell',11); P('c_sb2','campbell',12); P('sea','campbell_sb',0); P('c_face','campbell_sb',4,(650,70,1240,440)); P('armtape','combine',4,(0,0,1280,500))
P('g_sack','garrett',3); P('g_int','garrett',6); P('g_up','garrett',8,(330,0,1280,565)); P('g_rams','garms',12); P('g_run','garrett2',4)
P('e_jump','evans',12,(100,90,940,650)); P('e_reach','evans',7); P('e_over','evans',3); P('e_ez','evans',10); P('e_line','evans2',7); P('e_yell','evans2',12); P('e_low','evans',12,(40,70,1160,700)); P('e_td','evans',11,(170,50,1010,610)); P('p_rice','rice',8); P('e_team','evans2',4)
P('j_418','jefferson',9); P('j_catch','jefferson',8); P('j_fall','jefferson',0); P('j_ball','jefjump',12); P('j_down','jefferson',3); P('j_two','jefferson',4,(300,0,1280,500)); P('j_look','jefferson',10)
P('h_run','henry',4,(640,0,1280,720)); P('h_2k','henry',6); P('h_stiff','henry2',4,(150,0,1270,530)); P('h_arm','henry2',8); P('h_gone','henry2',11); P('h_ravens','henry3',12,(640,60,1270,640)); P('n_back','henry2',10)
P('jm_line','mailata',4); P('jm_rug','rugby',4,(0,80,1280,680)); P('jm_rug2','rugby',7,(0,80,1280,680)); P('jm_ring','mailata3',5,(0,0,1190,640)); P('jm_conf','mailata',3); P('jm_blk','mailata',13); P('jm_cam','mailata2',1)
P('v_bend','mbend',8,(0,0,900,720)); P('v_edge','miller2',4); P('v_strip','miller',0,(110,0,1280,470)); P('v_sack','miller',4,(300,0,1280,495)); P('v_ball','miller',12,(280,0,1280,440)); P('v_mvp','miller3',9); P('v_grin','miller3',11); P('v_rgiii','miller3',13)
P('s_jump','saqjump',0,(532,98,1158,556)); P('s_air','saquon',7,(0,14,1280,700)); P('s_tv','saquon',0,(0,0,1200,640)); P('s_smile','saquon2',9); P('s_dal','saquon2',14); P('s_run','saquon2',0); P('s_snow','saquon3',7); P('g_comb','gcomb',0,(560,0,1280,560)); P('g_40','gcomb2',2,(0,60,1280,560)); P('g_dunk','gcomb2',12); P('g_dl','gcomb',10)
P('t_peace','hill3',11); P('t_away','hill',0); P('t_nyg','hill',5,(0,0,1280,560)); P('t_was','hill3',8); P('t_lac','hspeed',4,(330,0,1280,720)); P('t_wave','hill2',6,(352,0,1280,720)); P('t_star','hret',12); P('t_deep','hill3',6,(0,0,1280,560)); P('r_40','ross',5,(330,0,1280,540)); P('r_go','ross',6); P('r_face','ross',1); P('r_pick','roster',4); P('m_pick','mahdraft',10,(0,0,1280,620)); P('r_drop','ross2',2); P('w_run','worthy',0); P('t_cov','hill3',5,(0,0,1280,560))
LN={k:t for k,t,_ in json.load(open(D+'lines.json'))}; ORDER=list(LN)
PICK=json.load(open(D+'pick.json')) if os.path.exists(D+'pick.json') else {}
GAP=lambda k,n: .40 if n and n[0]!=k[0] else .15
norm=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
NUM=dict(zero='0',one='1',two='2',three='3',four='4',five='5',six='6',seven='7',eight='8',nine='9',eleven='11',eighteen='18',twenty='20',fifty='50',hundred='100',thousand='000',fourth='4th',eighths='8ths',thirtyfour='34',thirtytwo='32',thirtyfive='35',twentythree='23',twentyfour='24',twentytwo='22',fortyone='41',fortyseven='47',seventytwo='72',sixtyfive='65',mylahtah='mailata',saykwon='saquon',saekwon='saquon',milata='mailata',miles='myles',burrow='burrow')
canon=lambda w:NUM.get(norm(w),norm(w))
TEMPO=1.08
def stretch(a,r):
    import subprocess
    p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(r),'-ac','1','-i','-','-af',f'atempo={TEMPO}','-f','f32le','-'],input=a.tobytes(),capture_output=True); return np.frombuffer(p.stdout,np.float32).copy()
def build():
    tm=json.load(open(D+'words.json')); SR=24000; out=[np.zeros(int(.12*SR),np.float32)]; T=.12; W_={}; SP_={}
    for i,k in enumerate(ORDER):
        f=f'{k}_s{PICK.get(k,17)}'; r,a=wf.read(f'{D}vo/{f}.wav'); a=a.astype(np.float32)/(32768 if a.dtype==np.int16 else 1); ws=tm[f]
        a0=max(0,ws[0][1]-.06); a1=min(len(a)/r,ws[-1][2]+.16); a=a[int(a0*r):int(a1*r)].copy(); n=int(.012*r); a[:n]*=np.linspace(0,1,n); n=int(.05*r); a[-n:]*=np.linspace(1,0,n); a=stretch(a,r); a*=.10/max(1e-4,np.sqrt((a**2).mean()))
        toks=[norm(x) for x in LN[k].split()]; got=[canon(w[0]) for w in ws]; t=[None]*len(toks)
        for m in difflib.SequenceMatcher(None,[canon(x) for x in toks],got,autojunk=False).get_matching_blocks():
            for q in range(m.size): t[m.a+q]=ws[m.b+q][1]
        kn=[(q,v) for q,v in enumerate(t) if v is not None]; kn=[(-1,ws[0][1]-.01)]*(not kn or kn[0][0]>0)+kn+[(len(toks),ws[-1][2])]
        t=np.interp(range(len(toks)),[q for q,_ in kn],[v for _,v in kn]); W_[k]=[(toks[q],T+(t[q]-a0)/TEMPO) for q in range(len(toks))]; SP_[k]=(T,T+len(a)/r); out.append(a); T+=len(a)/r
        g=GAP(k,ORDER[i+1]) if i+1<len(ORDER) else 0; out.append(np.zeros(int(g*SR),np.float32)); T+=g
    return np.concatenate(out),W_,SP_
def scenes(WT,SP2,END):
    def at(k,w=None,n=0,d=0):
        if w is None: return SP2[k][0]+d
        c=[t for x,t in WT[k] if x==norm(w)]; assert len(c)>n,(k,w,WT[k]); return c[n]+d
    def say(k,txt):   # "LINE ONE|LINE *TWO*"; word@spoken overrides the match
        toks=WT[k]; i=0; last=toks[0][1]; out=[]
        for ln in txt.split('|'):
            L=[]
            for w in ln.split():
                red=w.startswith('*'); w=w.strip('*'); w,_,o=w.partition('@'); key=norm(o or w); j=next((q for q in range(i,len(toks)) if toks[q][0]==key),None)
                if j is None and o: j=next((q for q in range(len(toks)) if toks[q][0]==key),None)
                if j is not None: last=toks[j][1]; i=j+1
                else: last+=.09
                L.append((w,last,red))
            out.append(L)
        return out
    SC=[]
    def sc(t,*e): SC.append((t,[x for x in e if x is not None]))
    def tx(k,s,cx,cy,size,**kw): return Text(say(k,s),cx,cy,size,**kw)
    def pic(n,w,cx,cy,rot,t,cap=None,red=False,**kw): return Pic(card(n,w,cap,red),cx,cy,rot,t-.08,**kw)
    def cut(n,h,cx,t,side=-1,base=H+6,**kw):
        s=cutout(n,h,**{k:v for k,v in kw.items() if k in('gray','flip')}); return Pic(s,cx,base-h/2,0,t-.08,frm=(side*260,0),drift=(-side*10,0),zoom=.0,dur=3)
    def title(n,k,c,h,cx,side,txt,tcx,size=150):
        t=at(k); ts=say(k,txt); return sc(t,cut(c,h,cx,t,side),Text(ts,tcx,455,size,maxw=880),Pop(chip(f'#{n}',84),tcx,740,at(k,LN[k].split()[1])))
    # ---------- INTRO
    heads=['burrow','campbell','garrett','evans','rice','jefferson','henry','mailata','mahomes','miller','saquon','hill','worthy','ross']
    def tile(n,s,gray=False,dark=False):
        def mk():
            im=src(n); a=im.getchannel('A'); bb=HEAD[n]; s2=bb[2]; q=im.crop((int(bb[0]-s2/2),int(bb[1]-s2/2),int(bb[0]+s2/2),int(bb[1]+s2/2))).resize((s,s),Image.LANCZOS)
            if gray: al=q.getchannel('A'); q=q.convert('L').convert('RGBA'); q.putalpha(al)
            if dark: al=q.getchannel('A'); q=Image.new('RGBA',q.size,(26,26,28,255)); q.putalpha(al)
            C=Image.new('RGBA',(s,s),(0,0,0,0)); m=Image.new('L',(s*2,s*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,s*2-1,s*2-1),int(s*.16),fill=255); m=m.resize((s,s),Image.LANCZOS); C.paste(Image.new('RGBA',(s,s),(229,230,232,255)),(0,0),m); C.alpha_composite(q); C.putalpha(Image.fromarray(np.minimum(np.asarray(C.getchannel('A')),np.asarray(m)))); return pm(C)
        return cached(('tile',n,s,gray,dark),mk)
    t0=0
    def rows(F,t,op,dy):
        s=212; st=s+26; e=ease((t+.25)/.6)
        for r,(y,d) in enumerate(((150,-1),(H-150,1))):
            for i in range(28):
                x=((i*st+d*t*190+r*90)%(st*14))-st*1.5
                if -s<x<W+s and i<14: blit(F,tile(heads[(i+r*5)%14],s),x,y+dy+(1-e)*(-260 if r==0 else 260),1,0,op)
    sc(t0,Fn(rows),tx('I1','EVERY PHYSICAL ADVANTAGE|*IN *THE *NFL, *RANKED.',W/2,H/2,124,maxw=1720))
    eight=[('burrow','BIG HANDS'),('garrett','LONG ARMS'),('evans','HEIGHT'),('jefferson','JUMPING'),('henry','SIZE'),('miller','BEND'),('saquon','EXPLOSIVE'),('hill','???')]
    tA=at('I1','from'); tB=at('I1','breaks'); tC=at('I2')
    def line(F,t,op,dy):
        u=(t-tA)/(tC-tA+.4); x=u*9.2; sx=440; cam=min(max(x-1.0,0),4.9)*sx; ys=540
        pts=[]
        for q in np.linspace(0,min(x,7),160):
            f=q%1; pts.append((300+q*sx-cam,ys-215+70*math.sin(math.pi*f)+dy))
        for i,(n,l) in enumerate(eight):
            if x<i-.35 and x<i-1.6: continue
            X=300+i*sx-cam
            if not -300<X<W+300: continue
            on=x>=i-.05; blit(F,tile(n,330,not on and i<7,i==7),X,ys+dy,1 if not on else 1+.05*math.sin(math.pi*min(1,(x-i+.05)*2.5)),0,op*(1 if on else .55))
            S=word(l,46,RED if on else (170,170,172)); blit(F,S,X,ys+222+dy,1,0,op); S=word(f'#{8-i}',46,BLK if on else (170,170,172)); blit(F,S,X,ys+282+dy,1,0,op)
        if len(pts)>1 and op>.5:
            cv2.polylines(F,[np.int32(np.float32(pts)*16)],False,tuple(map(float,RED)),9,cv2.LINE_AA,4)
            for i in range(int(min(x,7))+1): cv2.circle(F,(int(300+i*sx-cam),int(ys-215+dy)),13,tuple(map(float,RED)),-1,cv2.LINE_AA)
    sc(tA,Fn(line),tx('I1','BARELY *MATTERS',W/2,130,96))
    SC[-1][1][-1].items=[x for x in SC[-1][1][-1].items]
    sc(tB-.25,Fn(line),tx('I1','BREAKS THE *WHOLE *GAME',W/2,130,96))
    sc(tC,tx('I2',"SOMEBODY'S GOING|TO BE *MAD|ABOUT *#1@number",W/2,H/2,150))
    # ---------- 8 HANDS
    title(8,'A1','burrow',1010,1480,1,'BIG|*HANDS.',500,190)
    sc(at('A2'),pic('qbcomb',820,560,560,-2,at('A2'),'EVERY YEAR'),pic('tape',860,1390,600,2,at('A2','measure'),"MEASURE THEIR HANDS",True))
    sc(at('A2','under'),Pop(cached('u9',lambda:word('UNDER 9"',300,RED)),W/2,430,at('A2','under')),tx('A2','SCOUTS START TO *PANIC.',W/2,720,104))
    sc(at('A3'),tx('A3','JOE|*BURROW',410,390,140,maxw=640),Pop(cached('n9',lambda:pm(pill('EXACTLY 9"',False,84))),410,690,at('A3','exactly')),pic('b_hand',1040,1345,540,1.6,at('A3')),Mark('o',(985,600,150,140,8),at('A3','nine'),.4,th=10))
    sc(at('A3','he'),tx('A3','HE JOKED HE WAS|*CONSIDERING *RETIREMENT',W/2,170,92,maxw=1700),pic('b_press',980,960,690,-1.4,at('A3','joked'),'"MY TINY HANDS"'))
    sc(at('A4'),pic('b_sb',800,1380,540,2,at('A4')),tx('A4','TWO YEARS|LATER,',480,350,120),tx('A4','*SUPER|*BOWL.',480,680,170))
    sc(at('A5'),pic('m_rings',840,560,545,-2,at('A5')),tx('A5','PATRICK|*MAHOMES?',1450,250,120,maxw=740),Pop(cached('n914',lambda:pm(pill('9 1/4"',False,110))),1430,520,at('A5','nine')),tx('A5','*3@three *RINGS.',1430,790,150))
    sc(at('A6'),pic('snow',1060,600,520,-1.6,at('A6'),'HELPS IN THE COLD'),tx('A6',"BUT THEY'RE|*LAST|FOR A *REASON.",1540,520,112,maxw=650))
    # ---------- 7 ARMS
    title(7,'B1','garrett',1060,420,-1,'LONG|*ARMS.',1330,190)
    sc(at('B2'),pic('c_hands',1240,W/2,440,-1.2,at('B2')),tx('B2','HANDS ON YOU FIRST| USUALLY *WINS.',W/2,890,104,maxw=1500))
    sc(at('B3'),pic('armtape',940,1370,520,1.6,at('B3')),tx('B3','TEAMS WANT',440,330,86),tx('B3','*34"@thirty-four',440,530,260),tx('B3','ARMS@inches',440,740,96))
    sc(at('B3','Will'),cut('campbell',1000,440,at('B3','Will')),tx('B3','WILL|CAMPBELL',1310,270,130),tx('B3','*32@thirty-two *5/8"@five',1310,560,190,maxw=900),tx('B3','ARMS@eighths',1310,730,90))
    sc(at('B3','patriots'),pic('c_draft',980,620,540,-1.6,at('B3','patriots')),tx('B3','*4TH@fourth',1500,430,200),tx('B3','OVERALL|ANYWAY.',1500,670,104,maxw=700))
    sc(at('B4'),pic('sea',900,560,520,-2,at('B4'),'THEN THE SUPER BOWL'),pic('c_sb1',860,1370,590,2,at('B4','super'),'#66',True),Mark('o',(1282,565,75,95,0),at('B4','super',d=.45),.35))
    sc(at('B4','he'),pic('c_face',880,1390,520,1.8,at('B4','he')),tx('B4','*14@fourteen',470,370,330),tx('B4','PRESSURES',470,610,104),tx('B4','MOST IN ANY GAME|ALL SEASON',470,790,62,maxw=800))
    sc(at('B5'),pic('g_int',960,1370,520,1.6,at('B5')),tx('B5','MYLES|*GARRETT',440,290,130,maxw=740),tx('B5','*35"+@thirty-five',440,580,210,maxw=720),tx('B5','ARMS@inches',440,760,90))
    sc(at('B5','last'),pic('g_up',980,1370,520,1.6,at('B5','last')),tx('B5','*23@twenty-three',450,380,360),tx('B5','SACKS.',450,640,130))
    sc(at('B5','nobody'),tx('B5','NOBODY HAS|*EVER|*HAD *MORE.',W/2,H/2,170))
    # ---------- 6 HEIGHT
    title(6,'C1','evans',960,1370,1,'*HEIGHT.',470,170)
    sc(at('C2'),pic('e_team',960,1370,520,1.6,at('C2')),tx('C2','MIKE|*EVANS',440,330,150),Pop(cached('n65',lambda:pm(pill("6'5\"",False,130))),440,680,at('C2','six')))
    sc(at('C2','you'),pic('e_over',900,545,500,-2,at('C2','you'),'COVERED PERFECTLY'),pic('e_td',900,1380,590,2,at('C2','just'),'STILL CATCHES IT',True))
    sc(at('C3'),pic('e_line',960,1370,520,1.8,at('C3')),tx('C3','*11@eleven',440,320,310),tx('C3','STRAIGHT|1,000@thousand YARD|SEASONS',440,680,92,maxw=740))
    sc(at('C3','that'),pic('p_rice',1060,W/2+330,520,1.4,at('C3','that')),tx('C3','TIED|*JERRY|*RICE.',395,520,150,maxw=590))
    sc(at('C4'),pic('e_reach',1040,W/2-350,520,-1.4,at('C4')),tx('C4','BIGGER|*TARGET',1520,500,130,maxw=640))
    sc(at('C4','nobody'),pic('e_low',1080,W/2,400,1.2,at('C4','nobody')),tx('C4','NOBODY TACKLES A TALL GUY *UP *HIGH.',W/2,820,84,maxw=1700),tx('C4','THEY ALL GO FOR HIS *LEGS.',W/2,945,84,maxw=1700))
    # ---------- 5 JUMP
    title(5,'D1','jefferson',1010,520,-1,'*JUMPING.',1400,150)
    sc(at('D2'),tx('D2',"YOU DON'T HAVE TO BE TALL",W/2,350,112,maxw=1700),tx('D2','IF YOU CAN PLAY|*ABOVE *EVERYBODY.',W/2,650,150,maxw=1700))
    sc(at('D3'),pic('j_418',1240,W/2,450,-1.2,at('D3')),Pop(chip('4TH & 18',110),W/2,890,at('D3','fourth')))
    sc(at('D3','the'),pic('j_look',960,560,520,-1.6,at('D3','the')),tx('D3','NEED A|*MIRACLE.',1500,520,130,maxw=700))
    sc(at('D4'),pic('j_catch',1400,W/2,520,1,at('D4'),dur=2.2,zoom=.03),Mark('o',(805,175,125,105,0),at('D4','one',d=-.1),.4,th=11),Pop(chip('ONE HAND',84),W/2,965,at('D4','one')))
    sc(at('D4','thirty-two'),pic('j_fall',1000,1380,520,1.6,at('D4','thirty-two')),tx('D4','*32@thirty-two',460,340,320),tx('D4','YARDS.',460,560,120),tx('D4','WON IN *OVERTIME.',440,760,78,maxw=720))
    sc(at('D5'),tx('D5','HEIGHT ONLY TELLS YOU|HOW TALL A GUY IS',W/2,330,104),tx('D5','*STANDING *STILL.',W/2,620,190,maxw=1700))
    sc(at('D5','and'),pic('j_two',1160,W/2,440,-1.2,at('D5','and')),tx('D5',"NOBODY'S@nobody STANDING *STILL.",W/2,905,100,maxw=1700))
    # ---------- 4 SIZE
    title(4,'E1','mailata',1010,1460,1,'SIZE &@and|*STRENGTH.',480,140)
    sc(at('E2'),cut('henry',1030,420,at('E2')),tx('E2','DERRICK|*HENRY',1310,280,150),Pop(cached('63',lambda:pm(pill("6'3\"",False,104))),1000,620,at('E2','six')),Pop(chip('247 LBS',104),1490,620,at('E2','two')))
    sc(at('E2','thats'),tx('E2',"THAT'S A *LINEBACKER.",W/2,120,112),pic('h_run',640,W/2,610,-1.4,at('E2','and'),'AND THEY HAND HIM THE BALL',True))
    sc(at('E3'),pic('h_2k',980,1370,520,1.6,at('E3')),tx('E3','*2,000+@over',440,420,220,maxw=730),tx('E3','RUSHING YARDS@yards',440,600,80,maxw=720),tx('E3','IN 2020@twenty',440,715,80))
    sc(at('E3','and'),pic('h_stiff',1440,W/2,480,1,at('E3','and'),dur=2.2,zoom=.07),tx('E3','HIS *LITTLE *COUSINS.',W/2,960,96))
    sc(at('E4'),pic('jm_line',960,1370,520,1.6,at('E4')),tx('E4','JORDAN|*MAILATA@my-lah-tah',440,320,140,maxw=730),Pop(cached('68',lambda:pm(pill("6'8\"",False,78))),230,640,at('E4','six')),Pop(chip('365 LBS',78),600,640,at('E4','three')))
    sc(at('E4','he'),pic('jm_rug',900,550,480,-2,at('E4','he'),'HE PLAYED RUGBY'),pic('jm_rug2',900,1380,600,2,at('E4','down'),'NEVER PLAYED FOOTBALL',True))
    sc(at('E5'),pic('jm_ring',1000,580,520,-1.6,at('E5')),tx('E5','SUPER BOWL|*RING.',1500,520,130,maxw=720))
    sc(at('E5','sometimes'),tx('E5',"SOMETIMES YOU'RE JUST",W/2,360,110),tx('E5','*BIGGER|THAN THE PROBLEM.',W/2,660,160,maxw=1700))
    # ---------- 3 FLEX
    title(3,'F1','miller',1030,460,-1,'*FLEXIBILITY.',1400,130)
    sc(at('F1','and'),tx('F1','AND NOBODY EVER|TALKS ABOUT|*THIS *ONE.',W/2,H/2,150))
    sc(at('F2'),pic('v_edge',960,560,470,-1.8,at('F2'),"DON'T JUST RUN AROUND"),pic('v_bend',760,1430,600,2,at('F2','bend'),'THEY BEND AROUND YOU',True))
    sc(at('F3'),pic('v_bend',1000,1340,540,1.4,at('F3'),dur=4),tx('F3','VON|*MILLER',420,300,160),Mark('>',(1080,900,1580,860,-.28),at('F3','corner'),.6,th=13),tx('F3','SO *LOW',420,620,140))
    sc(at('F3','and'),pic('v_rgiii',1160,W/2,430,-1.2,at('F3','and')),tx('F3','HE NEVER *SLOWED *DOWN.',W/2,910,110,maxw=1700))
    sc(at('F4'),pic('v_strip',1500,W/2,480,-1,at('F4'),dur=2.0,zoom=.06),Pop(chip('SUPER BOWL 50',96),W/2,930,at('F4')),Mark('o',(1030,650,95,108,0),at('F4','fifty'),.4,th=11))
    sc(at('F4','two'),pic('v_mvp',960,1390,520,1.8,at('F4','two')),tx('F4','*2.5@two SACKS',440,250,106,maxw=730),tx('F4','*2@two FORCED@forced FUMBLES',440,440,84,maxw=730),tx('F4','*MVP.',440,710,270,maxw=730))
    SC[-1][1][2].items=[(w,at('F4','two',1)-.02+(q*.18),r,z,x,b) for q,(w,_,r,z,x,b) in enumerate(SC[-1][1][2].items)]
    sc(at('F5'),tx('F5','YOU CAN BE AS|*STRONG AS YOU WANT.',W/2,H/2,150,maxw=1700))
    sc(at('F5','you',2),pic('v_sack',1160,W/2,430,1.2,at('F5','you',2)),tx('F5',"YOU CAN'T@cant BLOCK A GUY|YOU CAN'T@cant *TOUCH.",W/2,900,92,maxw=1600))
    # ---------- 2 EXPLOSIVE
    title(2,'G1','saquon',900,1440,1,'*EXPLOSIVENESS.',500,130)
    sc(at('G1','zero'),tx('G1','0@zero TO *100@hundred',W/2,430,260,maxw=1700),tx('G1','IN *ONE *STEP.',W/2,730,130))
    sc(at('G2'),pic('s_tv',940,560,480,-1.8,at('G2'),'CAUGHT A PASS'),pic('s_air',940,1380,610,1.8,at('G2','jumped'),'JUMPED OVER A GUY',True))
    sc(at('G2','backwards'),pic('s_jump',1000,W/2,435,-1,at('G2','backwards'),dur=2,zoom=.04),tx('G2','*BACKWARDS.@backwards',W/2,955,150))
    SC[-1][1][-1].items=[(w,at('G2','backwards',1),r,z,x,b) for w,_,r,z,x,b in SC[-1][1][-1].items]
    sc(at('G3'),pic('s_dal',980,1370,520,1.6,at('G3')),tx('G3','THAT SAME YEAR',440,300,72,maxw=720),tx('G3','*2,005@thousand',440,490,220,maxw=730),tx('G3','RUSHING@five YARDS.',440,670,84,maxw=720))
    sc(at('G4'),pic('g_comb',900,1390,520,1.8,at('G4')),tx('G4','REMEMBER|MYLES|*GARRETT?',460,520,140,maxw=760))
    sc(at('G4','at'),pic('g_dl',940,1380,520,-1.6,at('G4','at'),'AT THE COMBINE'),Pop(cached('272',lambda:pm(pill('272 LBS',False,120))),450,270,at('G4','two')),tx('G4','*41"@forty-one',450,540,270,maxw=760),tx('G4','VERTICAL@inches',450,760,100))
    sc(at('G4','thats'),pic('g_dunk',940,560,520,-1.8,at('G4','thats')),tx('G4',"THAT'S|*NOT|*FAIR.",1470,520,190,maxw=780))
    # ---------- 1 SPEED
    title(1,'H1','hill',1040,560,-1,'*SPEED.',1430,200)
    sc(at('H2'),pic('t_wave',850,500,520,-2,at('H2')),tx('H2','*23.24@twenty-three',1440,400,230,maxw=840),tx('H2','MILES AN HOUR',1440,590,90,maxw=780),tx('H2','IN A *REAL *GAME.',1440,750,84,maxw=780))
    sc(at('H2','since'),pic('t_away',1180,W/2,430,1,at('H2','since')),tx('H2',"NOBODY'S@nobodys BEEN CLOCKED|*FASTER *WITH *THE *BALL.",W/2,895,94,maxw=1600))
    sc(at('H2','and'),tx('H2',"AND THE PLAY|*DIDN'T *EVEN *COUNT.",W/2,H/2,150,maxw=1700))
    sc(at('H3'),tx('H3',"SPEED BY ITSELF|*ISN'T *ENOUGH.",W/2,H/2,160,maxw=1700))
    sc(at('H3','john'),pic('r_40',980,1370,520,1.6,at('H3','john')),tx('H3','JOHN|*ROSS',440,320,170),tx('H3','*4.22@four',440,650,220),tx('H3','40-YARD@two DASH',440,830,74))
    sc(at('H3','and'),pic('r_pick',880,545,480,-2,at('H3','and'),'PICK 9'),pic('m_pick',880,1385,600,2,at('H3','patrick'),'PICK 10',True))
    sc(at('H3','he'),pic('r_drop',960,560,520,-1.8,at('H3','he')),tx('H3','*11@eleven',1480,400,300),tx('H3','CAREER TOUCHDOWNS',1480,630,80,maxw=760))
    sc(at('H4'),pic('t_lac',900,560,520,-1.8,at('H4')),tx('H4','BUT WHEN THE|FAST GUY CAN|*ACTUALLY *PLAY?',1470,520,104,maxw=740))
    sc(at('H4','the',1),pic('t_deep',1160,W/2,410,1.2,at('H4','the',1)),tx('H4','THE WHOLE DEFENSE *BACKS *UP',W/2,830,90,maxw=1700),tx('H4','EVERYBODY ELSE GETS *OPEN',W/2,945,90,maxw=1700))
    sc(at('H5'),pic('t_star',860,1430,540,1.8,at('H5'),dur=5),tx('H5','YOU CAN TEACH|A ROUTE.',500,220,92,maxw=880),tx('H5','YOU CAN TEACH|A BLOCK.',500,470,92,maxw=880),tx('H5',"*YOU *CAN'T@cant|*TEACH *THAT.",500,790,130,maxw=900))
    SC[-1][1][2].items=[(w,at('H5','you',1)+q*.13,r,z,x,b) for q,(w,_,r,z,x,b) in enumerate(SC[-1][1][2].items)]
    SC[-1][1][3].items=[(w,at('H5','you',2)+q*.16,r,z,x,b) for q,(w,_,r,z,x,b) in enumerate(SC[-1][1][3].items)]
    # ---------- END
    sc(at('O1'),tx('O1',"THAT'S MY LIST.",W/2,H/2,170))
    to=at('O1','and'); sc(to,cut('henry',980,300,to,-1),cut('hill',800,1580,at('O1','beats'),1),tx('O1','SIZE|BEATS|*SPEED?',860,400,150,maxw=620),tx('O1','TELL ME|WHY.',860,810,100,maxw=620))
    return SC
HEAD={}
try: HEAD.update({k:tuple(v) for k,v in json.load(open(D+'head.json')).items()})
except Exception: pass
