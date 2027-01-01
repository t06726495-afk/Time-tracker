# strip.py file t0 t1 n out : n frames between two times, 6 across, with times
import sys,cv2,numpy as np
f,a,b,n,o=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; v=cv2.VideoCapture(f); R=[]
for i in range(n):
    t=a+(b-a)*i/(n-1); v.set(0,t*1000); ok,q=v.read()
    if not ok: continue
    w=316; q=cv2.resize(q,(w,int(q.shape[0]*w/q.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{t:.1f}',(4,14),0,.45,(0,255,255),1,cv2.LINE_AA); R.append(q)
while len(R)%6: R.append(R[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(R[j:j+6]) for j in range(0,len(R),6)]),[1,84])
