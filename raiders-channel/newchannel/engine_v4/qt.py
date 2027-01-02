# qt.py: a real voice on screen: big serif words that land as they are said, and who is talking
import json
from film import *
from film import _ell,_line
BT={b['k']:b for b in json.load(open(D+'bites_l.json'))}
B_=lambda k:BT[k]['t']; BE=lambda k:BT[k]['t']+BT[k]['d']; BW=lambda k,i:BT[k]['words'][i][1]
def cs(k,t,cut0,early=.05): return BT[k]['a']-cut0+(t-early)-BT[k]['t']   # clip time at the start of a shot, so lips and sound match
def phrases(ws,mx=34):   # what fits on one line, cut where a person would breathe
    R=[[]]; n=0
    for i,(w_,_) in enumerate(ws):
        if R[-1] and (n+len(w_)+1>mx or (R[-1] and ws[i-1][0][-1] in '.,!?' and n>=12)): R.append([]); n=0
        R[-1].append(i); n+=len(w_)+1
    if len(R)>1 and len(R[-1])==1 and sum(len(ws[i][0])+1 for i in R[-2])<mx-6: x_=R.pop(); R[-1]+=x_
    return R

def case(ws): # sentence case
    o=[];up=True
    for w_,t in ws:
        q=w_.lower(); q=q[0].upper()+q[1:] if up or q.strip('.,!?') in ('dyer','auburn','sean','taylor','maurice','clarett','marcus','lattimore','florida','gator','oklahoma',"i've",'i','university') else q; o.append((q,t)); up=w_[-1] in '.!?'
    return o
def quote(k,who,cy=900,z=104,x=W/2,mw=1600,ax=.5,lg=True,tail=.1,mx=34,col=CRM):
    b=BT[k]; ws=case(b['words']); R=phrases(ws,mx); t0=b['t']-.06; t1=b['t']+b['d']+tail; P=[]
    for I in R:
        s=' '.join(ws[i][0] for i in I); q=z
        while tw(s,q,'Dm')>mw: q-=3
        X=x-tw(s,q,'Dm')*ax; Q=[]
        for n,i in enumerate(I): Q.append((i,X)); X+=tw(' '.join(ws[j][0] for j in I[:n+1])+(' ' if n<len(I)-1 else ''),q,'Dm')-tw(' '.join(ws[j][0] for j in I[:n])+(' ' if n else ''),q,'Dm')
        P.append((ws[I[0]][1],q,Q))
    def f(F,t):
        if t<t0 or t>t1+.25: return
        a=clamp((t-t0)/.1)*clamp((t1+.25-t)/.15)
        if lg: G=shd('B',.66); cv2.multiply(F,G if a>=1 else (255-(255-G)*a).astype(np.uint8),F,1/255.)
        r=max([j for j,p in enumerate(P) if t>=p[0]-.05] or [0]); ts,q,Q=P[r]
        if who: blit(F,T(who,32,SOFT if col==CRM else (96,92,86),'Lk',.01,sh=.5 if col==CRM else 0),x-(0 if ax else pads(32)),cy-q*.5-58,1,0,a,ax)
        for i,X in Q:
            u=t-ws[i][1]+.05
            if u>=0: blit(F,T(ws[i][0],q,col,'Dm',sh=.55 if col==CRM else 0),X-pads(q),cy+10*(1-ease(u/.2)),1,0,clamp(u/.1)*a,0)
    return f
