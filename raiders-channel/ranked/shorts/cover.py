# cover.py: vertical covers for the three Shorts (1080x1920, words kept inside the middle so a square crop still reads)
import os; os.environ.setdefault('SK','B')
from gs import *
Y=(255,222,0); R_=(255,58,58)
def base(n,fx,fy,z,k=0,par=0):
    F=np.zeros((H,W,3),np.uint8); a=img(n); h,w=a.shape[:2]; b=max(W/w,1640/h)*z; o=cv2.resize(a,None,fx=b,fy=b,interpolation=cv2.INTER_CUBIC); x=int(clamp(o.shape[1]*fx-W/2,0,o.shape[1]-W)); y=int(clamp(o.shape[0]*fy-820,0,o.shape[0]-1640)); F[:1640]=o[y:y+1640,x:x+W]
    g=np.clip((1640-np.arange(H))/620,0,1); g=(g*g*(3-2*g))[:,None,None]; c=np.array(bgr(ACC[k]),np.float32)*.13; return (F*g+c*(1-g)).clip(0,255).astype(np.uint8)
def tx(F,t,s,y,c,mw=960,rot=-3,st=16,sc=BLK): blit(F,T(t,fit(t,s,mw),c,stroke=st,sc=sc),540,y,1,rot)
F=base('hB',.42,.42,1.0,2); tx(F,'BACKWARDS?!',230,1190,WHT); tx(F,"AND HE'S ONLY",130,1375,WHT,760); tx(F,'#2',340,1590,(46,220,120),700,-3,20); cv2.imwrite('../../Short_1_Saquon_cover.jpg',F,[1,94]); A_=F
F=base('jsb',.47,.36,1.0,4); tx(F,'0 DOWNS PLAYED',200,1130,WHT); tx(F,'$66 MILLION',220,1330,(80,235,130)); tx(F,'+ A RING',170,1520,Y,700); cv2.imwrite('../../Short_2_Mailata_cover.jpg',F,[1,94]); B_=F
F=base('mgrab',.58,.42,1.03,0); tx(F,'THIS WAS',170,1130,WHT,700); tx(F,'6 POINTS',250,1310,Y); tx(F,'UNTIL IT WASN’T',150,1500,R_,900,-3,16,WHT); cv2.imwrite('../../Short_3_Metcalf_cover.jpg',F,[1,94]); C_=F
cv2.imwrite('cv.jpg',cv2.resize(np.hstack([A_,B_,C_]),(1620,960),interpolation=3),[1,90])
