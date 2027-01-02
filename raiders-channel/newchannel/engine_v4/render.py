# render.py: captions, name tag, transitions; frame(t); python3 render.py part A B out.mp4 | sheet out.jpg i0 i1 frac | at t1 t2 ...
import sys,subprocess,math
import os; PG=.50; exec("from %s import *"%os.environ.get("PLAN","plan5")); endshots()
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
CP=caps(); CX=[c[0] for c in CP]; CF='Lk'; CSZ=46
def capspr(c,lt):
    def mk():
        f=font(CSZ,CF); tx=' '.join(q[0] for q in c); wd=f.getlength(tx); im=Image.new('L',(int(wd)+120,130),0); ImageDraw.Draw(im).text((60,84),tx,font=f,fill=255,anchor='ls'); o=Image.new('RGBA',im.size,(0,0,0,0))
        if not lt: o.putalpha(im.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(6)).point(lambda v:min(215,int(v*1.25))))
        q=Image.new('RGBA',im.size,((28,27,25) if lt else (250,249,245))+(255,)); q.putalpha(im); o.alpha_composite(q); return pm(o)
    return memo(('cap',id(c),lt),mk)
def caption(F,t,k,lt=0):
    import bisect
    i=bisect.bisect_right(CX,t)-1
    if i<0 or t>=CP[i][1]: return
    a,b,c=CP[i]; evict('cap',24); blit(F,capspr(c,lt),W/2,1016,1,0,clamp((t-a)/.08)*clamp((b-t)/.06))
def nametag(F,t,k,since,lt=0):   # his frame number and name, like the print along the edge of the film
    a=clamp((t-since)/.3); c=INK2 if lt else CRM; blit(F,T(str(k),34,(190,110,20) if lt else AMB,'Lk',sh=0 if lt else .6),56-pads(34),58,1,0,a,0); blit(F,T(NM[k],34,c,'Dm',sh=0 if lt else .6),56+tw(str(k),34,'Lk')+14-pads(34),58,1,0,a*.95,0)
TT={}   # tag appears after each title card
for x in SH:
    if getattr(x['bg'],'card',False): TT[x['bg'].k]=x['t']+x['d']+.2
ST=[x['t'] for x in SH]
def frame(t,raw=False,idx=None):
    import bisect
    i=max(0,bisect.bisect_right(ST,t)-1) if idx is None else idx; s=SH[i]; F=np.zeros((H,W,3),np.uint8); u=t-s['t']; d=s['d']; k=s['k']; bg=s['bg']; bg(F,t,u,d); lt=getattr(bg,'light',0)
    for e in s['els']: e(F,t)
    if s.get('film') or getattr(bg,'film',False): film(F,t,.7)
    if s['lab'] and k in TT and t>=TT[k]: nametag(F,t,k,TT[k],lt)
    if raw: return F
    tr=s['tr']; nt=SH[i+1]['tr'] if i+1<len(SH) else 'cut'; lft=d-u
    if tr=='adv' and u<.30:   # the film is pulled one frame on: the old picture goes, the gap between frames, the new one
        O=memo(('old',i),lambda:frame(s['t']-.005,True,i-1)); evict('old',2); gap=150; e=eio(u/.30); x=int((W+gap)*e); G=np.full((H,2*W+gap,3),(20,18,18),np.uint8); G[:,:W]=O; G[:,W+gap:]=F
        for y in range(18,H,108): cv2.rectangle(G,(W+46,y),(W+104,y+62),(206,216,220),-1)
        F=G[:,x:x+W].copy(); b=int(150*math.sin(math.pi*clamp(u/.30)))|1
        if b>3: F=cv2.blur(F,(b,1))
    if tr=='x' and u<.5: O=memo(('old',i),lambda:frame(s['t']-.005,True,i-1)); evict('old',2); cv2.addWeighted(F,sm(u/.5),O,1-sm(u/.5),0,F)
    if tr=='fade' and u<.6: dim(F,clamp(u/.6))
    if nt=='fade' and lft<.5: dim(F,clamp(lft/.5))
    if t>TOT-.8: dim(F,clamp((TOT-t)/.8))
    if tr=='flash' and u<.16: flash(F,.8*(1-u/.16)**2)
    return F
def part(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-threads','1','-g','120',out],stdin=subprocess.PIPE)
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
