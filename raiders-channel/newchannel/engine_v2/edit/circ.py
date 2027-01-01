# circ.py v out name t0 t1 [n] ... : zoomed-in look at a stretch of the finished pieces, to see whether a circle stays on its player
import sys,subprocess,numpy as np,cv2
v,out=sys.argv[1],sys.argv[2]; A=sys.argv[3:]; R=[]
for k in range(0,len(A),3):
    n,t0,t1=A[k],float(A[k+1]),float(A[k+2]); row=[]
    for t in np.linspace(t0+.3,t1-.06,6):
        p=int(t//21); a=subprocess.run(['ffmpeg','-v','error','-ss',f'{t-p*21:.3f}','-i',f'pc/{v}_{p:02d}.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
        a=np.frombuffer(a,np.uint8).reshape(1080,1920,3); b=cv2.resize(a,(660,371),interpolation=cv2.INTER_AREA).copy(); cv2.putText(b,f'{n} {t:.2f}',(250,20),0,.6,(0,255,255),2); row.append(b)
    R+=[np.hstack(row[:3]),np.hstack(row[3:])]
cv2.imwrite(out,np.vstack(R))
