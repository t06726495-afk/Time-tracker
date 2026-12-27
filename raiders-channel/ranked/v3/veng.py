# veng.py: widescreen 1920x1080 60fps engine. Photos move in two layers (player in front of background), sprites are premultiplied BGRA uint8.
import cv2,numpy as np,math,os,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1); W,H,FPS=1920,1080,60; D=os.path.dirname(os.path.abspath(__file__))+'/'; WHT=(255,255,255); BLK=(8,8,12)
ACC={8:(255,170,40),7:(0,205,215),6:(255,58,58),5:(176,96,255),4:(74,158,255),3:(255,112,24),2:(46,220,120),1:(255,222,0),0:(255,58,58),9:(150,152,165)}   # RGB per rank
bgr=lambda c:(int(c[2]),int(c[1]),int(c[0])); clamp=lambda x,a=0.,b=1.:min(max(x,a),b)
ease=lambda x:1-(1-clamp(x))**3
eio=lambda x:(lambda y:y*y*(3-2*y))(clamp(x))
def back(x,c=1.7): x=clamp(x); return 1+(c+1)*(x-1)**3+c*(x-1)**2
_c={}
def memo(k,f):
    if k not in _c: _c[k]=f()
    return _c[k]
def evict(tag,n):   # keep memory flat over 8 minutes
    K=[k for k in _c if k[0]==tag]
    for k in K[:-n]: del _c[k]
def font(s,w): return memo(('f',int(s),w),lambda:ImageFont.truetype(f'{D}../font/M{w}.ttf',int(s)))
def pm(im):
    a=np.asarray(im.convert('RGBA')).astype(np.float32); a[...,:3]*=a[...,3:]/255; return np.ascontiguousarray(a[...,[2,1,0,3]].round().astype(np.uint8))
def dtxt(d,o,t,f,fill,s,w,it,stroke=0):   # draws text; builds a 5/8 fraction, which the font lacks
    if '⅝' not in t: d.text(o,t,font=f,fill=fill,anchor='ls',stroke_width=stroke); return
    a,b=t.split('⅝'); g=font(s*.56,f'{w}{"i" if it else ""}'); x,y=o; d.text((x,y),a,font=f,fill=fill,anchor='ls',stroke_width=stroke); x+=f.getlength(a)+s*.03
    d.text((x,y-s*.33),'5',font=g,fill=fill,anchor='ls',stroke_width=stroke); d.line((x+s*.24,y+s*.03,x+s*.50,y-s*.74),fill=fill,width=int(s*.075)+2*stroke); d.text((x+s*.42,y),'8',font=g,fill=fill,anchor='ls',stroke_width=stroke); d.text((x+s*.82,y),b,font=f,fill=fill,anchor='ls',stroke_width=stroke)
def T(t,s,col=WHT,it=True,w=900,stroke=0,sc=BLK,glow=None,sh=.55,grad=0):   # text sprite
    def mk():
        f=font(s,f'{w}{"i" if it else ""}'); x0,y0,x1,y1=f.getbbox(t.replace('⅝','8'),stroke_width=stroke); x1+=s*.22*('⅝' in t); P=int(s*.22)+14; w_,h_=int(x1-x0)+2*P,int(s*1.0)+2*P+2*stroke; o=(P-x0,P+stroke+s*.86)
        A=Image.new('L',(w_,h_),0); dtxt(ImageDraw.Draw(A),o,t,f,255,s,w,it,stroke); I=Image.new('L',(w_,h_),0); dtxt(ImageDraw.Draw(I),o,t,f,255,s,w,it)
        C=Image.new('RGBA',(w_,h_),(0,0,0,0))
        if glow: C=Image.composite(Image.new('RGBA',C.size,glow+(255,)),C,Image.new('L',C.size,0)); g=A.filter(ImageFilter.GaussianBlur(s*.10)).point(lambda v:min(255,int(v*.9))); C=Image.new('RGBA',C.size,glow+(0,)); C.putalpha(g)
        elif sh: g=A.filter(ImageFilter.GaussianBlur(s*.07)).point(lambda v:int(min(255,v*1.5)*sh)); C.putalpha(g)
        if stroke: q=Image.new('RGBA',C.size,sc+(255,)); q.putalpha(A); C.alpha_composite(q)
        q=Image.new('RGBA',C.size,col+(255,))
        if grad: y=np.linspace(1,0,h_)[:,None,None]; a=np.clip(np.array(col)*(1-grad*(1-y)),0,255); q=Image.fromarray(np.concatenate([np.broadcast_to(a,(h_,w_,3)),np.full((h_,w_,1),255.)],2).astype(np.uint8),'RGBA')
        q.putalpha(I); C.alpha_composite(q); return pm(C)
    return memo(('T',t,int(s),col,it,w,stroke,sc,glow,sh,grad),mk)
def tw(t,s,it=True,w=900): t=t.replace('⅝','8'); return font(s,f'{w}{"i" if it else ""}').getlength(t)
def fit(t,s,mw,it=True,w=900): return int(min(s,s*mw/max(1,tw(t,s,it,w))))
def over(R,o):
    ia=255-o[...,3]; cv2.multiply(R,cv2.merge((ia,ia,ia)),R,1/255.); cv2.add(R,o[...,:3],R)
def blit(F,S,cx,cy,sc=1.,rot=0.,op=1.,ax=.5,ay=.5):
    if op<=.01 or sc<=.01: return
    h,w=S.shape[:2]; cx+=(.5-ax)*w*sc; cy+=(.5-ay)*h*sc; r=math.radians(rot); c,s=math.cos(r)*sc,math.sin(r)*sc
    ex=(abs(c)*w+abs(s)*h)/2+1; ey=(abs(s)*w+abs(c)*h)/2+1; x0,x1=max(0,int(cx-ex)),min(W,int(cx+ex)+1); y0,y1=max(0,int(cy-ey)),min(H,int(cy+ey)+1)
    if x1-x0<2 or y1-y0<2: return
    M=np.float32([[c,-s,cx-x0-c*w/2+s*h/2],[s,c,cy-y0-s*w/2-c*h/2]]); o=cv2.warpAffine(S,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderValue=0)
    if op<.995: o=cv2.convertScaleAbs(o,alpha=op)
    over(F[y0:y1,x0:x1],o)
def rect(F,x0,y0,x1,y1,c,op=1.):
    x0,x1=int(max(0,x0)),int(min(W,x1)); y0,y1=int(max(0,y0)),int(min(H,y1))
    if x1<=x0 or y1<=y0: return
    R=F[y0:y1,x0:x1]; 
    if op>=.995: R[:]=bgr(c)
    else: cv2.addWeighted(R,1-op,np.full_like(R,bgr(c)),op,0,R)
def box(w,h,r,fill,op=255,line=None,lw=0):
    def mk():
        im=Image.new('RGBA',(w*2+8,h*2+8),(0,0,0,0)); ImageDraw.Draw(im).rounded_rectangle((4,4,w*2+3,h*2+3),r*2,fill=(fill+(op,)) if fill else None,outline=(line+(255,)) if line else None,width=lw*2); return pm(im.resize((w+4,h+4),Image.LANCZOS))
    return memo(('b',w,h,r,fill,op,line,lw),mk)
def dim(F,k): cv2.convertScaleAbs(F,F,k)
# ---------- plates: dark base with the rank's colour and its own moving pattern
def pattern(k,w,h,col):
    im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im)
    if k==8:
        for j,y in enumerate(range(0,h,54)):
            for x in range((j%2)*27,w,54): r=3+15*(y/h)**2; d.ellipse((x-r,y-r,x+r,y+r),fill=255)
    elif k==7:
        for y in range(0,h,120): d.rectangle((0,y,w,y+34),fill=255)
    elif k==6:
        for i,x in enumerate(range(0,w,104)): d.rectangle((x,h*(.2+.6*((i*37)%11)/11),x+58,h),fill=255)
    elif k==5:
        for y in range(-200,h+300,190): d.line([(0,y+300),(w/2,y),(w,y+300)],fill=255,width=46)
    elif k==4:
        for j,y in enumerate(range(0,h,170)):
            for x in range(-(j%2)*160,w,320): d.rounded_rectangle((x+8,y+8,x+312,y+162),14,outline=255,width=10)
    elif k==3:
        for r in range(150,2600,130): d.ellipse((w-r*1.0,h-r*1.1,w+r*1.0,h+r*1.1),outline=255,width=36)
    elif k==2:
        for a in range(0,360,15): x,y=w/2,h*.42; p=lambda q:(x+2400*math.cos(math.radians(q)),y+2400*math.sin(math.radians(q))); d.polygon([(x,y),p(a),p(a+7)],fill=255)
    else:
        rng=np.random.default_rng(4)
        for _ in range(170): y=rng.integers(0,h); x=rng.integers(-300,w); L=rng.integers(200,900); q=int(rng.integers(3,16)); d.polygon([(x,y),(x+L,y-L*.12),(x+L,y-L*.12+q)],fill=int(rng.integers(90,255)))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(1.2)),np.float32)/255
def plate(k):
    def mk():
        w,h=W+160,H+160; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); a=np.array(ACC[k],np.float32)
        if k==1:
            g=np.clip(1-np.hypot((xx-w/2)/w,(yy-h*.42)/h)*1.0,0,1)[...,None]; b=np.array((255,196,0),np.float32)*(1-g)+np.array((255,236,60),np.float32)*g; p=pattern(1,w,h,a)[...,None]; b=b*(1-p*.75)+np.array((255,120,0),np.float32)*p*.75
        else:
            g=np.exp(-(((xx-w*.60)/(w*.50))**2+((yy-h*.42)/(h*.62))**2))[...,None]; b=np.array((9,10,15),np.float32)+a*.30*g; p=pattern(k,w,h,a)[...,None]; b=b+a*p*(.05+.16*g)
            v=np.clip(1.15-.55*(yy/h)**2,0,1)[...,None]; b=b*v
        rng=np.random.default_rng(1); b=b+rng.normal(0,1.6,b.shape[:2])[...,None]; return b.clip(0,255).astype(np.uint8)[...,::-1].copy()
    return memo(('plate',k),mk)
def Plate(k):
    def f(F,t,u,d): 
        P=plate(k); a=t*(26 if k!=1 else 0); x=80+60*math.sin(t*.35); y=(80+40*math.cos(t*.3)) if k!=5 else 80+((-t*60)%190)*.4
        if k==1: x=(t*900)%150; y=80-x*.12+20
        x,y=int(clamp(x,0,159)),int(clamp(y,0,159)); F[:]=P[y:y+H,x:x+W]
    return f
# ---------- photos
def img(n,kind=''):
    def mk():
        e='.png' if kind=='_m' else '.jpg'; p=f'{D}pp/{n}{kind}{e}'; p=p if os.path.exists(p) else f'{D}../v2/pp/{n}{kind}{e}'; a=trim(n,cv2.imread(p,0 if kind=='_m' else 1))
        if kind!='_m': x=a.astype(np.float32)/255; g=x.mean(2,keepdims=True); x=g+(x-g)*1.12; x=x*1.0+.10*(x-.5)*(1-np.abs(x-.5)*1.2); a=(x*255).clip(0,255).astype(np.uint8)
        return a
    v=memo(('i',n,kind),mk); evict('i',14); return v
TRIM=dict(gdak=(0,.115,1,1),Wjcatch=(0,0,.885,1),Wfan=(0,.055,1,1),Wmsb=(0,0,.955,1),ksnap=(0,.07,1,1),kpile=(0,.07,1,1),kend=(0,.035,1,1),Weover=(0,.025,1,1),vrec3=(0,.035,1,1),cam=(0,0,.94,1),Wscatch=(0,0,.955,1),Wsair=(0,0,.96,1),Wsspin=(0,0,.985,1),Whaway=(0,0,.98,1),Whcov=(0,0,.98,1),dkint=(0,.045,1,1),dk14=(0,.03,1,1),Wrdrop=(0,0,.985,1),Wstiff=(0,.012,1,1),Wbjoke=(0,.012,.985,1),tbband=(0,.025,1,1),tb40=(0,0,.985,1),pkste=(0,.01,1,1),Wjthrow=(0,.012,1,1))   # crop the frame edge: half-cut graphics, border lines
def trim(n,a):
    if a is None or n not in TRIM: return a
    h,w=a.shape[:2]; x0,y0,x1,y1=TRIM[n]; return a[int(y0*h):int(y1*h),int(x0*w):int(x1*w)].copy()
class Photo:   # at: F fills the frame, R / L keep the player on that side with room for text on the other; scrim darkens a side of a full photo
    def __init__(s,n,at='F',fx=.5,fy=.5,z=(1.03,1.11),pan=(0,0),par=.05,k=0,gray=False,dark=1.,punch=.10,flip=False,rot=(0,0),shake=0,scrim=None,x0=None,fade=460,under=()): s.__dict__.update({a:b for a,b in locals().items() if a!='s'})
    def bake(s):
        key=('bk',id(s))
        def mk():
            a=img(s.n); m=img(s.n,'_m')
            if s.flip: a=a[:,::-1]; m=m[:,::-1]
            if s.gray: g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); a=cv2.merge((g,g,g))
            h,w=a.shape[:2]; mm=m.astype(np.float32)/255; ys,xs=np.mgrid[0:h:8,0:w:8]; q=mm[::8,::8]; cx,cy=(float((xs*q).sum()/max(1,q.sum())),float((ys*q).sum()/max(1,q.sum())))
            fg=np.dstack([(a*mm[...,None]).astype(np.uint8),m]); X0,RW=dict(F=(0,W),R=(s.x0 or 600,W-(s.x0 or 600)),L=(0,s.x0 or 1330))[s.at]; b0=max(RW/w,H/h); sm3=lambda f:f*f*(3-2*f)
            X=np.arange(X0,X0+RW,dtype=np.float32); Y=np.arange(H,dtype=np.float32); hf=.45+.55*sm3(np.clip((X-40)/230,0,1)); vf=1-.62*sm3(np.clip((Y-(H-330))/330,0,1)); vf*=.80+.20*np.clip(Y/130,0,1)
            if s.at=='R': hf=sm3(np.clip((X-X0)/s.fade,0,1))
            if s.at=='L': hf=hf*sm3(np.clip((X0+RW-X)/s.fade,0,1))
            if s.scrim=='L': hf=hf*(.26+.74*sm3(np.clip((X-620)/560,0,1)))
            if s.scrim=='R': hf=hf*(.26+.74*sm3(np.clip((W-560-X)/560,0,1)))
            if s.scrim=='B': vf=vf*(1-.55*sm3(np.clip((Y-430)/330,0,1)))
            g=(vf[:,None]*hf[None])*s.dark; g3=np.repeat((g*255).astype(np.uint8)[...,None],3,2); g4=np.repeat((g*255).astype(np.uint8)[...,None],4,2)
            sm=cv2.GaussianBlur(cv2.resize(a,(96,54)),(0,0),6); fill=cv2.resize(sm,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)*.34; ac=np.array(bgr(ACC[s.k]),np.float32); yy=np.linspace(0,1,H)[:,None,None]
            fill=fill*(1-.45*np.clip((yy-.6)/.4,0,1))+ac*.085
            if s.k==1 and not s.gray and s.at!='F': fill=plate(1)[60:60+H,40:40+W].astype(np.float32)*(.94-.30*yy)
            elif s.at=='F': fill*=.35
            fill[:,X0:X0+RW]*=(1-(g if s.at=='F' else hf[None]*np.ones((H,1),np.float32)))[...,None]; return a,fg,b0,cx,cy,g3,g4,fill.clip(0,255).astype(np.uint8),X0,RW
        v=memo(key,mk); evict('bk',4); return v
    def __call__(s,F,t,u,d):
        a,fg,b0,cx,cy,g3,g4,fill,X0,RW=s.bake(); h,w=a.shape[:2]; p=u/max(d,.1); e=ease(u/.32); z=b0*(s.z[0]+(s.z[1]-s.z[0])*p+s.punch*(1-e)); r=math.radians(s.rot[0]+(s.rot[1]-s.rot[0])*eio(p))
        ox=(RW/2)-(w*s.fx)*z+s.pan[0]*(p-.5); oy=(H/2)-(h*s.fy)*z+s.pan[1]*(p-.5)
        if r==0: ox=min(0,max(RW-w*z,ox)); oy=min(0,max(H-h*z,oy))
        if s.shake: q=s.shake*math.exp(-u*9); ox+=q*math.sin(u*95); oy+=q*math.cos(u*83)
        c,sn=math.cos(r)*z,math.sin(r)*z; M=np.float32([[c,-sn,ox],[sn,c,oy]])
        if r: X=np.array([w*s.fx,h*s.fy]); M[:,2]=np.array([RW/2+s.pan[0]*(p-.5),H/2+s.pan[1]*(p-.5)])-M[:,:2]@X
        o=cv2.warpAffine(a,M,(RW,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101); cv2.multiply(o,g3,o,1/255.); F[:]=fill; R=F[:,X0:X0+RW]; cv2.add(R,o,R)
        for el in s.under: el(F,t)
        if s.par:
            k=1+s.par*(.25+.75*p); C=np.array([cx,cy]); M2=M.copy(); M2[:,:2]*=k; M2[:,2]=M[:,:2]@C+M[:,2]-M2[:,:2]@C; f=cv2.warpAffine(fg,M2,(RW,H),flags=cv2.INTER_LINEAR,borderValue=0); cv2.multiply(f,g4,f,1/255.); over(R,f)
def cutspr(n,h,glow=None,flip=False,gray=False,box_=None,fb=.16):   # player cutout with a coloured rim
    def mk():
        a=img(n); m=img(n,'_m')
        if box_: x0,y0,x1,y1=[int(v) for v in (box_[0]*a.shape[1],box_[1]*a.shape[0],box_[2]*a.shape[1],box_[3]*a.shape[0])]; a=a[y0:y1,x0:x1]; m=m[y0:y1,x0:x1]
        nb,lb,st,_=cv2.connectedComponentsWithStats((m>90).astype(np.uint8)); keep=1+np.argmax(st[1:,4]); mk_=cv2.dilate((lb==keep).astype(np.uint8),np.ones((9,9),np.uint8)); m=(m*mk_).astype(np.uint8); ys,xs=np.where(m>40); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
        if flip: a=a[:,::-1]; m=m[:,::-1]
        if gray: g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); a=cv2.merge((g,g,g))
        w=round(h*a.shape[1]/a.shape[0]); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if h<a.shape[0] else cv2.INTER_CUBIC); m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA); q=int(h*fb); m=(m*np.concatenate([np.ones(h-q),np.linspace(1,0,q)**.8])[:,None]).astype(np.uint8) if q else m; P=70 if glow else 0
        a=cv2.copyMakeBorder(a,P,P,P,P,cv2.BORDER_CONSTANT); m=cv2.copyMakeBorder(m,P,P,P,P,cv2.BORDER_CONSTANT); mf=m.astype(np.float32)/255; o=a*mf[...,None]; al=mf
        if glow: g=np.maximum(cv2.GaussianBlur(cv2.dilate(mf,np.ones((13,13))),(0,0),4),cv2.GaussianBlur(mf,(0,0),30)*.75); o=o+np.array(bgr(glow),np.float32)*(g*(1-mf))[...,None]; al=mf+g*(1-mf)
        return np.dstack([o,al*255]).clip(0,255).astype(np.uint8)
    return memo(('cs',n,h,glow,flip,gray,box_,fb),mk)
# ---------- moving elements: el(F,t)
def pop(S,cx,cy,t0,t1=1e9,rot=0,ax=.5,ay=.5,big=False):   # slams (big: from large) or pops
    def f(F,t):
        u=(t-t0)
        if u<0 or t>=t1: return
        k=(1+1.1*(1-ease(u/.16))) if big else (.5+.5*back(u/.24)); blit(F,S,cx,cy,k*(1+.012*min(u,3)),rot,clamp(u/.07),ax,ay)
    return f
def slide(S,cx,cy,t0,dx=0,dy=160,t1=1e9,ax=.5,ay=.5,rot=0,dur=.34):
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        e=1-ease(u/dur); blit(F,S,cx+dx*e,cy+dy*e,1,rot,clamp(u/.12),ax,ay)
    return f
def count(v0,v1,t0,dur,fmt,size,col,cx,cy,t1=1e9,glow=None,rot=0,mw=765,**kw):   # rolling number
    s=fit(fmt(v1),size,mw)
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        v=v0+(v1-v0)*(ease(u/dur) if u<dur else 1); q=1+.16*max(0,1-abs(u-dur)/.12) if u>dur-.02 else 1
        blit(F,T(fmt(v),s,col,glow=glow,**kw),cx,cy,q*(.8+.2*back(u/.2)),rot,clamp(u/.08))
    return f
def tag(t,cx,cy,t0,col,s=46,fg=BLK,t1=1e9,rot=0):   # solid label
    def mk():
        f=font(s,'900'); w=int(f.getlength(t)+s*1.1); h=int(s*1.62); im=Image.new('RGBA',(w+30,h+30),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rounded_rectangle((15,20,15+w,20+h),14,fill=150); im.putalpha(g.filter(ImageFilter.GaussianBlur(7))); q=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(q); d.rounded_rectangle((15,13,15+w,13+h),14,fill=col+(255,)); d.text((15+w/2,13+h/2),t,font=f,fill=fg+(255,),anchor='mm'); im.alpha_composite(q); return pm(im)
    return pop(memo(('tag',t,s,col,fg),mk),cx,cy,t0,t1,rot)
def ring(cx,cy,rx,ry,t0,col=(255,40,40),th=12,t1=1e9,rot=0):
    def f(F,t):
        u=ease((t-t0)/.35)
        if t<t0 or t>=t1: return
        q=np.linspace(-2.3,-2.3+2*math.pi*1.05*u,max(3,int(70*u)+2)); k=1+.04*np.sin(q*1.5+1); X,Y=rx*k*np.cos(q),ry*k*np.sin(q); c,d=math.cos(math.radians(rot)),math.sin(math.radians(rot)); P=np.stack([cx+c*X-d*Y,cy+d*X+c*Y],1); I=[np.int32(P*16)]
        cv2.polylines(F,I,False,(0,0,0),th+8,cv2.LINE_AA,4); cv2.polylines(F,I,False,bgr(col),th,cv2.LINE_AA,4)
    return f
def path(pts,t0,dur,col=WHT,th=14,head=True,dash=False,t1=1e9,edge=True):   # line that draws itself through points (smooth)
    P=np.array(pts,np.float32); n=len(P); tt=np.linspace(0,1,n); q=np.linspace(0,1,120)
    if n==3: a,b,c=P; C=np.outer((1-q)**2,a)+np.outer(2*q*(1-q),2*b-(a+c)/2)+np.outer(q**2,c)
    else: C=np.stack([np.interp(q,tt,P[:,0]),np.interp(q,tt,P[:,1])],1)
    def f(F,t):
        u=eio((t-t0)/dur)
        if t<t0 or t>=t1: return
        m=max(2,int(120*u)); L=C[:m]
        for cc,w in (((0,0,0),th+9),(bgr(col),th)) if edge else ((bgr(col),th),):
            if dash:
                for i in range(0,m-4,9): cv2.polylines(F,[np.int32(L[i:i+5]*16)],False,cc,w,cv2.LINE_AA,4)
            else: cv2.polylines(F,[np.int32(L*16)],False,cc,w,cv2.LINE_AA,4)
            if head and m>8:
                e=L[-1]; v=L[-1]-L[-7]; an=math.atan2(v[1],v[0]); z=th*3.0+(w-th)*.8; tip=e+np.array([math.cos(an),math.sin(an)])*z*.6; pp=np.array([tip,e+z*np.array([math.cos(an+2.45),math.sin(an+2.45)]),e+z*np.array([math.cos(an-2.45),math.sin(an-2.45)])]); cv2.fillPoly(F,[np.int32(pp*16)],cc,cv2.LINE_AA,4)
    return f
def flash(F,k,c=WHT):
    if k>.01: cv2.addWeighted(F,1-k,np.full_like(F,bgr(c)),k,0,F)
