# short.py NAME ...: vertical Shorts (1080x1920, 60 fps) cut from the long video. pick OUT shot:frac ... | sheet OUT | part A B OUT | at T ...
# V.py  = sed 's/W,H,FPS=1920,1080,60/W,H,FPS=1080,1920,60/' ../code/L.py ; VG.py = sed 's/^from L import/from V import/' ../code/G.py ; clip/ links to the build folder's clips plus t_NAME -> tc/NAME
import sys,os,json,subprocess,bisect
from VG import *
import tall
NM=os.environ['SHORT']; WD=json.load(open(D+NM+'_w.json')); VEND=WD[-1][2]; NUM=dict(dyer=7,prothro=6,clarett=3)[NM]; AC=ACC[NUM]; from scipy.io import wavfile as _wf; _said=lambda p:(lambda e:np.where(e>.03*e.max())[0][-1]/48000)(np.convolve((lambda x:x if x.ndim==1 else x.mean(1))(_wf.read(p)[1].astype(np.float64))**2,np.ones(480)/480,'same')**.5); TC=len(_wf.read(D+NM+'_v.wav')[1])/48000+.04; ENDW=D+('end_i%d.wav'%NUM if os.environ.get('IG')=='1' else 'end_%d.wav'%NUM); TOT=TC+max(3.70,.16+_said(ENDW)+.12)   # TC: the end card lands
nz=lambda x:x.lower().strip('.,?!"“”').replace('’',"'")
def w(p,x,n=0,j=1):   # p: paragraph+sentence, e.g. '70.1'
    k,i=p.split('.'); L=[q for q in WD if q[3]==k and q[4]==int(i) and nz(q[0])==x.lower()]
    if len(L)<=n: raise SystemExit(f'word not found {p} {x}')
    return L[n][j]
s0=lambda p:[q for q in WD if q[3]==p.split('.')[0] and q[4]==int(p.split('.')[1])][0][1]
SH=[]; EV=[]
def S(t,bg,els=(),tr='cut',cap=True,fx=()): SH.append(dict(t=max(0.,float(t)-.04),bg=bg,els=[e for e in els if e],tr=tr,cap=cap,fx=list(fx)))
def ev(k,t,*a): EV.append((k,float(t))+a)
def Ph(n,**a): a={**dict(z=(1.03,1.12),low=.50),**a}; return Photo(n,k=NUM,**a)
def C(n,m,**a):
    if n=='strip': a={'bright':1.32,**a}
    return Clip('t_'+n,[(x,f/29.97) for x,f in m],full=True,**{**dict(z=(1,1.03)),**a})   # m: (seconds into the shot, clip frame)
def slam(t,s,cy,t0,col=WHT,t1=1e9,rot=0,mw=900,glow=None,k0=1.3,cx=540,tr=0,snd=True):
    s=fit(t,s,mw,'An',tr); Q=T(t,s,col,'An',tr,glow=glow,sh=.95); snd and ev('slam',t0,t)
    def f(F,t_):
        u=t_-t0
        if u<0 or t_>=t1: return
        e=ease(u/.13); blit(F,Q,cx,cy,1+k0*(1-e)+.012*min(u,3),rot,clamp(u/.05+.25)*clamp((t1-t_)/.07))
    return f
def lab(t,cy,t0,s=44,t1=1e9,col=WHT): 
    s=fit(t,s,860,'B7',.10); Q=T(t,s,col,'B7',.10,sh=.95)
    def f(F,t_):
        u=t_-t0
        if u<0 or t_>=t1: return
        a=clamp(u/.12)*clamp((t1-t_)/.1); h=Q.shape[1]/2-pads(s); rect(F,540-h-22,cy-s*.52,540-h-14,cy+s*.52,AC,a); blit(F,Q,540+4,cy+10*(1-ease(u/.2)),1,0,a)
    return f
def num_(v0,v1,t0,dur,size,cy,fmt='{:,.0f}',col=None,t1=1e9): ev('count',t0,t0+dur,v1); return count(v0,v1,t0,dur,lambda v:fmt.format(v),size,col or AC,540,cy,t1,ax=.5,mw=900)
def st(t,cx,cy,t0,s=110,col=RED,rot=-6,t1=1e9): ev('stamp',t0); return stamp(t,cx,cy,t0,fit(t,s,820),col,rot,t1)
def shake(ts,a=20,z=1.03):
    def f(F,t):
        u=min([t-q for q in ts if t>=q] or [9])
        if u<.42: q=a*math.exp(-u*11); zz=1+(z-1)*math.exp(-u*7); M=np.float32([[zz,0,W/2*(1-zz)+q*math.sin(u*95)],[0,zz,H/2*(1-zz)+q*math.cos(u*83)]]); F[:]=cv2.warpAffine(F,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    return f
def cop(k=.75,t0=0,t1=1e9):   # red and blue police light sweeping over a real photo
    g=np.repeat(np.repeat(np.clip(1-np.arange(W,dtype=np.float32)/820,0,1)[None]**1.5,H,0)[...,None],3,2)
    def f(F,t):
        if not t0<=t<t1: return
        p=(t*2.6)%1; R_=clamp(math.sin(p*math.pi*2)*1.6); B_=clamp(-math.sin(p*math.pi*2)*1.6); cv2.add(F,(g*np.array((40,30,240),np.float32)*k*R_).astype(np.uint8),F); cv2.add(F,(g[:,::-1]*np.array((255,90,30),np.float32)*k*B_).astype(np.uint8),F)
    return f
def low(op=.62,y=1230,h=300,t0=-1,t1=1e9):   # soft dark band so words read on top of footage
    def f(F,t):
        a=op*clamp((t-t0)/.15)*clamp((t1-t)/.15)
        if a<=.01: return
        a0,a1=max(0,y-h),min(H,y+h); B=memo(('bd',h),lambda:np.repeat(np.repeat((np.exp(-((np.arange(2*h)-h)/(h*.46))**2)*255).astype(np.uint8)[:,None,None],W,1),3,2)); b=B[a0-(y-h):a0-(y-h)+a1-a0]; cv2.multiply(F[a0:a1],255-cv2.convertScaleAbs(b,alpha=a),F[a0:a1],1/255.)
    return f
def tpt(c,f,x,y):   # clip pixel -> tall screen
    a0,b0,top,bot,K,_=tall.T[c]; h_,w_=1080,{'catch':1287,'strip':1572}.get(c,1171); vh=h_*(bot-top); vw=vh*9/16; x0=min(w_-vw,max(0,w_*float(np.interp(f,list(K),list(K.values())))-vw/2)); return (x-x0)*1080/vw,(y-h_*top)*1920/vh
def track(c,clip,ts,K,a,b,rx=120,ry=140,col=(255,214,60)):   # ring that follows a player. K: {frame:(x,y)} in clip pixels
    ev('ring',a)
    def f(F,q):
        if not a<=q<b: return
        fr=clip.src(q-ts)*clip.fr; x,y=[float(np.interp(fr,list(K),[v[i] for v in K.values()])) for i in (0,1)]; X,Y=tpt(c,fr,x,y); e=ease((q-a)/.22); k=1.7-.7*e; o=clamp((b-q)/.1)
        for cc,th in (((0,0,0),17),(col,10)): cv2.ellipse(F,(int(X),int(Y)),(int(rx*k),int(ry*k)),0,-80,-80+360*min(1,(q-a)/.3),bgr(cc),th,cv2.LINE_AA)
    return f
def spr2(S_,cx,cy,t0,sc=1.,rot=0,t1=1e9):
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        e=ease(u/.35); blit(F,S_,cx,cy+160*(1-e),sc*(1+.01*min(u,4)),rot,clamp(u/.12)*clamp((t1-t)/.1))
    return f
IG=os.environ.get('IG')=='1'   # IG=1: the Instagram version ("Follow for more", "full countdown on YouTube, link in bio")
def followbtn(tp,cy,t0,t1=1e9,s=.74):   # one button, pressed by the pointer
    def pill(on):
        def mk():
            z='FOLLOWING' if on else 'FOLLOW FOR MORE'; im=Image.new('RGBA',(1560,320),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((20,40,1540,280),120,fill=(70,70,78,255) if on else (244,243,240,255)); d.text((780,160),z,font=font(132,'An'),fill=(255,255,255,255) if on else (20,20,24,255),anchor='mm'); return pm(im.resize((780,160),Image.LANCZOS))
        return memo(('fb',on),mk)
    def cur():
        def mk(): im=Image.new('RGBA',(200,240),(0,0,0,0)); d=ImageDraw.Draw(im); P=[(30,20),(30,190),(72,152),(100,216),(132,202),(104,140),(160,136)]; d.polygon(P,fill=(255,255,255,255)); d.line(P+[P[0]],fill=(12,12,16,255),width=12,joint='curve'); return pm(im.resize((92,110),Image.LANCZOS))
        return memo(('cu',),mk)
    def f(F,t):
        u=t-t0
        if u<0 or t>=t1: return
        o=clamp((t1-t)/.2); e=1-ease(u/.4); q=1-.10*math.exp(-((t-tp)/.07)**2)+.05*math.exp(-((t-tp-.2)/.09)**2); blit(F,pill(t>=tp),540,cy+140*e,s*q,0,o*clamp(u/.15)); a=eio((t-t0-.15)/max(.2,tp-t0-.2)); blit(F,cur(),980+(690-980)*a,cy+320+(cy+30-cy-320)*a+8*math.exp(-((t-tp)/.07)**2),s,0,o,.15,.08)
    return f
def btns(tl,cy=1190):   # like + subscribe, pressed by the pointer; no words, so it never stops the story
    if IG: ev('sub',tl+.4); return followbtn(tl+.4,cy,tl-.55,tl+1.75)
    ev('like',tl); ev('sub',tl+.75); f0=likesub(tl,tl+.75,540,cy,tl-.55,tl+1.75,.74); return f0
# ---- end card: the countdown list, only this player's name showing
def EndCard(t0):
    rows=list(range(1,8)); Y=lambda k:480+(k-1)*92
    ev('end',t0)
    def f(F,t,u,d):
        P=room(NUM); F[:]=P[40:40+H,60:60+W]; dim(F,.8); v=t-t0
        blit(F,T('7 STARS WHO LOST EVERYTHING',fit('7 STARS WHO LOST EVERYTHING',60,860,'B7',.06),WHT,'B7',.06),540,290,1,0,clamp(v/.12)); rect(F,300,352,780,358,AC,clamp(v/.2))
        for k in rows:
            a=clamp((v-.03*k)/.12); me=k==NUM; y=Y(k); q=.5+.5*math.sin(t*5); 
            if a<=0: continue
            if me: e=ease((v-.25)/.25); blit(F,box(900,88,18,AC,255),540,y,1+.05*(1-e),0,a); c1=INK
            else: blit(F,box(860,78,16,(26,28,36),235,(66,68,80),3),540,y,1,0,a); c1=GLD if k==1 else (150,150,158)
            blit(F,T(str(k),70,c1,'An',sh=0),170,y,1,0,a); 
            if me: blit(F,T(NAME[k],62,INK,'An',.03,sh=0),240-pads(62),y,1,0,a,0)
            else: blit(F,T('?  ?  ?  ?  ?',48,c1,'M9',.02,sh=0),560,y,1,0,a*(.45+.55*q if k==1 else .62))
    return f
def endels(t0):
    if IG: ev('sub',t0+2.7); return [slam(f"ONLY #{NUM}",190,1165,t0+.20,WHT,glow=None,k0=.7),lab('FULL COUNTDOWN ON YOUTUBE',1290,t0+1.1,54),lab('LINK IN BIO',1355,t0+1.35,54),followbtn(t0+2.7,1455,t0+1.6)]
    ev('like',t0+2.15); ev('sub',t0+2.7); return [slam(f"ONLY #{NUM}",190,1180,t0+.20,WHT,glow=None,k0=.7),lab('FULL VIDEO ON THE CHANNEL',1310,t0+1.1,54),likesub(t0+2.15,t0+2.7,540,1425,t0+1.5,1e9,.74)]
exec(open(D+f'spec_{NM}.py').read())
S(TC,EndCard(TC),endels(TC),tr='zoom',cap=False,fx=[shake([TC+.02],22)])
SH.sort(key=lambda x:x['t'])
for i,x in enumerate(SH): x['d']=(SH[i+1]['t'] if i+1<len(SH) else TOT)-x['t']
ST=[x['t'] for x in SH]
# ---- captions: two or three words at a time, big, the spoken word lights up
def pages():
    P=[]; c=[]
    for i,q in enumerate(WD):
        c.append(q); n=WD[i+1] if i+1<len(WD) else None; L=len(' '.join(x[0] for x in c))
        if n is None or q[0][-1] in '.?!,' or n[3:]!=q[3:] or n[1]-q[2]>.35 or len(c)>=3 and L>=9 or L+1+len(n[0])>17: P.append(c); c=[]
    O=[]   # no single tiny word left alone if it fits with a neighbour
    for c in P:
        if O and O[-1][-1][3:]==c[0][3:] and (len(' '.join(x[0] for x in c))<=3 or len(' '.join(x[0] for x in O[-1]))<=3) and O[-1][-1][0][-1] not in '.?!' and len(' '.join(x[0] for x in O[-1]+c))<=19: O[-1]=O[-1]+c
        else: O.append(c)
    return [(c[0][1]-.05,min(O[i+1][0][1]-.05 if i+1<len(O) else c[-1][2]+.35,c[-1][2]+.45),c) for i,c in enumerate(O)]
CP=pages(); CX=[c[0] for c in CP]; CY=1395
def capspr(c,hot):
    def mk():
        s=88; ws=[q[0].upper() for q in c]; fn=lambda s:font(s,'M9'); wd=lambda s:sum(fn(s).getlength(x) for x in ws)+fn(s).getlength(' ')*(len(ws)-1)
        while wd(s)>900: s-=2
        f=fn(s); sp=f.getlength(' '); im=Image.new('L',(int(wd(s))+120,190),0); d=ImageDraw.Draw(im); x=60; P=[]
        for z in ws: P.append(x); d.text((x,126),z,font=f,fill=255,anchor='ls',stroke_width=9); x+=f.getlength(z)+sp
        o=Image.new('RGBA',im.size,(0,0,0,0)); o.putalpha(im.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.75))); e=Image.new('RGBA',im.size,(8,9,13,0)); e.putalpha(im); o.alpha_composite(e); t_=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(t_); hc=tuple(int(v+(255-v)*.12) for v in AC)
        for i,z in enumerate(ws): d.text((P[i],126),z,font=f,fill=(hc if i==hot else (250,249,245))+(255,),anchor='ls')
        o.alpha_composite(t_); return pm(o)
    return memo(('cap',id(c),hot),mk)
def caption(F,t):
    i=bisect.bisect_right(CX,t)-1
    if i<0 or t>=CP[i][1]: return
    a,b,c=CP[i]; hot=max([j for j,q in enumerate(c) if t>=q[1]-.03] or [0]); evict('cap',20); u=t-a; blit(F,capspr(c,hot),540,CY,.90+.10*back(u/.16),0,clamp(u/.05))
def whip(F,q,dr): n=int(8+130*q); F[:]=cv2.blur(F,(n|1,1)); F[:]=cv2.warpAffine(F,np.float32([[1,0,int(dr*q*240)],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT_101)
def zoomt(F,q,inn):
    z=1+.35*q if inn else 1+.22*q; s=cv2.resize(F,(W//2,H//2),interpolation=cv2.INTER_AREA); A=np.zeros((H//2,W//2,3),np.uint16)
    for i in range(6): zz=z*(1+.10*q*i/5); A+=cv2.warpAffine(s,np.float32([[zz,0,W/4*(1-zz)],[0,zz,H/4*(1-zz)]]),(W//2,H//2),borderMode=cv2.BORDER_REFLECT_101)
    F[:]=cv2.resize((A//6).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
def frame(t):
    i=max(0,bisect.bisect_right(ST,t)-1); s=SH[i]; F=np.zeros((H,W,3),np.uint8); u=t-s['t']; d=s['d']; s['bg'](F,t,u,d)
    if getattr(s['bg'],'dust',0): dust(F,t,NUM)
    for e in s['els']: e(F,t)
    tr=s['tr']; nt=SH[i+1]['tr'] if i+1<len(SH) else 'cut'; lft=d-u; dr=1 if i%2 else -1
    if tr=='whip' and u<.16: whip(F,(1-u/.16)**2,dr)
    if tr=='zoom' and u<.18: zoomt(F,(1-u/.18)**2,True)
    if nt=='whip' and lft<.08 and d>.6: whip(F,(1-lft/.08)**2*.8,dr)
    if nt=='zoom' and lft<.08 and d>.6: zoomt(F,(1-lft/.08)**2*.7,False)
    if s['cap']: caption(F,t)
    if tr=='flash' and i and u<.16: flash(F,.65*(1-u/.16)**2)
    for f in s['fx']: f(F,t)
    return F
if __name__=='__main__':
    m=sys.argv[1]
    if m in('pick','sheet'):
        R=[]; L=[x.split(':') for x in sys.argv[3:]] if m=='pick' else [(i,f) for i in range(len(SH)) for f in ((.35,.92) if SH[i]['d']>1.6 else (.7,))]
        for i,fr in L: i=int(i); t=SH[i]['t']+SH[i]['d']*float(fr); q=cv2.resize(frame(t),(270,480),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{i} {t:.1f}',(4,14),0,.45,(0,255,255),1); R.append(q)
        while len(R)%8: R.append(R[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R[j:j+8]) for j in range(0,len(R),8)]))
    if m=='at': [cv2.imwrite(f'at_{NM}_{x}.jpg',frame(float(x)),[1,92]) for x in sys.argv[2:]]
    if m=='part':
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; b=min(b,round(TOT*60)); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-threads','1','-g','120',o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame((n+.5)/60).tobytes())
        p.stdin.close(); p.wait()
    if m=='info': print(NM,round(TOT,2),'s',len(SH),'shots',[(round(x['t'],1),x['tr']) for x in SH])
