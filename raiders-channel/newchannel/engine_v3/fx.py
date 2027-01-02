# fx.py: impact effects (shared)
from G0 import *
def slam(t,s,cx,cy,t0,col=WHT,t1=1e9,rot=0,mw=None,glow=None,k0=1.5,tr=0,drift=.02):   # word flies in from the camera and stops dead
    s=fit(t,s,mw,'An',tr) if mw else s; Q=T(t,s,col,'An',tr,glow=glow,sh=.85)
    def f(F,t_):
        u=t_-t0
        if u<0 or t_>=t1: return
        e=ease(u/.13); blit(F,Q,cx,cy,1+k0*(1-e)+drift*u,rot,clamp(u/.05+.25)*clamp((t1-t_)/.06))
    return f
def shake(ts,a=22,z=1.03):   # the whole picture jolts
    def f(F,t):
        u=min([t-q for q in ts if t>=q] or [9])
        if u<.42: q=a*math.exp(-u*11); zz=1+(z-1)*math.exp(-u*7); M=np.float32([[zz,0,W/2*(1-zz)+q*math.sin(u*95)],[0,zz,H/2*(1-zz)+q*math.cos(u*83)]]); F[:]=cv2.warpAffine(F,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    return f
def split(ts,a=16,dur=.16):   # red and blue pull apart for a moment
    def f(F,t):
        u=min([t-q for q in ts if t>=q] or [9])
        if u<dur: d=int(a*(1-u/dur)); d and (F.__setitem__((slice(None),slice(d,None),2),F[:,:-d,2].copy()),F.__setitem__((slice(None),slice(None,-d),0),F[:,d:,0].copy()))
    return f
def rays(t0,dur=.55,c=(255,246,226),cx=960,cy=480,n=90,seed=1,op=.8):   # speed lines shooting out from the middle
    r=np.random.default_rng(seed); A=r.random(n)*2*np.pi; R0=430+r.random(n)*380; Wd=.004+r.random(n)*.012; L_=500+r.random(n)*900
    def f(F,t):
        u=t-t0
        if not 0<=u<dur: return
        e=ease(u/dur); G=np.zeros((H//2,W//2,3),np.uint8)
        for a,r0,w_,l in zip(A,R0,Wd,L_):
            q=r0+700*e; P=[(cx+math.cos(a+s)*rr,cy+math.sin(a+s)*rr) for s,rr in ((0,q),(w_,q+l),(-w_,q+l))]; cv2.fillPoly(G,[np.int32(np.array(P)/2)],bgr(c),cv2.LINE_AA)
        cv2.add(F,cv2.convertScaleAbs(cv2.resize(G,(W,H)),alpha=op*(1-u/dur)**1.3),F)
    return f
def fl(ts,k=.8,d=.13,c=WHT):
    def f(F,t):
        u=min([t-q for q in ts if t>=q] or [9])
        if u<d: flash(F,k*(1-u/d)**1.6,c)
    return f
def zcut(ts,d=.12,k=.30):   # every hard cut lands with a quick push-in
    def f(F,t):
        u=min([t-q for q in ts if t>=q] or [9])
        if u<d: z=1+k*(1-u/d)**2; s=cv2.resize(F,(W//2,H//2),interpolation=cv2.INTER_AREA); A=np.zeros((H//2,W//2,3),np.uint16); 
        else: return
        for i in range(5): zz=z*(1+.07*(z-1)/k*i); A+=cv2.warpAffine(s,np.float32([[zz,0,W/4*(1-zz)],[0,zz,H/4*(1-zz)]]),(W//2,H//2),borderMode=cv2.BORDER_REFLECT_101)
        F[:]=cv2.resize((A//5).astype(np.uint8),(W,H))
    return f
def mag(z,cx,cy): return lambda F,t:F.__setitem__(slice(None),cv2.warpAffine(F,np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101))
def push(t0,z0,z1,d,cx,cy): return lambda F,t:mag(z0+(z1-z0)*eio((t-t0)/d),cx,cy)(F,t)
# NEWLOOK
import look as _lk; _lk.fx_(globals()); stamp,stampspr=_lk.stamp,_lk.stampspr
