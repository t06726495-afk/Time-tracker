# where is the beat? usage: beats.py song.wav SHORTEST LONGEST   (beat length to look for, in seconds, .5 .95 fits most slowed songs). Prints the beat, how hard each beat hits and how loud it is
import sys,librosa,numpy as np,scipy.signal as ss
f=sys.argv[1]; lo,hi=float(sys.argv[2]),float(sys.argv[3])   # beat length range in seconds
y,sr=librosa.load(f,sr=22050); H=256; S=np.abs(librosa.stft(y,n_fft=1024,hop_length=H)); L=np.log1p(20*S); q=librosa.fft_frequencies(sr=sr,n_fft=1024)
fl=lambda m:np.maximum(0,np.diff(L[m],axis=1,prepend=L[m][:,:1])).mean(0)
low=fl(q<160); al=fl(q>0); on=low/low.std()+al/al.std(); on=on-ss.medfilt(on,87); on=np.maximum(on,0); T=np.arange(len(on))*H/sr
best=[]
for p in np.arange(lo,hi,.0005):
    ph=np.exp(-2j*np.pi*T/p); v=(on*ph).sum(); h=(on*ph**2).sum(); best.append((abs(v)+.5*abs(h),p,(-np.angle(v)/(2*np.pi)*p)%p))
s,p,t0=max(best); print(f,'beat %.4f s (%.1f bpm) first beat %.3f'%(p,60/p,t0),'score %.0f vs median %.0f'%(s,np.median([b[0] for b in best])))
n=int((len(y)/sr-t0)/p); g=lambda x,t:x[max(0,int((t-.05)*sr/H)):int((t+.07)*sr/H)+1].max()
print(' low hit per beat ',' '.join('%d:%.0f'%(i,10*g(low,t0+i*p)/np.percentile(low,99.5)) for i in range(n)))
print(' low hit on halves',' '.join('%.0f'%(10*g(low,t0+(i+.5)*p)/np.percentile(low,99.5)) for i in range(n)))
r=librosa.feature.rms(y=y,frame_length=2048,hop_length=H)[0]; print(' loud dB per beat ',' '.join('%.0f'%(20*np.log10(r[int((t0+i*p)*sr/H):int((t0+(i+1)*p)*sr/H)].mean()+1e-6)) for i in range(n)))
c=librosa.feature.chroma_cqt(y=y,sr=sr,hop_length=1024); b=[c[:,int((t0+i*p)*sr/1024):int((t0+(i+1)*p)*sr/1024)].mean(1) for i in range(n)]; N='C C# D D# E F F# G G# A A# B'.split(); print(' main note',' '.join(N[int(np.argmax(x))] for x in b))
