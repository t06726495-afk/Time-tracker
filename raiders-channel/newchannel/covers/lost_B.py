from K import *
a,m=load('c_lat62.png','m_lat62.png'); m=solid(one(tight(m,.4,.92))); hh,ww=m.shape; a=decon(a,m,5)
def draft(tag,c0,c1,L=('Done at','23.'),ox=-590,s=1.56):
    oy=-12*s; F=wall(c0,c1,620,420,1050,760,k=.9); pl=put(sharp(a,.3,1.2),s,ox,oy,rep=cv2.BORDER_REPLICATE); pm=put(m,s,ox,oy,True).clip(0,1)
    l=g(pl)/255; lift=1+.55*np.clip(1-l/.34,0,1)*glow(1280*s/2+ox+110*s,300*s,230*s,250*s); q=pl*lift   # a little light into the shadow side so his face reads on a phone
    q=con(sat(q,.96),1.05,92); q=q*(1-.55*np.clip((yy-640)/520,0,1))[...,None]; F=F*(1-.4*blur(pm,50)[...,None]); F=over(F,q,pm)
    z=fit(L[0],'ser',600); A=word(L[0],'ser',z,1196,404); y=fit(L[1],'ser',620); B=word(L[1],'ser',y,1184,404+y*.80)
    for X in (A,B): r=np.where(X.max(1)>.5)[0]; F=ink(F,X,(255,255,255),(230,232,235),r[0],r[-1],.5,22,8)
    save(grain(F,3.),tag)
draft('lost_B',(7,7,10),(52,48,58)) 
