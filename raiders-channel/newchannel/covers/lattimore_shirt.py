# adds his red shirt back to the cutout (the model only kept the head), then cleans the edge
import os,cv2,numpy as np
os.chdir(os.environ.get('WORK','.').rstrip('/')+'/lvl/v3')
a=cv2.imread('../c_lnf37.png'); m=cv2.imread('m_lnf37.png',0).astype(np.float32)/255; H,W=m.shape
P=np.array([[735,720],[800,640],[850,575],[880,520],[893,478],[915,488],[945,520],[985,548],[1050,580],[1115,612],[1180,662],[1236,720]]); Pin=np.array([[790,719],[840,640],[890,570],[930,548],[1030,590],[1100,625],[1165,680],[1200,719]])
g=np.full((H,W),cv2.GC_BGD,np.uint8); o=np.zeros((H,W),np.uint8); cv2.fillPoly(o,[P],1); o=cv2.dilate(o,np.ones((31,31),np.uint8)); g[o>0]=cv2.GC_PR_FGD; i=np.zeros((H,W),np.uint8); cv2.fillPoly(i,[Pin],1); g[i>0]=cv2.GC_FGD; g[m>.9]=cv2.GC_FGD
hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); g[(o>0)&(i==0)&(hsv[...,1]<95)&(m<.5)]=cv2.GC_BGD
r=(600,440,680,280); b=np.zeros((1,65)); f=np.zeros((1,65)); sub=g[430:,600:].copy(); cv2.grabCut(a[430:,600:],sub,None,b,f,6,cv2.GC_INIT_WITH_MASK); s=np.zeros((H,W),np.float32); s[430:,600:]=((sub==1)|(sub==3)).astype(np.float32)
s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25))); s=cv2.morphologyEx(s,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))); n,l,st,_=cv2.connectedComponentsWithStats((s>.5).astype(np.uint8)); s=(l==1+np.argmax(st[1:,4])).astype(np.float32); s=cv2.GaussianBlur(s,(0,0),2.2); s=np.clip((s-.35)/.5,0,1)
M=np.maximum(m,s); cv2.imwrite('m_lat.png',(M*255).astype(np.uint8)); v=a*M[...,None]+np.array((200,60,200),np.float32)*(1-M[...,None]); cv2.imwrite('mv_lat.png',v.astype(np.uint8))
