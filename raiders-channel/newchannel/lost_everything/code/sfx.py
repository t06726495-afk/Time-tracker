# sfx.py: sound-effect library (320 public-domain effects, "SFX Kit by Wyzowl", CC0). get(id) -> stereo 48k, loudest 50 ms = 1.0, and the moment inside the file that should land on the picture
import json,subprocess,numpy as np
R='sfxpack/package/'   # npm package @fastmotion/sfx, unpacked here
J={s['id']:s for s in json.load(open(R+'sounds.json'))['sounds']}; SR=48000; _c={}
def get(i,rate=1.):
    if (i,rate) not in _c:
        s=J[i]; af=['-af',f'asetrate={int(SR*rate)},aresample={SR}'] if rate!=1 else []
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',R+s['file'],'-ar',str(SR)]+af+['-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
        m=a.mean(1); n=min(len(m),2400); e=np.sqrt(np.convolve(m**2,np.ones(n)/n,'same')).max(); _c[(i,rate)]=(a/max(e,1e-6),s['sync']['at']/rate if isinstance(s.get('sync'),dict) else 0.)
    return _c[(i,rate)]
if __name__=='__main__':
    import sys
    for k in sys.argv[1:]: a,b=get(k); print(k,len(a)/SR,'lands at',b,'peak',round(float(np.abs(a).max()),2),J[k]['description'][:110])
