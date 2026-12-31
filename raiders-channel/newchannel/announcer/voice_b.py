# voice_b.py: the saved "Voice B" trailer announcer. Makes finished lines, ready to drop in a video.
#   python voice_b.py ref                                  downloads his 4 recordings (about 1 MB) and builds voice_b_ref.wav
#   python voice_b.py say OUT_NAME "Number seven... Michael Dyer." [seed ...]     raw takes: OUT_NAME_s21.wav, OUT_NAME_s34.wav
#   python voice_b.py finish IN.wav OUT.wav                the trailer sound: a little lower, more body, small room
# Needs: ffmpeg, numpy, scipy. "say" also needs chatterbox-tts 0.1.7 (free, runs on the CPU, about 25 s per short line).
import sys,os,io,zipfile,subprocess,numpy as np,urllib.request as u,scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt,fftconvolve
REF='voice_b_ref.wav'; ZIP='https://huggingface.co/datasets/arampacha/vctk_22kHz/resolve/main/raw_data.zip'; FILES=['p345/p345_%s.wav'%n for n in ('008','021','023','317')]
SET=dict(exaggeration=.5,cfg_weight=.28,temperature=.7)   # sad or serious lines: exaggeration .35
def ld(p,sr,b=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','pipe:0' if b else p,'-ac','1','-ar',str(sr),'-f','f32le','-'],input=b,capture_output=True).stdout,np.float32).astype(np.float64)
class Web(io.RawIOBase):   # reads single files out of the 10 GB zip without downloading it
    def __init__(s): r=u.urlopen(u.Request(ZIP,headers={'Range':'bytes=0-0'})); s.n=int(r.headers['Content-Range'].split('/')[1]); s.p=0; s.url=r.geturl()
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def readinto(s,b):
        if s.p>=s.n: return 0
        e=min(s.n,s.p+len(b))-1; d=u.urlopen(u.Request(s.url,headers={'Range':f'bytes={s.p}-{e}'})).read(); b[:len(d)]=d; s.p+=len(d); return len(d)
def ref():
    SR=24000; z=zipfile.ZipFile(io.BufferedReader(Web(),1<<22)); o=[]
    for f in FILES:
        x=ld(None,SR,z.read(f)); x=x/np.abs(x).max()*.8; n=240; r=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1)); q=np.where(r>.02)[0]; o+=[x[max(0,(q[0]-4)*n):(q[-1]+8)*n],np.zeros(int(.18*SR))]
    x=np.concatenate(o)[:11*SR]; x=x/np.sqrt((x[np.abs(x)>.01]**2).mean())*.09; wf.write(REF,SR,np.clip(x,-.97,.97).astype(np.float32)); print(REF,round(len(x)/SR,1),'s')
def say(out,text,seeds):
    import torch,torchaudio as ta
    from chatterbox.tts import ChatterboxTTS
    torch.set_num_threads(4); m=ChatterboxTTS.from_pretrained(device='cpu'); m.prepare_conditionals(REF,exaggeration=SET['exaggeration'])
    for s in seeds: torch.manual_seed(s); ta.save(f'{out}_s{s}.wav',m.generate(text,**SET),m.sr); print(f'{out}_s{s}.wav')
def finish(a,b):
    SR=48000; x=sosfilt(butter(2,75,'high',fs=SR,output='sos'),ld(a,SR)); n=int(len(x)/.93); x=np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x); x=x+.5*sosfilt(butter(2,[90,220],'band',fs=SR,output='sos'),x)
    r=np.random.default_rng(3); k=int(.7*SR); i=r.normal(size=(k,2))*np.exp(-6.9*np.arange(k)/k)[:,None]; i=sosfilt(butter(2,[250,5000],'band',fs=SR,output='sos'),i,axis=0); i/=np.sqrt((i**2).sum(0)); y=np.zeros((n+k,2)); y[:n]+=x[:,None]
    for c in (0,1): z=fftconvolve(x,i[:,c]); y[:len(z),c]+=z*.10
    wf.write(b,SR,(y/np.sqrt((x[np.abs(x)>.01]**2).mean())*.155).astype(np.float32))
if __name__=='__main__':
    a=sys.argv
    if a[1]=='ref': ref()
    elif a[1]=='say': say(a[2],a[3],[int(s) for s in a[4:]] or [21,34])
    else: finish(a[2],a[3])
