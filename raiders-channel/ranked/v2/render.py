# render.py: ladder, header, captions, transitions; frame(t) and parallel part rendering
import sys,subprocess
from plan import *
NAMES={8:'BIG HANDS',7:'LONG ARMS',6:'HEIGHT',5:'JUMPING',4:'SIZE + STRENGTH',3:'FLEXIBILITY',2:'EXPLOSIVENESS',1:'SPEED'}
RT=[((sec(k) if k>1 else T1)-.04,k) for k in range(8,0,-1)]; SLAM=[(s['t'],s['t']+s['d']) for s in SH if s['slam']]
LY=lambda k:372+(k-1)*112
def rung(k,st):   # st: 0 upcoming, 1 done, 2 current
    c=ACC[k]
    def mk():
        im=Image.new('RGBA',(200,200),(0,0,0,0)); d=ImageDraw.Draw(im)
        if st==0: d.rounded_rectangle((28,28,171,171),30,fill=(12,12,17,235),outline=(120,120,132,255),width=6); f=(215,215,222,255)
        elif st==1: q=tuple(int(v*.42) for v in c); d.rounded_rectangle((28,28,171,171),30,fill=q+(245,),outline=c+(255,),width=6); f=tuple(int(255*.55+v*.45) for v in c)+(255,)
        else: d.rounded_rectangle((20,20,179,179),36,fill=c+(255,),outline=(255,255,255,255),width=10); f=(10,10,14,255)
        d.text((100,102),str(k),font=font(96,'900'),fill=f,anchor='mm'); return pm(im.resize((100,100),Image.LANCZOS))
    return memo(('rung',k,st),mk)
def ladder(F,t):
    a=1.; x=64; tb=w('O','this')
    if t<tb: a=clamp((t-w('O','only'))/.3)
    if t>=END-0 : a=0
    if a<=0: return
    tE=sec('E'); 
    if t>=tE: a*=1-clamp((t-tE)/.2)
    cur=0; t0=0
    for s,k in RT:
        if t>=s: cur=k; t0=s
    if t<RT[0][0]:
        if t<w('O','this'): cur=2; t0=w('O','number')
        elif w('O','from')<=t<w('O','to'): cur=8; t0=w('O','from')
        elif t>=w('O','to'): u=(t-w('O','to'))/.7; cur=max(1,8-int(clamp(u)*7.99)); t0=w('O','to')+.7*(8-cur)/8
    blit(F,memo('spine',lambda:box(10,LY(8)-LY(1),5,(120,120,132),150)),x,(LY(1)+LY(8))/2,1,0,a*.8)
    for k in range(1,9):
        st=2 if k==cur else (1 if (cur and k>cur and t>=RT[0][0]) else 0); q=1.
        if st==2: u=t-t0; q=1.28+.5*max(0,1-u/.25)+.03*math.sin(t*5)
        if t<tb and t>=w('O','only') and st!=2: q=.9
        blit(F,rung(k,st),x+(10 if st==2 else 0),LY(k),q,0,a)
def header(F,t):   # name of the current rank, small, above the ladder
    if t<RT[0][0] or t>=sec('E'): return
    k=[k for s,k in RT if t>=s][-1]; s0=[s for s,q in RT if q==k][0]; e=[b for a,b in SLAM if a<=s0+.1<=b]
    if not e or t<e[0]-.05 or (k==2 and t>=sec(1)): return
    def mk():
        f=font(40,'900'); tx=NAMES[k]; W_=int(f.getlength(tx)+44); im=Image.new('RGBA',(W_+20,90),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((8,10,W_+8,74),14,fill=(10,10,14,235) if k>1 else (10,10,10,255),outline=ACC[k]+(255,),width=4); d.text((30,43),tx,font=f,fill=ACC[k]+(255,),anchor='lm'); return pm(im)
    P=memo(('hd',k),mk); u=t-e[0]; blit(F,P,20-300*(1-ease(u/.35)),272,1,0,clamp(u/.15),0,.5)
# ---------- captions
SUB={('nine','inches'):'9 INCHES',('nine','and','a','quarter'):'9¼ INCHES',('three','rings'):'3 RINGS',('thirty-four','inches'):'34 INCHES',('thirty-two','and','five','eighths'):'32⅝ INCHES',('fourteen','pressures'):'14 PRESSURES',('thirty-five','inches'):'35 INCHES',('twenty-three','sacks'):'23 SACKS',('six-five',):'6\'5"',('eleven','straight'):'11 STRAIGHT',('thousand-yard',):'1,000-YARD',('twenty','twenty-two'):'2022',('fourth','and','eighteen'):'4TH & 18',('thirty-two','yards'):'32 YARDS',('six-three',):'6\'3"',('two','forty-seven'):'247',('twenty','twenty'):'2020',('two','thousand','yards'):'2,000 YARDS',('six-eight',):'6\'8"',('three','sixty-five'):'365',('two','thousand','and','five','yards'):'2,005 YARDS',('two','seventy-two'):'272',('forty-one','inches'):'41 INCHES',('twenty-three','point','two','four','miles','an','hour'):'23.24 MPH',('four','two','two'):'4.22',('eleven','touchdowns'):'11 TOUCHDOWNS',('fifty-four',):'54',('down','ten'):'DOWN 10',('third','and','fifteen'):'3RD & 15',('forty-four','yards'):'44 YARDS',('twenty-one','straight'):'21 STRAIGHT',('two','later'):'2 LATER'}
SM={'a','an','the','of','to','in','on','at','and','he','his','is','was','for','it','so','by','with','from','or','as'}
def caps():
    W_=[];i=0
    while i<len(WD):
        for n in range(7,0,-1):
            g=WD[i:i+n]; key=tuple(nm(x[0]) for x in g)
            if len(g)==n and key in SUB and len({x[3] for x in g})==1: W_.append([SUB[key],g[0][1],g[-1][2],g[0][3],g[-1][0][-1] in '.,?!:']); i+=n; break
        else: x=WD[i]; W_.append([x[0].strip('.,?!:').upper(),x[1],x[2],x[3],x[0][-1] in '.,?!:']); i+=1
    C=[];c=[]
    for x in W_:
        if c and (c[-1][4] or c[-1][3]!=x[3] or len(c)>=3 or tw(' '.join(y[0] for y in c+[x]),92)>770): C.append(c); c=[]
        c.append(x)
    C.append(c)
    for j in range(len(C)-1):   # don't leave a lonely small word
        if len(C[j+1])==1 and C[j+1][0][0].lower() in SM and not C[j][-1][4]: pass
    return C
CP=caps(); nocap=[(s['t'],s['t']+s['d']) for s in SH if not s['cap']]+HIDE
def caption(F,t,k):
    for j,c in enumerate(CP):
        a=c[0][1]-.03; b=CP[j+1][0][1]-.03 if j+1<len(CP) else 1e9; b=min(b,c[-1][2]+.35)
        if a<=t<b:
            if any(p-.02<=c[0][1]+.06<q for p,q in nocap) or any(p<=t<q for p,q in nocap): return
            tx=[x[0] for x in c]; s=fit(' '.join(tx),92,780); sp=tw(' ',s)*1.05; ws=[tw(x,s) for x in tx]; tot=sum(ws)+sp*(len(ws)-1); x=510-tot/2; u=t-a; z=.86+.14*back(u/.13,2.4)
            for y,w_ in zip(c,ws):
                on=y[1]-.03<=t and (y is c[-1] or t<c[c.index(y)+1][1]-.03); col=(ACC[k] if k not in (0,1) else (255,222,0)) if on else WHT
                blit(F,T(y[0],s,col,stroke=11,sh=0),510+(x+w_/2-510)*z,1392,z*(1.05 if on else 1)); x+=w_+sp
            return
# ---------- embers
RN=np.random.default_rng(9); EM=[(RN.uniform(0,W),RN.uniform(0,H),RN.uniform(20,90),RN.uniform(.3,1.),RN.uniform(0,6)) for _ in range(20)]
def embers(F,t,k):
    if k==1: return
    c=ACC[k]; S_=memo(('em',k),lambda:(lambda g:np.dstack([g*c[2],g*c[1],g*c[0],g*150]).clip(0,255).astype(np.uint8))(np.exp(-((np.mgrid[0:28,0:28][0]-14)**2+(np.mgrid[0:28,0:28][1]-14)**2)/22.)))
    for x,y,v,s,p in EM: blit(F,S_,(x+30*math.sin(t*.8+p))%W,H-((H-y)+v*t*1.6)%H,.5+s,0,.75*(.6+.4*math.sin(t*3+p)))
# ---------- a frame
def layer(i,t):
    s=SH[i]; F=np.empty((H,W,3),np.uint8); s['bg'](F,t,t-s['t'],s['d']); k=s['k']
    if isinstance(s['bg'],(Photo,Mix)) : embers(F,t,k)
    for el in s['els']: el(F,t)
    return F
def frame(t):
    i=max(j for j,s in enumerate(SH) if t>=s['t'] or j==0); s=SH[i]; u=t-s['t']; F=layer(i,t); nx=SH[i+1] if i+1<len(SH) else None; sg=1 if i%2 else -1
    def whip(F,x,sg): 
        k=int(260*x)|1; F=cv2.warpAffine(F,np.float32([[1,0,sg*420*x],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT_101); return cv2.blur(F,(k,1)) if k>3 else F
    def zoom(F,x):
        z=1+.55*x; o=cv2.warpAffine(F,np.float32([[z,0,W/2*(1-z)],[0,z,H*.42*(1-z)]]),(W,H)); z2=1+.35*x; q=cv2.warpAffine(F,np.float32([[z2,0,W/2*(1-z2)],[0,z2,H*.42*(1-z2)]]),(W,H)); return cv2.blur(cv2.addWeighted(o,.5,q,.5,0),(int(24*x)|1,int(24*x)|1))
    if s['tr']=='whip' and u<.15: F=whip(F,(1-u/.15)**2,sg)
    elif s['tr']=='zoom' and u<.15: F=zoom(F,(1-u/.15)**2)
    elif s['tr']=='flash' and u<.14: flash(F,.62*(1-u/.14))
    if nx and s['d']>.5:
        v=nx['t']-t
        if nx['tr']=='whip' and v<.07: F=whip(F,(1-v/.07)**2,1 if i%2 else -1)
        elif nx['tr']=='zoom' and v<.07: F=zoom(F,(1-v/.07)**2)
    if s['slam'] and .0<=u-.05<.35: q=(1-(u-.05)/.35)**2*13; F=cv2.warpAffine(F,np.float32([[1.014,0,-.007*W+q*math.sin(u*90)],[0,1.014,-.007*H+q*math.cos(u*77)]]),(W,H),borderMode=cv2.BORDER_REFLECT_101)
    ladder(F,t); header(F,t); caption(F,t,s['k']); return F
def part(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-g','120','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); sys.exit(p.wait())
if __name__=='__main__':
    if sys.argv[1]=='part': part(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    elif sys.argv[1]=='sheet':   # sheet a b n: contact sheet of shots a..b, n moments each
        a,b=int(sys.argv[2]),int(sys.argv[3]); fr=[.28,.9] if len(sys.argv)<5 else [float(x) for x in sys.argv[4].split(',')]; I=[]
        for i in range(a,min(b,len(SH))):
            for f in fr:
                t=SH[i]['t']+SH[i]['d']*f; F=cv2.resize(frame(t),(324,576),interpolation=cv2.INTER_AREA); cv2.putText(F,f'{i} {t:.1f}',(170,20),0,.6,(0,0,0),4); cv2.putText(F,f'{i} {t:.1f}',(170,20),0,.6,(255,255,255),1); I.append(F)
        while len(I)%8: I.append(np.zeros_like(I[0]))
        cv2.imwrite(f'sh{a:02d}.jpg',np.vstack([np.hstack(I[j:j+8]) for j in range(0,len(I),8)]),[1,88])
