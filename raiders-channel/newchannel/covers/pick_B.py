from T import *
# #1 Pick, B: Bryce Young walks off under the real BEARS WIN board
a,_=raw('two','youngwalk',2560,.45); c,m=cutimg('yg'); M=cv2.warpAffine(m,np.float32([[1040/1300,0,760],[0,1440/1800,0]]),(2560,1440),flags=cv2.INTER_AREA); s=1920/1900; x0,y0=660,24
bgf=behind(a,M,5); A=crop(a,x0,y0,s); K=crop(M,x0,y0,s); bg=crop(bgf,x0,y0,s); yy,xx=grid(); k=np.clip(np.exp(-(((xx-1560)/420)**2+((yy-340)/200)**2))*2.0,0,1)[...,None]; B=bg*(1-k)+A*k; B=con(sat(B,1.14),1.04)*.98; P=soft(con(sat(sharp(A,.25),1.06),1.06)*1.07,196); F=over(B,P,K)
F=strip(F,-80,812,1392,1030,seed=21); t='He went first.'; z=fits(t,'B',1240); q=line(t,'B',z,980,66); ratio(F,q,(255,255,255),t); F=over(F,np.zeros_like(F)+255,q); save(grain(F,4),'P2')
