from T import *
a,_=raw('two','lanfinger',1920,.6); A=crop(a,0,24,1.045); A=con(sat(A,.90),1.08,128)*1.05; yy,xx=grid(); A=A*(1+.07*np.exp(-(((xx-1450)/520)**2+((yy-380)/380)**2)))[...,None]
F=over(A,np.zeros_like(A)+np.array((28,22,18),np.float32),line('12 men.','B',fits('12 men.','B',800),286,986)); F=over(F,np.zeros_like(F)+np.array((34,26,206),np.float32),line('On purpose?','B',fits('On purpose?','B',880),480,986)); save(F,'O2')
