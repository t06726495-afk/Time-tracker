from K import *
a,m=load('c_car4.png','m_car4.png'); m=solid(tight(m,.25,.85)); a=decon(a,m,5)
def draft(tag,c0,c1,hier=1,f='ser',ox=-770,s=1.5,tx=1052):
    F=wall(c0,c1,640,400,1120,800,k=.9); pl=put(sharp(a,.25,1.2),s,ox,0,rep=cv2.BORDER_REPLICATE); pm=put(m,s,ox,0,True).clip(0,1); q=con(sat(pl,.95),1.06,100); q=q*(1-.55*np.clip((yy-640)/520,0,1))[...,None]; F=F*(1-.35*blur(pm,50)[...,None]); F=over(F,q,pm)
    if hier==1: z=fit('He went',f,560); A=word('He went',f,z,tx+4,400); y=fit('first.',f,790); B=word('first.',f,y,tx,400+y*.80)
    if hier==0: z=fit('He went',f,800); A=word('He went',f,z,tx,430); B=word('first.',f,z,tx,430+z*1.04)
    for X in (A,B): ys=np.where(X.max(1)>.5)[0]; F=ink(F,X,(255,255,255),(230,232,235),ys[0],ys[-1],.5,22,8)
    save(grain(F,3.),tag)
if __name__=='__main__': draft('pick_A',(14,4,5),(96,14,18))
