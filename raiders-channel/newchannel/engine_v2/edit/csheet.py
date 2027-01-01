# csheet.py name step out : contact sheet of a cut clip, with the clip's own seconds on each frame
import glob,cv2,numpy as np,json,sys
k,step,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]; cols=5
F=sorted(glob.glob(f'clip/{k}/*')); fps=json.load(open(f'clip/fps_{k}.json'))[k]; T=[]
for i in range(0,len(F),max(1,int(step*fps))):
    a=cv2.resize(cv2.imread(F[i]),(396,223),interpolation=cv2.INTER_AREA); cv2.putText(a,f'{i/fps:.2f}',(6,20),0,.6,(0,255,255),2); T.append(a)
while len(T)%cols: T.append(np.zeros_like(T[0]))
cv2.imwrite(out,np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)])); print(k,len(F),fps)
