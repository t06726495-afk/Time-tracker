# gsheet.py out names...: upscaled photos with a 10% grid, to set focus points and see what text is left in the picture
import sys,cv2,numpy as np,os
from photos import P
I=[]
for n in sys.argv[2:]:
    a=cv2.imread(f'pp/{n}.jpg'); 
    if a is None: continue
    h=225; a=cv2.resize(a,(400,h)) if a.shape[1]/a.shape[0]>1.5 else cv2.copyMakeBorder(cv2.resize(a,(int(h*a.shape[1]/a.shape[0]),h)),0,0,0,400-int(h*a.shape[1]/a.shape[0]),cv2.BORDER_CONSTANT)
    for k in range(1,10): cv2.line(a,(k*40,0),(k*40,5 if k!=5 else 12),(0,255,255),1); cv2.line(a,(0,int(k*22.5)),(5 if k!=5 else 12,int(k*22.5)),(0,255,255),1)
    cv2.rectangle(a,(0,0),(84,18),(0,0,0),-1); cv2.putText(a,n,(3,13),0,.45,(0,255,255),1,cv2.LINE_AA); I.append(a)
while len(I)%6: I.append(np.zeros((225,400,3),np.uint8))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[j:j+6]) for j in range(0,len(I),6)]),[1,88]); print(len(I))
