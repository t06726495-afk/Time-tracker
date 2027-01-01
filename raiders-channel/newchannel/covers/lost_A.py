from T import *
# Lost Everything, A: three players with zero NFL games. Black and white on deep red, the words on a torn strip of paper across the top (the time badge sits bottom right)
yy,xx=grid(); r=np.random.default_rng(8); n=sum(cv2.resize(r.normal(0,1,(H//k+2,W//k+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*v for k,v in((2,3.),(7,3.),(50,4.),(200,5.)))
F=np.zeros((H,W,3),np.float32)+np.array((26,20,150),np.float32)+n[...,None]; F=glow(F,(14,14,90),960,560,760,460,.7); F=vig(F,.5,960,620)
def add(F,n,cx,top,s,g,c=1.12,fill=0):
    a,m=cutimg(n); m=solid(m,fill) if fill else m; lo,hi=levels(a,m); A,M=place(a,m,cx,top,s); G=sharp(bw(A,lo,hi,g,c),.45,2.); sh=blur(np.roll(M,(8,0),(0,1)),26)[...,None]; F=F*(1-.55*sh); return over(F,G.clip(4,250),M)
F=add(F,'la',1590,262,.72,.92,fill=71); F=add(F,'cd',1020,226,.86,.80); F=add(F,'pr',300,232,.68,.74,fill=31)
q=lambda k,a: np.interp(np.arange(W),np.arange(0,W+k,k),r.normal(0,a,W//k+2)[:len(np.arange(0,W+k,k))]); L=284+q(150,9)+q(40,6)+q(10,3)+q(3,1.2); D=L-17-q(60,6)-q(14,4); pm=np.clip(L[None]-yy,0,1); pap=paper(6,(238,234,226)); sh=blur(np.roll(pm,16,0),18)[...,None]; F=F*(1-.62*sh*(1-pm[...,None])); edge=np.clip(yy-D[None],0,1)[...,None]; pap=pap*(1-edge)+np.array((246,250,252),np.float32)*edge; F=over(F,pap,pm)
z=fits('Zero NFL games.','B',1740); x=88; b=204; F=over(F,np.zeros_like(F)+np.array((30,22,200),np.float32),line('Zero','B',z,b,x)); F=over(F,np.zeros_like(F)+np.array((24,20,18),np.float32),line('NFL games.','B',z,b,x+wid('Zero ','B',z))); save(grain(F,5),'L1')
