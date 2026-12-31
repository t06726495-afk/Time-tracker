# follow.py: crop that follows a head, so logos and score bugs stay out. usage: follow.py in.mp4 out.mp4 start seconds boxw boxh keys.json
# keys: [[time, head centre x, head centre y] in source pixels ...]; optical flow fills in between the keys. optional 4th/5th argv after keys: where the head sits in the box (share), then forbidden boxes json
import sys,json,subprocess,cv2,numpy as np
src,out,t0,d,bw,bh,keys=sys.argv[1:8]; t0,d,bw,bh=float(t0),float(d),int(bw),int(bh); K=json.loads(keys); hx,hy=json.loads(sys.argv[8]) if len(sys.argv)>8 else (.5,.36); ban=json.loads(sys.argv[9]) if len(sys.argv)>9 else []
c=cv2.VideoCapture(src); W,H,F=int(c.get(3)),int(c.get(4)),c.get(5); f0=round(t0*F); n=round(d*F); c.set(1,f0); fr=[c.read()[1] for _ in range(n)]; g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in fr]
key={min(n-1,max(0,round(t*F)-f0)):(x,y) for t,x,y in K}; ks=sorted(key); P=np.zeros((n,2))
def step(a,b,p,r=110):
    m=np.zeros_like(g[a]); cv2.circle(m,(int(p[0]),int(p[1])),r,255,-1); q=cv2.goodFeaturesToTrack(g[a],120,.01,5,mask=m)
    if q is None: return np.zeros(2)
    z,s,_=cv2.calcOpticalFlowPyrLK(g[a],g[b],q,None,winSize=(41,41),maxLevel=5); s=s.ravel()==1; return np.median((z-q)[s].reshape(-1,2),0) if s.sum()>5 else np.zeros(2)
for a,b in zip(ks,ks[1:]):
    p=[np.array(key[a],float)]
    for i in range(a,b): p.append(p[-1]+step(i,i+1,p[-1]))
    e=np.array(key[b])-p[-1]; print(f'  {a}-{b}: flow missed the next key by {e.round()}')
    for i in range(a,b+1): P[i]=p[i-a]+e*(i-a)/(b-a)
P[:ks[0]]=P[ks[0]]; P[ks[-1]+1:]=P[ks[-1]]
k=np.exp(-.5*(np.arange(-4,5)/1.6)**2); k/=k.sum(); Q=np.stack([np.convolve(np.pad(P[:,j],4,mode='edge'),k,'valid') for j in(0,1)],1)   # calm the follow a little
x=np.clip(Q[:,0]-bw*hx,0,W-bw); y=np.clip(Q[:,1]-bh*hy,0,H-bh); bad=0
for i in range(n):
    for X0,Y0,X1,Y1 in ban:
        if x[i]<X1 and x[i]+bw>X0 and y[i]<Y1 and y[i]+bh>Y0:
            o=[(X1-x[i],1,0),(x[i]+bw-X0,-1,0),(Y1-y[i],0,1),(y[i]+bh-Y0,0,-1)]; o=[q for q in o if 0<=x[i]+q[0]*q[1]<=W-bw and 0<=y[i]+q[0]*q[2]<=H-bh]; m=min(o,key=lambda q:q[0]*(1.5 if q[2] else 1)); x[i]+=m[0]*m[1]; y[i]+=m[0]*m[2]; bad+=1
if bad: k=np.exp(-.5*(np.arange(-4,5)/2.4)**2); k/=k.sum(); xs=[np.convolve(np.pad(v,4,mode='edge'),k,'valid') for v in(x,y)]; x,y=xs
b=b''.join(cv2.getRectSubPix(f,(bw,bh),(float(a+(bw-1)/2),float(e+(bh-1)/2))).tobytes() for f,a,e in zip(fr,x,y))
subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{bw}x{bh}','-r',str(F),'-i','-','-c:v','libx264','-preset','fast','-crf','8','-pix_fmt','yuv420p',out],input=b,check=True); print('  moved away from a logo on',bad,'of',n,'frames')
