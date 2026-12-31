# sfx.py: get("whoosh-fast-hard") -> (stereo 48k sound, seconds until it hits)      run from the folder that holds sfxpack/
import json,os,subprocess,numpy as np,urllib.request as u
SR=48000; R=os.environ.get('SFXPACK','sfxpack/package/')
if not os.path.exists(R):
    m=json.load(u.urlopen('https://registry.npmjs.org/@fastmotion%2fsfx')); os.makedirs('sfxpack',exist_ok=True)
    u.urlretrieve(m['versions'][m['dist-tags']['latest']]['dist']['tarball'],'sfxpack/p.tgz'); subprocess.run(['tar','-xzf','sfxpack/p.tgz','-C','sfxpack'],check=True)
J={s['id']:s for s in json.load(open(R+'sounds.json'))['sounds']}
def get(i):
    s=J[i]; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',R+s['file'],'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    n=min(len(a),2400); loud=np.sqrt(np.convolve(a.mean(1)**2,np.ones(n)/n,'same')).max()   # loudest moment = 1.0, so volumes are easy to compare
    return a/max(loud,1e-6), (s.get('sync') or {}).get('at',0)
# to put a sound on the frame at time t: start it at t minus the second value
