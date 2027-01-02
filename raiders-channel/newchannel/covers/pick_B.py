from K import *
a,m=load('c_byo163.png','m_byo163.png'); m=solid(one(tight(m,.4,.92)),holes=20000); hh,ww=m.shape; pd=decon(a,m,5)
hole=np.zeros((hh,ww),F32); hole[20:168,22:482]=1; hole=hole*(m<.02); hole2=np.maximum(hole,cv2.dilate((m>.05).astype(np.uint8),np.ones((15,15),np.uint8)).astype(F32)); bg=fill(a,hole2,(3,6,12,24,48,90))
def draft(tag,s=1.56,ox=-400,oy=-6,tx=1092,look=(.62,.86,1.02)):
    B=cv2.warpAffine(bg,F32([[s,0,ox],[0,s,oy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); e=int(ww*s+ox); r=np.clip((xx-(e-420))/420,0,1)[...,None]; B=blur(B,7)*(1-r)+blur(B,70)*r
    l=g(B)/255; F=(sat(B,.60)*.72+l*rgb(70,150,190)*.55)*rgb(*look)*.66; F=F*(.30+1.0*glow(640,420,820,700)); F=F*(1-.55*np.clip((xx-980)/620,0,1))[...,None]+rgb(5,15,22)*np.clip((xx-900)/700,0,1)[...,None]
    pl=put(sharp(pd,.45,1.3),s,ox,oy,rep=cv2.BORDER_REPLICATE); pm=put(m,s,ox,oy,True).clip(0,1); q=con(sat(pl,1.04),1.08,96)*1.06; q=q*(1-.50*np.clip((yy-700)/460,0,1))[...,None]; F=over(F,q,pm)
    z=fit('It\u2019s a','ser',480); A=word('It\u2019s a','ser',z,tx+8,420); y=fit('trap.','ser',752); B2=word('trap.','ser',y,tx,420+y*.86)
    for X in (A,B2): r=np.where(X.max(1)>.5)[0]; F=ink(F,X,(255,255,255),(228,233,236),r[0],r[-1],.55,24,8)
    save(grain(F,3.),tag)
draft('pick_B')
