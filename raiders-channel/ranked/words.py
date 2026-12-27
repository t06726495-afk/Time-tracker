# words.py part n : word times for every finished take (faster-whisper small)
import sys,glob,os,json,numpy as np,subprocess
from faster_whisper import WhisperModel
p,n=int(sys.argv[1]),int(sys.argv[2]); m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=int(os.environ.get("TH","2"))); fs=sorted(f for f in glob.glob('vo/*.wav') if os.path.getsize(f)>0)[p::n]; O={}
for f in fs:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); s,_=m.transcribe(a,word_timestamps=True,language='en',condition_on_previous_text=False)
    w=[(x.word.strip(),round(x.start,3),round(x.end,3)) for g in s for x in g.words]; O[os.path.basename(f)[:-4]]=w; print(os.path.basename(f)[:-4],round(len(a)/16000,2),'|',' '.join(x[0] for x in w),flush=True)
json.dump(O,open(f'words{p}.json','w'))
