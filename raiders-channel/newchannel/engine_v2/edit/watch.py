# watch.py v dir mode out args: contact sheets from the frames of a finished cut (4 a second). mode shots a b -> start, middle, end of every shot; mode time t0 t1 step -> one frame every step seconds
import sys,os,cv2,numpy as np
v,d,mode,out=sys.argv[1:5]; A=sys.argv[5:]; os.environ['VID']=v; W,H=480,270
def fr(t): 
    f=f'fr/{d}/{max(1,int(round(t*4))+1):05d}.jpg'; a=cv2.imread(f); return a if a is not None else np.zeros((H,W,3),np.uint8)
def tag(a,s): a=a.copy(); cv2.rectangle(a,(W-118,0),(W,20),(0,0,0),-1); cv2.putText(a,s,(W-114,15),0,.46,(0,255,255),1,cv2.LINE_AA); return a
if mode=='shots':
    import importlib; p=importlib.import_module('plan_'+v); p.endshots(); i0,i1=int(A[0]),int(A[1]); T=[]
    for i in range(i0,min(i1,len(p.SH))): x=p.SH[i]; n=max(2,min(4,int(x['d']/1.3)+1)); T+=[(x['t']+.15+(x['d']-.30)*k/(n-1),f'{i} {x["t"]:.0f}s') for k in range(n)]
else: t0,t1,st=map(float,A[:3]); T=[(t,f'{t:.2f}') for t in np.arange(t0,t1,st)]
c=int(A[3]) if mode=='time' and len(A)>3 else 6; I=[tag(fr(t),s) for t,s in T]; I+=[np.zeros((H,W,3),np.uint8)]*(-len(I)%c); S=np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]); k=min(1.,1980/S.shape[1]); S=cv2.resize(S,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); cv2.imwrite(out,S,[1,84]); print(len(T),S.shape)
