# ears.py: a small "listener": says which plain-word description a piece of sound is closest to (CLAP model, runs on the CPU)
import numpy as np,onnxruntime as ort,librosa,subprocess
from tokenizers import Tokenizer
H='clap/'   # Xenova/clap-htsat-unfused from Hugging Face: audio + text model (quantized) and tokenizer.json
o=ort.SessionOptions(); o.intra_op_num_threads=4
A=ort.InferenceSession(H+'audio_model_quantized.onnx',o); T=ort.InferenceSession(H+'text_model_quantized.onnx',o); K=Tokenizer.from_file(H+'tokenizer.json'); FB=librosa.filters.mel(sr=48000,n_fft=1024,n_mels=64,fmin=50,fmax=14000,htk=False,norm='slaney')
def load(p,ss=0,t=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def emb(x):
    n=480000
    if len(x)<n: x=np.tile(x,max(1,n//max(1,len(x)))); x=np.pad(x,(0,n-len(x)))
    x=x[:n]; S=np.abs(librosa.stft(x,n_fft=1024,hop_length=480,window='hann',center=True,pad_mode='reflect'))**2; m=10*np.log10(np.maximum(1e-10,FB@S)).T.astype(np.float32)[None,None]; e=A.run(None,{A.get_inputs()[0].name:m})[0][0]; return e/np.linalg.norm(e)
def text(L):
    out=[]
    for s in L:
        i=K.encode(s).ids; f={'input_ids':np.array([i],np.int64),'attention_mask':np.ones((1,len(i)),np.int64)}; e=T.run(None,{q.name:f[q.name] for q in T.get_inputs()})[0][0]; out.append(e/np.linalg.norm(e))
    return np.array(out)
