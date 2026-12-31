# asr2.py a d: what a listener hears in the finished sound, a seconds in, d long
import subprocess,numpy as np,sys
from faster_whisper import WhisperModel
m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=1); a,d=float(sys.argv[1]),float(sys.argv[2])
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i','audio2.m4a','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
s,_=m.transcribe(x,beam_size=5); print(' '.join(q.text.strip() for q in s))
