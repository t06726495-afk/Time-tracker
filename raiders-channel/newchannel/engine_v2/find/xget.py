import sys,json,re,subprocess,os,concurrent.futures as cf
def run(c,t=60):
    try: return subprocess.run(c,capture_output=True,text=True,timeout=t)
    except subprocess.TimeoutExpired: return subprocess.CompletedProcess(c,1,'','timeout')
def job(a):
    acc,i=a.split('/'); f=f'{i}.mp4'; r=run(['yt-dlp','-J','--no-playlist',f'https://x.com/{acc}/status/{i}'])
    try: d=json.loads(r.stdout); d=(d.get('entries') or [d])[0]
    except Exception: return f'{a} NO VIDEO {r.stderr.strip()[-90:]}'
    if not os.path.exists(f): run(['yt-dlp','-q','-f','bv*+ba/b','--merge-output-format','mp4','--no-playlist','--playlist-items','1','-o',f,f'https://x.com/{acc}/status/{i}'],70)
    if not os.path.exists(f): return a+' download failed'
    p=json.loads(run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,avg_frame_rate:format=duration','-of','json',f]).stdout); s=p['streams'][0]; D=float(p['format']['duration'])
    run(['ffmpeg','-v','error','-y','-i',f,'-vf',f"fps={16/D},scale=300:-2,tile=8x2",'-frames:v','1',i+'.jpg']); return f"{a} {s['width']}x{s['height']} {s['avg_frame_rate']} {D:.1f}s {d.get('upload_date')} {re.sub(chr(10),' ',(d.get('description') or '')[:90])}"
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(job,sys.argv[1:]): print(r,flush=True)
