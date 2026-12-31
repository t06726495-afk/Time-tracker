import sys,json,subprocess,numpy as np,scipy.io.wavfile as wf
sys.path.insert(0,'../../ann'); from sample import style,SR
T={7:21,6:34,3:int(sys.argv[1]) if len(sys.argv)>1 else 34}
for k,s in T.items():
    z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../../ann/out/end_{k}_s{s}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
    if not len(z): print('no',k); continue
    y=style(z,'deep'); wf.write(f'end_{k}.wav',SR,(y*.7).astype(np.float32)); print(k,s,round(len(y)/SR,2),'s')
