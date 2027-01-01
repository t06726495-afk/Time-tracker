# xslow.py: fetches public X posts one at a time with a pause; stops at the first refusal
import subprocess,time,os,json,sys
L=[l.strip() for f in sys.argv[1:] for l in open(f) if l.strip()]; os.chdir('x'); bad=0
for a in L:
    i=a.split('/')[1]; f=i+'.mp4'
    if os.path.exists(f): continue
    r=subprocess.run(['timeout','90','yt-dlp','-q','--no-playlist','--playlist-items','1','-f','bv*[height<=1080]+ba/b[height<=1080]/b','--merge-output-format','mp4','-o',f,f'https://x.com/{a.split("/")[0]}/status/{i}'],capture_output=True,text=True)
    if os.path.exists(f):
        bad=0; p=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,avg_frame_rate:format=duration','-of','json',f],capture_output=True,text=True).stdout); s=p['streams'][0]; D=float(p['format']['duration'])
        subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf',f"fps={16/D},scale=300:-2,tile=8x2",'-frames:v','1','-threads','1',i+'.jpg']); print(a,f"{s['width']}x{s['height']} {s['avg_frame_rate']} {D:.1f}s",flush=True)
    else:
        e=(r.stderr or '').strip()[-140:]; print(a,'NO',e,flush=True)
        if '403' in e or '429' in e or 'uest token' in e: bad+=1
        if bad>=1: print('refused, stopping'); break
    time.sleep(9)
print('END')
