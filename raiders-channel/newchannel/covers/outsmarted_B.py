from K import *
a,m=load('c_lnn108.png','m_lnn108.png'); m=solid(one(tight(m,.4,.92))); hh,ww=m.shape
h=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2HSV); y=((h[...,0]>18)&(h[...,0]<40)&(h[...,1]>120)).astype(np.uint8); y[:330]=0; y[380:]=0; y[:,:515]=0; y[:,560:]=0; m=m*(1-blur(cv2.dilate(y,np.ones((9,9),np.uint8)).astype(F32),1.)).clip(0,1); a=decon(a,m,5)   # a goalpost shows under his beard
def draft(tag,c0=(3,13,9),c1=(10,74,48),s=2.12,ox=-506,oy=-142,tx=1010):
    F=wall(c0,c1,560,420,1120,800,k=.9); pl=put(sharp(a,.5,1.3),s,ox,oy,rep=cv2.BORDER_REPLICATE); pm=put(m,s,ox,oy,True).clip(0,1)
    q=con(sat(pl,1.0),1.14,104)*.98; q=q*(1-.58*np.clip((yy-620)/480,0,1))[...,None]; F=F*(1-.4*blur(pm,50)[...,None]); F=over(F,q,pm)
    y=fit('12 men.','ser',840); A=word('12 men.','ser',y,tx-4,470); z=fit('On purpose?','ser',836); B=word('On purpose?','ser',z,tx,470+z*1.16)
    for X in (A,B): r=np.where(X.max(1)>.5)[0]; F=ink(F,X,(255,255,255),(228,234,230),r[0],r[-1],.5,22,8)
    save(grain(F,3.),tag)
draft('outsmarted_B')
