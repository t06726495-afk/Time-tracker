from T import *
a,m=cutimg('pe'); A,M=place(a,m,566,-70,1.0); yy,xx=grid(); r=np.random.default_rng(5); n=sum(cv2.resize(r.normal(0,1,(H//k+2,W//k+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*v for k,v in((2,2.2),(9,2.4),(60,3.),(220,4.)))
B=np.zeros((H,W,3),np.float32)+np.array((44,36,22),np.float32)+n[...,None]; B=glow(B,(60,50,30),1380,420,760,620,.8); B=vig(B,.5)
P=sharp(A,.35,1.8); P=con(sat(P,.74),1.12,88)*1.18; F=B*(1-.5*blur(np.roll(M,(14,16),(0,1)),40)[...,None]); F=over(F,P,M)
x=1124; z=fits('Zero NFL','B',736); F=put(F,np.maximum(line('Zero NFL','B',z,476,x),line('games.','B',z,660,x)),(255,255,255),.4,16); save(grain(F,6),'L2')
