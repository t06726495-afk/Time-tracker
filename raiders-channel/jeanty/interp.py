# 30 -> 60 fps with DIS optical flow; a plain blend is never used (falls back to a repeat on cuts)
import sys,cv2,numpy as np,subprocess
n,src,ss,d=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); cv2.setNumThreads(1)
r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',src,'-t',str(d),'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout; A=np.frombuffer(r,np.uint8).reshape(-1,1080,1920,3)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','60','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-g','1',f'seg_{n}.mp4'],stdin=subprocess.PIPE)
D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); g=lambda a:cv2.cvtColor(cv2.resize(a,(960,540),interpolation=3),6); Y,X=np.mgrid[0:1080,0:1920].astype(np.float32); cuts=[]
for i in range(len(A)):
    w.stdin.write(A[i].tobytes())
    if i+1==len(A): w.stdin.write(A[i].tobytes()); break
    p,q=g(A[i]),g(A[i+1]); 
    if np.abs(p.astype(int)-q).mean()>28: cuts.append(round((i+1)/29.97,2)); w.stdin.write(A[i].tobytes()); continue
    f,b=[cv2.resize(D.calc(u,v,None),(1920,1080))*2 for u,v in ((p,q),(q,p))]
    m1=cv2.remap(A[i],X-f[...,0]*.5,Y-f[...,1]*.5,1,borderMode=1); m2=cv2.remap(A[i+1],X-b[...,0]*.5,Y-b[...,1]*.5,1,borderMode=1); w.stdin.write(cv2.addWeighted(m1,.5,m2,.5,0).tobytes())
w.stdin.close(); w.wait(); print(n,len(A)*2,'cuts at',cuts)
