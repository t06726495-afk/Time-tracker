# same.py PHOTO IDS.json PART PARTS : which stills of these videos contain this exact photo? (matches the picture itself by its corners and texture, not the person's face)
import sys,cv2,numpy as np,glob,os,json,time
cv2.setNumThreads(1); O=cv2.ORB_create(700); S=lambda a: cv2.resize(a,(640,360),interpolation=cv2.INTER_AREA)
q=S(cv2.imread(sys.argv[1],0)); K,Dq=O.detectAndCompute(q,None); V=json.load(open(sys.argv[2])); part,parts=int(sys.argv[3]),int(sys.argv[4]); M=cv2.BFMatcher(cv2.NORM_HAMMING); t=time.time()
P=sorted(p for p in glob.glob('fr/*.jpg') if os.path.basename(p)[:11] in V)[part::parts]; R=[]
for p in P:
    a=cv2.imread(p,0)
    if a is None: continue
    a=S(a); best=0
    for b in (a,a[:,::-1].copy()):
        k,d=O.detectAndCompute(b,None)
        if d is None or len(k)<20: continue
        m=[x for x in M.knnMatch(Dq,d,k=2) if len(x)==2 and x[0].distance<.72*x[1].distance]
        if len(m)<10: continue
        H,ok=cv2.findHomography(np.float32([K[x[0].queryIdx].pt for x in m]),np.float32([k[x[0].trainIdx].pt for x in m]),cv2.RANSAC,4.); best=max(best,int(ok.sum()) if ok is not None else 0)
    R.append((best,p))
    if time.time()-t>50: print('stopped early at',len(R),'of',len(P)); break
R.sort(reverse=True); print(len(R),'checked'); [print('  ',b,p,V[os.path.basename(p)[:11]]) for b,p in R[:4] if b>=9]
