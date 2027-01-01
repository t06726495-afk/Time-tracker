# gap.py v dir [sec] [thr]: real stretches with no visible change, measured on the low-res frames (4 a second)
import sys,cv2,numpy as np,os,json
v,d=sys.argv[1:3]; G=float(sys.argv[3]) if len(sys.argv)>3 else 2.5; TH=float(sys.argv[4]) if len(sys.argv)>4 else 26
WD=json.load(open(f'words_{v}.json')); WD=WD['w'] if isinstance(WD,dict) and 'w' in WD else WD
n=max(int(f[:5]) for f in os.listdir(f'fr/{d}') if f.endswith('.jpg')); P=None; E=[0.]
for i in range(1,n+1):
    a=cv2.imread(f'fr/{d}/{i:05d}.jpg',0)
    if a is None: P=None; E.append((i-1)/4); continue
    a=a[:236].astype(np.float32)                      # leave the captions out
    if P is not None:
        q=cv2.resize(cv2.absdiff(a,P),(20,10),interpolation=cv2.INTER_AREA); m=q.max()
        if m>TH or q.mean()>7: E.append((i-1)/4)
    P=a
out=[(a,b) for a,b in zip(E,E[1:]+[n/4]) if b-a>=G]
def say(a,b):
    r=[]
    for q in WD:
        t=q[1] if isinstance(q,(list,tuple)) else q.get('t'); s=q[0] if isinstance(q,(list,tuple)) else q.get('w')
        if a<=t<b: r.append(s)
    return ' '.join(r)
print(len(out),'stretches, longest first')
for a,b in sorted(out,key=lambda x:x[0]-x[1]): print('%.1fs  %.2f-%.2f  %s'%(b-a,a,b,say(a,b)[:120]))
