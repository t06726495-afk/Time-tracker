# look3.py: the big graphics redrawn for the two looks. o_(G) at the end of Go2.py, n_(G) at the end of Gn2.py, go_(G) at the end of Go.py
from look import *
import look as K
from L import *
_T=K._T; INK=getattr(K,'INK',None); ink=K.ink; pale=K.pale; INKD=K.INKD
def over(R,o):   # lay a sprite on a picture or on another sprite
    h_,w_=min(R.shape[0],o.shape[0]),min(R.shape[1],o.shape[1]); R=R[:h_,:w_]; o=o[:h_,:w_]; a=o[...,3:].astype(np.float32)/255; c=R.shape[2]; R[...,:3]=(R[...,:3]*(1-a)+o[...,:3]).clip(0,255).astype(np.uint8)
    if c==4: R[...,3]=(a[...,0]*255+R[...,3]*(1-a[...,0])).clip(0,255).astype(np.uint8)
def stroke(F,pts,col,w=7,frac=1.,op=1.):   # one chalk line, drawn as far as frac
    P=np.array(pts,np.float32); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; L_=d[-1]*clamp(frac)
    if L_<=1: return
    n=max(2,int(L_/9)+1); q=np.linspace(0,L_,n); C=np.stack([np.interp(q,d,P[:,0]),np.interp(q,d,P[:,1])],1); j=np.random.default_rng(int(abs(P[0]).sum())+len(P)).normal(0,1.1,(4000,2)); C=C+j[:n]; draw(F,C,col,w,op)
def draw(F,C,col,w,op=1.):
    x0,y0=np.maximum(np.floor(C.min(0))-w-4,0).astype(int); x1,y1=np.ceil(C.max(0)).astype(int)+w+5; x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0: return
    m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.polylines(m,[np.int32((C-(x0,y0))*16)],False,255,w,cv2.LINE_AA,4); G=memo(('gr2',),lambda:grain(H,W,.35)); a=(m.astype(np.float32)/255*G[y0:y1,x0:x1]*op)[...,None]; R=F[y0:y1,x0:x1]; R[:]=(R*(1-a)+np.array(bgr(col),np.float32)*a).astype(np.uint8)
def circ(x,y,r,a0=-80,a1=285,ry=None): a=np.radians(np.linspace(a0,a1,40)); return np.stack([x+r*np.cos(a),y+(ry or r)*np.sin(a)],1)
def ex(x,y,r): return [[(x-r,y-r),(x+r,y+r)],[(x+r,y-r),(x-r,y+r)]]
def arrow(p,q,h=30):
    a=math.atan2(q[1]-p[1],q[0]-p[0]); return [[p,q],[(q[0]-h*math.cos(a-.5),q[1]-h*math.sin(a-.5)),q,(q[0]-h*math.cos(a+.5),q[1]-h*math.sin(a+.5))]]
def egg(x,y,r): t=np.linspace(0,2*math.pi,50); return [np.stack([x+r*np.cos(t),y+r*.58*np.sin(t)*np.abs(np.sin(t))**.25],1),[(x-r*.42,y),(x+r*.42,y)]]+[[(x+k*r*.2,y-r*.13),(x+k*r*.2,y+r*.13)] for k in (-1,0,1)]
Y_=(255,214,92); WH=(240,240,232); RC=(244,120,104); BC=(140,190,240)
def sketch(k):   # the trick, the way a coach would draw it. (points, colour, width)
    S=[]; A=lambda L_,c=WH,w=7:S.extend([(p,c,w) for p in L_])
    if k=='a': A([circ(1120,700,34)],Y_); A([[(1165,690),(1300,640),(1400,600)]],Y_); A([[(1400,600),(1430,690),(1475,705),(1510,620)]],Y_); A(arrow((1510,620),(1760,330)),Y_,9); A(ex(1370,400,30)+ex(1580,690,30),RC)
    if k=='b':
        A([[(1330,250),(1330,860)]],WH,5); [A([circ(1410+(i%3)*22,300+i*92,28)],Y_) for i in range(6)]; A(egg(1240,560,46),WH); A(arrow((1480,560),(1720,560)),Y_,9)
    if k=='c':
        A([[(1290,300),(1180,400),(1240,500),(1300,450),(1300,850),(1640,850),(1640,450),(1700,500),(1760,400),(1650,300),(1540,300),(1470,350),(1400,300),(1290,300)]],WH,8); A(egg(1470,640,110),Y_,8)
    if k=='d':
        A([[(1250,420),(1230,330),(1330,290),(1470,270),(1610,290),(1710,330),(1690,420),(1610,410),(1600,370),(1340,370),(1330,410),(1250,420)]],WH,8); A([[(1330,800),(1380,500),(1560,500),(1610,800),(1330,800)]],WH,8); A([circ(1470,660,80),circ(1470,660,26)],WH,6); A([np.stack([1240+18*np.cos(np.linspace(0,26,90)),430+np.linspace(0,330,90)+12*np.sin(np.linspace(0,26,90))],1)],Y_,5)
    if k=='e':
        x=1130
        for g in range(3):
            n=4 if g<2 else 3
            for i in range(n): A([[(x+i*46,420),(x+i*46-8,660)]],WH if not (g==2) else RC,10)
            if g<2: A([[(x-34,640),(x+172,440)]],WH,10)
            x+=250
    if k=='f':
        A([[(1240,260),(1240,860),(1700,860),(1700,360),(1600,260),(1240,260)],[(1600,260),(1600,360),(1700,360)]],WH,8); A([[(1300,400+i*70),(1560+(i%2)*60,400+i*70)] for i in range(4)],WH,5); A([[(1300,790),(1630,790)]],WH,5); A([[(1310,775),(1350,720),(1370,780),(1410,730),(1440,775),(1500,735),(1530,775),(1600,745)]],Y_,7)
    if k=='g': A(egg(1470,720,70),Y_,8); A([circ(1330,520,40),circ(1600,470,40)]); A(arrow((1370,490),(1700,330)),WH,6); A([[(1580,510),(1520,640),(1440,650)]],Y_,8); A(arrow((1440,650),(1160,760)),Y_,9); A(ex(1700,420,26)+ex(1760,520,26),RC)
    if k=='h': A([circ(1470,560,230)],WH,9); A([[(1470,560),(1470,390)],[(1470,560),(1420,410)]],Y_,10); A([[(1470+205*math.sin(i*math.pi/6),560-205*math.cos(i*math.pi/6)),(1470+180*math.sin(i*math.pi/6),560-180*math.cos(i*math.pi/6))] for i in range(12)],WH,6)
    if k=='i':
        for i in range(12): A(ex(1180+(i%4)*175,360+(i//4)*175,34),RC if i==11 else WH,8)
        A([circ(1180+3*175,360+2*175,72)],Y_,8)
    return S
def go_(G):
    class RuleTitle:   # a clean board: the year, the name of the trick, and the play drawn out
        card=True
        def __init__(s,k,yr,lines,n=None,**a): s.k,s.yr,s.lines=k,yr,lines; s.S=sketch(k)
        def __call__(s,F,t,u,d):
            K.board_bg(F,ord(s.k)); L.wipe(T(s.yr,150,Y_,'An'),110-pads(150),250,0,dur=.35)(F,u); y=430
            for i,l in enumerate(s.lines): z=fit(l,210,930); L.wipe(T(l,z,WH,'An'),110-pads(z),y+i*190,.18+.22*i,dur=.4)(F,u)
            n=len(s.S); a=.30; b=max(.7,min(1.5,d-.4)); ln=np.array([max(40.,np.hypot(*np.diff(np.array(p[0],np.float32),axis=0).T).sum()) for p in s.S]); c=np.r_[0,np.cumsum(ln)]/ln.sum()*(b)
            for i,(p,col,w_) in enumerate(s.S):
                q=(u-a-c[i])/max(.02,c[i+1]-c[i])
                if q>0: stroke(F,p,col,w_,q)
    Fd=G['Field']
    def fcall(s,F,t,u,d):
        LIGHT[0]=0
        def mk():
            a=chalkboard(1)[30:30+H,30:30+W].copy()
            for yd in range(int(math.ceil(s.x0/5))*5,int(s.x1)+1,5): X,_=s.p(yd,0); stroke(a,[(X,0),(X+2,H)],(206,214,204),5 if yd%10==0 else 3,1,.62 if yd%10==0 else .36)
            for yd in range(int(s.x0),int(s.x1)+1,1):
                for y in (20,33.3): X,Y=s.p(yd,y); stroke(a,[(X,Y-8),(X,Y+8)],(206,214,204),3,1,.4)
            for yd in range(10,120,10):
                n=yd-10; n=n if n<=50 else 100-n
                if n<=0: continue
                X,Y=s.p(yd,s.cy+9.2); z=int(s.sc*3.); blit(a,T(str(n),z,(206,214,204),'An',.08,sh=0),X,Y,1,0,.45)
            return a
        F[:]=memo(('fldc',s.x0,s.x1,s.cy),mk)
    Fd.__call__=fcall
    def dots(fd,Ls,t0=0,t1=1e9):   # circles and crosses, the way plays are drawn. The first team is O, the second X
        cs=[]; [cs.append(tuple(q['c'])) for q in Ls if tuple(q['c']) not in cs]; off=cs[0] if len(cs)<3 else None
        def spr_(c,kind,r,n):
            def mk():
                s=int(r*3.2)+16; im=np.zeros((s,s,3),np.uint8); m=np.zeros((s,s,3),np.uint8); cc=pale(c); q=s/2
                for L_ in ([circ(q,q,r,-80,282)] if kind=='o' else ex(q,q,r*.78)): stroke(im,L_,cc,max(5,int(r*.26))); stroke(m,L_,(255,255,255),max(5,int(r*.26)))
                o=np.dstack([im,m[...,0]]); return np.ascontiguousarray(o)
            return memo(('ox',c,kind,int(r)),mk)
        def f(F,t):
            if t<t0 or t>=t1: return
            for q in Ls:
                P=q['K']; a=q.get('at',-9)
                if t<a: continue
                if t<=P[0][0]: x,y=P[0][1:]
                elif t>=P[-1][0]: x,y=P[-1][1:]
                else: i=[j for j in range(len(P)-1) if P[j][0]<=t<P[j+1][0]][0]; A,B=P[i],P[i+1]; e=(t-A[0])/(B[0]-A[0]); e=eio(e) if q.get('ez',1) else e; x,y=A[1]+(B[1]-A[1])*e,A[2]+(B[2]-A[2])*e
                X,Y=fd.p(x,y); r=q.get('r',24)*1.12; c=tuple(q['c']); kind='o' if q.get('n') is not None or c==cs[0] or (len(cs)>2 and c==cs[-1] and len(cs)==3 and q.get('n') is not None) else 'x'
                if not(-80<X<W+80 and -80<Y<H+80): continue
                b=spr_(c,kind,r,0); K._bl(F,b,X,Y,(.5+.5*back((t-a)/.2)) if a>0 else 1)
                q.get('n') and blit(F,T(q['n'],int(r*1.5),pale(c),'An',sh=0),X,Y+1)
                g=q.get('ring')
                if g and t>=g: stroke(F,circ(X,Y,r+20),q.get('rc',(255,214,60)),7,(t-g)/.3)
        return f
    G['RuleTitle']=RuleTitle; G['dots']=dots
    def hlpc(head,lines,key,hl,cx,cy,t0,thl,z=(1,1.03),dur=.34,at=None):   # a rule written on the board; the words that matter get underlined
        n=len(lines); at=at if at is not None else [t0]*n; sz=min(min(fit(l,170,1560) for l in lines),170); y0=540-(n-1)*sz*.62; hs=set(hl if isinstance(hl,(list,tuple)) else (hl,))
        E=[L.label(head,180,y0-sz*.5-92,t0,'N',48,col=(206,214,204))]+[L.wipe(T(l,sz,Y_ if i in hs else WH,'An'),180-pads(sz),y0+i*sz*1.22,max(q,t0),dur=.5) for i,(l,q) in enumerate(zip(lines,at))]
        def f(F,t):
            for e in E: e(F,t)
            for i in hs:
                if t>=thl: y=y0+i*sz*1.22+sz*.47; stroke(F,[(180,y+4),(180+tw(lines[i],sz)*.5,y-3),(190+tw(lines[i],sz),y+2)],RC,9,(t-thl)/.35)
        f.writes=[q for q in at if q>t0+.03]; return f
    G['hlpc']=hlpc
def taped(n,w,h,l='',fx_=.5,fy=.32):   # a photo print taped to the board
    def mk():
        im=img(n); q=max(w/im.shape[1],h/im.shape[0]); im=cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); yy=int((im.shape[0]-h)*fy); xx=int((im.shape[1]-w)*fx_); im=im[yy:yy+h,xx:xx+w]; P=50; o=Image.new('RGBA',(w+2*P,h+2*P),(0,0,0,0)); g=Image.new('L',o.size,0); ImageDraw.Draw(g).rectangle((P-6,P,P+w+10,P+h+14),fill=150); o.putalpha(g.filter(ImageFilter.GaussianBlur(10))); d=ImageDraw.Draw(o); d.rectangle((P-9,P-9,P+w+8,P+h+8),fill=(244,242,234,255)); o.paste(Image.fromarray(im[...,::-1]),(P,P)); t_=Image.new('RGBA',(110,34),(226,216,176,205)).rotate(-4,expand=True,resample=Image.BICUBIC); o.alpha_composite(t_,(P+w//2-55,P-26)); return pm(o)
    return memo(('tpd',n,w,h),mk)
def o_(G):
    class Grid9:
        def __init__(s,items,tin,ts,z=(1.,1.03)): s.items,s.tin,s.ts=items,tin,ts
        def __call__(s,F,t,u,d):
            K.board_bg(F,1); w,h=500,262
            for i,(n,l,st,sc) in enumerate(s.items):
                a=t-s.tin[i]
                if a<0: continue
                x,y=W/2+(i%3-1)*590,190+(i//3)*345; K._bl(F,taped(n,w,h),x,y+20*(1-ease(a/.2)),1,(-1.6,1.1,-.7,1.4,-1.,.8,-1.3,1.6,-.6)[i],clamp(a/.1)); q=t-s.ts[i]
                if l: blit(F,T(l,56,WH,'An'),x-120,y+h/2+32,1,0,1)
                if q>=0: w_=T(st,64,pale(sc),'An'); L.wipe(w_,x+105,y+h/2+32,s.ts[i],dur=.22,ax=.5)(F,t)
    G['Grid9']=Grid9
    def boxspr(w,h,on):
        def mk():
            b=np.zeros((h+60,w+60,4),np.uint8); cv2.rectangle(b,(30,30),(30+w,30+h),(*bgr((28,40,36)),244),-1); c=(244,110,92) if on else (214,220,210); R=b[...,:3].copy(); stroke(R,[(30,32),(30+w,28)],c,7); stroke(R,[(30+w,28),(28+w,30+h)],c,7); stroke(R,[(28+w,30+h),(32,28+h)],c,7); stroke(R,[(32,28+h),(30,32)],c,7); m=(R.max(2)>60); b[...,:3]=R; b[...,3]=np.where(m,255,b[...,3]); b[...,3]=np.where((b[...,3]==0)&m,255,b[...,3]); return np.ascontiguousarray(b)
        return memo(('bxs',w,h,on),mk)
    def clk(lab,fn,cx,cy,t0,s=1.,t1=1e9,hot=None,col=(255,206,84),w=560,h=300):
        def f(F,t):
            u=t-t0
            if u<0 or t>=t1: return
            on=hot is not None and t>=hot; op=clamp(u/.1)*clamp((t1-t)/.1); K._bl(F,boxspr(w,h,on),cx,cy,s,0,op); v=fn(t) if callable(fn) else fn; blit(F,T(v,270,(255,130,110) if on else Y_,'An',.02,sh=0),cx,cy+6*s,s,0,op); evict('Tc',400); lab and blit(F,T(lab,50,WHT,'B7',.05),cx,cy-(h/2+46)*s,max(s,.8),0,op)
        f.hot=hot; return f
    G['clk']=clk
    xl=G['xlist']; src=None
    def xlist(rows,x,y,t0s,k,s=64,dy=112,t1=1e9):
        s=int(s*1.22)
        def f(F,t):
            for i,((l,ok),q) in enumerate(zip(rows,t0s)):
                if t<q or t>=t1: continue
                u=t-q; yy=y+i*dy; L.wipe(T(l,s,WH if ok else (196,198,190),'An'),x+104-pads(s),yy,q,t1,.35)(F,t); c=(130,230,150) if ok else RC; v=(u-.3)/.22
                if v>0:
                    for p in ([[(x+8,yy+2),(x+30,yy+28),(x+74,yy-34)]] if ok else ex(x+38,yy,30)): stroke(F,p,c,11,v)
                if not ok and u>.55: stroke(F,[(x+98,yy+2),(x+112+tw(l,s),yy-4)],RC,8,(u-.55)/.3)
        return f
    G['xlist']=xlist
# ================= the draft room
def mk_(t,s): return ImageFont.truetype(f'{D}font/Pm.ttf',s)
def paperc(w,h,tint=(252,251,246),ruled=True,pin=None,P=40):   # an index card
    def mk():
        im=Image.new('RGBA',(w+2*P,h+2*P),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rectangle((P+4,P+12,P+w+4,P+h+12),fill=120); im.putalpha(g.filter(ImageFilter.GaussianBlur(14))); d=ImageDraw.Draw(im); d.rectangle((P,P,P+w,P+h),fill=tint+(255,))
        if ruled: y=P+int(h*.24); d.line((P,y,P+w,y),fill=(226,120,112,255),width=4); [d.line((P,yy,P+w,yy),fill=(190,208,226,255),width=2) for yy in range(y+int(h*.15),P+h-8,int(h*.15))]
        if pin: cx=P+w//2; d.ellipse((cx-20,P-4,cx+20,P+36),fill=tuple(int(v*.7) for v in pin)+(255,)); d.ellipse((cx-18,P-8,cx+18,P+28),fill=pin+(255,)); d.ellipse((cx-9,P-3,cx+1,P+7),fill=(255,255,255,170))
        return pm(im)
    return memo(('ppc',w,h,tint,ruled,pin),mk)
def mark(t,s,col):   # marker handwriting
    def mk(): f=mk_(t,s); w=int(f.getlength(t))+40; im=Image.new('RGBA',(w,int(s*1.6)),(0,0,0,0)); ImageDraw.Draw(im).text((20,s*.8),t,font=f,fill=col+(255,),anchor='lm'); return pm(im)
    return memo(('mrk',t,s,col),mk)
RDM=(206,38,34); BLK=(30,32,40); GNM=(28,132,66); BLM=(28,84,178)
TR5=['STILL THE|WORST TEAM','YOUR COACH|IS GONE','THE|MONEY','THE|PRICE','HE CAN|SAY NO']
def mini(i,done,st='',w=300,h=200):   # one of the five cards
    def mk():
        b=paperc(w,h,pin=(214,44,40)).copy(); f=Image.new('RGBA',(b.shape[1],b.shape[0]),(0,0,0,0)); d=ImageDraw.Draw(f); d.text((40+18,40+30),f'TRAP {i+1}',font=ImageFont.truetype(f'{D}font/Pm.ttf',int(w*.095)),fill=(110,112,120,255),anchor='lm')
        if done:
            L_=TR5[i].split('|'); z=min([int(w*.155)]+[int(w*.155*(w-36)/mk_(x,int(w*.155)).getlength(x)) for x in L_]); [d.text((40+w/2,40+h*.62+(j-(len(L_)-1)/2)*z*1.12),x,font=mk_(x,z),fill=BLK+(255,),anchor='mm') for j,x in enumerate(L_)]
        else: d.text((40+w/2,40+h*.64),'?',font=mk_('?',int(h*.42)),fill=(168,170,176,255),anchor='mm')
        if st=='ok': d.line([(40+w*.60,40+h*.20),(40+w*.70,40+h*.40),(40+w*.96,40-h*.06)],fill=GNM+(255,),width=int(w*.045),joint='curve')
        over(b,pm(f)); return b
    return memo(('mini',i,done,st,w),mk)
def n_(G):
    class Gold:
        dust=0
        def __init__(s,*a,**k): s.q=4
        def __call__(s,F,t,u,d): K.board_bg(F,1)
    class CardT:   # a big index card gets filled in with marker; the five traps line up underneath
        card=True
        def __init__(s,k,head,line,*a,**b): s.k,s.head,s.line=k,head,line; s.i='bcdef'.find(k)
        def __call__(s,F,t,u,d):
            K.board_bg(F,1); tr=s.i>=0; w,h=1180,(560 if tr else 620); cy=400 if tr else 500; X0=W/2-w/2; e=ease(u/.28); K._bl(F,paperc(w,h,pin=(214,44,40) if tr else (240,190,60)),W/2,cy+50*(1-e),1,-.8 if tr else .6,clamp(u/.1)); c=RDM if tr else BLM
            K._bl(F,mark(s.head,76,c),X0+46,cy-h/2+74,1,0,clamp((u-.05)/.1),0,.5); ws=s.line.split(' '); L_=[s.line] if len(s.line)<12 else None
            if L_ is None: b=min(range(1,len(ws)),key=lambda i:abs(len(' '.join(ws[:i]))-len(' '.join(ws[i:])))); L_=[' '.join(ws[:b]),' '.join(ws[b:])]
            z=min([190]+[int(190*(w-120)/mk_(x,190).getlength(x)) for x in L_])
            for j,x in enumerate(L_): S=mark(x,z,BLK); a=clamp((u-.25-.32*j)/.42); n=int(S.shape[1]*a); n>4 and K._bl(F,S[:,:n],W/2-S.shape[1]/2,cy+62+(j-(len(L_)-1)/2)*z*1.12,1,0,1,0,.5)
            if tr:
                for i in range(5): K._bl(F,mini(i,i<s.i),W/2+(i-2)*350,890+40*(1-ease((u-.04*i)/.3)),1,(-1,.8,-.5,1.,-.8)[i],clamp((u-.04*i)/.1))
    def trapcards(rows,tin,tfix,ifix,tred,cy=450):
        def f(F,t):
            for i,q in enumerate(tin):
                if t>=q: ok=i==ifix and t>=tfix; K._bl(F,mini(i,i<=ifix,'ok' if ok else '',340,300),W/2+(i-2)*372,cy+50*(1-ease((t-q)/.3)),1,(-1,.8,-.5,1.,-.8)[i],clamp((t-q)/.1))
        f.hits=(tfix,tred); return f
    def coaches(items,tin,tdrop,cy=500,w=214,h=390,gap=14,t1=1e9):   # the photos stay up; the ones who got fired go grey with a line through them
        n=len(items); step=w+gap; cc=G['ccard']
        def gone(nm):
            def mk(): a=cc(nm,w,h).copy(); g=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32); M=a[22:22+h,22:22+w]; q=g[22:22+h,22:22+w]*.55+96; M[...,:3]=q.clip(0,255).astype(np.uint8)[...,None]; return a
            return memo(('ccg',nm,w,h),mk)
        def f(F,t):
            if t>=t1: return
            for i,it in enumerate(items):
                a=t-tin[i]
                if a<0: continue
                X=W/2+(i-(n-1)/2)*step; q=t-tdrop[i]; yy=cy+60*(1-ease(a/.24)); r=(-1.2,.8,-.6,1.1)[i%4]; K._bl(F,gone(it[0]) if q>=0 else cc(it[0],w,h),X,yy,1,r,clamp(a/.08))
                if it[1]: blit(F,T(it[1],fit(it[1],int(w*.25),w-8),WHT,'An'),X,cy+h/2+44,1,0,clamp(a/.1)); blit(F,T(it[2],fit(it[2],int(w*.15),w-6,'B7'),(190,190,190),'B7',.02),X,cy+h/2+44+w*.21,1,0,clamp(a/.1))
                if q>=0:
                    for p,d0 in (([(X-w*.42,yy-h*.40),(X+w*.42,yy+h*.40)],0),([(X+w*.42,yy-h*.40),(X-w*.42,yy+h*.40)],.10)): v=ease((q-d0)/.14); q>d0 and cv2.line(F,(int(p[0][0]),int(p[0][1])),(int(p[0][0]+(p[1][0]-p[0][0])*v),int(p[0][1]+(p[1][1]-p[0][1])*v)),bgr(RDM),max(8,int(w*.055)),cv2.LINE_AA)
        f.drops=[q for q in tdrop if q<1e8]; return f
    def standings(t0,last='YOUR TEAM',t1=1e9,cx=960,cy=500,w=1180,tl=None):
        def mk():
            h=760; b=paperc(w,h,ruled=False).copy(); f=Image.new('RGBA',(b.shape[1],b.shape[0]),(0,0,0,0)); d=ImageDraw.Draw(f); o=40; d.text((o+50,o+62),'NFL STANDINGS',font=font(76,'An'),fill=INKD+(255,),anchor='lm'); d.text((o+w-50,o+64),'W   L',font=font(54,'B7'),fill=(130,132,140,255),anchor='rm'); d.line((o+40,o+112,o+w-40,o+112),fill=INKD+(255,),width=4); r=np.random.default_rng(8)
            for i in range(8): y=o+124+i*62; d.line((o+40,y+58,o+w-40,y+58),fill=(222,222,218,255),width=2); d.rounded_rectangle((o+70,y+20,o+70+int(r.integers(240,430)),y+36),8,fill=(198,200,204,255)); d.rounded_rectangle((o+w-180,y+20,o+w-140,y+36),8,fill=(198,200,204,255)); d.rounded_rectangle((o+w-106,y+20,o+w-66,y+36),8,fill=(198,200,204,255))
            over(b,pm(f)); return b
        def f(F,t):
            u=t-t0
            if u<0 or t>=t1: return
            e=1-ease(u/.3); K._bl(F,memo(('std3',w),mk),cx,cy+60*e,1,0,clamp(u/.12)); q=t-(tl or t0+.3)
            if q>=0:
                S=memo(('stl3',last,w),lambda:(lambda im:(ImageDraw.Draw(im).rectangle((0,0,w-60,111),fill=(206,38,38,255)),ImageDraw.Draw(im).text((36,56),last,font=font(92,'An'),fill=(255,255,255,255),anchor='lm'),ImageDraw.Draw(im).text((w-96,56),'DEAD LAST',font=font(92,'An'),fill=(255,255,255,255),anchor='rm'),pm(im))[-1])(Image.new('RGBA',(w-59,112),(0,0,0,0)))); n=int(S.shape[1]*ease(q/.25)); n>4 and K._bl(F,S[:,:n],cx-S.shape[1]/2,cy+306,1,0,1,0,.5)
        return f
    def tcard(t,sub,col,w=640,h=112):
        def mk():
            b=paperc(w,h,ruled=False,P=25).copy(); f=Image.new('RGBA',(w+50,h+50),(0,0,0,0)); 
            b=paperc(w,h,ruled=False).copy(); f=Image.new('RGBA',(b.shape[1],b.shape[0]),(0,0,0,0)); d=ImageDraw.Draw(f); o=40; d.rectangle((o,o,o+12,o+h),fill=ink(col)+(255,)); d.text((o+38,o+h/2),t,font=font(fit(t,104,w*.62),'An'),fill=INKD+(255,),anchor='lm'); d.text((o+w-24,o+h/2),sub,font=font(fit(sub,50,w*.30,'B7'),'B7'),fill=(116,118,126,255),anchor='rm'); over(b,pm(f)); return b
        return memo(('tcd3',t,sub,col,w,h),mk)
    def stack(rows,ts,xa,xb,y0,col,dy=126,t1=1e9,w=640):   # the pile grows and somebody keeps count
        def f(F,t):
            m=0
            for i,((a,b),q) in enumerate(zip(rows,ts)):
                if q<=t<t1: e=ease((t-q)/.36); m=i+1; K._bl(F,tcard(a,b,col,w,min(112,dy-14)),xa+(xb-xa)*e,y0+i*dy,1,-2*(1-e),clamp((t-q)/.06))
            if m: k=m; S=mark(f'{k} FOR 1' if len(rows)==5 else f'{k} PICKS',110,RDM); K._bl(F,S,xa,850,1,-3)
        f.ts=ts; return f
    def checks(rows,ts,x=960,y=300,dy=190,t1=1e9,w=1180,h=176):
        def f(F,t):
            for i,((a,b),q) in enumerate(zip(rows,ts)):
                Y=y+i*dy; on=t>=q; u=t-q; K._bl(F,paperc(w,h-10,ruled=False),x,Y); X0=x-w/2; cv2.rectangle(F,(int(X0+44),int(Y-44)),(int(X0+132),int(Y+44)),bgr(INKD),6,cv2.LINE_AA); blit(F,_T(a,70,(116,118,126),'B7',.03,0,INK,None,0,0),X0+172-pads(70),Y,1,0,1,0,.5)
                if on: v=ease(u/.25); P=np.array([(X0+58,Y-2),(X0+84,Y+30),(X0+146,Y-58)],np.float32); pp=P if v>=1 else np.array([P[0],P[0]+(P[1]-P[0])*min(1,v*2)]+([P[1]+(P[2]-P[1])*(v*2-1)] if v>.5 else []),np.float32); cv2.polylines(F,[np.int32(pp*16)],False,bgr(GNM),16,cv2.LINE_AA,4); z=fit(b,130,w*.50); S=_T(b,z,INKD,'An',0,0,INK,None,0,0); K._bl(F,S,x+w/2-44+pads(z),Y,1,0,clamp(u/.15),1,.5)
        f.ts=ts; return f
    def plate(name,col,w=640,h=150,sub=None):
        def mk():
            b=paperc(w,h-20,ruled=False).copy(); f=Image.new('RGBA',(b.shape[1],b.shape[0]),(0,0,0,0)); d=ImageDraw.Draw(f); d.rectangle((40,40,40+w,40+h-20),fill=col+(255,)); d.text((40+w/2,40+(h-20)/2),name,font=font(fit(name,120,w-60),'An'),fill=(255,255,252,255),anchor='mm'); over(b,pm(f)); return b
        return memo(('plt3',name,col,w,h),mk)
    def curves(t0,t1,x=300,y=170,w=1320,h=620,te=1e9):   # what teams pay against how good he turns out; the gap is the lesson
        q=np.linspace(0,1,160); pay=np.exp(-q*3.4)*.94+.03; good=.60-.34*q**.72; OC=(206,70,30); BC_=(28,84,178)
        def f(F,t):
            if t<t0 or t>=te: return
            u=t-t0; o=clamp(u/.2); rect(F,x,y,x+6,y+h,INKD,o); rect(F,x,y+h-6,x+w,y+h,INKD,o); Z=lambda s_,z,c:_T(s_,z,c,'B7',.03,0,INK,None,0,0)
            K._bl(F,Z('FIRST PICK',50,INKD),x-4,y+h+46,1,0,o,0,.5); K._bl(F,Z('LAST PICK OF ROUND 1',50,INKD),x+w,y+h+46,1,0,o,1,.5); S=memo(('axy',),lambda:np.ascontiguousarray(np.rot90(np.asarray(Z('MORE VALUE  >',46,(116,118,126)))))); K._bl(F,S,x-56,y+h/2,1,0,o)
            m1=clamp((t-t1)/.8); m2=clamp((t-t0-.15)/.8)
            if m1>=1:
                n=int(np.argmax(pay<good)); P=np.r_[np.stack([x+q[:n]*w,y+h-pay[:n]*h],1),np.stack([x+q[:n]*w,y+h-good[:n]*h],1)[::-1]]; G_=F.copy(); cv2.fillPoly(G_,[np.int32(P)],bgr((255,206,120)),cv2.LINE_AA); a=.75*clamp((t-t1-.8)/.3); F[:]=cv2.addWeighted(G_,a,F,1-a,0)
            for c,V,m,lab,lx,ly in ((BC_,good,m1,'HOW GOOD HE TURNS OUT',.50,-.09),(OC,pay,m2,'WHAT TEAMS PAY',.20,-.05)):
                if m>0: n=max(2,int(160*eio(m))); P=np.stack([x+q[:n]*w,y+h-V[:n]*h],1); cv2.polylines(F,[np.int32(P*16)],False,bgr(c),15,cv2.LINE_AA,4); i=int(lx*159); m>.5 and K._bl(F,Z(lab,62,c),x+lx*w+30,y+h-V[i]*h+ly*h,1,0,clamp((m-.5)/.2),0,.5)
        return f
    def drafts(t0,dur,y=470,x0=170,x1=1750,a=1936,b=2015,t1=1e9,red=None):
        def f(F,t):
            u=t-t0
            if u<0 or t>=t1: return
            n=b-a+1; m=int(eio(u/dur)*n)
            for i in range(n): x=x0+(x1-x0)*i/(n-1); h=46 if (a+i)%10==0 else 30; rect(F,x-4,y-h,x+4,y+h,BLM if i<m else (200,202,206))
            for yr,x in ((a,x0),(b,x1)): blit(F,T(str(yr),100,WHT,'An'),x,y+110,1,0,clamp(u/.2))
        return f
    def qbig(w=560,h=480): 
        def mk(): b=paperc(w,h,pin=(240,190,60)).copy(); S=mark('?',int(h*.72),BLM); y=(b.shape[0]-S.shape[0])//2+20; x=(b.shape[1]-S.shape[1])//2; over(b[y:y+S.shape[0],x:x+S.shape[1]],S); return b
        return memo(('qb3',w,h),mk)
    fb=G['fbig']
    def mystery(cx,cy,t0,tf=1e9,te=1e9,y=2013,s=1.,peek=None):
        def f(F,t):
            u=t-t0
            if u<0 or t>=te: return
            q=clamp((t-tf)/.34); S=fb(y) if q>.5 else qbig(); sx=abs(1-2*q) if 0<q<1 else 1.
            if peek and peek[0]<=t<peek[1]: p=(t-peek[0])/(peek[1]-peek[0]); sx=1-.72*math.sin(math.pi*min(1,p))**2
            S=S if sx>.985 else cv2.resize(S,(max(2,int(S.shape[1]*sx)),S.shape[0])); K._bl(F,S,cx,cy,s*(1+.01*min(u,6.)),0,clamp(u/.15))
        return f
    CH,CW=G['CH'],G['CW']; f0=G['face']
    def face(y,kind='lit',year=False,name=False):
        if kind=='lit': return f0(y,kind,year,name)
        def mk():
            if kind in('back','q'):
                b=np.zeros((CH,CW,4),np.uint8); b[:]=(*bgr((252,251,246)),255); S=mark('?' if kind=='q' else '1',int(CH*.62),BLM if kind=='q' else (196,198,202)); x=(CW-S.shape[1])//2; yy=(CH-S.shape[0])//2; yy0=max(0,yy); sy=max(0,-yy); over(b[yy0:yy0+CH,x:x+S.shape[1]],np.ascontiguousarray(S[sy:sy+CH])); cv2.rectangle(b,(0,0),(CW-1,CH-1),(*bgr((240,190,60) if kind=='q' else (206,206,202)),255),8 if kind=='q' else 2); return b
            a=f0(y,'lit',year,name).copy(); g=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)*.34+150; a[...,:3]=g.clip(0,255).astype(np.uint8)[...,None]; return a
        return memo(('fc3',y,kind,year,name),mk)
    Wl=G['Wall']
    def wcall(s,F,t,u,d):
        K.board_bg(F,1); hero=None
        for i,y in enumerate(s.order):
            a=t-s.tin[i]; X,Y=s.xy(i); k=y==s.keep; dead=s.dead0 or t>=s.td+s.r[i]*.28
            if a<0: K._bl(F,face(0,'back'),X,Y); continue
            e=clamp(a/.16); sx=abs(math.cos(math.pi*(1-e)*.5)) if e<1 else 1; kind='lit' if k or not dead else 'dead'; S=face(y,kind,s.lab,s.lab)
            if k and t>=s.tq-.12: q=clamp((t-s.tq+.12)/.24); S=face(y,'q') if q>.5 else S; sx=abs(1-2*q) if q<1 else 1
            if k: hero=(S,X,Y,sx); continue
            sx>.03 and K._bl(F,S if sx>.98 else cv2.resize(S,(max(2,int(CW*sx)),CH)),X,Y)
        if hero: S,X,Y,sx=hero; sx>.03 and K._bl(F,cv2.resize(S,(max(2,int(CW*sx)),CH)) if sx<.98 else S,X,Y)
        if s.cam: t0,dur,z1=s.cam; e=eio((t-t0)/dur); X,Y=s.xy(s.order.index(s.keep)); z=1+(z1-1)*e; e>0 and F.__setitem__(slice(None),cv2.warpAffine(F,np.float32([[z,0,(W/2-X)*e+X*(1-z)],[0,z,(H*.44-Y)*e+Y*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101))
    Wl.__call__=wcall
    def jersey1(size,*a,**k):   # the draft card itself: round 1, pick 1
        w=int(size*1.25); h=int(size*.78)
        def mk():
            b=paperc(w,h,pin=(240,190,60)).copy(); P=40; f=Image.new('RGBA',(b.shape[1],b.shape[0]),(0,0,0,0)); d=ImageDraw.Draw(f); d.text((P+w*.05,P+h*.125),'ROUND 1',font=font(int(h*.13),'B7'),fill=(112,114,122,255),anchor='lm'); d.text((P+w*.95,P+h*.125),'NFL DRAFT',font=font(int(h*.13),'B7'),fill=(112,114,122,255),anchor='rm'); d.text((P+w/2,P+h*.60),'PICK 1',font=mk_('PICK 1',int(h*.42)),fill=BLM+(255,),anchor='mm'); over(b,pm(f)); return b
        return memo(('jcd',w,h),mk)
    def coin(r=90,col=(244,196,70),num='1'):
        w=int(r*2.5); h=int(r*1.6)
        def mk():
            b=paperc(w,h,ruled=False).copy(); P=40; f=Image.new('RGBA',(b.shape[1],b.shape[0]),(0,0,0,0)); d=ImageDraw.Draw(f); d.rectangle((P,P,P+w,P+h*.10),fill=(ink(col) if ink(col)!=INKD else (240,190,60))+(255,)); t_=f'PICK {num}'; z=int(h*.52); z=int(z*min(1,(w*.86)/mk_(t_,z).getlength(t_))); d.text((P+w/2,P+h*.56),t_,font=mk_(t_,z),fill=BLM+(255,),anchor='mm'); over(b,pm(f)); return b
        return memo(('cn3',w,col,num),mk)
    def notecard(t,w=820,h=430,col=BLK):   # a few words in marker on a card
        def mk():
            b=paperc(w,h,pin=(214,44,40)).copy(); L_=t.split('|'); z=min([int(h*.34)]+[int(h*.34*(w-90)/mk_(x,int(h*.34)).getlength(x)) for x in L_]); f=Image.new('RGBA',(b.shape[1],b.shape[0]),(0,0,0,0)); d=ImageDraw.Draw(f); [d.text((40+w/2,40+h*.60+(j-(len(L_)-1)/2)*z*1.12),x,font=mk_(x,z),fill=col+(255,),anchor='mm') for j,x in enumerate(L_)]; over(b,pm(f)); return b
        return memo(('ntc',t,w,h,col),mk)
    G.update(jersey1=jersey1,coin=coin,notecard=notecard);
    G.update(Gold=Gold,TrapTitle=CardT,PrizeTitle=CardT,trapcards=trapcards,coaches=coaches,standings=standings,tcard=tcard,stack=stack,checks=checks,plate=plate,curves=curves,drafts=drafts,mystery=mystery,qbig=qbig,face=face,plates=lambda a,b,t0,y=190,xa=480,xb=1440,t1=1e9:lambda F,t:[K._bl(F,plate(*p),x,y-30*(1-ease((t-q)/.25)),1,0,clamp((t-q)/.08)*clamp((t1-t)/.1)) for p,x,q in ((a,xa,t0),(b,xb,t0+.10)) if t>=q])
