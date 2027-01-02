# pk.py v out frac i j k ... : just these shots, 2 workers
import sys,os,subprocess,cv2,numpy as np
v,out,fr=sys.argv[1:4]; I=[int(x) for x in sys.argv[4:]]
code='''
import sys; L=[int(x) for x in sys.argv[1].split(",")]; sys.argv=["r","none"]
import cv2; cv2.setNumThreads(1); exec(open("render.py").read())
for i in L:
    try: q=frame(SH[i]["t"]+SH[i]["d"]*%s)
    except Exception as e: print(i,repr(e)[:300],flush=True); q=np.zeros((H,W,3),np.uint8)
    q=cv2.resize(q,(633,356),interpolation=cv2.INTER_AREA); cv2.putText(q,"%%d %%.1f"%%(i,SH[i]["t"]),(4,14),0,.45,(0,0,255),1); cv2.imwrite("out/_%s_%%04d.jpg"%%i,q)
'''%(fr,v)
env=dict(os.environ,VID=v,PLAN='plan_'+v,OMP_NUM_THREADS='1'); P=[subprocess.Popen([sys.executable,'-c',code,','.join(map(str,I[k::2]))],env=env) for k in range(2) if I[k::2]]; [q.wait() for q in P]
T=[cv2.imread(f'out/_{v}_{i:04d}.jpg') for i in I]
while len(T)%3: T.append(T[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(T[j:j+3]) for j in range(0,len(T),3)]))
