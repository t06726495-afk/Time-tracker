# mkend2.py KEY SEED ...: styles the chosen closing-line takes. y7 -> end_7.wav (YouTube), i6 -> end_i6.wav (Instagram)
import sys,subprocess,numpy as np,scipy.io.wavfile as wf
sys.path.insert(0,'../../ann'); from sample import style,SR
for k,s in zip(sys.argv[1::2],sys.argv[2::2]):
    z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../../ann/out/end_{k}_s{s}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
    y=style(z,'deep'); o=f"end_{k.replace('y','')}.wav"; wf.write(o,SR,(y*.7).astype(np.float32)); print(o,round(len(y)/SR,2))
