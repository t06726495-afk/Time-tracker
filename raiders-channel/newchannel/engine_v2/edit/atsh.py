# atsh.py out [cols] [width]: puts every at_*.jpg on one sheet and removes them
import cv2,glob,sys,os,numpy as np
L=sorted(glob.glob('at_*.jpg'),key=lambda f:float(f[3:-4])); c=int(sys.argv[2]) if len(sys.argv)>2 else 3; w=int(sys.argv[3]) if len(sys.argv)>3 else 660; R=[]
for f in L: q=cv2.resize(cv2.imread(f),(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(q,f[3:-4],(w-90,18),0,.5,(0,255,255),1,cv2.LINE_AA); R.append(q); os.remove(f)
while len(R)%c: R.append(R[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[j:j+c]) for j in range(0,len(R),c)]),[1,88])
