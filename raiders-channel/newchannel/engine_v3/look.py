# look.py: the two new looks. o = a coach's chalkboard. n = a bright draft room with index cards. Loaded at the end of L.py so every graphic picks it up
import L,os
from L import *
V=os.environ.get('VID','o'); LIGHT=[0]; BRD=(38,54,49)
MAP=dict(o={'An':('Cb',.80),'B7':('Ph',1.18),'M8':('Ph',1.1)},n={'An':('Bi',.60),'B7':('Lf',.74),'M8':('Lf',.8),'B8':('Lf',.86)})[V]
AX={'Bi':800,'Lf':700}
def font(s,w='An'):
    f,k=MAP.get(w,(w,1.)); z=max(6,int(s*k))
    def mk():
        F=ImageFont.truetype(f"{D}font/{ {'M7':'M700','M8':'M800','M9':'M900'}.get(f,f)}.ttf",z)
        if f in AX: F.set_variation_by_axes([AX[f]])
        return F
    return memo(('f',int(s),w),mk)
L.font=font
def grain(h,w,lo=.55):   # chalk skips over the bumps of the board
    G=memo(('grn',),lambda:(lambda r:np.clip(.5+.9*cv2.GaussianBlur(r.normal(0,1,(700,2400)).astype(np.float32),(0,0),.9)+.35*cv2.GaussianBlur(r.normal(0,1,(700,2400)).astype(np.float32),(0,0),3)*3,0,1))(np.random.default_rng(5))); return lo+(1-lo)*np.tile(G,(h//700+1,w//2400+1))[:h,:w]
_T=L.T; INKD=(34,36,44)
DARK={(245,243,238):INKD,(255,255,255):INKD}
def ink(c):   # on a bright wall pale letters turn to ink, colours get deeper
    c=tuple(int(v) for v in c)
    if c in DARK: return DARK[c]
    if c[0]>150 and c[0]>=c[1]>c[0]*.6 and c[2]<c[1]*.75: return (172,100,0)
    l=.3*c[0]+.59*c[1]+.11*c[2]; return tuple(int(v*.58) for v in c) if l>120 and max(c)-min(c)>50 else INKD if l>120 else c
def T(t,s,col=WHT,f='An',tr=0,stroke=0,sc=INK,glow=None,sh=.6,out=0):
    if V=='n' and LIGHT[0]: return _T(t,s,ink(col),f,tr,0,sc,None,0,out)
    if V=='o' and f in('An','B7'):
        def mk(): a=_T(t,s,col,f,tr,stroke,sc,None,min(sh,.5),out); h,w=a.shape[:2]; g=grain(h,w,.62)[...,None]; b=a.astype(np.float32); m=(a[...,:3].max(2,keepdims=True)>40); return np.where(m,b*g,b).astype(np.uint8).copy()
        return memo(('Tc',t,int(s),col,f,tr,stroke,sh,out),mk)
    return _T(t,s,col,f,tr,stroke,sc,None,sh,out)
class Spr(np.ndarray):
    alt=None
    def __array_finalize__(s,o): s.alt=None
_T0=T
def pale(c):   # chalk colours are never dark
    c=tuple(int(v) for v in c); l=.3*c[0]+.59*c[1]+.11*c[2]
    if max(c)-min(c)>60 and l<150: k=min(.42,(150-l)/170+.08); return tuple(int(v+(255-v)*k) for v in c)
    return c
def T(t,s,col=WHT,f='An',tr=0,stroke=0,sc=INK,glow=None,sh=.6,out=0):
    if V=='o': return _T0(t,s,pale(col),f,tr,stroke,sc,None,sh,out)
    def mk(): a=_T(t,s,col,f,tr,stroke,sc,None,sh,out).copy().view(Spr); a.alt=(t,int(s),ink(col),f,tr,0,sc,None,0,out); return a
    return memo(('Tn',t,int(s),tuple(col),f,tr,stroke,sh,out),mk)
def swap_(F,S,cx,cy,ax=.5,ay=.5):   # on a bright wall, pale letters become ink; on a dark panel they stay pale
    al=getattr(S,'alt',None)
    if al is None or not LIGHT[0]: return S
    h,w=S.shape[:2]; x0=int(cx-w*ax); y0=int(cy-h*ay); R=F[max(0,y0+h//4):max(1,y0+3*h//4):9,max(0,x0):max(1,x0+w):11]
    if R.size==0 or R.mean()<135: return S
    return _T(*al)
_bl=L.blit
def blit(F,S,cx,cy,sc=1.,rot=0.,op=1.,ax=.5,ay=.5): return _bl(F,swap_(F,S,cx,cy,ax,ay),cx,cy,sc,rot,op,ax,ay)
if V=='n':
    L.blit=blit
    def wipe(S,x,cy,t0,t1=1e9,dur=.42,ax=0,off=0):
        def f(F,t):
            u=t-t0
            if u<0 or t>=t1: return
            S_=swap_(F,S,x-off-ax*S.shape[1],cy,0,.5); w=S_.shape[1]; e=ease(u/dur); q=max(4,int(w*e)); o=np.asarray(S_)[:,:q]; _bl(F,o,x-off-ax*w,cy,1,0,clamp((t1-t)/.12),0,.5)
        return f
    L.wipe=wipe
L.T=T
def chalkboard(k=0):
    def mk():
        r=np.random.default_rng(11+k); h,w=H+60,W+60; b=np.zeros((h,w),np.float32)
        for s,a in ((220,5.),(70,2.6),(14,1.2)): b+=cv2.resize(r.normal(0,1,(max(2,h//s),max(2,w//s))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*a
        for _ in range(26):   # where the eraser went
            m=np.zeros((h//4,w//4),np.float32); x,y=r.uniform(0,w/4),r.uniform(0,h/4); a=r.uniform(-.5,.5); l=r.uniform(60,190); cv2.line(m,(int(x-l*math.cos(a)),int(y-l*math.sin(a))),(int(x+l*math.cos(a)),int(y+l*math.sin(a))),1.,int(r.uniform(14,34)),cv2.LINE_AA); b+=cv2.resize(cv2.GaussianBlur(m,(0,0),6),(w,h))*r.uniform(1.5,6.5)
        b+=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),.8)*2.2; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); v=1.05-.16*(((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2))**2); return ((np.array(bgr(BRD),np.float32)+b[...,None])*v[...,None]).clip(0,255).astype(np.uint8)
    return memo(('cbd',k),mk)
def wall(k=0):   # painted wall of a draft room: bright, soft light from a window, a faint grid of rounds
    def mk():
        r=np.random.default_rng(21+k); h,w=H+60,W+60; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); b=cv2.resize(r.normal(0,1,(h//130+2,w//130+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*2.2+cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.1)*1.6
        q=(xx*.85+yy*.5+k*170)%2600; sun=np.clip(1-np.abs(q-900)/340,0,1)**.8*7; a=np.array(bgr((228,229,226)),np.float32)+(b+sun)[...,None]; a*=(1.01-.07*((xx-w/2)/(w/2))**2-.05*((yy-h/2)/(h/2))**2)[...,None]; a=a.clip(0,255).astype(np.uint8)
        for x in range(30,w,310): cv2.line(a,(x,0),(x,h),(206,203,198),2,cv2.LINE_AA)
        for y in range(30,h,170): cv2.line(a,(0,y),(w,y),(214,211,206),1,cv2.LINE_AA)
        return a
    return memo(('wll',k),mk)
def board_bg(F,seed=0):
    LIGHT[0]=1 if V=='n' else 0; F[:]=(chalkboard(seed%3) if V=='o' else wall(seed%3))[30:30+H,30:30+W]
def Room(k,drift=1): return lambda F,t,u,d:board_bg(F,sum(map(ord,str(k))))
L.Room=Room; L.room=lambda k:chalkboard(sum(map(ord,str(k)))%3) if V=='o' else wall(sum(map(ord,str(k)))%3)
L.room=(lambda g:lambda k:memo(('rm2',k),lambda:cv2.copyMakeBorder(g(k),0,20,0,60,cv2.BORDER_REFLECT_101)))(L.room)
for C_ in (L.Photo,L.Clip):   # real pictures keep their real light: no dark frame, no punch-in
    def wrapc(C_=C_):
        o=C_.__call__
        def c(s,F,t,u,d): LIGHT[0]=0; o(s,F,t,u,d)
        C_.__call__=c
    wrapc()
_pi=L.Photo.__init__
def pinit(s,n,at='F',**a): a['punch']=0.; a['low']=.12; a['par']=a.get('par',.02); a['sat']=1.; z=a.get('z',(1.02,1.10)); a['z']=(z[0],z[0]+(z[1]-z[0])*.7); a['dark']=min(1.,max(a.get('dark',1.),.94)); _pi(s,n,at,**a)
L.Photo.__init__=pinit
def vg(s): X=np.arange(W,dtype=np.float32); Y=np.arange(H,dtype=np.float32); hf=np.clip(.93+.07*np.minimum(X,W-X)/300,0,1); v=1-.14*np.clip((Y-(H-300))/300,0,1); return np.repeat((hf[None]*v[:,None]*255).astype(np.uint8)[...,None],3,2)
L.Clip.vg=vg
_cn=L.corner
L.corner=lambda t0=0,op=.78,right=False,w=1020,h=820,t1=1e9:_cn(t0,op*(.92 if V=='o' else .55),right,min(w,1250 if V=='o' else 1100),min(h,640 if V=='o' else 560),t1)
L.dust=lambda F,t,k:None; L.tint=lambda F,c,op:None; L.flash=lambda F,k,c=WHT:None
_sh=L.shade
L.shade=lambda t0,op,t1=1e9,dur=.35,c=(6,6,9):(lambda f:(lambda F,t:None if LIGHT[0] else f(F,t)))(_sh(t0,op*.6,t1,dur,c))
_film=L.film; L.film=lambda F,t,k=1.:_film(F,t,k*.45)
def strip(t,s,col,f='An',bgc=(250,249,244)):   # printed on a white card with a soft shadow and a marker edge
    def mk():
        F_=font(s,f); w=int(F_.getlength(t)+s*.55); z=s*MAP[f][1]; h=int(z*1.42); im=Image.new('RGBA',(w+50,h+50),(0,0,0,0)); q=Image.new('L',im.size,0); ImageDraw.Draw(q).rectangle((27,33,27+w,33+h),fill=130); im.putalpha(q.filter(ImageFilter.GaussianBlur(10))); d=ImageDraw.Draw(im); d.rectangle((25,25,25+w,25+h),fill=bgc+(255,)); d.rectangle((25,25,25+max(8,int(z*.09)),25+h),fill=ink(col)+(255,)); d.text((25+w/2+z*.05,25+h/2+z*.355),t,font=F_,fill=ink(col)+(255,),anchor='ms'); return pm(im)
    return memo(('strp',t,int(s),col,f,bgc),mk)
_rect=L.rect
# ============ later stages: each engine module calls the one for its level
DROP=dict(o={'LEGAL','BROKE A RULE','AGAIN','NEXT PLAY','THE LAST YEAR','72',"YOU'VE SEEN IT",'THEY STOP','THEY HAVE TO','PENALTY','TOUCHDOWN','BLOW THE WHISTLE','FLAGGED','OFFSIDE','FLAG','KICK IT AGAIN','NOBODY HAS IT','SPIKES IT','THEY JUST WON','HE RUNS RIGHT','SO DO THEY','GO FOR TWO','5 YARDS','A NAME YOU KNOW','0:00','OREGON WINS','A WHOLE NEW TEAM','BRING IT BACK','WHICH ONE?'},
 n={'WORST TEAM','BEST PRIZE','FIRST PICK','ANYBODY','28 PLAYERS','HOW MANY?','NOT A QUARTERBACK','NOT ONCE','THE COACH','SHINY NEW QB','WHY?','BEG FOR IT?','THE DREAM','NOT THE PROBLEM','GOOD PLAYER','STILL AWFUL','BRAND NEW TEAM','AS A ROOKIE','THE SMART WAY','IS HE READY?','ARE THEY READY?','THIS IS YOU','NEW CITY','LESS PATIENT','BAD','HE HELD OUT','FOR ANYBODY','PAID EXTRA','SHOWED UP',"WOULDN'T",'NEVER','SIT OUT THE SEASON','WHO?','BAD YEAR FOR QBS','NO PRESSURE','GET OUT','TOOK HIM','GREAT PLAYER','NOT READY','KEPT THEIR JOBS'})[V]
def noop(*a,**k): return lambda F,t:None
def fx_(G):
    def slam(t,s,cx,cy,t0,col=WHT,t1=1e9,rot=0,mw=None,glow=None,k0=1.5,tr=0,drift=.02):
        if t in DROP: return None
        z=int(s*.80) if s>260 else int(s*.92); z=L.fit(t,z,mw,'An',tr) if mw else z; Q=L.T(t,z,col,'An',tr,sh=.8)
        if V=='o': return L.wipe(Q,cx,cy,t0,t1,.30,.5)
        C=strip(t,int(z*.86),col)
        def f(F,t_):
            u=t_-t0
            if u<0 or t_>=t1: return
            e=ease(u/.24)
            if LIGHT[0]: blit(F,Q,cx,cy,1,0,clamp(u/.10)*clamp((t1-t_)/.06))
            else: _bl(F,C,cx,cy+46*(1-e),1,rot*.4,clamp(u/.10)*clamp((t1-t_)/.06))
        return f
    G.update(slam=slam,shake=noop,split=noop,rays=noop,fl=noop,zcut=noop)
def rough(w,h,seed,lw):   # a box drawn by hand
    r=np.random.default_rng(seed); im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im); m=18; P=[]
    for (x0,y0),(x1,y1) in (((m,m),(w-m,m+r.integers(-5,6))),((w-m,m),(w-m+r.integers(-4,5),h-m)),((w-m,h-m),(m,h-m+r.integers(-5,6))),((m,h-m),(m+r.integers(-4,5),m-4))):
        n=14; q=[(x0+(x1-x0)*i/n+r.normal(0,1.3),y0+(y1-y0)*i/n+r.normal(0,1.3)) for i in range(n+1)]; d.line(q,fill=255,width=lw,joint='curve')
    return np.asarray(im).copy()
def stampspr(t,s,col,fill=False):   # no rubber stamps any more: chalk in a hand-drawn box, or red marker on a card
    def mk():
        if V=='o':
            paper_=t in ('FAKE','NO SUCH SCHOOL','FOOLED'); cc=(186,26,26) if paper_ else pale(col); a=np.asarray((_T if paper_ else L.T)(t,int(s*.95),cc,'An',sh=0)).astype(np.float32); ys,xs=np.where(a[...,3]>40); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
            if len(t)==1: return np.ascontiguousarray(a.astype(np.uint8))
            h0,w0=a.shape[:2]; w=w0+int(s*.75); h=h0+int(s*.62); m=rough(w,h,len(t)*3+int(s),max(6,int(s*.05))).astype(np.float32)/255; g=(m*grain(h,w,.3))[...,None]; b=np.zeros((h,w,4),np.float32); e=int(s*.07)
            if not paper_: b[e:h-e,e:w-e,:3]=np.array(bgr((32,48,43)),np.float32)*.86; b[e:h-e,e:w-e,3]=.86*255
            b[...,:3]=b[...,:3]*(1-g)+np.array(bgr(cc),np.float32)*g; b[...,3]=np.maximum(b[...,3],g[...,0]*255); x,y=(w-w0)//2,(h-h0)//2; R=b[y:y+h0,x:x+w0]; al=a[...,3:]/255; R[:]=a+R*(1-al); return np.ascontiguousarray(b.clip(0,255).astype(np.uint8))
        z=int(s*.74); f=ImageFont.truetype(f'{D}font/Pm.ttf',z); w=int(f.getlength(t)+z*.9); h=int(z*1.55); im=Image.new('RGBA',(w+44,h+44),(0,0,0,0)); q=Image.new('L',im.size,0); ImageDraw.Draw(q).rectangle((22+3,22+6,22+w+3,22+h+6),fill=120); im.putalpha(q.filter(ImageFilter.GaussianBlur(9))); d=ImageDraw.Draw(im); d.rectangle((22,22,22+w,22+h),fill=(250,249,244,255)); d.text((22+w/2,22+h/2+2),t,font=f,fill=ink(col)+(255,) if ink(col)!=INKD else (196,32,30,255),anchor='mm'); return pm(im)
    return memo(('st2',t,int(s),col),mk)
def stamp(t,cx,cy,t0,s=110,col=RED,rot=-6,t1=1e9):
    S=stampspr(t,s,col)
    def f(F,tt):
        u=tt-t0
        if u<0 or tt>=t1: return
        if V=='o': w=S.shape[1]; q=max(6,int(w*ease(u/.34))); _bl(F,S[:,:q] if rot==0 or u<.34 else S,cx-(w/2 if u<.34 else 0),cy,1,0 if u<.34 else 0,clamp((t1-tt)/.12),0 if u<.34 else .5,.5)
        else: _bl(F,S,cx,cy+40*(1-ease(u/.2)),1,rot*.5,clamp(u/.08)*clamp((t1-tt)/.12))
    f.hit=t0+.10; return f
L.stampspr,L.stamp=stampspr,stamp
_lb=L.label
def label(t,x,cy,t0,k,s=34,t1=1e9,col=None,ax=0):   # small labels have to be readable on a phone
    s=max(46,int(s*1.15)) if V=='o' else max(40,int(s*1.05)); m=(1860-x) if ax==0 else 1700
    while L.tw(t,s,'B7',.12)+40>m and s>34: s-=2
    return _lb(t,x,cy,t0,k,s,t1,col,ax)
L.label=label
def chip(G):
    o=G['chip']
    return (lambda t,k=None,s=34,bg=(18,19,25),fg=WHT,op=235:o(t,k,int(s*1.06),(250,249,245),INKD,245)) if V=='n' else (lambda t,k=None,s=34,bg=(18,19,25),fg=WHT,op=235:o(t,None,int(s*1.08),(22,34,30),fg,200))
def gc_(G):
    seeds={}
    class Bk:
        dust=0
        def __init__(s,n,k=None,**a): s.q=sum(map(ord,str(n)))
        def __call__(s,F,t,u,d): board_bg(F,s.q)
    class BkC(Bk):
        def __init__(s,c,k=None,*a,**b): s.q=sum(map(ord,str(getattr(c,'n',c.__class__.__name__))))
    class Solid(Bk):
        def __init__(s,c=(0,0,0)): s.q=2
    P=G['Pan']; pc=P.__call__; pi=P.__init__
    def pinit(s,n,K,gray=0.,dark=1.,vig=.45,sat=1.): pi(s,n,K,gray,min(1.,max(dark,.94)),.10,sat)
    def pcall(s,F,t,u,d): LIGHT[0]=0; pc(s,F,t,u,d)
    P.__init__=pinit; P.__call__=pcall; G['ACC'].update({k:pale(v) for k,v in G['ACC'].items()} if V=='o' else {})
    c2=chip(G); G.update(Bk=Bk,BkC=BkC,Solid=Solid,chip=c2,curl=lambda O,F,u,dur=.46:None,jaws=lambda F,q,dx=0,dy=0:None,hz=lambda *a:None)
    G['note']=lambda t,x,y,t0,t1=1e9,k=None,s=32,ax=0:L.slide(c2(t,k,s),x,y,t0,0,16,t1,ax,.5)
    hv=G['halves']; G['halves']=lambda A,B,t0=0,w=10,col=WHT,sl=70:hv(A,B,t0,w,col,0)
def wrap_low(words,label,corner,fit,slide):   # names and facts at the lower left
    def low(t,lab_,big_,t2=None,sz=150,col=None,mw=1100,t1=1e9,y=None,k=None,dark=.80):
        import ph
        kk=ph.KK[0] if k is None else k
        if V=='o': z=min(int(sz*.92),168); z=fit(big_,z,mw); y=y or 968-.36*z; return [dark and corner(t,dark,w=1000,h=520),lab_ and label(lab_,118,y-z*.50-36,t,kk,44,t1),words(big_,z,118,y,t2 or t+.08,col or WHT,t1=t1,mw=mw,dur=.5)]
        z=min(int(sz*.72),118); z=fit(big_,z,mw)
        def mk():
            f1,f2=font(44,'B7'),font(z,'An'); w=int(max(f1.getlength(lab_ or ''),f2.getlength(big_))+92); h=int(z*.60*1.45+(58 if lab_ else 26)); im=Image.new('RGBA',(w+60,h+60),(0,0,0,0)); q=Image.new('L',im.size,0); ImageDraw.Draw(q).rectangle((30+2,30+8,30+w+2,30+h+8),fill=130); im.putalpha(q.filter(ImageFilter.GaussianBlur(11))); d=ImageDraw.Draw(im); d.rectangle((30,30,30+w,30+h),fill=(250,249,244,255)); yb=30+h-int(z*.60*.52)-10
            if lab_: d.text((30+40,30+34),lab_,font=f1,fill=(112,114,122,255),anchor='lm')
            return pm(im),yb,h
        B,yb,h=memo(('lowc',lab_,big_,z),mk); X,Y=90,1020-h-30
        txt=_T(big_,z,ink(col) if col else INKD,'An',0,0,INK,None,0,0); tb=t2 or t+.08
        def f(F,t_):
            u=t_-t
            if u<0 or t_>=t1: return
            e=ease(u/.28); o=clamp(u/.10)*clamp((t1-t_)/.10); y0=Y+50*(1-e); _bl(F,B,X-30,y0,1,0,o,0,0)
            if t_>=tb: a=ease((t_-tb)/.25); _bl(F,txt[:,:max(6,int(txt.shape[1]*a))],X+40-pads(z),y0+yb,1,0,o,0,.5)
        return [f]
    return low
