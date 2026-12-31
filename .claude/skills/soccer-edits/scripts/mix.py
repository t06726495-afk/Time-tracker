# puts the sound effects under the song. usage: mix.py plan.json song.m4a video.mp4 out.mp4 [out-no-music.mp4, only if asked for]     (run from the folder with sfxpack/)
# plan: [[sound id, second it must hit, volume in dB against the song, longest length in seconds or null], ...]
import sys,os,json,subprocess,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from sfx import get,SR
plan,song,vid,out=sys.argv[1:5]; nom=sys.argv[5] if len(sys.argv)>5 else None; plan=json.load(open(plan)); ff=lambda *a,**k:subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*a],check=True,**k)
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',song,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy(); d=float(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration','-of','csv=p=0',vid],capture_output=True,text=True).stdout); N=int(d*SR); m=np.pad(m,((0,max(0,N-len(m))),(0,0)))[:N]
mono=m.mean(1); lev=lambda x:np.sqrt((x**2).mean()+1e-12); fx=np.zeros((N,2)); base=lev(mono)
for i,at,g,cut in plan:
    a,hit=get(i)
    if cut:
        n=int((hit+cut)*SR); a=a[:n]; k=min(len(a),int(.09*SR)); a[-k:]*=np.linspace(1,0,k)[:,None]**1.5
    s=int(round((at-hit)*SR)); a=a*base*10**(g/20); o=max(0,-s); s=max(0,s); a=a[o:o+max(0,N-s)]; fx[s:s+len(a)]+=a
    p=int(at*SR); w=slice(max(0,p-1200),p+3600); t=20*np.log10(lev(a.mean(1)[max(0,p-1200-s):p+3600-s])/lev(mono[w])); print(f'  {i:28s} hits {at:6.2f}s  {t:+5.1f} dB against the song right there, lasts {len(a)/SR:.2f}s')
def write(x,video,o):
    ff('-f','f32le','-ar',str(SR),'-ac','2','-i','-','-i',video,'-map','1:v','-map','0:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',o,input=x.astype(np.float32).tobytes())
def lufs(x):
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode().split('Summary')[-1]
    f=lambda k:float(r.split(k)[1].split()[0]); return f('I:'),f('Peak:')
def limit(x,c):                                            # soft look-ahead limiter so peaks stay under the ceiling without crackle
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    g=np.minimum(1,c/np.maximum(np.abs(x).max(1),1e-9)); n=int(.006*SR); return x*uniform_filter1d(minimum_filter1d(g,2*n+1),n)[:,None]
x=m+fx; k=10**((-14-lufs(x)[0])/20); y=limit(x*k,10**(-1.8/20)); y=limit(y*10**((-14-lufs(y)[0])/20),10**(-1.8/20)); print('  loudness %.1f LUFS, peak %.1f dB'%lufs(y)); print('  song alone would be %.1f LUFS'%lufs(m*k)[0])
write(y,vid,out)
if nom: write(limit(fx*k,10**(-1.8/20)),vid,nom)
