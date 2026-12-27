# gfx.py: widescreen stat graphics (hand ruler, arm bars, height ruler, year bars, jump ruler, bend diagram, speedometer, scoreboard, field, route, chase)
from veng import *
def line(F,a,b,c,th,edge=0):
    p=lambda q:(int(q[0]*16),int(q[1]*16))
    if edge: cv2.line(F,p(a),p(b),(0,0,0),th+edge,cv2.LINE_AA,4)
    cv2.line(F,p(a),p(b),bgr(c),th,cv2.LINE_AA,4)
def letters(t,size,col,cx,cy,t0,fn,gap=0,it=True,t1=1e9,**kw):   # each letter animated: fn(i,n,u)->dx,dy,scale,rot,op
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
def handspr(sz,col):   # drawn hand, outlined like a scan
    def mk():
        n=760; m=np.zeros((n,n),np.uint8); cap=lambda a,b,w:cv2.line(m,a,b,255,w,cv2.LINE_AA)
        for a,b,w in (((250,470),(96,330),84),((300,360),(214,120),80),((378,350),(362,62),82),((452,372),(500,104),78),((505,430),(640,232),70)): cap(a,b,w)
        cv2.fillConvexPoly(m,np.array([(250,350),(330,310),(450,315),(545,420),(520,560),(470,650),(330,650),(262,560),(215,450)]),255); cap((345,620),(345,750),150); cap((430,620),(430,750),150)
        m=cv2.GaussianBlur(m,(0,0),13); m=((np.clip((m.astype(np.float32)-118)/20,0,1))*255).astype(np.uint8); f=m.astype(np.float32)/255; e=np.clip(f-cv2.erode(f,cv2.getStructuringElement(2,(15,15))),0,1); g=np.maximum(cv2.GaussianBlur(e,(0,0),9)*1.6,e).clip(0,1); yy,xx=np.mgrid[0:n,0:n]; sc=((yy%16)<3)*.13*f; a=np.maximum(np.maximum(f*.24,g),sc+f*.2).clip(0,1); a[-90:]*=np.linspace(1,0,90)[:,None]
        c=np.array(bgr(col),np.float32)*(1-e[...,None])+255*e[...,None]*.95; o=np.dstack([c.clip(0,255)*a[...,None],a*255]); return cv2.resize(o.clip(0,255).astype(np.uint8),(sz,sz),interpolation=cv2.INTER_AREA)
    return memo(('hand',sz,col),mk)
def ruler(F,x0,x1,y,v0,v1,step=1,u=1.,h=66,s=32,unit='',every=1):
    X=lambda v:x0+(x1-x0)*(v-v0)/(v1-v0); xe=x0+(x1-x0)*u; blit(F,memo(('rl',int(x1-x0),h),lambda:box(int(x1-x0)+40,h+50,12,(240,236,225),250)),(x0+x1)/2,y+h/2+20,1,0,clamp(u*3)); v=v0
    while v<=v1+1e-6:
        x=X(v); b=abs(v-round(v))<1e-6
        if x<=xe:
            line(F,(x,y),(x,y+(h*.62 if b else h*.34 if abs(v*2-round(v*2))<1e-6 else h*.2)),(25,25,30),5 if b else 3)
            if b and int(round(v))%every==0: blit(F,T(str(int(round(v)))+unit,s,(25,25,30),False,800,sh=0),x,y+h*.62+s*.62)
        v+=step/4
def handruler(t0,val,col,red=None,x0=220,px=72,cy=420,t1=1e9):   # hand spread over a 10-inch ruler; the span is marked
    x1=x0+10*px
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        e=ease(u/.45); L=x0; R=L+px*val; sz=int(px*val/.77)//2*2; blit(F,handspr(sz,col),L-sz*.075+sz/2,cy+40*(1-e),1,0,e); y=cy+sz*.44+8; ruler(F,x0,x1,y,0,10,1,ease(u/.6)); k=eio((u-.25)/.6)
        if red: rect(F,x0,y,x0+px*red[0],y+14,(255,40,40),clamp((u-red[1])/.25)*.95)
        if k>0:
            xr=L+(R-L)*k; line(F,(L,y-24),(xr,y-24),col,12,8)
            for x in (L,xr): line(F,(x,cy-sz*.12),(x,y-4),col,6,5)
    return f
def armbars(t0,rows,target=34.,y0=210,dy=230,x0=190,k=182.,lab='34" = WHAT TEAMS WANT'):   # rows: (name, inches, text, colour, start)
    X=lambda v:x0+(v-28)*k     # the axis starts at 28 inches, and the graphic says so
    def f(F,t):
        u=t-t0
        if u<0: return
        y1=y0+dy*len(rows)-20
        for i,(nm,v,tx,c,s) in enumerate(rows):
            q=t-s
            if q<0: continue
            k_=ease(q/.7); y=y0+i*dy; blit(F,T(nm,46,WHT,False,800),x0-14,y+10,1,0,clamp(q/.15),0); xe=x0+40+(X(v)-x0-40)*k_; L=[(x0+36,y+92),(xe,y+92)]
            line(F,*L,(0,0,0),92); line(F,*L,c,78); cv2.circle(F,(int(xe),int(y+92)),50,bgr(c),-1,cv2.LINE_AA)
            for j in (-1.5,-.5,.5,1.5): line(F,(xe+16,y+92+j*21),(xe+64,y+92+j*24),c,18)
            blit(F,T(tx,84,WHT,stroke=9),x0+240,y+92,.8+.2*back(q/.3),0,clamp(q/.1))
        for y in range(int(y0-10),int(y0-10+(y1-y0+10)*ease(u/.5)),36): line(F,(X(target),y),(X(target),y+20),WHT,7,5)
        a=clamp(u/.25); blit(F,T(lab,40,WHT,False,800),X(target),y0-46,1,0,a); blit(F,T('scale starts at 28"',26,(190,190,200),False,700),x0-10,y1+18,1,0,a*.9,0)
    return f
def bars11(t0,col):
    yrs=list(range(2014,2025)); v=[1051,1206,1321,1001,1524,1157,1006,1035,1124,1255,1004]
    def f(F,t):
        u=t-t0
        if u<0: return
        x0,y,g,s=790,800,96,.40; L=y-1000*s
        for i,(a,b) in enumerate(zip(yrs,v)):
            q=u-.13*i
            if q<0: continue
            h=b*s*back(q/.35,1.1); x=x0+i*g; rect(F,x,y-h,x+78,y,col); rect(F,x,y-h,x+78,y-h+8,WHT); blit(F,T(f"'{a%100:02d}",32,(220,220,225),False,800,sh=.4),x+39,y+30); blit(F,T(f'{b:,}',26,WHT,False,800,sh=.6),x+39,y-h-22,1,0,clamp((q-.25)/.1))
        for x in range(x0-20,x0+11*g+10,36): line(F,(x,L),(x+20,L),WHT,5,4)
        n=min(11,int(u/.13)+1); blit(F,T(str(n),420,WHT,glow=col),445,400,1+.10*max(0,1-abs(u%.13)/.06)*(n<11)); blit(F,T('STRAIGHT',84,WHT,sh=.7),445,640,1,0,clamp(u/.2)); blit(F,T('1,000-YARD SEASONS',50,col,False,sh=.7),445,728,1,0,clamp(u/.2)); blit(F,T('dashed line = 1,000 receiving yards',26,(190,190,200),False,700),x0-20,y+80,1,0,.9,0)
    return f
def vruler(x,y0,y1,v0,v1,step,fmt,t0,every=1,mark=None,mc=WHT,right=False,reach=300,fs=30):   # mark=(value,start,dur)
    Y=lambda v:y1-(y1-y0)*(v-v0)/(v1-v0)
    def f(F,t):
        u=t-t0
        if u<0: return
        k=ease(u/.5); s=-1 if right else 1; blit(F,box(130,int(y1-y0)+56,16,(14,15,20),215),x+s*45,(y0+y1)/2,1,0,k)
        for i in range(int(round((v1-v0)/step))+1):
            v=v0+i*step; y=Y(v)
            if (y1-y)/(y1-y0)>k: break
            b=i%every==0; line(F,(x,y),(x+s*(44 if b else 22),y),WHT if b else (150,150,160),6 if b else 4)
            if b: blit(F,T(fmt(v),fs,WHT,False,800,sh=.3),x+s*78,y)
        if mark and t>=mark[1]: y=Y(v0+(mark[0]-v0)*back((t-mark[1])/mark[2],1.0)); line(F,(x-s*reach,y),(x+s*108,y),mc,13,8)
    return f
def benddiag(t0,col):   # straight rush gets blocked, bent rush reaches the quarterback; own diagram
    MX,MY=lambda x:150+x*1.0,lambda y:110+(y-420)*1.02
    O=lambda F,x,y,c,r=42:(cv2.circle(F,(int(x),int(y)),r+6,(0,0,0),-1,cv2.LINE_AA),cv2.circle(F,(int(x),int(y)),r,bgr(c),-1,cv2.LINE_AA))
    st=path([(MX(820),MY(1090)),(MX(806),MY(890))],t0+.45,.35,(255,60,60),16); P=np.array([(MX(a),MY(b)) for a,b in ((835,1090),(905,900),(915,740),(850,600),(730,530),(640,512))],float)
    def f(F,t):
        u=t-t0
        if u<0: return
        for y in range(120,900,130): line(F,(170,y),(1190,y),(70,72,84),4)
        for x in (250,390,530,670,805): O(F,MX(x),MY(830),(235,235,240))
        O(F,MX(530),MY(500),(255,214,64),50); blit(F,T('QB',42,(20,20,26),False,sh=0),MX(530),MY(502))
        if u<1.3: st(F,t)
        if .8<u<1.35: blit(F,T('×',210,(255,60,60),False,stroke=10),MX(806),MY(862),back((u-.8)/.2))
        if u>=1.35:
            q=np.linspace(0,1,120); k=eio((u-1.35)/.75); s=np.linspace(0,1,len(P)); ker=np.ones(25)/25; X,Yy=[np.convolve(np.pad(np.interp(q,s,P[:,j]),12,'edge'),ker,'valid') for j in (0,1)]; n=max(2,int(120*k)); L=np.stack([X,Yy],1)[:n]; I=[np.int32(L*16)]
            cv2.polylines(F,I,False,(0,0,0),34,cv2.LINE_AA,4); cv2.polylines(F,I,False,bgr(col),22,cv2.LINE_AA,4); x,y=L[-1]
        else: x,y=MX(820),MY(1090)-150*eio((u-.45)/.35)*(1 if u>.45 else 0)
        O(F,x,y,col,50); blit(F,T('58',46,(20,20,26),False,900,sh=0),x,y+1); a=u<1.35
        if (.45<u<1.35) or u>1.6: blit(F,T('STRAIGHT' if a else 'BEND',150 if a else 230,WHT,glow=None if a else col),1530,400,back((u-(.45 if a else 1.6))/.2))
        if (.8<u<1.35) or u>2.0: blit(F,T('BLOCKED' if a else 'GETS THERE',110 if a else 96,(255,60,60) if a else col,False),1530,560,back((u-(.8 if a else 2.0))/.2))
    return f
def gauge(t0,v,dur,fmt,unit,col,cx=620,cy=430,R=330,vmax=25.,bg=(12,12,16),red=None,s=170,inside=True):   # speedometer
    def base():
        im=Image.new('RGBA',(2*R*2+160,2*R*2+160),(0,0,0,0)); d=ImageDraw.Draw(im); c=2*R+80; r=2*R; d.ellipse((c-r,c-r,c+r,c+r),fill=bg+(246,),outline=(255,255,255,255),width=14)
        for i in range(0,51):
            a=math.radians(140+260*i/50); b=i%10==0; r0=r*(.80 if b else .87); d.line((c+r0*math.cos(a),c+r0*math.sin(a),c+r*.94*math.cos(a),c+r*.94*math.sin(a)),fill=(255,60,40,255) if red and vmax*i/50>=red else (235,235,240,255),width=16 if b else 7)
            if b: d.text((c+r*.68*math.cos(a),c+r*.68*math.sin(a)),str(int(round(vmax*i/50))),font=font(68,'800'),fill=(255,255,255,255),anchor='mm')
        return pm(im.resize((im.width//2,im.height//2),Image.LANCZOS))
    B=memo(('g',R,vmax,red,bg),base)
    def f(F,t):
        u=t-t0
        if u<0: return
        k=back(u/.25,1.2); q=clamp(u/dur); x=v*(1-(1-q)**2.4); j=(math.sin(u*70)*.12*(1 if q>=1 else .4))*vmax/25; blit(F,B,cx,cy,k)
        a=math.radians(140+260*(x+j)/vmax); n=(-math.sin(a),math.cos(a)); tip=(cx+R*.80*math.cos(a),cy+R*.80*math.sin(a)); P=np.array([tip,(cx+n[0]*15,cy+n[1]*15),(cx-R*.16*math.cos(a),cy-R*.16*math.sin(a)),(cx-n[0]*15,cy-n[1]*15)]); cv2.fillPoly(F,[np.int32(P*16)],bgr(col),cv2.LINE_AA,4); cv2.circle(F,(cx,cy),30,(255,255,255),-1,cv2.LINE_AA); cv2.circle(F,(cx,cy),16,bgr(bg),-1,cv2.LINE_AA)
        blit(F,T(fmt(x),s,WHT,glow=col),cx,cy+R*.80,1+(.14*max(0,1-abs(u-dur-.05)/.12) if u>dur-.07 else 0)); blit(F,T(unit,60,WHT,False,stroke=8),cx,cy+R*.80+s*.76)
    return f
def score(states,t0,X=1000,Y=800,names=(('49ERS',(214,178,94)),('CHIEFS',(227,24,55)))):   # own scoreboard: states [(time,a,b,line)]
    def f(F,t):
        u=t-t0
        if u<0: return
        e=1-ease(u/.3); y=Y+300*e; st=[s for s in states if t>=s[0]][-1]; i=states.index(st); v=t-st[0]; pv=states[i-1] if i else st; blit(F,box(790,196,22,(12,12,16),246,(70,70,80),3),X,y); lead=0 if st[1]>st[2] else 1
        for j,((nm,c),a,b) in enumerate(zip(names,(pv[1],pv[2]),(st[1],st[2]))):
            yy=y-46+92*j; blit(F,box(16,72,6,c),X-366,yy); blit(F,T(nm,56,WHT if j==lead else (150,150,158),False,sh=0),X-330,yy+2,1,0,1,0); d=max(.01,.55 if abs(b-a)>1 else .01); n=int(round(a+(b-a)*ease(v/d))); blit(F,T(str(n),76,(255,222,0) if j==lead else WHT,False,sh=0),X+88,yy+2,1+(.35*max(0,1-v/.35) if b!=a else 0))
        line(F,(X+165,y-74),(X+165,y+74),(70,70,80),3); q=st[3].split('|'); [blit(F,T(z,40 if len(q)>1 else 46,(255,222,0) if n_ else WHT,False,sh=0),X+277,y+(n_-(len(q)-1)/2)*56+2) for n_,z in enumerate(q)]
    return f
def grass(F,x0,x1,y,h,n=6,op=250,e=0,lab=True):   # n*10 yards of field
    blit(F,box(int(x1-x0)+30,h+30,16,(12,66,32),op,(230,230,230),4),(x0+x1)/2,y+e)
    for i in range(0,n*2+1):
        x=x0+(x1-x0)*i/(n*2); line(F,(x,y+e-h/2),(x,y+e+h/2),(200,230,205) if i%2==0 else (80,130,92),4 if i%2==0 else 2)
def throw(t0,air,gain,col,y=830):   # the 57-yard throw over a 44-yard gain, to scale: scrimmage at the 35, caught at the other 21
    x0,x1=230,1770; K=(x1-x0)/70.; los=x0+20*K
    def f(F,t):
        u=t-t0
        if u<0: return
        e=(1-ease(u/.25))*260; grass(F,x0,x1,y,130,7,250,e); a=los-(air-gain)*K; b=los+gain*K; line(F,(los,y-65+e),(los,y+65+e),(80,170,255),8); k=eio((u-.25)/1.3)
        rect(F,los,y+49+e,los+(b-los)*clamp(k*1.2-.2),y+65+e,col)
        if k>0:
            q=np.linspace(0,k,80); X=a+(b-a)*q; Y=y+10-4*330*q*(1-q); P=[np.int32(np.stack([X,Y],1)*16)]; cv2.polylines(F,P,False,(0,0,0),18,cv2.LINE_AA,4); cv2.polylines(F,P,False,bgr(WHT),9,cv2.LINE_AA,4); r=float(-38+76*k)
            cv2.ellipse(F,((float(X[-1]),float(Y[-1])),(74,44),r),(30,66,140),-1,cv2.LINE_AA); cv2.ellipse(F,((float(X[-1]),float(Y[-1])),(74,44),r),(255,255,255),3,cv2.LINE_AA)
    return f
def broad(t0,t1,t2,col,spr,x0=250,y=560):   # 12'3" jump on a ruler, then a 10-foot hoop laid flat under it
    K=112.; X=lambda v:x0+v*K
    def f(F,t):
        u=t-t0
        if u<0: return
        ruler(F,X(0),X(13),y,0,13,1,ease(u/.5),unit="'"); k=eio((t-t1)/.9)
        if k>0:
            q=np.linspace(0,k,70); P=[np.int32(np.stack([X(0)+12.25*K*q,y-26-4*250*q*(1-q)],1)*16)]; cv2.polylines(F,P,False,(0,0,0),18,cv2.LINE_AA,4); cv2.polylines(F,P,False,bgr(col),10,cv2.LINE_AA,4)
            for j in (3,2,1,0): kk=clamp(k-.09*j); blit(F,spr,X(0)+12.25*K*kk,y-20-1000*kk*(1-kk),1,-14+28*kk,1 if j==0 else .16,.5,1)
        if t>t2:   # hoop on its side: pole along the ground, backboard and rim at the 10-foot mark
            e=ease((t-t2)/.5); yy=y+250; xe=X(0)+10*K*e; line(F,(X(0),yy),(xe,yy),(150,152,165),22,8)
            if e>.9: line(F,(xe-10,yy-10),(xe-10,yy-70),(255,110,40),10,6); rect(F,xe-60,yy-88,xe+62,yy-72,(240,240,245)); 
            blit(F,T('BASKETBALL HOOP: 10 FEET',50,(210,212,222),False,800),X(5),yy+62,1,0,clamp((t-t2)/.2)); line(F,(X(10),y+120),(X(10),yy-14),(150,152,165),5); line(F,(X(12.25),y-10),(X(12.25),yy+20),col,6,5); blit(F,T("+2'3\"",74,WHT,glow=col),X(11.14),yy-20,back((t-t2-.4)/.2)) if t>t2+.4 else None
    return f
def chase(t0,t1,t2,ca,cb,y=500):   # Baker with the ball, Metcalf ten yards behind and closing (a sketch, not to the exact yard)
    def f(F,t):
        u=t-t0
        if u<0: return
        x0,x1=190,1810; grass(F,x0,x1,y,420,5,250,(1-ease(u/.3))*300); K=(x1-x0)/50.; r=lambda x,yy,c,s,fc:(cv2.circle(F,(int(x),int(yy)),74,(0,0,0),-1,cv2.LINE_AA),cv2.circle(F,(int(x),int(yy)),66,bgr(c),-1,cv2.LINE_AA),blit(F,T(s,64,fc,False,sh=0),x,yy+1))
        k=clamp((t-t0-.2)/(t2-t0-.2)); a=24+58*k; gap=10*(1-.75*eio(clamp((t-t1)/(t2-t1)))); xa,xb=x0+a*K,x0+(a-gap)*K; ya,yb=y-40,y+70
        for j in range(1,5): line(F,(xb-90-30*j,yb-40+20*(j%5)),(xb-90-30*j-80,yb-40+20*(j%5)),cb,7)
        for j in range(1,3): line(F,(xa-90-30*j,ya-30+30*j),(xa-90-30*j-40,ya-30+30*j),(230,230,235),6)
        r(xa,ya,ca,'3',WHT); r(xb,yb,cb,'14',(10,20,30)); line(F,(xb,y+250),(xa,y+250),WHT,9,6); [line(F,(q,y+228),(q,y+272),WHT,9,6) for q in (xa,xb)]; blit(F,T('10 YARDS',76,WHT,stroke=8),(xa+xb)/2,y+325)
    return f
def route(t0,t1,col):   # Wasp drawn from above: the route takes long, the rush gets close
    st=[(560,640),(980,640),(1190,560),(1700,330)]; q=np.linspace(0,1,160); s=np.array([0,.36,.56,1.]); ker=np.ones(31)/31; C=np.stack([np.convolve(np.pad(np.interp(q,s,[p[j] for p in st]),15,'edge'),ker,'valid') for j in (0,1)],1)
    def dot(F,x,y,c,r=34,s='',fc=(10,10,14)): cv2.circle(F,(int(x),int(y)),r+5,(0,0,0),-1,cv2.LINE_AA); cv2.circle(F,(int(x),int(y)),r,bgr(c),-1,cv2.LINE_AA); s and blit(F,T(s,int(r*.95),fc,False,sh=0),x,y+1)
    def f(F,t):
        u=t-t0
        if u<0: return
        rect(F,0,0,W,H,(12,62,31)); 
        for i in range(0,20): x=150+i*110; line(F,(x,0),(x,H),(120,165,130) if i%2==0 else (52,104,68),5 if i%2==0 else 3)
        rect(F,0,0,W,70,(6,30,16),.7); rect(F,0,900,W,H,(6,30,16),.8); line(F,(590,70),(590,900),(80,170,255),8); k=clamp((t-t0-.3)/(t1-t0-.3)); m=max(2,int(160*k))
        for i,y in enumerate((330,400,470,540)): dot(F,565,y,(235,235,240),28)
        for i,(y,g) in enumerate(((300,1.),(370,.72),(500,.66),(575,.95))): dot(F,640-(170 if i in (0,3) else 60)*k*g,y+(435-y)*(.50*k if i in (0,3) else .1*k),(225,60,50),28)
        for x,y in ((1050,270),(1330,560),(1330,330)): dot(F,x+120*k,y,(225,60,50),30)
        dot(F,560-190*eio(k*1.6),435,(255,222,0),38,'15'); P=[np.int32(C[:m]*16)]; cv2.polylines(F,P,False,(0,0,0),30,cv2.LINE_AA,4); cv2.polylines(F,P,False,bgr(col),18,cv2.LINE_AA,4); dot(F,*C[m-1],(255,222,0),42,'10')
    return f
def rings3(t0s,xs,y,s=110):   # simple gold rings
    def mk():
        im=Image.new('RGBA',(480,560),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((70,190,410,530),outline=(214,150,30,255),width=52); d.ellipse((78,198,402,522),outline=(255,214,96,255),width=26); d.rounded_rectangle((120,70,360,240),40,fill=(255,205,70,255),outline=(170,110,20,255),width=10)
        for x in range(160,330,50):
            for y_ in (110,155,200): d.ellipse((x-19,y_-19,x+19,y_+19),fill=(245,250,255,255),outline=(170,200,230,255),width=4)
        return pm(im.resize((int(s*480/560),s),Image.LANCZOS))
    S=memo(('ring',s),mk)
    def f(F,t):
        for a,x in zip(t0s,xs):
            if t>=a: blit(F,S,x,y,back((t-a)/.25,2.2),(1-ease((t-a)/.4))*40)
    return f
def quote(txt,who,t0,col,cx=560,cy=520,w=780,size=52):
    def mk():
        f=font(size,'800'); L=[];c=''
        for q in txt.split():
            if f.getlength(c+' '+q)>w-130: L.append(c); c=q
            else: c=(c+' '+q).strip()
        L.append(c); h=int(len(L)*size*1.26+150); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),26,fill=(14,14,19,240)); d.rounded_rectangle((0,0,16,h-1),8,fill=col+(255,))
        for i,q in enumerate(L): d.text((60,62+i*size*1.26+size*.1),q,font=f,fill=(255,255,255,255),anchor='lm')
        d.text((60,h-48),who,font=font(34,'800'),fill=col+(255,),anchor='lm'); return pm(im)
    return slide(memo(('q',txt),mk),cx,cy,t0,0,160)
