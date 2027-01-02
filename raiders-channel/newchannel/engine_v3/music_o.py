# music_o.py: the score for "Every Time Someone Outsmarted College Football". Each story sounds like its year; the music drops out for the turns
import os; os.environ['VID']='o'
import numpy as np
from mus import *
import plan_o as Q
w,s0,e0,CT,TOT=Q.w,Q.s0,Q.e0,Q.CT,Q.TOT; C_=CT; S=[]; H=[]; U=[]; K=[]
add=lambda *a,**k:S.append(sec(*a,**k))
def card_(k,g=.9): H.append((CT[k]+.03,g)); U.append((CT[k],1.5,.10))
def gap(a,b): K.append((a,b))
# opening: drumline and brass, straight in
te=w('N0','exist'); add('march',s0('N0')-.05,te-.05,110,Dm,g=1.30,L={'sn','bd','br','cr','bas','qd','str'}); H+=[(s0('N0')-.03,.9),(w('N0','banned'),.6),(w('N0','again'),.5),(w('N0','allowed'),.5)]
t1=w('N1','A')-.05; t72=s0('N1') and w('N1',"that's")-.02; add('drone',te+.3,t1,60,None,g=.5); H.append((w('N1','different'),.6))
add('low',t1,t72,100,Dk,g=.95,L={'low','tik','spc','hrt'}); U.append((t72,1.8,.12)); H.append((t72+.02,1.)); add('drone',t72,w('N1','And')-.05,60,None,g=.8,ms=(38,45,50))
add('march',w('N1','And')-.05,CT['a']-.05,110,Dm,g=1.25,L={'sn','bd','br','bas','str'}); card_('a',1.)
# 2021: modern beat. It stops dead when the defenders stop
b=CT['a']; p_=w('a1','So')-.05; add('trap',b+.02,p_,96,E5,g=1.); add('low',w('a1','If')-.05,s0('a2')-.05,96,Dk,g=.85,L={'low','tik','bas'})
tr=w('a2','he')-.05; U.append((tr,1.6,.09)); H.append((tr,.6)); add('trap',tr,s0('a3')-.05,96,E5,g=1.1,L={'808','clap','hat','br','str','arp'}); add('trap',s0('a3')-.05,s0('a4')-.05,96,Dm,g=.85,L={'808','hat','pno'}); H.append((s0('a4'),.4)); add('trap',s0('a4')-.05,w('a5','The')-.05,96,Dm,g=.92,L={'808','clap','hat','pno','str'}); add('low',w('a5','The')-.05,CT['b']-.05,96,Dk,g=.9,L={'low','pul','tik'}); card_('b')
# 2006: a Big Ten drumline
b=CT['b']; add('march',b+.02,s0('b2')-.05,104,Dm,g=.95,L={'sn','bd','bas'}); tk=w('b2','So')-.05; add('low',s0('b2')-.05,tk,104,Dk,g=.95,L={'low','tik','spc'}); H.append((tk,.5)); add('march',tk,s0('b4')-.05,104,Dm,g=1.,L={'sn','bd','qd','bas','br'}); H.append((w('b3','again'),.4))
add('low',s0('b4')-.05,w('b4','Wisconsin')-.05,104,Dk,g=.9,L={'low','pul','tik','pno'}); add('march',w('b4','Wisconsin')-.05,s0('b6')-.05,104,Hp,g=.92,L={'sn','bd','bas','str'}); add('low',s0('b6')-.05,CT['c']-.05,92,Dk,g=.9,L={'low','pul','tik'}); card_('c')
# 1903: a saloon piano on an old record
b=CT['c']; nb=w('c2','Nobody')-.05; add('rag',b+.02,nb,92,g=1.); tj=s0('c3')-.03; H.append((tj+.05,.5)); add('rag',tj+.9,s0('c4')-.05,106,g=1.05,tap=1); H.append((w('c3','touchdown') if any(q[0].lower().startswith('touchdown') for q in Q.PA['c3']) else tj,.4)); add('rag',s0('c4')-.05,s0('c5')-.05,92,g=.95)
add('rag',s0('c5')-.05,s0('c6')-.05,80,g=.95,slow=1); add('low',s0('c6')-.05,CT['d']-.05,92,Dk,g=.9,L={'low','pul','tik'}); card_('d')
# 1941: walking bass and brushes, a con man's walk
b=CT['d']; tn=w('d1','There',1)-.05; add('swing',b+.02,tn,140,g=1.,L={'bs','rd','pn'}); H.append((tn,.6)); add('swing',s0('d2')-.05,s0('d3')-.05,140,g=1.08,L={'bs','rd','pn','hn','kk'}); add('low',s0('d3')-.05,w('d4','So')-.05,84,Dk,g=.9,L={'low','tik','slow'}); add('swing',w('d4','So')-.05,w('d5','That')-.05,140,g=1.,L={'bs','rd','pn','kk'}); add('low',w('d5','That')-.05,CT['e']-.05,92,Dk,g=.9,L={'low','pul','tik'}); card_('e')
# 2010: modern again, hurry-up
b=CT['e']; z_=s0('e2')-.05; add('trap',b+.02,z_,100,Am,g=.98,L={'808','clap','hat','spc','str'}); tz=w('e2','zero'); H.append((tz,.8)); add('trap',w('e2','Tennessee')-.05,s0('e3')-.05,100,Hp,g=1.05,L={'808','clap','hat','arp','str'}); add('low',s0('e3')-.05,w('e3','Five')-.05,100,Dk,g=.95,L={'low','tik','spc'}); H.append((w('e3','Five'),.45))
add('trap',w('e3','Five')-.05,s0('e5')-.05,100,Am,g=1.,L={'808','clap','hat','pno','str'}); add('low',s0('e5')-.05,s0('e6')-.05,72,Am,g=.95,L={'slow','low'}); add('trap',s0('e6')-.05,s0('e7')-.05,100,Am,g=.92,L={'808','hat','pno','str'}); add('low',s0('e7')-.05,CT['f']-.05,92,Dk,g=.9,L={'low','pul','tik'}); card_('f')
# 1973: funk
b=CT['f']; add('funk',b+.02,s0('f1')-.05,102,g=1.,L={'cl','bs','dr'}); H.append((w('f0','Thirty') if any(q[0]=='Thirty' for q in Q.PA['f0']) else b,.5)); add('funk',s0('f1')-.05,w('f1','So')-.05,102,g=.92,L={'cl','bs'}); H.append((w('f1','no') ,.5)); add('funk',w('f1','So')-.05,s0('f5')-.05,102,g=1.05,L={'cl','bs','dr','ep','br'}); add('funk',s0('f5')-.05,s0('f6')-.05,102,g=.95,L={'bs','dr','ep'}); add('low',s0('f6')-.05,CT['g']-.05,92,Dk,g=.9,L={'low','pul','tik'}); card_('g',1.)
# 1984: synths
b=CT['g']; add('synth',b+.02,s0('g1')-.05,112,Am,g=1.,L={'bs','arp','pad','dr'}); add('synth',s0('g1')-.05,s0('g2')-.05,112,Am,g=.92,L={'bs','pad','arp'}); U.append((s0('g2'),1.4,.09)); H.append((s0('g2'),.5)); add('synth',s0('g2')-.05,s0('g4')-.05,112,Am,g=1.08,L={'bs','arp','dr','pad','led'}); H.append((w('g3','Touchdown'),.5)); add('synth',s0('g4')-.05,s0('g5')-.05,112,Am,g=.92,L={'bs','pad','arp'}); add('synth',s0('g5')-.05,w('L0','Okay')-.1,112,Am,g=.95,L={'bs','arp','dr','pad'},wt=1.6)
# the fake injury: no drums, no booms. Strings, piano, a clock
b=CT['h']; add('low',b+.1,s0('h1')-.05,66,Am,g=.85,L={'slow','low'},fin=.5); add('low',w('h1','But')-.05,s0('h2')-.05,76,Dk,g=.85,L={'low','tik','slow'}); add('low',s0('h2')-.05,w('h2','The',1)-.05 if 0 else s0('h3')-.05,76,Dk,g=.9,L={'low','tik','pul'}); add('low',s0('h3')-.05,s0('h4')-.05,70,Am,g=.9,L={'slow','low','str'})
add('low',s0('h4')-.05,s0('h5')-.05,92,Dm,g=.92,L={'pno','bas','tik','low'}); add('low',s0('h5')-.05,s0('h6')-.05,92,Dk,g=.9,L={'low','pul','tik'}); add('low',s0('h6')-.05,s0('h7')-.05,92,Dm,g=.92,L={'low','pno','bas','tik','str'}); add('low',s0('h7')-.05,CT['i']-.05,100,Dk,g=1.,L={'low','pul','spc','tik'}); card_('i',1.1)
# 2024: the biggest one
b=CT['i']; add('trap',b+.02,s0('i1')-.05,98,E5,g=1.05); add('low',s0('i1')-.05,s0('i2')-.05,98,Dk,g=.9,L={'tik','hrt','low'}); H+=[(w('i1',x),g) for x,g in (('Ten',.35),('Eleven',.45),('Twelve',.8))]; add('trap',s0('i2')-.05,w('i2','But')-.05,98,E5,g=1.05,L={'808','clap','hat','str','arp'}); add('low',w('i2','But')-.05,s0('i3')-.05,98,Dk,g=.95,L={'low','tik','spc'})
tz=w('i3','zero'); add('trap',s0('i3')-.05,tz-.02,98,E5,g=1.05,L={'808','clap','hat','spc','str'}); U.append((tz,1.8,.11)); H+=[(tz,.9),(w('i3','Oregon'),.8)]; add('march',w('i3','Oregon')-.05,s0('i4')-.05,104,Hp,g=1.,L={'sn','bd','br','cr'}); add('trap',s0('i4')-.05,s0('i6')-.05,98,Dm,g=.90,L={'808','hat','pno','str'}); add('trap',s0('i6')-.05,s0('i7')-.05,98,Dm,g=.95,L={'808','clap','hat','pno','str'})
tw_=w('i7','Well')-.05; tt=w('i7','This')-.05; add('low',tw_,tt,98,Dk,g=.95,L={'low','spc','tik'}); H.append((tt,.7)); add('march',tt,s0('Z0')-.05,108,Dm,g=1.1,L={'sn','bd','br','cr','bas','qd','str'})
# ending
te_=Q.SH[-1]['t']; add('march',s0('Z0')-.05,w('Z1','Which')-.05,100,Hp,g=.88,L={'sn','bd','bas','str'}); add('low',w('Z1','Which')-.05,w('Z1','I')-.05,100,Dk,g=.9,L={'low','tik','spc'}); H.append((w('Z1','I'),.5)); add('march',w('Z1','I')-.05,te_,104,Hp,g=.95,L={'sn','bd','bas','str','br'}); H.append((te_,.8)); add('march',te_,TOT-.3,104,Hp,g=1.25,L={'sn','bd','br','mel','str','cr','qd','bas'})
if __name__=='__main__': build(S,TOT,'mu/music_o.npy',H,U,K)
