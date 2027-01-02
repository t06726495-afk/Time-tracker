# empty or frozen picture: python3 empt.py file [n|o]
import sys,subprocess,numpy as np
f=sys.argv[1]; W,H=160,90; d=subprocess.run(['ffmpeg','-v','error','-threads','3','-i',f,'-vf',f'fps=10,scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
x=np.frombuffer(d,np.uint8).reshape(-1,H,W).astype(np.float32)
import cv2
k=lambda a:cv2.GaussianBlur(a,(0,0),6); e=np.array([np.percentile(np.abs(a-k(a)),99.7) for a in x]); mv=np.r_[9,np.abs(np.diff(x,axis=0)).max((1,2))]
def runs(m,n): 
    o=[];i=0
    while i<len(m):
        j=i
        while j<len(m) and m[j]: j+=1
        if j-i>=n: o.append((f'{i//600}:{i/10%60:04.1f}',round((j-i)/10,1)))
        i=max(j,i+1)
    return o
print('empty >=0.5s',runs(e<float(sys.argv[2]) if len(sys.argv)>2 else e<9,5)); print('still >=3s',runs(mv<5,30)); print(np.percentile(e,[1,5,10,50]))
