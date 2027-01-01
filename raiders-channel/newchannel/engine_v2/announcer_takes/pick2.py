# pick2.py keys_seed...: find the title after the "Number seven..." lead-in, cut at the quietest spot before it, score it
import sys,re,subprocess,numpy as np,scipy.io.wavfile as wf
sys.path.insert(0,'WORK/two/ed'); from robo import stat
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2); SR=24000
def ld(p,sr): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
for v in sys.argv[1:]:
    p=f'out/{v}.wav'; x=ld(p,SR); s,_=m.transcribe(ld(p,16000),beam_size=5,word_timestamps=True); W=[w for q in s for w in q.words]; txt=' '.join(w.word.strip() for w in W)
    n=240; r=20*np.log10(np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1))+1e-6); on=np.where(r>r.max()-34)[0]; K=[i for i,w in enumerate(W) if re.sub('[^a-z0-9]','',w.word.lower()) in ('7','seven')]; st=W[K[0]+1].start if K else 0; a,b=max(0,int(st*100)-30),int(st*100)+6; j=a+int(np.argmin(np.convolve(r,np.ones(3)/3,'same')[a:b])); end=min(len(r),on[-1]+9)
    y=x[j*n:end*n].astype(np.float64); f=int(.008*SR); y[:f]*=np.linspace(0,1,f); y[-8*n:]*=np.linspace(1,0,len(y[-8*n:])); wf.write(f'out/{v}_cut.wav',SR,y.astype(np.float32)); print(v,'| heard:',txt,'| dip %.0f'%(r[j]-r.max()),'| %.2fs |'%(len(y)/SR),stat(y).split(' | peaks')[0],flush=True)
