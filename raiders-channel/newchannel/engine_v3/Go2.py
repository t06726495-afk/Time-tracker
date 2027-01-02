# Go2.py: the rest of the graphics for video 1
from Go import *
def hilite(bg,R,ts,dur=.35,c=(255,226,70)):   # marker pen over lines of a real page. R: [(x0,y0,x1,y1)] in 0..1 of the picture
    def f(F,t):
        for (x0,y0,x1,y1),q in zip(R,ts):
            if t<q: continue
            e=ease((t-q)/dur); a,b=bg.pt(x0,y0),bg.pt(x0+(x1-x0)*e,y1); xa,ya,xb,yb=int(max(0,a[0])),int(max(0,a[1])),int(min(W,b[0])),int(min(H,b[1]))
            if xb>xa and yb>ya: G=F[ya:yb,xa:xb]; cv2.multiply(G,np.full_like(G,bgr(c)),G,1/255.)
    f.ts=ts; return f
def jico(h,col,trim):   # small plain jersey
    def mk():
        s=3; w=int(h*1.06); im=Image.new('RGBA',(w*s,h*s),(0,0,0,0)); d=ImageDraw.Draw(im); q=lambda P:[(x*w*s,y*h*s) for x,y in P]
        d.polygon(q([(.30,.05),(.40,.03),(.5,.085),(.60,.03),(.70,.05),(.90,.14),(.985,.42),(.80,.49),(.765,.38),(.765,.97),(.235,.97),(.235,.38),(.20,.49),(.015,.42),(.10,.14)]),fill=col+(255,),outline=(0,0,0,90)); d.line(q([(.385,.03),(.5,.105),(.615,.03)]),fill=trim+(255,),width=int(h*s*.03)); [d.line(q(P),fill=trim+(255,),width=int(h*s*.035)) for P in ([(.035,.37),(.21,.445)],[(.965,.37),(.79,.445)])]; d.polygon(q([(.60,.10),(.765,.38),(.765,.97),(.64,.97)]),fill=(0,0,0,44)); return pm(im.resize((w,h),Image.LANCZOS))
    return memo(('jc',h,col,trim),mk)
def jwall(t0,dur,cols=15,rows=7,cola=(32,62,140),colb=(232,180,60),y0=86,t1=1e9,hi=None,seed=2,op=1.):   # a whole team fills the screen. hi: (index, time)
    n=cols*rows; r=np.random.default_rng(seed); o=np.argsort(r.random(n)*.55+np.hypot((np.arange(n)%cols-cols/2)/cols,(np.arange(n)//cols-rows/2)/rows)); tk=np.empty(n); tk[o]=np.linspace(0,dur,n); h=118; dx=W/cols; dy=(H-150)/rows
    def f(F,t):
        if t<t0 or t>=t1: return
        for i in range(n):
            a=t-t0-tk[i]
            if a<0: continue
            k=.3+.7*back(a/.18); c=(cola,colb) if (i%cols+i//cols)%2 else (colb,cola); blit(F,jico(h,*c),dx*(i%cols+.5),y0+dy*(i//cols),k if k<.999 else 1,0,clamp(a/.05)*op)
    f.pops=[t0+float(q) for q in np.linspace(0,dur,12)]; return f
def clk(lab,fn,cx,cy,t0,s=1.,t1=1e9,hot=None,col=(255,206,84),w=560,h=300):   # one clock in a dark box. fn: string or function of time
    def mk(on): im=Image.new('RGBA',(w+60,h+60),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rounded_rectangle((30,42,30+w,42+h),22,fill=190); im.putalpha(g.filter(ImageFilter.GaussianBlur(16))); q=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(q).rounded_rectangle((30,30,30+w,30+h),22,fill=(14,15,20,255),outline=(200,50,40,255) if on else (84,88,98,255),width=6); im.alpha_composite(q); return pm(im)
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        on=hot is not None and t>=hot; k=s*(.9+.1*back(u/.25)); op=clamp(u/.1)*clamp((t1-t)/.1); blit(F,memo(('clk',on,w,h),lambda:mk(on)),cx,cy,k,0,op); v=fn(t) if callable(fn) else fn; z=1+.10*math.exp(-(t-hot)*8) if on else 1; blit(F,T(v,210,(255,84,66) if on else col,'An',sh=0,glow=(120,20,10) if on else (70,50,10)),cx,cy+6*s,k*z,0,op); lab and blit(F,T(lab,46,WHT,'B7',.08),cx,cy-(h/2+44)*s,s,0,op)
    f.hot=hot; return f
def spin(t0,v0,t1,v1,hold=None):   # clock digits that blur past while the play runs, no readable in-between time claimed
    def g(t):
        if t<t0: return f'0:{v0:02d}'
        if t>=t1: return f'0:{v1:02d}'
        v=v0+(v1-v0)*clamp((t-t0)/(t1-t0)); return f'0:{int(math.ceil(v)):02d}'
    return g
def person(h,col,down=0.,hold=True):   # road-sign style figure. down 0 standing .. 1 on the ground holding a leg
    d_=round(down*16)/16
    def mk():
        s=2; S_=int(h*1.5)*s; im=Image.new('RGBA',(S_,S_),(0,0,0,0)); d=ImageDraw.Draw(im); c=col+(255,); U=h*s/100; cx=S_/2; gy=S_*.84; a=eio(d_); R=math.radians(-84*a); hip=(cx+26*U*a,gy-(46*(1-a)+9*a)*U)
        rot=lambda p,o=hip:(o[0]+(p[0])*math.cos(R)-(p[1])*math.sin(R),o[1]+(p[0])*math.sin(R)+(p[1])*math.cos(R)); W_=lambda v:int(v*U)
        sh=rot((0,-30*U)); head=rot((0,-45*U)); d.line([hip,sh],fill=c,width=W_(19)); d.ellipse((head[0]-8.5*U,head[1]-8.5*U,head[0]+8.5*U,head[1]+8.5*U),fill=c)
        for sg in (-1,1):
            f0=(hip[0]+sg*6*U*(1-a)+(40*U*a if sg<0 else 20*U*a),hip[1]+46*U*(1-a)+(4*U*a if sg<0 else -2*U*a)); kn=((hip[0]+f0[0])/2,(hip[1]+f0[1])/2-(22*U*a if sg>0 else 0)); d.line([(hip[0]+sg*3.5*U*(1-a),hip[1]),kn,f0],fill=c,width=W_(9),joint='curve'); [d.ellipse((p[0]-4.5*U,p[1]-4.5*U,p[0]+4.5*U,p[1]+4.5*U),fill=c) for p in (kn,f0,hip)]
            h0=(sh[0]+sg*12*U*(1-a)+(kn[0]-sh[0])*a*(.9 if sg>0 else .75),sh[1]+28*U*(1-a)+(kn[1]-sh[1])*a*.9); d.line([(sh[0]+sg*6*U*(1-a),sh[1]),h0],fill=c,width=W_(7)); d.ellipse((h0[0]-3.5*U,h0[1]-3.5*U,h0[0]+3.5*U,h0[1]+3.5*U),fill=c)
        d.rounded_rectangle((cx-40*U,gy+4*U,cx+60*U,gy+6.5*U),4,fill=col+(120,)); return pm(im.resize((S_//s,S_//s),Image.LANCZOS))
    return memo(('ps',h,col,d_),mk)
def figure(cx,cy,t0,td,h=620,col=(236,236,232),t1=1e9,dur=.55):
    def f(F,t):
        if t<t0 or t>=t1: return
        p=clamp((t-td)/dur); blit(F,person(h,col,p),cx,cy,1,0,clamp((t-t0)/.15)*clamp((t1-t)/.12)); evict('ps',20)
    return f
def vault(cx,cy,t0,tc_,sign='30 A YEAR',h=700,t1=1e9,tl=None):   # a doorway full of light; the door swings shut and gets locked
    w=int(h*.56)
    def f(F,t):
        if t<t0 or t>=t1: return
        o=clamp((t-t0)/.2); x0,y0=int(cx-w/2),int(cy-h/2); p=clamp((t-tc_)/.34); p=p*p
        G=memo(('vl',w,h),lambda:(lambda X,Y:np.dstack([np.clip(k*(1-.45*np.hypot((X-w/2)/w,(Y-h*.4)/h)),0,255) for k in (150,214,255)]).astype(np.uint8))(*np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)))); R=F[y0:y0+h,x0:x0+w]; cv2.addWeighted(R,1-o,G,o,0,R)
        D_=memo(('vd',w,h,sign),lambda:np.ascontiguousarray(np.asarray((lambda im:(lambda d:(d.rectangle((0,0,w-1,h-1),fill=(70,52,38)),d.rectangle((26,26,w-27,h*.44),outline=(44,32,22),width=8),d.rectangle((26,h*.50,w-27,h-27),outline=(44,32,22),width=8),d.ellipse((w-66,h*.47-18,w-30,h*.47+18),fill=(214,176,80)),d.rectangle((40,h*.17,w-40,h*.17+118),fill=(238,232,216)),d.text((w/2,h*.17+60),sign,font=font(fit(sign,80,w-110),'An'),fill=(34,30,28),anchor='mm'),im)[-1])(ImageDraw.Draw(im)))(Image.new('RGB',(w,h))))[...,::-1]))
        a=(1-p)*.47*math.pi; ex=w*math.cos(a)*1.; k=.20*math.sin(a); src=np.float32([[0,0],[w,0],[w,h],[0,h]]); dst=np.float32([[x0,y0],[x0+ex,y0-h*k],[x0+ex,y0+h+h*k],[x0,y0+h]]); M=cv2.getPerspectiveTransform(src,dst); q=cv2.warpPerspective(D_,M,(W,H)); m=cv2.warpPerspective(np.full((h,w),255,np.uint8),M,(W,H)); m=cv2.convertScaleAbs(m,alpha=o); F[:]=(F*(1-(m/255.)[...,None])+q*(1-.45*math.sin(a))*(m/255.)[...,None]).astype(np.uint8)
        cv2.rectangle(F,(x0-12,y0-12),(x0+w+12,y0+h+12),(30,40,52),22)
        if tl and t>=tl: u=t-tl; blit(F,lock(210),cx,cy+h*.20,1+.9*(1-ease(u/.14)),0,clamp(u/.05))
    f.shut=tc_+.34; f.lock=tl; return f
def lock(h,col=(246,196,66)):
    def mk(): s=3; w=int(h*.8); im=Image.new('RGBA',((w+40)*s,(h+40)*s),(0,0,0,0)); d=ImageDraw.Draw(im); q=lambda v:v*s; d.arc((q(20+w*.18),q(20),q(20+w*.82),q(20+h*.80)),180,360,fill=(206,210,216,255),width=q(int(h*.11))); d.rectangle((q(20+w*.18),q(20+h*.36),q(20+w*.18+h*.11),q(20+h*.5)),fill=(206,210,216,255)); d.rectangle((q(20+w*.82-h*.11),q(20+h*.36),q(20+w*.82),q(20+h*.5)),fill=(206,210,216,255)); d.rounded_rectangle((q(20),q(20+h*.44),q(20+w),q(20+h)),q(14),fill=col+(255,),outline=(90,64,10,255),width=q(4)); c=(q(20+w/2),q(20+h*.68)); d.ellipse((c[0]-q(13),c[1]-q(13),c[0]+q(13),c[1]+q(13)),fill=(40,30,12,255)); d.polygon([(c[0]-q(7),c[1]),(c[0]+q(7),c[1]),(c[0]+q(12),c[1]+q(38)),(c[0]-q(12),c[1]+q(38))],fill=(40,30,12,255)); return pm(im.resize((w+40,h+40),Image.LANCZOS))
    return memo(('lkk',h,col),mk)
def swap(a,b,ta,tb,cy=470,ca=(240,200,70),cb=(90,214,100),t1=1e9):   # gave this, got that
    def f(F,t):
        for s_,q,x,c,l in ((a,ta,455,ca,'GAVE UP'),(b,tb,1465,cb,'GOT')):
            if q<=t<t1: u=t-q; k=.7+.3*back(u/.24); z=fit(s_,190,640); blit(F,T(s_,z,c,'An',sh=.8),x,cy,k,0,clamp(u/.06)); blit(F,T(l,46,WHT,'B7',.14),x,cy-150,1,0,clamp(u/.12))
        if t>=tb and t<t1: u=ease((t-tb)/.3); x0=960-90; cv2.arrowedLine(F,(x0,int(cy)),(int(x0+180*u)+1,int(cy)),(235,235,232),14,cv2.LINE_AA,tipLength=.34)
    return f
def tmo(cx,cy,t0,tl,n=3,t1=1e9,lab='TIMEOUTS',z=1.):   # timeout lights, the last one goes out
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        blit(F,T(lab,int(56*z),WHT,'B7',.12),cx,cy-112*z,1,0,clamp(u/.15))
        for i in range(n):
            x=cx+(i-(n-1)/2)*250*z; on=not(i==n-1 and t>=tl); c=(255,206,70) if on else (66,66,74); k=ease((u-.06*i)/.2)*z; rect(F,x-100*z,cy-34*k,x+100*z,cy+34*k,c)
            if not on and t-tl<.5: q=(t-tl)/.5; cv2.ellipse(F,(int(x),int(cy)),(int((110+120*q)*z),int((50+80*q)*z)),0,0,360,bgr(tuple(int(v*(1-q)) for v in (255,206,70))),int(6*z),cv2.LINE_AA)
    f.tl=tl; return f
def posts(t0,tk,cx=960,base=820,s=1.,t1=1e9,dur=1.15,good=True):   # the whole goalpost; ball flies through the middle
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        c=(70,214,250); dk=(20,110,150); X0,X1=int(cx-330*s),int(cx+330*s); yb=int(base-250*s); yt=int(60)
        for d_,th,cc in ((6,26,(10,20,24)),(0,22,dk),(-4,12,c)): cv2.line(F,(int(cx+d_),int(base)),(int(cx+d_),yb),cc,int(th*s),cv2.LINE_AA); cv2.line(F,(X0,yb+d_),(X1,yb+d_),cc,int(th*s),cv2.LINE_AA); [cv2.line(F,(x+d_,yb),(x+d_,yt),cc,int(th*.8*s),cv2.LINE_AA) for x in (X0,X1)]
        if t>=tk:
            p=clamp((t-tk)/dur); q=ease(p); Y=H+80-(H+80-250)*math.sin(min(1,p*1.0)*math.pi/2)**.9; k=2.6*(1-q)+.55; X=cx-260*(1-q)**2
            if p<1: blit(F,ballspr(120),X,Y,k,t*720%360)
    f.kick=tk; f.good=tk+dur*.9; return f
def mcard(name,role,team,t0,cx,cy,ts=None,w=560,h=760,t1=1e9,st='MADE UP'):   # player card with nobody on it
    def mk():
        im=Image.fromarray(paper(w,h,17,(222,212,186))[...,::-1]).convert('RGBA'); d=ImageDraw.Draw(im); d.rectangle((26,26,w-27,h-190),fill=(108,120,112,255),outline=(60,56,48,255),width=4); c=w/2; y=h-190
        q=Image.new('RGBA',im.size,(0,0,0,0)); e=ImageDraw.Draw(q); k=(46,48,48,255); e.ellipse((c-84,150,c+84,330),fill=k); e.polygon([(c-44,300),(c+44,300),(c+60,360),(c-60,360)],fill=k); e.polygon([(c-206,y),(c-196,430),(c-120,366),(c+120,366),(c+196,430),(c+206,y)],fill=k); im.alpha_composite(q); d=ImageDraw.Draw(im); d.text((c,244),'?',font=font(150,'An'),fill=(214,206,184,255),anchor='mm')
        d.text((c,h-142),name,font=font(fit(name,80,w-70),'An'),fill=(34,30,28,255),anchor='mm'); d.text((c,h-82),role,font=font(fit(role,38,w-70,'B7',.04),'B7'),fill=(96,86,70,255),anchor='mm'); d.text((c,h-40),team,font=font(fit(team,32,w-70,'B7'),'B7'),fill=(124,112,92,255),anchor='mm'); q=Image.new('RGBA',(w+80,h+80),(0,0,0,0)); g=Image.new('L',q.size,0); ImageDraw.Draw(g).rectangle((40,54,40+w,54+h),fill=190); q.putalpha(g.filter(ImageFilter.GaussianBlur(18))); q.alpha_composite(im,(40,40)); return pm(q)
    def f(F,t):
        u=t-t0
        if 0<=u and t<t1: blit(F,memo(('mcd',name),mk),cx,cy+90*(1-ease(u/.35)),1,-3+2*(1-ease(u/.35)),clamp(u/.1)); ts and t>=ts and blit(F,stampspr(st,300 if len(st)<2 else 120,RED),cx,cy-90,1+1.3*(1-ease((t-ts)/.13)),-12,clamp((t-ts)/.05))
    f.hit=ts; return f
def paperhead(head,key,sub=None,w=1240,h=820,kick='SPORTS, NOVEMBER 1953'):   # newspaper page made by us
    def dr(d,w_,h_,im):
        ik=(40,36,34); d.text((w_/2,70),kick,font=font(40,'B7'),fill=(110,102,88),anchor='mm'); d.line((50,108,w_-50,108),fill=ik,width=5); d.line((50,118,w_-50,118),fill=ik,width=2); z=fit(head,170,w_-120,'O6'); d.text((w_/2,118+z*.86),head,font=font(z,'O6'),fill=ik,anchor='mm'); y=118+z*1.62; sub and d.text((w_/2,y),sub,font=font(fit(sub,46,w_-140,'Se'),'Se'),fill=(70,64,58),anchor='mm'); y+=52; d.line((50,y,w_-50,y),fill=ik,width=2); cw=(w_-160)/3
        for c in range(3): greek(d,60+c*(cw+20),y+30,cw,int((h_-y-60)/26),26,(150,142,126),3+c,9)
    return sheet(w,h,dr,('ph',key),71,(228,220,198))
def wins(ts,y=430,w=300,dx=340,x0=300,t1=1e9,col=(40,150,80)):   # one WIN card per week, the row slides along
    def f(F,t):
        if t>=t1: return
        sh_=sum(ease((t-q)/.25) for i,q in enumerate(ts) if i>=4 and t>=q)*dx
        for i,q in enumerate(ts):
            if t<q: continue
            def mk(): h=380; im=Image.fromarray(paper(w,h,40+i%3,(232,224,202))[...,::-1]).convert('RGBA'); d=ImageDraw.Draw(im); d.rectangle((0,0,w,76),fill=(70,60,52,255)); d.text((w/2,40),'SATURDAY',font=font(50,'An'),fill=(246,240,226,255),anchor='mm'); d.text((w/2,230),'WIN',font=font(170,'An'),fill=col+(255,),anchor='mm'); d.rectangle((0,0,w-1,h-1),outline=(120,110,92,255),width=3); return pm(im)
            u=t-q; X=x0+i*dx-sh_; -w<X<W+w and blit(F,memo(('wn',i%3),mk),X,y-50*(1-ease(u/.2)),1.+.5*(1-ease(u/.16)),(-2,1.5,-1)[i%3],clamp(u/.05))
    f.ts=ts; return f
def endscreen(t0,q_='WHICH ONE WAS GENIUS?',sub='TELL ME IN THE COMMENTS'):   # last 15 seconds: room for a video box and a subscribe circle
    def f(F,t):
        u=t-t0
        if u<0: return
        o=clamp(u/.5); blit(F,T(q_,fit(q_,130,1500),WHT,'An'),W/2,150,1,0,o); blit(F,T(sub,48,ACC['Z'],'B7',.12),W/2,250,1,0,o)
        x,y,w,h=180,350,960,540; cv2.rectangle(F,(x,y),(x+w,y+h),bgr(tuple(int(v*o) for v in (90,92,104))),4,cv2.LINE_AA); G=F[y+4:y+h-4,x+4:x+w-4]; cv2.convertScaleAbs(G,G,1-.35*o); blit(F,T('WATCH THIS NEXT',54,(170,172,184),'B7',.14),x+w/2,y+h/2,1,0,o*.8); cv2.circle(F,(1500,600),170,bgr(tuple(int(v*o) for v in (90,92,104))),4,cv2.LINE_AA); blit(F,T('SUBSCRIBE',50,(170,172,184),'B7',.14),1500,600,1,0,o*.8)
    return f

def whirl(t0,a,t1=1e9,b='0:04'):   # clock that is running too fast to read (no in-between time claimed)
    def g(t):
        if t<t0: return a
        if t>=t1: return b
        r=np.random.default_rng(int(t*30)); return f'0:{r.integers(0,3)}{r.integers(0,10)}'
    return g
def kick2(t0,tr_,tk,tf,off=True,col=(200,26,44),x0=34,x1=86,ty=(46,30)):   # kickoff seen from above. tr_: they start running, tk: ball kicked, tf: flag
    fd=Field(x0,x1,'green',26.6); L=[]; r=np.random.default_rng(7); ys=[14.2,17,19.6,22.2,24.6,29,31.6,34.2,36.8,39.4]
    for i,y in enumerate(ys): L.append(dict(c=col,K=[(tr_,43.4,y),(tk,(50.5 if off else 44.6)+r.uniform(-.6,1.2),y),(tk+2.6,74+r.uniform(-3,4),26.6+(y-26.6)*.72)],ez=0))
    L.append(dict(c=col,K=[(tr_,36.5,26.4),(tk,44.4,26.6),(tk+2.6,60,26.6)],ez=0))
    for i,y in enumerate((15,20.6,26.6,32.6,38)): L.append(dict(c=(242,244,250),K=[(tk,57.5,y),(tk+2.6,72+r.uniform(-2,2),y+r.uniform(-1,1))],fc=(20,30,80)))
    els=[dots(fd,L),ball(fd,[(t0-1,45,26.6),(tk,45,26.6),(tk+1.5,88,24)],44)]
    if off: fl_=flag(1300,-60,820,300,tf-.7,.7,1.5); els.append(fl_)
    return fd,els
def seen(t0,items,ts,t1=1e9): return [tc(x,s,cx,cy,q,c,t1) for (x,s,cx,cy,c),q in zip(items,ts)]
def poof(cx,cy,tp,r=150,dur=.6,c=(226,222,212)):   # a puff of smoke where something was
    def f(F,t):
        u=(t-tp)/dur
        if not 0<=u<1: return
        q=np.random.default_rng(int(cx)); S_=memo(('pf',c),lambda:(lambda g:np.dstack([g*v for v in c[::-1]]+[g*255]).clip(0,255).astype(np.uint8))(np.exp(-((np.mgrid[0:160,0:160][0]-80)**2+(np.mgrid[0:160,0:160][1]-80)**2)/1500.)*.8))
        for i in range(16): a=q.uniform(0,6.28); d=r*(.25+.95*ease(u))*q.uniform(.5,1.1); blit(F,S_,cx+d*math.cos(a),cy+d*math.sin(a)*.8-30*u,.6+1.2*u,0,(1-u)**1.3)
    f.hit=tp; return f
def smooth_scatter(seed,n,x0,x1,y0,y1):   # points that stay apart
    r=np.random.default_rng(seed); P=[]
    while len(P)<n:
        p=(r.uniform(x0,x1),r.uniform(y0,y1)); m=4.6*(1-len(P)*.0)
        if all(math.hypot(p[0]-a,p[1]-b)>m for a,b in P) or r.random()<.002: P.append(p)
    return P
def paperword(head,key,w=1240,h=560): return sheet(w,h,lambda d,a,b,im:(d.text((a/2,120),head,font=font(fit(head,130,a-120,'O6'),'O6'),fill=(34,30,30),anchor='mm'),d.line((60,206,a-60,206),fill=(40,36,34),width=5),[greek(d,70+c*((a-180)/3+20),240,(a-180)/3,11,26,(150,142,126),5+c,9) for c in range(3)]),('pw',key),77,(232,226,208))
def chip_(cx,cy,t0,t1,items,s=44):   # colour key: who is who
    def f(F,t):
        if t<t0 or t>=t1: return
        o=clamp((t-t0)/.2)*clamp((t1-t)/.15); ws=[tw(n,s,'An')+90 for n,_,_ in items]; x=cx-sum(ws)/2-20*(len(items)-1); rect(F,x-30,cy-42,x+sum(ws)+40*(len(items)-1)+10,cy+42,(18,16,14),.72*o)
        for (n,c,fc),w_ in zip(items,ws): cv2.circle(F,(int(x+24),int(cy)),20,(245,245,240),-1,cv2.LINE_AA); cv2.circle(F,(int(x+24),int(cy)),16,bgr(c),-1,cv2.LINE_AA); blit(F,T(n,s,WHT,'An'),x+56-pads(s),cy,1,0,o,0,.5); x+=w_+40
    return f
def xmarks(fd,P,ts,col=RED,r=34):
    def f(F,t):
        for (x,y),q in zip(P,ts):
            if t<q: continue
            X,Y=fd.p(x,y); k=r*(1+.9*(1-ease((t-q)/.12)))
            for a,b in (((-k,-k),(k,k)),((k,-k),(-k,k))): cv2.line(F,(int(X+a[0]),int(Y+a[1])),(int(X+b[0]),int(Y+b[1])),(16,12,12),17,cv2.LINE_AA); cv2.line(F,(int(X+a[0]),int(Y+a[1])),(int(X+b[0]),int(Y+b[1])),bgr(col),10,cv2.LINE_AA)
    f.ts=ts; return f

def pring(bg,x,y,rx,ry,t0,col=(255,70,56),th=12,t1=1e9):   # hand-drawn circle that stays on a spot of a moving still (x, y, rx, ry in 0..1 of the picture)
    def f(F,t):
        if t<t0 or t>=t1: return
        X,Y=bg.pt(x,y); X2,Y2=bg.pt(x+rx,y+ry); ring(X,Y,X2-X,Y2-Y,t0,col,th,t1)(F,t)
    f.t0=t0; return f
def drop(t0,tl,cx=960,gy=800,h=190):   # a football slammed into the ground, with dirt
    def f(F,t):
        if t<t0: return
        p=clamp((t-t0)/(tl-t0)); u=t-tl; Y=gy-(1-p*p)*900 if p<1 else gy-abs(math.sin(min(u,.9)*7.))*130*math.exp(-u*3.2); X=cx+(0 if p<1 else 60*min(u,.9)); blit(F,ballspr(h),X,Y,1,60+(t-t0)*200 if p<1 else 60+(tl-t0)*200+min(u,.9)*120)
        if 0<=u<.5: q=np.random.default_rng(4); [cv2.circle(F,(int(cx+math.cos(a)*(40+460*u)*v),int(gy+60-abs(math.sin(a))*(30+420*u)*v+500*u*u)),int(7*(1-u*2)*v+1),(40,70,60),-1,cv2.LINE_AA) for a,v in zip(q.uniform(0,6.28,26),q.uniform(.4,1.2,26))]
    f.hit=tl; return f
# ---- round 1 additions
def hlp(head,lines,key,hl,cx,cy,t0,thl,z=(1,1.03),dur=.34,at=None):   # a rulebook page. at: when each line gets written (as he says it); the marker swipes across the important line at thl
    n=len(lines); at=at if at is not None else [t0]*n; k=sum(q<=t0+.03 for q in at); h=None; P=[rulepage(head,lines,key+f'_s{k}',None,show=k)]; T_=[]
    for q,x in sorted([(q,0) for q in at if q>t0+.03]+[(thl,1)]):
        if x: h=hl
        else: k+=1
        P.append(rulepage(head,lines,key+f'_s{k}{"" if h is None else "h"}',h,show=k)); T_.append(q)
    def f(F,t):
        j=sum(t>=q for q in T_); S_=P[j]
        if j:
            q=int(round(clamp((t-T_[j-1])/dur)*16))
            if q<16:
                def mk(): C_=P[j-1].copy(); x=int(C_.shape[1]*(.10+.86*q/16)); C_[:,:x]=P[j][:,:x]; return C_
                S_=memo(('hlp',key,j,q),mk) if q>0 else P[j-1]
        spr(S_,cx,cy,t0,fade=.1,dy=50,z=z)(F,t)
    f.writes=[q for q in at if q>t0+.03]; return f
def decade(t0,dur,a=1953,b=2025,cy=430,s=440,y=790,k='N',x0=230,x1=1690,t1=1e9):   # a huge year that rolls while the line crawls under it
    c=ACC[k]
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        p=clamp(u/dur); X=x0+(x1-x0)*p; rect(F,x0,y-4,x1,y+4,(120,120,128),clamp(u/.2)); rect(F,x0,y-8,X,y+8,c)
        for yr in range(a,b+1):
            x=x0+(x1-x0)*(yr-a)/(b-a); h=34 if yr%10==0 or yr in(a,b) else 15; rect(F,x-2,y-h,x+2,y+h,c if x<=X else (150,150,158),clamp(u/.2))
        cv2.circle(F,(int(X),int(y)),22,(20,20,24),-1,cv2.LINE_AA); cv2.circle(F,(int(X),int(y)),15,bgr(WHT),-1,cv2.LINE_AA)
        v=int(a+(b-a)*p+1e-6); blit(F,T(str(v),s,WHT if v<b else c,'An'),960,cy,1+.05*max(0,1-abs(t-t0-dur)/.12) if v>=b else 1,0,clamp(u/.1)); evict('T',300)
    return f

def ticker(t0,cx,cy,a=.2,sp=1.05,t1=1e9):   # the real ESPN ticker strip, moving
    c=Clip('tick',[(0,a),(60,a+60*sp)])
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        im=c.at(c.src(u)); h,w=im.shape[:2]; q=back(clamp(u/.28)); y=int(cy-h/2+(1-q)*-160); x=int(cx-w/2)
        if y<4: return
        rect(F,x-6,y-6,x+w+6,y+h+6,(236,236,232),clamp(u/.1)); F[y:y+h,x:x+w]=im
    return f
# NEWLOOK
import look3 as _l3; _l3.o_(globals())
