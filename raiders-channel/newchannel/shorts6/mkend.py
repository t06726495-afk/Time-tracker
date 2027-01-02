import sys,subprocess,numpy as np,scipy.io.wavfile as wf
sys.path.insert(0,'../ann'); from sample import style,SR
for k,s in zip(sys.argv[1::2],sys.argv[2::2]):
    z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../ann/out/end_{k}_s{s}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
    if k=='picks' and len(sys.argv)>9: pass
    y=style(z,'deep'); wf.write(f'end_{k}.wav',SR,(y*.7).astype(np.float32)); print(k,round(len(y)/SR,2))
