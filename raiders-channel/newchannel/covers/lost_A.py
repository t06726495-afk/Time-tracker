from T import *
# Lost Everything, A: the real draft day frame of Marcus Lattimore in a 49ers hat. He never played a game
a,_=raw('lost','ladraft',2600,.55,0); a=dehalo(a,5); A=crop(a,452,2,1.0); A=soft(con(sat(A,1.06),1.07,112)*1.04,200); F=vig(A,.16)
F=strip(F,-80,812,1452,1034,seed=17); t='Zero NFL games.'; z=fits(t,'B',1310); q=line(t,'B',z,980,62); ratio(F,q,(255,255,255),t); F=over(F,np.zeros_like(F)+255,q); save(grain(F,6),'L1')
