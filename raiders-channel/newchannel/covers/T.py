# T.py: small toolkit for photo-first covers, drawn at 1920x1080 and saved at 1280x720 by phone.py
import cv2,numpy as np,os,sys
from PIL import Image,ImageDraw,ImageFont
R=os.environ.get('WORK','.').rstrip('/')+'/'; W,H=1920,1080;   # WORK = the folder that holds lost/, two/ and thumb/
cv2.setNumThreads(2)
FN={'B':'SrcB','BI':'SrcBI','S':'PlayB','SI':'PlayBI','G':'Gloock','C':'CasB','A':'Anton','AB':'Archivo','Src':'SrcB'}
def font(f,s):
    p='/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'%{'IB':'Bold','IK':'Black','IX':'ExtraBold'}[f] if f in('IB','IK','IX') else f'{R}thumb/fonts/{FN[f]}.ttf'
    return ImageFont.truetype(p,int(s))
def photo(d,n): a=cv2.imread(f'{R}{d}/ed/pp/{n}.jpg').astype(np.float32); m=cv2.imread(f'{R}{d}/ed/pp/{n}_m.png',0).astype(np.float32)/255; return a,m
def crop(a,x0,y0,s,w=W,h=H):   # source point (x0,y0) goes to the top left, scaled by s
    M=np.float32([[s,0,-x0*s],[0,s,-y0*s]]); return cv2.warpAffine(a,M,(w,h),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE if a.ndim==3 else cv2.BORDER_CONSTANT)
def sat(a,k): g=cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)[...,None]; return g+(a-g)*k
def con(a,k,p=118): return (a-p)*k+p
def gam(a,g): return 255*(a.clip(0,255)/255)**g
def tint(a,bgr,k): return a*(1-k)+a*(np.array(bgr,np.float32)/255)*k*1.6
def sharp(a,k=.6,r=2.2): a=a.clip(0,255); return a+(a-cv2.GaussianBlur(a,(0,0),r))*k
def over(F,a,m): m=m[...,None] if m.ndim==2 else m; return F*(1-m)+a*m
def blur(a,r): return cv2.GaussianBlur(a,(0,0),r)
def grid(): return np.mgrid[0:H,0:W].astype(np.float32)
def glow(F,bgr,cx,cy,rx,ry,k): yy,xx=grid(); g=np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2))[...,None]; return F+np.array(bgr,np.float32)*g*k
def vig(F,k=.5,cx=W/2,cy=H/2,rx=W*.66,ry=H*.72): yy,xx=grid(); v=1-k*np.clip(((xx-cx)/rx)**2+((yy-cy)/ry)**2,0,1); return F*v[...,None]
def grain(F,k=5,seed=3): r=np.random.default_rng(seed).normal(0,1,(H//2,W//2)).astype(np.float32); r=cv2.resize(r,(W,H),interpolation=cv2.INTER_LINEAR); return F+r[...,None]*k
def txt(t,f,s,tr=0):   # alpha mask of one line, tight box
    ft=font(f,s); w=int(sum(ft.getlength(c) for c in t)+tr*len(t))+int(s); im=Image.new('L',(w+int(s),int(s*1.9)),0); d=ImageDraw.Draw(im); x=int(s*.4)
    if tr:
        for c in t: d.text((x,int(s*.3)),c,font=ft,fill=255); x+=ft.getlength(c)+tr
    else: d.text((x,int(s*.3)),t,font=ft,fill=255)
    a=np.asarray(im); ys,xs=np.where(a>8); return a[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.float32)/255
def base_y(t,f,s): ft=font(f,s); return ft.getmetrics()[0]
def line(t,f,s,base,x,ax=0,tr=0):   # full-canvas alpha with the baseline at `base`; x is the left edge (ax 0), middle (.5) or right (1)
    ft=font(f,s); w=ft.getlength(t,features=['lnum']) if not tr else sum(ft.getlength(c) for c in t)+tr*(len(t)-1); im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); X=x-w*ax
    if tr:
        for c in t: d.text((X,base),c,font=ft,fill=255,anchor='ls'); X+=ft.getlength(c)+tr
    else: d.text((X,base),t,font=ft,fill=255,anchor='ls',features=['lnum'])
    return np.asarray(im).astype(np.float32)/255
def put(F,a,rgb,sh=.55,r=16,dy=8):   # text with one soft shadow, no outline
    if sh: s=blur(np.roll(a,dy,0),r)[...,None]; F=F*(1-np.clip(s*sh*1.5,0,sh+.25))
    return over(F,np.zeros_like(F)+np.array(rgb[::-1],np.float32),a)
def wid(t,f,s): return font(f,s).getlength(t,features=['lnum'])
def fits(t,f,w): return w/wid(t,f,1000)*1000   # size that makes the line w wide
def paper(seed=4,c=(236,232,224)):
    r=np.random.default_rng(seed); F=np.zeros((H,W,3),np.float32)+np.array(c[::-1],np.float32); n=sum(cv2.resize(r.normal(0,1,(H//k+1,W//k+1)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*a for k,a in((1,2.4),(3,2.),(40,2.6),(160,3.4))); return F+n[...,None]
def torn(x0,x1,seed=7,amp=16,thick=26):   # returns (right side mask, paper edge mask): a torn strip running top to bottom
    r=np.random.default_rng(seed); y=np.arange(H); q=lambda k,a: np.interp(y,np.arange(0,H+k,k),r.normal(0,a,H//k+2)[:len(np.arange(0,H+k,k))]); b=x0+(x1-x0)*y/H
    L=b+q(90,amp)+q(24,amp*.45)+q(6,amp*.18)+q(2,1.); Q=L+thick+q(50,thick*.34)+q(12,thick*.24)+q(3,2.); xx=np.arange(W)[None]; rt=np.clip(xx-L[:,None],0,1); ed=rt*np.clip(Q[:,None]-xx,0,1); return rt.astype(np.float32),ed.astype(np.float32)
def save(F,n,q=93):
    a=F.clip(0,255).astype(np.uint8); cv2.imwrite(f'{R}thumb/out/{n}.jpg',a,[1,q]); cv2.imwrite(f'{R}thumb/out/{n}_s.png',cv2.resize(a,(336,189),interpolation=cv2.INTER_AREA)); print(n,os.path.getsize(f'{R}thumb/out/{n}.jpg')//1024,'KB')
os.makedirs(R+'thumb/out',exist_ok=True)
import importlib.util
def _load(p,n): s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def raw(d,n,tw,mix=.25,k=.7):   # the original photo enlarged the plain way, with only a little of the AI-sharpened copy mixed in, so faces stay natural
    if d=='lost': p,b=_load(R+'lost/ed/photos.py','ml').path(n)
    else:
        M=_load(R+'two/ed/photos.py','mt'); q,i,b=(M.PO if n in M.PO else M.PN)[n]; f=M.I[q]['f'] if isinstance(M.I[q],dict) and 'f' in M.I[q] else M.I[q]; p=M.B+f[i]
    a=cv2.imread(p); k=a.shape[1]/1280; b=[int(v*k) for v in b]; a=a[b[1]:b[3],b[0]:b[2]]; th=round(tw*a.shape[0]/a.shape[1]); l=cv2.resize(a,(tw,th),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); l=sharp(l,k,2.6) if k else l
    s,m=photo(d,n); s=cv2.resize(s,(tw,th),interpolation=cv2.INTER_AREA); m=cv2.resize(m,(tw,th),interpolation=cv2.INTER_LINEAR); return s*mix+l*(1-mix),m
def cutimg(n): z=np.load(f'{R}thumb/cut_{n}.npz'); return z['arr_0'].astype(np.float32),z['arr_1'].astype(np.float32)/255
def place(a,m,cx,top,s):   # scaled cutout; cx,top = where the source point (middle of the top edge) lands. returns full-canvas picture and mask
    h,w=a.shape[:2]; M=np.float32([[s,0,cx-w*s/2],[0,s,top]]); fl=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR
    if s<.7: a=cv2.GaussianBlur(a,(0,0),.35/s); m=cv2.GaussianBlur(m,(0,0),.35/s)
    return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def bw(a,lo=18,hi=236,g=1.,c=1.1): x=cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32); x=((x-lo)/(hi-lo)).clip(0,1)**g; x=.5+(x-.5)*c; return np.repeat((x.clip(0,1)*255)[...,None],3,2)
def levels(a,m,p0=2,p1=98):   # stretch the person's own tones to full black and white
    x=cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)[m>.9]; return float(np.percentile(x,p0)),float(np.percentile(x,p1))
def rimedge(m,k=5): return np.clip(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,2*k+1)))-m,0,1)
def solid(m,k=41,th=.5):   # fill gaps inside a person's outline (white stripes the cutout model dropped)
    b=(m>th).astype(np.uint8); c=cv2.morphologyEx(cv2.copyMakeBorder(b,k,k,k,k,cv2.BORDER_CONSTANT,value=0),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))[k:-k,k:-k]; n,lb,st,_=cv2.connectedComponentsWithStats(c); c=(lb==1+np.argmax(st[1:,4])).astype(np.uint8); iv=cv2.copyMakeBorder(1-c,1,0,1,1,cv2.BORDER_CONSTANT,value=1); iv=cv2.copyMakeBorder(iv,0,1,0,0,cv2.BORDER_CONSTANT,value=0); n,l2,s2,_=cv2.connectedComponentsWithStats(iv,connectivity=4); hole=np.isin(l2,[j for j in range(1,n) if j!=l2[0,0] and s2[j,4]<.05*c.size])[1:-1,1:-1]; c=np.maximum(c,hole.astype(np.uint8)).astype(np.float32); e=cv2.erode(c,np.ones((5,5),np.uint8)); return np.maximum(m*c,blur(e,1.2))
def clahe(a,c=2.,g=6): x=a[...,0].clip(0,255).astype(np.uint8); return np.repeat(cv2.createCLAHE(c,(g,g)).apply(x).astype(np.float32)[...,None],3,2)
# --- added after comparing 324 covers from 27 sports channels ---
def soft(a,knee=188,top=250): return np.where(a>knee,knee+(top-knee)*(1-np.exp(-(a-knee)/(top-knee))),a)   # bright cloth keeps its folds instead of going flat white
def behind(a,m,r): w=(1-np.clip(m*1.3,0,1))[...,None]+1e-3; return blur(a*w,r)/blur(np.repeat(w,3,2),r)   # blurred background without the person's colors bleeding into it
def dehalo(a,k=6): b=cv2.medianBlur(a.clip(0,255).astype(np.uint8),21); return np.minimum(a,cv2.dilate(b,np.ones((9,9),np.uint8)).astype(np.float32)+k)   # takes the bright outline off old TV frames
def strip(F,x0,y0,x1,y1,rgb=(196,20,30),seed=5,ang=0.,amp=9,white=15):   # a torn strip of colored paper: rough edges, a white torn core and a soft shadow. goes past the frame if x0<0 or x1>W
    r=np.random.default_rng(seed); q=lambda n,k,a: np.interp(np.arange(n),np.arange(0,n+k,k),r.normal(0,a,n//k+2)[:len(np.arange(0,n+k,k))])
    e=lambda n: q(n,130,amp)+q(n,34,amp*.55)+q(n,9,amp*.28)+q(n,3,1.); yy,xx=grid(); cx,cy=(x0+x1)/2,(y0+y1)/2; t=np.deg2rad(ang); X=(xx-cx)*np.cos(t)+(yy-cy)*np.sin(t)+cx; Y=-(xx-cx)*np.sin(t)+(yy-cy)*np.cos(t)+cy
    ix=X.clip(0,W-1).astype(int); iy=Y.clip(0,H-1).astype(int); T_,B_,L_,R_=y0+e(W),y1+e(W),x0+e(H),x1+e(H); d=np.minimum(np.minimum(Y-T_[ix],B_[ix]-Y),np.minimum(X-L_[iy],R_[iy]-X)); a=np.clip(d+.5,0,1)
    c=white*.45+q(W,60,white*.30)+q(W,14,white*.22); k=np.clip((d-c[ix].clip(2.5,None))/2.2+.5,0,1)[...,None]   # k: 1 = colored face of the paper, 0 = white torn core
    n=sum(cv2.resize(r.normal(0,1,(H//s+2,W//s+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*v for s,v in((1,2.6),(3,2.4),(26,2.6),(190,5.))); col=np.array(rgb[::-1],np.float32)+n[...,None]; col=col*(1.05-.10*((Y-y0)/max(y1-y0,1)).clip(0,1))[...,None]; wh=np.array((236,242,245),np.float32)+n[...,None]*1.6
    sh=blur(np.roll(a,(13,5),(0,1)),17)[...,None]; F=F*(1-.50*sh*(1-a[...,None])); return over(F,col*k+wh*(1-k),a)
def ring(F,cx,cy,rx,ry,rgb=(232,24,32),w=17,seed=2,turn=1.10,rot=-.5):   # a circle drawn with a marker: a little uneven, and the ends overlap
    r=np.random.default_rng(seed); n=900; t=np.linspace(0,2*np.pi*turn,n)+rot-np.pi/2; g=np.interp(np.linspace(0,1,n),np.linspace(0,1,9),r.normal(0,.018,9)); dr=1+g+np.linspace(-.035,.05,n); im=np.zeros((H*2,W*2),np.uint8)
    P=np.stack([cx+rx*dr*np.cos(t),cy+ry*dr*np.sin(t)],1); th=w*(1+.13*np.sin(np.linspace(0,7,n)))*np.clip(np.minimum(np.linspace(.55,9,n),np.linspace(7,.45,n)),0,1)
    for i in range(n-1): cv2.line(im,tuple((P[i]*2).round().astype(int).tolist()),tuple((P[i+1]*2).round().astype(int).tolist()),255,max(2,int(round(th[i]*2))),cv2.LINE_AA)
    a=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; sh=blur(np.roll(a,(5,3),(0,1)),7)[...,None]; F=F*(1-.5*sh); return over(F,np.zeros_like(F)+np.array(rgb[::-1],np.float32),a)
def ratio(F,a,rgb,name=''):   # how well the words stand out (web rule: 4.5 is good, 3 is the least for big letters). F = picture before the words go on, a = the words
    lin=lambda v: np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4); L=lambda c: (lin(np.asarray(c,np.float32)/255)*np.array((.2126,.7152,.0722))).sum(-1); ys,xs=np.where(cv2.dilate((a>.5).astype(np.uint8),np.ones((25,25),np.uint8))>0)
    b=L(blur(F,2)[ys,xs][:,::-1].clip(0,255)); t=float(L(rgb)); q=(np.maximum(t,b)+.05)/(np.minimum(t,b)+.05); print(f'   words vs background {name}: usual {np.median(q):.1f}, weakest spots {np.percentile(q,5):.1f}')
