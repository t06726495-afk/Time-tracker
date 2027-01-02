# short.py: vertical Shorts (1080x1920, 60 fps), second version. SHORT=name python3 short.py sheet OUT | at T ... | part A B OUT | info
# Look: one serif headline up top (same letters as the covers), captions below, never the same words in both places. Ends on the long video's real cover.
import sys,os,json,subprocess,bisect
from VG import *
from scipy.io import wavfile as _wf
NM=os.environ['SHORT']; WD=json.load(open(D+NM+'_w.json')); VEND=WD[-1][2]
CFG=dict(   # accent, cover, closing line, its words on screen, key for the room colour
 slide=((255,205,40),'Outsmarted_A_banned','end_slide',('1 of 9','ways they beat the rules')),
 fake=((255,205,40),'Outsmarted_A_banned','end_plain',('1 of 9','ways they beat the rules')),
 picks=((255,92,60),'Number_1_Pick_A_he_went_first','end_picks',('Not this guy.','So who? Guess in the comments')),
 trade=((255,92,60),'Number_1_Pick_A_he_went_first','end_trade',('Trap 4 of 5','There are four more')),
 prothro=((255,70,84),'Lost_Everything_A_zero_NFL_games','end_6',('Only number 6','Five more after him')),
 clarett=((255,78,66),'Lost_Everything_A_zero_NFL_games','end_3',('Only number 3','Two more after him')))[NM]
AC,COVER,ENDK,ENDT=CFG; ENDW=D+ENDK+'.wav'; _ew=_wf.read(ENDW) if os.path.exists(ENDW) else None; ENDL=len(_ew[1])/_ew[0] if _ew else 3.4
TC=len(_wf.read(D+NM+'_v.wav')[1])/48000+.06; TOT=TC+max(2.9,ENDL+.30)
nz=lambda x:x.lower().strip('.,?!"“”').replace('’',"'")
def w(p,x,n=0,j=1):
    k,i=p.rsplit('.',1); L=[q for q in WD if q[3]==k and q[4]==int(i) and nz(q[0])==x.lower()]
    if len(L)<=n: raise SystemExit(f'word not found {p} {x}: '+' '.join(q[0] for q in WD if q[3]==k and q[4]==int(i)))
    return L[n][j]
s0=lambda p:[q for q in WD if q[3]==p.rsplit('.',1)[0] and q[4]==int(p.rsplit('.',1)[1])][0][1]
SH=[]; EV=[]
def S(t,bg,els=(),tr='cut',cap=True,fx=()): SH.append(dict(t=max(0.,float(t)-.04),bg=bg,els=[e for e in els if e],tr=tr,cap=cap,fx=list(fx)))
def ev(k,t,*a): EV.append((k,float(t))+a)
def Ph(n,**a): return Photo(n,k=3,**{**dict(z=(1.03,1.13),low=.45,par=.035),**a})
lrp=lambda d,x:float(np.interp(x,list(d),list(d.values()))) if isinstance(d,dict) else d
class K:   # game clip: m = [(seconds into the shot, frame)], fx/fy = where the player is {frame: part of the width/height}; the window follows him
    def __init__(s,n,m,fx=.5,fy=.5,z=1.,gray=0,bright=1.,sat=1.06,foot=1.,top=0.): s.__dict__.update({a:b for a,b in locals().items() if a!='s'}); s.N=max(int(q[-8:-4]) for q in glob.glob(f'{D}clip/{n}/*.jpg'))+1
    def raw(s,i): v=memo(('cl',s.n,i),lambda:cv2.imread(f'{D}clip/{s.n}/{i:04d}.jpg')); evict('cl',4); return v
    def win(s,u):
        f=float(np.interp(u,[q[0] for q in s.m],[q[1] for q in s.m])); i=int(clamp(round(f),0,s.N-1)); im=s.raw(i); h,w_=im.shape[:2]; y0_,y1_=h*s.top,h*s.foot; hh=y1_-y0_; z=lrp(s.z,f); vh=hh/z; vw=vh*9/16
        if vw>w_: vw=w_; vh=vw*16/9
        x0=clamp(w_*lrp(s.fx,f)-vw/2,0,w_-vw); y0=clamp(y0_+hh*lrp(s.fy,f)-vh/2,y0_,max(y0_,y1_-vh)); return f,i,im,x0,y0,vw,vh
    def __call__(s,F,t,u,d):
        f,i,im,x0,y0,vw,vh=s.win(u); k=W/vw; im2=im
        a=f-int(f)
        o=cv2.warpAffine(im,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        o=cv2.addWeighted(o,1.28,cv2.GaussianBlur(o,(0,0),2.2),-.28,0)
        if s.gray: g=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY); o=cv2.addWeighted(cv2.merge((g,g,g)),s.gray,o,1-s.gray,0)
        F[:]=o; cv2.multiply(F,memo(('vg2',),vig),F,1/255.)
        if s.bright!=1: dim(F,s.bright)
    def pt(s,u,x,y): f,i,im,x0,y0,vw,vh=s.win(u); return (x-x0)*W/vw,(y-y0)*W/vw
def vig():
    X=np.linspace(-1,1,W)[None]; Y=np.arange(H)[:,None]/H; v=(1-.16*X**2)*(1-.34*np.clip((.26-Y)/.26,0,1)**1.3)*(1-.42*np.clip((Y-.60)/.40,0,1)); return np.repeat((v*255).astype(np.uint8)[...,None],3,2)
def ring(k,ts,P,t1,rx=120,ry=170,col=None):   # drawn circle that follows the player. P: {frame:(x,y) in clip pixels}; ts: shot start
    col=col or AC; a=P['t0']; P={q:v for q,v in P.items() if q!='t0'}; ev('ring',a)
    def f(F,t):
        if t<a or t>=t1: return
        fr=k.win(t-ts)[0]; X,Y=k.pt(t-ts,float(np.interp(fr,list(P),[v[0] for v in P.values()])),float(np.interp(fr,list(P),[v[1] for v in P.values()]))); q=ease((t-a)/.28)
        for c,th in (((0,0,0),20),(col,12)): cv2.ellipse(F,(int(X),int(Y)),(rx,ry),-6,-80,-80+362*q,bgr(c),th,cv2.LINE_AA)
    return f
HF='Se' if NM=='fake' else 'Sr'
def hl(t,s,cy,t0,t1=1e9,col=WHT,mw=940,f=HF,snd='tap',hook=False,cx=540):   # headline line: pops in, sits still
    s=fit(t,s,mw,f); Q=T(t,s,col,f,0,sh=1.0,stroke=5,sc=(10,10,14)) if sum(col)>300 else T(t,s,col,f,0,sh=0); snd and ev(snd,t0,t)
    def g(F,t_):
        u=t_-t0
        if u<0 or t_>=t1: return
        k=1 if hook else .80+.20*back(u/.20,2.2); blit(F,Q,cx,cy,k*(1+.010*min(max(u,0),4)),0,clamp(u/.05+.3)*clamp((t1-t_)/.06))
    return g
def num_(v0,v1,t0,dur,size,cy,fmt='{:,.0f}',col=None,t1=1e9): ev('count',t0,t0+dur,v1); return count(v0,v1,t0,dur,lambda v:fmt.format(v),size,col or AC,540,cy,t1,ax=.5,mw=940)
def chip(t,t0,t1=1e9,cy=1508):   # small honest label
    s=30; Q=T(t,s,(236,234,228),'B7',.08,sh=0); wd=int(tw(t,s,'B7',.08))+44; B=box(wd,54,10,(10,11,15),190)
    def g(F,t_):
        if t0<=t_<t1: blit(F,B,540,cy); blit(F,Q,540,cy)
    return g
def st(t,cy,t0,s=170,col=RED,rot=-7,t1=1e9,cx=540): ev('stamp',t0); return stamp(t,cx,cy,t0,fit(t,s,860),col,rot,t1)
def shake(ts,a=20,z=1.03):
    def f(F,t):
        u=min([t-q for q in ts if t>=q] or [9])
        if u<.42: q=a*math.exp(-u*11); zz=1+(z-1)*math.exp(-u*7); M=np.float32([[zz,0,W/2*(1-zz)+q*math.sin(u*95)],[0,zz,H/2*(1-zz)+q*math.cos(u*83)]]); F[:]=cv2.warpAffine(F,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    return f
def punch(ts,a=.09):   # quick push in on a word
    def f(F,t):
        u=min([t-q for q in ts if t>=q] or [9]); zz=1+a*ease(u/.12)*(1 if u<8 else 0)
        if zz>1.001: F[:]=cv2.warpAffine(F,np.float32([[zz,0,W/2*(1-zz)],[0,zz,H*.42*(1-zz)]]),(W,H),flags=cv2.INTER_LINEAR)
    return f
def cop(k=.8,t1=1e9):
    g=np.repeat(np.repeat(np.clip(1-np.arange(W,dtype=np.float32)/820,0,1)[None]**1.5,H,0)[...,None],3,2)
    def f(F,t):
        if t>=t1: return
        q=(t*2.1)%1; c,m=((40,40,255),g) if q<.5 else ((255,90,40),g[:,::-1]); a=k*math.sin(math.pi*((q*2)%1))**.7; cv2.add(F,(m*np.array(c,np.float32)*a*.55).astype(np.uint8),F)
    return f
def btns(tl,cy=420): ev('like',tl); ev('sub',tl+.6); return likesub(tl,tl+.6,540,cy,tl-.5,tl+1.5,.70)
FC=dict(f2007=.60,f2009=.43,f2024=.57,f2005=.54,f2023=.47)   # where the face is across each photo, when it is not the middle
class Flick:   # a run of face photos, faster and faster; i-th at T_[i]
    def __init__(s,L,T_,lab=None): s.L,s.T,s.lab=L,T_,lab; [ev('flick',t) for t in T_]
    def spr(s,n):
        def mk(): a=cv2.imread(f'{D}pp/{n}.jpg'); h,w_=a.shape[:2]; k=max(W/w_,H*1.0/h); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); a=cv2.addWeighted(a,1.25,cv2.GaussianBlur(a,(0,0),3),-.25,0); x=int(clamp(a.shape[1]*FC.get(n,.5)-W/2,0,a.shape[1]-W)); return a[:,x:x+W]
        v=memo(('fk',n),mk); evict('fk',3); return v
    def __call__(s,F,t,u,d):
        i=max(0,bisect.bisect_right(s.T,t)-1); a=s.spr(s.L[i]); v=t-s.T[i]; z=1.06-.04*ease(v/.25)+.02*v; h=a.shape[0]; F[:]=(13,11,11); y=H*.5-h*.5*z
        F[:]=cv2.warpAffine(a,np.float32([[z,0,W/2*(1-z)],[0,z,max(0,y)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); cv2.multiply(F,memo(('vg3',),lambda:cv2.multiply(vig(),vig(),scale=1/255.)),F,1/255.)
        if s.lab: s.lab(F,t,i)
def paperbg(F,t,u,d): P=memo(('bgp',),lambda:paper(W+80,H+80,7,(222,212,188))); x=int(40+30*math.sin(t*.5)); F[:]=P[20:20+H,x:x+W]; cv2.multiply(F,memo(('vg2',),vig),F,1/255.)
exec(open(D+'art.py').read())
# ---- end card: the long video's real cover
def coverspr():
    def mk():
        a=cv2.resize(cv2.imread(f'{D}../send/covers/{COVER}.jpg'),(980,551),interpolation=cv2.INTER_AREA); m=Image.new('L',(980*2,551*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,1959,1101),44,fill=255); m=np.asarray(m.resize((980,551),Image.LANCZOS)).astype(np.float32)/255
        return np.dstack([a*m[...,None],m*255]).round().astype(np.uint8)
    return memo(('cov',),mk)
def End(t0):
    ev('end',t0); a=cv2.imread(f'{D}../send/covers/{COVER}.jpg')
    def mk(): b=cv2.resize(a,(3414,1920))[:,1100:1100+W+120]; b=cv2.GaussianBlur(cv2.resize(b,(300,480)),(0,0),42); return cv2.convertScaleAbs(cv2.resize(b,(W+120,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
    def f(F,t,u,d): B=memo(('eb',),mk); x=int(60+40*math.sin(u*.8)); F[:]=B[:,x:x+W]; v=t-t0; blit(F,box(988,559,26,(0,0,0),150,shadow=26),540,838); blit(F,coverspr(),540,830+120*(1-ease(v/.30)),1+.008*v,0,clamp(v/.10))
    return f
def endels(t0): tl=min(t0+1.9,TOT-1.25); ev('like',tl); ev('sub',tl+.45); return [hl(ENDT[0],150,290,t0+.05,snd=None),hl(ENDT[1],74,430,t0+.35,col=AC,snd=None),hl('Full video on the channel',78,1200,t0+.8,snd='tap'),likesub(tl,tl+.45,540,1370,tl-.7,1e9,.80)]
exec(open(D+f'spec_{NM}.py').read())
S(TC,End(TC),endels(TC),tr='zoom',cap=False,fx=[shake([TC+.02],18)])
SH.sort(key=lambda x:x['t'])
for i,x in enumerate(SH): x['d']=(SH[i+1]['t'] if i+1<len(SH) else TOT)-x['t']
ST=[x['t'] for x in SH]
def pages():   # captions: one to three words at a time
    P=[]; c=[]
    for i,q in enumerate(WD):
        c.append(q); n=WD[i+1] if i+1<len(WD) else None; L=len(' '.join(x[0] for x in c))
        if n is None or q[0][-1] in '.?!,' or n[3:]!=q[3:] or n[1]-q[2]>.35 or len(c)>=3 and L>=9 or L+1+len(n[0])>16: P.append(c); c=[]
    O=[]
    for c in P:
        if O and O[-1][-1][3:]==c[0][3:] and (len(' '.join(x[0] for x in c))<=3 or len(' '.join(x[0] for x in O[-1]))<=3) and O[-1][-1][0][-1] not in '.?!' and len(' '.join(x[0] for x in O[-1]+c))<=18: O[-1]=O[-1]+c
        else: O.append(c)
    return [(c[0][1]-.05,min(O[i+1][0][1]-.05 if i+1<len(O) else c[-1][2]+.35,c[-1][2]+.45),c) for i,c in enumerate(O)]
CP=pages(); CX=[c[0] for c in CP]; CY=1385
def capspr(c,hot):
    def mk():
        s=100; ws=[q[0] for q in c]; fn=lambda s:font(s,'M9'); wd=lambda s:sum(fn(s).getlength(x) for x in ws)+fn(s).getlength(' ')*(len(ws)-1)
        while wd(s)>930: s-=2
        f=fn(s); sp=f.getlength(' '); im=Image.new('L',(int(wd(s))+120,220),0); d=ImageDraw.Draw(im); x=60; P=[]
        for z in ws: P.append(x); d.text((x,142),z,font=f,fill=255,anchor='ls',stroke_width=10); x+=f.getlength(z)+sp
        o=Image.new('RGBA',im.size,(0,0,0,0)); o.putalpha(im.filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*.8))); e=Image.new('RGBA',im.size,(8,9,13,0)); e.putalpha(im); o.alpha_composite(e); t_=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(t_)
        for i,z in enumerate(ws): d.text((P[i],142),z,font=f,fill=(AC if i==hot else (250,249,245))+(255,),anchor='ls')
        o.alpha_composite(t_); return pm(o)
    return memo(('cap',id(c),hot),mk)
def caption(F,t):
    i=bisect.bisect_right(CX,t)-1
    if i<0 or t>=CP[i][1]: return
    a,b,c=CP[i]; hot=max([j for j,q in enumerate(c) if t>=q[1]-.03] or [0]); evict('cap',20); u=t-a; blit(F,capspr(c,hot),540,CY,.88+.12*back(u/.15),0,clamp(u/.05+.2))
def whip(F,q,dr): n=int(8+130*q); F[:]=cv2.blur(F,(n|1,1)); F[:]=cv2.warpAffine(F,np.float32([[1,0,int(dr*q*240)],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def zoomt(F,q,inn):
    z=1+.35*q if inn else 1+.22*q; s=cv2.resize(F,(W//2,H//2),interpolation=cv2.INTER_AREA); A=np.zeros((H//2,W//2,3),np.uint16)
    for i in range(6): zz=z*(1+.10*q*i/5); A+=cv2.warpAffine(s,np.float32([[zz,0,W/4*(1-zz)],[0,zz,H/4*(1-zz)]]),(W//2,H//2),borderMode=cv2.BORDER_REPLICATE)
    F[:]=cv2.resize((A//6).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
def frame(t):
    i=max(0,bisect.bisect_right(ST,t)-1); s=SH[i]; F=np.zeros((H,W,3),np.uint8); u=t-s['t']; d=s['d']; s['bg'](F,t,u,d)
    pre=[f for f in s['fx'] if getattr(f,'__qualname__','').split('.')[0] in('cop','punch')]
    for f in pre: f(F,t)
    for e in s['els']: e(F,t)
    tr=s['tr']; nt=SH[i+1]['tr'] if i+1<len(SH) else 'cut'; lft=d-u; dr=1 if i%2 else -1
    if tr=='whip' and u<.16: whip(F,(1-u/.16)**2,dr)
    if tr=='zoom' and u<.18: zoomt(F,(1-u/.18)**2,True)
    if nt=='whip' and lft<.08 and d>.6: whip(F,(1-lft/.08)**2*.8,dr)
    if nt=='zoom' and lft<.08 and d>.6: zoomt(F,(1-lft/.08)**2*.7,False)
    if s['cap']: caption(F,t)
    if tr=='flash' and i and u<.14: flash(F,.55*(1-u/.14)**2)
    for f in s['fx']: f in pre or f(F,t)
    return F
if __name__=='__main__':
    m=sys.argv[1]
    if m=='pick':
        R=[]
        for x in sys.argv[3:]: i,f_=x.split(':'); t=SH[int(i)]['t']+SH[int(i)]['d']*float(f_); q=cv2.resize(frame(t),(270,480),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{NM} {i}',(4,14),0,.45,(0,255,255),1); R.append(q)
        cv2.imwrite(sys.argv[2],np.hstack(R),[1,90])
    if m=='sheet':
        R=[]
        for i in range(len(SH)):
            for fr in ((.30,.92) if SH[i]['d']>1.5 else (.7,)): t=SH[i]['t']+SH[i]['d']*fr; q=cv2.resize(frame(t),(243,432),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{i} {t:.1f}',(4,14),0,.45,(0,255,255),1); R.append(q)
        while len(R)%8: R.append(R[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R[j:j+8]) for j in range(0,len(R),8)]),[1,88])
    if m=='at': cv2.imwrite(f'at_{NM}.jpg',np.hstack([cv2.resize(frame(float(x)),(486,864),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]),[1,92])
    if m=='full': cv2.imwrite(sys.argv[3],frame(float(sys.argv[2])),[1,94])
    if m=='part':
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; b=min(b,round(TOT*60)); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-threads','1','-g','120',o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame((n+.5)/60).tobytes())
        p.stdin.close(); p.wait()
    if m=='info': print(NM,round(TOT,2),'s',len(SH),'shots; longest',sorted([(round(x['d'],1),round(x['t'],1)) for x in SH],reverse=True)[:4])
