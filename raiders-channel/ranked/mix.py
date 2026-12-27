# mix.py: voice + soft whooshes (section titles louder, other cuts quiet and at least 2.2 s apart)
import json,numpy as np,scipy.io.wavfile as wf,subprocess
I=json.load(open('info.json')); SR=48000; N=int(I['end']*SR)
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
v=rd('voice.wav'); o=np.zeros(N,np.float32); o[:len(v)]=v[:N]; w=rd('../tp5/whoosh.wav'); w=w/np.abs(w).max(); pk=np.argmax(np.convolve(np.abs(w),np.ones(480)/480,'same')); last=-9
def put(t,g):
    a=int(t*SR)-pk; s=w[max(0,-a):]; a=max(0,a); e=min(N,a+len(s)); o[a:e]+=s[:e-a]*g
T=I['titles']; print('whoosh len',len(w)/SR,'peak at',pk/SR)
for t in T: put(t+.05,.16)
n=0
for c in I['cuts'][1:]:
    if min(abs(c-t) for t in T)<1.2 or c-last<2.2: continue
    put(c+.04,.055); last=c; n+=1
print('titles',len(T),'soft',n); wf.write('mix.wav',SR,(np.tanh(o*1.0)).astype(np.float32))
