import sys,glob,librosa,numpy as np
p=int(sys.argv[1])
for f in sorted(glob.glob('vo/*.wav'))[p::2]:
    y,sr=librosa.load(f,sr=16000); f0,v,_=librosa.pyin(y,fmin=60,fmax=350,sr=sr,frame_length=1024,hop_length=512); f0=f0[v&~np.isnan(f0)]; print(f[3:-4],f'{np.median(f0):.0f} Hz',f'p90 {np.percentile(f0,90):.0f}')
