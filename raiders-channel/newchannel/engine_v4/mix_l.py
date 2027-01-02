# mix_l.py: sound for "7 College Football Stars Who Lost Everything". Shutters, a wax pencil, film being wound on. Nothing over an injury, an illness or a death
from mixlib import *
from film import Strip,Title,Sheet7,Leader,Seq
W=w; Bt,BE=Q.B_,Q.BE
mute=lambda t:(W('62','He')-.2<t<s0('63')+6) or (W('42','tore')-1.2<t<s0('43')+.2) or (W('24','Then')-.1<t<W('24','Most')-.1) or (s0('13')-.1<t<s0('E0')-.1)
last={}
def once(k,t,gap):   # the same kind of sound never machine-guns
    if t-last.get(k,-9)<gap: return False
    last[k]=t; return True
def shutter(t,db=-23,heavy=0): mute(t) or fx('mechanical-shutter-heavy' if heavy else 'mechanical-shutter-light',t+.01,db-2.5)
def pencil(t,d=.34,db=-24,pan=0.): mute(t) or fx('writing-pencil-draw',t+.01,db-4.5,pan,cutoff=d)
def wind(t,db=-25): mute(t) or (fx('mechanical-slider-light',t+.06,db),fx('mechanical-ratchet-light',t+.10,db-4,cutoff=.3))
def tone(t,f=1000,d=.09,db=-33): n=int(d*SR); u=np.arange(n)/SR; addf(np.sin(2*np.pi*f*u)*np.clip(u/.004,0,1)*np.clip((d-u)/.01,0,1),t,db,0,'tone')
# ---- opening
projector(W('N1','And'),W('N1','same')-.2,-31); ticks(W('N1','And')+.05,W('N1','same')-.3,9,-29,.3); fx('impact-deep-soft',W('N1','same')-.16,-19)
fx('riser-1s-strong',s0('N0')-.04,-24,end=True); fx('cinematic-drum-big',s0('N0')-.02,-15,cutoff=.7); fx('boom-hit-strong',s0('N0')-.02,-18,cutoff=.6)
for k,(x,n) in enumerate((('One',0),('One',1),('One',2),('And',0))): fx(('whoosh-fast-medium','swish-medium')[k%2],W('N0',x,n)-.02,-24,.2*(1 if k%2 else -1))
crowd(W('N0','One',1)-.1,W('N0','One',2),-29,.2,.5,1); crowd(W('N0','One',2)+.2,W('N0','And')-.1,-26,.5,.6,2); fx('boom-hit-strong',W('N0','freshman')-.02,-18,cutoff=.6); fx('boom-hit-medium',W('N0','six')+.42,-19,cutoff=.6)
ta=W('N1','all'); fx('reverse-whoosh-medium-strong',ta-.02,-22,end=True); fx('boom-drop-strong',ta+.02,-16,cutoff=1.4); fx('cinematic-drum-big',ta,-17,cutoff=.6); fx('riser-1s-strong',W('N1','15')-.3,-28,end=True); fx('boom-hit-medium',W('N1','15')+.66,-18,cutoff=.5); fx('riser-2s-strong',CT[7]-.02,-24,end=True)
# ---- title cards: the film is pulled through, stops, and the shutter fires
FREE[0]=True
for k,t in CT.items():
    if k==1: fx('mechanical-shutter-light',t+.47,-27); continue
    if k!=7: fx('riser-1s-strong',t-.02,-29,end=True)
    fx('whoosh-fast-medium',t+.10,-22); [fx('mechanical-ratchet-light',t+.05+.09*i,-26,0,1.15-.05*i,cutoff=.08) for i in range(4)]; fx('mechanical-shutter-heavy',t+.47,-16); fx('boom-drop-medium',t+.48,-19,cutoff=1.1)
FREE[0]=False
# ---- everything on screen that moves makes its own sound
for x in Q.SH:
    t,d,b=x['t'],x['d'],x['bg']; ins=lambda q:t-.1<=q<t+d
    if t<3.3: continue
    if isinstance(b,Title): continue
    if x['tr']=='adv': wind(t,-25)
    elif x['tr']=='flash' and t>35 and not mute(t) and once('sh',t,2.2): shutter(t,-26)
    elif isinstance(b,Seq) and t>35: pass
    if isinstance(b,(Strip,Sheet7)):
        for k,q in sorted(b.pos.items(),key=lambda z:z[1]): ins(q) and shutter(q,-20)
        for k,q in sorted(b.x_.items(),key=lambda z:z[1]):
            if ins(q): pencil(q,.15,-20); pencil(q+.2,.15,-21)
        for k,(s_,q) in b.note.items(): ins(q) and pencil(q,.45,-24)
        for k,q in b.ring_.items(): ins(q) and pencil(q,.45,-22)
        if isinstance(b,Strip):
            for c in b.cam[1:-1]: ins(c[0]) and not mute(c[0]) and fx('mechanical-slider-light',c[0]+.25,-27)
    if isinstance(b,Leader): tone(b.tn,db=-31); mute(t) or fx('mechanical-switch-heavy',b.tn,-21); projector(t,t+d-.05,-35)
    elif x['film'] and not mute(t): projector(t,t+d-.1,-36)
    for e in x['els']:
        g=lambda n:getattr(e,n,None)
        if g('pen') is not None and ins(e.pen): pencil(e.pen,.36,-23)
        if g('drop') is not None and ins(e.drop) and not mute(e.drop): fx('foley-card-touch',e.drop+.22,-21); fx('foley-paper-slide',e.drop+.05,-27)
        if g('ticks'): [ins(q) and not mute(q) and fx('click-tap-soft',q,-27,0,1+.03*i) for i,q in enumerate(e.ticks)]
        if g('tick') and ins(e.tick[0]) and not mute(e.tick[0]): a,c=e.tick; ticks(a+.03,c-.1,4,-31,.3); fx('impact-deep-soft',c-.12,-23)
        if g('press'): [fx('click-mouse-firm',q+.02,-20) for q in e.press]
# ---- the plays
crowd(W('71','keeps')-.2,W('71','A')+.2,-31,.8,.8,3); crowd(W('60','throw')-.1,W('60','So')+.1,-32,1.2,.3,4); crowd(W('61','scores')-.5,W('61','By')+.2,-28,.5,1.2,5); fx('boom-hit-medium',W('61','87') if any(q[0]=='87' for q in Q.PA['61']) else W('61','scores'),-20,cutoff=.5)
fx('riser-1s-soft',W('52','won')-.1,-28,end=True); crowd(W('52','won')-.1,W('52','A')+.3,-30,.3,1.2,6)
fx('boom-drop-strong',W('55','Zero')+.02,-17,cutoff=1.3); fx('riser-1s-strong',W('55','Zero')-.35,-26,end=True)
crowd(W('41','Tennessee')-.4,Bt('foot')-.2,-33,.5,.8,7); crowd(s0('44')+6,W('44','Then')-.2,-36,.6,.8,14) if 0 else None
crowd(W('31','Then')+.2,W('31','scores'),-32,1.,.2,8); crowd(W('31','scores')+.1,W('32','Ohio')-.3,-25,.25,1.6,9); fx('boom-hit-strong',W('31','scores')+.1,-18,cutoff=.6)
fx('boom-hit-medium',W('34','cut')+.02,-19,cutoff=.6); fx('boom-hit-medium',W('35','guilty')+.02,-21,cutoff=.6); fx('riser-1s-strong',W('36','He')-.05,-29,end=True)
def bell(t,db):   # the victory bell, made from scratch: a big bronze strike with its slow beating hum
    n=int(4.2*SR); u=np.arange(n)/SR; x=sum(a*np.sin(2*np.pi*f*u+i)*np.exp(-u/k) for i,(f,a,k) in enumerate(((147,.8,2.6),(148.1,.5,2.6),(294,1.,1.8),(349,.7,1.4),(441,.6,1.1),(588,.55,.8),(742,.3,.5),(882,.25,.4),(1180,.18,.25)))); addf(x/np.abs(x).max()*np.clip(u/.002,0,1)*np.clip((4.2-u)/.6,0,1)*.6,t,db,0,'bell')
for i in range(3): bell(W('36','They')+.5+1.05*i,-15-i*1.0)
crowd(s0('21'),W('21',"That's"),-32,.5,.8,10); crowd(W('25','played')-.3,W('25','Over')-.1,-30,.4,.8,11); fx('digital-power-down',W('25','For')+.1,-30) if 0 else None
te=e0('E1')+.35; fx('riser-1s-strong',te,-25,end=True); fx('boom-hit-medium',te+.03,-18)
AN={k:(f'p345_{k}_s{v}_name',.085 if k==1 else .120) for k,v in ((7,55),(6,34),(5,21),(4,34),(3,1021),(2,34),(1,55))}
if __name__=='__main__':
    finish(AN,{**{k:.62 for k in AN},1:.70,2:.42},'mu/music_l.npy','mu/mix_l.wav',mg=.30,quietk=(1,),base='../../ann/out/')
    bad=[l for l in LOG if mute(l[0])]; print('in the quiet parts:',bad)
