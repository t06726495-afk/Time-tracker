import cv2,numpy as np,json,glob,os
for f in glob.glob('cut_raw/*.png'):
    n=os.path.basename(f)[:-4]; im=cv2.imread(f,-1); a=im[...,3].astype(np.float32)
    if n=='hill': a=cv2.erode(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)))
    if n=='jefferson':
        b,g,r=[im[...,i].astype(int) for i in range(3)]; Y,X=np.mgrid[:im.shape[0],:im.shape[1]]; a[(X>400)&(Y>440)&(r>130)&(g<90)&(b<90)]=0; a[(X>468)&(Y>505)]=0; a[(X<190)&(Y>500)]=0
    a=np.clip((a-70)/(235-70),0,1); k,l,st,_=cv2.connectedComponentsWithStats((a>.3).astype(np.uint8)); big=1+np.argmax(st[1:,4]); keep=np.isin(l,[i for i in range(1,k) if st[i,4]>st[big,4]*.03]); a*=cv2.dilate(keep.astype(np.uint8),np.ones((5,5)))
    a=cv2.GaussianBlur(cv2.erode(a.astype(np.float32),np.ones((3,3))),(0,0),.8); im[...,3]=(a*255).astype(np.uint8); cv2.imwrite(f'cut/{n}.png',im)
json.dump(dict(burrow=(270,255,560),campbell=(214,135,310),garrett=(222,130,300),evans=(350,225,500),rice=(572,190,400),jefferson=(330,155,340),henry=(183,112,255),mailata=(243,205,450),mahomes=(200,235,450),miller=(215,180,410),saquon=(284,165,380),hill=(480,215,480),worthy=(261,205,470),ross=(470,215,470)),open('head.json','w'))
import shutil; shutil.copy('cut/evans2.png','cut/evans.png')
