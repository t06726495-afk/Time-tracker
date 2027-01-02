# Go.py: graphics for "Every Time Someone Outsmarted College Football" (rulebook theme)
from Gc import *
INKB=(36,32,30); PAP=(238,231,214)
def pagebg():
    def mk():
        w,h=W+120,H+80; im=Image.fromarray(paper(w,h,21,PAP)[...,::-1]); d=ImageDraw.Draw(im); d.line((190,0,190,h),fill=(212,128,118),width=4); d.line((204,0,204,h),fill=(212,128,118),width=2)
        d.text((250,100),'THE RULEBOOK',font=font(34,'B7'),fill=(128,118,100),anchor='lm'); d.line((250,132,w-90,132),fill=(160,150,130),width=3); greek(d,250,h-196,820,4,34,(186,178,160),5,11); return np.ascontiguousarray(np.asarray(im)[...,::-1])
    return memo(('pgbg',),mk)
class RuleTitle:   # section card: a page of the rulebook with the year, the title, and the person stuck on it
    card=True
    def __init__(s,k,yr,lines,n=None,h=900,cx=1430,by=1086,flip=False,gray=0.,box_=None,sz=210,rot=2.,tag=None,solid=0,yw=None): s.__dict__.update({a:b for a,b in locals().items() if a!='s'})
    def __call__(s,F,t,u,d):
        P=pagebg(); x=int(60+14*math.sin(u*.5)); y=int(40-10*min(u,3)/3); F[:]=P[y:y+H,x:x+W]; c=tuple(int(v*.72) for v in ACC[s.k])
        if s.n: S=sticker(s.n,s.h,s.flip,s.gray,s.box_,solid=s.solid); e=back((u-.05)/.34,1.2); blit(F,S,s.cx,s.by+50+300*(1-e),1+.012*min(u,4),s.rot*(2.2-1.2*min(1,e)),clamp(u/.08),.5,1)
        Y=T(s.yr,250,c,'An',sh=0); e=ease((u-.02)/.22); blit(F,Y,250-pads(250)+20,300,1+.35*(1-e),0,clamp(u/.06),0,.5); rect(F,258,428,258+(s.yw or 620)*ease((u-.10)/.4),438,c)
        for i,l in enumerate(s.lines): z=fit(l,s.sz,860); q=u-.06-.09*i; e=ease(q/.16); blit(F,T(l,z,INKB,'An',sh=0),262-pads(z),560+i*s.sz*1.08,1+.5*(1-e),0,clamp(q/.05),0,.5)
def rulepage(head,lines,key,hl=None,k=None,w=1180,h=760,small=None,show=None):   # an open page with the rule in plain words; hl: line to highlight
    def dr(d,W_,H_,im):
        d.line((110,0,110,H_),fill=(212,128,118),width=3); d.text((150,74),head,font=font(44,'B7'),fill=(120,110,94),anchor='lm'); d.line((150,112,W_-60,112),fill=(160,150,130),width=3); z=min(fit(l,86,W_-230,'B8') for l in lines)
        for i,l in enumerate(lines):
            if show is not None and i>=show: continue
            y=200+i*z*1.32
            if hl is not None and i in (hl if isinstance(hl,(list,tuple)) else (hl,)): d.rounded_rectangle((142,y-z*.56,150+font(z,'B8').getlength(l)+12,y+z*.56),6,fill=(255,226,90))
            d.text((150,y),l,font=font(z,'B8'),fill=INKB,anchor='lm')
        y=200+len(lines)*z*1.32+10; greek(d,150,y,W_-260,max(1,int((H_-y-70)/34)),34,(190,182,164),7,11); small and d.text((150,H_-38),small,font=font(28,'B7'),fill=(140,130,112),anchor='lm')
    return sheet(w,h,dr,('rp',key),31,PAP)
# ---- field diagram with moving dots. x in yards (0..120), y in yards (0..53.3)
class Field:
    def __init__(s,x0,x1,mode='green',cy=26.6): s.x0,s.x1,s.mode,s.cy=x0,x1,mode,cy; s.sc=W/(x1-x0)
    def p(s,x,y): return (x-s.x0)*s.sc,H/2-60+(y-s.cy)*s.sc
    def __call__(s,F,t,u,d):
        def mk():
            if s.mode=='old': a=paper(W,H,44,(226,214,186)).copy(); ln=(104,92,70); tx=(150,136,108)
            else:
                a=np.zeros((H,W,3),np.uint8); r=np.random.default_rng(2); a[:]=(44,92,40)
                for i in range(int(s.x0//5),int(s.x1//5)+1):
                    if i%2==0: X0,X1=[int((v-s.x0)*s.sc) for v in (i*5,i*5+5)]; a[:,max(0,X0):max(0,X1)]=(50,104,46)
                a=(a.astype(np.float32)+cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),1.3)[...,None]*9).clip(0,255).astype(np.uint8); ln=(222,230,222); tx=(206,220,206)
            im=Image.fromarray(a[...,::-1]); d_=ImageDraw.Draw(im,'RGBA'); L=tuple(ln)
            for yd in range(int(math.ceil(s.x0/5))*5,int(s.x1)+1,5): X,_=s.p(yd,0); d_.line((X,0,X,H),fill=L+(200,),width=5 if yd%10==0 else 3)
            for yd in range(int(s.x0),int(s.x1)+1):
                for y in (20,33.3): X,Y=s.p(yd,y); d_.line((X,Y-9,X,Y+9),fill=L+(170,),width=3)
            for yd in range(10,120,10):
                n=yd-10; n=n if n<=50 else 100-n
                if n<=0: continue
                X,Y=s.p(yd,s.cy+9.2); z=int(s.sc*2.6); f=font(z,'An'); q=str(n); d_.text((X-z*.16,Y),q[0],font=f,fill=tx+(150,),anchor='rm'); d_.text((X+z*.16,Y),q[1:] or '',font=f,fill=tx+(150,),anchor='lm')
            a=np.asarray(im)[...,::-1].astype(np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=1-.42*np.clip(((xx-W/2)/(W*.66))**2+((yy-H/2)/(H*.78))**2,0,1)**1.3; v*=1-.35*np.clip((yy-(H-230))/230,0,1); return (a*v[...,None]).clip(0,255).astype(np.uint8)
        F[:]=memo(('fld',s.x0,s.x1,s.mode,s.cy),mk)
def dots(fd,L,t0=0,t1=1e9):   # L: dicts c colour, K [(t,x,y)], n label, r radius, ring (time it lights up), x0 (time it appears)
    def f(F,t):
        if t<t0 or t>=t1: return
        for q in L:
            K=q['K']; a=q.get('at',-9)
            if t<a: continue
            if t<=K[0][0]: x,y=K[0][1:]
            elif t>=K[-1][0]: x,y=K[-1][1:]
            else: i=[j for j in range(len(K)-1) if K[j][0]<=t<K[j+1][0]][0]; A,B=K[i],K[i+1]; e=(t-A[0])/(B[0]-A[0]); e=eio(e) if q.get('ez',1) else e; x,y=A[1]+(B[1]-A[1])*e,A[2]+(B[2]-A[2])*e
            X,Y=fd.p(x,y); wob=3*math.sin(t*9+K[0][2]*3) if t<K[-1][0] and t>K[0][0] else 0; r=q.get('r',24)*(.5+.5*back((t-a)/.2) if a>0 else 1); Y+=wob
            G=F[max(0,int(Y-3*r)):int(Y+3*r),max(0,int(X-3*r)):int(X+3*r)]
            if G.size==0: continue
            cv2.circle(F,(int((X+4)*16),int((Y+8)*16)),int((r+3)*16),(18,22,18),-1,cv2.LINE_AA,4); cv2.circle(F,(int(X*16),int(Y*16)),int((r+4)*16),(250,250,246) if fd.mode!='old' else (40,36,32),-1,cv2.LINE_AA,4); cv2.circle(F,(int(X*16),int(Y*16)),int(r*16),bgr(q['c']),-1,cv2.LINE_AA,4)
            q.get('n') and blit(F,T(q['n'],int(r*1.25),q.get('fc',WHT),'An',sh=0),X,Y+1)
            g=q.get('ring')
            if g and t>=g: v=(t-g)%1.1; cv2.ellipse(F,(int(X),int(Y)),(int(r+14+10*math.sin(v*5.7)),)*2,0,0,360,bgr(q.get('rc',(255,214,60))),7,cv2.LINE_AA)
    return f
def ballspr(h=60,col=(140,78,40)):
    def mk():
        s=4; w=int(h*1.7); im=Image.new('RGBA',(w*s,h*s),(0,0,0,0)); d=ImageDraw.Draw(im); X=np.linspace(-1,1,70); c=(w*s/2,h*s/2); R=(w*s*.47,h*s*.45); P=[(c[0]+x*R[0],c[1]-R[1]*math.cos(x*math.pi/2)**.75) for x in X]+[(c[0]+x*R[0],c[1]+R[1]*math.cos(x*math.pi/2)**.75) for x in X[::-1]]; d.polygon(P,fill=col+(255,)); d.polygon([(c[0]+x*R[0],c[1]-R[1]*.72*math.cos(x*math.pi/2)**.75) for x in X]+[(c[0]+x*R[0],c[1]-R[1]*.18*math.cos(x*math.pi/2)**.75) for x in X[::-1]],fill=tuple(min(255,int(v*1.28)) for v in col)+(255,))
        d.line((c[0]-R[0]*.34,c[1]-R[1]*.45,c[0]+R[0]*.34,c[1]-R[1]*.45),fill=(244,240,230,255),width=int(h*s*.045)); [d.line((c[0]+q*R[0],c[1]-R[1]*.62,c[0]+q*R[0],c[1]-R[1]*.28),fill=(244,240,230,255),width=int(h*s*.045)) for q in (-.28,-.14,0,.14,.28)]; d.line(P+[P[0]],fill=(50,26,14,255),width=int(h*s*.035)); return pm(im.resize((w,h),Image.LANCZOS))
    return memo(('bl',h,col),mk)
def ball(fd,K,h=40,t1=1e9,col=(140,78,40)):   # K [(t,x,y)] yards
    def f(F,t):
        if t<K[0][0] or t>=t1: return
        T_=[k[0] for k in K]; x=float(np.interp(t,T_,[k[1] for k in K])); y=float(np.interp(t,T_,[k[2] for k in K])); X,Y=fd.p(x,y); mv=K[0][0]<t<K[-1][0]; blit(F,ballspr(h,col),X,Y,1,(t*900)%360 if mv else 24)
    return f
def flagspr(ph,s=1.):   # a yellow penalty flag: cloth with folds, a weighted corner. ph 0..7 = flutter step, 8 = lying on the grass
    def mk():
        k=3; S_=int(230*k); c=S_/2; r=np.random.default_rng(3); im=np.zeros((S_,S_,4),np.uint8)
        n=44; q=np.linspace(0,1,n); wob=(lambda a,b:b*np.sin(q*6.0+a)) if ph<8 else (lambda a,b:b*np.sin(q*9+a)*.9)
        w_,h_=(150*k,104*k) if ph<8 else (150*k,92*k); a=ph*.8; top=np.stack([c-w_/2+q*w_,c-h_/2+wob(a,11*k)+ (0 if ph<8 else 7*k*np.sin(q*15))],1); bot=np.stack([c-w_/2+q*w_*(1 if ph<8 else .92)+6*k,c+h_/2+wob(a+.9,12*k)],1); P=np.vstack([top,np.stack([c+w_/2+np.linspace(0,1,10)*6*k*math.sin(a+1),np.linspace(top[-1,1],bot[-1,1],10)],1),bot[::-1]])
        yy,xx=np.mgrid[0:S_,0:S_].astype(np.float32); u=(xx-c)/w_; v=(yy-c)/h_; f=np.sin(u*13+a*1.3+v*2.2)*.5+np.sin(u*7.3-a+v*3.1)*.5; L=.90+.20*f; L=np.clip(L,.58,1.12); col=np.array((34,206,255),np.float32)[None,None]*L[...,None]; col=np.where((f<-.72)[...,None],col*.86,col); m=np.zeros((S_,S_),np.uint8); cv2.fillPoly(m,[np.int32(P)],255,cv2.LINE_AA); im[...,:3]=col.clip(0,255); im[...,3]=m; im[...,:3]=(im[...,:3]*(m[...,None]/255.)).astype(np.uint8)
        b=(int(c-w_/2+6*k),int(c-h_/2+10*k)); cv2.circle(im,b,13*k,(16,150,206,255),-1,cv2.LINE_AA); cv2.circle(im,b,13*k,(10,96,140,255),2*k,cv2.LINE_AA); o=cv2.resize(im,(230,230),interpolation=cv2.INTER_AREA)
        sh=cv2.GaussianBlur(np.roll(np.roll(o[...,3],13,0),8,1),(0,0),5).astype(np.float32)*.55; al=o[...,3:].astype(np.float32)/255; return np.ascontiguousarray(np.dstack([o[...,:3],np.maximum(o[...,3],sh)]).clip(0,255).astype(np.uint8))
    return memo(('fg',ph),mk)
def flag(x0,y0,x1,y1,t0,dur=.7,s=1.,t1=1e9):   # penalty flag: thrown, lands, stays
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        p=min(1,u/dur); X=x0+(x1-x0)*p; Y=y0+(y1-y0)*p-300*s*math.sin(math.pi*p)*(1-.25*p); rot=(-540*(1-p)+14) if p<1 else 14; b=1 if p<1 else 1+.10*math.exp(-(u-dur)*14)*math.cos((u-dur)*40); blit(F,flagspr(int(t*22)%8 if p<1 else 8),X,Y,s*.72*b,rot)
    f.t0=t0; f.land=t0+dur; return f
# ---- 1941 newspaper (made by us, and labelled that way)
def news41(key='n',blank=False,n=1):
    def dr(d,w,h,im):
        ik=(44,40,36); d.text((w/2,92),'SUNDAY SPORTS',font=font(96,'O6'),fill=ik,anchor='mm'); d.line((50,152,w-50,152),fill=ik,width=5); d.line((50,162,w-50,162),fill=ik,width=2); d.text((w/2,214),'COLLEGE FOOTBALL SCORES',font=font(60,'O6'),fill=ik,anchor='mm'); d.line((50,258,w-50,258),fill=ik,width=3)
        r=np.random.default_rng(4)
        for c in range(2):
            x=70+c*(w/2-20); cw=w/2-110; c and d.line((w/2,280,w/2,h-60),fill=(150,142,126),width=2)
            for i in range(11):
                y=312+i*54
                if c==0 and i in (4,5): continue
                L=r.integers(150,300); d.rounded_rectangle((x,y,x+L,y+17),5,fill=(164,156,140)); d.rounded_rectangle((x+cw-60,y,x+cw,y+17),5,fill=(164,156,140))
        y=312+4*54; x=70; cw=w/2-110
        if not blank: d.text((x,y+8),'Plainfield Teachers',font=font(48,'Se'),fill=(20,18,18),anchor='lm')
        d.text((x+cw,y+8),'27',font=font(48,'Se'),fill=(20,18,18),anchor='rm'); d.text((x,y+62),'Winona',font=font(48,'Se'),fill=(20,18,18),anchor='lm'); d.text((x+cw,y+62),'3',font=font(48,'Se'),fill=(20,18,18),anchor='rm')
    return sheet(1500,960,dr,('nw',key,blank),52,(226,218,196))
def release(key='r'):   # the last press release, typed line by line on top of this sheet
    def dr(d,w,h,im): d.text((w/2,96),'PLAINFIELD TEACHERS COLLEGE',font=font(54,'Se'),fill=(30,28,30),anchor='mm'); d.text((w/2,152),'SPORTS NEWS',font=font(40,'Se'),fill=(90,84,76),anchor='mm'); d.line((90,196,w-90,196),fill=(80,74,66),width=3)
    return sheet(1180,820,dr,('rl',key),61,(240,236,224))
# ---- old wool jersey, back view
def jersey(col=(120,40,34),h=900,ballop=0.,elastic=0.,patch=0.,crim=None,num=None,trim=None):
    b=round(ballop*12)/12; el=round(elastic*8)/8; pt=round(patch*8)/8
    def mk():
        s=1; w=int(h*1.12); im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im); q=lambda P:[(x*w,y*h) for x,y in P]
        body=q([(.335,.05),(.43,.02),(.57,.02),(.665,.05),(.80,.13),(.97,.52),(.86,.60),(.745,.36),(.735,.60),(.745,.96),(.255,.96),(.265,.60),(.255,.36),(.14,.60),(.03,.52),(.20,.13)]); d.polygon(body,fill=255); im=im.filter(ImageFilter.GaussianBlur(7)).point(lambda v:255 if v>127 else 0).filter(ImageFilter.GaussianBlur(1.2)); m=np.asarray(im).astype(np.float32)/255
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=xx/w; Y=yy/h; L=1.04-.55*np.abs(X-.5)**1.3*1.6+.05*np.sin(Y*22+np.sin(X*9)*2)+.05*np.sin(X*31+Y*7); L*=1-.30*np.exp(-((X-.262)/.018)**2)*(Y>.3)-.30*np.exp(-((X-.738)/.018)**2)*(Y>.3); rib=1-.07*((xx.astype(int)//5)%2)-.03*((yy.astype(int)//4)%2); r=np.random.default_rng(3); L*=rib; L+=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1)*.05
        a=np.array(bgr(col),np.float32)[None,None]*L[...,None]
        for y0,y1 in ((.02,.06),): a=np.where(((Y>y0)&(Y<y1)&(np.abs(X-.5)<.10))[...,None],a*.6,a)
        if trim is not None: a=np.where(((Y>.50)&(Y<.56)&((X<.2)|(X>.8)))[...,None],np.array(bgr(trim),np.float32)*L[...,None],a)
        if b>0:
            cx,cy=.5,.50; c,sn=math.cos(.9),math.sin(.9); U=((X-cx)*w*c+(Y-cy)*h*sn)/(h*.20); V=(-(X-cx)*w*sn+(Y-cy)*h*c)/(h*.118); R=np.sqrt(np.clip(np.abs(U),0,9)**2.2+V**2); g=np.clip(1-R,0,1)**.55; lx=(U*-.5+V*-.75); a*=(1+b*g*(.55*(-lx*.0+1)-.10+.55*np.clip(-V-.1*U,-1,1)))[...,None]; ed=np.exp(-((R-1.02)/.07)**2); a*=(1-.48*b*ed)[...,None]
        if el>0: z=(Y>.885)&(Y<.945); k=(.62+.38*((xx.astype(int)//9)%2)); a=np.where(z[...,None],a*(1-el)+el*np.array((214,222,228),np.float32)*k[...,None],a)
        if pt>0:
            for cx,cy,an in ((.5,.44,.5),): c,sn=math.cos(an),math.sin(an); U=((X-cx)*w*c+(Y-cy)*h*sn)/(h*.17); V=(-(X-cx)*w*sn+(Y-cy)*h*c)/(h*.10); R=np.clip(np.abs(U),0,9)**2.1+V**2; z=np.clip((1-R)*9,0,1)[...,None]*pt; a=a*(1-z)+np.array((38,70,122),np.float32)*(L*.95)[...,None]*z; st=np.exp(-((R-.80)/.05)**2)*((((np.arctan2(V,U)*16).astype(int))%2)==0); a=a*(1-.8*pt*st[...,None])+np.array((220,230,236),np.float32)*.8*pt*st[...,None]
        o=np.dstack([a.clip(0,255)*m[...,None],m*255]); o=cv2.copyMakeBorder(o.astype(np.uint8),50,50,50,50,cv2.BORDER_CONSTANT,value=(0,0,0,0)); sh=cv2.GaussianBlur(np.roll(o[...,3],20,0),(0,0),22).astype(np.float32)*.7; o[...,3]=np.maximum(o[...,3],sh).clip(0,255).astype(np.uint8); return np.ascontiguousarray(o)
    return memo(('js',col,h,b,el,pt,num,trim),mk)
def jer(cx,cy,t0,tb=1e9,te=1e9,tp=1e9,col=(120,40,34),h=900,t1=1e9,trim=None,rot=0):
    def f(F,t):
        if t<t0 or t>=t1: return
        blit(F,jersey(col,h,clamp((t-tb)/.35),clamp((t-te)/.25),clamp((t-tp)/.3),trim=trim),cx,cy+70*(1-ease((t-t0)/.4)),1,rot,clamp((t-t0)/.15)); evict('js',10)
    return f
def span(t0,dur,a=1953,b=2025,y=470,x0=230,x1=1690,t1=1e9,k=None,lab=True,slow=True):   # a line crawling from one year to another
    c=ACC[k] if k is not None else (255,200,70)
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        p=clamp(u/dur); p=p if slow else eio(p); X=x0+(x1-x0)*p; rect(F,x0,y-4,x1,y+4,(70,70,78),clamp(u/.2)); rect(F,x0,y-7,X,y+7,c)
        for yr in range(a,b+1): x=x0+(x1-x0)*(yr-a)/(b-a); on=x<=X; h=34 if yr%10==0 or yr in(a,b) else 15; rect(F,x-2,y-h,x+2,y+h,c if on else (92,92,100),clamp(u/.2))
        cv2.circle(F,(int(X),int(y)),20,(20,20,24),-1,cv2.LINE_AA); cv2.circle(F,(int(X),int(y)),14,bgr(WHT),-1,cv2.LINE_AA); z=int(a+(b-a)*p+1e-6)
        for yr,x in ((a,x0),(b,x1)): blit(F,T(str(yr),96,WHT if yr==a or p>=1 else (120,120,128),'An'),x,y-120,1,0,clamp(u/.2))
        if 0.02<p<1: blit(F,T(str(z),60,c,'An'),X,y+80); evict('T',300)
    return f
class Grid9:   # nine moments, a stamp lands on each. items: [(image name, label, stamp text, stamp colour)]
    def __init__(s,items,tin,ts,z=(1.,1.03)): s.items,s.tin,s.ts,s.z=items,tin,ts,z
    def __call__(s,F,t,u,d):
        F[:]=memo(('g9bg',),lambda:(room('N')[40:40+H,60:60+W]*.8).astype(np.uint8)); w,h,g=590,296,18; X0=(W-3*w-2*g)/2; Y0=18
        for i,(n,l,st,sc) in enumerate(s.items):
            a=t-s.tin[i]
            if a<0: continue
            x,y=X0+(i%3)*(w+g)+w/2,Y0+(i//3)*(h+g)+h/2
            def mk(n=n,l=l):
                im=img(n); q=max(w/im.shape[1],h/im.shape[0]); im=cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); yy=int((im.shape[0]-h)*.32); xx=(im.shape[1]-w)//2; im=im[yy:yy+h,xx:xx+w].copy(); gr=np.clip((np.arange(h)-h*.55)/(h*.45),0,1)[:,None,None]; im=(im*(1-.82*gr)).astype(np.uint8); o=Image.fromarray(im[...,::-1]).convert('RGBA'); dd=ImageDraw.Draw(o); dd.text((20,h-18),l,font=font(fit(l,46,w-40),'An'),fill=(250,249,245,255),anchor='ls'); dd.rectangle((0,0,w-1,h-1),outline=(90,90,98,255),width=3); return pm(o)
            S=memo(('g9',n,l),mk); e=back(a/.24); blit(F,S,x,y,.7+.3*e,0,clamp(a/.07)); q=t-s.ts[i]
            if q>=0: k=1+1.3*(1-ease(q/.12)); R_=F[int(y-h/2):int(y+h/2),int(x-w/2):int(x+w/2)]; cv2.convertScaleAbs(R_,R_,1-.52*clamp(q/.1)); blit(F,stampspr(st,100,sc),x,y-26,k,-8,clamp(q/.05)); blit(F,T(l,fit(l,46,w-40),WHT,'An'),x-w/2+20-pads(fit(l,46,w-40)),y+h/2-34,1,0,clamp(q/.1),0,.5)
def calpg(mon,day,yr,cx,cy,t0,k,w=420,t1=1e9,rot=-3): return pop(calpage(mon,day,yr,k,w),cx,cy,t0,t1,rot)
def xlist(rows,x,y,t0s,k,s=64,dy=112,t1=1e9):   # a list with crosses and ticks. rows: (text, ok)
    def f(F,t):
        for i,((l,ok),q) in enumerate(zip(rows,t0s)):
            if t<q or t>=t1: continue
            u=t-q; yy=y+i*dy; blit(F,T(l,s,WHT if ok else (176,174,170),'B8'),x+96-pads(s)+30*(1-ease(u/.3)),yy,1,0,clamp(u/.12),0,.5); c=GRN if ok else RED; v=ease((u-.12)/.22)
            if v>0:
                P=[(x+8,yy+2),(x+28,yy+24),(x+64,yy-26)] if ok else None
                if ok: cv2.polylines(F,[np.int32(np.array(P[:2] if v<.5 else P)*16)],False,bgr(c),13,cv2.LINE_AA,4)
                else: [cv2.line(F,(int(a[0]),int(a[1])),(int(a[0]+(b[0]-a[0])*v),int(a[1]+(b[1]-a[1])*v)),bgr(c),13,cv2.LINE_AA) for a,b in (((x+10,yy-26),(x+62,yy+26)),((x+62,yy-26),(x+10,yy+26)))]
            if not ok and u>.3: z=tw(l,s,'B8'); rect(F,x+92,yy-3,x+100+z*ease((u-.3)/.3),yy+5,RED)
    return f
# NEWLOOK
import look3 as _l3; _l3.go_(globals())
