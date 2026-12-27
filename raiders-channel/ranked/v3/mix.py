# mix.py: voice + my soundtrack (ducked under the voice) + soft whooshes on cuts only -> mix.wav
import numpy as np,scipy.io.wavfile as wf,subprocess
from plan import SH,END,T1,sec
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000; N=int(END*SR); rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
v=rd('voice.wav'); v=np.concatenate([v,np.zeros(max(0,N-len(v)))])[:N]; v*=.125/np.sqrt((v[np.abs(v)>.01]**2).mean()); M=np.load('music.npy')[:N]; M=np.vstack([M,np.zeros((N-len(M),2))])
n=SR//100; e=np.sqrt(np.clip(uniform_filter1d(v.astype(np.float64)**2,n*4),0,None)); e=maximum_filter1d(e[::n],25); e=uniform_filter1d(np.clip(e/.06,0,1),12); d=np.interp(np.arange(N),np.arange(len(e))*n,e); g=np.where(np.arange(N)/SR<T1-.7,1-.50*d,1-.42*d); k=.44; o=np.stack([v,v],1)+M*(k*g)[:,None]
w=rd('../../tp5/whoosh.wav'); w/=np.abs(w).max(); pk=int(np.argmax(np.convolve(np.abs(w),np.ones(480)/480,'same'))); last=-9; big=soft=0
def put(t,a,pan):
    i=int(t*SR)-pk; s=w[max(0,-i):]; i=max(0,i); j=min(N,i+len(s)); o[i:j,0]+=s[:j-i]*a*(1-pan); o[i:j,1]+=s[:j-i]*a*(1+pan)
for x in SH:
    t=x['t']+.04
    if x['slam'] and abs(t-T1)>1: put(t,.20,0); last=t; big+=1
for x in SH:
    t=x['t']+.04
    if x['slam'] or x['tr']=='cut' or t<1 or t-last<2.4 and any(abs(t-q)<2.4 for q in [last]) or any(s['slam'] and abs(s['t']-t)<1.6 for s in SH) or T1-1.5<t<T1+.3: continue
    put(t,.085,.25*(1 if soft%2 else -1)); last=t; soft+=1
o=np.tanh(o*.95); wf.write('mix.wav',SR,o.astype(np.float32)); r=lambda q,a,b:20*np.log10(np.sqrt((q[int(a*SR):int(b*SR)]**2).mean())+1e-9); mm=(M*(k*g)[:,None])
print('title whooshes',big,'soft',soft,'| music vs voice dB:',*['r%s %.1f/%.1f'%(k,r(mm,sec(k),sec(k)+18),r(v,sec(k),sec(k)+18)) for k in '8765432'],'#1 %.1f/%.1f'%(r(mm,T1+1,T1+9),r(v,T1+1,T1+9)))
