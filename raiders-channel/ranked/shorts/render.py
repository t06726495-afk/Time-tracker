# render.py: captions, transitions, the mid-video like/subscribe reminder; SK=B|J|M python3 render.py part a b out | at t.. | sheet
import sys,subprocess
from plan import *
# ---------- captions
SUB={('six-eight',):'6\'8"',('three','sixty-five'):'365',('seventh',):'7TH',('sixty-six','million','dollars'):'$66 MILLION',('twenty-two','point','six'):'22.6',('miles','an','hour'):'MPH',('ten','yards'):'10 YARDS'}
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
            tx=[x[0] for x in c]; s=fit(' '.join(tx),92,780); sp=tw(' ',s)*1.05; ws=[tw(x,s) for x in tx]; tot=sum(ws)+sp*(len(ws)-1); x=540-tot/2; u=t-a; z=.86+.14*back(u/.13,2.4)
            for y,w_ in zip(c,ws):
                on=y[1]-.03<=t and (y is c[-1] or t<c[c.index(y)+1][1]-.03); col=(ACC[k] if k not in (0,1) else (255,222,0)) if on else WHT
                blit(F,T(y[0],s,col,stroke=11,sh=0),540+(x+w_/2-540)*z,1362,z*(1.05 if on else 1)); x+=w_+sp
            return
# ---------- embers
RN=np.random.default_rng(9); EM=[(RN.uniform(0,W),RN.uniform(0,H),RN.uniform(20,90),RN.uniform(.3,1.),RN.uniform(0,6)) for _ in range(20)]
def embers(F,t,k):
    if k==1: return
    c=ACC[k]; S_=memo(('em',k),lambda:(lambda g:np.dstack([g*c[2],g*c[1],g*c[0],g*150]).clip(0,255).astype(np.uint8))(np.exp(-((np.mgrid[0:28,0:28][0]-14)**2+(np.mgrid[0:28,0:28][1]-14)**2)/22.)))
    for x,y,v,s,p in EM: blit(F,S_,(x+30*math.sin(t*.8+p))%W,H-((H-y)+v*t*1.6)%H,.5+s,0,.75*(.6+.4*math.sin(t*3+p)))
MIDL=upto(likesub(MID[0],MID[0]+.75,MID[0]+1.2,cx=540,cy=MIDY,k=.70,dy=-240 if MIDY<900 else 200),MID[0],MID[0]+MID[1])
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
    caption(F,t,s['k']); MIDL(F,t); return F
def part(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-g','120','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); sys.exit(p.wait())
if __name__=='__main__':
    if sys.argv[1]=='part': part(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    elif sys.argv[1]=='at':
        for x in sys.argv[2:]: cv2.imwrite(f'at_{SK}_{x}.jpg',frame(float(x)),[1,92])
    elif sys.argv[1]=='sheet':   # n moments per shot
        fr=[float(x) for x in sys.argv[2].split(',')]; I=[]
        for i,s in enumerate(SH):
            for f in fr: t=s['t']+s['d']*f; F=cv2.resize(frame(t),(297,528),interpolation=cv2.INTER_AREA); cv2.putText(F,f'{i} {t:.1f}',(8,522),0,.55,(0,0,0),4); cv2.putText(F,f'{i} {t:.1f}',(8,522),0,.55,(255,255,255),1); I.append(F)
        while len(I)%8: I.append(np.zeros_like(I[0]))
        cv2.imwrite(f'sh_{SK}.jpg',np.vstack([np.hstack(I[j:j+8]) for j in range(0,len(I),8)]),[1,86]); print(SK,len(SH),'shots',round(END,2),'s; reminder at %.0f-%.0f%%'%(100*MID[0]/END,100*sum(MID)/END))
