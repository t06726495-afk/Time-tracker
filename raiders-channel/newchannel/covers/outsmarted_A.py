from T import *
# Outsmarted, A: the real frame of Kenny Pickett's fake slide. The circle shows where to look
a=np.load('sl3.npz')['arr_0'].astype(np.float32); u=2.; s=1.46/u; A=crop(a,700*u,262*u,s); yy,xx=grid()
A=soft(con(sat(A,1.40),1.12,92)*1.24+np.array((0,8,0),np.float32),176,246); A=A*(.91+.13*np.exp(-(((xx-740)/820)**2+((yy-470)/620)**2)))[...,None]
A=ring(A,552,762,160,130,w=18,seed=4)
F=strip(A,908,306,2000,598,seed=9); t='Banned.'; z=fits(t,'B',876); m=line(t,'B',z,526,972); ratio(F,m,(255,255,255),t); F=over(F,np.zeros_like(F)+255,m); save(grain(F,5),'O1')
