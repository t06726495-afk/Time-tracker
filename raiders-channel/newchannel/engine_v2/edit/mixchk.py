# mixchk.py v file part parts : can every word of the finished mix be heard? whisper hears the final sound, and its words are lined up with the clean voice's words
import sys,json,re,subprocess,difflib,numpy as np
from faster_whisper import WhisperModel
v,f,a,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); W=json.load(open(f'words_{v}.json')); T=W[-1][2]+1
cuts=[0]; 
for i in range(1,n):
    t=T*i/n; j=min(range(1,len(W)),key=lambda j:abs(W[j][1]-t)-(W[j][1]-W[j-1][2])*6); cuts.append((W[j][1]+W[j-1][2])/2)
cuts.append(T); t0,t1=cuts[a],cuts[a+1]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',f,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=int(sys.argv[5]) if len(sys.argv)>5 else 2)
s,_=m.transcribe(x,beam_size=3,word_timestamps=True,condition_on_previous_text=False); H=[(w.word.strip(),w.start+t0,w.end+t0) for q in s for w in q.words]
nz=lambda s:re.sub(r"[^a-z0-9']",'',s.lower()); w=[q for q in W if t0<=q[1]<t1]; A=[nz(q[0]) for q in w]; B=[nz(q[0]) for q in H]
for t,a0,b0,c,e in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if t!='equal': print(f"{(w[min(a0,len(w)-1)][1]):7.2f} {t:8s} said: {' '.join(A[a0:b0]):40s} heard: {' '.join(B[c:e])}",flush=True)
print('part',a,'done',round(t0),round(t1),len(A),'words')
