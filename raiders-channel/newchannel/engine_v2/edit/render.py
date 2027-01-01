# render.py: captions, name tag, transitions; frame(t); python3 render.py part A B out.mp4 | sheet out.jpg i0 i1 frac | at t1 t2 ...
import sys,subprocess,math
import os; PG=.50; exec("from %s import *"%os.environ.get("PLAN","plan")); endshots()
def caps():   # one line at a time: phrases first, long phrases split into even halves
    P=[];cur=[]
    for i,q in enumerate(WD):
        cur.append(q); nx=WD[i+1] if i+1<len(WD) else None
        if nx is None or nx[3]!=q[3] or nx[4]!=q[4] or q[0][-1] in '.?!' or nx[1]-q[2]>.55 or (q[0][-1]==',' and len(' '.join(x[0] for x in cur))>=16 and len(' '.join(x[0] for x in cur))+0<999): P.append(cur); cur=[]
    Q=[]   # glue very short tails to the phrase before them
    for c in P:
        tx=lambda z:len(' '.join(x[0] for x in z))
        if Q and tx(c)<9 and tx(Q[-1])+tx(c)<42 and Q[-1][-1][0][-1]==',' : Q[-1]=Q[-1]+c
        else: Q.append(c)
    L=[]; weak=('the','a','an','to','of','in','at','his','and','for','with','on','from','per','but','that','was','he','they','about','more','one','could','would')
    for c in Q:
        ln=len(' '.join(x[0] for x in c)); n=max(1,math.ceil(ln/39)); rest=c
        for m in range(n,1,-1):
            tot=len(' '.join(x[0] for x in rest)); best=None; acc=0
            for i,x in enumerate(rest[:-1]):
                acc+=len(x[0])+1; w_=abs(acc-tot/m)+(7 if nz(x[0]) in weak else 0)-(4 if x[0][-1]==',' else 0)
                if best is None or w_<best[0]: best=(w_,i+1)
            L.append(rest[:best[1]]); rest=rest[best[1]:]
        L.append(rest)
    O=[]
    for i,c in enumerate(L):
        a=c[0][1]-.06; b=L[i+1][0][1]-.06 if i+1<len(L) else c[-1][2]+.4; O.append((a,min(b,c[-1][2]+.55),c))
    return O
CP=caps(); CX=[c[0] for c in CP]; CF='M8'; CSZ=50
def capspr(c,hot,k):
    def mk():
        f=font(CSZ,CF); sp=f.getlength(' ')*1.02; ws=[q[0] for q in c]; wd=sum(f.getlength(x) for x in ws)+sp*(len(ws)-1); im=Image.new('L',(int(wd)+120,130),0); d=ImageDraw.Draw(im); x=60; P=[]
        for x_ in ws: P.append(x); d.text((x,84),x_,font=f,fill=255,anchor='ls'); x+=f.getlength(x_)+sp
        a=im.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(5)).point(lambda v:min(255,int(v*1.35))); o=Image.new('RGBA',im.size,(0,0,0,0)); o.putalpha(a.point(lambda v:int(v*.88))); t_=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(t_)
        for i,x_ in enumerate(ws): d.text((P[i],84),x_,font=f,fill=(tuple(int(v+(255-v)*.18) for v in ACC[k]) if i==hot else (250,249,245))+((255,) if i<=hot else (150,)),anchor='ls')
        o.alpha_composite(t_); return pm(o)
    return memo(('cap',id(c),hot,k),mk)
def caption(F,t,k):
    import bisect
    i=bisect.bisect_right(CX,t)-1
    if i<0 or t>=CP[i][1]: return
    a,b,c=CP[i]; hot=max([j for j,q in enumerate(c) if t>=q[1]-.03] or [0]); evict('cap',40); u=t-a; lum=float(cv2.resize(F[960:1060,460:1460],(8,2),interpolation=cv2.INTER_AREA).mean()); op=clamp((lum-60)/90)*.62
    if op>.02: B=memo(('cb',),lambda:np.repeat(np.repeat((np.exp(-((np.arange(200)-125)/52.)**2)*255).astype(np.uint8)[:,None,None],W,1),3,2)); cv2.multiply(F[880:1080],255-cv2.convertScaleAbs(B,alpha=op),F[880:1080],1/255.)
    blit(F,capspr(c,hot,k),W/2,1016+8*(1-ease(u/.14)),1,0,clamp(u/.10)*clamp((b-t)/.08))
def nametag(F,t,k,since):
    a=clamp((t-since)/.3)
    if a<=0: return
    c=ACC[k]; L_,R_=TAG[k]; blit(F,memo(('tb',),lambda:np.dstack([np.zeros((150,760,3),np.uint8),(np.clip(1-np.hypot((np.arange(760)[None,:]-170)/560.,(np.arange(150)[:,None]-61)/78.),0,1)*150).astype(np.uint8)])),380,75,1,0,a); rect(F,54,40,60,82,c,a); blit(F,T(L_,48,c,'An',sh=.5),76-pads(48),61,1,0,a,0); w_=tw(L_,48); blit(F,T(R_,32,WHT,'B7',.08,sh=.6),76+w_+18-pads(32),62,1,0,a*.94,0)
TT={}   # tag appears after each title card
for x in SH:
    if getattr(x['bg'],'card',False): TT[x['bg'].k]=x['t']+x['d']+.2
def whip(F,q,dr):   # q 0..1 strength; slide and smear sideways
    n=int(8+150*q); F[:]=cv2.blur(F,(n|1,1)); dx=int(dr*q*360); M=np.float32([[1,0,dx],[0,1,0]]); F[:]=cv2.warpAffine(F,M,(W,H),borderMode=cv2.BORDER_REFLECT_101)
def zoomt(F,q,inn):
    z=1+.35*q if inn else 1+.22*q; s=cv2.resize(F,(W//2,H//2),interpolation=cv2.INTER_AREA); A=np.zeros((H//2,W//2,3),np.uint16)
    for i in range(6): zz=z*(1+.10*q*i/5); M=np.float32([[zz,0,W/4*(1-zz)],[0,zz,H/4*(1-zz)]]); A+=cv2.warpAffine(s,M,(W//2,H//2),borderMode=cv2.BORDER_REFLECT_101)
    F[:]=cv2.resize((A//6).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
ST=[x['t'] for x in SH]
def frame(t,raw=False,idx=None):
    import bisect
    i=max(0,bisect.bisect_right(ST,t)-1) if idx is None else idx; s=SH[i]; F=np.zeros((H,W,3),np.uint8); u=t-s['t']; d=s['d']; k=s['k']; bg=s['bg']; bg(F,t,u,d)
    if getattr(bg,'dust',0): dust(F,t,k)
    for e in s['els']: e(F,t)
    if getattr(bg,'film',False) or s.get('film'): film(F,t,.8)
    if s.get('tint'): tint(F,s['tint'],.12)
    for f in s.get('fx',()): f(F,t)
    if s['lab'] and k in TT and t>=TT[k]: nametag(F,t,k,TT[k])
    if raw: return F
    tr=s['tr']; nt=SH[i+1]['tr'] if i+1<len(SH) else 'cut'; lft=d-u; dr=1 if i%2 else -1
    if tr=='whip' and u<.20: whip(F,(1-u/.20)**2,dr)
    if tr=='zoom' and u<.20: zoomt(F,(1-u/.20)**2,True)
    if tr=='page' and u<PG: O=memo(('old',i),lambda:frame(s['t']-.005,True,i-1)); evict('old',2); curl(O,F,u,PG)
    if tr=='jawout' and u<.24: jaws(F,.50*(1-(u/.24)**1.6))
    if nt=='whip' and lft<.10 and d>.6: whip(F,(1-lft/.10)**2*.8,-(1 if (i+1)%2 else -1))
    if nt=='zoom' and lft<.10 and d>.6: zoomt(F,(1-lft/.10)**2*.7,False)
    if tr=='snap' and u<.44: a=15*math.exp(-u*15); jaws(F,1. if u<.12 else 1-((u-.12)/.32)**1.7,a*math.sin(u*88),a*math.cos(u*71))   # the trap shuts on the shot before, holds, then opens on this one
    if nt in ('jaw','snap') and lft<.20: q=1-lft/.20; jaws(F,q*q*q)
    if tr=='fade' and u<.6: dim(F,clamp(u/.6))
    if nt=='fade' and lft<.5: dim(F,clamp(lft/.5))
    if t>TOT-.8: dim(F,clamp((TOT-t)/.8))
    if s['cap']: caption(F,t,k)
    if tr=='flash' and u<.20: flash(F,.75*(1-u/.20)**2)
    return F
def part(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1','-g','120',out],stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(frame((n+.5)/FPS).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    m=sys.argv[1]
    if m=='part': part(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    if m=='at': [cv2.imwrite(f'at_{float(x):.2f}.jpg',frame(float(x)),[1,92]) for x in sys.argv[2:]]
    if m=='pick':
        R=[]
        for x in sys.argv[3:]: i,fr=x.split(':'); i=int(i); q=frame(SH[i]['t']+SH[i]['d']*float(fr)); q=cv2.resize(q,(640,360),interpolation=cv2.INTER_AREA); cv2.putText(q,str(i),(600,18),0,.5,(0,255,255),1); R.append(q)
        while len(R)%3: R.append(R[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R[j:j+3]) for j in range(0,len(R),3)]),[1,86])
    if m=='sheet':
        out,a,b,fr=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); R=[]
        for i in range(a,min(b,len(SH))): q=frame(SH[i]['t']+SH[i]['d']*fr); q=cv2.resize(q,(640,360),interpolation=cv2.INTER_AREA); cv2.putText(q,str(i),(600,18),0,.5,(0,255,255),1); R.append(q)
        while len(R)%3: R.append(R[0]*0)
        cv2.imwrite(out,np.vstack([np.hstack(R[j:j+3]) for j in range(0,len(R),3)]),[1,86])
