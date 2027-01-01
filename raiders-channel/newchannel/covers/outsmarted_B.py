from T import *
# Outsmarted, B: Dan Lanning with a finger up. Keep the question mark, he never said it was on purpose
a,_=raw('two','lanfinger',1920,.6); A=crop(a,0,24,1.045); A=soft(con(sat(A,1.06),1.08,128)*1.05,214)
F=strip(A,1010,92,2000,336,seed=23); t='12 men.'; z=fits(t,'B',770); q=line(t,'B',z,272,1076); ratio(F,q,(255,255,255),t); F=over(F,np.zeros_like(F)+255,q); t='On purpose?'; z=fits(t,'B',820); q=line(t,'B',z,506,1040); ratio(F,q,(18,20,24),t); F=over(F,np.zeros_like(F)+np.array((24,20,18),np.float32),q); save(grain(F,3),'O2')
