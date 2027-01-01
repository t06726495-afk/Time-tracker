# mix_n.py: sound for "Why Your Team Doesn't Want the #1 Pick"
import os; os.environ['VID']='n'
from mixlib import *
W=lambda p,x,n=0:w(p,x,n)
quiet=lambda t:False
soft=lambda t:False
def jaws_(t,db=-15.5,open_=False):   # the trap shuts: metal teeth, a heavy lock, a deep hit
    fx('riser-1s-strong',t-.02,-25,end=True); fx('cinematic-metal-big',t+.02,db,cutoff=1.1); fx('mechanical-lock-heavy',t+.02,db-1.5); fx('boom-drop-medium',t+.02,db-3); HARD.append(t)
def creak(t0,t1,db=-26): fx('mechanical-ratchet-heavy',t0+.05,db,0,.8,cutoff=max(.35,min(1.3,t1-t0)))
# ---- opening
sn=Q.BE('first'); crowd(.0,sn+2.2,-29,.05,.6,1); jaws_(sn,-7.5); fx('cinematic-slam-massive',sn+.02,-11.5,cutoff=.75); fx('mechanical-latch-heavy',sn+.02,-12); fx('riser-1s-strong',W('N0','best')-.03,-25,end=True); fx('shimmer-short-bright',W('N0','best'),-27); fx('riser-2s-strong',W('N0','One')-.05,-22,end=True); fx('digital-power-down',W('N0','quarterback'),-25); fx('riser-1s-strong',W('N0','six')-.05,-24,end=True)
creak(W('N1','And'),W('N1','trap')-.1,-23); jaws_(W('N1','trap')-.02,-15)
# ---- title cards: a and g are the prize, the rest are traps
for k,t in CT.items():
    if k=='a': fx('riser-2s-strong',t+.02,-25,end=True); fx('cinematic-slam-big',t+.05,-15.5,cutoff=.9); fx('boom-drop-medium',t+.05,-19); fx('shimmer-medium-bright',t+.15,-26); HARD.append(t)
    elif k=='g': fx('riser-2s-strong',t+.02,-24,end=True); fx('cinematic-slam-big',t+.05,-15,cutoff=1.); fx('mechanical-lock-heavy',t+.35,-20,0,.9); fx('shimmer-medium-bright',t+.25,-25); HARD.append(t)
    elif k=='h': fx('riser-1s-strong',t+.02,-25,end=True); fx('cinematic-slam-big',t+.05,-16,cutoff=.9); fx('boom-drop-medium',t+.05,-19); HARD.append(t)
    else: jaws_(t+.05)
# ---- the prize
fx('digital-power-up',W('a0','cheat')+.35,-27); fx('digital-blip-clear',W('a0','code'),-24); crowd(W('a1','13')-.1,W('a1','13')+2.4,-28,.15,1.2,2); creak(W('a3','trap')-.1,W('a3','comes')+.2,-26)
# ---- trap 1
fx('digital-power-down',W('b1','zero')-.03,-25); crowd(W('b2','sacked') if any(q[0]=='sacked' for q in Q.PA['b2']) else s0('b2'),s0('b2')+2.6,-31,.3,1.,3); fx('impact-heavy-soft',W('b4','sacked'),-20,cutoff=.5); crowd(W('b4','sacked')-.5,e0('b4')+.2,-31,.5,1.,4)
# ---- trap 2
clockticks(s0('c5')+.1,W('c5','fired')-.3,-30,96); fx('phone-ring-classic',W('c5','And')+.1,-28,cutoff=1.)
# ---- trap 3
fx('money-register',W('d1','61'),-23,cutoff=1.2); clockticks(s0('d0')+4.,s0('d1')-.1,-30,98); fx('money-notes',W('d1','paid') if any(q[0]=='paid' for q in Q.PA['d1']) else e0('d1')-2,-25,cutoff=1.2); fx('money-register',W('d2','50'),-23,cutoff=1.2); fx('digital-power-down',W('d4','Nothing'),-25)
# ---- trap 4
fx('reverse-whoosh-medium-strong',W('e3','To')-.02,-22,end=True); crowd(W('e4','won')-.1,e0('e4') if 0 else W('e4','won')+3.5,-29,.3,1.2,5); fx('faller-1s-strong',W('e5','somebody')+.3,-27,cutoff=.8)
# ---- trap 5
fx('phone-ring-classic',W('f3','agent') if any(q[0]=='agent' for q in Q.PA['f3']) else s0('f3')+3,-27,cutoff=1.); clockticks(s0('L0')+.1,W('L0','But')-.2,-29,92)
# ---- the one who got out
fx('celebration-confetti',W('g0','Eric')+.1,-26); crowd(W('g3','11')-.1,e0('g3')+.3,-29,.3,1.,6); crowd(W('g4','won')-.5,e0('g4')+.3,-26,.5,1.4,7); fx('celebration-confetti',W('g4','won'),-25)
# ---- so what now
fx('foley-paper-slide',s0('h0')+.1,-25); crowd(W('h5','won')-.3,W('h5','won')+2.2,-29,.4,1.,8); crowd(W('h5','Goff',1)-.1 if sum(q[0].startswith('Goff') for q in Q.PA['h5'])>1 else s0('h5')+10,e0('h5')-2.5,-30,.4,1.,9)
# ---- ending
creak(s0('Z2'),W('Z2','trap')-.1,-24); jaws_(W('Z2','trap')-.02,-14.5); te=Q.SH[-1]['t']; fx('riser-1s-strong',te,-25,end=True); fx('boom-hit-medium',te+.04,-17); crowd(te,te+5,-31,.5,3,10)
auto(quiet,soft)
AN=dict(a=('na_s34',.115),b=('nb_s21',.115),c=('nc_s21',.115),d=('nd_s21',.115),e=('ne_s89',.115),f=('nf_s21',.115),g=('ng_s34',.120),h=('nh_s21',.110))
if __name__=='__main__': finish(AN,dict(b=.20,e=.14,f=.20,h=.10),'mu/music_n.npy','mu/mix_n.wav')
