# yt.py: for each topic search YouTube, keep the best channels, fetch cover + 3 stored frames in 720p, build contact sheets
import subprocess, sys, os, json, concurrent.futures as cf
T=dict(burrow_hands="Joe Burrow small hands combine NFL", burrow="Joe Burrow Bengals highlights NFL touchdown pass", burrow_sb="Bengals AFC championship Joe Burrow celebration Super Bowl LVI", mahomes="Patrick Mahomes Super Bowl LVIII trophy celebration NFL", allen="cold weather snow game quarterback throw NFL Josh Allen",
 campbell="Will Campbell Patriots left tackle highlights", campbell_sb="Will Campbell Super Bowl LX pressures Seahawks", campbell_draft="Patriots draft Will Campbell 4th overall NFL Draft 2025", garrett="Myles Garrett 23rd sack record Bengals", garrett2="Myles Garrett Rams sack 2026", garrett_combine="Myles Garrett combine vertical jump 41 inches",
 evans="Mike Evans touchdown catch Buccaneers NFL jump ball", evans2="Mike Evans 1,000 yards 11th straight season Saints", jefferson="Justin Jefferson 4th and 18 catch Bills NFL", jefferson2="Justin Jefferson catch vs Bills every angle",
 henry="Derrick Henry 2,000 yards 2020 Titans Texans", henry2="Derrick Henry stiff arm Josh Norman NFL", henry3="Derrick Henry Ravens touchdown run 2026 NFL", mailata="Jordan Mailata Eagles pancake block highlights", mailata2="Jordan Mailata rugby South Sydney highlights", mailata3="Jordan Mailata Super Bowl LIX champion",
 miller="Von Miller Super Bowl 50 strip sack Cam Newton NFL", miller2="Von Miller bend sack Broncos highlights", miller3="Von Miller Super Bowl 50 MVP", saquon="Saquon Barkley backwards hurdle Jaguars NFL", saquon2="Saquon Barkley 2,000 yards Eagles Cowboys", saquon3="Saquon Barkley Eagles touchdown run Super Bowl season NFL",
 hill="Tyreek Hill touchdown speed Chiefs NFL peace sign", hill2="Tyreek Hill fastest speed 23.24 mph kick return Texans 2016", hill3="Tyreek Hill Dolphins long touchdown NFL", worthy="Xavier Worthy 4.21 40 yard dash record", ross="John Ross 4.22 40 yard dash record combine", ross2="John Ross Bengals touchdown", ross3="Mahomes draft 2017 Chiefs trade up 10th pick John Ross 9th", combine="NFL combine measurements hands arm length players measured")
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
json.dump(S,open('yt.json','w'),indent=0)
