# ed.py: Jeanty Reel. python3 ed.py part k n | sheet t t t ... | cover
import sys,subprocess
from gs import *
TL=json.load(open('tl.json')); AT=TL['at']; END=TL['end']; WD=TL['words']; N=int(END*FPS)
SIL=(205,212,220); RED=(255,48,48); GOLD=(255,214,0)
TR=dict(den11=[(0,460,560),(.6,765,600),(1.2,830,440),(1.8,885,520),(2.4,925,420),(3.2,1015,460),(4,975,460),(5,955,540),(6,1010,420),(6.5,1010,440)],
 den15=[(0,760,530),(.5,770,560),(.9,755,540),(1.3,760,520),(1.7,725,500),(2.1,760,470),(2.5,770,470),(3.1,760,500)],
 ten=[(0,1010,480),(.4,1000,480),(.8,950,470),(1.2,880,440),(1.6,880,450),(2,935,460),(2.6,900,420),(3.2,880,460),(3.9,890,480)],
 sea=[(0,915,480),(.4,960,430),(.8,925,430),(1.1,885,460),(1.4,888,440),(1.7,894,450),(2,906,480),(2.4,890,520),(2.9,885,540)],
 ramstd=[(.4,1130,760),(.8,1010,700),(1.2,990,650),(1.6,890,690),(2,930,700),(2.5,1090,640),(3,1100,660),(3.6,1180,700)],
 mia=[(0,966,500),(.3,915,520),(.6,870,540),(.9,900,520),(1.2,960,520),(1.4,985,520),(2,1000,520)],
 rams=[(0,930,540),(.3,1100,540),(.6,1080,540),(.9,1008,540),(1.2,900,540),(1.4,800,540),(1.7,900,540),(1.9,950,540),(2.2,930,540)])
def smooth(n):
    def mk():
        a=np.array(TR[n],float); t=np.arange(0,a[-1,0]+.5,1/60); k=np.hanning(27); k/=k.sum(); return [np.convolve(np.pad(np.interp(t,a[:,0],a[:,i]),13,'edge'),k,'valid') for i in (1,2)]
    return memo(('sm',n),mk)
CAP={}
def raw(n,i):
    c=CAP.get(n)
    if c is None or c[1]>i or i-c[1]>40: v=cv2.VideoCapture(f'seg_{n}.mp4'); v.set(1,i); CAP[n]=c=[v,i-1,None]
    while c[1]<i:
        ok,f=c[0].read()
        if not ok: break
        c[1]+=1; c[2]=f
    return c[2]
VG=memo('vg',lambda:(lambda y:np.repeat(np.repeat(((1-.74*np.clip((y-1330)/330,0,1)-.55*np.clip((470-y)/470,0,1))*255).astype(np.uint8)[:,None,None],W,1),3,2))(np.arange(H,dtype=np.float32)))
def clip(n,s0,z0=1.,z1=1.06,gray=0,dark=1.,ty=.45):
    def f(F,t,u,d):
        i=int((s0+u)*60+.5); a=raw(n,i); X,Y=smooth(n); j=min(i,len(X)-1); z=(z0+(z1-z0)*u/d+.12*(1-ease(u/.3)))*H/1080
        x=min(max(X[j],W/2/z),1920-W/2/z); y=min(max(Y[j]+(0.5-ty)*H/z,H/2/z),1080-H/2/z)
        cv2.warpAffine(a,np.float32([[z,0,W/2-x*z],[0,z,H/2-y*z]]),(W,H),F,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        if gray: g=cv2.cvtColor(F,6); F[:]=cv2.merge((g,g,g))
        b=cv2.GaussianBlur(cv2.resize(F,(540,960),interpolation=3),(0,0),1.2); b=cv2.resize(b,(W,H)); cv2.addWeighted(F,1.35,b,-.35,0,F)   # light sharpen
        cv2.multiply(F,VG,F,1/255.*dark)
    return f
def plate2(F,t,u,d):   # dark silver plate with moving stripes
    P=memo('pl2',lambda:(lambda xx,yy:np.clip(np.dstack([14+30*np.exp(-((xx-540)/620)**2-((yy-860)/560)**2)+11*(((xx+yy*.35)%190)<70)*np.exp(-((yy-860)/700)**2)]*3)*np.array([1.08,1.,.96]),0,255).astype(np.uint8))(*np.meshgrid(np.arange(W+190,dtype=np.float32),np.arange(H,dtype=np.float32))))
    x=int(t*150)%190; F[:]=P[:,x:x+W]
# ---------- pieces
def receipt(txt,src,cy,t0,rot,w=930):
    def mk():
        q=2; f=font(58*q,'800'); f2=font(32*q,'800'); L=[];c=''
        for x in txt.split():
            if f.getlength(c+' '+x)>(w-90)*q: L.append(c); c=x
            else: c=(c+' '+x).strip()
        L.append(c); h=len(L)*70+112; im=Image.new('RGBA',((w+40)*q,(h+40)*q),(0,0,0,0)); s=Image.new('L',im.size,0); ImageDraw.Draw(s).rounded_rectangle((20*q,28*q,(w+20)*q,(h+28)*q),22*q,fill=200); im.putalpha(s.filter(ImageFilter.GaussianBlur(9*q))); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o); d.rounded_rectangle((20*q,20*q,(w+20)*q,(h+20)*q),22*q,fill=(246,246,243,255)); d.rectangle((20*q,44*q,32*q,(h-4)*q),fill=RED+(255,))
        for i,l in enumerate(L):
            x=62*q
            for wd in l.split(' '):
                if 'bust' in wd.lower(): d.rectangle((x-6*q,(38+70*i)*q,x+f.getlength(wd)+6*q,(104+70*i)*q),fill=(255,214,0,255))
                d.text((x,(44+70*i)*q),wd,font=f,fill=(16,16,20,255)); x+=f.getlength(wd+' ')
        d.text((62*q,(48+70*len(L)+14)*q),src,font=f2,fill=(110,112,120,255)); im.alpha_composite(o); return pm(im.resize((im.width//q,im.height//q),Image.LANCZOS))
    return pop(memo(('rc',txt),mk),540,cy,t0,1e9,rot)
GM=[('CLE','108',AT['g1']),('LAC','83',AT['g2']),('DEN','125',AT['g3']),('TEN','157',AT['g4'])]
def strip(t0):   # the last four games filling in along the top
    def f(F,t):
        k=ease((t-t0)/.3); blit(F,T('TOTAL YARDS, LAST 4 GAMES',46,WHT,False,stroke=6),540,232-60*(1-k),1,0,k)
        for i,(a,b,s) in enumerate(GM):
            on=t>=s; u=t-s; x=540+(i-1.5)*236; z=k*(1+.16*max(0,1-u/.25) if on else 1); new=on and (i==3 or t<GM[i+1][2])
            blit(F,box(220,176,22,(238,240,244) if new else (30,32,38),240,WHT if on else (92,96,106),4),x,360,z,0,k); blit(F,T(a,36,(90,94,104) if new else SIL,False,sh=0),x,310,z,0,k)
            blit(F,T(b if on else '–',86 if on else 70,(10,10,14) if new else WHT if on else (92,96,106),sh=0),x,382,z,0,k)
    return f
def game(num,where,split,t0):
    a=[count(0,num,t0,.32,lambda v:str(int(round(v))),460,WHT,540,800,glow=SIL,mw=900),slide(T('TOTAL YARDS',92,GOLD,stroke=8),540,1055,t0+.05,0,50),slide(T(where,60,WHT,False),540,1160,t0+.10,0,50),slide(T(split,52,SIL,False,800),540,1240,t0+.15,0,50)]
    return a
def over_(num,where,split,t0):   # the same numbers beside a live play
    return [tag(where,540,505,t0+.1,WHT,44,BLK,t0+1.75),slide(T(split,46,WHT,False,900,stroke=8),540,578,t0+.2,0,40,t0+1.75)]
def record(t0):
    M=2760.
    def f(F,t):
        u=t-t0
        blit(F,T('NEW RAIDERS RECORD',54,WHT,False,stroke=7),540,330,1,0,clamp(u/.15)); blit(F,T('TOTAL YARDS, FIRST 2 SEASONS',50,WHT,False,stroke=7),540,396,1,0,clamp(u/.15))
        for i,(n,v,s,c,y) in enumerate((('MARCUS ALLEN  1982-83',2702,.15,(150,156,168),560),('ASHTON JEANTY  2025-26',2760,.75,GOLD,800))):
            q=u-s
            if q<0: continue
            k=ease(q/.7); w=(v-2300)/460*840*k; blit(F,T(n,48,WHT,False,stroke=7),104,y-52,1,0,clamp(q/.12),0); rect(F,112,y,112+w,y+120,(0,0,0)); rect(F,112,y,112+max(0,w-6),y+112,c); blit(F,T(f'{int(v*k):,}',92,BLK,sh=0),140,y+58,1,0,1,0)
        blit(F,T('bars start at 2,300',30,SIL,False,700,stroke=4),112,952,1,0,clamp((u-.3)/.2),0)
    return f
def rank(t0):
    return [big('7TH',330,540,360,t0,WHT,SIL,900,-4),slide(T('IN THE NFL IN TOTAL YARDS',64,GOLD,False,stroke=8),540,555,t0+.35,0,50),slide(T('1,439 THIS SEASON',58,WHT,False,stroke=8),540,1290,t0+.5,0,50)]
big=lambda t,s,cx,cy,t0,c=WHT,g=None,mw=900,rot=0,t1=1e9,st=0,**kw:pop(T(t,fit(t,s,mw),c,glow=g,stroke=st,**kw),cx,cy,t0,t1,rot,big=True)
q=lambda k:AT[k]; w_=lambda k,n:[x for x in WD if x[3]==k][n][1]
lab=lambda s,t0,y=1300:slide(T(s,40,WHT,False,800,stroke=6),540,y,t0,0,30)
SH=[(0,clip('rams',.3,1.0,1.08,gray=1),[receipt('“Is Ashton Jeanty a Bust?”','HEADLINE, OCT 26, 2026',1052,-.5,-2),receipt('“…at this point is unfortunately a draft bust”','FAN POST ON X, OCT 26',1298,.55,1.5)],1),
 (1.93,clip('den11',1.05,1.0,1.12,ty=.52),[big('68-YARD TD',120,540,262,2.95,WHT,None,900,-3,6.2,st=13),slide(T('AT DENVER, WEEK 11',46,GOLD,False,stroke=7),540,358,3.15,0,40,6.2)],1),
 (7.48,plate2,[strip(7.48),big('LAST 4',260,540,800,7.5,WHT,SIL),big('GAMES',260,540,1040,7.75,GOLD)],0),
 (q('g1')-.03,plate2,[strip(0)]+game(108,'AT CLEVELAND, WEEK 12','42 RUSHING + 66 RECEIVING',q('g1')),0),
 (q('g2')-.03,plate2,[strip(0)]+game(83,'VS CHARGERS, WEEK 14','54 RUSHING + 29 RECEIVING',q('g2')),0),
 (10.37,clip('den15',.1,1.12,1.22,ty=.56),[strip(0)]+over_(125,'VS DENVER, WEEK 15','39 RUSHING + 86 RECEIVING',10.42),1),
 (13.10,clip('ten',.6,1.10,1.12,ty=.56),[strip(0)]+over_(157,'VS TITANS, WEEK 16','101 RUSHING + 56 RECEIVING',13.15),1),
 (16.35,clip('sea',0,1.12,1.2,dark=.72,ty=.55),rank(16.4)+[likesub(16.75,17.3,17.75,cx=540,cy=1480,k=.80,dy=200),upto(lab('VS SEATTLE, WEEK 10',16.5,1366),0,99)],0),
 (18.85,clip('ramstd',.75,1.10,1.14,dark=.55,ty=.6),[record(18.9)],1),
 (21.85,clip('mia',.25,1.18,1.36,ty=.40),[],0),
 (23.12,clip('rams',.55,1.0,1.06),[likesub(23.15,w_('like',0),w_('like',2),cx=540,cy=1300,k=.95),slide(T('IF YOU NEVER DOUBTED HIM',58,WHT,False,stroke=9),540,1440,23.3,0,40)],0)]
ST=[big('STILL A BUST?',190,540,1360,q('still'),WHT,RED,980,-3,st=12)]; SH[9]=(SH[9][0],SH[9][1],ST,0)
UP={'gentee':'JEANTY','4':'4'}
WR=[]
for x in WD:
    if x[0]=='43': WR.append(['43-YEAR-OLD']+x[1:])
    elif x[0] in ('year','old'): WR[-1][2]=x[2]
    else: WR.append(x)
def caps():
    C=[];c=[]
    for x in WR:
        s=UP.get(x[0].lower().strip('.?!,'),x[0].strip('.,').upper()); y=(s,x[1],x[2],x[3],x[0][-1] in '.?!')
        if c and (c[-1][4] or c[-1][3]!=y[3] or len(c)>=3 or tw(' '.join(z[0] for z in c)+' '+s,96)>840): C.append(c); c=[]
        c.append(y)
    C.append(c); C.append([('“HE CAN’T',6.54,7.1,'x',False),('KEEP UP”',7.12,7.46,'x',True)]); C.append([('“GREAT',12.15,12.4,'x',False),('BALANCE”',12.43,13.03,'x',True)]); C.append([('“TOUCHDOWN,',15.56,16.0,'x',False),('RAIDERS”',16.02,16.3,'x',True)]); return sorted(C,key=lambda c:c[0][1])
CP=caps()
def caption(F,t,i):
    if not SH[i][3]: return
    for j,c in enumerate(CP):
        a=c[0][1]-.03; b=min(CP[j+1][0][1]-.03 if j+1<len(CP) else 1e9,c[-1][2]+.3)
        if a<=t<b:
            if c[0][3] in ('g3','g4'): return
            ann=c[0][3]=='x'; s=fit(' '.join(x[0] for x in c),84 if ann else 100,860); sp=tw(' ',s); ws=[tw(x[0],s) for x in c]; tot=sum(ws)+sp*(len(ws)-1); x=540-tot/2; z=.86+.14*back((t-a)/.13,2.4)
            for k,(y,w0) in enumerate(zip(c,ws)):
                on=y[1]-.03<=t and (k==len(c)-1 or t<c[k+1][1]-.03); col=SIL if ann else (RED if 'BUST' in y[0] else GOLD) if on else WHT; blit(F,T(y[0],s,col,stroke=12,sh=0),540+(x+w0/2-540)*z,1490,z*(1.05 if on and not ann else 1)); x+=w0+sp
            return
def frame(t):
    i=max(j for j,s in enumerate(SH) if t>=s[0]-1e-6); s=SH[i]; nx=SH[i+1][0] if i+1<len(SH) else END; F=np.empty((H,W,3),np.uint8); u=t-s[0]; s[1](F,t,u,nx-s[0])
    for e in s[2]: e(F,t)
    if i in (1,5,6,7,8,9) and u<.12: flash(F,.5*(1-u/.12))
    if i in (3,4,9) and u<.3: r=(1-u/.3)**2*12; F=cv2.warpAffine(F,np.float32([[1.014,0,-.007*W+r*math.sin(u*90)],[0,1.014,-.007*H+r*math.cos(u*77)]]),(W,H),borderMode=cv2.BORDER_REFLECT_101)
    caption(F,t,i); blit(F,T('@daily_raiderzzz',32,WHT,False,800,stroke=3),540,1572,1,0,.62); return F
m=sys.argv[1]
if m=='part':
    k,n=int(sys.argv[2]),int(sys.argv[3]); a,b=N*k//n,N*(k+1)//n; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-g','60',f'part{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i/60).tobytes())
    p.stdin.close(); p.wait()
elif m=='sheet':
    L=[cv2.resize(frame(float(x)),(360,640),interpolation=3) for x in sys.argv[3:]]; L+=[L[0]*0]*(-len(L)%6); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+6]) for i in range(0,len(L),6)]),[1,88])
elif m=='cover':
    F=np.empty((H,W,3),np.uint8); clip('rams',.03,1.,1.)(F,0,1,1); blit(F,T('STILL A',200,WHT,stroke=16),540,1130,1,-3); blit(F,T('BUST?',270,RED,stroke=18,sc=WHT),540,1340,1,-3); blit(F,T('7TH IN THE NFL IN TOTAL YARDS',54,GOLD,False,stroke=10),540,1530); cv2.imwrite('../Jeanty_Reel_cover.jpg',F,[1,94])
