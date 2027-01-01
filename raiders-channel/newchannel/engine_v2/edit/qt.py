# qt.py: a real voice on screen. The words land as they are said, with who said it and a little level meter that follows the real sound
from ph import *
import scipy.io.wavfile as _wf
BT={b['k']:b for b in json.load(open(D+f'bites_{VID}.json'))}
B_=lambda k:BT[k]['t']; BE=lambda k:BT[k]['t']+BT[k]['d']; BW=lambda k,i:BT[k]['words'][i][1]
def cs(k,t,cut0,early=.05): return BT[k]['a']-cut0+(t-early)-BT[k]['t']   # clip time at the start of a shot, so lips and sound match
def _env(k):
    def mk():
        sr,x=_wf.read(D+f'bt/{k}.wav'); n=sr//30; e=np.array([np.sqrt((x[i:i+2*n]**2).mean()) for i in range(0,len(x),n)]); return np.clip(e/np.percentile(e,92),0,1.15)
    return memo(('qenv',k),mk)
def quote(k,who,hot=(),sz=118,cy=932,mw=1660,col=None,tail=.10,x=W/2):
    b=BT[k]; c=col or ACC[KK[0]]; ws=b['words']; sp=sz*.24; wd=[tw(w_,sz) for w_,_ in ws]; qm=tw('“',sz)+6; tot=sum(wd)+sp*(len(ws)-1); rows=[list(range(len(ws)))]
    if tot>mw and tot<=mw*1.36: k_=mw/tot; sz=int(sz*k_); sp=sz*.24; wd=[tw(w_,sz) for w_,_ in ws]; qm=tw('“',sz)+6; tot=sum(wd)+sp*(len(ws)-1); mw=tot+9   # a little too long: shrink it to stay on one row
    if tot>mw:   # two rows, split where they come out closest to even (after punctuation if possible)
        best=min(range(1,len(ws)),key=lambda i:abs(sum(wd[:i])+sp*(i-1)-tot/2)-(sz*1.6 if ws[i-1][0][-1] in '.,' else 0)); rows=[list(range(best)),list(range(best,len(ws)))]
    P={}; n=len(rows)
    for r,I in enumerate(rows):
        L=sum(wd[i] for i in I)+sp*(len(I)-1); X=x-L/2; y=cy-(n-1-r)*sz*1.14
        for i in I: P[i]=(X+wd[i]/2,y); X+=wd[i]+sp
    x0=P[0][0]-wd[0]/2; xe=P[len(ws)-1][0]+wd[-1]/2; ytop=cy-(n-1)*sz*1.14; yl=ytop-sz*.5-46; t0=b['t']-.06; t1=b['t']+b['d']+tail; lw=tw(who,36,'B7',.08); h0=int(yl-120)
    G=memo(('qg',h0),lambda:np.repeat(((1-.80*(lambda q:q*q*(3-2*q))(np.clip((np.arange(H,dtype=np.float32)-h0)/(H*.30),0,1)))*255).astype(np.uint8)[:,None,None],3,2).repeat(W,1))
    def f(F,t):
        if t<t0 or t>t1+.3: return
        a=clamp((t-t0)/.10)*clamp((t1+.3-t)/.15); cv2.multiply(F,G if a>=1 else (255-(255-G)*a).astype(np.uint8),F,1/255.)
        e=_env(k); i=int((t-b['t']+b['lead'])*30); v=e[i] if 0<=i<len(e) else 0.; bx=x-(lw+62)/2
        for j,(g,ph) in enumerate(((.55,0.),(.95,1.3),(.70,2.1),(1.,.6),(.50,1.7))): hh=5+38*min(1,v*g*(.72+.28*math.sin(t*23+ph*2.2))); rect(F,bx+j*10,yl-hh/2,bx+j*10+6,yl+hh/2,c,a)
        blit(F,T(who,36,WHT,'B7',.08),bx+62-pads(36),yl,1,0,a,0)
        q=clamp((t-b['t'])/.10); blit(F,T('“',sz,c),x0-qm*.62,P[0][1],1.25-.25*ease(q),0,q*a)
        for i,(w_,tt) in enumerate(ws):
            u=t-tt+.03
            if u<0: continue
            blit(F,T(w_,sz,c if w_.strip('.,!?') in hot else WHT),P[i][0],P[i][1],1+.30*(1-ease(u/.13)),0,clamp(u/.05)*a)
        if t>=ws[-1][1]: blit(F,T('”',sz,c),xe+qm*.62,P[len(ws)-1][1],1,0,clamp((t-ws[-1][1])/.15)*a)
    return f
