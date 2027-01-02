# qs.py out piece [piece..] : looks at finished video pieces, one frame every 1.05 s with its time
import sys,cv2,numpy as np
R=[]
for p in sys.argv[2:]:
    v=cv2.VideoCapture(f'pc/5_{int(p):02d}.mp4')
    for i in range(0,1260,63):
        v.set(1,i+30); ok,f=v.read()
        if not ok: break
        f=cv2.resize(f,(384,216),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{int(p)*21+(i+30)/60:.1f}',(320,208),0,.5,(0,0,0),3); cv2.putText(f,f'{int(p)*21+(i+30)/60:.1f}',(320,208),0,.5,(0,255,255),1); R.append(f)
while len(R)%5: R.append(R[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[j:j+5]) for j in range(0,len(R),5)]),[1,84])
