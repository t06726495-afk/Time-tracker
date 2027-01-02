# K.py: tools for version 3 covers. one sharp press photo, its own background darkened, big words inside the picture
import cv2,numpy as np,os,sys
from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080; R=os.environ.get('WORK','.').rstrip('/')+'/'; D=R+'lvl/v3/'; cv2.setNumThreads(2)
F32=np.float32; yy,xx=np.mgrid[0:H,0:W].astype(F32)
FN={'ser':'thumb/fonts/SrcB.ttf','play':'thumb/fonts/PlayB.ttf','anton':'thumb/fonts/Anton.ttf','gl':'thumb/fonts/Gloock.ttf'}; I='/usr/share/fonts/opentype/inter/'
def font(f,s): return ImageFont.truetype(I+{'ib':'InterDisplay-Bold.otf','ix':'InterDisplay-ExtraBold.otf','ik':'InterDisplay-Black.otf'}[f] if f in('ib','ix','ik') else R+FN[f],int(s))
def g(a): return cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(F32)[...,None]
def blur(a,r): return cv2.GaussianBlur(a,(0,0),r)
def sat(a,k): l=g(a); return l+(a-l)*k
def con(a,k,p=110): return (a-p)*k+p
def over(F,a,m): m=m[...,None] if m.ndim==2 else m; return F*(1-m)+a*m
def rgb(*c): return np.array(c[::-1],F32)
def load(f,mk): a=cv2.imread(R+'lvl/'+f).astype(F32); m=cv2.imread(D+mk,0).astype(F32)/255; return a,m
def put(a,s,x,y,mask=False,rep=cv2.BORDER_CONSTANT): M=F32([[s,0,x],[0,s,y]]); return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC if mask else cv2.INTER_LANCZOS4,borderMode=rep)
def sharp(a,k=.5,r=2.): a=a.clip(0,255); return a+(a-blur(a,r))*k
def tight(m,lo=.25,hi=.85): return np.clip((m-lo)/(hi-lo),0,1)
def decon(a,m,r=7):   # colors at the edge come from the person, not from the old background
    w=np.clip((m-.93)/.07,0,1)[...,None]; f=blur(a*w,r)/(blur(w,r)[...,None]+1e-3); e=np.clip((m-.02)/.9,0,1)[...,None]; return a*e+f*(1-e)
def word(t,f,s,x,base,ax=0,tr=0):
    ft=font(f,s); w=sum(ft.getlength(c) for c in t)+tr*(len(t)-1) if tr else ft.getlength(t); im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); X=x-w*ax
    if tr:
        for c in t: d.text((X,base),c,font=ft,fill=255,anchor='ls'); X+=ft.getlength(c)+tr
    else: d.text((X,base),t,font=ft,fill=255,anchor='ls')
    return np.asarray(im).astype(F32)/255
def wid(t,f,s,tr=0): ft=font(f,s); return sum(ft.getlength(c) for c in t)+tr*(len(t)-1) if tr else ft.getlength(t)
def fit(t,f,w,tr=0): return w/wid(t,f,1000,tr*0)*1000
def ratio(F,a,c):   # how well the words stand out (web rule: 4.5 is good, 3 is the least for big letters)
    lin=lambda v: np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4); L=lambda q: (lin(np.asarray(q,F32)/255)*np.array((.2126,.7152,.0722))).sum(-1); ys,xs=np.where(cv2.dilate((a>.5).astype(np.uint8),np.ones((25,25),np.uint8))>0)
    b=L(blur(F,2)[ys,xs][:,::-1].clip(0,255)); t=float(L(c)); q=(t+.05)/(b+.05); print(f'   words vs background: usual {np.median(q):.1f}, weakest spots {np.percentile(q,5):.1f}')
def ink(F,a,top,bot,y0,y1,sh=.5,r=18,dy=10):   # words with a light top-to-bottom fade and one soft shadow
    s=blur(np.roll(a,dy,0),r)[...,None]; F=F*(1-np.clip(s*sh*1.4,0,.85))
    if os.environ.get('CHK'): ratio(F,a,bot)
    k=np.clip((yy-y0)/(y1-y0),0,1)[...,None]; return over(F,rgb(*top)*(1-k)+rgb(*bot)*k,a)
def vig(F,k,cx,cy,rx,ry): return F*(1-k*np.clip(((xx-cx)/rx)**2+((yy-cy)/ry)**2,0,1))[...,None]
def glow(cx,cy,rx,ry): return np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2))[...,None]
def grain(F,k=4,seed=3): r=np.random.default_rng(seed).normal(0,1,(H,W)).astype(F32); return F+blur(r,.8)[...,None]*k*1.6
def fill(a,hole,it=(3,6,12,24,48)):   # fills a hole from its edges, small steps first
    a=a.copy(); k=(1-hole).astype(F32); o=a*k[...,None]; w=k.copy(); out=o.copy(); done=k.copy()
    for r in it: n=blur(o,r); d=blur(k,r); v=n/(d[...,None]+1e-4); take=((done<.5)&(d>.02)); out[take]=v[take]; done[take]=1
    return out
def save(F,n,q=94):
    a=F.clip(0,255).astype(np.uint8); cv2.imwrite(D+n+'.png',a); b=cv2.resize(a,(960,540),interpolation=cv2.INTER_AREA); cv2.imwrite(D+n+'_v.jpg',b,[1,92]); print(n)
def wall(c0,c1,cx,cy,rx,ry,seed=5,k=1.):   # a plain dark wall with one soft light on it and a little texture
    r=np.random.default_rng(seed); t=sum(cv2.resize(r.normal(0,1,(H//s+2,W//s+2)).astype(F32),(W,H),interpolation=cv2.INTER_CUBIC)*v for s,v in((2,1.2),(7,1.6),(40,2.2),(150,3.)))
    l=glow(cx,cy,rx,ry); return (rgb(*c0)*(1-l)+rgb(*c1)*l)+t[...,None]*k*(.35+.65*l)
def box(h,w,x0,y0,x1,y1,f=8): z=np.zeros((h,w),F32); z[max(y0,0):y1,max(x0,0):x1]=1; return blur(z,f)
def calm(a,m,z,cap0,cap1,d=16):   # sunlit specks along an edge get pulled down to the tone just inside it
    D=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); c=cap0+(cap1-cap0)*np.clip(D/d,0,1); l=g(a)[...,0]; k=np.minimum(1,c/np.maximum(l,1)); k=np.where(D<d*1.6,k,1); k=1-(1-k)*z; return a*blur(k.astype(F32),.7)[...,None]
def scarlet(a,z,turn=6,v=.94):   # pink-looking reds (too much sun) back to the real team red
    h=cv2.cvtColor((a.clip(0,255)/255).astype(F32),cv2.COLOR_BGR2HSV); w=np.clip((h[...,1]-.42)/.2,0,1)*((h[...,0]>318)|(h[...,0]<4))*z; w=blur(w.astype(F32),1.2); H2=(h[...,0]+np.where(h[...,0]>180,turn,0)); H2=np.where(H2>=360,H2-360,H2); q=cv2.cvtColor(np.dstack([H2,np.clip(h[...,1]*1.06,0,1),h[...,2]*v]).astype(F32),cv2.COLOR_HSV2BGR)*255; return a*(1-w[...,None])+q*w[...,None]
def one(m,th=.5,grow=9):   # keep only the main person, drop bits of other people
    b=(m>th).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(b); k=(l==1+np.argmax(s[1:,4])).astype(np.uint8); return m*blur(cv2.dilate(k,np.ones((grow,grow),np.uint8)).astype(F32),1.2)
def despeck(a,m,z,d=16,k=5):   # dotted noise in hair and beard right at the edge: a median there, the rest of the photo is untouched
    D=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); w=blur(((D<d)&(m>.02)).astype(F32)*z,1.5)[...,None]; q=cv2.medianBlur(cv2.medianBlur(a.clip(0,255).astype(np.uint8),k),k).astype(F32); return a*(1-w)+q*w
def solid(m,d0=7,d1=13,holes=0):   # the inside of a person is never see-through (the model sometimes leaves a jersey half clear); real gaps stay open. holes = also close gaps smaller than this many pixels
    b=cv2.morphologyEx((m>.3).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    if holes:
        n,l,t,_=cv2.connectedComponentsWithStats(1-b); H_,W_=b.shape
        for i in range(1,n):
            if t[i,4]<holes and t[i,0]>0 and t[i,1]>0 and t[i,0]+t[i,2]<W_: b[l==i]=1   # not touching the sides or the top, so it is inside the person
    d=cv2.distanceTransform(b,cv2.DIST_L2,5); return np.maximum(m,np.clip((d-d0)/(d1-d0),0,1))
