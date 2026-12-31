# ears.py: python3 ears.py my_edit.mp4 [a_reference_i_like.mp4]      run from the folder that holds clap/
import sys,os,subprocess,numpy as np,onnxruntime as ort,librosa,urllib.request as u
from tokenizers import Tokenizer
from scipy.signal import butter,sosfiltfilt
os.makedirs('clap',exist_ok=True)
for f in ('tokenizer.json','onnx/audio_model_quantized.onnx','onnx/text_model_quantized.onnx'):
    p='clap/'+os.path.basename(f)
    if not os.path.exists(p): u.urlretrieve('https://huggingface.co/Xenova/clap-htsat-unfused/resolve/main/'+f,p)
A=ort.InferenceSession('clap/audio_model_quantized.onnx'); T=ort.InferenceSession('clap/text_model_quantized.onnx'); K=Tokenizer.from_file('clap/tokenizer.json')
FB=librosa.filters.mel(sr=48000,n_fft=1024,n_mels=64,fmin=50,fmax=14000,htk=False,norm='slaney'); unit=lambda e:e/np.linalg.norm(e)
def hear(x):
    x=np.resize(x/max(1e-6,np.sqrt((x**2).mean()))*.1,480000); S=np.abs(librosa.stft(x,n_fft=1024,hop_length=480))**2; m=10*np.log10(np.maximum(1e-10,FB@S)).T.astype(np.float32)[None,None]
    return unit(A.run(None,{A.get_inputs()[0].name:m})[0][0])
def text(s):
    i=K.encode(s).ids; f={'input_ids':np.array([i],np.int64),'attention_mask':np.ones((1,len(i)),np.int64)}; return unit(T.run(None,{q.name:f[q.name] for q in T.get_inputs()})[0][0])
P=['a professional sports highlights edit with music and sound design','an exciting movie trailer','a noisy chaotic mess of overlapping sounds','cheap cartoon sound effects','harsh distorted audio','a soccer stadium crowd cheering']; E=np.array([text(p) for p in P])
db=lambda x:10*np.log10((x**2).mean()+1e-12); band=lambda x,a,b:db(sosfiltfilt(butter(4,[a,b],'band',fs=48000,output='sos'),x))-db(x)
for v in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',v,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    print('\n',v,'%.0fs'%(len(x)/48000)); print('  deep bass %.1f | middle %.1f | sharp %.1f dB'%(band(x,25,75),band(x,300,3000),band(x,3000,9000)))
    for t in range(0,max(1,len(x)//48000-2),5):
        c=x[t*48000:(t+5)*48000]; s=E@hear(c); print('  %3ds  loudness %.0f dB  sounds like: %s'%(t,db(c),', '.join('%s (%.2f)'%(P[i],s[i]) for i in np.argsort(-s)[:2])))
        print('        mess %.2f  cartoon %.2f  distorted %.2f  | pro edit %.2f  trailer %.2f'%(s[2],s[3],s[4],s[0],s[1]))   # every score, to put next to the reference's
