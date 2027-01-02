# music_l.py: the score for "7 College Football Stars Who Lost Everything". Dusty soul is the home sound; every story gets its own colour
from mus import *
import plan5 as Q
Q.endshots(); w,s0,e0,CT,TOT=Q.w,Q.s0,Q.e0,Q.CT,Q.TOT; BE,B_=Q.BE,Q.B_; S=[]; H=[]; U=[]; K=[]
add=lambda *a,**k:S.append(sec(*a,**k))
def turn(a,b,bpm=84): add('low',a-.05,b-.05,bpm,Dk,g=.88,L={'low','pul','tik'})
# ---- opening: the radio call is alone, then straight in
add('drone',.2,s0('N0')-.1,60,None,g=.55); U.append((s0('N0')-.05,1.5,.10)); t=s0('N0')-.05; tl=s0('N1')-.15
add('trap',t,tl,92,Am,g=1.2,L={'808','clap','hat','pno','str','br'}); H+=[(t+.02,.9),(w('N0','as'),.7),(w('N0','six'),.5)]
tp=w('N1','Put')-.05; add('drone',tl+.5,w('N1','lost')-.1,60,None,g=.6); H.append((w('N1','all'),1.)); add('low',w('N1','all')+.1,tp,92,Dk,g=.8,L={'low','hrt'}); add('low',tp,w('N1','And')-.05,92,Dk,g=.95,L={'low','tik','spc','hrt'}); H.append((w('N1','fifteen') if any(Q.nz(q[0])=='fifteen' for q in Q.PA['N1']) else tp,.7))
add('trap',w('N1','And')-.05,CT[7]-.05,92,Am,g=1.1,L={'808','clap','hat','pno','str'}); U.append((CT[7],1.5,.10))
# ---- 7 Dyer: title game, then the fall
b=CT[7]; H.append((b+.46,.8)); ta=s0('73')-.05; add('trap',b+.5,s0('71')-.05,96,E5,g=.95,L={'808','hat','spc','str'}); add('trap',s0('71')-.05,B_('wins')-.1,96,E5,g=1.05,L={'808','clap','hat','str','arp'}); add('trap',B_('wins')-.1,ta,96,E5,g=1.1,L={'808','clap','hat','br','str'})
add('soul',ta,w('73','That')-.05,78,SL,g=.9,L={'pd','ub'}); add('low',w('73','That')-.05,s0('74')-.05,78,Dk,g=.95,L={'low','tik','pul'}); add('soul',s0('74')-.05,s0('75')-.05,80,SL,g=.98); turn(s0('75'),CT[6])
# ---- 6 Prothro: the Alabama band, then nothing at all
b=CT[6]; H.append((b+.46,.7)); add('march',b+.5,B_('back')-.1,108,Dm,g=.95,L={'sn','bd','bas','str'}); add('march',B_('back')-.1,s0('61')-.05,108,Hp,g=1.05,L={'sn','bd','br','cr','bas'}); add('march',s0('61')-.05,s0('62')-.05,108,Hp,g=1.,L={'sn','bd','qd','br','bas'})
tb=w('62','But')-.05; tx=w('62','lands')-.1; add('low',s0('62')-.05,tb,84,Dk,g=.9,L={'low','tik'}); add('low',tb,tx,84,Dk,g=.95,L={'low','tik','hrt'}); add('low',tx,s0('63')-.05,60,Am,g=.5,L={'slow'},room=.9)
add('low',s0('63')-.05,s0('64')-.05,62,Am,g=.85,L={'slow','low'},fin=1.); add('soul',s0('64')-.05,w('64','But')-.05,80,SW,g=.95,L={'ep','ub','br'}); add('low',w('64','But')-.05,s0('65')-.05,84,Dk,g=.95,L={'low','tik','pul'}); turn(s0('65'),CT[5])
# ---- 5 Perrilloux: strut, then the count runs out
b=CT[5]; H.append((b+.46,.7)); add('low',b+.5,s0('51')-.05,96,Dk,g=.85,L={'tik','hrt'}); H.append((w('50','one'),.6)); add('funk',s0('51')-.05,s0('52')-.05,96,g=.98,L={'cl','bs','dr'}); add('funk',s0('52')-.05,s0('53')-.05,96,g=1.08,L={'cl','bs','dr','ep','br'})
add('low',s0('53')-.05,w('53',"that's" if any(Q.nz(q[0])=="that's" for q in Q.PA['53']) else 'number')-.05,96,Dk,g=.85,L={'tik','hrt'}); H.append((w('53','three'),.7)); add('low',w('53',"that's")-.05,s0('54')-.05,96,Dk,g=.95,L={'low','pul','tik','spc'}); add('soul',s0('54')-.05,s0('55')-.05,88,SL,g=1.02)
add('low',s0('55')-.05,w('55','Zero')-.35,96,Dk,g=.9,L={'tik','hrt','low'}); H.append((w('55','Zero'),1.)); turn(s0('56'),CT[4])
# ---- 4 Lattimore: soul, a quiet middle, then a coffee-house trio for the poet
b=CT[4]; H.append((b+.46,.6)); add('soul',b+.5,s0('42')-.05,72,SW,g=.95,L={'pd','ub','str'}); add('soul',s0('42')-.05,w('42','The')-.05,76,SW,g=1.,L={'ep','ub','dr','pn'}); add('low',w('42','He')-.05 if 0 else w('42','Now')-.05,s0('43')-.05,62,Am,g=.85,L={'slow','low'})
S[-2]=sec('soul',s0('42')-.05,w('42','Now')-.05,76,SW,1.,L={'ep','ub','dr','pn'})
add('soul',s0('43')-.05,s0('44')-.05,72,SL,g=.9,L={'pd','ub'}); add('swing',s0('44')-.05,s0('45')-.10,118,g=.98,L={'bs','rd','pn'}); turn(s0('45'),CT[3])
# ---- 3 Clarett: police tape, a title, a courtroom, and a bell
b=CT[3]; H.append((b+.46,.9)); add('low',b+.5,s0('31')-.05,100,Dk,g=1.,L={'low','tik','spc','hrt'}); H.append((w('30','four'),.5)); tO=w('31','Ohio')-.05; U.append((tO,1.6,.10)); H.append((tO,.6)); add('trap',tO,w('31','Then')-.05,100,E5,g=1.05,L={'808','clap','hat','str','spc'}); add('march',w('31','Then')-.05,s0('32')-.05,108,Hp,g=1.12,L={'sn','bd','br','cr','bas','str'}); H.append((w('31','scores'),.8))
add('soul',s0('32')-.05,w('32','Ohio')-.05,74,SL,g=.9,L={'pd','ub'}); add('low',w('32','Ohio')-.05,s0('33')-.05,92,Dk,g=.92,L={'low','pul','tik'}); add('low',s0('33')-.05,s0('34')-.05,92,Dm,g=.95,L={'low','pno','bas','tik'}); add('funk',s0('34')-.05,w('34','The')-.05,92,g=.95,L={'cl','bs','dr'}); H.append((w('34','cut'),.8)); add('low',w('34','The')-.05,s0('36')-.05,84,Dk,g=.9,L={'low','pul','tik'})
add('soul',s0('36')+.9,w('36','And')-.05,80,SW,g=.95,L={'ep','ub','pn'}); add('soul',w('36','And')-.05,w('36','They')-.05,80,SW,g=1.05,L={'ep','ub','dr','pn','str'}); add('soul',w('36','They')-.05,s0('37')-.05,80,SW,g=1.15,L={'ep','ub','dr','hn','str'}); add('low',s0('37')-.05,w('37','But')-.05,92,Dk,g=.95,L={'low','tik','spc'}); add('soul',w('37','But')-.05,CT[2]-.05,88,SL,g=.95)
# ---- 2 Dupree: early eighties synths
b=CT[2]; H.append((b+.46,.9)); U.append((b,1.4,.09)); add('synth',b+.5,B_('soon')-.1,104,Am,g=.98,L={'bs','arp','pad'}); add('synth',B_('soon')-.1,s0('22')-.05,104,Am,g=1.08,L={'bs','arp','dr','pad'}); H.append((w('21','239'),.6)); add('low',s0('22')-.05,s0('23')-.05,72,Am,g=.9,L={'slow','low','str'}); add('synth',s0('23')-.05,s0('24')-.05,104,Am,g=1.08,L={'bs','arp','dr','pad','led'}); H.append((w('23','six'),.5))
add('synth',s0('24')-.05,w('24','Then')-.05,104,Am,g=.95,L={'bs','pad','arp'}); add('low',w('24','Then')-.05,s0('25')-.05,62,Am,g=.85,L={'slow','low'}); tw_=w('25','Then')-.05; add('synth',s0('25')-.05,tw_,104,Am,g=.85,L={'pad','bs'}); add('synth',tw_,w('25','Over')-.05,104,Am,g=1.02,L={'bs','arp','dr','pad'}); U.append((w('25','finally'),1.4,.08)); H.append((w('25','played'),.7)); add('synth',w('25','Over')-.05,s0('26')-.05,104,Am,g=1.05,L={'bs','arp','dr','pad','led'}); add('low',s0('26')-.05,CT[1]-.05,62,Am,g=.8,L={'low','slow'})
# ---- 1 Davis: a piano and strings, no drums at all
b=CT[1]; add('low',b+.5,s0('11')-.05,60,Mj,g=.8,L={'slow','low'},fin=.8,room=.9); add('low',s0('11')-.05,w('11','Then')-.05,66,Mj,g=.92,L={'slow','low','str'},room=.9); add('low',w('11','Then')-.05,s0('13')-.05,66,Hp,g=.98,L={'slow','str','pno','bas'},room=.9); add('low',s0('13')-.05,w('13','It')-.25,60,Am,g=.82,L={'slow','low'},room=.9)
add('low',s0('14')-.05,w('14','He')-.05,60,Mj,g=.85,L={'slow','low'},fin=1.,room=.9); add('low',w('14','He')-.05,w('14','It')-.05,60,Hp,g=1.15,L={'slow','str','hi','bas'},room=.9); add('low',w('14','It')-.05,s0('15')-.05,60,Mj,g=.9,L={'slow','low'},room=.9); add('low',s0('15')-.05,w('15',"I'm")-.2,60,Am,g=.8,L={'slow'},room=.9); add('low',s0('16')-.05,s0('E0')-.05,60,Mj,g=.88,L={'slow','low','str'},fin=.6,room=.9)
# ---- the end
add('soul',s0('E0')-.05,w('E0','They')-.05,80,SW,g=.95,L={'pd','ub','pn'}); add('soul',w('E0','They')-.05,s0('E1')-.05,80,SW,g=1.02,L={'ep','ub','dr','str'}); add('soul',s0('E1')-.05,e0('E1')+.3,84,SL,g=1.02,L={'ep','ub','dr','pn'}); add('soul',e0('E1')+.3,TOT-.2,84,SW,g=1.3,L={'ep','ub','dr','hn','str','pn'}); H.append((e0('E1')+.3,.6))
if __name__=='__main__': build(S,TOT,'mu/music_l.npy',H,U,K)
