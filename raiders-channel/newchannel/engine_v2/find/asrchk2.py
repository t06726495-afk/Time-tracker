# asrchk.py DIR keys..: what whisper hears vs the script; saves word times
import sys,json,re,subprocess,difflib,numpy as np,os
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2); d=sys.argv[1]; C=dict(json.load(open(d+'/chunks.json'))); nz=lambda s:re.sub(r"[^a-z0-9']",'',s.lower())
for k in sys.argv[2:] or C:
    f=f'{d}/vo/{k}.mp3'
    if not os.path.exists(f): continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(x,beam_size=5,word_timestamps=True); W=[(w.word.strip(),w.start,w.end) for q in s for w in q.words]; json.dump(W,open(f'{d}/vo/{k}.wh.json','w'))
    A=[nz(w) for w in re.sub(r'\[[a-z ]+\]','',' '.join(C[k.split("_")[0]])).split()]; B=[nz(w[0]) for w in W]; D=[]
    for t,a,b,c,e in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if t!='equal': D.append(' '.join(A[a:b])+' > '+' '.join(B[c:e]))
    print(k,'%.1fs'%(len(x)/16000),'|',' ; '.join(D),flush=True)
