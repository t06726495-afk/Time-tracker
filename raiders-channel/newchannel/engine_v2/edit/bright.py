# bright.py v dir [thr] : how bright each shot is (mean of the frame, and the 95th percentile), and the longest dark runs
import sys,os,glob,cv2,numpy as np,importlib
v,d=sys.argv[1:3]; thr=float(sys.argv[3]) if len(sys.argv)>3 else 30
os.environ['VID']=v; sys.argv=['x']
P=importlib.import_module('plan_'+v)
fs=sorted(glob.glob(f'fr/{d}/*.jpg')); ix=[int(os.path.basename(f)[:-4]) for f in fs]
M={}
for f,i in list(zip(fs,ix))[::2]:
    a=cv2.imread(f,0); M[i]=(a[:int(a.shape[0]*.9)].mean(),np.percentile(a[:int(a.shape[0]*.9)],95))
T=sorted(M); m=np.array([M[i][0] for i in T]); print('frames',len(T),'step',T[1]-T[0],'mean',m.mean().round(1),'median',np.median(m).round(1))
fps=4.0
# dark runs
run=[]; st=None
for i,x in zip(T,m):
    if x<thr and st is None: st=i
    if x>=thr and st is not None: run.append((i-st,st,i)); st=None
if st is not None: run.append((T[-1]-st,st,T[-1]))
run.sort(reverse=True); print('dark share',(m<thr).mean().round(3))
for L,a,b in run[:22]: print(f'{L/fps:5.1f}s  {a/fps:7.2f}-{b/fps:7.2f}  avg {np.mean([M[i][0] for i in T if a<=i<b]):.0f}')
