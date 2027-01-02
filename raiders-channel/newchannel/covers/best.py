# best.py TAG MIN: keeps only sharp, full, non-repeating stills from a set and draws them bigger
import sys,json,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
tag,mn=sys.argv[1],float(sys.argv[2]); P=json.load(open(f'fr/{tag}.json'))
def q(ip):
    i,p=ip; a=cv2.imread(p); 
    if a is None or a.shape[1]<1280: return None
    a=cv2.resize(a,(1280,720)) if a.shape[1]!=1280 else a; g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); b=cv2.GaussianBlur(g,(0,0),1); L=cv2.Laplacian(b,cv2.CV_64F)
    t=[L[y:y+180,x:x+160].var() for y in range(0,720,180) for x in range(0,1280,160)]; s=float(np.mean(sorted(t)[-10:])); bl=float((g<8).mean())
    return i,s,bl,cv2.resize(g,(16,9),interpolation=cv2.INTER_AREA).astype(float),a
with ThreadPoolExecutor(4) as X: R=[r for r in X.map(q,enumerate(P)) if r]
K=[]
for r in sorted(R,key=lambda r:-r[1]):
    if r[1]<mn or r[2]>.30: continue
    if any(np.abs(r[3]-k[3]).mean()<9 for k in K): continue
    K.append(r)
K.sort(key=lambda r:r[0]); C=5; w,h=376,212; per=30
for s0 in range(0,len(K),per):
    n=K[s0:s0+per]; S=np.zeros((-(-len(n)//C)*(h+16),C*w,3),np.uint8)+20
    for j,r in enumerate(n):
        x,y=j%C*w,j//C*(h+16); S[y+15:y+15+h-2,x+1:x+w-3]=cv2.resize(r[4],(w-4,h-2),interpolation=cv2.INTER_AREA); cv2.putText(S,f'{r[0]}  {r[1]:.0f}',(x+3,y+12),cv2.FONT_HERSHEY_SIMPLEX,.42,(90,230,255),1,cv2.LINE_AA)
    cv2.imwrite(f'b_{tag}_{s0//per}.png',S)
print(tag,len(R),'->',len(K),'kept',-(-len(K)//per),'sheets')
