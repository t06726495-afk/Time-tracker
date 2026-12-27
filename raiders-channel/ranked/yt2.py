# yt.py: for each topic search YouTube, keep the best channels, fetch cover + 3 stored frames in 720p, build contact sheets
import subprocess, sys, os, json, concurrent.futures as cf
T=dict(gcomb="Myles Garrett 2017 NFL Scouting Combine workout", gcomb2="Myles Garrett combine highlights Texas A&M vertical 40", garms="Myles Garrett long arms one arm sack Browns", rugby="Jordan Mailata rugby league South Sydney Rabbitohs U20 try", rugby2="Jordan Mailata rugby highlights before NFL", hret="Tyreek Hill 105 yard kick return touchdown Texans called back 2016", hmph="Tyreek Hill Next Gen Stats fastest ball carrier speed", mbend="Von Miller edge rush bend film breakdown", mbend2="Von Miller ghost rush dip sack Broncos", carm="Will Campbell arm length combine short arms", evtall="Mike Evans mossed defender touchdown Buccaneers", rice="Jerry Rice 49ers highlights", hspeed="Tyreek Hill Dolphins 80 yard touchdown vs Chargers 2023", handsz="quarterback hand size measurement NFL combine", roster="2017 NFL Draft Bengals select John Ross", mahdraft="2017 NFL Draft Chiefs select Patrick Mahomes", saqjump="Saquon Barkley reverse hurdle photo", jefjump="Justin Jefferson one handed catch Bills photo")
os.makedirs('yt',exist_ok=True)
def job(k):
    r=subprocess.run(['yt-dlp','--flat-playlist','--print','%(id)s|%(channel)s|%(duration_string)s|%(title)s','ytsearch6:'+T[k]],capture_output=True,text=True,timeout=60).stdout.strip().split('\n')
    r=[x.split('|',3) for x in r if x.count('|')>=3]; r.sort(key=lambda x: 0 if x[1].strip().startswith('NFL') or x[1] in('ESPN','CBS Sports') else 1); L=[]
    for x in r[:4]:
        for n in('maxresdefault','maxres1','maxres2','maxres3'):
            f=f'yt/{k}__{x[0]}__{n}.jpg'
            if not os.path.exists(f):
                c=subprocess.run(['curl','-s','-m','10','-o',f,'-w','%{http_code}',f'https://i.ytimg.com/vi/{x[0]}/{n}.jpg'],capture_output=True,text=True).stdout
                if c!='200': os.remove(f) if os.path.exists(f) else None; continue
            L.append(f)
    return k,r[:4],L
S={}
with cf.ThreadPoolExecutor(6) as ex:
    for k,r,L in ex.map(job,[k for k in T if len(sys.argv)<2 or k in sys.argv[1:]]): S[k]=dict(v=r,f=L); print(k,len(L),flush=True)
json.dump(S,open('yt_b.json','w'),indent=0)
