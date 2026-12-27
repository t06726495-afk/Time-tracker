# gfx.py: the stat graphics (hand ruler, arm bars, height chart, jump ruler, bend diagram, speedometer, scoreboard, field) and the title slams
from veng import *
def line(F,a,b,c,th,edge=0):
    p=lambda q:(int(q[0]*16),int(q[1]*16))
    if edge: cv2.line(F,p(a),p(b),(0,0,0),th+edge,cv2.LINE_AA,4)
    cv2.line(F,p(a),p(b),bgr(c),th,cv2.LINE_AA,4)
def letters(t,size,col,cx,cy,t0,fn,gap=0,it=True,t1=1e9,**kw):   # each letter animated: fn(i,n,u)->dx,dy,sx,rot,op
    xs=[];x=0
    for i,c in enumerate(t): xs.append(x+tw(c,size,it)/2); x=tw(t[:i+1],size,it)+gap*(i+1)
    tot=x-gap
    def f(F,q):
        u=q-t0
        if u<0 or q>=t1: return
        for i,c in enumerate(t):
            if c==' ': continue
            dx,dy,sc,rot,op=fn(i,len(t),u); blit(F,T(c,size,col,it,**kw),cx-tot/2+xs[i]+dx,cy+dy,sc,rot,op)
    return f
def stretch(F,S,cx,by,sx,sy,op=1.):   # bottom-anchored, scaled separately in x and y
    h,w=S.shape[:2]; W2,H2=max(2,int(w*sx)),max(2,int(h*sy)); o=cv2.resize(S,(W2,H2),interpolation=cv2.INTER_LINEAR); x0,y0=int(cx-W2/2),int(by-H2); a,b=max(0,x0),max(0,y0); c,d=min(W,x0+W2),min(H,y0+H2)
    if c>a and d>b: q=o[b-y0:d-y0,a-x0:c-x0]; q=cv2.convertScaleAbs(q,alpha=op) if op<1 else q.copy(); over(F[b:d,a:c],q)
# ---- hand (drawn): union of finger capsules, outlined like a scan
def handspr(sz,col):
    def mk():
        n=760; m=np.zeros((n,n),np.uint8); cap=lambda a,b,w:cv2.line(m,a,b,255,w,cv2.LINE_AA)
        for a,b,w in (((250,470),(96,330),84),((300,360),(214,120),80),((378,350),(362,62),82),((452,372),(500,104),78),((505,430),(640,232),70)): cap(a,b,w)
        cv2.fillConvexPoly(m,np.array([(250,350),(330,310),(450,315),(545,420),(520,560),(470,650),(330,650),(262,560),(215,450)]),255); cap((345,620),(345,750),150); cap((430,620),(430,750),150)
        m=cv2.GaussianBlur(m,(0,0),13); m=((np.clip((m.astype(np.float32)-118)/20,0,1))*255).astype(np.uint8); f=m.astype(np.float32)/255; e=np.clip(f-cv2.erode(f,cv2.getStructuringElement(2,(15,15))),0,1); g=np.maximum(cv2.GaussianBlur(e,(0,0),9)*1.6,e).clip(0,1); yy,xx=np.mgrid[0:n,0:n]; sc=((yy%16)<3)*.13*f; a=np.maximum(np.maximum(f*.24,g),sc+f*.2).clip(0,1); a[-90:]*=np.linspace(1,0,90)[:,None]
        c=np.array(bgr(col),np.float32)*(1-e[...,None])+255*e[...,None]*.95+0*e[...,None]; o=np.dstack([c.clip(0,255)*a[...,None],a*255]); return cv2.resize(o.clip(0,255).astype(np.uint8),(sz,sz),interpolation=cv2.INTER_AREA)
    return memo(('hand',sz,col),mk)
def ruler(F,x0,x1,y,v0,v1,col,step=1,u=1.,lab=True,h=70,s=34,down=True):   # horizontal ruler
    X=lambda v:x0+(x1-x0)*(v-v0)/(v1-v0); xe=x0+(x1-x0)*u; blit(F,memo(('rl',int(x1-x0),h),lambda:box(int(x1-x0)+40,h+52,12,(240,236,225),250)),(x0+x1)/2,y+h/2+20,1,0,clamp(u*3))
    v=v0
    while v<=v1+1e-6:
        x=X(v); big=abs(v-round(v))<1e-6
        if x<=xe: 
            line(F,(x,y),(x,y+(h*.62 if big else h*.34 if abs(v*2-round(v*2))<1e-6 else h*.2)),(25,25,30),5 if big else 3)
            if big and lab: blit(F,T(str(int(round(v))),s,(25,25,30),False,800,sh=0),x,y+h*.62+s*.62)
        v+=step/4
def handruler(t0,val,lab,col,t1=1e9,red=None,cy=640,cnt=True,num='{:.2f}"'):   # hand spread over a ruler, span marked
    x0,x1=150,930
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        e=ease(u/.45); px=(x1-x0)/10.; L=x0+px*.5; R=L+px*val; sz=int(px*val/(.86-.09)*1.0)//2*2; S=handspr(sz,col); blit(F,S,L-sz*.075+sz/2,cy+40*(1-e),1,0,e); y=cy+sz*.44+10
        ruler(F,x0,x1,y,0,10,col,1,ease(u/.6)); k=eio((u-.25)/.6)
        if red: q=(x1-x0)/10*red[0]; a=clamp((u-red[1])/.25); rect(F,x0,y,x0+q,y+14,(255,40,40),a*.95)
        if k>0:
            xr=L+(R-L)*k; line(F,(L,y-26),(xr,y-26),col,12,8)
            for x in (L,xr): line(F,(x,cy-sz*.12),(x,y-4),col,6,5)
        if cnt: v=val*k; blit(F,T(num.format(v),170,WHT,glow=col),W/2+10,y+225,.9+.1*back(u/.3)); 
        if lab: blit(F,T(lab,52,col,False,sh=.7),W/2+10,y+335)
    return f
def armbars(t0,rows,col,target=34.,t1=1e9,y0=430,dy=330):   # rows: (name, value, text, colour, start)
    x0=140; X=lambda v:x0+(v-28)*(790/8.)     # axis starts at 28 inches, marked on the graphic
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        n=len(rows); y1=y0+dy*n+10
        for i,(nm,v,tx,c,s) in enumerate(rows):
            q=t-s
            if q<0: continue
            k=ease(q/.7); y=y0+i*dy; blit(F,T(nm,54,WHT,False,800),x0,y+20,1,0,clamp(q/.15),0); xe=x0+40+(X(v)-x0-40)*k; L=[(x0,y+130),(xe,y+130)]
            line(F,*L,(0,0,0),112); line(F,*L,c,96); cv2.circle(F,(int(xe),int(y+130)),62,bgr(c),-1,cv2.LINE_AA)
            for j in (-1.5,-.5,.5,1.5): line(F,(xe+20,y+130+j*26),(xe+78,y+130+j*29),c,22)
            blit(F,T(tx,96,WHT,glow=(0,0,0)),x0+190,y+128,.8+.2*back(q/.3),0,clamp(q/.1))
        a=clamp(u/.25)
        for y in range(int(y0-10),int(y0-10+(y1-y0+10)*ease(u/.5)),40): line(F,(X(target),y),(X(target),y+22),(255,255,255),7,4)
        blit(F,T('34" = WHAT TEAMS WANT',44,(255,255,255),False,800),X(target)-130,y0-62,1,0,a); blit(F,T('scale starts at 28"',28,(190,190,200),False,700),x0,y1+18,1,0,a*.9,0)
    return f
def bars11(t0,col,t1=1e9):
    yrs=list(range(2014,2025)); v=[1051,1206,1321,1001,1524,1157,1006,1035,1124,1255,1004]
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        x0,y=150,1080; w=62; g=70.5; L=y-1000*.27
        for i,(a,b) in enumerate(zip(yrs,v)):
            q=u-.10*i
            if q<0: continue
            k=back(q/.35,1.1); h=b*.27*k; x=x0+i*g; rect(F,x,y-h,x+w-8,y,col); rect(F,x,y-h,x+w-8,y-h+8,WHT); blit(F,T(f"'{a%100:02d}",30,(220,220,225),False,800,sh=.4),x+(w-8)/2,y+30)
        for x in range(140,925,34): line(F,(x,L),(x+18,L),WHT,5,3)
        blit(F,T('1,000 YARDS',34,WHT,False,800,sh=.9),150,L-150,1,0,1,0) if 0 else None
        n=min(11,int(u/.10)+1); blit(F,T(str(n),300,WHT,glow=col),W/2-10,400,1+.10*max(0,1-abs((u%.10))/.06)*(n<11)); blit(F,T('STRAIGHT 1,000-YARD SEASONS',46,WHT,False,sh=.7),W/2-10,585,1,0,clamp(u/.2))
    return f
def vruler(x,y0,y1,v0,v1,step,fmt,t0,t1=1e9,col=WHT,every=1,mark=None,mc=WHT,right=False):   # vertical ruler with a moving marker mark=(value,start,dur,label)
    Y=lambda v:y1-(y1-y0)*(v-v0)/(v1-v0)
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        k=ease(u/.5); s=-1 if right else 1; blit(F,box(124,int(y1-y0)+60,16,(14,15,20),205),x+s*42,(y0+y1)/2,1,0,k); n=int(round((v1-v0)/step))
        for i in range(n+1):
            v=v0+i*step; y=Y(v)
            if (y1-y)/(y1-y0)>k: break
            b=i%every==0; line(F,(x,y),(x+s*(46 if b else 24),y),WHT if b else (150,150,160),6 if b else 4)
            if b: blit(F,T(fmt(v),30,WHT,False,800,sh=.3),x+s*76,y)
        if mark and t>=mark[1]:
            q=back((t-mark[1])/mark[2],1.0); y=Y(v0+(mark[0]-v0)*q); line(F,(x-s*(mark[6] if len(mark)>6 else 60),y),(x+s*106,y),mc,14,8)
            blit(F,T(mark[3],mark[4] if len(mark)>4 else 120,WHT,glow=mc),x-s*(330 if len(mark)<=5 else mark[5]),y-86,1,0,clamp((t-mark[1])/.1))
    return f
def benddiag(t0,col):   # straight rush gets blocked, bent rush reaches the quarterback
    O=lambda F,x,y,c,r=46:(cv2.circle(F,(int(x),int(y)),r+6,(0,0,0),-1,cv2.LINE_AA),cv2.circle(F,(int(x),int(y)),r,bgr(c),-1,cv2.LINE_AA))
    st=path([(820,1090),(806,880)],t0+.45,.35,(255,60,60),16); bd=path([(820,1090),(930,720),(800,560),(560,500)],t0+1.35,.75,col,20)
    P=np.array([(835,1090),(905,900),(915,740),(850,600),(730,530),(640,512)],float)
    def f(F,t):
        u=t-t0
        if u<0: return
        for y in range(330,1240,150): line(F,(130,y),(1040,y),(70,72,84),4)
        for i,x in enumerate((250,390,530,670,805)): O(F,x,830,(235,235,240)); blit(F,T('BLOCKER',26,(20,20,26),False,900,sh=0),x,830) if 0 else None
        O(F,530,500,(255,214,64),54); blit(F,T('QB',46,(20,20,26),False,sh=0),530,502)
        if u<1.3: st(F,t)
        if .8<u<1.35: blit(F,T('×',230,(255,60,60),False,stroke=10),806,860,back((u-.8)/.2)); 
        if u>=1.35:
            q=np.linspace(0,1,120); k=eio((u-1.35)/.75); s=np.linspace(0,1,len(P)); X=np.interp(q,s,P[:,0]); Yy=np.interp(q,s,P[:,1]); ker=np.ones(25)/25; X=np.convolve(np.pad(X,12,'edge'),ker,'valid'); Yy=np.convolve(np.pad(Yy,12,'edge'),ker,'valid'); n=max(2,int(120*k)); L=np.stack([X,Yy],1)[:n]; I=[np.int32(L*16)]
            cv2.polylines(F,I,False,(0,0,0),34,cv2.LINE_AA,4); cv2.polylines(F,I,False,bgr(col),22,cv2.LINE_AA,4); x,y=L[-1]
        else: x,y=820,1090-150*eio((u-.45)/.35)*(1 if u>.45 else 0)
        O(F,x,y,col,54); blit(F,T('58',50,(20,20,26),False,900,sh=0),x,y+1)
        blit(F,T('BLOCKED' if u<1.35 else 'BEND',120,(255,60,60) if u<1.35 else WHT,glow=None if u<1.35 else col),W/2-20,1190,back((u-(.8 if u<1.35 else 1.6))/.2) if (u>.8 and u<1.35) or u>1.6 else 0)
    return f
def gauge(t0,v,dur,fmt,unit,col,cx=540,cy=700,R=360,vmax=25.,bg=(12,12,16),t1=1e9,red=None,lab='',s=170):   # speedometer
    def base():
        im=Image.new('RGBA',(2*R*2+160,2*R*2+160),(0,0,0,0)); d=ImageDraw.Draw(im); c=2*R+80; r=2*R; d.ellipse((c-r,c-r,c+r,c+r),fill=bg+(246,),outline=(255,255,255,255),width=14)
        for i in range(0,51):
            a=math.radians(140+260*i/50); b=i%10==0; r0=r*(.80 if b else .87); d.line((c+r0*math.cos(a),c+r0*math.sin(a),c+r*.94*math.cos(a),c+r*.94*math.sin(a)),fill=(255,60,40,255) if red and vmax*i/50>=red else (235,235,240,255),width=16 if b else 7)
            if b: d.text((c+r*.68*math.cos(a),c+r*.68*math.sin(a)),str(int(round(vmax*i/50))),font=font(68,'800'),fill=(255,255,255,255),anchor='mm')
        return pm(im.resize((im.width//2,im.height//2),Image.LANCZOS))
    B=memo(('g',R,vmax,red,bg),base)
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        k=back(u/.25,1.2); q=clamp(u/dur); w=(1-(1-q)**2.4); x=v*w; j=(math.sin(u*70)*.12*(1 if q>=1 else .4)); blit(F,B,cx,cy,k)
        a=math.radians(140+260*(x+j)/vmax); n=(-math.sin(a),math.cos(a)); tip=(cx+R*.80*math.cos(a),cy+R*.80*math.sin(a)); P=np.array([tip,(cx+n[0]*15,cy+n[1]*15),(cx-R*.16*math.cos(a),cy-R*.16*math.sin(a)),(cx-n[0]*15,cy-n[1]*15)]); cv2.fillPoly(F,[np.int32(P*16)],bgr(col),cv2.LINE_AA,4); cv2.circle(F,(cx,cy),30,(255,255,255),-1,cv2.LINE_AA); cv2.circle(F,(cx,cy),16,bgr(bg),-1,cv2.LINE_AA)
        blit(F,T(fmt(x),s,WHT,glow=col),cx,cy+R*.80,1+(.14*max(0,1-abs(u-dur-.05)/.12) if u>dur-.07 else 0)); blit(F,T(unit,64,WHT,False,stroke=8),cx,cy+R*.80+s*.76)
        if lab: blit(F,T(lab,30,(200,200,205),False,700),cx,cy+R*.80+s*.72+60)
    return f
def score(states,t0,y=1130,t1=1e9,flip=None):   # own scoreboard: states [(time, sf, kc, line)]; numbers roll over on change
    GO,RE=(214,178,94),(227,24,55)
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        e=1-ease(u/.3); X=505; Y=y+260*e; st=[s for s in states if t>=s[0]][-1]; i=states.index(st); v=t-st[0]; pv=states[i-1] if i else st
        blit(F,box(790,196,22,(12,12,16),244,(70,70,80),3),X,Y); lead=0 if st[1]>st[2] else 1
        for j,(nm,c,a,b) in enumerate((('49ERS',GO,pv[1],st[1]),('CHIEFS',RE,pv[2],st[2]))):
            yy=Y-46+92*j; blit(F,box(16,72,6,c),X-366,yy); blit(F,T(nm,56,WHT if j==lead else (150,150,158),False,sh=0),X-330,yy+2,1,0,1,0)
            d=max(.01,.55 if abs(b-a)>1 else .01); n=int(round(a+(b-a)*ease(v/d))); pz=1+(.35*max(0,1-v/.35) if b!=a else 0); blit(F,T(str(n),76,(255,222,0) if j==lead else WHT,False,sh=0),X+88,yy+2,pz)
        line(F,(X+165,Y-74),(X+165,Y+74),(70,70,80),3); q=st[3].split('|'); [blit(F,T(z,40 if len(q)>1 else 46,(255,222,0) if n_ else WHT,False,sh=0),X+277,Y+(n_-(len(q)-1)/2)*56+2) for n_,z in enumerate(q)]
    return f
def field(t0,yd,col,t1=1e9,y=1085):   # 44 yards of grass with the ball flying over it
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        x0,x1=130,880; h=120; e=ease(u/.25); blit(F,box(x1-x0+30,h+30,16,(10,60,28),245,(230,230,230),4),(x0+x1)/2,y+200*(1-e))
        yy=y+200*(1-e)
        for i in range(0,51,5):
            x=x0+(x1-x0)*i/50; line(F,(x,yy-h/2),(x,yy+h/2),(200,230,205) if i%10==0 else (90,140,100),4 if i%10==0 else 2)
        k=eio((u-.25)/.9); xe=x0+(x1-x0)*yd/50*k; rect(F,x0,yy+h/2-16,xe,yy+h/2,col)
        if k>0:
            q=np.linspace(0,k,60); X=x0+(x1-x0)*yd/50*q; Y=yy+20-4*150*q*(1-q); cv2.polylines(F,[np.int32(np.stack([X,Y],1)*16)],False,(0,0,0),16,cv2.LINE_AA,4); cv2.polylines(F,[np.int32(np.stack([X,Y],1)*16)],False,bgr(WHT),8,cv2.LINE_AA,4); cv2.ellipse(F,((float(X[-1]),float(Y[-1])),(46,28),float(-35+70*k)),(30,66,140),-1,cv2.LINE_AA); cv2.ellipse(F,((float(X[-1]),float(Y[-1])),(46,28),float(-35+70*k)),(255,255,255),3,cv2.LINE_AA)
    return f
def rings3(t0s,xs,y,col=(255,205,60),s=110):   # three simple gold rings
    def mk():
        im=Image.new('RGBA',(480,560),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((70,190,410,530),outline=(214,150,30,255),width=52); d.ellipse((78,198,402,522),outline=(255,214,96,255),width=26); d.rounded_rectangle((120,70,360,240),40,fill=(255,205,70,255),outline=(170,110,20,255),width=10); 
        for x in range(160,330,50):
            for y_ in (110,155,200): d.ellipse((x-19,y_-19,x+19,y_+19),fill=(245,250,255,255),outline=(170,200,230,255),width=4)
        return pm(im.resize((int(s*480/560),s),Image.LANCZOS))
    S=memo(('ring',s),mk)
    def f(F,t):
        for a,x in zip(t0s,xs):
            if t>=a: blit(F,S,x,y,back((t-a)/.25,2.2),(1-ease((t-a)/.4))*40)
    return f
def quote(txt,who,t0,col,cy=1090,w=800,size=54,t1=1e9):
    def mk():
        f=font(size,'800'); L=[];c=''
        for q in txt.split():
            if f.getlength(c+' '+q)>w-130: L.append(c); c=q
            else: c=(c+' '+q).strip()
        L.append(c); h=int(len(L)*size*1.26+150); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),26,fill=(14,14,19,240)); d.rounded_rectangle((0,0,16,h-1),8,fill=col+(255,))
        for i,q in enumerate(L): d.text((60,62+i*size*1.26+size*.1),q,font=f,fill=(255,255,255,255),anchor='lm')
        d.text((60,h-48),who,font=font(36,'800'),fill=col+(255,),anchor='lm'); return pm(im)
    return slide(memo(('q',txt),mk),505,cy,t0,0,220,t1)
