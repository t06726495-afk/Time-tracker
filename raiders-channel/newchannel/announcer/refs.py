# makes one clean 11-second reference clip per speaker and says how deep each voice is
import sys,glob,io,subprocess,numpy as np,pyarrow.parquet as pq,scipy.io.wavfile as wf
sys.path.insert(0,'../lost/ed'); from robo import stat
SR=24000
def dec(b=None,p=None):
    r=subprocess.run(['ffmpeg','-v','error','-i','pipe:0' if b else p,'-ac','1','-ar',str(SR),'-f','f32le','-'],input=b,capture_output=True).stdout; return np.frombuffer(r,np.float32).astype(np.float64)
def trim(x):
    x=x/np.abs(x).max()*.8; n=240; r=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1)); q=np.where(r>.02)[0]; return x[max(0,(q[0]-4)*n):(q[-1]+8)*n]
S={}
for f in sorted(glob.glob('dl/*.parquet')):
    n=f[3:-8]; L=[]
    for b in pq.ParquetFile(f).iter_batches(60): L=b.to_pylist(); break
    L=sorted(L,key=lambda r:-len(r['audio']['bytes']))[:6]; S[n]=[dec(r['audio']['bytes']) for r in L]
for d in sorted(glob.glob('dl/p*/')): S[d[3:-1]]=[dec(p=p) for p in sorted(glob.glob(d+'*'))]
for n,L in S.items():
    o=[]
    for x in L: o+=[trim(x),np.zeros(int(.18*SR))]
    x=np.concatenate(o)[:int(11*SR)]; x=x/np.sqrt((x[np.abs(x)>.01]**2).mean())*.09; x=np.clip(x,-.97,.97); wf.write(f'ref/{n}.wav',SR,x.astype(np.float32)); print(n,round(len(x)/SR,1),stat(x))
