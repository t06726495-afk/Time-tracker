# Gc.py: shared graphics for both videos (zooming stills with pins, live scoreboard, page turn, steel jaws, stickers, trophies)
from fx import *
VID=os.environ.get('VID','o')
AO=dict(N=(255,200,70),a=(255,190,40),b=(240,84,84),c=(214,170,96),d=(196,150,214),e=(110,180,240),f=(96,146,255),g=(240,64,70),L=(255,200,70),h=(226,190,110),i=(90,214,100),Z=(255,200,70))
AN=dict(N=(240,196,96),a=(240,196,96),b=(240,64,54),c=(255,140,48),d=(70,200,110),e=(50,166,236),f=(250,120,50),L=(240,196,96),g=(240,48,66),h=(120,178,244),Z=(240,196,96))
ACC.clear(); ACC.update(AO if VID=='o' else AN); ACC[0]=GLD
rgba=lambda im:pm(im)
def tc(t,s,cx,cy,t0,col=WHT,t1=1e9,mw=None,f='An',tr=0,glow=None,rot=0):   # centred text that pops in
    s=fit(t,s,mw,f,tr) if mw else s; return pop(T(t,s,col,f,tr,glow=glow),cx,cy,t0,t1,rot)
class Solid:   # flat dark room
    def __init__(s,c=(10,11,15)): s.c=c
    def __call__(s,F,t,u,d): F[:]=bgr(s.c)
class Pan:   # one still, camera moves between points and overlays can stick to it. K: [(sec into shot, x, y, zoom)], x y in 0..1 of the picture
    def __init__(s,n,K,gray=0.,dark=1.,vig=.45,sat=1.): s.n,s.K,s.gray,s.dark,s.vig,s.sat=n,K,gray,dark,vig,sat; s.M=None
    def cam(s,u):
        K=s.K
        if u<=K[0][0]: q=K[0][1:]
        elif u>=K[-1][0]: q=K[-1][1:]
        else:
            i=[j for j in range(len(K)-1) if K[j][0]<=u<K[j+1][0]][0]; a,b=K[i],K[i+1]; e=eio((u-a[0])/(b[0]-a[0])); q=[a[j]+(b[j]-a[j])*e for j in (1,2,3)]
        return q
    def __call__(s,F,t,u,d):
        a=img(s.n); h,w=a.shape[:2]; x,y,z=s.cam(u); z*=1+.004*u; k=max(W/w,H/h)*z; ox=min(0,max(W-w*k,W/2-w*x*k)); oy=min(0,max(H-h*k,H/2-h*y*k)); s.M=np.float32([[k,0,ox],[0,k,oy]]); s.wh=(w,h)
        F[:]=cv2.warpAffine(a,s.M,(W,H),flags=cv2.INTER_AREA if k<.8 else cv2.INTER_LINEAR)
        if s.gray: g=cv2.cvtColor(F,cv2.COLOR_BGR2GRAY); F[:]=cv2.addWeighted(cv2.merge((g,g,g)),s.gray,F,1-s.gray,0)
        if s.vig: V=memo(('pv',s.vig),lambda:np.repeat(((1-s.vig*np.clip(((np.mgrid[0:H,0:W][1]-W/2)/(W*.62))**2+((np.mgrid[0:H,0:W][0]-H/2)/(H*.72))**2,0,1)**1.5)*255).astype(np.uint8)[...,None],3,2)); cv2.multiply(F,V,F,1/255.)
        if s.dark!=1: dim(F,s.dark)
    def pt(s,x,y): return s.M[0,0]*x*s.wh[0]+s.M[0,2],s.M[1,1]*y*s.wh[1]+s.M[1,2]
def badge(n,col,r=34,fg=INK):
    def mk():
        im=Image.new('RGBA',(r*8,r*8),(0,0,0,0)); d=ImageDraw.Draw(im); c=r*4; d.ellipse((c-r*2.3,c-r*2.1,c+r*2.3,c+r*2.5),fill=(0,0,0,110)); im=im.filter(ImageFilter.GaussianBlur(r*.24)); d=ImageDraw.Draw(im); d.ellipse((c-r*2,c-r*2,c+r*2,c+r*2),fill=(255,255,255,255)); d.ellipse((c-r*1.78,c-r*1.78,c+r*1.78,c+r*1.78),fill=col+(255,)); d.text((c,c+2),str(n),font=font(int(r*2.3),'An'),fill=fg+(255,),anchor='mm'); return pm(im.resize((r*4,r*4),Image.LANCZOS))
    return memo(('bd',n,col,r,fg),mk)
def pins(bg,P,ts,col=(255,214,60),hot=None,hotc=RED,dy=-46,r=30,t1=1e9):   # numbers land on players one by one and stay with them
    def f(F,t):
        if t>=t1: return
        for i,((x,y),q) in enumerate(zip(P,ts)):
            if t<q: continue
            X,Y=bg.pt(x,y); h=hot is not None and i+1>=hot; z=max(.6,bg.M[0,0]*bg.wh[0]/W*.8 if hasattr(bg,'wh') else 1); blit(F,badge(i+1,hotc if h else col,r,WHT if h else INK),X,Y+dy*z,(.5+.5*back((t-q)/.16))*min(1.25,z)*(1.18 if h else 1),0,clamp((t-q)/.05))
    f.ts=ts; return f
def follow(cl,K,t0,r=70,col=(255,214,60),t1=1e9,T0=0.,th=8,ry=None):   # circle that stays on a player in a clip. K: [(sec into the clip file, x, y)] in clip pixels
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1 or cl.M is None: return
        q=cl.src(t-T0); x=float(np.interp(q,[k[0] for k in K],[k[1] for k in K])); y=float(np.interp(q,[k[0] for k in K],[k[2] for k in K])); k=cl.M[0,0]; X,Y=x*k+cl.M[0,2],y*k+cl.M[1,2]; e=ease(u/.25); R=r*k*(1.9-.9*e)
        for c,w in (((0,0,0),th+6),(bgr(col),th)): cv2.ellipse(F,(int(X*16),int(Y*16)),(int(R*16),int((ry or r)*k*(1.9-.9*e)*16)),0,0,360*e,c,w,cv2.LINE_AA,4)
    return f
Clip.M=None
# ---- live scoreboard: clk / sa / sb may be functions of time
def board(a,sa,b,sb,ca,cb,t0,clk=None,q='2ND',cx=960,cy=200,s=1.,t1=1e9,lab=None,hot=None,ball=0):
    fa=lambda c:(20,20,24) if sum(c)>520 else WHT
    def bar(n,c):
        def mk(): im=Image.new('RGBA',(470,150),(0,0,0,0)); d=ImageDraw.Draw(im); d.rectangle((0,0,470,150),fill=c+(255,)); d.rectangle((0,0,470,70),fill=tuple(min(255,int(v*1.0+16)) for v in c)+(255,)); z=fit(n,66,320); d.text((30,77),n,font=font(z,'An'),fill=fa(c)+(255,),anchor='lm'); return pm(im)
        return memo(('br',n,c),mk)
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        e=1-ease(u/.34); y=cy-120*e; op=clamp(u/.14)*clamp((t1-t)/.14); w=470*s; cw=300*s; X=cx-(w*2+cw)/2
        blit(F,memo(('bsh',s),lambda:(lambda m:np.dstack([np.zeros(m.shape+(3,),np.uint8),m]))(cv2.GaussianBlur(cv2.copyMakeBorder(np.full((int(150*s),int((470*2+300)*s)),190,np.uint8),60,60,60,60,cv2.BORDER_CONSTANT,value=0),(0,0),20))),cx,y+12*s,1,0,op)
        for i,(n,sc,c) in enumerate(((a,sa,ca),(b,sb,cb))):
            x=X+w/2 if i==0 else X+w*1.5+cw; blit(F,bar(n,c),x,y,s,0,op); v=sc(t) if callable(sc) else sc; blit(F,T(str(v),118,fa(c),'An',sh=0),x+w/2-72*s,y+2*s,s,0,op)
        rect(F,X+w,y-75*s,X+w+cw,y+75*s,(16,17,22),op); c_=clk(t) if callable(clk) else clk; hh=hot and t>=hot; blit(F,T(q,38,(170,170,176),'B7',.08,sh=0),cx,y-44*s,s,0,op) if clk is not None else blit(F,T(q,fit(q,104,250),(232,232,236),'An',sh=0),cx,y,s,0,op)
        c_ and blit(F,T(c_,92,(255,86,70) if hh else (255,206,84),'An',sh=0,glow=(120,20,10) if hh else None),cx,y+22*s,s*(1+.08*math.exp(-(t-hot)*9) if hh else 1),0,op)
        lab and blit(F,T(lab,34,WHT,'B7',.10),cx,y+112*s,s,0,op*clamp((u-.15)/.2))
    f.t0=t0; return f
def clock(a,b,t0,t1):   # seconds running from a to b between two times, shown like a TV clock
    def g(t): v=a+(b-a)*clamp((t-t0)/max(.01,t1-t0)); v=int(math.ceil(v-1e-6)) if b<a else int(v); return f'{v//60}:{v%60:02d}'
    return g
# ---- page turn: the old picture peels away to the left
def curl(O,F,u,dur=.46):
    p=clamp(u/dur)
    if p>=1: return
    e=p*p*(3-2*p); E=W*1.16*(1-e)-40; fw=90+330*math.sin(math.pi*min(1,p*1.06)); sl=-.16
    Y=np.arange(H,dtype=np.float32)[:,None]; X=np.arange(W,dtype=np.float32)[None]; d=X-(E+(Y-H/2)*sl)   # distance from the fold edge
    o=(d<-fw); b=(d>=-fw)&(d<0); sh=np.clip(1-d/210,0,1)*(d>=0)
    N=F.astype(np.float32)*(1-.62*sh*sh)[...,None]
    q=np.clip((d+fw)/fw,0,1); lit=.62+.50*np.sin(q*math.pi*.92+.18); mx=np.clip(2*(E+(Y-H/2)*sl-fw)-X,0,W-1).astype(np.int32); bk=O[np.arange(H)[:,None],mx].astype(np.float32); bk=(bk*.10+np.array((206,222,232),np.float32)*.90)*lit[...,None]
    os_=np.clip(1-(-d-fw)/70,0,1)*o; old=O.astype(np.float32)*(1-.45*os_)[...,None]
    R=np.where(o[...,None],old,np.where(b[...,None],bk,N)); F[:]=R.clip(0,255).astype(np.uint8)
# ---- steel jaws
def jawspr(top):
    def mk():
        ss=1; w=W+40; n=8; p=w/n; th=236; bh=430; h=bh+th; r=np.random.default_rng(3 if top else 4)
        base=cv2.resize(r.normal(0,1,(h//2,40)).astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR)*5+cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.)*7+cv2.resize(r.normal(0,1,(12,34)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*7
        yy=np.arange(h,dtype=np.float32)[:,None]/h; g=54+46*yy; a=(g+base)[...,None]*np.array((1.06,1.0,.95),np.float32); rust=np.clip(cv2.resize(r.normal(0,1,(9,26)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)-.75,0,1)[...,None]; a=a*(1-rust*.55)+np.array((34,58,104),np.float32)*rust*.55
        m=np.zeros((h,w),np.uint8); m[:bh]=255; off=0 if top else p/2; L=[]
        for i in range(-1,n+1): x=i*p+off; L.append(((x,bh),(x+p/2,h-4),(x+p,bh)))
        for A,B,C in L:
            cv2.fillPoly(m,[np.int32([A,B,C])],255,cv2.LINE_AA)
            for tri,k in (((A,B,((A[0]+C[0])/2,bh)),1.42),((C,B,((A[0]+C[0])/2,bh)),.66)): q=np.zeros((h,w),np.uint8); cv2.fillPoly(q,[np.int32(tri)],255,cv2.LINE_AA); qf=(q/255.)[...,None].astype(np.float32); a=a*(1-qf)+a*k*qf
        a=a.copy(); im=a.clip(0,255).astype(np.uint8)
        for A,B,C in L: cv2.line(im,tuple(map(int,A)),tuple(map(int,B)),(236,238,240),3,cv2.LINE_AA); cv2.line(im,tuple(map(int,B)),tuple(map(int,C)),(30,30,34),4,cv2.LINE_AA); cv2.line(im,(int(B[0]),int(B[1])),(int(B[0]),bh),(190,194,200),1,cv2.LINE_AA)
        cv2.rectangle(im,(0,bh-58),(w,bh-54),(24,24,28),-1); cv2.rectangle(im,(0,bh-54),(w,bh-52),(150,154,160),-1)
        for i in range(n*2+1): x=int(i*p/2+p/4); cv2.circle(im,(x,bh-96),17,(26,26,30),-1,cv2.LINE_AA); cv2.circle(im,(x-1,bh-98),13,(128,132,138),-1,cv2.LINE_AA); cv2.circle(im,(x-4,bh-102),5,(206,210,214),-1,cv2.LINE_AA)
        o=np.dstack([cv2.multiply(im,cv2.merge((m,m,m)),scale=1/255.),m])
        pad=40; o=cv2.copyMakeBorder(o,0,pad,0,0,cv2.BORDER_CONSTANT,value=(0,0,0,0)); sh=cv2.GaussianBlur(np.roll(o[...,3],14,0),(0,0),12).astype(np.float32)*.75; al=o[...,3].astype(np.float32); o[...,3]=np.maximum(al,sh).clip(0,255).astype(np.uint8)
        return np.ascontiguousarray(o if top else o[::-1])
    return memo(('jaw',top),mk)
def jaws(F,q,dx=0,dy=0):   # q 0 open (off screen) .. 1 shut
    if q<=.01: return
    a,b=jawspr(True),jawspr(False); h=430+236; off=(1-q)*(h+30)
    y=H/2+118-h-off; blit(F,a,-20+dx,y+dy,1,0,1,0,0); y=H/2-118-40+off; blit(F,b,-20+dx,y+dy,1,0,1,0,0)
# ---- cutout with a white paper edge
def sticker(n,h,flip=False,gray=0.,box_=None,bd=9,solid=0,mask=None):
    def mk():
        S=cutspr(n,h,None,flip,gray,box_,fb=0.,solid=solid); a=cv2.copyMakeBorder(S,40,40,40,40,cv2.BORDER_CONSTANT,value=(0,0,0,0)); m=a[...,3]; k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*bd+1,2*bd+1)); e=cv2.GaussianBlur(cv2.dilate((m>110).astype(np.uint8)*255,k),(0,0),1.3); s=cv2.GaussianBlur(np.roll(np.roll(e,14,0),10,1),(0,0),13).astype(np.float32)*.55
        ef=e.astype(np.float32)/255; col=np.zeros(a.shape[:2]+(3,),np.float32)+np.array((238,244,247),np.float32)*ef[...,None]; al=np.maximum(ef*255,s); f=a[...,3:].astype(np.float32)/255; rgb=a[...,:3].astype(np.float32)+col*(1-f); al=al[...,None]*(1-f)+255*f; return np.ascontiguousarray(np.dstack([rgb,al]).clip(0,255).astype(np.uint8))
    return memo(('stk',n,h,flip,gray,box_,bd),mk)
def trophy(h,col=(206,212,220)):   # plain silver football on a stand
    def mk():
        s=3; w=int(h*.62); im=Image.new('RGBA',(w*s,h*s),(0,0,0,0)); d=ImageDraw.Draw(im); c=w*s/2; U=h*s/100
        d.polygon([(c-5*U,46*U),(c+5*U,46*U),(c+17*U,98*U),(c-17*U,98*U)],fill=col+(255,)); d.polygon([(c-5*U,46*U),(c-1*U,46*U),(c-5*U,98*U),(c-17*U,98*U)],fill=tuple(int(v*.62) for v in col)+(255,)); d.polygon([(c+2*U,46*U),(c+5*U,46*U),(c+17*U,98*U),(c+9*U,98*U)],fill=(250,252,255,255))
        b=Image.new('RGBA',im.size,(0,0,0,0)); e=ImageDraw.Draw(b); X=np.linspace(-26,26,60); up=[(c+x*U,26*U-15.5*U*math.cos(x/26*math.pi/2)**.8) for x in X]; dn=[(c+x*U,26*U+15.5*U*math.cos(x/26*math.pi/2)**.8) for x in X[::-1]]; e.polygon(up+dn,fill=col+(255,)); e.polygon([(c+x*U,26*U-10*U*math.cos(x/26*math.pi/2)**.8) for x in X]+[(c+x*U,26*U-3*U*math.cos(x/26*math.pi/2)**.8) for x in X[::-1]],fill=(252,253,255,255)); e.polygon([(c+x*U,26*U+6*U*math.cos(x/26*math.pi/2)**.8) for x in X]+dn,fill=tuple(int(v*.55) for v in col)+(255,))
        for x in (-7,-3.5,0,3.5,7): e.line((c+x*U,15*U,c+x*U,21*U),fill=(70,74,82,255),width=int(1.1*U))
        e.line((c-9*U,18*U,c+9*U,18*U),fill=(70,74,82,255),width=int(1.*U)); im.alpha_composite(b.rotate(24,center=(c,26*U),resample=Image.BICUBIC)); return pm(im.resize((w,h),Image.LANCZOS))
    return memo(('trp',h,col),mk)
def trophies(n,cx,cy,ts,h=150,gap=116,t1=1e9):
    def f(F,t):
        for i in range(n):
            if ts[i]<=t<t1: blit(F,trophy(h),cx+(i-(n-1)/2)*gap,cy,.6+.4*back((t-ts[i])/.22),0,clamp((t-ts[i])/.06)*clamp((t1-t)/.12))
    f.ts=ts[:n]; return f
def chip(t,k=None,s=34,bg=(18,19,25),fg=WHT,op=235):   # small dark label
    c=ACC[k] if k is not None else None
    def mk():
        f=font(s,'B7'); w=int(tw(t,s,'B7',.06)+s*1.5); h=int(s*1.7); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),8,fill=bg+(op,)); c and d.rounded_rectangle((0,0,8,h-1),3,fill=c+(255,)); _draw(d,s*.78,h/2+s*.36,t,f,s,fg+(255,),.06); return pm(im)
    return memo(('chp',t,k,s,bg,fg,op),mk)
from L import _draw
def note(t,x,y,t0,t1=1e9,k=None,s=32,ax=0): return slide(chip(t,k,s),x,y,t0,0,24,t1,ax,.5)   # small print on screen
def montage(items):   # fast run of full-screen pictures: items [(bg, seconds into the shot it starts)]
    class M_:
        def __call__(s,F,t,u,d):
            i=max(j for j,(b,q) in enumerate(items) if u>=q or j==0); b,q=items[i]; e=items[i+1][1] if i+1<len(items) else d; b(F,t,u-q,max(.1,e-q)); s.M=getattr(b,'M',None)
    m=M_(); m.cuts=[q for _,q in items[1:]]; return m
def halves(A,B,t0=0,w=10,col=WHT,sl=70):   # two pictures side by side with a slanted edge
    class H_:
        def __call__(s,F,t,u,d):
            A(F,t,u,d); G=np.zeros_like(F); B(G,t,u,d); e=ease(u/.35); m=memo(('hv',sl),lambda:(lambda X,Y:np.clip((X-(W/2-(Y-H/2)/H*sl*2))+.5,0,1))(*np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)))); mm=m if e>=1 else np.roll(m,int((1-e)*W/2),1)*1.; 
            if e<1: mm[:,:int((1-e)*W/2)]=0
            F[:]=(F*(1-mm[...,None])+G*mm[...,None]).astype(np.uint8); x=W/2+(1-e)*W/2; cv2.line(F,(int(x+sl),0),(int(x-sl),H),bgr(col),w,cv2.LINE_AA)
    return H_()
class Bk:   # a real photo, dimmed and washed in the section's colour, to sit behind a graphic instead of an empty room
    dust=1
    def __init__(s,n,k=None,op=.50,blur=3.,z=(1.05,1.13),fx=.5,fy=.42,mix=.78,pan=(0,0),haze=.55): s.n,s.k,s.op,s.blur,s.z,s.fx,s.fy,s.mix,s.pan,s.haze=n,k,op,blur,z,fx,fy,mix,pan,haze
    def bake(s):
        def mk():
            a=img(s.n); h,w=a.shape[:2]; q=max(W/w,H/h)*max(s.z); a=cv2.resize(a,None,fx=q,fy=q,interpolation=cv2.INTER_AREA if q<1 else cv2.INTER_LINEAR); return duo(a,s.k,s.op,s.mix,s.blur)
        v=memo(('bkd',id(s)),mk); evict('bkd',4); return v
    def __call__(s,F,t,u,d):
        a=s.bake(); h,w=a.shape[:2]; p=u/max(d,.1); m=max(s.z); z=(s.z[0]+(s.z[1]-s.z[0])*p)/m; ox=W/2-w*s.fx*z+s.pan[0]*(p-.5); oy=H/2-h*s.fy*z+s.pan[1]*(p-.5); ox=min(0,max(W-w*z,ox)); oy=min(0,max(H-h*z,oy))
        cv2.warpAffine(a,np.float32([[z,0,ox],[0,z,oy]]),(W,H),dst=F,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); hz(F,t,s.k,s.haze); F[:]=cv2.multiply(F,memo(('bkv',),bkv),scale=1/255.)
def bkv(): yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=(1-.50*np.clip(np.abs(xx/W-.5)*2,0,1)**2.4)*(1-.62*np.clip((yy/H-.70)/.30,0,1))*(.72+.28*np.clip(yy/150,0,1)); return np.repeat((v*255).astype(np.uint8)[...,None],3,2)
def hz(F,t,k,a): P=room(k); x=int(60+50*math.sin(t*.21)); y=int(40+34*math.cos(t*.17)); cv2.addWeighted(F,1.,P[y:y+H,x:x+W],a,0,dst=F)
def duot(k,op): A=np.array(bgr(ACC[k]),np.float32)/255; g=np.linspace(0,1,256)[:,None]; g=np.clip((g-.03)*1.15,0,1)**1.12; c=(np.array((.030,.026,.026))+g*(A*.66+.24)+g**3*.22)*op; return (c*255).clip(0,255).astype(np.uint8)[:,None,:].reshape(256,1,3)
def duo(a,k,op,mix,blur):
    if blur: a=cv2.GaussianBlur(a,(0,0),blur)
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); q=cv2.LUT(cv2.merge([g,g,g]),duot(k,op)); return cv2.addWeighted(q,mix,a,(1-mix)*op,0)
class BkC:   # the same look on moving footage
    dust=1
    def __init__(s,c,k=None,op=.50,blur=2.,mix=.78,haze=.45): s.c,s.k,s.op,s.blur,s.mix,s.haze=c,k,op,blur,mix,haze
    def __call__(s,F,t,u,d): s.c(F,t,u,d); F[:]=duo(F,s.k,s.op,s.mix,s.blur); hz(F,t,s.k,s.haze); F[:]=cv2.multiply(F,memo(('bkv',),bkv),scale=1/255.)
# NEWLOOK
import look as _lk; _lk.gc_(globals())
