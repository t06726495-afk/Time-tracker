# where the weight sits in the last word: first half of the voiced part vs second half, and what an ear hears in the last word alone
import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=3)
for p in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); r=20*np.log10(np.sqrt((x[:len(x)//160*160].reshape(-1,160)**2).mean(1))+1e-6); r-=r.max(); j=int(len(r)*.42); q=[i for i in range(j,len(r)) if r[i]>-14]
    print(p[4:-9],'len %.2f'%(len(x)/16000),'heard:',' '.join(s.text for s in m.transcribe(np.pad(x,8000))[0]),'| last word:',' '.join(str(int(v)) for v in r[max(j,q[0]-4):q[-1]+6]))
