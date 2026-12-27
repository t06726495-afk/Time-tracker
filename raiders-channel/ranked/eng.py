# eng.py: small motion-graphics engine for the white/red/black "ranked" format. 1920x1080, 60 fps.
import numpy as np, cv2, json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1920,1080,60; D=os.path.dirname(os.path.abspath(__file__))+'/'
BLK=(17,17,17); RED=(227,11,18); BG=(251,251,251); WHT=(255,255,255)
_f={}
def font(s,w='900'):
    k=(w,int(s))
    if k not in _f: _f[k]=ImageFont.truetype(f'{D}font/M{w}.ttf',int(s))
    return _f[k]
ease=lambda x:1-(1-min(max(x,0),1))**3
def back(x):
    x=min(max(x,0),1); c=1.4; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def pm(im):            # PIL RGBA -> premultiplied float32
    a=np.asarray(im.convert('RGBA'),np.float32); a=a.copy(); a[...,:3]*=a[...,3:]/255; return a
def blit(F,S,cx,cy,sc=1,rot=0,op=1,blur=0):   # centre-anchored affine draw of premultiplied sprite
    if op<=.004 or sc<=0: return
    h,w=S.shape[:2]; r=math.radians(rot); c,s=math.cos(r)*sc,math.sin(r)*sc
    ex=(abs(c)*w+abs(s)*h)/2+2; ey=(abs(s)*w+abs(c)*h)/2+2+blur
    x0,x1=max(0,int(cx-ex)),min(W,int(cx+ex)+1); y0,y1=max(0,int(cy-ey)),min(H,int(cy+ey)+1)
    if x1<=x0 or y1<=y0: return
    M=np.float32([[c,-s,cx-x0-c*w/2+s*h/2],[s,c,cy-y0-s*w/2-c*h/2]])
    o=cv2.warpAffine(S,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if sc<.6 else cv2.INTER_LINEAR,borderValue=0)
    if blur>=3: o=cv2.blur(o,(1,int(blur)|1))
    if op<1: o=o*op
    R=F[y0:y1,x0:x1]; R*=(1-o[...,3:]/255); R+=o[...,:3]
IM={}
def src(name):
    if name not in IM:
        if name in PH:
            f,box=PH[name]; im=Image.open(f).convert('RGB'); im=im.crop(box) if box else im
        else: im=Image.open(f'{D}cut/{name}.png').convert('RGBA')
        IM[name]=im
    return IM[name]
SP={}
def cached(k,fn):
    if k not in SP: SP[k]=fn()
    return SP[k]
def card(name,w,cap=None,red=False,gray=False,b=7):   # photo card: white edge, rounded corners, soft shadow, caption pill
    def mk():
        im=src(name).convert('RGB'); h=round(w*im.height/im.width); im=im.resize((w,h),Image.LANCZOS)
        if im.width>src(name).width*1.15: im=im.filter(ImageFilter.UnsharpMask(1.6,70,2))
        if gray: im=im.convert('L').convert('RGB')
        P=46; C=Image.new('RGBA',(w+2*b+2*P,h+2*b+2*P+40),(0,0,0,0)); sh=Image.new('L',C.size,0); ImageDraw.Draw(sh).rounded_rectangle((P,P+10,P+w+2*b,P+h+2*b+10),16,fill=92)
        sh=sh.filter(ImageFilter.GaussianBlur(17)); C.putalpha(sh); m=Image.new('L',C.size,0); ImageDraw.Draw(m).rounded_rectangle((P,P,P+w+2*b,P+h+2*b),15,fill=255); C.paste(Image.new('RGBA',C.size,WHT+(255,)),(0,0),m)
        m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),20,fill=255); C.paste(im,(P+b,P+b),m.resize((w,h),Image.LANCZOS))
        if cap:
            p=pill(cap,red,max(27,round(w*.047))); C.alpha_composite(p,((C.width-p.width)//2,P+h+b*2-p.height//2-4))
        return pm(C)
    return cached(('card',name,w,cap,red,gray),mk)
def pill(t,red,s,pad=.62):
    f=font(s,'800'); x0,y0,x1,y1=f.getbbox(t); w=int(x1-x0+2*pad*s); h=int(s*1.55); im=Image.new('RGBA',(w*2,h*2),(0,0,0,0)); ImageDraw.Draw(im).rounded_rectangle((0,0,w*2-1,h*2-1),int(s*.42),fill=(RED if red else BLK)+(255,)); im=im.resize((w,h),Image.LANCZOS)
    ImageDraw.Draw(im).text((w/2,h/2),t,font=f,fill=WHT,anchor='mm'); return im
def cutout(name,h,gray=False,flip=False):
    def mk():
        im=src(name); w=round(h*im.width/im.height); im=im.resize((w,h),Image.LANCZOS)
        if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
        if gray: a=im.getchannel('A'); im=im.convert('L').convert('RGBA'); im.putalpha(a)
        P=24; C=Image.new('RGBA',(w+2*P,h+2*P),(0,0,0,0)); sh=Image.new('L',C.size,0); sh.paste(im.getchannel('A').point(lambda v:v*.28),(P+4,P+4)); sh=sh.filter(ImageFilter.GaussianBlur(11)); C.putalpha(sh); C.alpha_composite(im,(P,P)); return pm(C)
    return cached(('cut',name,h,gray,flip),mk)
def word(t,s,col,w='900'):
    def mk():
        f=font(s,w); x0,y0,x1,y1=f.getbbox(t,anchor='ls'); P=6; im=Image.new('RGBA',(int(x1-min(x0,0))+2*P,int(s*1.02)+2*P),(0,0,0,0)); ImageDraw.Draw(im).text((P,P+s*.80),t,font=f,fill=col+(255,),anchor='ls'); return pm(im)
    return cached(('w',t,s,col,w),mk)
def adv(t,s,w='900'): return font(s,w).getlength(t)
# ---- elements: each is f(F,t,op,dy) with its own start time ----
class Text:   # lines of [(word,time,red)], each word slides up from behind its own baseline, in sync with the voice
    def __init__(s,lines,cx,cy,size,lh=1.12,align='c',maxw=None,sizes=None):
        s.items=[]; sz=sizes or [size]*len(lines)
        if maxw:
            sz=[min(z,z*maxw/max(1,s.width(l,z))) for l,z in zip(lines,sz)]
        hs=[z*lh for z in sz]; y=cy-sum(hs)/2
        for l,z,h in zip(lines,sz,hs):
            z=int(z); w=s.width(l,z); x=cx-w/2 if align=='c' else cx if align=='l' else cx-w; base=y+h/2+z*.36
            for t,tm,red in l: s.items.append((t,tm,red,z,x,base)); x+=adv(t+' ',z)
            y+=h
    @staticmethod
    def width(l,z): return adv(' '.join(w[0] for w in l),z)
    def draw(s,F,t,op,dy):
        for w,tm,red,z,x,base in s.items:
            u=(t-tm+.05)/.20
            if u<=0: continue
            S=word(w,z,RED if red else BLK); e=ease(u); off=(1-e)*z*.95; h,wd=S.shape[:2]; vis=int(h-off)
            if vis<=2: continue
            P=6; X=x-P+wd/2; top=base-P-z*.80+dy
            blit(F,S[:vis],X,top+off+vis/2,op=op)
class Pic:
    def __init__(s,sp,cx,cy,rot,t0,frm=(0,140),drift=(0,-10),zoom=.035,dur=3.0): s.__dict__.update(locals())
    def draw(s,F,t,op,dy):
        u=(t-s.t0)/.34
        if u<=0: return
        e=ease(u); g=min((t-s.t0)/s.dur,1.6); v=(1-e)
        blit(F,s.sp,s.cx+s.frm[0]*v+s.drift[0]*g,s.cy+s.frm[1]*v+s.drift[1]*g+dy,(1+s.zoom*g)*(.94+.06*e),s.rot*(.3+.7*e)+v*s.rot*2,op*min(1,u*2.2),blur=abs(s.frm[1])*v*.16)
class Pop:    # overshoot pop: chips, big numbers
    def __init__(s,sp,cx,cy,t0,rot=0): s.__dict__.update(locals())
    def draw(s,F,t,op,dy):
        u=(t-s.t0)/.26
        if u>0: blit(F,s.sp,s.cx,s.cy+dy,.55+.45*back(u),s.rot,op*min(1,u*3))
def chip(t,s=58): return cached(('chip',t,s),lambda:pm(pill(t,True,s,.72)))
def bchip(t,s=58): return cached(('bchip',t,s),lambda:pm(pill(t,False,s,.6)))
class Mark:   # hand-drawn red ellipse / arrow that draws itself. pts in screen px
    def __init__(s,kind,a,t0,dur=.35,col=RED,th=8): s.__dict__.update(locals())
    def draw(s,F,t,op,dy):
        u=ease((t-s.t0)/s.dur)
        if t<=s.t0: return
        L=np.zeros((H,W),np.uint8)
        if s.kind=='o':
            cx,cy,rx,ry,r=s.a; n=80; q=np.linspace(-2.2,-2.2+2*math.pi*1.06*u,max(3,int(n*u)+2)); k=1+.035*np.sin(q*1.5+1); X=rx*k*np.cos(q); Y=ry*k*np.sin(q); c,d=math.cos(math.radians(r)),math.sin(math.radians(r)); P=np.stack([cx+c*X-d*Y,cy+d*X+c*Y+dy],1)
            cv2.polylines(L,[np.int32(P*16)],False,255,s.th,cv2.LINE_AA,4)
        else:
            x0,y0,x1,y1=s.a[:4]; bend=s.a[4] if len(s.a)>4 else 0; q=np.linspace(0,u,40); nx,ny=-(y1-y0),(x1-x0); P=np.stack([x0+(x1-x0)*q+nx*bend*4*q*(1-q),y0+(y1-y0)*q+ny*bend*4*q*(1-q)+dy],1)
            cv2.polylines(L,[np.int32(P*16)],False,255,s.th,cv2.LINE_AA,4)
            for e,b in ((P[-1],P[-6]),)+(((P[0],P[5]),) if s.kind=='<>' else ()):
                an=math.atan2(e[1]-b[1],e[0]-b[0])
                if s.kind!='-' and u>.25:
                    for k in (-.5,.5): cv2.line(L,(int(e[0]*16),int(e[1]*16)),(int((e[0]-34*math.cos(an+k))*16),int((e[1]-34*math.sin(an+k))*16)),255,s.th,cv2.LINE_AA,4)
        ys,xs=np.where(L.any(1))[0],np.where(L.any(0))[0]
        if len(ys)==0: return
        y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1; A=(L[y0:y1,x0:x1,None]/255.*op).astype(np.float32); F[y0:y1,x0:x1]=F[y0:y1,x0:x1]*(1-A)+np.float32(s.col)*A
class Fn:
    def __init__(s,f): s.f=f
    def draw(s,F,t,op,dy): s.f(F,t,op,dy)
PH={}
def frame(SC,t):
    F=np.empty((H,W,3),np.float32); F[:]=BG
    i=max(k for k,s in enumerate(SC) if s[0]<=t or k==0)
    OUT=.13
    if i>0 and t-SC[i][0]<OUT:          # outgoing scene lifts and fades
        u=(t-SC[i][0])/OUT
        for e in SC[i-1][1]: e.draw(F,t,1-u,-70*u*u)
    for e in SC[i][1]: e.draw(F,t,1,0)
    return F.clip(0,255).astype(np.uint8)
