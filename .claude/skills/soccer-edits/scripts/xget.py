# download X posts at best quality and make a contact sheet of each. usage: xget.py ytdlp outdir ID...
import sys,subprocess,os,glob
from concurrent.futures import ThreadPoolExecutor
Y,D=sys.argv[1:3]; os.makedirs(D+'/sheets',exist_ok=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def one(i):
    f=f'{D}/{i}.mp4'
    if not os.path.exists(f):
        r=subprocess.run([Y,'--no-warnings','-q','-f','bv*+ba/b','--merge-output-format','mp4','-o',f,f'https://x.com/i/status/{i}'],capture_output=True,text=True)
        if not os.path.exists(f): return i,'FAILED '+r.stderr.strip()[-120:]
    d=dur(f); n=24; s=f'{D}/sheets/{i}.png'
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-threads','1','-i',f,'-vf',f"fps={n/d},scale=-2:230,drawtext=text='%{{pts\\:flt}}':fontsize=22:fontcolor=yellow:box=1:boxcolor=black,tile=6x4",'-frames:v','1',s]); return i,f'{d:.1f}s '+('sheet ok' if os.path.exists(s) else 'NO SHEET')
with ThreadPoolExecutor(3) as p:
    for r in p.map(one,sys.argv[3:]): print(*r,flush=True)
