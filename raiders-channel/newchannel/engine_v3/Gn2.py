# Gn2.py: the rest of the graphics for video 2
from Gn import *
from Go2 import clk,xlist,hilite,endscreen,pring
from Go import ballspr,calpg
class Gold:   # dark room with slow turning light rays, for the prize
    dust=1
    def __init__(s,c=(240,190,90),op=.34,cx=960,cy=470): s.c,s.op,s.cx,s.cy=c,op,cx,cy
    def __call__(s,F,t,u,d):
        def mk():
            n=1700; yy,xx=np.mgrid[0:n,0:n].astype(np.float32)-n/2; a=np.arctan2(yy,xx); r=np.hypot(xx,yy)/(n/2); g=(.5+.5*np.sin(a*11))**3*.75+(.5+.5*np.sin(a*7+1.3))**4*.5; return ((g*np.clip(1-r,0,1)**1.1)[...,None]*np.array(bgr(s.c),np.float32)*s.op*1.5).clip(0,255).astype(np.uint8)
        def bk(): yy,xx=np.mgrid[0:H,0:W].astype(np.float32); g=np.exp(-(((xx-s.cx)/(W*.36))**2+((yy-s.cy)/(H*.42))**2))[...,None]; return (g*np.array(bgr(s.c),np.float32)*s.op*.8+np.array((14,11,10),np.float32)).clip(0,255).astype(np.uint8)
        R=memo(('gr',s.c,s.op),mk); F[:]=memo(('gb',s.c,s.op,s.cx,s.cy),bk); k=1.35; M=cv2.getRotationMatrix2D((850,850),t*5,k); M[0,2]+=s.cx-850; M[1,2]+=s.cy-850; cv2.add(F,cv2.warpAffine(R,M,(W,H),flags=cv2.INTER_LINEAR),F)
class PrizeTitle:   # card for the one section that isn't a trap
    card=True
    def __init__(s,k,head,line): s.k,s.head,s.line=k,head,line; s.b=Gold(op=.46,cx=1430,cy=500)
    def __call__(s,F,t,u,d):
        s.b(F,t,u,d); J=jersey1(800,glow=(255,190,70)); e=ease(u/.35); blit(F,J,1480+120*(1-e),520,1.+.02*u,-3,clamp(u/.1)); z=fit(s.head,330,880); e=ease((u-.02)/.16); blit(F,T(s.head,z,ACC[s.k],'An',glow=(120,84,20)),120-pads(z),440,1+.35*(1-e),0,clamp((u+.02)/.06),0,.5); z=fit(s.line,110,880); e=ease((u-.16)/.25); blit(F,T(s.line,z,WHT,'An',sh=.9),120-pads(z),672+30*(1-e),1,0,clamp((u-.14)/.12),0,.5)
def qbig(w=560,h=480):   # the one player nobody has guessed yet
    def mk():
        a=np.zeros((h,w,3),np.float32); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); g=np.exp(-(((xx-w/2)/(w*.55))**2+((yy-h/2)/(h*.6))**2)); a+=np.array((40,150,214),np.float32)*g[...,None]*.95+14; im=Image.fromarray(a.clip(0,255).astype(np.uint8)[...,::-1]).convert('RGBA'); d=ImageDraw.Draw(im); d.text((w/2,h/2+8),'?',font=font(h*.82,'An'),fill=(255,250,238,255),anchor='mm'); d.rectangle((0,0,w-1,h-1),outline=(255,206,96,255),width=8); return pm(im)
    return memo(('qb2',w,h),mk)
def fbig(y,w=560,h=480):
    def mk():
        a=img(f'f{y}'); k=w/a.shape[1]; a=cv2.resize(a,(w,round(a.shape[0]*k)),interpolation=cv2.INTER_CUBIC); o=int(max(0,(a.shape[0]-h)*.16)); a=a[o:o+h]; im=Image.fromarray(a[...,::-1]).convert('RGBA'); ImageDraw.Draw(im).rectangle((0,0,w-1,h-1),outline=(255,206,96,255),width=8); return pm(im)
    return memo(('fb2',y,w,h),mk)
def mystery(cx,cy,t0,tf=1e9,te=1e9,y=2013,s=1.,peek=None):   # the question mark in a soft light; turns over at tf. peek: (start, end) it nearly turns, then doesn't
    def f(F,t):
        u=t-t0
        if u<0 or t>=te: return
        q=clamp((t-tf)/.34); S=fbig(y) if q>.5 else qbig(); sx=abs(1-2*q) if 0<q<1 else 1.
        if peek and peek[0]<=t<peek[1]: p=(t-peek[0])/(peek[1]-peek[0]); sx=1-.72*math.sin(math.pi*min(1,p*1.0))**2
        g=memo(('mgl',),lambda:(np.exp(-(((np.mgrid[0:900,0:1100][1]-550)/300.)**2+((np.mgrid[0:900,0:1100][0]-450)/250.)**2))[...,None]*np.array((60,140,210),np.float32)*.55).clip(0,255).astype(np.uint8)); blitadd(F,g,cx,cy,.85+.15*math.sin(t*2)); S=S if sx>.985 else cv2.resize(S,(max(2,int(S.shape[1]*sx)),S.shape[0])); k=s*(1+.018*min(u,6.))*(1+.10*math.exp(-(t-tf-.17)*9) if q>.5 else 1); blit(F,S,cx,cy,k,0,clamp(u/.15))
    return f
def keys(ts,cy=800,cx=960):   # the old video game cheat code
    L=['U','U','D','D','L','R','L','R','B','A']
    def cap(c):
        def mk():
            s=3; n=112*s; im=Image.new('RGBA',(n+30,n+44),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((15,24,15+n,24+n),22*s,fill=(120,86,22,255)); d.rounded_rectangle((15,8,15+n,8+n-12),22*s,fill=(246,196,80,255)); c_=(15+n/2,8+(n-12)/2); r=n*.25
            if c in 'UDLR': a={'U':-90,'D':90,'L':180,'R':0}[c]; P=[(c_[0]+r*1.15*math.cos(math.radians(a+q)),c_[1]+r*1.15*math.sin(math.radians(a+q))) for q in (0,130,230)]; d.polygon(P,fill=(50,34,8,255))
            else: d.text((c_[0],c_[1]+4),c,font=font(n*.66,'An'),fill=(50,34,8,255),anchor='mm')
            return pm(im.resize((im.width//s,im.height//s),Image.LANCZOS))
        return memo(('kc',c),mk)
    def f(F,t):
        for i,(c,q) in enumerate(zip(L,ts)):
            if t>=q: blit(F,cap(c),cx+(i-4.5)*142,cy,.5+.5*back((t-q)/.16),0,clamp((t-q)/.05))
    f.ts=ts; return f
def flipnum(a,b,t0,tf,cx=960,cy=450,z=430,ca=(240,84,72),cb=(96,226,120)):   # 3-13 turns over into 13-3
    def f(F,t):
        u=t-t0
        if u<0: return
        q=clamp((t-tf)/.30); s_,c=(b,cb) if q>.5 else (a,ca); S=T(s_,z,c,'An',glow=tuple(int(v*.4) for v in c)); sy=abs(1-2*q) if 0<q<1 else 1.; S=S if sy>.985 else cv2.resize(S,(S.shape[1],max(2,int(S.shape[0]*sy)))); blit(F,S,cx,cy,(1+.9*(1-ease(u/.14)) if u<.3 else 1)*(1+.10*math.exp(-(t-tf-.15)*8) if q>.5 else 1),0,clamp(u/.06))
    f.tf=tf; return f
def trapcards(rows,tin,tfix,ifix,tred,cy=450):   # the five traps. rows: (number, label or '?')
    def card_(i,n,l,st):
        def mk():
            w,h=330,520; im=Image.new('RGBA',(w+40,h+50),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rounded_rectangle((20,32,20+w,32+h),20,fill=190); im.putalpha(g.filter(ImageFilter.GaussianBlur(12))); q=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(q); ok=st=='ok'; c=(58,190,104) if ok else (226,62,48) if st=='red' else (120,124,134); d.rounded_rectangle((20,18,20+w,18+h),20,fill=(20,23,29,255),outline=c+(255,),width=7); d.text((20+w/2,76),f'TRAP {n}',font=font(54,'B7'),fill=(176,180,190,255),anchor='mm')
            x0,x1,y0=58,20+w-38,190; gap=0 if ok else 58   # the jaws: shut and harmless when fixed, open when not
            for top in (1,0):
                sgn=1 if top else -1; yb=y0+74-sgn*(gap+34); pts=[(x0,yb-sgn*26),(x1,yb-sgn*26),(x1,yb)]; n_=6; st_=(x1-x0)/n_; [pts.extend([(x1-(j+.5)*st_,yb+sgn*30),(x1-(j+1)*st_,yb)]) for j in range(n_)]; d.polygon(pts,fill=(176,182,190,255) if not ok else (96,102,110,255))
            ok and d.line([(150,250),(182,286),(246,206)],fill=(70,214,120,255),width=26,joint='curve'); L_=l.split('|'); [d.text((20+w/2,400+(j-(len(L_)-1)/2)*72),x,font=font(fit(x,74,w-50),'An'),fill=(250,250,246,255) if l!='?' else (130,134,144,255),anchor='mm') for j,x in enumerate(L_)]; im.alpha_composite(q); return pm(im)
        return memo(('trc',i,l,st),mk)
    def f(F,t):
        for i,((n,l),q) in enumerate(zip(rows,tin)):
            if t<q: continue
            u=t-q; st='ok' if i==ifix and t>=tfix else 'red' if i!=ifix and t>=tred else ''; z=1+(.09*math.exp(-(t-tfix)*8) if i==ifix and t>=tfix else .06*math.exp(-(t-tred)*8) if i!=ifix and t>=tred else 0); blit(F,card_(i,n,l,st),960+(i-2)*362,cy+60*(1-ease(u/.3)),z,0,clamp(u/.1))
    f.hits=(tfix,tred); return f
def planespr(h=230):
    def mk():
        s=3; n=h*s; im=Image.new('RGBA',(int(n*1.5),n),(0,0,0,0)); d=ImageDraw.Draw(im); q=lambda P:[(x*n*1.5,y*n) for x,y in P]; c=(246,246,242,255); g=(206,210,216,255)
        d.polygon(q([(.47,.46),(.60,.46),(.44,.03),(.36,.03)]),fill=g); d.polygon(q([(.47,.54),(.60,.54),(.44,.97),(.36,.97)]),fill=c); d.polygon(q([(.08,.47),(.17,.47),(.10,.27),(.04,.27)]),fill=g); d.polygon(q([(.08,.53),(.17,.53),(.10,.73),(.04,.73)]),fill=c); d.rounded_rectangle((.04*n*1.5,.42*n,.90*n*1.5,.58*n),int(.08*n),fill=c); d.polygon(q([(.86,.42),(.98,.50),(.86,.58)]),fill=c); [d.ellipse((x*n*1.5-.012*n,.47*n,x*n*1.5+.030*n,.52*n),fill=(70,110,160,255)) for x in np.linspace(.28,.78,9)]; d.polygon(q([(.885,.45),(.94,.49),(.885,.49)]),fill=(50,80,120,255)); d.rectangle((.10*n*1.5,.555*n,.86*n*1.5,.575*n),fill=(214,92,40,255)); return pm(im.resize((im.width//s,im.height//s),Image.LANCZOS))
    return memo(('pln',h),mk)
class Sky:
    def __call__(s,F,t,u,d):
        def mk():
            r=np.random.default_rng(4); a=sum(cv2.resize(r.random((int(5*2**k),int(9*2**k))).astype(np.float32),(2400,1180),interpolation=cv2.INTER_CUBIC)*w_ for k,w_ in enumerate((.5,.27,.14,.07))); m=np.clip((a-.52)/.20,0,1)[...,None]; yy=np.linspace(0,1,1180)[:,None,None]; b=np.array((196,142,74),np.float32)*(1-yy)+np.array((224,190,140),np.float32)*yy; return (b*(1-m*.72)+np.array((250,248,244),np.float32)*m*.72).clip(0,255).astype(np.uint8)
        B=memo(('sky',),mk); o=int(40+70*u)%470; F[:]=B[50:50+H,o:o+W]
def plane(t0,dur,a,b,h=250,bow=-130):   # small jet along a dotted line
    def f(F,t):
        u=t-t0
        if u<0: return
        p=clamp(u/dur); pt=lambda q:(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q+bow*math.sin(math.pi*q)); n=46
        for i in range(0,int(n*p),2): x0,y0=pt(i/n); x1,y1=pt((i+1)/n); cv2.line(F,(int(x0),int(y0)),(int(x1),int(y1)),(255,255,255),9,cv2.LINE_AA)
        x,y=pt(p); x2,y2=pt(min(1,p+.01)); x3,y3=pt(max(0,p-.01)); blit(F,planespr(h),x,y,1,-math.degrees(math.atan2(y2-y3,x2-x3)) if x2!=x3 else 0,1)
    return f
def baseball(r=170):
    def mk():
        s=3; R=r*s; im=Image.new('RGBA',(R*2+60,R*2+60),(0,0,0,0)); d=ImageDraw.Draw(im); c=R+30; d.ellipse((c-R,c-R,c+R,c+R),fill=(246,243,234,255)); 
        for sg in (-1,1):
            q=np.linspace(-.92,.92,50); X=c+sg*(R*1.02-R*.62*np.cos(q*1.25)); Y=c+R*.98*np.sin(q*1.25); ok=np.hypot(X-c,Y-c)<R*.985; P=list(zip(X[ok],Y[ok])); d.line(P,fill=(206,46,42,255),width=int(R*.028))
            for i in range(2,len(P)-2,3): x,y=P[i]; an=math.atan2(P[i+1][1]-P[i-1][1],P[i+1][0]-P[i-1][0]); [d.line((x,y,x+R*.11*math.cos(an+k),y+R*.11*math.sin(an+k)),fill=(206,46,42,255),width=int(R*.026)) for k in (2.3,-2.3)]
        a=np.asarray(im).astype(np.float32).copy(); yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32); L=1.06-.42*np.clip(((xx-c*.78)**2+(yy-c*.72)**2)/(R*1.55)**2,0,1); a[...,:3]*=L[...,None]; return pm(Image.fromarray(a.clip(0,255).astype(np.uint8)).resize((im.width//s,im.height//s),Image.LANCZOS))
    return memo(('bb',r),mk)
def foam(w=760,h=380):   # a block of foam rubber
    def mk():
        r=np.random.default_rng(3); dp=90; im=Image.new('RGBA',(w+dp+80,h+dp+90),(0,0,0,0)); d=ImageDraw.Draw(im); x0,y0=40,40+dp; A=[(x0,y0),(x0+w,y0),(x0+w,y0+h),(x0,y0+h)]; B=[(x0,y0),(x0+dp,y0-dp),(x0+w+dp,y0-dp),(x0+w,y0)]; C=[(x0+w,y0),(x0+w+dp,y0-dp),(x0+w+dp,y0+h-dp),(x0+w,y0+h)]; d.polygon(A,fill=(242,206,92,255)); d.polygon(B,fill=(252,226,130,255)); d.polygon(C,fill=(206,164,58,255)); m=np.asarray(im)[...,3]
        for _ in range(1500):
            x,y=r.uniform(40,im.width-40),r.uniform(40,im.height-40)
            if m[int(y),int(x)]>0: s=r.uniform(2,7); d.ellipse((x-s,y-s*.8,x+s,y+s*.8),fill=(190,148,50,210) if r.random()<.7 else (255,238,166,220))
        a=np.asarray(im).copy(); a[...,3]=np.where(m>0,a[...,3],0); return pm(Image.fromarray(a))
    return memo(('fom',w,h),mk)
def signspr(t_='FOR SALE',w=640,h=270,col=(206,38,34)):
    def mk():
        im=Image.new('RGBA',(w+60,h+220),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rounded_rectangle((30,190,30+w,190+h),18,fill=190); im.putalpha(g.filter(ImageFilter.GaussianBlur(14))); q=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(q)
        for x in (.2,.8): [d.ellipse((30+w*x-9,y,30+w*x+9,y+26),outline=(190,194,202,255),width=5) for y in range(0,178,20)]
        d.rounded_rectangle((30,176,30+w,176+h),18,fill=(250,248,240,255)); d.rounded_rectangle((44,190,16+w,162+h),12,outline=col+(255,),width=9); d.text((30+w/2,176+h/2+4),t_,font=font(fit(t_,190,w-90),'An'),fill=col+(255,),anchor='mm'); im.alpha_composite(q); return pm(im)
    return memo(('sgn',t_,w,h,col),mk)
def forsale(cx,top,t0,t_='FOR SALE',s=1.,t1=1e9):   # sign on two chains, drops in and swings
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        S=signspr(t_); r=11*math.exp(-u*1.5)*math.cos(u*6.2); y=top-520*(1-back(u/.28,1.1)); blit(F,S,cx,y,s,r,clamp(u/.05),.5,0)
    f.t0=t0; return f
def plate(name,col,w=640,h=150,sub=None):
    def mk():
        im=Image.new('RGBA',(w+50,h+60),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rounded_rectangle((25,38,25+w,38+h),16,fill=190); im.putalpha(g.filter(ImageFilter.GaussianBlur(12))); q=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(q); d.rounded_rectangle((25,24,25+w,24+h),16,fill=col+(255,)); d.rounded_rectangle((25,24,25+w,24+h),16,outline=tuple(min(255,int(v*1.25+30)) for v in col)+(255,),width=4); d.text((25+w/2,24+h*(.5 if not sub else .40)),name,font=font(fit(name,104 if not sub else 92,w-60),'An'),fill=(255,255,252,255),anchor='mm'); sub and d.text((25+w/2,24+h*.83),sub,font=font(32,'B7'),fill=(236,236,232,255),anchor='mm'); im.alpha_composite(q); return pm(im)
    return memo(('plt',name,col,w,h,sub),mk)
def plates(a,b,t0,y=190,xa=480,xb=1440,t1=1e9): return lambda F,t:[blit(F,plate(*p),x,y-60*(1-ease((t-q)/.25)),1,0,clamp((t-q)/.08)*clamp((t1-t)/.1)) for p,x,q in ((a,xa,t0),(b,xb,t0+.10)) if t>=q]
def coin(r=90,col=(244,196,70),num='1'):   # the pick, as a token with its number on it
    def mk():
        s=3; R=r*s; im=Image.new('RGBA',(R*3,R*3),(0,0,0,0)); c=R*1.5; g=Image.new('L',im.size,0); ImageDraw.Draw(g).ellipse((c-R,c-R+R*.16,c+R,c+R*1.16),fill=190); im.putalpha(g.filter(ImageFilter.GaussianBlur(R*.13))); q=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(q); d.ellipse((c-R,c-R,c+R,c+R),fill=tuple(int(v*.60) for v in col)+(255,)); d.ellipse((c-R*.95,c-R*.97,c+R*.95,c+R*.93),fill=col+(255,)); d.ellipse((c-R*.80,c-R*.80,c+R*.80,c+R*.80),outline=tuple(int(v*.55) for v in col)+(255,),width=int(R*.05)); d.ellipse((c-R*.77,c-R*.78,c+R*.77,c+R*.76),fill=tuple(min(255,int(v*1.06+12)) for v in col)+(255,)); d.text((c,c+R*.03),num,font=font(int(R*(1.28 if len(num)==1 else .95)),'An'),fill=(56,38,12,255),anchor='mm'); im.alpha_composite(q); return pm(im.resize((r*3,r*3),Image.LANCZOS))
    return memo(('cn2',r,col,num),mk)
def token(K,r=90,t1=1e9,num='1',col=(244,196,70),hop=120):   # K: [(t,x,y)], slides with a small hop
    def f(F,t):
        if t<K[0][0] or t>=t1: return
        u=t-K[0][0]; i=max(j for j in range(len(K)) if t>=K[j][0]); A=K[i]; B=K[i+1] if i+1<len(K) else A; d=B[0]-A[0]; mv=min(.55,d) if d>0 else 1; p=eio((t-(B[0]-mv))/mv) if d>0 else 1; X,Y=A[1]+(B[1]-A[1])*p,A[2]+(B[2]-A[2])*p-hop*math.sin(math.pi*p)*(1 if d>0 and A[1:]!=B[1:] else 0); blit(F,coin(r,col,num),X,Y,.4+.6*back(u/.25),0,clamp(u/.06))
    f.K=K; return f
def meter(lab,t0,dur,v0,v1,y=470,x0=360,x1=1560,h=110,ca=(70,200,110),cb=(232,60,46)):   # a bar that runs out
    def f(F,t):
        u=t-t0
        if u<0: return
        v=v0+(v1-v0)*eio(u/dur); o=clamp(u/.12); rect(F,x0-10,y-h/2-10,x1+10,y+h/2+10,(226,226,222),o); rect(F,x0,y-h/2,x1,y+h/2,(24,26,32),o); m=clamp((v-.15)/.6); c=tuple(int(cb[i]+(ca[i]-cb[i])*m) for i in range(3)); rect(F,x0,y-h/2,x0+(x1-x0)*v,y+h/2,c,o); blit(F,T(lab,84,WHT,'An',.03),(x0+x1)/2,y-h/2-84,1,0,o)
    f.run=(t0,t0+dur); return f
def mover(S,K,t1=1e9,hop=0,rot=0,fade=.1):   # a sprite that travels between points. K: [(t,x,y)]
    def f(F,t):
        if t<K[0][0] or t>=t1: return
        i=max(j for j in range(len(K)) if t>=K[j][0]); A=K[i]; B=K[i+1] if i+1<len(K) else A; d=B[0]-A[0]; mv=min(.5,d) if d>0 else 1; p=eio((t-(B[0]-mv))/mv) if d>0 else 1; u=t-K[0][0]; blit(F,S() if callable(S) else S,A[1]+(B[1]-A[1])*p,A[2]+(B[2]-A[2])*p-hop*math.sin(math.pi*p)*(A[1:]!=B[1:]),1,rot,clamp(u/fade)*clamp((t1-t)/.12))
    f.K=K; return f
def confetti(t0,n=110,seed=2,te=1e9,cols=((240,196,96),(236,236,232),(226,62,48),(80,150,230)),op=1.):
    r=np.random.default_rng(seed); Q=[(r.uniform(0,W),r.uniform(-900,-20),r.uniform(260,520),r.uniform(30,90),r.uniform(0,6),r.uniform(8,20),cols[int(r.integers(len(cols)))]) for _ in range(n)]
    def f(F,t):
        u=t-t0
        if u<0 or t>=te: return
        for x,y,v,s,p,z,c in Q:
            Y=y+v*u
            if not -20<Y<H+20: continue
            X=x+s*math.sin(u*2.2+p); a=u*4+p; w_=z*abs(math.cos(a*1.3))+2; P=np.array([(-w_,-z*.5),(w_,-z*.5),(w_,z*.5),(-w_,z*.5)]); ca,sa=math.cos(a),math.sin(a); P=np.stack([X+P[:,0]*ca-P[:,1]*sa,Y+P[:,0]*sa+P[:,1]*ca],1); cv2.fillPoly(F,[np.int32(P*16)],bgr(tuple(int(v_*(.72+.28*math.cos(a))) for v_ in c)),cv2.LINE_AA,4)
    return f
AP19=[2001,2002,2003,2004,2005,2007,2009,2010,2011,2012,2015,2016,2018,2019,2020,2021,2023,2024,2025]
def qbgrid(tin,tdark=1e9,keep=(2011,2016,2020,2004),thi={},tlast=1e9,last=2004,bg=None):   # the 19 quarterbacks. tdark: everyone but keep goes dark; tlast: only the last one stays lit; thi: when each kept one gets his name
    rows=[AP19[:7],AP19[7:13],AP19[13:]]
    def f(F,t,u=0,d=0):
        g=14; top=[]
        if bg: bg(F,t,u,d)
        else: F[:]=(12,10,9)
        for j,R in enumerate(rows):
            for i,y in enumerate(R):
                k=AP19.index(y); a=t-tin[k]; X=W/2+(i-(len(R)-1)/2)*(CW+g); Y=118+j*(CH+42)+CH/2
                if a<0: continue
                e=clamp(a/.16); dead=(t>=tdark+.02*((k*7)%13) and y not in keep) or (t>=tlast+.05*list(keep).index(y) and y!=last if y in keep else False); hi=y in thi and t>=thi[y] and not dead; S=face(y,'dead' if dead else 'lit',True,hi)
                z=1.; 
                if hi: q=t-thi[y]; z=1.14+.10*math.exp(-q*8); top.append((S,X,Y,z)); continue
                S=S if e>=1 else cv2.resize(S,(max(2,int(CW*abs(math.cos(math.pi*(1-e)*.5)))),CH)); blit(F,S,X,Y,z)
        for S,X,Y,z in top: blit(F,S,X,Y,z); cv2.rectangle(F,(int(X-CW*z/2),int(Y-CH*z/2)),(int(X+CW*z/2),int(Y+CH*z/2)),bgr((255,206,96)),5,cv2.LINE_AA)
    f.tin,f.tdark,f.thi,f.tlast=tin,tdark,thi,tlast; return f
def silo(n,h,cx,by,t0,td=1e9,box_=None,lab=None,dx=0,flip=False):   # a coach nobody can recognise; drops through the floor at td
    def f(F,t):
        u=t-t0
        if u<0: return
        S=cutspr(n,h,(200,206,216),flip,0.,box_,.10,'sil'); q=t-td; e=1-ease(u/.35); yy=by; r=0
        if q>=0: yy=by+2600*q*q-90*q; r=-20*q
        G=memo(('slg',),lambda:(np.exp(-(((np.mgrid[0:900,0:900][1]-450)/250.)**2+((np.mgrid[0:900,0:900][0]-430)/260.)**2))[...,None]*np.array((70,96,128),np.float32)*.85).clip(0,255).astype(np.uint8)); q<0 and blitadd(F,G,cx,by-h*.55,clamp(u/.2))
        if yy-h<H+60: blit(F,S,cx+dx*e,yy,1,r,clamp(u/.12),.5,1)
        if q>=0: blit(F,stampspr('FIRED',120,RED),cx,by-h*.55,1+.9*(1-ease(q/.13)),-8,clamp(q/.05))
        elif lab: blit(F,T(lab,64,WHT,'B7',.08),cx,by-h*.22,1,0,clamp(u/.15))
    f.td=td; return f
def strike(x0,y0,x1,y1,t0,col=RED,th=26): return path([(x0,y0),(x1,y1)],t0,.28,col,th,False)
def paper2(lines,key,w=1180,h=820,tone=(244,241,232)):   # first page of a study. lines: (text, size, font, y)
    return sheet(w,h,lambda d,a,b,im:([d.text((a/2,y),t_,font=font(fit(t_,z,a-140,f_),f_),fill=(30,28,30),anchor='mm') for t_,z,f_,y in lines],d.line((90,int(b*.52),a-90,int(b*.52)),fill=(60,56,52),width=3),greek(d,90,int(b*.58),a/2-120,9,seed=4),greek(d,a/2+30,int(b*.58),a/2-120,9,seed=6)),('p2',key),5,tone)
def comment(t0,ty,cx=960,cy=430):   # a comment box being filled in
    def mk(): w,h=1240,330; im=Image.new('RGBA',(w+60,h+70),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rounded_rectangle((30,44,30+w,44+h),30,fill=190); im.putalpha(g.filter(ImageFilter.GaussianBlur(16))); q=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(q); d.rounded_rectangle((30,30,30+w,30+h),30,fill=(246,246,243,255)); d.ellipse((74,84,194,204),fill=(240,196,96,255)); d.text((134,146),'1',font=font(86,'An'),fill=(50,34,8,255),anchor='mm'); d.rounded_rectangle((w-220,h-66,w-20,h+4),35,fill=(40,110,240,255)); d.text((w-120,h-30),'COMMENT',font=font(32,'B7'),fill=(255,255,255,255),anchor='mm'); d.line((230,206,w-30,206),fill=(150,150,150,255),width=4); im.alpha_composite(q); return pm(im)
    ty_=typed('MY TEAM IS... AND I WOULD...',62,cx-395,cy-38,ty,(26,26,30),20,1e9,'B7')
    def f(F,t):
        u=t-t0
        if u>=0: blit(F,memo(('cmt',),mk),cx,cy+80*(1-ease(u/.3)),1,0,clamp(u/.1)); t>=ty and ty_(F,t)
    return f
# ---- coaches as picture cards: face, name, year. Each one drops out of the row at his time
FCB=dict(cfisher=(.53,.03,.72),cjackson=(.425,.02,.50),cking=(.50,.0,.80),ctaylor=(.49,.02,.50),cmeyer=(.42,.02,.66),creich=(.474,.03,.60),ceber=(.615,.01,.47),ccall=(.42,.02,.50))
def ccard(n,w,h,dead=False):
    def mk():
        a=img(n); H_,W_=a.shape[:2]; cx,y0,bw=FCB[n]; bw*=W_; bh=bw*h/w; x0=min(max(0,cx*W_-bw/2),W_-bw); y0=min(y0*H_,max(0,H_-bh)); b=cv2.resize(a[int(y0):int(y0+bh),int(x0):int(x0+bw)],(w,h),interpolation=cv2.INTER_AREA); q=np.clip((np.arange(h)-h*.6)/(h*.4),0,1)[:,None,None]; b=(b*(1-.45*q)).clip(0,255).astype(np.uint8); im=Image.new('RGBA',(w+44,h+50),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rectangle((22,34,22+w,34+h),fill=190); im.putalpha(g.filter(ImageFilter.GaussianBlur(11))); im.paste(Image.fromarray(b[...,::-1]),(22,22)); ImageDraw.Draw(im).rectangle((22,22,21+w,21+h),outline=(226,226,222,255),width=5); return pm(im)
    return memo(('ccd',n,w,h),mk)
def coaches(items,tin,tdrop,cy=500,w=214,h=390,gap=14,t1=1e9):
    n=len(items); step=w+gap
    def f(F,t):
        if t>=t1: return
        for i,it in enumerate(items):
            a=t-tin[i]
            if a<0: continue
            X=W/2+(i-(n-1)/2)*step; q=t-tdrop[i]; e=1-ease(a/.24); yy=cy+120*e; r=0
            if it[1]: blit(F,T(it[1],fit(it[1],int(w*.25),w-8),WHT if q<0 else (150,148,146),'An'),X,cy+h/2+44,1,0,clamp(a/.1)); blit(F,T(it[2],fit(it[2],int(w*.15),w-6,'B7'),ACC['c'] if q<0 else (130,128,126),'B7',.04),X,cy+h/2+44+w*.21,1,0,clamp(a/.1))
            if q>=0: yy=cy+2600*q*q-120*q; r=-26*q*(1 if i%2 else -1)
            if yy-h/2<H+40: blit(F,ccard(it[0],w,h),X,yy,1,r,clamp(a/.08))
            if q>=0: blit(F,stampspr('FIRED',int(w*.30),RED),X,cy-20,1+.9*(1-ease(q/.13)),-8,clamp(q/.05))
    f.drops=[q for q in tdrop if q<1e8]; return f
def standings(t0,last='YOUR TEAM',t1=1e9,cx=960,cy=500,w=1180,tl=None):   # league table nobody can read except the last line
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        def mk():
            h=760; im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),16,fill=(19,21,27,245),outline=(84,88,100,255),width=4); d.text((50,62),'NFL STANDINGS',font=font(60,'An'),fill=WHT+(255,),anchor='lm'); d.text((w-50,64),'W  L',font=font(44,'B7'),fill=(150,154,164,255),anchor='rm'); r=np.random.default_rng(8)
            for i in range(8): y=124+i*62; d.rectangle((40,y,w-40,y+54),fill=(30,33,42,255) if i%2 else (25,27,35,255)); d.rounded_rectangle((70,y+17,70+int(r.integers(240,430)),y+37),8,fill=(104,110,124,255)); d.rounded_rectangle((w-180,y+17,w-130,y+37),8,fill=(104,110,124,255)); d.rounded_rectangle((w-106,y+17,w-62,y+37),8,fill=(104,110,124,255))
            return pm(im)
        e=1-ease(u/.35); blit(F,memo(('std2',w),mk),cx,cy+120*e,1,0,clamp(u/.12)); q=t-(tl or t0+.3)
        if q>=0: k=1+.06*math.exp(-q*8); S=memo(('stl',last,w),lambda:(lambda im:(ImageDraw.Draw(im).rounded_rectangle((0,0,w+39,129),12,fill=(206,38,38,255)),ImageDraw.Draw(im).text((60,66),last,font=font(84,'An'),fill=(255,255,255,255),anchor='lm'),ImageDraw.Draw(im).text((w-10,66),'DEAD LAST',font=font(84,'An'),fill=(255,214,120,255),anchor='rm'),pm(im))[-1])(Image.new('RGBA',(w+40,130),(0,0,0,0)))); blit(F,S,cx,cy+308,k,0,clamp(q/.06))
    return f
TMC=dict(bronc=(252,90,24),ravens=(120,76,214),seahawk=(96,190,60))
def teams(items,tin,tname=None,t1=1e9,y=430,w=560,h=620,tro=None):   # three mystery teams, then their names and trophies
    def f(F,t):
        if t>=t1: return
        for i,(n,nm,tr) in enumerate(items):
            a=t-tin[i]
            if a<0: continue
            X=W/2+(i-1)*(w+36); on=tname is not None and t>=tname[i]; fl_=clamp((t-tname[i]+.1)/.2) if tname is not None else 0
            def mk(on,n=n,nm=nm):
                im=img(n); k=max(w/im.shape[1],h/im.shape[0])*(1.25 if not on else 1.04); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); yy=int((im.shape[0]-h)*.25); xx=int((im.shape[1]-w)*{'bronc':.42,'ravens':.72,'seahawk':.72}.get(n,.5)); im=im[yy:yy+h,xx:xx+w].astype(np.float32)
                if not on: g=cv2.GaussianBlur(im,(0,0),26); gg=g.mean(2,keepdims=True); c_=np.array(bgr(TMC.get(n,(150,150,160))),np.float32)/255; yy_=np.linspace(1.15,.55,h)[:,None,None]; im=np.clip(gg/max(1.,float(gg.mean())),.35,1.7)*c_*118*yy_+10
                else: q=np.clip((np.arange(h)-h*.42)/(h*.40),0,1)[:,None,None]; im=im*(1-.93*q)
                o=Image.fromarray(im.clip(0,255).astype(np.uint8)[...,::-1]).convert('RGBA'); d=ImageDraw.Draw(o)
                if on: d.text((w/2,h-222),nm,font=font(fit(nm,118,w-50),'An'),fill=(255,253,246,255),anchor='mm')
                else: d.text((w/2,h/2-(20 if not tro else 90)),'?',font=font(360 if not tro else 300,'An'),fill=(238,236,230,255),anchor='mm')
                d.rectangle((0,0,w-1,h-1),outline=(214,212,206,255) if on else tuple(min(255,int(v*.8+70)) for v in TMC.get(n,(110,110,116)))+(255,),width=6); return pm(o)
            S=memo(('tm3',n,on,bool(tro)),lambda on=on:mk(on)); sx=abs(1-2*fl_) if 0<fl_<1 else 1; e=1-ease(a/.3); blit(F,cv2.resize(S,(max(2,int(w*sx)),h)) if sx<.99 else S,X,y+160*e,1,0,clamp(a/.1))
            if tro and not on:   # trophies land on the cards before the names are known
                k0=sum(z[2] for z in items[:i])
                for j in range(tr): q=t-tro[k0+j]; q>0 and blit(F,trophy(190),X+(j-(tr-1)/2)*150,y+h/2-112,.5+.5*back(q/.2),0,clamp(q/.05))
            if on and tr:
                for j in range(tr): q=t-tname[i]-.15-.12*j; q>0 and blit(F,trophy(150),X+(j-(tr-1)/2)*128,y+h/2-88,.5+.5*back(q/.2),0,clamp(q/.05))
    return f
def trapcards(rows,tin,tfix,ifix,tred,cy=450):   # the five traps. rows: (number, label or '?')
    def card_(i,n,l,st):
        def mk():
            w,h=330,520; im=Image.new('RGBA',(w+40,h+50),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rounded_rectangle((20,32,20+w,32+h),20,fill=190); im.putalpha(g.filter(ImageFilter.GaussianBlur(12))); q=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(q); ok=st=='ok'; c=(58,190,104) if ok else (226,62,48) if st=='red' else (120,124,134); d.rounded_rectangle((20,18,20+w,18+h),20,fill=(20,23,29,255),outline=c+(255,),width=7); d.text((20+w/2,68),f'TRAP {n}',font=font(54,'B7'),fill=(176,180,190,255),anchor='mm')
            x0,x1,ym=62,20+w-42,214; gap=0 if ok else 34; n_=6; sw=(x1-x0)/n_; mc=(176,182,190,255) if not ok else (96,102,110,255)
            for top in (1,0):
                sg=-1 if top else 1; tip=ym+sg*gap; base=tip+sg*40; out=base+sg*24; P=[(x0,out),(x1,out),(x1,base)]
                for j in range(n_): xr=x1-j*sw; P+=[(xr-sw/2,tip if not ok else ym-sg*16),(xr-sw,base)]
                d.polygon(P,fill=mc)
            ok and d.line([(150,210),(182,246),(246,166)],fill=(70,214,120,255),width=26,joint='curve'); L_=l.split('|'); [d.text((20+w/2,430+(j-(len(L_)-1)/2)*80),x,font=font(fit(x,80 if l!='?' else 150,w-50),'An'),fill=(250,250,246,255) if l!='?' else (130,134,144,255),anchor='mm') for j,x in enumerate(L_)]; im.alpha_composite(q); return pm(im)
        return memo(('trc2',i,l,st),mk)
    def f(F,t):
        for i,((n,l),q) in enumerate(zip(rows,tin)):
            if t<q: continue
            u=t-q; st='ok' if i==ifix and t>=tfix else 'red' if i!=ifix and t>=tred else ''; z=1+(.09*math.exp(-(t-tfix)*8) if i==ifix and t>=tfix else .06*math.exp(-(t-tred)*8) if i!=ifix and t>=tred else 0); blit(F,card_(i,n,l,st),960+(i-2)*362,cy+60*(1-ease(u/.3)),z,0,clamp(u/.1))
    f.hits=(tfix,tred); return f
# NEWLOOK
import look3 as _l3; _l3.n_(globals())
