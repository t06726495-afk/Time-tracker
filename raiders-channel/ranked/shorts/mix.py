# mix.py: voice + my soundtrack (ducked under the voice) + soft whooshes on cuts only -> mix_K.wav
import numpy as np,scipy.io.wavfile as wf,subprocess
from plan import SH,END,SK,HIT
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000; N=int(END*SR); rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
v=rd(f'voice_{SK}.wav'); v=np.concatenate([v,np.zeros(max(0,N-len(v)))])[:N]; v*=.125/np.sqrt((v[np.abs(v)>.01]**2).mean()); M=np.load(f'music_{SK}.npy')[:N]; M=np.vstack([M,np.zeros((N-len(M),2))])
n=SR//100; e=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,n*4),0,None)); e=maximum_filter1d(e[::n],25); e=uniform_filter1d(np.clip(e/.06,0,1),12); d=np.interp(np.arange(N),np.arange(len(e))*n,e); g=1-.46*d; k=.44; o=np.stack([v,v],1)+M*(k*g)[:,None]
w=rd('../../tp5/whoosh.wav'); w/=np.abs(w).max(); pk=int(np.argmax(np.convolve(np.abs(w),np.ones(480)/480,'same'))); last=-9; big=soft=0
def put(t,a,pan):
    i=int(t*SR)-pk; s=w[max(0,-i):]; i=max(0,i); j=min(N,i+len(s)); o[i:j,0]+=s[:j-i]*a*(1-pan); o[i:j,1]+=s[:j-i]*a*(1+pan)
for x in SH[1:]:
    t=x['t']+.04
    if x['slam']: put(t,.15,0); last=t; big+=1
    elif x['tr']!='cut' and t-last>2. and not any(s['slam'] and 0<s['t']-t<1.4 for s in SH): put(t,.085,.25*(1 if soft%2 else -1)); last=t; soft+=1
o=np.tanh(o*.95); wf.write(f'mix_{SK}.wav',SR,o.astype(np.float32)); r=lambda q:20*np.log10(np.sqrt((q[(np.abs(v)>.01)]**2).mean())+1e-9); print(SK,'whooshes: big',big,'soft',soft,'| voice %.1f music %.1f dB'%(r(v),r((M*(k*g)[:,None]).mean(1))))
