# robo.py: how clean is the voice? compares recordings with what is in the video
import numpy as np,subprocess,sys,json
from scipy.signal import butter,sosfiltfilt
SR=24000
def ld(p,a=0,d=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
def stat(x):
    x=x/np.sqrt((x[np.abs(x)>.01]**2).mean())*.1; H=[];F=[];FL=[];N=1200
    for i in range(0,len(x)-N,240):
        w=x[i:i+N]*np.hanning(N)
        if np.sqrt((x[i:i+N]**2).mean())<.03: continue
        c=np.fft.irfft(np.abs(np.fft.rfft(w,4096))**2); wn=np.fft.irfft(np.abs(np.fft.rfft(np.hanning(N),4096))**2); c=c/np.maximum(wn/wn[0],1e-3); lo,hi=SR//260,SR//65; k=lo+np.argmax(c[lo:hi]); r=min(.9999,max(.01,c[k]/c[0]))
        if r>.5: H.append(10*np.log10(r/(1-r))); F.append(SR/k)
    F=np.array(F); st=12*np.log2(F/np.median(F)); e=x[:len(x)//240*240].reshape(-1,240); crest=20*np.log10(np.percentile(np.abs(x),99.9)/.1)
    X=np.abs(np.fft.rfft(x)); f=np.fft.rfftfreq(len(x),1/SR); hf=10*np.log10((X[(f>5000)]**2).sum()/(X**2).sum())
    return 'clean %.1f dB | pitch %.0f Hz moves %.1f semitones | peaks %.1f dB | air %.1f dB'%(np.median(H),np.median(F),np.std(st[np.abs(st)<11]),crest,hf)
if __name__=='__main__':
    for n,p in (('opening take A, raw','../vo/Na.mp3'),('opening take B, raw','../vo/Nb.mp3'),('opening, cut only','intro.wav'),('opening, cut + sped up','intro_v.wav')): print('%-26s'%n,stat(ld(p)))
    for k in ('7a','7b','6a','6b','5a','5b','4a','4b','3a','3b','3cL','2a','2b','1a','1b','Ea'): print('%-26s'%('story take %s, raw'%k),stat(ld(f'../vo/{k}.mp3')))
