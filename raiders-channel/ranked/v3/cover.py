# cover.py: two 16:9 thumbnails (1920x1080 drawn, saved at 1280x720): A the hurdle that is "only" number two, B size against speed
from gfx import *
OUT=D+'../../'
def save(F,n): cv2.imwrite(OUT+n,cv2.resize(F,(1280,720),interpolation=cv2.INTER_AREA),[1,93])
def A():
    a=img('Whurdle').copy(); h,w=a.shape[:2]; z=max(W/w,H/h)*1.10; o=cv2.warpAffine(a,np.float32([[z,0,(W-w*z)*.16],[0,z,(H-h*z)*.30]]),(W,H),flags=cv2.INTER_CUBIC).astype(np.float32)
    x=np.linspace(0,1,W)[None,:,None]; y=np.linspace(0,1,H)[:,None,None]; o*=(1-.80*np.clip((x-.52)/.30,0,1))*(1-.45*np.clip((y-.72)/.28,0,1)); o+=np.array(bgr(ACC[2]),np.float32)*.10*np.clip((x-.5)/.4,0,1); F=o.clip(0,255).astype(np.uint8)
    blit(F,T('ONLY',285,WHT,stroke=20),1450,290,1,-4); blit(F,T('#2',560,(255,48,48),stroke=26,sc=WHT),1450,680,1,-4); save(F,'NFL_Ranked_8min_thumbnail_A.jpg'); return F
def B():
    F=np.zeros((H,W,3),np.uint8); Plate(4)(F,0,0,1); G=np.zeros_like(F); Plate(1)(G,0,0,1); xs=np.arange(W)[None,:]; ys=np.arange(H)[:,None]; m=(xs>1010-(ys-540)*.17); F[m]=G[m]
    line(F,(1010+540*.17,0),(1010-540*.17,H),WHT,18); blit(F,cutspr('Whrav',1150,ACC[4],fb=0),500,650); blit(F,cutspr('hstar',1080,WHT,fb=0),1450,640)
    blit(F,T('SIZE',300,WHT,stroke=22),440,910,1,-3); blit(F,T('SPEED',262,(12,12,16),stroke=20,sc=WHT),1440,905,1,-3); blit(F,T('OR',150,WHT,False,stroke=18),985,610); blit(F,T('#1?',250,(255,48,48),stroke=22,sc=WHT),1010,190,1,-3); save(F,'NFL_Ranked_8min_thumbnail_B.jpg'); return F
cv2.imwrite('tcov.jpg',np.hstack([cv2.resize(A(),(960,540),interpolation=3),cv2.resize(B(),(960,540),interpolation=3)]))
