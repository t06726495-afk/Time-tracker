# cs.py out cols name...: one row per cut clip, evenly spaced frames with the time inside the clip
import sys,cv2,glob,json,numpy as np
out,n=sys.argv[1],int(sys.argv[2]); R=[]
for a in sys.argv[3:]:
    a=a.split(':'); N=sorted(glob.glob(f'clip/{a[0]}/????.jpg')); fps=json.load(open(f'clip/fps_{a[0]}.json'))[a[0]]; D=len(N)/fps; t0=float(a[1]) if len(a)>1 else 0; t1=float(a[2]) if len(a)>2 else D; row=[]
    for i in range(n):
        t=t0+(t1-t0)*(i+.5)/n; im=cv2.imread(N[min(len(N)-1,int(t*fps))]); im=cv2.resize(im,(220,124),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{t:.1f}',(3,119),0,.42,(0,255,255),1,cv2.LINE_AA); row.append(im)
    cv2.putText(row[0],f'{a[0]} {D:.1f}s',(3,13),0,.45,(0,255,0),1,cv2.LINE_AA); R.append(np.hstack(row))
cv2.imwrite(out,np.vstack(R),[1,86]); print(len(R))
