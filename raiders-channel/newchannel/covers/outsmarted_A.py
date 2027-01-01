from T import *
# Outsmarted, A: the real frame of Kenny Pickett's fake slide, knee down and arm out, and one word
a=np.load('sl3.npz')['arr_0'].astype(np.float32); u=2.; s=1.46/u; A=crop(a,620*u,273*u,s)
A=con(sat(A,1.14),1.10,96)*1.07; yy,xx=grid(); A=A*(.72+.36*np.exp(-(((xx-800)/760)**2+((yy-470)/600)**2)))[...,None]; A=A*(1-.28*np.exp(-(((xx-1560)/520)**2+((yy-520)/210)**2)))[...,None]
t='Banned.'; x=962; z=fits(t,'B',1892-x); save(grain(put(A,line(t,'B',z,566,x),(255,255,255),.55,26),3),'O3')
