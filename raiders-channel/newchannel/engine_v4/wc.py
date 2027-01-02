# wc.py : does every spoken word come through in the finished sound? listens to 60 s blocks, 2 at a time, and lists script words that were not heard
import subprocess,numpy as np,json,re,difflib,sys
from concurrent.futures import ProcessPoolExecutor as P
f=sys.argv[1]; TOT=718.7; WD=json.load(open('words_l.json')); n=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
def go(a):
    from faster_whisper import WhisperModel
    m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=1)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t','62','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(x,beam_size=1); h=[n(w) for q in s for w in q.text.replace('-',' ').split()]; W=[w for w in WD if a+.3<w[1]<a+61]; g=[n(w[0]) for w in W]
    o=[]
    for t,i,j,k,l in difflib.SequenceMatcher(None,g,h,autojunk=False).get_opcodes():
        if t!='equal' and j>i: o.append((round(W[i][1],1),' '.join(g[i:j]),'heard',' '.join(h[k:l])))
    return a,len(g),o
if __name__=='__main__':
    A=[float(a) for a in sys.argv[2:]] or list(np.arange(0,TOT,60))
    with P(4) as X:
        for a,k,o in X.map(go,A): print(int(a),k,o,flush=True)
