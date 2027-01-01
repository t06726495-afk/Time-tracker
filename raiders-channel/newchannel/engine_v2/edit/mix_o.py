# mix_o.py: sound for "Every Time Someone Outsmarted College Football"
import os; os.environ['VID']='o'
from mixlib import *
ih=CT['h']; jh=s0('h4')-.1; hz_=CT['i']-.3
quiet=lambda t:False
soft=lambda t:ih-.2<t<hz_        # the fake injury: paper, clock and marker only, no booms
mute=lambda t:(s0('h0')-.2<t<s0('h1')+1.6) or (w('h2','another')-.3<t<w('h2','clock')-.1) or (w('h4','And')-.2<t<s0('h5')-.2)   # somebody is on the ground: nothing at all
W=lambda p,x,n=0:w(p,x,n)
# opening
fx('cinematic-drum-big',s0('N0')-.03,-15,cutoff=.6); crowd(.0,s0('N0')+1.9,-27,.05,1.,1); fx('riser-1s-strong',s0('N0')-.04,-27,end=True); fx('riser-1s-strong',W('N0','banned')-.03,-24,end=True); fx('reverse-whoosh-short-strong',W('N0','again'),-23,end=True); fx('riser-2s-strong',W('N1',"that's")+.55,-23,end=True); fx('cinematic-slam-massive',W('N1','72'),-14.5,cutoff=1.2); fx('digital-power-down',W('N0','exist')-.05,-24)
titles({},{},quietk=('h',))
fx('riser-1s-strong',CT['a']-.02,-23,end=True)
# 2021
ts=W('a1','stop'); fx('faller-1s-strong',ts+.1,-27,cutoff=.8); td=W('a2','touchdown'); crowd(W('a2','runs')-.3,td+1.2,-26,1.4,1.2,2); fx('swish-hard',W('a2','stutters'),-24); fx('swish-hard',W('a2','stays'),-24); fx('boom-hit-strong',td,-18,cutoff=.6); whistle(W('a4','blow')+.05,.55,-25)
# 2006
clockticks(W('b0','On'),s0('b1')-.1,-30,100); clockticks(W('b2','with') if any(q[0]=='with' for q in Q.PA['b2']) else s0('b2')+2,W('b2','So')-.1,-29,120); crowd(s0('b2'),s0('b2')+3.2,-30,.4,1.2,3); crowd(W('b4','Wisconsin'),s0('b5')-.1,-28,.3,1.,4)
# 1903
crowd(s0('c1'),s0('c1')+2.,-34,.3,1.,5); td=[q[1] for q in Q.PA['c3'] if q[0].lower().startswith('touchdown')]; td and crowd(td[0]-.6,td[0]+1.2,-31,.6,1.,6); fx('foley-fabric-slide',s0('c3')+.1,-22); fx('transform-stretch',W('c3','elastic'),-27)
# 1941: phone and typewriter
fx('phone-ring-classic',W('d0','called')-.1,-25,cutoff=1.15); fx('phone-ring-classic',W('d3','called')-.1,-25,cutoff=1.15); fx('phone-keypad',W('d5','phone')-.2,-28,cutoff=.8); fx('keyboard-typing-quick-medium',W('d1','ran')-.2,-27,cutoff=1.); fx('digital-power-down',W('d1','There',1),-25)
# 2010
clockticks(s0('e0')+2,s0('e1')-.1,-29,120); crowd(s0('e1'),s0('e2')-.1,-31,.4,.4,7); tz=W('e2','zero'); fx('time-alarm',tz,-31,cutoff=.5); crowd(W('e2','Tennessee')-.1,s0('e3')-.25,-24,.25,.15,8); whistle(s0('e3')-.05,.5,-25); [fx('digital-scan-subtle',s0('e3')+.5,-28)]; crowd(W('e4','win')-.2,s0('e5')-.3,-26,.25,1.,9)
# 1973
fx('props-box-open',W('f1','small')-.1,-29); crowd(W('f4','won')-.2,s0('f5')-.2,-27,.3,1.,10)
# 1984
crowd(s0('g0'),s0('g1')-.3,-31,.4,1.,11); crowd(W('g3','Nineteen')-.6,s0('g4')-.2,-26,.8,1.2,12); crowd(W('g4','back')-.3,W('g4','back')+1.2,-30,.3,.8,13)
# 2024
crowd(s0('i0')-.3,s0('i1')-.1,-29,.5,.5,14); clockticks(s0('i1')-.1,W('i1','Ten')-.1,-27,118); clockticks(W('i2','But'),s0('i3')-.1,-28,118); crowd(s0('i3'),W('i3','zero'),-30,.6,.3,15); crowd(W('i3','zero')+.05,s0('i4')+.5,-22.5,.12,1.6,16); fx('time-alarm',W('i3','zero'),-30,cutoff=.5); crowd(W('i7','This')-.1,W('i7','nothing')+1.,-29,.4,1.,17); crowd(W('i7','national') if any(q[0]=='national' for q in Q.PA['i7']) else e0('i7')-2,s0('Z0')+.2,-26,.3,1.2,18)
# ending
te=Q.SH[-1]['t']; fx('riser-1s-strong',te,-25,end=True); fx('boom-hit-medium',te+.04,-17); crowd(te,te+5,-31,.5,3,19)
auto(mute,soft)
AN=dict(a=('oa_s5',.115),b=('ob_s21',.115),c=('oc_s89',.115),d=('od_s55',.115),e=('oe_s21',.115),f=('of_s34',.115),g=('og_s21',.115),h=('oh_s34',.085),i=('oi_s21',.120))
if __name__=='__main__': finish(AN,dict(h=.45),'mu/music_o.npy','mu/mix_o.wav',quietk=('h',))
