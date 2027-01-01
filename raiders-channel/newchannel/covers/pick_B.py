from T import *
a,_=raw('two','youngwalk',1920,.45); A=crop(a,0,0,1.); c,m=cutimg('yg'); M=cv2.warpAffine(m,np.float32([[780/1300,0,570],[0,1080/1800,0]]),(W,H),flags=cv2.INTER_AREA)
bg=blur(A,5); yy,xx=grid(); k=np.clip(np.exp(-(((xx-1660)/330)**2+((yy-250)/170)**2))*1.8,0,1)[...,None]; B=bg*(1-k)+A*k; B=con(sat(B,.95),1.05)*.66; B=B*(1-k)+np.clip(B*1.5,0,255)*k; P=con(sharp(A,.3),1.08)*1.04
z=fits('He went','B',650); F=vig(B,.42); F=put(F,np.maximum(line('He went','B',z,470,56),line('first.','B',z,656,56)),(255,255,255),.6,20); F=over(F,P,M); save(grain(F,4),'P2')
