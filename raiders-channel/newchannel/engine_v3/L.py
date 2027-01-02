# L.py: documentary engine, 1920x1080 60fps. Photos move in two layers (person in front of background); video clips can be slowed with optical flow; text wipes, stamps, typewriter
import cv2,numpy as np,math,os,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1); W,H,FPS=1920,1080,60; D=os.path.dirname(os.path.abspath(__file__))+'/'; WHT=(245,243,238); INK=(12,13,18); RED=(226,42,42); GRN=(60,190,110); GLD=(240,190,80)
ACC={7:(244,122,38),6:(222,44,72),5:(158,104,250),4:(96,176,236),3:(236,48,44),2:(246,178,60),1:(232,226,212),0:(236,196,96)}   # one accent per story
bgr=lambda c:(int(c[2]),int(c[1]),int(c[0])); clamp=lambda x,a=0.,b=1.:min(max(x,a),b)
ease=lambda x:1-(1-clamp(x))**3
eio=lambda x:(lambda y:y*y*(3-2*y))(clamp(x))
def back(x,c=1.4): x=clamp(x); return 1+(c+1)*(x-1)**3+c*(x-1)**2
_c={}
def memo(k,f):
    if k not in _c: _c[k]=f()
    return _c[k]
def evict(tag,n):
    K=[k for k in _c if k[0]==tag]
    for k in K[:-n]: del _c[k]
def font(s,w='An'): return memo(('f',int(s),w),lambda:ImageFont.truetype(f'{D}font/{ {"M7":"M700","M8":"M800","M9":"M900"}.get(w,w)}.ttf',int(s)))
def pm(im):
    a=np.asarray(im.convert('RGBA')).astype(np.float32); a[...,:3]*=a[...,3:]/255; return np.ascontiguousarray(a[...,[2,1,0,3]].round().astype(np.uint8))
def tw(t,s,f='An',tr=0): return font(s,f).getlength(t)+tr*s*max(0,len(t)-1)
def fit(t,s,mw,f='An',tr=0): return int(min(s,s*mw/max(1,tw(t,s,f,tr))))
def _draw(d,x,y,t,f,s,fill,tr,stroke=0):
    if not tr: d.text((x,y),t,font=f,fill=fill,anchor='ls',stroke_width=stroke); return
    for c in t: d.text((x,y),c,font=f,fill=fill,anchor='ls',stroke_width=stroke); x+=f.getlength(c)+tr*s
def T(t,s,col=WHT,f='An',tr=0,stroke=0,sc=INK,glow=None,sh=.6,out=0):   # text sprite; tr = letter spacing; out = outline only
    s=int(s)
    def mk():
        F_=font(s,f); wd=tw(t,s,f,tr); P=int(s*.22)+18; asc=int(s*1.12); w_,h_=int(wd)+2*P,int(s*1.42)+2*P; o=(P,P+asc); A=Image.new('L',(w_,h_),0); _draw(ImageDraw.Draw(A),*o,t,F_,s,255,tr,stroke); C=Image.new('RGBA',(w_,h_),(0,0,0,0))
        if glow: g=A.filter(ImageFilter.GaussianBlur(max(6,s*.14))).point(lambda v:min(255,int(v*.95))); C=Image.new('RGBA',C.size,glow+(0,)); C.putalpha(g)
        elif sh: g=A.filter(ImageFilter.GaussianBlur(max(3,s*.06))).point(lambda v:int(min(255,v*1.5)*sh)); C.putalpha(g)
        if stroke: q=Image.new('RGBA',C.size,sc+(255,)); q.putalpha(A); C.alpha_composite(q)
        I=Image.new('L',(w_,h_),0); _draw(ImageDraw.Draw(I),*o,t,F_,s,255,tr)
        if out: B=Image.new('L',(w_,h_),0); _draw(ImageDraw.Draw(B),*o,t,F_,s,255,tr,out); I=Image.fromarray(np.clip(np.asarray(B).astype(int)-np.asarray(I),0,255).astype(np.uint8))
        q=Image.new('RGBA',C.size,col+(255,)); q.putalpha(I); C.alpha_composite(q); bb=font(s,f).getbbox('H8',anchor='ls'); cy=o[1]+(bb[1]+bb[3])/2; top=int(cy-h_/2)   # centre the capitals on the sprite centre
        if top>0: C=C.crop((0,2*top if False else 0,w_,h_))
        a=pm(C); pad=int(round(2*cy-h_)); return cv2.copyMakeBorder(a,0,max(0,pad),0,0,cv2.BORDER_CONSTANT) if pad>0 else cv2.copyMakeBorder(a,max(0,-pad),0,0,0,cv2.BORDER_CONSTANT)
    return memo(('T',t,s,col,f,tr,stroke,sc,glow,sh,out),mk)
pads=lambda s:int(s*.22)+18
def over(R,o):
    ia=255-o[...,3]; cv2.multiply(R,cv2.merge((ia,ia,ia)),R,1/255.); cv2.add(R,o[...,:3],R)
def blit(F,S,cx,cy,sc=1.,rot=0.,op=1.,ax=.5,ay=.5):
    if op<=.01 or sc<=.01: return
    h,w=S.shape[:2]
    if rot==0 and abs(sc-1)<1e-4:   # fast path
        x,y=int(round(cx-ax*w)),int(round(cy-ay*h)); x0,y0=max(0,x),max(0,y); x1,y1=min(F.shape[1],x+w),min(F.shape[0],y+h)
        if x1<=x0 or y1<=y0: return
        o=S[y0-y:y1-y,x0-x:x1-x]; over(F[y0:y1,x0:x1],o if op>=.995 else cv2.convertScaleAbs(o,alpha=op)); return
    cx+=(.5-ax)*w*sc; cy+=(.5-ay)*h*sc; r=math.radians(rot); c,s=math.cos(r)*sc,math.sin(r)*sc; HH,WW=F.shape[:2]
    ex=(abs(c)*w+abs(s)*h)/2+1; ey=(abs(s)*w+abs(c)*h)/2+1; x0,x1=max(0,int(cx-ex)),min(WW,int(cx+ex)+1); y0,y1=max(0,int(cy-ey)),min(HH,int(cy+ey)+1)
    if x1-x0<2 or y1-y0<2: return
    M=np.float32([[c,-s,cx-x0-c*w/2+s*h/2],[s,c,cy-y0-s*w/2-c*h/2]]); o=cv2.warpAffine(S,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderValue=0)
    if op<.995: o=cv2.convertScaleAbs(o,alpha=op)
    over(F[y0:y1,x0:x1],o)
def blitadd(F,S,cx,cy,op=1.):   # light: adds a BGR sprite
    h,w=S.shape[:2]; x,y=int(cx-w/2),int(cy-h/2); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or op<=.01: return
    o=S[y0-y:y1-y,x0-x:x1-x]; R=F[y0:y1,x0:x1]; cv2.add(R,o if op>=.995 else cv2.convertScaleAbs(o,alpha=op),R)
def rect(F,x0,y0,x1,y1,c,op=1.):
    x0,x1=int(max(0,x0)),int(min(W,x1)); y0,y1=int(max(0,y0)),int(min(H,y1))
    if x1<=x0 or y1<=y0 or op<=0: return
    R=F[y0:y1,x0:x1]
    if op>=.995: R[:]=bgr(c)
    else: cv2.addWeighted(R,1-op,np.full_like(R,bgr(c)),op,0,R)
def box(w,h,r,fill,op=255,line=None,lw=0,shadow=0):
    w,h=int(w),int(h)
    def mk():
        P=4+shadow*2; im=Image.new('RGBA',(w+2*P,h+2*P),(0,0,0,0)); k=2; g=Image.new('RGBA',(w*k+8,h*k+8),(0,0,0,0)); ImageDraw.Draw(g).rounded_rectangle((4,4,w*k+3,h*k+3),r*k,fill=(fill+(op,)) if fill else None,outline=(line+(255,)) if line else None,width=lw*k); g=g.resize((w+4,h+4),Image.LANCZOS)
        if shadow: q=Image.new('L',im.size,0); ImageDraw.Draw(q).rounded_rectangle((P,P+shadow*.4,P+w,P+h+shadow*.4),r,fill=170); im.putalpha(q.filter(ImageFilter.GaussianBlur(shadow*.7)))
        im.alpha_composite(g,(P-2,P-2)); return pm(im)
    return memo(('b',w,h,r,fill,op,line,lw,shadow),mk)
def line(F,a,b,c,th): cv2.line(F,(int(a[0]*16),int(a[1]*16)),(int(b[0]*16),int(b[1]*16)),bgr(c),int(th),cv2.LINE_AA,4)
def dim(F,k): cv2.convertScaleAbs(F,F,k)
def tint(F,c,op): cv2.addWeighted(F,1-op,np.full_like(F,bgr(c)),op,0,F)
# ---------- backgrounds
def img(n,kind=''):
    def mk(): return cv2.imread(f'{D}pp/{n}{kind}'+('.png' if kind=='_m' else '.jpg'),0 if kind=='_m' else 1)
    v=memo(('i',n,kind),mk); evict('i',12); return v
def room(k):   # dark room: soft light from above in the story's colour, haze, fine grain
    def mk():
        w,h=W+120,H+80; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); a=np.array(bgr(ACC[k]),np.float32); b=np.zeros((h,w,3),np.float32)+np.array((17,13,12),np.float32)
        g=np.exp(-(((xx-w*.62)/(w*.42))**2+((yy-h*.30)/(h*.55))**2)); b+=a*g[...,None]*.20
        for x0,wd,s in ((.30,.05,.10),(.58,.08,.15),(.80,.05,.10)):   # beams
            c=(xx-w*x0)-(yy)*(x0-.55)*.9; q=np.exp(-(c/(w*wd*(.35+yy/h*1.1)))**2)*np.exp(-yy/(h*.75)); b+=(a*.6+90)*q[...,None]*s
        b*=(1-.55*np.clip((yy/h-.55)/.45,0,1)**1.5)[...,None]; r=np.random.default_rng(3); n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),.8)*3.4; b+=n[...,None]+r.normal(0,.8,(h,w,1)); return b.clip(0,255).astype(np.uint8)
    return memo(('room',k),mk)
def Room(k,drift=1):
    def f(F,t,u,d): P=room(k); x=int(60+50*math.sin(t*.21)*drift); y=int(40+34*math.cos(t*.17)*drift); F[:]=P[y:y+H,x:x+W]
    f.dust=1; return f
def Black(F,t,u,d): F[:]=8
def paper(w,h,seed=1,tone=(236,228,208)):   # aged paper sprite, BGR
    def mk():
        r=np.random.default_rng(seed); a=np.zeros((h,w),np.float32)
        for s,k in ((90,5),(30,3),(6,2.2),(1,2.6)): n=cv2.resize(r.normal(0,1,(max(2,h//s),max(2,w//s))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); a+=n*k
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32); e=np.minimum.reduce([xx,yy,w-xx,h-yy]); a-=26*np.exp(-e/46); return (np.array(bgr(tone),np.float32)+a[...,None]).clip(0,255).astype(np.uint8)
    return memo(('pap',w,h,seed,tone),mk)
class Photo:   # at: F fills the frame, R / L keeps the picture on that side with room for text on the other
    def __init__(s,n,at='F',fx=.5,fy=.42,z=(1.02,1.10),pan=(0,0),par=.045,k=0,gray=0.,dark=1.,punch=.05,flip=False,rot=(0,0),shake=0,scrim=None,x0=None,fade=520,tintc=None,sat=.94,low=.60): s.__dict__.update({a:b for a,b in locals().items() if a!='s'})
    def bake(s):
        def mk():
            a=img(s.n); m=img(s.n,'_m')
            if s.flip: a=a[:,::-1].copy(); m=m[:,::-1].copy()
            x=a.astype(np.float32)/255; g=x@np.array([.114,.587,.299],np.float32); st=s.sat*(1-s.gray); x=g[...,None]+(x-g[...,None])*st; x=x+.12*(x-.5)*(1-np.abs(x-.5)*1.4)
            if s.tintc: x=x*(1-.30)+.30*g[...,None]*np.array(bgr(s.tintc),np.float32)/255*1.35
            a=(x*255).clip(0,255).astype(np.uint8); h,w=a.shape[:2]; mm=m.astype(np.float32)/255; ys,xs=np.mgrid[0:h:8,0:w:8]; q=mm[::8,::8]; cx,cy=(float((xs*q).sum()/max(1,q.sum())),float((ys*q).sum()/max(1,q.sum()))); fg=np.dstack([(a*mm[...,None]).astype(np.uint8),m])
            X0,RW=dict(F=(0,W),R=(s.x0 or 640,W-(s.x0 or 640)),L=(0,s.x0 or 1280))[s.at]; b0=max(RW/w,H/h); sm3=lambda f:f*f*(3-2*f); X=np.arange(X0,X0+RW,dtype=np.float32); Y=np.arange(H,dtype=np.float32)
            hf=np.minimum(.62+.38*sm3(np.clip(X/300,0,1)),.62+.38*sm3(np.clip((W-X)/300,0,1))); vf=1-(1-(1-s.low))*0-s.low*sm3(np.clip((Y-(H-330))/330,0,1)); vf*=.72+.28*np.clip(Y/170,0,1)
            if s.at=='R': hf=hf*sm3(np.clip((X-X0)/s.fade,0,1))
            if s.at=='L': hf=hf*sm3(np.clip((X0+RW-X)/s.fade,0,1))
            if s.scrim=='L': hf=hf*(.20+.80*sm3(np.clip((X-520)/700,0,1)))
            if s.scrim=='R': hf=hf*(.20+.80*sm3(np.clip((W-520-X)/700,0,1)))
            if s.scrim=='A': hf=hf*.42
            g=(vf[:,None]*hf[None])*s.dark; g3=np.repeat((g*255).astype(np.uint8)[...,None],3,2); g4=np.repeat((g*255).astype(np.uint8)[...,None],4,2); fill=None
            if s.at!='F': fill=room(s.k)[40:40+H,60:60+W].astype(np.float32); fill[:,X0:X0+RW]*=(1-hf[None]*np.ones((H,1),np.float32)*.9)[...,None]; fill=fill.clip(0,255).astype(np.uint8)
            return a,fg,b0,cx,cy,g3,g4,fill,X0,RW
        v=memo(('bk',id(s)),mk); evict('bk',4); return v
    def __call__(s,F,t,u,d):
        a,fg,b0,cx,cy,g3,g4,fill,X0,RW=s.bake(); h,w=a.shape[:2]; p=u/max(d,.1); e=ease(u/.45); z=b0*(s.z[0]+(s.z[1]-s.z[0])*p+s.punch*(1-e)); r=math.radians(s.rot[0]+(s.rot[1]-s.rot[0])*eio(p))
        ox=(RW/2)-(w*s.fx)*z+s.pan[0]*(p-.5); oy=(H/2)-(h*s.fy)*z+s.pan[1]*(p-.5)
        if r==0: ox=min(0,max(RW-w*z,ox)); oy=min(0,max(H-h*z,oy))
        if s.shake: q=s.shake*math.exp(-u*7); ox+=q*math.sin(u*80); oy+=q*math.cos(u*71)
        c,sn=math.cos(r)*z,math.sin(r)*z; M=np.float32([[c,-sn,ox],[sn,c,oy]])
        if r: X=np.array([w*s.fx,h*s.fy]); M[:,2]=np.array([RW/2+s.pan[0]*(p-.5),H/2+s.pan[1]*(p-.5)])-M[:,:2]@X
        o=cv2.warpAffine(a,M,(RW,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101); cv2.multiply(o,g3,o,1/255.)
        if fill is None: F[:]=o; R=F
        else: F[:]=fill; R=F[:,X0:X0+RW]; cv2.add(R,o,R)
        if s.par:
            k=1+s.par*(.2+.8*p); C=np.array([cx,cy]); M2=M.copy(); M2[:,:2]*=k; M2[:,2]=M[:,:2]@C+M[:,2]-M2[:,:2]@C; f=cv2.warpAffine(fg,M2,(RW,H),flags=cv2.INTER_LINEAR,borderValue=0); cv2.multiply(f,g4,f,1/255.); over(R,f)
def solidm(n):   # person mask: biggest blob, small holes filled
    def mk():
        m=img(n,'_m'); nb,lb,st,_=cv2.connectedComponentsWithStats((m>90).astype(np.uint8)); keep=1+np.argmax(st[1:,4]); b=(lb==keep).astype(np.uint8); inv=cv2.copyMakeBorder(1-b,1,1,1,1,cv2.BORDER_CONSTANT,value=1); nb,lb2,st,_=cv2.connectedComponentsWithStats(inv,connectivity=4); fillm=np.zeros_like(b); 
        for j in range(1,nb):
            if st[j,4]<.012*b.size and lb2[0,0]!=j: fillm|=(lb2[1:-1,1:-1]==j).astype(np.uint8)
        d=cv2.dilate(b,np.ones((9,9),np.uint8)); return np.maximum((m*d),fillm*255).astype(np.uint8)
    return memo(('sm',n),mk)
def cutspr(n,h,glow=None,flip=False,gray=0.,box_=None,fb=.16,mode='',al=1.,solid=0,tl=0):   # person cutout, h px tall. mode sil: dark figure with a lit edge
    def mk():
        a=img(n).copy(); m=solidm(n).copy()
        if solid: m=np.where(cv2.morphologyEx((m>40).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((41,41),np.uint8))>0,np.maximum(m,235),m).astype(np.uint8)
        if box_: x0,y0,x1,y1=[int(v) for v in (box_[0]*a.shape[1],box_[1]*a.shape[0],box_[2]*a.shape[1],box_[3]*a.shape[0])]; a=a[y0:y1,x0:x1]; m=m[y0:y1,x0:x1]
        ys,xs=np.where(m>60); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
        if flip: a=a[:,::-1]; m=m[:,::-1]
        if gray: g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); a=cv2.addWeighted(cv2.merge((g,g,g)),gray,a,1-gray,0)
        w=round(h*a.shape[1]/a.shape[0]); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if h<a.shape[0] else cv2.INTER_CUBIC); m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA); q=int(h*fb); m=(m*np.concatenate([np.ones(h-q),np.linspace(1,0,q)**.8])[:,None]).astype(np.uint8) if q else m
        P=60; a=cv2.copyMakeBorder(a,P,P,P,P,cv2.BORDER_CONSTANT); m=cv2.copyMakeBorder(m,P,P,P,P,cv2.BORDER_CONSTANT); mf=m.astype(np.float32)/255
        if mode=='sil':
            up=cv2.warpAffine(mf,np.float32([[1,0,0],[0,1,7]]),(mf.shape[1],mf.shape[0])); rim=np.clip(mf-cv2.GaussianBlur(up,(0,0),2.4),0,1)*(mf); inn=np.clip(1-cv2.GaussianBlur(mf,(0,0),9),0,1)*mf; gy=np.linspace(1,.25,mf.shape[0])[:,None]
            c=np.array(bgr(glow or WHT),np.float32); o=np.array((34,28,26),np.float32)*mf[...,None]+cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)[...,None]*mf[...,None]*.05+c*(rim*1.0*gy+inn*.55*gy)[...,None]; al_=mf
        else:
            o=a.astype(np.float32)*mf[...,None]; al_=mf
            if glow: up=cv2.warpAffine(mf,np.float32([[1,0,0],[0,1,6]]),(mf.shape[1],mf.shape[0])); rim=np.clip(mf-cv2.GaussianBlur(up,(0,0),3),0,1)*mf; o=o+np.array(bgr(glow),np.float32)*(rim*.75)[...,None]; g=cv2.GaussianBlur(mf,(0,0),20)*.42; o=o+np.array(bgr(glow),np.float32)*(g*(1-mf))[...,None]*.8; al_=mf+g*(1-mf)*.5
        return np.dstack([o*al,al_*255*al]).clip(0,255).astype(np.uint8)
    return memo(('cs',n,h,glow,flip,gray,box_,fb,mode,al,solid),mk)
# ---------- video clips
def FPSOF(n):
    def mk():
        import json; d={}
        for q in sorted(glob.glob(f'{D}clip/fps_*.json'),key=os.path.getmtime): d.update(json.load(open(q)))
        return d
    return memo(('fpst',),mk).get(n,29.97)
class Clip:   # map: [(seconds into the shot, seconds into the clip), ...]; w: shown width at full height; sides are a blurred copy; flow: smooth slow motion for steady wide shots
    def __init__(s,n,map,cx=W/2,z=(1.,1.05),fx=.5,fy=.5,flow=False,sat=.96,gray=0,tintc=None,full=False,bright=1.,film=False,feather=130,hh=H): s.__dict__.update({a:b for a,b in locals().items() if a!='s'}); s.N=max([int(q[-8:-4]) for q in glob.glob(f'{D}clip/{n}/????.jpg')]+[-1])+1; s.fr=FPSOF(n)
    def raw(s,i): i=int(clamp(i,0,s.N-1)); v=memo(('cl',s.n,i),lambda:cv2.imread(f'{D}clip/{s.n}/{i:04d}.jpg')); evict('cl',4); return v
    def flowf(s,i):
        def mk():
            a,b=[cv2.cvtColor(cv2.resize(s.raw(j),None,fx=.33,fy=.33,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for j in (i,i+1)]; ds=memo(('dis',),lambda:cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)); f=ds.calc(a,b,None); g=ds.calc(b,a,None); h,w=s.raw(i).shape[:2]; k=w/a.shape[1]; return [cv2.resize(q,(w,h))*k for q in (f,g)]
        v=memo(('fl',s.n,i),mk); evict('fl',2); return v
    def at(s,q):
        x=q*s.fr; i=int(clamp(math.floor(x),0,s.N-1)); a=x-i
        if not s.flow or a<.04 or i>=s.N-1 or a>1: return s.raw(i if a<.5 else i+1) if s.flow else s.raw(i)
        f,g=s.flowf(i); h,w=f.shape[:2]; X,Y=memo(('gr',w,h),lambda:np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))); A=cv2.remap(s.raw(i),X-f[...,0]*a,Y-f[...,1]*a,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); B=cv2.remap(s.raw(i+1),X-g[...,0]*(1-a),Y-g[...,1]*(1-a),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return cv2.addWeighted(A,1-a,B,a,0)
    def src(s,u): return float(np.interp(u,[m[0] for m in s.map],[m[1] for m in s.map]))
    def __call__(s,F,t,u,d):
        im=s.at(s.src(u)); h,w=im.shape[:2]; p=u/max(d,.1); z=s.z[0]+(s.z[1]-s.z[0])*p
        if s.gray: g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); im=cv2.addWeighted(cv2.merge((g,g,g)),s.gray,im,1-s.gray,0)
        b=max(W/w,H/h) if s.full else H/h; fx=float(np.interp(u,[q[0] for q in s.fx],[q[1] for q in s.fx])) if isinstance(s.fx,(list,tuple)) else s.fx; z=float(np.interp(u,[q[0] for q in s.zk],[q[1] for q in s.zk])) if getattr(s,'zk',None) else z; fy=float(np.interp(u,[q[0] for q in s.fy],[q[1] for q in s.fy])) if isinstance(s.fy,(list,tuple)) else s.fy   # fy as a list: the window follows the play
        if s.full: k=b*z; M=np.float32([[k,0,min(0,max(W-w*k,W/2-w*fx*k))],[0,k,min(0,max(H-h*k,H/2-h*fy*k))]]); s.M=M; F[:]=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR); v=memo(('vg',),lambda:s.vg()); cv2.multiply(F,v,F,1/255.)
        else:
            sm=cv2.resize(im,(48,27),interpolation=cv2.INTER_AREA); sm=cv2.GaussianBlur(sm,(0,0),3); bg=cv2.resize(sm,(W,H),interpolation=cv2.INTER_CUBIC); cv2.convertScaleAbs(bg,bg,.34); F[:]=bg; HH=s.hh; b=HH/h; dw=int(w*b); X0=int(s.cx-dw/2); k=b*z; M=np.float32([[k,0,dw/2-w*s.fx*k-(.5-s.fx)*0],[0,k,HH/2-h*s.fy*k]]); M[0,2]=min(0,max(dw-w*k,M[0,2])); M[1,2]=min(0,max(HH-h*k,M[1,2])); o=cv2.warpAffine(im,M,(dw,HH),flags=cv2.INTER_LINEAR)
            A=memo(('fe',dw,s.feather,HH),lambda:s.fe(dw)); x0,x1=max(0,X0),min(W,X0+dw); R=F[:HH,x0:x1]; o=o[:,x0-X0:x1-X0]; a=A[:HH,x0-X0:x1-X0]; cv2.multiply(o,a,o,1/255.); cv2.multiply(R,255-memo(('fe1',dw,s.feather,HH),lambda:s.fe(dw,0))[:HH,x0-X0:x1-X0],R,1/255.); cv2.add(R,o,R)
        if s.bright!=1: dim(F,s.bright)
        if s.tintc: tint(F,s.tintc,.10)
    def pt(s,x,y):   # clip pixel -> screen (only for z=(1,1))
        if s.full: h,w=s.raw(s.N//2).shape[:2]; k=max(W/w,H/h); return x*k+min(0,max(W-w*k,W/2-w*s.fx*k)),y*k+min(0,max(H-h*k,H/2-h*s.fy*k))
        a=s.raw(s.N//2); b=s.hh/a.shape[0]; return s.cx-a.shape[1]*b/2+x*b,y*b
    def fe(s,dw,low=1):
        x=np.arange(dw,dtype=np.float32); f=np.clip(np.minimum(x,dw-1-x)/s.feather,0,1); f=f*f*(3-2*f); y=np.arange(H,dtype=np.float32); v=1-.50*np.clip((y-(H-300))/300,0,1)**1.2 if low and s.hh==H else np.ones(H)
        if s.hh<H: q=np.clip((s.hh-y)/46,0,1); v=v*q; f=f
        return np.repeat((f[None]*v[:,None]*255).astype(np.uint8)[...,None],3,2)
    def vg(s): X=np.arange(W,dtype=np.float32); Y=np.arange(H,dtype=np.float32); hf=np.clip(.60+.40*np.minimum(X,W-X)/330,0,1); v=(1-.55*np.clip((Y-(H-330))/330,0,1))*np.clip(.75+.25*Y/170,0,1); return np.repeat((hf[None]*v[:,None]*255).astype(np.uint8)[...,None],3,2)
# ---------- moving elements: el(F,t)
def pop(S,cx,cy,t0,t1=1e9,rot=0,ax=.5,ay=.5,big=False,op=1.):
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        k=(1+.9*(1-ease(u/.17))) if big else (.86+.14*back(u/.26)); blit(F,S,cx,cy,k*(1+.008*min(u,4)),rot,op*clamp(u/.08)*clamp((t1-t)/.12),ax,ay)
    return f
def slide(S,cx,cy,t0,dx=0,dy=60,t1=1e9,ax=.5,ay=.5,rot=0,dur=.42,op=1.):
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        e=1-ease(u/dur); blit(F,S,cx+dx*e,cy+dy*e,1,rot,op*clamp(u/.16)*clamp((t1-t)/.12),ax,ay)
    return f
def wipe(S,x,cy,t0,t1=1e9,dur=.42,ax=0,off=0):   # text uncovered left to right; x is the left edge of the letters when ax=0
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        w=S.shape[1]; e=ease(u/dur); q=max(4,int(w*e)); o=S[:,:q]
        if e<1:
            o=o.copy(); n=min(60,q); r=np.linspace(1,0,n)[None,:,None]; o[:,q-n:q]=(o[:,q-n:q]*r).astype(np.uint8)
        blit(F,o,x-off-ax*w,cy,1,0,clamp((t1-t)/.12),0,.5)
    return f
def words(t,s,x,cy,t0,col=WHT,f='An',ax=0,t1=1e9,mw=None,tr=0,glow=None,dur=.42):   # headline
    if mw: s=fit(t,s,mw,f,tr)
    S=T(t,s,col,f,tr,glow=glow); return wipe(S,x,cy,t0,t1,dur,ax,pads(s) if ax==0 else 0)
def label(t,x,cy,t0,k,s=34,t1=1e9,col=None,ax=0):   # small spaced caps with a bar in the accent colour
    c=ACC[k]; S=T(t,s,col or WHT,'B7',.12); w0=0
    def f(F,t_):
        u=t_-t0
        if u<0 or t_>=t1: return
        a=clamp((t1-t_)/.12); xx=x-(S.shape[1]-2*pads(s)+26)*ax; h=s*1.05*ease(u/.25); rect(F,xx,cy-h/2,xx+7,cy+h/2,c,a); wipe(S,xx+26,cy,t0+.08,t1,.4,0,pads(s))(F,t_)
    return f
def count(v0,v1,t0,dur,fmt,size,col,x,cy,t1=1e9,ax=0,f='An',glow=None,mw=1100):
    s=fit(fmt(v1),size,mw,f)
    def g(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        v=v0+(v1-v0)*(ease(u/dur) if u<dur else 1); q=1+.05*max(0,1-abs(u-dur)/.12) if u>dur-.02 else 1; S=T(fmt(v),s,col,f,glow=glow); evict('T',260); blit(F,S,x+(-pads(s) if ax==0 else pads(s) if ax==1 else 0),cy,q,0,clamp(u/.1)*clamp((t1-t)/.12),ax,.5)
    return g
def typed(t,s,x,cy,t0,col=WHT,cps=22,t1=1e9,f='Se',ax=0,cur=True):   # typewriter
    F_=font(s,f); w=F_.getlength(t)
    def g(F,tt):
        u=tt-t0
        if u<0 or tt>=t1: return
        n=min(len(t),int(u*cps)+1); X=x-w*ax
        if n>=len(t): blit(F,T(t,s,col,f),X-pads(s),cy,1,0,clamp((t1-tt)/.12),0,.5)
        else: S=T(t,s,col,f); q=int(pads(s)+F_.getlength(t[:n])); blit(F,S[:,:q].copy(),X-pads(s),cy,1,0,1,0,.5)
        if cur and (n<len(t) or int(u*2.2)%2==0) and u<len(t)/cps+2.4: q=X+F_.getlength(t[:n])+5; rect(F,q,cy-s*.42,q+s*.10,cy+s*.42,col)
    return g
def stampspr(t,s,col,fill=False):
    def mk():
        f=font(s,'An'); tr=.05; w=int(tw(t,s,'An',tr)+s*.9); h=int(s*1.75); im=Image.new('L',(w+40,h+40),0); d=ImageDraw.Draw(im); lw=max(5,int(s*.085)); d.rounded_rectangle((20,20,20+w,20+h),int(s*.16),outline=255,width=lw); bb=f.getbbox('H8',anchor='ls'); _draw(d,20+s*.45,20+h/2-(bb[1]+bb[3])/2,t,f,s,255,tr)
        a=np.asarray(im).astype(np.float32); r=np.random.default_rng(len(t)*7+int(s)); n=cv2.GaussianBlur(cv2.resize(r.random((a.shape[0]//3+1,a.shape[1]//3+1)).astype(np.float32),(a.shape[1],a.shape[0])),(0,0),1.1); n2=cv2.resize(r.random((a.shape[0]//50+2,a.shape[1]//50+2)).astype(np.float32),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC); a=a*np.clip(1.25-np.clip(n-.62,0,1)*5.5-np.clip(n2-.62,0,1)*.9,.12,1); al=a/255
        bk=cv2.GaussianBlur(np.asarray(im).astype(np.float32)/255,(0,0),5)*.45; o=np.array(bgr(col),np.float32)*al[...,None]; A=al+bk*(1-al); return np.dstack([o,A*255]).clip(0,255).astype(np.uint8)
    return memo(('st',t,int(s),col),mk)
def stamp(t,cx,cy,t0,s=110,col=RED,rot=-6,t1=1e9):   # rubber stamp slams down
    S=stampspr(t,s,col)
    def f(F,tt):
        u=tt-t0
        if u<0 or tt>=t1: return
        k=1+1.5*(1-ease(u/.13)); blit(F,S,cx,cy,k,rot,clamp(u/.06)*clamp((t1-tt)/.12))
    f.hit=t0+.10; return f
def ring(cx,cy,rx,ry,t0,col=(255,214,60),th=9,t1=1e9,rot=0):   # hand-drawn circle
    def f(F,t):
        u=ease((t-t0)/.4)
        if t<t0 or t>=t1: return
        q=np.linspace(-2.3,-2.3+2*math.pi*1.06*u,max(3,int(70*u)+2)); k=1+.04*np.sin(q*1.5+1); X,Y=rx*k*np.cos(q),ry*k*np.sin(q); c,d=math.cos(math.radians(rot)),math.sin(math.radians(rot)); P=np.stack([cx+c*X-d*Y,cy+d*X+c*Y],1); I=[np.int32(P*16)]; cv2.polylines(F,I,False,(0,0,0),th+7,cv2.LINE_AA,4); cv2.polylines(F,I,False,bgr(col),th,cv2.LINE_AA,4)
    return f
def path(pts,t0,dur,col=WHT,th=9,head=True,dash=False,t1=1e9,edge=True):
    P=np.array(pts,np.float32); n=len(P); tt=np.linspace(0,1,n); q=np.linspace(0,1,120)
    if n==3: a,b,c=P; C=np.outer((1-q)**2,a)+np.outer(2*q*(1-q),2*b-(a+c)/2)+np.outer(q**2,c)
    else: C=np.stack([np.interp(q,tt,P[:,0]),np.interp(q,tt,P[:,1])],1)
    def f(F,t):
        u=eio((t-t0)/dur)
        if t<t0 or t>=t1: return
        m=max(2,int(120*u)); L=C[:m]
        for cc,w in (((0,0,0),th+7),(bgr(col),th)) if edge else ((bgr(col),th),):
            if dash:
                for i in range(0,m-4,9): cv2.polylines(F,[np.int32(L[i:i+5]*16)],False,cc,w,cv2.LINE_AA,4)
            else: cv2.polylines(F,[np.int32(L*16)],False,cc,w,cv2.LINE_AA,4)
            if head and m>8:
                e=L[-1]; v=L[-1]-L[-7]; an=math.atan2(v[1],v[0]); z=th*3.2+(w-th)*.8; tip=e+np.array([math.cos(an),math.sin(an)])*z*.6; pp=np.array([tip,e+z*np.array([math.cos(an+2.45),math.sin(an+2.45)]),e+z*np.array([math.cos(an-2.45),math.sin(an-2.45)])]); cv2.fillPoly(F,[np.int32(pp*16)],cc,cv2.LINE_AA,4)
    return f
def spr(S,cx,cy,t0,t1=1e9,dx=0,dy=0,z=(1,1),d=4.,fade=.3,rot=0,ax=.5,ay=.5):   # sprite that fades in and drifts
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        e=1-ease(u/.6); blit(F,S,cx+dx*e,cy+dy*e,z[0]+(z[1]-z[0])*min(1,u/d),rot,clamp(u/fade)*clamp((t1-t)/.15),ax,ay)
    return f
def shade(t0,op,t1=1e9,dur=.35,c=(6,6,9)):   # darkens the picture under text
    def f(F,t):
        if t0<=t<t1:
            k=1-op*ease((t-t0)/dur); dim(F,k)
    return f
def scrimL(t0=0,w=1050,op=.8,t1=1e9,right=False):
    G=memo(('scr',w,op,right),lambda:(lambda g:np.repeat((g*255).astype(np.uint8)[None,:,None],3,2))((lambda x:1-op*(1-x*x*(3-2*x)))(np.clip(((W-1-np.arange(W)) if right else np.arange(W)).astype(np.float32)/w,0,1))))
    def f(F,t):
        if t0<=t<t1: e=ease((t-t0)/.3); g=G if e>=1 else (255-(255-G)*e).astype(np.uint8); cv2.multiply(F,np.broadcast_to(g,F.shape).copy(),F,1/255.)
    return f
def corner(t0=0,op=.78,right=False,w=1020,h=820,t1=1e9):   # soft shadow in a bottom corner, so words read on top of footage
    def mk(): x=np.arange(W,dtype=np.float32)[None]; x=W-1-x if right else x; y=(H-1-np.arange(H,dtype=np.float32))[:,None]; q=np.clip(1-np.hypot(x/w,y/h),0,1); q=q*q*(3-2*q); return np.repeat(((1-op*q)*255).astype(np.uint8)[...,None],3,2)
    G_=memo(('cor',op,right,w,h),mk)
    def f(F,t):
        if t0<=t<t1: e=ease((t-t0)/.25)*clamp((t1-t)/.2); cv2.multiply(F,G_ if e>=1 else (255-(255-G_)*e).astype(np.uint8),F,1/255.)
    return f
def flash(F,k,c=WHT):
    if k>.01: cv2.addWeighted(F,1-k,np.full_like(F,bgr(c)),k,0,F)
RN=np.random.default_rng(9); DU=[(RN.uniform(0,W),RN.uniform(0,H),RN.uniform(6,26),RN.uniform(.25,1.),RN.uniform(0,6)) for _ in range(34)]
def dust(F,t,k):
    c=ACC[k]; S_=memo(('du',k),lambda:(lambda g:np.dstack([g*(120+c[2]*.5),g*(120+c[1]*.5),g*(120+c[0]*.5)]).clip(0,255).astype(np.uint8))(np.exp(-((np.mgrid[0:22,0:22][0]-11)**2+(np.mgrid[0:22,0:22][1]-11)**2)/9.)))
    for x,y,v,s,p in DU: blitadd(F,S_,(x+40*math.sin(t*.35+p)+t*v*.5)%W,H-((H-y)+v*t)%H,s*.55*(.55+.45*math.sin(t*1.3+p)))
def film(F,t,k=1.):   # old film: flicker, dust specks, a scratch
    i=int(t*18); r=np.random.default_rng(i); dim(F,1-.06*k*r.random())
    for _ in range(int(r.integers(0,4))): x,y=int(r.integers(0,W)),int(r.integers(0,H)); cv2.circle(F,(x,y),int(r.integers(2,5)),(int(r.choice([20,215])),)*3,-1,cv2.LINE_AA)
    if (i//22)%3==0: x=int(500+900*np.random.default_rng(i//22).random()+3*math.sin(t*9)); rect(F,x,0,x+2,H,(210,205,195),.22)
# NEWLOOK
import sys as _s; _s.modules.setdefault('L',_s.modules[__name__]); import look as _lk
