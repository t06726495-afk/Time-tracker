# clipsheet.py v prefix : two frames from every shot that uses moving footage (one for dimmed footage), big enough to spot TV logos and cut-off score boxes. Reads the finished pieces.
import sys,subprocess,numpy as np,cv2,concurrent.futures as cf
v,out=sys.argv[1],sys.argv[2]; import mov
R=[r for r in mov.R if r[2] in('clip','dimclip')]; T=[]
for t,d,k in R: T+=[(t+d*.5,k)] if k=='dimclip' or d<1. else [(t+d*.25,k),(t+d*.82,k)]
def g(x):
    t,k=x; p=int(t//21); a=subprocess.run(['ffmpeg','-v','error','-ss',f'{t-p*21:.3f}','-i',f'pc/{v}_{p:02d}.mp4','-frames:v','1','-vf','scale=495:278:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    a=np.frombuffer(a,np.uint8).reshape(278,495,3).copy() if len(a)==278*495*3 else np.zeros((278,495,3),np.uint8); cv2.putText(a,f'{t:.1f}',(226,16),0,.5,(0,0,0),3); cv2.putText(a,f'{t:.1f}',(226,16),0,.5,(0,255,255),1); return a
with cf.ThreadPoolExecutor(4) as e: F=list(e.map(g,T))
for i in range(0,len(F),28):
    G=F[i:i+28]; G+=[np.zeros_like(F[0])]*((-len(G))%4); cv2.imwrite(f'{out}{i//28}.jpg',np.vstack([np.hstack(G[j:j+4]) for j in range(0,len(G),4)]),[1,88])
print(len(R),'shots',len(F),'frames')
