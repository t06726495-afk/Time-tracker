# base.py: the finished narration of v5 as one track + word times (new opening, then the stories)
import json,numpy as np,scipy.io.wavfile as wf,subprocess
SR=48000; TI=31.55; CUT=25.5; rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
a=rd('../ed/voice.wav'); b=rd('../ed/intro3.wav'); rm=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean()); b*=rm(a)/rm(b); c=int(CUT*SR); i=int(TI*SR); v=np.zeros(i+len(a)-c,np.float32); v[:len(b)]=b[:len(v)]; v[i:]+=a[c:]
W=json.load(open('../ed/words_i.json'))+[[q[0],round(q[1]+TI-CUT,3),round(q[2]+TI-CUT,3),*q[3:]] for q in json.load(open('../ed/words.json')) if q[1]>=CUT]
wf.write('base/voice_l.wav',SR,v); json.dump(W,open('base/words_l.json','w')); P={}
for q in W: P.setdefault(q[3]+str(q[4]),[]).append(q)
K=list(P); print(len(v)/SR)
for x,y in zip(K,K[1:]+[None]): print(x,round(P[x][0][1],1),'gap after',round(P[y][0][1]-P[x][-1][2],2) if y else '-','|',' '.join(q[0] for q in P[x])[:70],'...',P[x][-1][0])
