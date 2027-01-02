# G.py: the story graphics
from L import *
import json
ORD=[7,6,5,4,3,2,1]
NAME={7:'MICHAEL DYER',6:'TYRONE PROTHRO',5:'RYAN PERRILLOUX',4:'MARCUS LATTIMORE',3:'MAURICE CLARETT',2:'MARCUS DUPREE',1:'ERNIE DAVIS'}
INFO={7:'RUNNING BACK  /  AUBURN',6:'WIDE RECEIVER  /  ALABAMA',5:'QUARTERBACK  /  LSU',4:'RUNNING BACK  /  SOUTH CAROLINA',3:'RUNNING BACK  /  OHIO STATE',2:'RUNNING BACK  /  OKLAHOMA',1:'HALFBACK  /  SYRACUSE'}
#      photo, height, dx, flip, crop box, solid, head top offset
FIG={7:('dyclose',560,0,False,None,0),6:('prcut',500,0,False,None,1),5:('petenn',560,0,False,(.10,0,.66,1),0),4:('larun',580,0,False,None,0),3:('clcut',430,0,False,(.10,0,.80,.68),1),2:('dupoint',620,-26,False,(0,0,1,.90),0),1:('dacolor',590,0,False,(0,0,1,1),0)}
def fig(k,mode='',h=None,al=1.,gray=0.,glow=None,ng=0):
    gray=1. if k==1 else gray; n,h0,dx,fl,bx,so=FIG[k]; return cutspr(n,int(h or h0),None if ng else glow or ACC[k],fl,gray,bx,.20,mode,al,so)
LX=lambda k:174+(7-k)*262
def stagebg():   # the wall behind the lineup: a real stadium crowd at night, blurred and darkened
    def mk():
        a=cv2.resize(img('bryant'),(W+80,int((W+80)*9/16))); a=a[40:40+H+0]; a=cv2.copyMakeBorder(a,0,max(0,H-a.shape[0]),0,0,cv2.BORDER_REPLICATE)[:H]; g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); a=cv2.addWeighted(cv2.merge((g,g,g)),.55,a,.45,0); a=cv2.GaussianBlur(a,(0,0),9).astype(np.float32)*.42; y=np.linspace(0,1,H)[:,None,None]; a*=np.clip(1.15-1.25*np.abs(y-.32),.0,1); a+=np.array((26,21,19),np.float32)*np.clip(1.25-abs(y-.45)*1.6,.2,1.2); fl=np.clip((y-.80)/.20,0,1); a=a*(1-.35*fl); r=np.random.default_rng(1); a+=r.normal(0,1.6,(H,W+80,1)); return a.clip(0,255).astype(np.uint8)
    return memo(('stg',),mk)
def beam(k):   # light cone, added on top
    def mk():
        w,h=460,H; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); c=np.abs(xx-w/2)/(40+yy*.155); b=np.clip(1-c**2.2,0,1)*(1-.62*yy/h)*.42; b=b*np.clip((925-yy)/50,0,1); e=np.exp(-(((xx-w/2)/150)**2+((yy-905)/26)**2))*.55; a=np.array(bgr(ACC[k]),np.float32)*.55+110; return ((b+e)[...,None]*a).clip(0,255).astype(np.uint8)
    return memo(('beam',k),mk)
class Lineup:   # on: {k: time it lights up}, done: {k: time it goes dark with its NFL games}, focus: camera pushes toward that figure
    def __init__(s,on={},done={},face={},sweep=None,focus=None,names=True,z=(1.,1.05),f0=0,games={},alloff=None,rim=1.,revealall=None): s.__dict__.update({a:b for a,b in locals().items() if a!='s'})
    def __call__(s,F,t,u,d):
        B=stagebg(); x=int(40+20*math.sin(t*.2)); F[:]=B[:,x:x+W]
        for k in ORD:
            X=LX(k); n,h,dx,*_=FIG[k]; base=838; on=s.on.get(k); dn=s.done.get(k); a=clamp((t-on)/.22) if on is not None else 0.; fl=1.
            if on is not None and 0<=t-on<.35: fl=.55+.45*abs(math.sin((t-on)*48))   # lamp flicker
            b=clamp((t-dn)/.4) if dn is not None else 0.
            if s.sweep: q=s.sweep(t); a=max(0,1-abs(q-(7-k))/.62); fl=1
            if a>0 and b<1: blitadd(F,beam(k),X,H/2-77,a*fl*(1-b))
            S=fig(k,'sil')
            face=s.face.get(k)
            if dn is not None: blit(F,fig(k,al=1.,gray=1.,ng=1),X+dx,base,1,0,1,.5,1); L=fig(k); (b<1) and blit(F,L,X+dx,base,1,0,1-b,.5,1); G_=memo(('dk',k),lambda:(lambda q:np.dstack([(q[...,:3]*0).astype(np.uint8),(q[...,3]*.62).astype(np.uint8)]))(fig(k,al=1.,gray=1.,ng=1))); blit(F,G_,X+dx,base,1,0,b,.5,1)
            else:
                blit(F,S,X+dx,base,1,0,1 if s.rim>=1 else s.rim+(1-s.rim)*a,.5,1)
                if face is not None and t>=face: blit(F,fig(k),X+dx,base,1,0,clamp((t-face)/.18)*fl,.5,1)
            # floor plate: number, then name and games
            lit=(face is not None and t>=face) or dn is not None; c=ACC[k] if (lit and b<.5) or a>.5 else (120,118,114); blit(F,T(str(k),46,c,'An',sh=.4),X,884)
            if s.names and lit:
                nm=NAME[k].split(' ')[1]; v=1 if dn is not None else clamp((t-face)/.3); blit(F,T(nm,36,WHT if b<.5 else (150,148,144),'B7',.06),X,928,1,0,v)
            g=s.games.get(k)
            if g:
                txt,tg=g; vis=clamp((t-tg)/.12)
                if vis: hot=k==2; blit(F,T(txt,30 if not hot else 40,GLD if hot else (228,76,70),'B8',.06),X,966 if not hot else 969,1+.5*(1-ease((t-tg)/.18)),0,vis)
        p=u/max(d,.1); z=s.z[0]+(s.z[1]-s.z[0])*eio(p); cx=W/2; cy=H*.93
        if s.focus: k,tf,zz=s.focus; q=eio((t-tf)/max(.4,(s.f0 or d)-(tf-(t-u)))); z=z+(zz-z)*q; cx=W/2+(LX(k)-W/2)*q*1.0
        if abs(z-1)>.001: M=np.float32([[z,0,W/2-cx*z],[0,z,cy-cy*z]]); M[0,2]=min(0,max(W-W*z,M[0,2])); M[1,2]=min(0,max(H-H*z,M[1,2])); F[:]=cv2.warpAffine(F,M,(W,H),flags=cv2.INTER_LINEAR)
class Title:   # chapter card
    def __init__(s,k,n,h=960,cx=1440,flip=False,gray=0.,box_=None,solid=0,by=1085): s.__dict__.update({a:b for a,b in locals().items() if a!='s'})
    def __call__(s,F,t,u,d):
        k=s.k; Room(k)(F,t,u,d); e=ease(u/.5); c=ACC[k]; tint(F,c,.05); blit(F,T(str(k),880,tuple(int(v*.50) for v in c),'An',sh=0,out=5),470-26*u,560,1.0,0,.8*clamp(u/.25)); blit(F,cutspr(s.n,s.h,c,s.flip,s.gray,s.box_,.10,solid=s.solid),s.cx+190*(1-e)-10*u,s.by,1+.012*u,0,clamp(u/.16),.5,1); a,b=NAME[k].split(' ')
        label('NUMBER %d'%k,130,300,t-u+.10,k,40)(F,t); words(a,150,130,432,t-u+.14,WHT)(F,t); words(b,fit(b,250,1010),130,632,t-u+.22,c)(F,t); label(INFO[k],130,790,t-u+.40,k,36)(F,t)
        if u<.10: flash(F,.35*(1-u/.10))
# ---------- map of the country (real state shapes)
def statemap():
    def mk():
        J=json.load(open(D+'states-albers-10m.json')); tr=J['transform']; A=[]
        for arc in J['arcs']:
            x=y=0; p=[]
            for dx,dy in arc: x+=dx; y+=dy; p.append((x*tr['scale'][0]+tr['translate'][0],y*tr['scale'][1]+tr['translate'][1]))
            A.append(p)
        P=[]
        for g in J['objects']['states']['geometries']:
            polys=g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]
            for poly in polys:
                r=[]
                for i in poly[0]: a=A[i] if i>=0 else A[~i][::-1]; r+=a[1:] if r else a
                P.append((g['properties']['name'],r))
        return P
    return memo(('st_',),mk)
def usmap(k,x0,y0,z,hl=()):   # z: scale; (x0,y0): map point at the centre of the screen
    def mk():
        im=Image.new('RGB',(W+80,H+60),(16,17,22)); d=ImageDraw.Draw(im); 
        for n,r in statemap():
            q=[((x-x0)*z+W/2+40,(y-y0)*z+H/2+30) for x,y in r]; c=ACC[k]; d.polygon(q,fill=tuple(int(v*.34+14) for v in c) if n in hl else (32,34,42)); d.line(q+[q[0]],fill=(78,80,92),width=3)
        a=np.asarray(im)[...,::-1].astype(np.float32); yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32); v=np.clip(1.12-.62*np.hypot((xx-W*.52)/W,(yy-H*.45)/H),0,1); a=a*v[...,None]; a+=np.random.default_rng(2).normal(0,1.6,a.shape[:2])[...,None]; return a.clip(0,255).astype(np.uint8)
    return memo(('map',k,x0,y0,z,hl),mk)
class Map:
    def __init__(s,k,c,z,hl=(),drift=(30,12)): s.__dict__.update({a:b for a,b in locals().items() if a!='s'})
    def pt(s,x,y): return ((x-s.c[0])*s.z+W/2,(y-s.c[1])*s.z+H/2)
    def __call__(s,F,t,u,d): F[:]=usmap(s.k,*s.c,s.z,s.hl)[30:30+H,40:40+W]
PLACE=dict(auburn=(697.6,433.6),jonesboro=(594.6,367.9),louisville=(678.5,306.5),norman=(471.6,384.5),philms=(628.4,436),columbus=(720.9,260),denver=(342.9,273.9))
def pin(p,t0,name,k,side=1,sub=None,t1=1e9,dead=None):
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        x,y=p; c=ACC[k] if dead is None or t<dead else (120,120,126); r=1+(u%1.4)/1.4; q=int(16*back(u/.3)); 
        if dead is None or t<dead: cv2.circle(F,(int(x),int(y)),int(18*r+6),bgr(tuple(int(v*(1.7-r*.8)*.6) for v in c)),3,cv2.LINE_AA)
        cv2.circle(F,(int(x),int(y)),max(1,q)+5,(0,0,0),-1,cv2.LINE_AA); cv2.circle(F,(int(x),int(y)),max(1,q),bgr(c),-1,cv2.LINE_AA); S=T(name,58,WHT if dead is None or t<dead else (150,150,156),'An',.01); blit(F,S,x+34*side,y-(16 if sub else 0),1,0,clamp(u/.2),0 if side>0 else 1,.5)
        if sub: blit(F,T(sub,32,c,'B7',.08),x+44*side,y+40,1,0,clamp((u-.15)/.2),0 if side>0 else 1,.5)
    return f
def cross(cx,cy,r,t0,col=RED,th=16):
    def f(F,t):
        a=ease((t-t0)/.13); b=ease((t-t0-.13)/.13)
        if t<t0: return
        for q,(x0,y0,x1,y1) in ((a,(cx-r,cy-r,cx+r,cy+r)),(b,(cx+r,cy-r,cx-r,cy+r))):
            if q>0: line(F,(x0,y0),(x0+(x1-x0)*q,y0+(y1-y0)*q),(10,10,12),th+8); line(F,(x0,y0),(x0+(x1-x0)*q,y0+(y1-y0)*q),col,th)
    return f
# ---------- night road with police lights
def Road(stop=None,off=None,rev=False,car=True):
    def f(F,t,u,d):
        F[:]=(20,14,12); hz=430; v=(-1 if rev else 1)*26; pos=u*v if stop is None or t<stop else (stop-(t-u))*v+ (v*.9)*(1-math.exp(-(t-stop)*2.2))/2.2*1.0
        g=memo(('sky',),lambda:(lambda y:np.repeat((np.array((52,34,26),np.float32)*(1-np.abs(y-hz)/hz*.9).clip(0,1)[:,None,None]).astype(np.uint8),W,1))(np.arange(hz,dtype=np.float32))); F[:hz]=g
        r=np.random.default_rng(4)
        for i in range(60): x,y,s=r.integers(0,W),hz-int(abs(r.normal(0,16)))-4,int(r.integers(1,4)); cv2.circle(F,(int(x),int(y)),s,(90,170,220) if i%3 else (190,200,210),-1,cv2.LINE_AA)
        cv2.fillPoly(F,[np.int32([(W/2-30,hz),(W/2+30,hz),(W+640,H),(-640,H)])],(34,30,30)); cv2.line(F,(int(W/2-28),hz),(-560,H),(120,130,140),6,cv2.LINE_AA); cv2.line(F,(int(W/2+28),hz),(W+560,H),(120,130,140),6,cv2.LINE_AA)
        for i in range(26):
            z=((i*9-pos)%234)+5; z2=z+4.2; y,y2=hz+3100/z,hz+3100/z2
            if y2<H+20: w,w2=95/z*7,95/z2*7; cv2.fillPoly(F,[np.int32([(W/2-w,min(y,H+400)),(W/2+w,min(y,H+400)),(W/2+w2,y2),(W/2-w2,y2)])],(150,200,215),cv2.LINE_AA)
        for i in range(12):   # street lamps passing
            z=((i*21-pos)%252)+7; x=9200/z; y=hz-2600/z; b=clamp(30/z+.2); 
            for sg in (-1,1):
                X=W/2+sg*(x+30)
                if -100<X<W+100 and y>-200: cv2.line(F,(int(X),int(hz+3100/z*.55)),(int(X),int(y)),(50,48,48),max(1,int(26/z*3)),cv2.LINE_AA); S=memo(('lamp',),lambda:(lambda g:np.dstack([g*110,g*190,g*235]).clip(0,255).astype(np.uint8))(np.exp(-(((np.mgrid[0:160,0:160][0]-80)**2+(np.mgrid[0:160,0:160][1]-80)**2)**.5)/19.))); blitadd(F,S,X,y,b)
        if car:   # tail lights ahead
            sh=5*math.sin(t*3.1); y=640+3*math.sin(t*7); x=W/2+110+sh; S=box(330,150,34,(13,13,17),255); blit(F,S,x,y); blit(F,box(230,66,22,(24,26,34),255),x,y-58); 
            G2=memo(('tail',),lambda:(lambda g:np.dstack([g*40,g*36,g*255]).clip(0,255).astype(np.uint8))(np.exp(-(((np.mgrid[0:220,0:220][0]-110)**2+(np.mgrid[0:220,0:220][1]-110)**2)**.5)/22.)))
            br=1. if stop is not None and t>stop-.3 else .62
            for sx in (-125,125): blitadd(F,G2,x+sx,y+4,br); rect(F,x+sx-34,y-8,x+sx+34,y+14,(255,70,60))
        if off is None or t<off:
            p=(t*2.6)%1; R=clamp(math.sin(p*math.pi*2)*1.6); B=clamp(-math.sin(p*math.pi*2)*1.6); k=memo(('gl',),lambda:(lambda x:np.repeat(np.repeat(np.clip(1-x/900,0,1)[None]**1.7,H,0)[...,None],3,2))(np.arange(W,dtype=np.float32)))
            cv2.add(F,(k*np.array((40,30,230),np.float32)*.62*R).astype(np.uint8),F); cv2.add(F,(k[:,::-1]*np.array((255,90,30),np.float32)*.62*B).astype(np.uint8),F)
        y=np.clip((np.arange(H)-(H-300))/300,0,1); cv2.multiply(F,memo(('rv',),lambda:np.repeat(np.repeat(((1-.6*y)*255).astype(np.uint8)[:,None,None],W,1),3,2)),F,1/255.)
    return f
# ---------- calendar page
def calpage(mon,day,yr,k,w=520):
    def mk():
        h=int(w*1.12); im=Image.fromarray(paper(w,h,day)[...,::-1]).convert('RGBA'); d=ImageDraw.Draw(im); d.rectangle((0,0,w,int(h*.24)),fill=(ACC[k] if k!=1 else (58,55,50))+(255,)); d.text((w/2,h*.125),mon,font=font(w*.17,'An'),fill=(250,248,242) if sum(ACC[k])<430 else (30,26,20),anchor='mm'); d.text((w/2,h*.575),str(day),font=font(w*.56,'An'),fill=(24,24,28),anchor='mm'); d.text((w/2,h*.925),str(yr),font=font(w*.10,'B7'),fill=(90,86,78),anchor='mm')
        for x in (.22,.78): d.ellipse((w*x-13,8,w*x+13,34),fill=(20,20,24))
        q=Image.new('RGBA',(w+80,h+80),(0,0,0,0)); g=Image.new('L',q.size,0); ImageDraw.Draw(g).rectangle((40,52,40+w,52+h),fill=190); q.putalpha(g.filter(ImageFilter.GaussianBlur(16))); q.alpha_composite(im,(40,40)); return pm(q)
    return memo(('cal',mon,day,yr,k,w),mk)
def calflip(pages,cx,cy,times,k,w=520,rot=-3):   # pages tear away one after another
    def f(F,t):
        i=max([j for j,x in enumerate(times) if t>=x] or [-1])
        if i<0: return
        u=t-times[i]
        if i==0: blit(F,calpage(*pages[0],k,w),cx,cy-300*(1-ease(u/.4)),1,rot,clamp(u/.15)); return
        blit(F,calpage(*pages[i],k,w),cx,cy,1,rot)
        if u<.30: q=ease(u/.30); blit(F,calpage(*pages[i-1],k,w),cx+260*q,cy-420*q*q+120*q,1-.1*q,rot+26*q,1-q**3)
    return f
# ---------- papers
def sheet(w,h,draw,key,seed=5,tone=(236,230,214)):
    def mk():
        im=Image.fromarray(paper(w,h,seed,tone)[...,::-1]).convert('RGBA'); draw(ImageDraw.Draw(im),w,h,im); q=Image.new('RGBA',(w+120,h+120),(0,0,0,0)); g=Image.new('L',q.size,0); ImageDraw.Draw(g).rectangle((60,76,60+w,76+h),fill=200); q.putalpha(g.filter(ImageFilter.GaussianBlur(22))); q.alpha_composite(im,(60,60)); return pm(q)
    return memo(('sh',key),mk)
def greek(d,x,y,w,n,gap=26,col=(140,134,120),seed=1,th=9):   # lines standing in for body text
    r=np.random.default_rng(seed)
    for i in range(n):
        X=x; e=x+w*(1 if i<n-1 else .55)
        while X<e-20: L=min(e-X,r.integers(30,120)); d.rounded_rectangle((X,y+i*gap,X+L,y+i*gap+th),4,fill=col); X+=L+12
def contract(team,yrs,amt,k=2,who='MARCUS DUPREE'):
    def dr(d,w,h,im):
        d.text((w/2,78),'PLAYER CONTRACT',font=font(60,'O6'),fill=(34,32,30),anchor='mm'); d.line((70,122,w-70,122),fill=(60,56,50),width=4); d.text((76,176),'PLAYER',font=font(28,'B7'),fill=(120,112,98)); d.text((76,214),who,font=font(46,'Se'),fill=(26,26,30)); d.text((76,276),'TEAM',font=font(28,'B7'),fill=(120,112,98)); d.text((76,314),team,font=font(46,'Se'),fill=(26,26,30)); d.text((76,376),'LENGTH',font=font(28,'B7'),fill=(120,112,98)); d.text((76,414),yrs,font=font(46,'Se'),fill=(26,26,30)); greek(d,76,500,w-152,3); greek(d,76,h-190,w-152,2,seed=4); d.line((76,h-70,w*.5,h-70),fill=(60,56,50),width=3); d.line((w*.58,h-70,w-76,h-70),fill=(60,56,50),width=3)
    return sheet(760,900,dr,('ct',team,yrs,who),9)
def sign(x,y,t0,col=(30,50,140),s=1.):   # pen signature
    q=np.linspace(0,1,160); X=x+s*(300*q+26*np.sin(q*30)); Y=y+s*(-26*np.sin(q*17)*np.exp(-q*1.2)-16*np.sin(q*46)*(1-q))
    def f(F,t):
        u=clamp((t-t0)/.7)
        if u>0: cv2.polylines(F,[np.int32(np.stack([X,Y],1)[:max(2,int(160*u))]*16)],False,bgr(col),5,cv2.LINE_AA,4)
    return f
def courtdoc(title,sub,key):
    def dr(d,w,h,im):
        d.text((w/2,90),'UNITED STATES COURTS',font=font(40,'O6'),fill=(60,56,50),anchor='mm'); d.line((90,130,w-90,130),fill=(60,56,50),width=4); d.text((w/2,215),title,font=font(92,'O6'),fill=(24,24,28),anchor='mm'); d.text((w/2,292),sub,font=font(38,'Se'),fill=(70,66,60),anchor='mm'); greek(d,90,370,w-180,13,seed=8)
    return sheet(1000,800,dr,('cd',key),12)
def report(lines,key,head='REPORT',w=900,h=700):
    def dr(d,w,h,im): d.text((70,78),head,font=font(56,'O6'),fill=(34,32,30),anchor='lm'); d.line((70,122,w-70,122),fill=(60,56,50),width=4); greek(d,70,h-120,w-140,3,seed=3)
    return sheet(w,h,dr,('rp',key,head,w,h),21)
def bignum(k,n,cx,cy,t0,s=760,col=None,t1=1e9):
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        blit(F,T(str(n),s,col or ACC[k],'An',glow=tuple(int(v*.55) for v in (col or ACC[k]))),cx,cy,1+1.0*(1-ease(u/.16))+.01*u,0,clamp(u/.06)*clamp((t1-t)/.12))
    f.hit=t0+.1; return f
def slots(t0,vals,k):   # three cards, face down until their number comes up. vals: [(number, time or None)]
    def f(F,t):
        for i,(n,tn) in enumerate(vals):
            u=t-t0-.13*i
            if u<0: continue
            x=560+400*i; e=back(u/.35); op=tn is not None and t>=tn; blit(F,box(330,470,22,(28,28,36) if not op else ACC[k],255,(110,108,120) if not op else WHT,4,14),x,450,.6+.4*e,0,clamp(u/.12))
            if op: v=t-tn; blit(F,T(str(n),330,INK,'An',sh=0),x,450,1+.6*(1-ease(v/.16)))
            else: blit(F,T('?',260,(92,92,106),'An',sh=0),x,450,.6+.4*e,0,clamp(u/.12))
    return f
def scoreboard(a,sa,b,sb,ca,cb,t0,cx=960,cy=430,q='4TH',clk=None,w=1240,off=None,lab=None):   # stadium scoreboard
    def f(F,t):
        u=t-t0
        if u<0: return
        k=1. if off is None or t<off else max(0,(1-(t-off)/.5))*(.4+.6*(int((t-off)*22)%2)); y=cy-60*(1-ease(u/.4)); blit(F,box(w,430,18,(15,16,20),255,(74,74,84),6,20),cx,y,1,0,clamp(u/.15))
        if k<=0: return
        for sd,(n,sc,c) in ((-1,(a,sa,ca)),(1,(b,sb,cb))): blit(F,T(n,fit(n,64,360),c,'An',.03,sh=0),cx+sd*w*.30,y-120,1,0,k); blit(F,T(str(sc),210,(255,206,84),'An',sh=0,glow=(150,90,10)),cx+sd*w*.30,y+50,1,0,k)
        blit(F,T(q,56,WHT,'B8',.06,sh=0),cx,y-40,1,0,k); clk and blit(F,T(clk,78,(255,206,84),'An',sh=0),cx,y+50,1,0,k); lab and blit(F,T(lab,34,(170,168,164),'B7',.12,sh=0),cx,y+175,1,0,k)
    return f
def ligs(t0,ts,cx=1300,cy=440):   # four ligaments, three snap
    def f(F,t):
        for i in range(4):
            u=t-t0-.08*i
            if u<0: continue
            x=cx-270+180*i; sn=i<3 and t>=ts+i*.22; c=(120,196,240) if not sn else RED; h=310
            if not sn: rect(F,x-26,cy-h/2,x+26,cy-h/2+h*ease(u/.3),c)
            else:
                v=t-ts-i*.22; g=34*ease(v/.12)
                for sg in (-1,1): P=np.int32([(x-26,cy+sg*h/2),(x+26,cy+sg*h/2),(x+26,cy+sg*(g+18)),(x+9,cy+sg*(g-6)),(x-6,cy+sg*(g+20)),(x-26,cy+sg*(g-2))]); cv2.fillPoly(F,[P],bgr(c),cv2.LINE_AA)
    return f
def bone(on):   # one leg, drawn like an x-ray: thigh bone, shin bones, kneecap
    def mk():
        m=np.zeros((760,360),np.float32); L=lambda a,b,t,v=.62: cv2.line(m,a,b,v,t,cv2.LINE_AA); C=lambda c,r,v=.62: cv2.circle(m,c,r,v,-1,cv2.LINE_AA)
        P=np.int32([(140,20),(196,20),(200,220),(236,316),(228,356),(182,362),(132,356),(118,316),(140,220)]); cv2.fillPoly(m,[P],.62,cv2.LINE_AA); C((144,336),32); C((212,336),32)
        P=np.int32([(120,398),(236,398),(234,430),(202,480),(196,740),(154,740),(150,480),(122,430)]); cv2.fillPoly(m,[P],.62,cv2.LINE_AA); L((246,440),(236,740),20,.5); C((246,436),17,.5); C((180,322),40,.86)
        e=cv2.GaussianBlur(m,(0,0),3); ed=np.clip(m-cv2.GaussianBlur(m,(0,0),11),0,1); g1=cv2.GaussianBlur(m,(0,0),26)*.5; flesh=np.zeros_like(m); cv2.fillPoly(flesh,[np.int32([(70,0),(290,0),(276,240),(284,360),(272,500),(262,760),(108,760),(92,500),(82,360),(92,240)])],.16); flesh=cv2.GaussianBlur(flesh,(0,0),12); v=np.clip(e*.62+ed*1.3+flesh+g1*.25,0,1); c=np.array(bgr((150,205,245) if not on else (250,120,110)),np.float32); return np.dstack([v[...,None]*c,np.clip(v*1.2,0,1)*235]).clip(0,255).astype(np.uint8)
    return memo(('bone',on),mk)
def knees(tL,tR,cx=1320,cy=430):   # two knees: which one, which year
    def f(F,t):
        for i,(t0,x,n,y) in enumerate(((tL,cx-215,'LEFT KNEE','2011'),(tR,cx+215,'RIGHT KNEE','2012'))):
            on=t>=t0; S=bone(on); S=S if i else memo(('bf',on),lambda:S[:,::-1].copy()); ky=cy-20
            blit(F,S,x,cy,1.0)
            if on:
                v=t-t0; r=62+100*ease(v/.6); v<.6 and cv2.circle(F,(int(x),ky),int(r),bgr(tuple(int(q*(1-v/.6)) for q in RED)),6,cv2.LINE_AA); cv2.circle(F,(int(x),ky),int(70+4*math.sin(t*5)),bgr(RED),8,cv2.LINE_AA); blit(F,T(n,54,WHT,'An',.02),x,cy+400,1,0,clamp(v/.12)); blit(F,T(y,40,(230,120,112),'B7',.1),x,cy+455,1,0,clamp(v/.12))
    return f
def pct(v1,t0,dur,cx,cy,r,col,lab=None):   # ring that fills to a percent
    def f(F,t):
        u=t-t0
        if u<0: return
        v=v1*ease(u/dur); cv2.circle(F,(cx,cy),r,bgr((56,60,72)),34,cv2.LINE_AA); cv2.ellipse(F,(cx,cy),(r,r),-90,0,3.6*v,bgr(col),34,cv2.LINE_AA); blit(F,T(f'{v:.0f}%',int(r*.92),WHT,'An'),cx,cy); lab and blit(F,T(lab,36,(196,200,210),'B7',.1),cx,cy+r+66)
    return f
def progress(x,y,w,t0,dur,col,lab,marks=()):
    def f(F,t):
        u=(t-t0)/dur
        if u<0: return
        rect(F,x,y-9,x+w,y+9,(58,62,74)); rect(F,x,y-9,x+w*clamp(u),y+9,col); cv2.circle(F,(int(x+w*clamp(u)),y),18,bgr(col),-1,cv2.LINE_AA); blit(F,T(lab,44,WHT,'B7',.08),x-pads(44),y-62,1,0,1,0)
        for p,n in marks: blit(F,T(n,34,(176,180,190),'B7',.06),x+w*p,y+52,1,0,1)
    return f
def doors(t0,items,cx=960,cy=430):   # items: (label, sub, time tried, 'shut'/'open')
    def f(F,t):
        n=len(items)
        for i,(nm,sub,tt,res) in enumerate(items):
            u=t-t0-.12*i
            if u<0: continue
            x=cx+(i-(n-1)/2)*470; w,h=300,500; e=ease(u/.35); y=cy+80*(1-e); done=t>=tt; op=clamp((t-tt)/.55) if done and res=='open' else 0
            blit(F,box(w+44,h+36,8,(54,48,44),255,None,0,16),x,y,1,0,e)
            if op: 
                g=memo(('dg',),lambda:(lambda yy,xx:np.dstack([(70+80*(yy/500))*1.,(150+60*(yy/500)),(235+20*(yy/500))]).clip(0,255).astype(np.uint8))(*np.mgrid[0:500,0:300].astype(np.float32))); X0,Y0=int(x-w/2),int(y-h/2); F[Y0:Y0+h,X0:X0+w]=cv2.addWeighted(F[Y0:Y0+h,X0:X0+w],1-op,g,op,0)
            ww=w*(1-.78*eio(op)); P=np.int32([(x-w/2,y-h/2),(x-w/2+ww,y-h/2+30*op),(x-w/2+ww,y+h/2+22*op),(x-w/2,y+h/2)]); col=(112,72,44) if not (done and res=='shut') else (62,54,52); cv2.fillPoly(F,[P],bgr(col),cv2.LINE_AA)
            for a,b in ((.10,.44),(.54,.92)): Q=np.int32([(x-w/2+ww*.13,y-h/2+h*a+4*op),(x-w/2+ww*.87,y-h/2+h*a+18*op),(x-w/2+ww*.87,y-h/2+h*b+18*op),(x-w/2+ww*.13,y-h/2+h*b+4*op)]); cv2.polylines(F,[Q],True,bgr(tuple(int(v*.6) for v in col)),7,cv2.LINE_AA)
            cv2.circle(F,(int(x-w/2+ww*.88),int(y+14)),13,bgr((222,184,96)),-1,cv2.LINE_AA); blit(F,T(nm,60,WHT if not(done and res=='shut') else (150,148,146),'An',.02),x,y+h/2+72,1,0,e); done and blit(F,T(sub,36,(228,84,74) if res=='shut' else GLD,'B7',.05),x,y+h/2+130,1,0,clamp((t-tt)/.2)); 
            if done and res=='shut': cross(x,y,78,tt,RED,18)(F,t)
    return f
def yards(t0,n,yd,k,cx=960,cy=520):   # jumps of yd yards along a strip of field
    def f(F,t):
        u=t-t0
        if u<0: return
        x0,x1=150,1770; y0,y1=cy-150,cy+150; rect(F,x0,y0,x1,y1,(34,74,44)); p=(x1-x0)/(n*yd)
        for i in range(0,int(n*yd)+1,5): X=x0+i*p; rect(F,X-2,y0,X+2,y1,(196,206,196),.8 if i%10==0 else .35); 
        for i in range(10,int(n*yd),10): blit(F,T(str(i),46,(212,220,212),'O6',sh=0),x0+i*p,y1-40,1,0,.8)
        for i in range(n):
            v=clamp((u-.30*i)/.28)
            if v<=0: break
            a,b=x0+i*yd*p,x0+(i+1)*yd*p; q=np.linspace(0,v,40); X=a+(b-a)*q; Y=y0+40-np.sin(q*math.pi)*170+0; cv2.polylines(F,[np.int32(np.stack([X,Y],1)*16)],False,(0,0,0),20,cv2.LINE_AA,4); cv2.polylines(F,[np.int32(np.stack([X,Y],1)*16)],False,bgr(ACC[k]),12,cv2.LINE_AA,4); cv2.circle(F,(int(X[-1]),int(Y[-1])),17,bgr(WHT),-1,cv2.LINE_AA)
            if v>=1: blit(F,T('14',74,WHT,'An'),(a+b)/2,y0-190,back((u-.30*i-.28)/.2))
    return f
def printspr(n,h,box_=None,gray=0.,bd=16,sepia=0):   # photo print with a white edge and shadow
    def mk():
        a=img(n); 
        if box_: a=a[int(box_[1]*a.shape[0]):int(box_[3]*a.shape[0]),int(box_[0]*a.shape[1]):int(box_[2]*a.shape[1])]
        a=cv2.resize(a,(round(h*a.shape[1]/a.shape[0]),h),interpolation=cv2.INTER_AREA)
        if gray: g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); a=cv2.addWeighted(cv2.merge((g,g,g)),gray,a,1-gray,0)
        a=cv2.copyMakeBorder(a,bd,bd,bd,bd,cv2.BORDER_CONSTANT,value=(232,238,242)); H_,W_=a.shape[:2]; q=Image.new('RGBA',(W_+100,H_+100),(0,0,0,0)); g=Image.new('L',q.size,0); ImageDraw.Draw(g).rectangle((50,64,50+W_,64+H_),fill=200); q.putalpha(g.filter(ImageFilter.GaussianBlur(18))); q.alpha_composite(Image.fromarray(a[...,::-1]).convert('RGBA'),(50,50)); return pm(q)
    return memo(('pr',n,h,box_,gray,bd),mk)
def magazine():
    def dr(d,w,h,im):
        d.text((70,70),'The Saturday Evening Post',font=font(46,'Se'),fill=(50,46,42),anchor='lm'); d.text((w-70,70),'March 30, 1963',font=font(38,'Se'),fill=(90,84,76),anchor='rm'); d.line((70,108,w-70,108),fill=(60,56,50),width=4); d.text((w/2,250),'"I\'m Not Unlucky"',font=font(150,'Se'),fill=(20,20,24),anchor='mm'); d.text((w/2,368),'By ERNIE DAVIS',font=font(50,'O6'),fill=(70,64,56),anchor='mm'); p=cv2.cvtColor(img('dahelm'),cv2.COLOR_BGR2GRAY); p=cv2.resize(p[:,500:1900],(560,470)); im.paste(Image.fromarray(p).convert('RGBA'),(70,440)); greek(d,680,446,390,18,seed=2); greek(d,1110,446,390,18,seed=3); d.text((w-70,h-28),'page recreated for this video',font=font(24,'B6'),fill=(130,122,110),anchor='rm')
    return sheet(1570,960,dr,('mag',),33,(232,224,204))
def Spot(t0,who='da45',crowd=True,far=False,on2=None):   # dark stadium, one light
    def f(F,t,u,d):
        B=memo(('spb',),lambda:(lambda a:(cv2.GaussianBlur(cv2.merge([cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)]*3),(0,0),2).astype(np.float32)*.16).astype(np.uint8))(cv2.resize(img('bryant'),(W+60,int((W+60)*9/16)))[20:20+H])); x=int(30+18*math.sin(t*.3)); F[:]=B[:,x:x+W]; g=np.arange(H,dtype=np.float32); fl=memo(('spf',),lambda:np.repeat(np.repeat((np.clip((g-690)/300,0,1)*26).astype(np.uint8)[:,None,None],W,1),3,2)); cv2.add(F,fl,F)
        if t>=t0:
            v=t-t0; a=1. if v>.4 else .5+.5*abs(math.sin(v*44)); c=memo(('cone',far),lambda:cone(far)); cv2.add(F,cv2.convertScaleAbs(c,alpha=a),F)
            if not far: S=fig(1,'sil',h=620,glow=(255,248,230)); blit(F,S,960,935,1+.01*v,0,clamp(v/.25)*a,.5,1)
            else: blit(F,fig(1,'sil',h=330,glow=(255,248,230)),960,905,1,0,clamp(v/.2),.5,1)
        if crowd:   # flashbulbs
            i=int(t*30)
            for j in range(4 if t>=t0+.3 else 1):
                r=np.random.default_rng(i//3*7+j); X,Y=r.integers(0,W),r.integers(230,560); S=memo(('fb',),lambda:(lambda q:np.dstack([q*255]*3).clip(0,255).astype(np.uint8))(np.exp(-(((np.mgrid[0:90,0:90][0]-45)**2+(np.mgrid[0:90,0:90][1]-45)**2)**.5)/6.5))); blitadd(F,S,X,Y,(1-(i%3)/3)*.9)
    return f
def cone(far):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); s=.42 if far else 1.; x0,y0=1180,-60; y1=905; cx=x0+(960-x0)*(yy-y0)/(y1-y0); w=(16+(yy-y0)/(y1-y0)*330*s); b=np.clip(1-np.abs((xx-cx)/w)**2.4,0,1)*np.clip((y1+30-yy)/60,0,1)*(.34-.12*yy/H); e=np.exp(-(((xx-960)/(330*s))**2+((yy-905)/(46*s+8))**2)**2)*.62; return ((b+e)[...,None]*np.array((205,228,240),np.float32)).clip(0,255).astype(np.uint8)
def jersey45(cx,cy,t0,k=1):
    def mk():
        im=Image.new('RGBA',(1300,1200),(0,0,0,0)); d=ImageDraw.Draw(im); b=(74,44,28,255); P=[(400,120),(520,90),(650,140),(780,90),(900,120),(1180,300),(1060,560),(930,490),(930,1110),(370,1110),(370,490),(240,560),(120,300)]; d.polygon(P,fill=b); d.line(P+[P[0]],fill=(48,28,18,255),width=8); d.arc((520,40,780,200),0,180,fill=(236,232,222,255),width=16)
        for i,c in enumerate(((236,232,222,255),(222,92,34,255),(236,232,222,255))):
            o=i*30; d.line((160+o*.55,385-o*1.0+60,300+o*.35,470-o*1.25+60),fill=c,width=17); d.line((1140-o*.55,385-o*1.0+60,1000-o*.35,470-o*1.25+60),fill=c,width=17)
        d.text((650,680),'45',font=font(520,'O6'),fill=(240,236,226,255),anchor='mm'); return pm(im.resize((910,840),Image.LANCZOS))
    return spr(memo(('j45',),mk),cx,cy,t0,dy=40,z=(1,1.05),d=5)
def depth(t0,t1,t2,k):   # depth chart: the starter graduates, the open spot blinks
    def f(F,t):
        u=t-t0
        if u<0: return
        x=1330; blit(F,box(800,470,14,(22,22,30),240,(88,86,100),3,16),x,440,1,0,clamp(u/.2)); blit(F,T('LSU DEPTH CHART  /  2008',42,(188,184,196),'B7',.08,sh=0),x,262)
        for i,n in enumerate(('FLYNN','PERRILLOUX')):
            y=385+150*i; go=i==0 and t>=t1; e=ease((t-t1)/.5) if go else 0; up=ease((t-t2)/.5) if i==1 and t>=t2 else 0; yy=y-150*up; c=ACC[k] if up>.5 else (52,50,66); blit(F,box(700,118,10,c,255),x+900*e,yy,1,0,1-e); blit(F,T('QB1' if i==0 or up>.5 else 'QB2',50,INK if up>.5 else (178,174,190),'An',sh=0),x-280+900*e,yy,1,0,1-e); blit(F,T(n,66,INK if up>.5 else WHT,'An',.02,sh=0),x+50+900*e,yy,1,0,1-e)
    return f
def twodeals(t0,t1,t2,k):   # the two contracts
    def f(F,t):
        for i,(ts,a,b,c) in enumerate(((t0,'$410,000','GUARANTEED',GRN),(t1,'$7 MILLION','ONLY IF HE PLAYED WELL',GLD))):
            u=t-ts
            if u<0: continue
            x=560+800*i; e=ease(u/.4); off=i==0 and t>=t2; blit(F,box(660,420,14,(26,26,34),250,c if not off else (84,84,92),5,18),x,430+70*(1-e),1,0,clamp(u/.14)); blit(F,T('ABOUT' if i==0 else 'UP TO',46,(186,184,190),'B7',.1,sh=0),x,310,1,0,e); blit(F,T(a,fit(a,150,560),c if not off else (110,110,118),'An',sh=0),x,425,1,0,e); blit(F,T(b,46,WHT if not off else (110,110,118),'B7',.06,sh=0),x,560,1,0,e)
            if off: line(F,(x-300,430),(x-300+600*ease((t-t2)/.2),430),RED,14)
            if i==1 and t>=t2: blit(F,box(690,450,20,None,0,WHT,7),x,430,1,0,ease((t-t2-.1)/.2))
    return f
def bars(t0,t1=1e9):   # cell bars slide in, and out again at t1
    def f(F,t):
        u=t-t0
        if u<0: return
        e=ease(u/.45); q=ease((t-t1)/.8) if t>=t1 else 0
        for i in range(9): x=110+215*i+ (W+200)*(1-e) + (-(W+300))*q; S=memo(('br',),lambda:np.dstack([np.repeat((np.clip(1-np.abs(np.arange(46)-16)/30,0.12,1)[None,:]*np.array(c)),H,0) for c in (92,88,84)]+[np.full((H,46),255.)]).astype(np.uint8)); blit(F,S,x,H/2)
    return f
# ---------- like and subscribe
def likesub(tl,ts,cx=960,cy=430,t0=None,t1=1e9,s=1.):   # buttons rise, the pointer presses them on the words
    t0=t0 if t0 is not None else tl-.9
    def like(on):
        def mk(): 
            im=Image.new('RGBA',(840,320),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((20,40,820,280),120,fill=(40,110,240,255) if on else (244,243,240,255)); c=(255,255,255,255) if on else (20,20,24,255)
            d.rounded_rectangle((120,140,164,230),10,fill=c); d.polygon([(178,146),(222,86),(236,74),(256,86),(250,128),(300,128),(314,142),(296,222),(280,232),(178,232)],fill=c); d.text((370,160),'LIKED' if on else 'LIKE',font=font(120,'An'),fill=c,anchor='lm'); return pm(im.resize((420,160),Image.LANCZOS))
        return memo(('lk',on),mk)
    def sub(on):
        def mk():
            im=Image.new('RGBA',(1160,320),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((20,40,1140,280),120,fill=(230,28,36,255) if not on else (70,70,78,255)); d.text((580,160),'SUBSCRIBED' if on else 'SUBSCRIBE',font=font(124,'An'),fill=(255,255,255,255),anchor='mm'); return pm(im.resize((580,160),Image.LANCZOS))
        return memo(('sb',on),mk)
    def cur():
        def mk(): im=Image.new('RGBA',(200,240),(0,0,0,0)); d=ImageDraw.Draw(im); P=[(30,20),(30,190),(72,152),(100,216),(132,202),(104,140),(160,136)]; d.polygon(P,fill=(255,255,255,255)); d.line(P+[P[0]],fill=(12,12,16,255),width=12,joint='curve'); return pm(im.resize((92,110),Image.LANCZOS))
        return memo(('cu',),mk)
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        o=clamp((t1-t)/.2); e=1-ease(u/.4); xl,xs=cx-315*s,cx+215*s; pr=lambda q:1-.10*math.exp(-((t-q)/.07)**2)+.05*math.exp(-((t-q-.2)/.09)**2); blit(F,like(t>=tl),xl,cy+140*e,s*pr(tl),0,o*clamp(u/.15)); blit(F,sub(t>=ts),xs,cy+140*e,s*pr(ts),0,o*clamp((u-.08)/.15))
        for q,x,c in ((tl,xl,(110,160,255)),(ts,xs,(255,120,120))):
            v=(t-q)/.5
            if 0<=v<1 and os.environ.get('VID')!='n': cv2.ellipse(F,(int(x),int(cy)),(int((200+90*v)*s),int((80+70*v)*s)),0,0,360,bgr(tuple(int(z*(1-v)) for z in c)),6,cv2.LINE_AA)
        a=eio((t-t0-.15)/max(.2,tl-t0-.2)); b=eio((t-tl-.12)/max(.15,ts-tl-.2)); X=cx+620+(xl+60-cx-620)*a+(xs-xl)*b; Y=cy+430+(cy+34-cy-430)*a; blit(F,cur(),X,Y+8*math.exp(-((t-tl)/.07)**2)+8*math.exp(-((t-ts)/.07)**2),s,0,o,.15,.08)
    f.press=(tl,ts); return f
