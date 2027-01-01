from T import *
# #1 Pick, A: David Carr on draft day 2002, and years of hits later. Words stay left of the time badge
a,ma=raw('two','carrdraft',2080,.45); b,mb=raw('two','carrface',1500,.40,.15); b=b*mb[...,None]+behind(b,mb,7)*(1-mb[...,None]); yy,xx=grid()
L=crop(a,592,0,1.06); foc=np.exp(-(((xx-600)/340)**4+((yy-420)/600)**4))[...,None]; L=L*foc+blur(L,6)*(1-foc); L=soft(con(sat(L,1.16),1.04)*(.94+.10*foc),196)
q=.76; x0=940; RR=crop(b,771-500/q,20,q,W-x0,H); RR=con(sat(RR,.50),1.12,100); RR=soft(tint(RR,(150,128,112),.28)*1.14,186,246); Rr=np.zeros((H,W,3),np.float32); Rr[:,x0:]=RR; Rr[:,:x0]=RR[:,:1]
rt,ed=torn(1000,925,seed=11); F=L*(1-rt[...,None])+Rr*rt[...,None]; sh=blur(rt,30); F=np.where(rt[...,None]>.5,F*(1-.55*(1-np.clip((sh[...,None]-.5)*2,0,1))),F); F=over(F,np.zeros_like(F)+np.array((232,238,242),np.float32)+np.random.default_rng(2).normal(0,5,(H,W,1)).astype(np.float32),ed)
F=strip(F,-80,822,1432,1034,seed=14); t='76 sacks later.'; z=fits(t,'B',1290); m=line(t,'B',z,986,66); ratio(F,m,(255,255,255),t); F=over(F,np.zeros_like(F)+255,m); save(grain(F,4),'P1')
