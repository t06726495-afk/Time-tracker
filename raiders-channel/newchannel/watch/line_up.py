# line_up.py: studies every video listed in jobs.txt (one id per line, "id start end fps" for long ones), one at a time, skipping a model when its free limit is used up. Run next to watch.py and study_full.txt
import subprocess,time,os
J=[l.split() for l in open('jobs.txt') if l.strip()]; M=['gemini-3-flash-preview','gemini-3.5-flash-lite','gemini-3.1-flash-lite','gemini-3.1-flash-lite-preview','gemini-flash-lite-latest']; dead=set(); t0=time.time()
def run(j):
    o='m_'+j[0]+'.txt'
    if os.path.exists(o): return
    for m in M*3:
        if m in dead: continue
        t=time.time(); r=subprocess.run(['python3','watch.py',o,m,j[0],'study_full.txt',*j[1:4]],capture_output=True,text=True); s=r.stdout+r.stderr
        if r.returncode==0: open(o,'a').write('\nMODEL '+m); print(round(time.time()-t0),'done',j[0],m,flush=True); time.sleep(max(0,13-(time.time()-t))); return
        w='day' if 'per day' in s else 'minute' if 'per minute' in s else 'busy' if '503' in s else s[-250:]; print(round(time.time()-t0),'no',j[0],m,w,flush=True)
        if w=='day' or 'limit: 0' in s: dead.add(m)
        time.sleep(40 if w=='minute' else 8)
    print('GAVE UP',j[0],flush=True)
for j in J: run(j)
