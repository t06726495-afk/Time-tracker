# atl.py out t0 t1 step : a strip of frames by time
import sys; from render import *
o,a,b,st=sys.argv[1],*map(float,sys.argv[2:5]); R=[]
for t in np.arange(a,b,st): q=cv2.resize(frame(t),(480,270),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{t:.2f}',(400,262),0,.5,(0,255,255),1); R.append(q)
while len(R)%4: R.append(R[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(R[j:j+4]) for j in range(0,len(R),4)]),[1,86])
