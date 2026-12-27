import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','../NFL_Physical_Advantages_v1.mp4','-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); p=int(sys.argv[1]); c=[0,88.9,len(a)/16000]; a=a[int(c[p]*16000):int(c[p+1]*16000)]
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2); s,_=m.transcribe(a,language='en',word_timestamps=True,condition_on_previous_text=False)
w=[x for g in s for x in g.words]; print(' '.join(x.word.strip() for x in w)); print('gaps >0.8s:',[(round(x.end+c[p],1),round(y.start-x.end,2)) for x,y in zip(w,w[1:]) if y.start-x.end>.8])
