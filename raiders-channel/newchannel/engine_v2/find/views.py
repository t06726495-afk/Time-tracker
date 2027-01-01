import subprocess,sys,concurrent.futures as cf
Q=["best NFL draft prospects of all time what happened","highest graded NFL draft prospects ever what happened to","what happened to the best NFL prospect at every position","greatest NFL prospect at every position","highest rated NFL draft prospect at every position ever","top 10 NFL draft prospects of all time","best NFL draft prospects since 2004","generational NFL prospects what happened","can't miss NFL prospects that busted","perfect NFL draft grade prospects what happened","TheHuddleHouse what happened to the only perfect recruits","highest graded quarterback prospects ever what happened"]
def j(q):
    r=subprocess.run(['yt-dlp','--flat-playlist','--print','%(view_count)s|%(channel)s|%(duration_string)s|%(title)s|%(id)s','ytsearch10:'+q],capture_output=True,text=True,timeout=50).stdout.strip().split('\n'); return q,r
with cf.ThreadPoolExecutor(4) as ex:
    for q,r in ex.map(j,Q):
        print('\n##',q)
        for x in r:
            p=x.split('|')
            try: v=int(p[0])
            except: v=-1
            print(f'  {v:>10,}',' | '.join(p[1:])[:150])
