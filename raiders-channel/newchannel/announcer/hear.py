import subprocess,glob,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=4)
for p in sorted(glob.glob('out/*_name.wav')):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); d=len(x)/16000; x=np.pad(x,8000); print(p[4:-9],round(d,2),'alone:',' '.join(s.text for s in m.transcribe(x)[0]))
