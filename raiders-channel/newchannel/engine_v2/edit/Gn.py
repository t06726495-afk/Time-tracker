# Gn.py: graphics for "Why Your Team Doesn't Want the #1 Pick" (trap theme)
from Gc import *
from photos import W28
RST=(214,92,40); STL=(176,182,190)
def embers(F,t,c=(255,120,40),n=34,seed=3,op=.9):
    r=np.random.default_rng(seed); S_=memo(('emb',c),lambda:(lambda g:np.dstack([g*c[2],g*c[1],g*c[0]]).clip(0,255).astype(np.uint8))(np.exp(-((np.mgrid[0:16,0:16][0]-8)**2+(np.mgrid[0:16,0:16][1]-8)**2)/5.)))
    for _ in range(n): x,y,v,s,p=r.uniform(0,W),r.uniform(0,H),r.uniform(40,150),r.uniform(.4,1.3),r.uniform(0,6); blitadd(F,S_,(x+50*math.sin(t*.8+p))%W,H-((H-y)+v*t)%H,s*op*(.55+.45*math.sin(t*4+p)))
class TrapTitle:   # trap card: the jaws have just slammed, they open a crack and the name is inside
    card=True
    def __init__(s,k,head,line,n=None,q0=.50,col=None,jaw=True,dark=.34,fy=.35,z=1.2,sz=330): s.__dict__.update({a:b for a,b in locals().items() if a!='s'})
    def __call__(s,F,t,u,d):
        c=s.col or ACC[s.k]
        def mk():
            if s.n: a=img(s.n); k=max(W/a.shape[1],H/a.shape[0])*s.z; M=np.float32([[k,0,W/2-a.shape[1]*.5*k],[0,k,min(0,max(H-a.shape[0]*k,H/2-a.shape[0]*s.fy*k))]]); b=cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REFLECT_101); b=cv2.GaussianBlur(b,(0,0),5); g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY).astype(np.float32); b=g[...,None]*np.array(bgr(c),np.float32)/255*1.25*.7+b.astype(np.float32)*.3
            else: b=np.zeros((H,W,3),np.float32)+22
            yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=np.clip(1-(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.62))**2),0,1)**.8; glow=np.exp(-(((xx-W/2)/(W*.34))**2+((yy-H/2)/(H*.26))**2))[...,None]*np.array(bgr(c),np.float32)*.30; return (b*s.dark*v[...,None]*1.7+glow).clip(0,255).astype(np.uint8)
        B=memo(('tt',s.k,s.head),mk); z=1.02+.02*u; cv2.warpAffine(B,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),dst=F); embers(F,t,c)
        z1=fit(s.head,s.sz,1500); e=ease((u-.02)/.16); blit(F,T(s.head,z1,c,'An',glow=tuple(int(v*.55) for v in c)),W/2,430,1+.5*(1-e)+.012*u,0,clamp((u+.02)/.06)); z2=fit(s.line,120,1480); e=ease((u-.14)/.2); blit(F,T(s.line,z2,WHT,'An',sh=.9),W/2,672+30*(1-e),1+.012*u,0,clamp((u-.12)/.12))
        if s.jaw: q=s.q0+(1-s.q0)*(1-ease((u-.02)/.34)); jaws(F,q,6*math.exp(-u*9)*math.sin(u*90),10*math.exp(-u*9)*math.cos(u*80))
# ---- wall of the 28 first picks
YRS=[w_[0] for w_ in W28]; NM28={w_[0]:w_[1] for w_ in W28}
CW,CH=254,218
def face(y,kind='lit',year=False,name=False):   # kind: lit, dead, q (question mark), back
    def mk():
        if kind in('back','q'):
            a=np.zeros((CH,CW,3),np.float32); yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); g=np.exp(-(((xx-CW/2)/(CW*.55))**2+((yy-CH/2)/(CH*.6))**2)); c=np.array((40,150,214) if kind=='q' else (40,36,34),np.float32); a+=c*g[...,None]*(.95 if kind=='q' else 1.)+14; im=Image.fromarray(a.clip(0,255).astype(np.uint8)[...,::-1]).convert('RGBA'); d=ImageDraw.Draw(im); d.text((CW/2,CH/2+4),'?' if kind=='q' else '1',font=font(176 if kind=='q' else 120,'An'),fill=(255,250,238,255) if kind=='q' else (92,90,92,255),anchor='mm')
        else:
            a=img(f'f{y}'); k=CW/a.shape[1]; a=cv2.resize(a,(CW,round(a.shape[0]*k)),interpolation=cv2.INTER_AREA); o=int(min(a.shape[0]-CH,max(0,(a.shape[0]-CH)*.16))); a=a[o:o+CH].astype(np.float32)
            if kind=='dead': g=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32); a=g[...,None]*np.array((.30,.27,.25),np.float32)
            else: a=a*1.04
            if year or name: q=np.clip((np.arange(CH)-CH*.52)/(CH*.48),0,1)[:,None,None]; a=a*(1-.86*q)
            im=Image.fromarray(a.clip(0,255).astype(np.uint8)[...,::-1]).convert('RGBA'); d=ImageDraw.Draw(im); fg=(255,255,250,255) if kind=='lit' else (120,118,116,255)
            if name: d.text((12,CH-12),NM28[y],font=font(fit(NM28[y],38,CW-96),'An'),fill=fg,anchor='ls')
            if year: d.text((CW-12,CH-12),str(y),font=font(34,'An'),fill=(tuple(ACC['N'])+(255,)) if kind=='lit' else (120,118,116,255),anchor='rs')
        d=ImageDraw.Draw(im); d.rectangle((0,0,CW-1,CH-1),outline=(255,206,96,255) if kind=='q' else (210,210,206,255) if kind=='lit' else (70,70,72,255),width=4 if kind=='q' else 2); return pm(im)
    return memo(('fc',y,kind,year,name),mk)
class Wall:   # order: 28 years in the order of the grid; tin: flip-in times; td: 27 go dark; tq: the last one turns into a question mark
    def __init__(s,order,tin,td=1e9,tq=1e9,keep=2013,lab=False,cam=None,dead0=False): s.__dict__.update({a:b for a,b in locals().items() if a!='s'}); s.r=np.random.default_rng(5).random(28)
    def xy(s,i): g=14; return (W-7*CW-6*g)/2+(i%7)*(CW+g)+CW/2,24+(i//7)*(CH+g)+CH/2
    def __call__(s,F,t,u,d):
        F[:]=(12,10,9); hero=None
        for i,y in enumerate(s.order):
            a=t-s.tin[i]; X,Y=s.xy(i); k=y==s.keep; dead=s.dead0 or t>=s.td+s.r[i]*.28
            if a<0: blit(F,face(0,'back'),X,Y,1,0,.55); continue
            e=clamp(a/.16); sx=abs(math.cos(math.pi*(1-e)*.5+0)) if e<1 else 1; kind='lit' if k or not dead else 'dead'; S=face(y,kind,s.lab,s.lab)
            if k and t>=s.tq-.12: q=clamp((t-s.tq+.12)/.24); S=face(y,'q') if q>.5 else S; sx=abs(1-2*q) if q<1 else 1
            if k: hero=(S,X,Y,sx); continue
            if sx>.98: blit(F,S,X,Y)
            elif sx>.03: blit(F,cv2.resize(S,(max(2,int(CW*sx)),CH)),X,Y)
            if not dead and a<.10 and e>.2: flash(F[int(Y-CH/2):int(Y+CH/2),int(X-CW/2):int(X+CW/2)],.35*(1-a/.10))
        if hero: S,X,Y,sx=hero; sx>.03 and blit(F,cv2.resize(S,(max(2,int(CW*sx)),CH)) if sx<.98 else S,X,Y)
        if s.cam: t0,dur,z1=s.cam; e=eio((t-t0)/dur); X,Y=s.xy(s.order.index(s.keep)); z=1+(z1-1)*e; cx,cy=X+(W/2-X)*0,Y; e>0 and F.__setitem__(slice(None),cv2.warpAffine(F,np.float32([[z,0,(W/2-X)*e+X*(1-z)],[0,z,(H*.44-Y)*e+Y*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR))
        yy=memo(('wv',),lambda:np.repeat(((1-.62*np.clip((np.arange(H)-(H-170))/170,0,1))*255).astype(np.uint8)[:,None,None],3,2)*np.ones((1,W,1),np.uint8)); cv2.multiply(F,yy,F,1/255.)
# ---- three mystery teams / their names later. items: (image, NAME, trophies)
def teams(items,tin,tname=None,t1=1e9,y=430,w=560,h=620):
    def f(F,t):
        if t>=t1: return
        for i,(n,nm,tr) in enumerate(items):
            a=t-tin[i]
            if a<0: continue
            X=W/2+(i-1)*(w+36); on=tname is not None and t>=tname[i]; fl_=clamp((t-tname[i]+.1)/.2) if tname is not None else 0
            def mk(on,n=n,nm=nm):
                im=img(n); k=max(w/im.shape[1],h/im.shape[0])*(1.25 if not on else 1.02); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); yy=int((im.shape[0]-h)*.25); xx=int((im.shape[1]-w)*{0:.5}.get(0)); im=im[yy:yy+h,xx:xx+w].astype(np.float32)
                if not on: g=cv2.GaussianBlur(im,(0,0),26); gg=g.mean(2,keepdims=True); im=(gg*.9+g*.1)*.34+8
                else: q=np.clip((np.arange(h)-h*.5)/(h*.5),0,1)[:,None,None]; im=im*(1-.9*q)
                o=Image.fromarray(im.clip(0,255).astype(np.uint8)[...,::-1]).convert('RGBA'); d=ImageDraw.Draw(o)
                if on: d.text((w/2,h-150),nm,font=font(fit(nm,110,w-50),'An'),fill=(255,253,246,255),anchor='mm')
                else: d.text((w/2,h/2-20),'?',font=font(360,'An'),fill=(238,236,230,255),anchor='mm')
                d.rectangle((0,0,w-1,h-1),outline=(214,212,206,255) if on else (110,110,116,255),width=4); return pm(o)
            S=memo(('tm',n,on),lambda on=on:mk(on)); sx=abs(1-2*fl_) if 0<fl_<1 else 1; e=1-ease(a/.3); blit(F,cv2.resize(S,(max(2,int(w*sx)),h)) if sx<.99 else S,X,y+160*e,1,0,clamp(a/.1))
            if on and tr:
                for j in range(tr): q=t-tname[i]-.15-.12*j; q>0 and blit(F,trophy(104),X+(j-(tr-1)/2)*92,y+h/2-62,.5+.5*back(q/.2),0,clamp(q/.05))
    return f
# ---- a row of coaches; each one drops through the floor at his time. items: (cutout, label, sub)
def coaches(items,tin,tdrop,y=900,h=560,t1=1e9,box=None,lab=True,flash_=True,x0=None,x1=None):
    n=len(items); x0=x0 or 150; x1=x1 or W-150; step=(x1-x0)/(n-1)
    def f(F,t):
        if t>=t1: return
        for i,it in enumerate(items):
            a=t-tin[i]
            if a<0: continue
            X=x0+step*i; q=t-tdrop[i]; S=cutspr(it[0],h,None,box_=it[3] if len(it)>3 else None,fb=.10)
            if S.shape[1]>step*1.16: S=memo(('cw',it[0],h,int(step)),lambda S=S:cv2.resize(S,(int(step*1.16),int(S.shape[0]*step*1.16/S.shape[1])),interpolation=cv2.INTER_AREA))
            e=1-ease(a/.28); r=0;yy=y+90*e;op=clamp(a/.1)
            if q>=0: r=-14*q*(1 if i%2 else -1)*2; yy=y+2600*q*q-90*q; op=1.
            if yy-S.shape[0]<H+50: blit(F,S,X,yy,1,r,op,.5,1)
            if q>=0 and lab: k=clamp(q/.12); blit(F,stampspr('FIRED',64,RED),X,y-h*.42,1+.9*(1-ease(q/.13)),-8,k)
            if lab and it[1]: blit(F,T(it[1],fit(it[1],50,step-16),WHT if q<0 else (150,148,146),'An'),X,y+36,1,0,clamp(a/.1)); blit(F,T(it[2],fit(it[2],30,step-16,'B7'),ACC['c'] if q<0 else (130,128,126),'B7',.04),X,y+80,1,0,clamp(a/.1))
    f.drops=[q for q in tdrop if q<1e8]; return f
def jersey1(h=760,col=(28,30,40),num='1',nc=(250,248,240),glow=None,trim=(240,190,80)):   # a plain jersey with a big number, no team
    def mk():
        s=2; w=int(h*1.06); im=Image.new('RGBA',(w*s,h*s),(0,0,0,0)); d=ImageDraw.Draw(im); q=lambda P:[(x*w*s,y*h*s) for x,y in P]
        d.polygon(q([(.30,.04),(.40,.02),(.5,.075),(.60,.02),(.70,.04),(.90,.13),(.985,.40),(.80,.47),(.765,.36),(.765,.985),(.235,.985),(.235,.36),(.20,.47),(.015,.40),(.10,.13)]),fill=col+(255,)); d.line(q([(.385,.02),(.5,.095),(.615,.02)]),fill=trim+(255,),width=int(h*s*.016),joint='curve')
        for P in ([(.03,.36),(.21,.43)],[(.97,.36),(.79,.43)]): d.line(q(P),fill=trim+(255,),width=int(h*s*.02))
        f=font(int(h*s*.60),'An'); d.text((w*s/2,h*s*.56),num,font=f,fill=nc+(255,),anchor='mm',stroke_width=int(h*s*.012),stroke_fill=trim+(255,)); a=np.asarray(im.resize((w,h),Image.LANCZOS)).astype(np.float32).copy(); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=xx/w; Y=yy/h; L=1.10-.9*np.abs(X-.46)**1.5+.07*np.sin(X*26+np.sin(Y*7)*2)+.05*np.sin(Y*17+X*9); L*=1-.35*np.exp(-((X-.235)/.012)**2)*(Y>.34)-.35*np.exp(-((X-.765)/.012)**2)*(Y>.34); a[...,:3]*=L[...,None]; o=pm(Image.fromarray(a.clip(0,255).astype(np.uint8))); o=cv2.copyMakeBorder(o,70,70,70,70,cv2.BORDER_CONSTANT,value=(0,0,0,0)); m=o[...,3]
        sh=cv2.GaussianBlur(m,(0,0),30).astype(np.float32); c=np.array(bgr(glow),np.float32) if glow else np.zeros(3,np.float32); al=m.astype(np.float32)/255; g=sh*(.9 if glow else .6); rgb=o[...,:3]+c[None,None]*(g/255*(1-al))[...,None]; return np.ascontiguousarray(np.dstack([rgb,np.maximum(m,g)]).clip(0,255).astype(np.uint8))
    return memo(('j1',h,col,num,glow),mk)
def tag(amt,sub,col=(244,240,228),w=720,h=330):   # price tag on a string
    def mk():
        im=Image.new('RGBA',(w+80,h+80),(0,0,0,0)); d=ImageDraw.Draw(im); P=[(40+110,40),(40+w,40),(40+w,40+h),(150,40+h),(40,40+h/2)]; sh=Image.new('L',im.size,0); ImageDraw.Draw(sh).polygon([(x+8,y+18) for x,y in P],fill=190); im.putalpha(sh.filter(ImageFilter.GaussianBlur(14))); q=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(q); d.polygon(P,fill=col+(255,)); d.line(P+[P[0]],fill=(150,136,110,255),width=5,joint='curve'); cy=40+h/2; d.ellipse((92,cy-24,140,cy+24),fill=(60,54,46,255)); d.ellipse((100,cy-16,132,cy+16),fill=(20,18,18,255)); x=(165+40+w)/2; d.text((x,cy-26),amt,font=font(fit(amt,190,w-200),'An'),fill=(30,26,24,255),anchor='mm'); d.text((x,40+h-50),sub,font=font(fit(sub,40,w-210,'B7',.06),'B7'),fill=(120,106,84,255),anchor='mm'); im.alpha_composite(q); return pm(im)
    return memo(('tg',amt,sub,w),mk)
def pricetag(v0,v1,t0,t1,td,cx,cy,fmt,sub,s=1.,te=1e9):   # v0 swings in at t0, falls to v1 from t1 over td
    def f(F,t):
        if t<t0 or t>=te: return
        u=t-t0; p=clamp((t-t1)/td); v=v0+(v1-v0)*eio(p); r=7*math.exp(-u*1.6)*math.sin(u*6.5)+(9*math.exp(-(t-t1)*2.2)*math.sin((t-t1)*9) if t>t1 else 0); S=tag(fmt(v),sub); evict('tg',6); k=.5+.5*back(u/.25); cv2.line(F,(int(cx-330*s),int(cy-700)),(int(cx-250*s),int(cy-4)),(70,80,92),6,cv2.LINE_AA); blit(F,S,cx,cy,s*k,r-3,clamp(u/.08))
    f.fall=(t1,t1+td) if v0!=v1 else None; return f
def coin(r=90,col=(244,196,70)):   # the pick, as a token with a 1 on it
    def mk():
        s=3; R=r*s; im=Image.new('RGBA',(R*3,R*3),(0,0,0,0)); c=R*1.5; g=Image.new('L',im.size,0); ImageDraw.Draw(g).ellipse((c-R,c-R+R*.16,c+R,c+R*1.16),fill=190); im.putalpha(g.filter(ImageFilter.GaussianBlur(R*.13))); q=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(q); d.ellipse((c-R,c-R,c+R,c+R),fill=tuple(int(v*.60) for v in col)+(255,)); d.ellipse((c-R*.95,c-R*.97,c+R*.95,c+R*.93),fill=col+(255,)); d.ellipse((c-R*.80,c-R*.80,c+R*.80,c+R*.80),outline=tuple(int(v*.55) for v in col)+(255,),width=int(R*.05)); d.ellipse((c-R*.77,c-R*.78,c+R*.77,c+R*.76),fill=tuple(min(255,int(v*1.06+12)) for v in col)+(255,)); d.text((c,c+R*.03),'1',font=font(int(R*1.28),'An'),fill=(56,38,12,255),anchor='mm'); im.alpha_composite(q); return pm(im.resize((r*3,r*3),Image.LANCZOS))
    return memo(('cn',r,col),mk)
def token(K,r=90,t1=1e9):   # K: [(t,x,y)], slides with a small hop
    def f(F,t):
        if t<K[0][0] or t>=t1: return
        u=t-K[0][0]; i=max(j for j in range(len(K)) if t>=K[j][0]); A=K[i]; B=K[i+1] if i+1<len(K) else A; d=B[0]-A[0]; mv=min(.55,d) if d>0 else 1; p=eio((t-(B[0]-mv))/mv) if d>0 else 1; X,Y=A[1]+(B[1]-A[1])*p,A[2]+(B[2]-A[2])*p-120*math.sin(math.pi*p)*(1 if d>0 and A[1:]!=B[1:] else 0); blit(F,coin(r),X,Y,.4+.6*back(u/.25),0,clamp(u/.06))
    f.K=K; return f
def tcard(t,sub,col,w=640,h=112):
    def mk():
        im=Image.new('RGBA',(w+40,h+50),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rounded_rectangle((20,28,20+w,28+h),12,fill=180); im.putalpha(g.filter(ImageFilter.GaussianBlur(10))); q=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(q); d.rounded_rectangle((20,18,20+w,18+h),12,fill=(26,28,36,255)); d.rounded_rectangle((20,18,34,18+h),6,fill=col+(255,)); d.rounded_rectangle((20,18,20+w,18+h),12,outline=(74,78,90,255),width=3); d.text((60,18+h/2),t,font=font(fit(t,70,w*.60),'An'),fill=WHT+(255,),anchor='lm'); d.text((w-10,18+h/2),sub,font=font(fit(sub,36,w*.34,'B7'),'B7'),fill=(172,176,188,255),anchor='rm'); im.alpha_composite(q); return pm(im)
    return memo(('tcd',t,sub,col,w),mk)
def stack(rows,ts,xa,xb,y0,col,dy=126,t1=1e9,w=640):   # trade pieces fly from one side to the other and pile up
    def f(F,t):
        for i,((a,b),q) in enumerate(zip(rows,ts)):
            if q<=t<t1: u=t-q; e=ease(u/.36); blit(F,tcard(a,b,col,w),xa+(xb-xa)*e,y0+i*dy-60*math.sin(math.pi*e),1,-5*(1-e),clamp(u/.06)*clamp((t1-t)/.12))
    f.ts=ts; return f
def checks(rows,ts,x=960,y=300,dy=190,t1=1e9,w=1180,h=176):   # boxes get ticked in order. rows: (label, value)
    def f(F,t):
        for i,((a,b),q) in enumerate(zip(rows,ts)):
            Y=y+i*dy; on=t>=q; u=t-q
            def mk(on,a=a,b=b):
                im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); m=h/2; d.rounded_rectangle((0,0,w-1,h-1),18,fill=(16,19,24,238),outline=(70,200,110,255) if on else (120,124,136,255),width=6); d.rounded_rectangle((40,m-48,136,m+48),12,outline=(236,236,232,255),width=7,fill=(40,160,84,255) if on else (30,34,42,255)); on and d.line([(62,m+2),(83,m+25),(117,m-28)],fill=(255,255,255,255),width=15,joint='curve'); d.text((178,m),a,font=font(64,'B7'),fill=(214,217,224,255) if not on else (180,184,194,255),anchor='lm'); on and d.text((w-48,m),b,font=font(fit(b,108,w*.50),'An'),fill=WHT+(255,),anchor='rm'); return pm(im)
            S=memo(('ck2',a,on,w,h),lambda on=on:mk(on))
            if t<t1: blit(F,S,x,Y,1+.05*math.exp(-u*9) if on else 1,0,clamp((t1-t)/.12))
    f.ts=ts; return f
def book(t_,col,w=430,h=560):
    def mk():
        im=Image.new('RGBA',(w+80,h+90),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rounded_rectangle((40,54,40+w,54+h),16,fill=200); im.putalpha(g.filter(ImageFilter.GaussianBlur(18))); q=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(q); d.rounded_rectangle((52,40,40+w+10,40+h),14,fill=(226,222,210,255)); d.rounded_rectangle((40,36,40+w,36+h),16,fill=col+(255,)); d.rectangle((40,36,92,36+h),fill=tuple(int(v*.66) for v in col)+(255,)); [d.ellipse((56,36+h*y-14,84,36+h*y+14),fill=(200,204,210,255)) for y in (.2,.5,.8)]; cx=40+(w+52)/2; L=t_.split('|'); [d.text((cx,36+h*.30+i*92),l,font=font(fit(l,92,w-110),'An'),fill=(252,250,244,255),anchor='mm') for i,l in enumerate(L)]
        for a,b in (((cx-90,36+h*.66),(cx-20,36+h*.58)),((cx+20,36+h*.60),(cx+96,36+h*.72))): d.line((a,b),fill=(252,250,244,255),width=7)
        for x,y in ((cx-100,36+h*.74),(cx,36+h*.76),(cx+70,36+h*.82)): d.ellipse((x-16,y-16,x+16,y+16),outline=(252,250,244,255),width=6)
        im.alpha_composite(q); return pm(im)
    return memo(('bk2',t_,col),mk)
def standings(t0,last='YOUR TEAM',t1=1e9,cx=960,cy=470,w=1180,tl=None):   # league table nobody can read except the last line
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        def mk():
            h=840; im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),16,fill=(19,21,27,245),outline=(70,74,84,255),width=4); d.text((50,62),'NFL STANDINGS',font=font(60,'An'),fill=WHT+(255,),anchor='lm'); d.text((w-50,64),'W  L',font=font(44,'B7'),fill=(150,154,164,255),anchor='rm'); r=np.random.default_rng(8)
            for i in range(9): y=130+i*62; d.rectangle((40,y,w-40,y+54),fill=(28,31,39,255) if i%2 else (24,26,33,255)); d.rounded_rectangle((70,y+17,70+int(r.integers(240,430)),y+37),8,fill=(92,97,110,255)); d.rounded_rectangle((w-180,y+17,w-130,y+37),8,fill=(92,97,110,255)); d.rounded_rectangle((w-106,y+17,w-62,y+37),8,fill=(92,97,110,255))
            return pm(im)
        e=1-ease(u/.35); blit(F,memo(('std',w),mk),cx,cy+120*e,1,0,clamp(u/.12)); q=t-(tl or t0+.3)
        if q>=0: k=1+.06*math.exp(-q*8); S=memo(('stl',last,w),lambda:(lambda im:(ImageDraw.Draw(im).rounded_rectangle((0,0,w+39,129),12,fill=(206,38,38,255)),ImageDraw.Draw(im).text((60,66),last,font=font(84,'An'),fill=(255,255,255,255),anchor='lm'),ImageDraw.Draw(im).text((w-10,66),'DEAD LAST',font=font(84,'An'),fill=(255,214,120,255),anchor='rm'),pm(im))[-1])(Image.new('RGBA',(w+40,130),(0,0,0,0)))); blit(F,S,cx,cy+345,k,0,clamp(q/.06))
    return f
def drafts(t0,dur,y=470,x0=170,x1=1750,a=1936,b=2015,t1=1e9,red=None):   # one tick per draft; red: [(year, time)]
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        p=eio(u/dur); n=b-a+1; m=int(p*n)
        for i in range(n): x=x0+(x1-x0)*i/(n-1); on=i<m; h=46 if (a+i)%10==0 else 30; rect(F,x-4,y-h,x+4,y+h,(206,210,218) if on else (58,62,72))
        for yr,x in ((a,x0),(b,x1)): blit(F,T(str(yr),84,WHT if yr==a or p>=1 else (110,114,124),'An'),x,y+110,1,0,clamp(u/.2))
    return f
def curves(t0,t1,x=300,y=170,w=1320,h=620,te=1e9):   # two lines: what teams pay for a pick, how good the player turns out. Shape only, no numbers
    q=np.linspace(0,1,160); pay=np.exp(-q*3.4)*.94+.03; good=.60-.34*q**.72
    def f(F,t):
        if t<t0 or t>=te: return
        u=t-t0; o=clamp(u/.2); rect(F,x,y,x+5,y+h,(196,200,208),o); rect(F,x,y+h-5,x+w,y+h,(196,200,208),o); blit(F,T('PICK 1',44,WHT,'B7',.06),x+10,y+h+44,1,0,o,0,.5); blit(F,T('END OF ROUND 1',44,(190,194,204),'B7',.06),x+w,y+h+44,1,0,o,1,.5)
        for c,V,q0,lab,lx,ly in ((ACC['h'],good,t1,'HOW GOOD HE TURNS OUT',.50,-.10),((255,120,60),pay,t0+.15,'WHAT TEAMS PAY',.17,-.05)):
            m=clamp((t-q0)/.8)
            if m>0: n=max(2,int(160*eio(m))); P=np.stack([x+q[:n]*w,y+h-V[:n]*h],1); cv2.polylines(F,[np.int32(P*16)],False,(8,8,10),20,cv2.LINE_AA,4); cv2.polylines(F,[np.int32(P*16)],False,bgr(c),12,cv2.LINE_AA,4); i=int(lx*159); m>.5 and blit(F,T(lab,54,c,'An',.02),x+lx*w+30,y+h-V[i]*h+ly*h,1,0,clamp((m-.5)/.2),0,.5)
    return f
def doorbtn(a,b,ta,tb,cy=470,pick=None,t1=1e9):   # two big choices
    def f(F,t):
        if t>=t1: return
        for i,(l,q,c) in enumerate(((a,ta,(46,160,88)),(b,tb,(214,60,44)))):
            if t<q: continue
            u=t-q
            def mk(l=l,c=c): w,h=780,420; im=Image.new('RGBA',(w+60,h+70),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rounded_rectangle((30,44,30+w,44+h),40,fill=190); im.putalpha(g.filter(ImageFilter.GaussianBlur(16))); d_=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(d_); d.rounded_rectangle((30,30,30+w,30+h),40,fill=tuple(int(v*.6) for v in c)+(255,)); d.rounded_rectangle((30,24,30+w,8+h),40,fill=c+(255,)); d.text((30+w/2,16+h/2),l,font=font(fit(l,230,w-90),'An'),fill=(255,255,252,255),anchor='mm'); im.alpha_composite(d_); return pm(im)
            e=back(u/.26); blit(F,memo(('db',l),mk),W/2+(-1 if i==0 else 1)*430,cy,.6+.4*e,0,clamp(u/.06))
    return f
