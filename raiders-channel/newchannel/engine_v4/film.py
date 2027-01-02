# film.py: the "contact sheet" look: real pictures in natural light, a strip of seven film frames on a light table, serif type, one red grease pencil
from L import *
from L import _c
CRM=(246,242,232); INK2=(28,27,25); GP=(212,36,28); AMB=(236,168,70); SOFT=(204,199,188)
sm=lambda f:f*f*(3-2*f)
def Tab(dark=0,warm=1.):   # light table (or the charcoal paper of a contact sheet)
    def mk():
        w,h=W+80,H+60; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.random.default_rng(5+dark); n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.1)
        q=np.clip(np.hypot((xx-w/2)/(w*.62),(yy-h*.46)/(h*.72)),0,1); b=np.array((31,31,34) if dark else (224,234,238),np.float32)*(1-(.45 if dark else .17)*q**2)[...,None]; return (b+n[...,None]*(2.6 if dark else 1.5)+r.normal(0,1.2,(h,w,1))).clip(0,255).astype(np.uint8)
    def f(F,t,u,d): P=memo(('tab',dark),mk); x=int(40+26*math.sin(t*.16)); y=int(30+20*math.cos(t*.13)); F[:]=P[y:y+H,x:x+W]
    f.light=0 if dark else 1; return f
def shd(side,op=.66):   # soft side or bottom shade so words read, nothing on the rest of the picture
    def mk():
        X=np.arange(W,dtype=np.float32); Y=np.arange(H,dtype=np.float32); g=np.ones((H,W),np.float32); g*=(1-.16*sm(np.clip((Y-(H-250))/250,0,1)))[:,None]
        if 'L' in side: g*=(1-op*sm(np.clip((1120-X)/1120,0,1)))[None]
        if 'R' in side: g*=(1-op*sm(np.clip((X-(W-1120))/1120,0,1)))[None]
        if 'B' in side: g*=(1-op*sm(np.clip((Y-(H-620))/620,0,1)))[:,None]
        if 'A' in side: g*=1-op
        return np.repeat((g*255).astype(np.uint8)[...,None],3,2)
    return memo(('shd',side,op),mk)
def grade(a,gray,sat=.96):
    x=a.astype(np.float32)/255; g=x@np.array([.114,.587,.299],np.float32); st=sat*(1-gray); x=g[...,None]+(x-g[...,None])*st
    if gray>.9: x=x*np.array([.95,.985,1.],np.float32)
    x=x+.10*(x-.5)*(1-np.abs(x-.5)*1.4); return (x*255).clip(0,255).astype(np.uint8)
class Pic:   # a real photo, full screen. z: start and end size; (fx,fy): what stays in view; to: where the view ends; par: the person moves a touch more than the background
    def __init__(s,n,z=(1.02,1.09),fx=.5,fy=.42,to=None,par=.03,sh='',op=.66,gray=0.,dark=1.,dim_=None,light=0): s.__dict__.update({a:b for a,b in locals().items() if a!='s'})
    def bake(s):
        def mk():
            a=grade(img(s.n),s.gray); fg=None
            if s.dark!=1: a=(a*s.dark).astype(np.uint8)
            if s.par and os.path.exists(f'{D}pp/{s.n}_m.png'):
                m=img(s.n,'_m'); mm=m.astype(np.float32)/255; ys,xs=np.mgrid[0:a.shape[0]:8,0:a.shape[1]:8]; q=mm[::8,::8]; fg=(np.dstack([(a*mm[...,None]).astype(np.uint8),m]),np.array([(xs*q).sum()/max(1,q.sum()),(ys*q).sum()/max(1,q.sum())]))
            return a,fg
        v=memo(('pk',id(s)),mk); evict('pk',5); return v
    def __call__(s,F,t,u,d):
        a,fg=s.bake(); h,w=a.shape[:2]; p=u/max(d,.1); pe=p*.75+.25*eio(p); b=max(W/w,H/h); z=b*(s.z[0]+(s.z[1]-s.z[0])*pe); to=s.to or (s.fx,s.fy); fx,fy=s.fx+(to[0]-s.fx)*pe,s.fy+(to[1]-s.fy)*pe; ox=min(0,max(W-w*z,W/2-w*fx*z)); oy=min(0,max(H-h*z,H/2-h*fy*z)); M=np.float32([[z,0,ox],[0,z,oy]]); s.M=M
        F[:]=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
        if fg: k=1+s.par*(.15+.85*p); C=fg[1]; M2=M.copy(); M2[:,:2]*=k; M2[:,2]=M[:,:2]@C+M[:,2]-M2[:,:2]@C; over(F,cv2.warpAffine(fg[0],M2,(W,H),flags=cv2.INTER_LINEAR,borderValue=0))
        cv2.multiply(F,shd(s.sh,s.op),F,1/255.)
        if s.dim_: a_,b_,c_=s.dim_; k=1-c_*clamp((t-a_)/(b_-a_)); dim(F,k)
class Vid(Clip):   # a real clip, full screen, natural light
    def __init__(s,n,map,sh='',op=.6,**a): super().__init__(n,map,full=True,**{**dict(z=(1.,1.)),**a}); s.sh=sh; s.op=op
    def vg(s): return shd('')
    def __call__(s,F,t,u,d):
        super().__call__(F,t,u,d)
        if s.sh: cv2.multiply(F,shd(s.sh,s.op),F,1/255.)
class Seq:   # a few stills from the same video, cut like slow frames
    def __init__(s,ns,step=1.1,**a): s.p=[Pic(n,**a) for n in ns]; s.step=step
    def __call__(s,F,t,u,d):
        i=int(u/s.step)%len(s.p); v=u-int(u/s.step)*s.step; s.p[i](F,t,u,d)
        if v<.16 and u>s.step: G=F.copy(); s.p[i-1](G,t,u,d); cv2.addWeighted(F,v/.16,G,1-v/.16,0,F)
def Blk(F,t,u,d): F[:]=(9,9,10)
# ---------- type
def head(t,s,x,cy,t0,t1=1e9,col=CRM,f='Dm',ax=0,mw=None,sh=None,dur=.5):   # a serif line that rises out of its own baseline
    s=fit(t,s,mw,f) if mw else s; S=T(t,s,col,f,sh=(.0 if col==INK2 else .5) if sh is None else sh); h,w=S.shape[:2]
    def g(F,q):
        u=q-t0
        if u<0 or q>=t1: return
        e=ease(u/dur); k=int((1-e)*h*.72); o=S[:h-k] if k else S
        if k: o=o.copy(); n=min(40,o.shape[0]); o[-n:]=(o[-n:]*np.linspace(1,0,n)[:,None,None]).astype(np.uint8)
        a=clamp(u/.16)*clamp((t1-q)/.14); blit(F,o,x-(pads(s) if ax==0 else -pads(s) if ax==1 else 0),cy-h/2+k,1,0,a,ax,0)
    g.head=t0; return g
def lab(t,x,cy,t0,t1=1e9,s=32,col=CRM,ax=0):   # small plain label
    S=T(t,s,col,'Lk',.015,sh=0 if col==INK2 else .55)
    def g(F,q):
        u=q-t0
        if 0<=u and q<t1: blit(F,S,x-(pads(s) if ax==0 else -pads(s) if ax==1 else 0),cy+8*(1-ease(u/.3)),1,0,clamp(u/.22)*clamp((t1-q)/.14),ax)
    return g
def cnt(v0,v1,t0,dur,fmt,s,x,cy,t1=1e9,col=CRM,ax=0,f='Dm',mw=1100):
    s=fit(fmt(v1),s,mw,f); wd=tw(fmt(v1),s,f)
    def g(F,q):
        u=q-t0
        if u<0 or q>=t1: return
        v=v0+(v1-v0)*ease(u/dur) if u<dur else v1; S=T(fmt(v),s,col,f,sh=0 if col==INK2 else .5); evict('T',300); blit(F,S,x-(pads(s) if ax==0 else -pads(s) if ax==1 else 0),cy,1,0,clamp(u/.14)*clamp((t1-q)/.14),ax)
    g.tick=(t0,t0+dur); return g
# ---------- red grease pencil
def wax(F,P,th,col=GP):   # a waxy line: solid core, broken edges
    P=np.array(P,np.float32)
    if len(P)<2: return
    I=lambda o:[np.int32((P+o)*16)]; cv2.polylines(F,I((0,0)),False,bgr(col),max(2,int(th)),cv2.LINE_AA,4); r=np.random.default_rng(3); n=len(P); e=r.normal(0,th*.16,(n,2)).astype(np.float32); cv2.polylines(F,[np.int32((P+e+th*.30)*16)],False,bgr(tuple(min(255,int(c*1.12)) for c in col)),max(1,int(th*.45)),cv2.LINE_AA,4); cv2.polylines(F,[np.int32((P-e-th*.34)*16)],False,bgr(tuple(int(c*.86) for c in col)),max(1,int(th*.35)),cv2.LINE_AA,4)
def _line(a,b,n=40,wob=3,seed=1): q=np.linspace(0,1,n)[:,None]; r=np.random.default_rng(seed); w_=np.interp(np.linspace(0,7,n),np.arange(8),r.normal(0,wob,8)); a,b=np.array(a,float),np.array(b,float); d=(b-a)/max(1,np.hypot(*(b-a))); return a+(b-a)*q+np.stack([-d[1]*w_,d[0]*w_],1)
def _ell(cx,cy,rx,ry,n=90,turn=1.12,rot=-4): q=np.linspace(-2.2,-2.2+2*math.pi*turn,n); k=1+.035*np.sin(q*1.5+1)-.05*np.linspace(0,1,n); X,Y=rx*k*np.cos(q),ry*k*np.sin(q); c,d=math.cos(math.radians(rot)),math.sin(math.radians(rot)); return np.stack([cx+c*X-d*Y,cy+d*X+c*Y],1)
def part_(P,u): return P[:max(2,int(len(P)*clamp(u)))]
def circ(cx,cy,rx,ry,t0,t1=1e9,th=11,dur=.45):
    P=_ell(cx,cy,rx,ry)
    def g(F,t):
        if t0<=t<t1: wax(F,part_(P,eio((t-t0)/dur)),th)
    g.pen=t0; return g
def strike(x0,y0,x1,y1,t0,t1=1e9,th=13,dur=.26):
    P=_line((x0,y0),(x1,y1))
    def g(F,t):
        if t0<=t<t1: wax(F,part_(P,(t-t0)/dur),th)
    g.pen=t0; return g
def xx(cx,cy,r,t0,t1=1e9,th=14):
    A,B=_line((cx-r,cy-r*.8),(cx+r,cy+r*.8),seed=2),_line((cx+r,cy-r*.82),(cx-r,cy+r*.78),seed=4)
    def g(F,t):
        if t0<=t<t1:
            wax(F,part_(A,(t-t0)/.16),th)
            if t>t0+.2: wax(F,part_(B,(t-t0-.2)/.16),th)
    g.pen=t0; return g
def pen(t,s,x,cy,t0,t1=1e9,rot=-4,ax=0,col=GP,cps=20,f='Gp'):   # handwriting
    S=T(t,s,col,f,sh=0,stroke=0); w=S.shape[1]; dur=max(.25,len(t)/cps)
    def g(F,q):
        u=(q-t0)/dur
        if u<0 or q>=t1: return
        o=S
        if u<1: k=max(4,int(pads(s)+(w-2*pads(s))*u)); o=S.copy(); o[:,k:]=0
        blit(F,o,x-(pads(s) if ax==0 else 0),cy,1,rot,clamp((t1-q)/.14),ax)
    g.pen=t0; return g
def arrow(a,b,t0,bend=-60,t1=1e9,th=9):
    q=np.linspace(0,1,50)[:,None]; a_,b_=np.array(a,float),np.array(b,float); d=b_-a_; n_=np.array([-d[1],d[0]])/max(1,np.hypot(*d)); P=a_+d*q+n_*bend*4*q*(1-q); v=P[-1]-P[-6]; an=math.atan2(v[1],v[0]); H1=[P[-1]+46*np.array([math.cos(an+z),math.sin(an+z)]) for z in (2.6,-2.6)]
    def g(F,t):
        u=(t-t0)/.4
        if u<0 or t>=t1: return
        wax(F,part_(P,eio(u)),th)
        if u>1: wax(F,[H1[0],P[-1],H1[1]],th)
    g.pen=t0; return g
# ---------- film and prints
def crop32(n,box_=None,gray=0,ar=1.5,fx=.5,fy=.4,w=690):
    def mk():
        a=img(n); h,w_=a.shape[:2]
        if box_: a=a[int(box_[1]*h):int(box_[3]*h),int(box_[0]*w_):int(box_[2]*w_)]; h,w_=a.shape[:2]
        if w_/h>ar: q=int(h*ar); x=int((w_-q)*fx); a=a[:,x:x+q]
        else: q=int(w_/ar); y=int((h-q)*fy); a=a[y:y+q]
        return grade(cv2.resize(a,(w,int(round(w/ar))),interpolation=cv2.INTER_AREA if a.shape[1]>w else cv2.INTER_CUBIC),gray)
    return memo(('c32',n,box_,gray,ar,fx,fy,w),mk)
def neg(a): x=255-a.astype(np.float32); g=x@np.array([.114,.587,.299],np.float32); return (np.stack([g*.42,g*.60,g*.90],2)*.80+np.array([6,12,20])).clip(0,255).astype(np.uint8)   # an undeveloped colour negative, orange
def printspr(n,w,ar=1.5,box_=None,gray=0,fx=.5,fy=.4,no='',bd=.035):   # photographic print with the black film edge left on
    def mk():
        a=crop32(n,box_,gray,ar,fx,fy,w) if n else np.full((int(w/ar),w,3),(24,26,30),np.uint8); h=a.shape[0]; b=int(w*bd); o=np.full((h+2*b,w+2*b,3),(20,21,24),np.uint8); o[b:b+h,b:b+w]=a; im=Image.fromarray(o[...,::-1]); d=ImageDraw.Draw(im); s=int(b*.62)
        if no: d.text((b*1.2,h+b*1.52),no,font=font(s,'Lk'),fill=AMB,anchor='lm'); d.polygon([(w-b,h+b*1.2),(w-b,h+b*1.8),(w-b*.4,h+b*1.5)],fill=AMB)
        P=36; q=Image.new('L',(im.size[0]+2*P,im.size[1]+2*P),0); ImageDraw.Draw(q).rectangle((P+4,P+10,P+im.size[0]-4,P+im.size[1]+6),fill=150); O=Image.new('RGBA',q.size,(0,0,0,0)); O.putalpha(q.filter(ImageFilter.GaussianBlur(13))); O.paste(im.convert('RGBA'),(P,P)); return pm(O)
    return memo(('prt',n,w,ar,box_,gray,fx,fy,no),mk)
def prt(n,w,cx,cy,t0,rot=0,t1=1e9,dx=0,dy=-90,grow=.012,**a):   # a print dropped on the table
    S=printspr(n,w,**a)
    def g(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        e=1-ease(u/.34); blit(F,S,cx+dx*e,cy+dy*e,1+.10*e+grow*min(u,6)/6*3,rot+5*e*(1 if rot>=0 else -1),clamp(u/.10)*clamp((t1-t)/.14))
    g.drop=t0; return g
FR={7:('dyclose',dict(fx=.5,fy=.3)),6:('prrun',dict(fx=.5,fy=.3)),5:('petenn',dict(fx=.35)),4:('larun',dict(fx=.5,fy=.25)),3:('clbig',dict(fx=.4)),2:('dupoint',dict(fx=.5,fy=.25)),1:('dastiff',dict(fx=.3))}
NM={7:'Michael Dyer',6:'Tyrone Prothro',5:'Ryan Perrilloux',4:'Marcus Lattimore',3:'Maurice Clarett',2:'Marcus Dupree',1:'Ernie Davis'}; ORD=(7,6,5,4,3,2,1)
FW,FH,GAP,EDG=690,460,30,84; PIT=FW+GAP; SW=PIT*7+GAP; SHH=FH+2*EDG
def filmbase(w,no=None,pit=PIT,first=GAP):   # black film with sprocket holes (clear) and generic edge numbers
    def mk():
        im=Image.new('RGBA',(w,SHH),(22,20,19,255)); d=ImageDraw.Draw(im)
        for x in range(14,w,60):
            for y in (20,SHH-20-38): d.rounded_rectangle((x,y,x+30,y+38),7,fill=(0,0,0,0))
        if no:
            for i,t in enumerate(no): x=first+i*pit; d.text((x+8,EDG-13),t,font=font(20,'Lk'),fill=AMB+(255,),anchor='lm'); d.text((x+FW*.5,EDG-13),t+'A',font=font(20,'Lk'),fill=AMB+(255,),anchor='lm'); d.polygon([(x+FW*.5-22,EDG-20),(x+FW*.5-22,EDG-6),(x+FW*.5-8,EDG-13)],fill=AMB+(255,))
        return pm(im)
    return memo(('fb',w,tuple(no or ()),pit),mk)
def frimg(k,neg_=False): n,a=FR[k]; return memo(('fi',k,neg_),lambda:neg(crop32(n,gray=1. if k==1 else 0,**a)) if neg_ else crop32(n,gray=1. if k==1 else 0,**a))
BLANK=np.full((FH,FW,3),(30,28,27),np.uint8)
class Strip:   # the seven. pos: k -> time it turns into a picture; x_: k -> time it is crossed out; note: k -> (text, time); ring: k -> time; cam: [(t, centre frame, zoom)]; blank: frames with nothing on them yet
    def __init__(s,pos={},x_={},note={},ring_={},cam=((0,7,.5),),blank=(2,1),cy=.45,dark=0,name=None): s.__dict__.update({a:b for a,b in locals().items() if a!='s'}); s.light=0 if dark else 1; s.T=Tab(dark)
    def at(s,t):
        C=s.cam; i=max([j for j,c in enumerate(C) if t>=c[0]] or [0]); a=C[i]; b=C[min(i+1,len(C)-1)]; q=eio((t-a[0])/max(.01,b[0]-a[0])) if b is not a else 0; return [a[j]+(b[j]-a[j])*q for j in (1,2)]
    def xy(s,k,t): c,z=s.at(t); return W/2+(c-k)*PIT*z,H*s.cy,z   # 7 on the left, 1 on the right
    def __call__(s,F,t,u,d):
        s.T(F,t,u,d); c,z=s.at(t); z*=1+.012*math.sin(t*.5); cy=H*s.cy; B=filmbase(SW,[str(k) for k in ORD]); x0=W/2+(c-7)*PIT*z-(GAP+FW/2)*z
        sh=memo(('fsh',),lambda:np.dstack([np.zeros((SHH//4+40,60,3),np.uint8),(cv2.GaussianBlur(np.pad(np.ones((SHH//4,20)),20),(0,0),7)*110).astype(np.uint8)])); q=cv2.resize(sh[:,29:31],(W,int((SHH+160)*z)),interpolation=cv2.INTER_LINEAR); blit(F,q,W/2,cy+10*z,1,0,.55)
        O=np.zeros((H,W,4),np.uint8); M=np.float32([[z,0,x0],[0,z,cy-SHH*z/2]]); over_=cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_LINEAR if z>.6 else cv2.INTER_AREA,borderValue=0); over(F,over_)
        for k in ORD:
            X=W/2+(c-k)*PIT*z
            if X<-FW*z or X>W+FW*z: continue
            tp=s.pos.get(k); a=BLANK if k in s.blank and (tp is None or t<tp) else frimg(k,tp is None or t<tp); w,h=max(2,int(FW*z)),max(2,int(FH*z)); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR)
            if k in s.x_ and t>s.x_[k]+.2: a=cv2.convertScaleAbs(a,alpha=.62)
            if tp is not None and 0<=t-tp<.2: q=(1-(t-tp)/.2)**2; a=cv2.addWeighted(a,1-.85*q,np.full_like(a,255),.85*q,0)
            x=int(X-w/2); y=int(cy-h/2); xa,xb=max(0,x),min(W,x+w)
            if xb>xa: F[y:y+h,xa:xb]=a[:,xa-x:xb-x]
        for k in ORD:
            X=W/2+(c-k)*PIT*z
            if k in s.x_ and t>=s.x_[k]: xx(X,cy,FH*.40*z,s.x_[k],th=max(5,20*z))(F,t)
            if k in s.ring_ and t>=s.ring_[k]: wax(F,part_(_ell(X,cy,FW*.57*z,FH*.66*z),eio((t-s.ring_[k])/.5)),max(5,17*z))
            if k in s.note: tx,tn=s.note[k]; X=X if X<-60 or X>W+60 else min(max(X,230),W-230); pen(tx,int(112*z+22),X,cy+(SHH/2+66)*z+14,tn,ax=.5)(F,t)
            if s.name and k in s.name: lab(NM[k],X,cy-(SHH/2+40)*z,s.name[k],s=int(30+18*z),col=INK2,ax=.5)(F,t)
class Title:   # the film is pulled through to his frame; it comes up as a negative, the shutter fires, and it is a picture
    card=True
    def __init__(s,k,n,l1,l2,sub,side='L',gray=0,z=(1.,1.05),fx=.5,fy=.4,box_=None,rest=(),mw=760): s.__dict__.update({a:b for a,b in locals().items() if a!='s'}); s.cap=False
    def __call__(s,F,t,u,d):
        fw,fh=1620,912; z=fh/FH; t0=t-u
        def mk():
            a=crop32(s.n,s.box_,s.gray,fw/fh,s.fx,s.fy,fw+120); g=shd(s.side,.72)[84:84+fh,150:150+fw]; return a,neg(a),g
        a,ng,g=memo(('ti',s.k),mk); B=filmbase(2*PIT+GAP,[str(s.k),str(s.k-1) if s.k>1 else ' ']); e=1-clamp(u/.40); mv=int((e**2.4)*3100); zz=s.z[0]+(s.z[1]-s.z[0])*clamp(u/max(d,.1)); on=u>=.46
        F[:]=(20,19,18); E=memo(('ted',),lambda:mkedge()); off=(mv+ (7 if u<.40 and int(u*60)%2 else 0)); 
        for Y,i in ((0,0),(H-84,1)): q=np.roll(E[i],off%76,1); F[Y:Y+84]=q[:,:W]
        im=a if on else ng; h_,w_=im.shape[:2]; k=zz*fw/w_*1.06; M=np.float32([[k,0,fw/2-w_*k*.5],[0,k,fh/2-h_*k*.5]]); P=cv2.warpAffine(im,M,(fw,fh),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
        if mv>6: P=cv2.blur(P,(min(161,mv//9|1),1))
        if on: cv2.multiply(P,g,P,1/255.)
        for x,X in ((150+mv,P),(150+mv-fw-46,None),(150+mv-2*(fw+46),None)):
            xa,xb=max(0,x),min(W,x+fw)
            if xb<=xa: continue
            F[84:84+fh,xa:xb]=(34,33,31) if X is None else X[:,xa-x:xb-x]
        if .46<=u<.62: flash(F,.9*(1-(u-.46)/.16)**2)
        x=230 if s.side=='L' else 1690; ax=0 if s.side=='L' else 1; c=CRM; n=fit(s.l2 if len(s.l2)>len(s.l1) else s.l1,200,s.mw,'Dm')
        lab(s.sub,x+4,330,t0+.66,s=36,ax=ax)(F,t); head(s.l1,n,x,470,t0+.52,ax=ax)(F,t); head(s.l2,n,x,470+n*1.02,t0+.60,ax=ax)(F,t)
def mkedge():
    R=[]
    for i in (0,1):
        im=Image.new('RGB',(76*52,84),(20,18,18)); d=ImageDraw.Draw(im)
        for j in range(52): d.rounded_rectangle((j*76+18,16,j*76+56,16+50),9,fill=(222,218,206))
        R.append(np.asarray(im)[...,::-1].copy())
    return R
class Run:   # film running through fast, either way; frames: photo names or None for an empty frame
    def __init__(s,fr,v=2200,z=1.5,gray=0,dark=1,ez=None): s.fr=fr; s.v=v; s.z=z; s.gray=gray; s.T=Tab(1); s.ez=ez; s.light=0
    def __call__(s,F,t,u,d):
        s.T(F,t,u,d); z=s.z; n=len(s.fr); B=filmbase(PIT*3+GAP,[' ']*3); x=s.ez(u,d) if s.ez else s.v*u; v=(s.ez(u+.008,d)-s.ez(u-.008,d))/.016 if s.ez else s.v; cy=H*.5; p=PIT*z; i0=math.floor(x/p); h=int(SHH*z); R=np.zeros((h,W,3),np.uint8); R[:]=(19,20,22)
        for i in range(-1,int(W/p)+2):
            X=int(i*p-(x%p)); k=(i+i0)%n; nm=s.fr[k]; a=memo(('ru',nm,z,s.gray),lambda:cv2.resize(crop32(nm,gray=s.gray),(int(FW*z),int(FH*z)))) if nm else cv2.resize(BLANK,(int(FW*z),int(FH*z))); w=a.shape[1]; xa,xb=max(0,X),min(W,X+w)
            if xb>xa: R[int(EDG*z):int(EDG*z)+a.shape[0],xa:xb]=a[:,xa-X:xb-X]
        q=60*z
        for j in range(-1,int(W/q)+2):
            X=j*q-(x%q)
            for y in (20*z,(SHH-58)*z): cv2.rectangle(R,(int(X),int(y)),(int(X+30*z),int(y+38*z)),(196,206,210),-1)
        b=int(min(190,abs(v)/60*.5))|1
        if b>3: R=cv2.blur(R,(b,1))
        y=int(cy-h/2); ya,yb=max(0,y),min(H,y+h); F[ya:yb]=R[ya-y:yb-y]
class Leader:   # the countdown at the head of a reel: the hand sweeps, then the number lands at tn
    light=1
    def __init__(s,n,tn,t0,lines=()): s.n=n; s.tn=tn; s.t0=t0
    def __call__(s,F,t,u,d):
        def mk(): r=np.random.default_rng(8); n=cv2.GaussianBlur(r.normal(0,1,(H+20,W+20)).astype(np.float32),(0,0),1.6)*5; yy,xx_=np.mgrid[0:H+20,0:W+20]; q=np.hypot((xx_-W/2)/(W*.6),(yy-H/2)/(H*.7)); return (np.array((186,198,204),np.float32)*(1-.16*np.clip(q,0,1.2)**2)[...,None]+n[...,None]).clip(0,255).astype(np.uint8)
        B=memo(('ldr',),mk); r=np.random.default_rng(int(t*24)); jx,jy=r.integers(0,8,2); F[:]=B[jy:jy+H,jx:jx+W]; cx,cy=W//2,470; on=t>=s.tn
        an=((t-s.tn)*360-90)%360
        ov=F.copy(); cv2.ellipse(ov,(cx,cy),(1300,1300),0,-90,an if an>=-90 else an+360,(150,162,168),-1,cv2.LINE_AA)
        cv2.addWeighted(ov,.55,F,.45,0,F); k=(70,76,80)
        cv2.line(F,(0,cy),(W,cy),k,3,cv2.LINE_AA); cv2.line(F,(cx,0),(cx,H),k,3,cv2.LINE_AA); a=math.radians(an); cv2.line(F,(cx,cy),(int(cx+1300*math.cos(a)),int(cy+1300*math.sin(a))),(40,44,46),5,cv2.LINE_AA)
        for R_ in (330,372): cv2.circle(F,(cx,cy),R_,(238,244,246),9,cv2.LINE_AA)
        if on: blit(F,T(s.n,560,INK2,'Dm',sh=0),cx,cy-6,1+.10*(1-ease((t-s.tn)/.22)),0,clamp((t-s.tn)/.05))
        if t<s.tn: pass
        for i in range(2):
            if r.random()<.5: x=int(r.integers(0,W)); cv2.line(F,(x,0),(x+int(r.integers(-5,5)),H),(226,232,234),1)
        if 0<=t-s.tn<.10: flash(F,.6*(1-(t-s.tn)/.10))
def sheet15(t0,dur,tr):   # fifteen empty frames, one per game, that light up as the count runs
    def g(F,t):
        for i in range(15):
            r,c=divmod(i,5); X,Y=942+c*178,250+r*190; on=t>=t0+dur*(1-(1-(i+.5)/15)**(1/2.2)); u=t-(tr or t0-.5)-.03*i
            if u<0: continue
            rect(F,X-8,Y-30,X+170-8,Y+150,(24,22,21),clamp(u/.12))
            for j in range(5): rect(F,X+6+j*32,Y-22,X+22+j*32,Y-10,(228,224,212),clamp(u/.12)); rect(F,X+6+j*32,Y+130,X+22+j*32,Y+142,(228,224,212),clamp(u/.12))
            rect(F,X,Y,X+154,Y+118,(214,206,184) if on else (46,43,40),clamp(u/.12))
            if on: blit(F,T(str(i+1),64,INK2,'Dm',sh=0),X+77,Y+59)
    g.ticks=[t0+dur*(1-(1-(i+.5)/15)**(1/2.2)) for i in range(15)]; return g
def hops(t0,n,yd,ts=None,cy=560):   # the same 14 yards, over and over, in grease pencil along a ruler of yards
    def g(F,t):
        x0,x1=170,1750; p=(x1-x0)/(n*yd); wax(F,part_(_line((x0-30,cy),(x1+30,cy),seed=6,wob=2),(t-t0+.35)/.3),7,INK2)
        for i in range(0,int(n*yd)+1,10):
            if t>t0-.2: X=x0+i*p; cv2.line(F,(int(X),cy),(int(X),cy+26),bgr(INK2),5,cv2.LINE_AA); blit(F,T(str(i),40,INK2,'Lk',sh=0),X,cy+58)
        for i in range(n):
            v=clamp((t-t0-.30*i)/.28)
            if v<=0: break
            a,b=x0+i*yd*p,x0+(i+1)*yd*p; q=np.linspace(0,v,40); wax(F,np.stack([a+(b-a)*q,cy-8-np.sin(q*math.pi)*210],1),13)
            if v>=1: blit(F,T('14',104,INK2,'Dm',sh=0),(a+b)/2,cy-290,back((t-t0-.30*i-.28)/.2))
    g.ticks=[t0+.30*i+.28 for i in range(n)]; return g
class Sheet7:   # all seven at once: two strips on the contact sheet. Same switches as Strip
    def __init__(s,pos={},x_={},ring_={},name=None,blank=(2,1),note={},cy=470,zoom=(1.,1.03),t0=0): s.__dict__.update({a:b for a,b in locals().items() if a!='s'}); s.T=Tab(0); s.light=1
    P={7:(0,0),6:(0,1),5:(0,2),4:(0,3),3:(1,0),2:(1,1),1:(1,2)}; Z=.585
    def xy(s,k): r,c=s.P[k]; n=4 if r==0 else 3; return W/2+(c-(n-1)/2)*PIT*s.Z,s.cy+(r-.5)*(SHH*s.Z+78)
    def __call__(s,F,t,u,d):
        z=s.Z; s.T(F,t,u,d)
        for r,K in ((0,(7,6,5,4)),(1,(3,2,1))):
            B=memo(('s7',r),lambda:(lambda a:cv2.resize(a,None,fx=z,fy=z,interpolation=cv2.INTER_AREA))(filmbase(PIT*len(K)+GAP,[str(k) for k in K]))); y=s.xy(K[0])[1]; shw=memo(('s7s',r),lambda:np.dstack([np.zeros((B.shape[0]+80,B.shape[1]+80,3),np.uint8),(cv2.GaussianBlur(np.pad(np.ones(B.shape[:2]),40),(0,0),12)*105).astype(np.uint8)])); blit(F,shw,W/2,y+10); blit(F,B,W/2,y)
            for k in K:
                X=s.xy(k)[0]; tp=s.pos.get(k); dev=tp is not None and t>=tp; w,h=int(FW*z),int(FH*z); a=memo(('s7f',k,dev,k in s.blank),lambda:cv2.resize(BLANK if k in s.blank and not dev else frimg(k,not dev),(w,h),interpolation=cv2.INTER_AREA))
                if k in s.x_ and t>s.x_[k]+.2: a=cv2.convertScaleAbs(a,alpha=.62)
                if tp is not None and 0<=t-tp<.2: q=(1-(t-tp)/.2)**2; a=cv2.addWeighted(a,1-.85*q,np.full_like(a,255),.85*q,0)
                x,y_=int(X-w/2),int(y-h/2); F[y_:y_+h,x:x+w]=a
        for k in ORD:
            X,y=s.xy(k)
            if k in s.x_ and t>=s.x_[k]: xx(X,y,FH*.40*z,s.x_[k],th=11)(F,t)
            if k in s.ring_ and t>=s.ring_[k]: wax(F,part_(_ell(X,y,FW*.57*z,FH*.68*z),eio((t-s.ring_[k])/.5)),11)
            if k in s.note: tx,tn=s.note[k]; pen(tx,70,X,y+SHH*z/2+30,tn,ax=.5)(F,t)
            if s.name and k in s.name: lab(NM[k],X,y-SHH*z/2-19,s.name[k],s=27,col=INK2,ax=.5)(F,t)
