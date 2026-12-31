# mix.py: voice + my soundtrack (turned down under the voice) + soft whooshes on the moving cuts -> mix.wav
import numpy as np,scipy.io.wavfile as wf,subprocess
from plan import SH,TOT,s0,w
from G import Title
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000; N=int(TOT*SR); rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
v=rd('voice.wav'); v=np.concatenate([v,np.zeros(max(0,N-len(v)))])[:N]; v*=.125/np.sqrt((v[np.abs(v)>.01]**2).mean()); h=SR//10; q=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,int(.8*SR)),0,None))[::h]; v*=np.interp(np.arange(N),np.arange(len(q))*h,uniform_filter1d(np.clip(.135/np.maximum(q,1e-6),.6,1),5));   # pull down the few words he hits too hard
M=np.load('music.npy')[:N]; M=np.vstack([M,np.zeros((N-len(M),2),np.float32)])
n=SR//100; e=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,n*4),0,None)); e=maximum_filter1d(e[::n],35); e=uniform_filter1d(np.clip(e/.06,0,1),18); d=np.interp(np.arange(N),np.arange(len(e))*n,e); g=1-.58*d; k=.175; mm=M*(k*g)[:,None]; o=np.stack([v,v],1)+mm
W=rd('../../tp5/whoosh.wav'); W/=np.abs(W).max(); pk=int(np.argmax(np.convolve(np.abs(W),np.ones(480)/480,'same'))); last=-9; c=0
def put(t,a,pan):
    i=int(t*SR)-pk; s=W[max(0,-i):]; i=max(0,i); j=min(N,i+len(s)); o[i:j,0]+=s[:j-i]*a*(1-pan); o[i:j,1]+=s[:j-i]*a*(1+pan)
T=[x['t'] for x in SH if isinstance(x['bg'],Title)]
for t in T: put(t+.04,.17,0); c+=1
for x in SH:
    t=x['t']+.04
    if x['tr'] in ('whip','zoom') and t>1 and min(abs(t-q) for q in T)>2 and t-last>4 and not s0('13')<t<s0('E0'): put(t,.075,.25*(1 if c%2 else -1)); last=t; c+=1
o=np.tanh(o*.95); wf.write('mix.wav',SR,o.astype(np.float32)); r=lambda q,a,b:20*np.log10(np.sqrt((q[int(a*SR):int(b*SR)]**2).mean())+1e-9)
print('whooshes',c,'| music minus voice dB:',{p:round(r(mm,s0(p),s0(p)+8)-r(v,s0(p),s0(p)+8),1) for p in ('O0','70','73','60','63','51','53','40','44','30','33','36','20','25','10','14','E0','E1')})
