from K import *
a,m=load('c_lnf37.png','m_lat.png'); hh,ww=m.shape; m=solid(tight(m,.45,.95))
b=box(hh,ww,300,600,535,760,6); m=m*(1-b)+tight(cv2.erode(m,np.ones((5,5),np.uint8)),.35,1.)*b
a=decon(a,m,6); a=calm(a,m,b,26,120,22); a=calm(a,m,box(hh,ww,872,225,960,470,6),52,120,16); nb=box(hh,ww,872,436,960,562,7); a=a*(1-.62*nb[...,None]*np.clip((g(a)-70)/60,0,1)); a=despeck(a,m,np.maximum(box(hh,ww,352,655,545,720,5),box(hh,ww,882,225,960,560,5)),20,5); a=scarlet(a,np.ones((hh,ww),F32),7,.93)
def draft(tag,c0=(6,15,19),c1=(32,68,78),ox=446,tw=790,b0=622,tx=58):
    s=1.5; F=wall(c0,c1,1120,420,1180,780,k=.9); pl=put(sharp(a,.25,1.2),s,ox,0,rep=cv2.BORDER_REPLICATE); pm=put(m,s,ox,0,True).clip(0,1)
    q=con(sat(pl,1.03),1.10,92)*1.05; q=q*(1-.55*np.clip((yy-800)/300,0,1))[...,None]; q=q*(1-.40*np.clip((xx-1540)/420,0,1))[...,None]; F=F*(1-.40*blur(pm,50)[...,None]); F=over(F,q,pm)
    z=fit('NFL games.','ser',tw); A=word('Zero','ser',z*1.9,tx-7,b0); B=word('NFL games.','ser',z,tx,b0+z*1.10)
    for X in (A,B): ys=np.where(X.max(1)>.5)[0]; F=ink(F,X,(255,255,255),(228,232,235),ys[0],ys[-1],.5,22,8)
    save(grain(F,3.),tag)
if __name__=='__main__': draft('lost_A')
