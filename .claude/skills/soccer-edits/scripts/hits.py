# do the planned cuts land on real hits? usage: hits.py song.wav FIRST_BEAT BEAT_LENGTH 4,7,9.5,...   (cuts counted in beats). The same small offset on every line is fine, a changing one means the beat is wrong
import sys,librosa,numpy as np
f,t0,p=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); B=[float(x) for x in sys.argv[4].split(',')]
x,sr=librosa.load(f,sr=22050); H=64; S=np.abs(librosa.stft(x,n_fft=512,hop_length=H)); L=np.log1p(30*S); q=librosa.fft_frequencies(sr=sr,n_fft=512)
al=np.maximum(0,L[:,4:]-L[:,:-4]).mean(0); lo=np.maximum(0,L[q<180][:,4:]-L[q<180][:,:-4]).mean(0); T=(np.arange(len(al))+2)*H/sr
for b in B:
    t=t0+b*p; w=np.abs(T-t)<.09; i=np.where(w)[0]; a=i[al[i].argmax()]; c=i[lo[i].argmax()]
    print(' beat %5.1f  t %.3f  all hit %+.0f ms (%.0f%%)  bass hit %+.0f ms (%.0f%%)'%(b,t,1000*(T[a]-t),100*(al<al[a]).mean(),1000*(T[c]-t),100*(lo<lo[c]).mean()))
