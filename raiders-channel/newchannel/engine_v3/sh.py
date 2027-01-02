# sh.py v a b frac out [cols]: shots a..b as one sheet, 4 workers
import sys,os,subprocess
v,a,b,fr,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]; cols=int(sys.argv[6]) if len(sys.argv)>6 else 5
env=dict(os.environ,VID=v,PLAN='plan_'+v,OMP_NUM_THREADS='1')
code='''
import sys; sys.argv=["r","none"]
import cv2; cv2.setNumThreads(1); exec(open("render.py").read())
import traceback
for i in range(%d,min(%d,len(SH))):
    try: q=frame(SH[i]["t"]+SH[i]["d"]*%s)
    except Exception as e: print(i,round(SH[i]["t"],1),repr(e)[:200],traceback.format_exc().splitlines()[-3][:120],flush=True); q=np.zeros((H,W,3),np.uint8)
    q=cv2.resize(q,(%d,%d),interpolation=cv2.INTER_AREA); cv2.putText(q,"%%d %%.1f"%%(i,SH[i]["t"]),(4,14),0,.45,(0,0,255),1); cv2.imwrite("WORK/two/ed2/out/_%s_%%04d.jpg"%%i,q,[1,88])
'''
w=1900//cols; h=int(w*9/16); n=b-a; k=max(1,-(-n//4)); P=[subprocess.Popen([sys.executable,'-c',code%(a+j*k,min(b,a+(j+1)*k),fr,w,h,v)],env=env) for j in range(4)]; [p.wait() for p in P]
import cv2,numpy as np
I=[cv2.imread(f'out/_{v}_{i:04d}.jpg') for i in range(a,b)]; I=[x if x is not None else np.zeros((h,w,3),np.uint8) for x in I]
while len(I)%cols: I.append(I[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(I[j:j+cols]) for j in range(0,len(I),cols)]),[1,85])
