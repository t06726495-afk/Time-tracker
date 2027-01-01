from T import *
# #1 Pick, A: David Carr on draft day 2002, and years of hits later. Words stay left of the time badge
a,ma=raw('two','carrdraft',2080,.45); b,_=raw('two','carrface',1500,.45)
s=1.06; L=crop(a,592,0,s); yy,xx=grid(); foc=np.exp(-(((xx-600)/340)**4+((yy-420)/600)**4))[...,None]; L=L*foc+blur(L,7)*(1-foc); L=con(sat(L,1.06),1.04)*(.86+.18*foc)
q=.76; x0=940; RR=crop(b,771-500/q,20,q,W-x0,H); RR=con(sat(RR,.42),1.14,105); RR=tint(RR,(150,128,112),.35)*.98
Rr=np.zeros((H,W,3),np.float32); Rr[:,x0:]=RR; Rr[:,:x0]=RR[:,:1]
rt,ed=torn(1000,925,seed=11); F=L*(1-rt[...,None])+Rr*rt[...,None]; sh=blur(rt,30); F=np.where(rt[...,None]>.5,F*(1-.55*(1-np.clip((sh[...,None]-.5)*2,0,1))),F)
d=np.clip((yy-650)/330,0,1)**1.0; F=F*(1-.86*d[...,None]); F=over(F,(np.zeros_like(F)+np.array((232,238,242),np.float32)+np.random.default_rng(2).normal(0,5,(H,W,1)).astype(np.float32))*(1-.45*d[...,None]),ed)
t='76 sacks later.'; x=70; z=fits(t,'B',1372); F=put(F,line(t,'B',z,1010,x),(255,255,255),.6,20); save(grain(F,5),'P1'); print(round(z))
