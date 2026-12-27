# builds the widescreen veng.py from the vertical one
s=open('../v2/veng.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
r("# veng.py: vertical 1080x1920 60fps engine.","# veng.py: widescreen 1920x1080 60fps engine.")
r("W,H,FPS=1080,1920,60","W,H,FPS=1920,1080,60")
r("def font(s,w):","def evict(tag,n):   # keep memory flat over 8 minutes\n    K=[k for k in _c if k[0]==tag]\n    for k in K[:-n]: del _c[k]\ndef font(s,w):")
r("(yy-h*.38)/h)*1.15","(yy-h*.42)/h)*1.0"); r("yy-h*.36)/(h*.34)","yy-h*.42)/(h*.62)"); r("(xx-w*.62)/(w*.62)","(xx-w*.60)/(w*.50)")
r("a=cv2.imread(f'{D}pp/{n}{kind}'+('.png' if kind=='_m' else '.jpg'),0 if kind=='_m' else 1)","e='.png' if kind=='_m' else '.jpg'; p=f'{D}pp/{n}{kind}{e}'; p=p if os.path.exists(p) else f'{D}../v2/pp/{n}{kind}{e}'; a=trim(n,cv2.imread(p,0 if kind=='_m' else 1))")
r("class Photo:",'''TRIM=dict(gdak=(0,.115,1,1),Wjcatch=(0,0,.885,1),Wfan=(0,.055,1,1),Wmsb=(0,0,.955,1),ksnap=(0,.07,1,1),kpile=(0,.07,1,1),kend=(0,.035,1,1),Weover=(0,.025,1,1),vrec3=(0,.035,1,1),cam=(0,0,.94,1),Wscatch=(0,0,.955,1),Wsair=(0,0,.96,1),Wsspin=(0,0,.985,1),Whaway=(0,0,.98,1),Whcov=(0,0,.98,1),dkint=(0,.045,1,1),dk14=(0,.03,1,1),Wrdrop=(0,0,.985,1),Wstiff=(0,.012,1,1),Wbjoke=(0,.012,.985,1),tbband=(0,.025,1,1),tb40=(0,0,.985,1),pkste=(0,.01,1,1),Wjthrow=(0,.012,1,1))   # crop the frame edge: half-cut graphics, border lines\ndef trim(n,a):\n    if a is None or n not in TRIM: return a\n    h,w=a.shape[:2]; x0,y0,x1,y1=TRIM[n]; return a[int(y0*h):int(y1*h),int(x0*w):int(x1*w)].copy()\nclass Photo:''')
r("    return memo(('i',n,kind),mk)\n","    v=memo(('i',n,kind),mk); evict('i',14); return v\n")
a=s.index("class Photo:"); b=s.index("def cutspr(")
s=s[:a]+'''class Photo:   # at: F fills the frame, R / L keep the player on that side with room for text on the other; scrim darkens a side of a full photo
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
'''+s[b:]
r("    cx=528 if cx in (510,520) else cx\n","")
open('veng.py','w').write(s)
