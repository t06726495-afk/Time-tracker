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
def phrases(ws,mx=34):   # what fits on one line, cut where a person would breathe
    R=[[]]; n=0
    for i,(w_,_) in enumerate(ws):
        if R[-1] and (n+len(w_)+1>mx or (R[-1] and ws[i-1][0][-1] in '.,!?' and n>=12)): R.append([]); n=0
        R[-1].append(i); n+=len(w_)+1
    if len(R)>1 and len(R[-1])==1 and sum(len(ws[i][0])+1 for i in R[-2])<mx-6: x_=R.pop(); R[-1]+=x_
    return R
def quote(k,who,hot=(),sz=118,cy=944,mw=1660,col=None,tail=.10,x=W/2):   # one line at a time, the words land as they are said
    b=BT[k]; ws=b['words']; R=phrases(ws); V_='o' if VID=='o' else 'n'; z0=104 if V_=='o' else 92; t0=b['t']-.06; t1=b['t']+b['d']+tail; c=(255,214,92) if V_=='o' else (206,38,34); h0=640
    G=memo(('qg2',),lambda:np.repeat(((1-.72*(lambda q:q*q*(3-2*q))(np.clip((np.arange(H,dtype=np.float32)-h0)/(H*.34),0,1)))*255).astype(np.uint8)[:,None,None],3,2).repeat(W,1)); P=[]
    for r,I in enumerate(R):
        s=' '.join(ws[i][0] for i in I); z=z0
        while tw(s,z)>mw: z-=4
        X=x-tw(s,z)/2; Q=[]
        for i in I: Q.append((i,X)); X+=tw(' '.join(ws[j][0] for j in I if j<=i)+' ',z)-tw(' '.join(ws[j][0] for j in I if j<i)+(' ' if i>I[0] else ''),z)
        P.append((ws[I[0]][1],z,Q,tw(s,z)))
    def f(F,t):
        if t<t0 or t>t1+.3: return
        a=clamp((t-t0)/.10)*clamp((t1+.3-t)/.15); import look as K; K.LIGHT[0]=0; r=max([j for j,p in enumerate(P) if t>=p[0]-.05] or [0]); ts,z,Q,wd=P[r]
        if V_=='o': cv2.multiply(F,G if a>=1 else (255-(255-G)*a).astype(np.uint8),F,1/255.); blit(F,T(who,40,(206,214,204),'B7',.04),x,cy-104,1,0,a)
        else: ac=a*clamp((t-ts+.16)/.08) if r==0 else a; rect(F,x-wd/2-44,cy-72,x+wd/2+44,cy+72,(250,249,244),ac); rect(F,x-wd/2-44,cy-72,x-wd/2-34,cy+72,c,ac); S=T(who,34,(255,255,255),'B7',.04); rect(F,x-wd/2-44,cy-124,x-wd/2-44+S.shape[1]+8,cy-72,(30,32,40),a); blit(F,S,x-wd/2-40,cy-98,1,0,a,0); K.LIGHT[0]=1
        for i,X in Q:
            u=t-ws[i][1]+.05
            if u>=0: blit(F,T(ws[i][0],z,c if ws[i][0].strip('.,!?') in hot else ((240,240,232) if V_=='o' else (30,32,40)),'An',0,0 if V_=='n' else .5),X-pads(z),cy,1,0,clamp(u/.08)*a,0)
        K.LIGHT[0]=0
    return f
