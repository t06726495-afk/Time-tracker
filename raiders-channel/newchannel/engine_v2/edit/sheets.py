# sheets.py prefix cols width per: every at_*.jpg in time order, split over several sheets of `per` frames
import cv2,glob,sys,os,numpy as np
pre,c,w,per=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); L=sorted(glob.glob('at_*.jpg'),key=lambda f:float(f[3:-4]))
for s in range(0,len(L),per):
    R=[]
    for f in L[s:s+per]: q=cv2.resize(cv2.imread(f),(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(q,f[3:-4],(4,w*9//16-6),0,.5,(0,255,255),1,cv2.LINE_AA); R.append(q); os.remove(f)
    while len(R)%c: R.append(R[0]*0)
    cv2.imwrite(f'{pre}{s//per}.jpg',np.vstack([np.hstack(R[j:j+c]) for j in range(0,len(R),c)]),[1,88])
print((len(L)+per-1)//per,'sheets')
