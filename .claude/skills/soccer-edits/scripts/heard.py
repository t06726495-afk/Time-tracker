# is each effect actually audible, and not louder than the song? heard.py plan.json song.m4a : for every hit, how far it stands out of the song in its best frequency band
import sys,os,json,subprocess,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from sfx import get,SR
plan=json.load(open(sys.argv[1])); m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[2],'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); base=np.sqrt((m**2).mean())
B=[(40,90),(90,180),(180,350),(350,700),(700,1400),(1400,2800),(2800,5600),(5600,11000)]; n=4096
def bands(x): x=np.pad(x,(0,max(0,n-len(x)))); X=np.abs(np.fft.rfft(x[:n]*np.hanning(n)))**2; f=np.fft.rfftfreq(n,1/SR); return np.array([10*np.log10(X[(f>=a)&(f<b)].sum()+1e-9) for a,b in B])
for i,at,g,cut in plan:
    a,hit=get(i); a=a.mean(1)*base*10**(g/20); a=a[:int((hit+cut)*SR)] if cut else a; best=(-99,)
    for o in range(0,max(1,len(a)-n//2),n//4):
        p=int((at-hit)*SR)+o
        if p<0 or p+n>len(m): continue
        d=bands(a[o:])-bands(m[p:p+n]); k=int(np.argmax(d)); best=max(best,(d[k],B[k],p/SR,10*np.log10((a[o:o+n]**2).mean()/(m[p:p+n]**2).mean()+1e-9)))
    print(f'  {i:24s} @{at:5.2f}  best band {best[1]} Hz stands out {best[0]:+5.1f} dB at {best[2]:.2f}s  (overall {best[3]:+5.1f} dB)')
