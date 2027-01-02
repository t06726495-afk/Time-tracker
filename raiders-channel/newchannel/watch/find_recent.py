# yv.py : newest football videos that did well on small channels. prints views, age, length, title, channel
import json,re,sys,urllib.request as U,urllib.parse as Q
from concurrent.futures import ThreadPoolExecutor as P
SP=sys.argv[1]   # search filter: this month + 20 min or 4-20 min
def go(q):
    o=[]
    try:
        b=U.urlopen(U.Request(f'https://www.youtube.com/results?sp={SP}&search_query='+Q.quote(q),headers={'User-Agent':'Mozilla/5.0','Accept-Language':'en'}),timeout=20).read().decode('utf8','ignore')
        d=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',b)[1])
        def w(x):
            if isinstance(x,dict):
                c=x.get('videoRenderer')
                if c:
                    g=lambda k:c.get(k,{}).get('simpleText','') ; v=g('viewCountText').split()[0].replace(',','') if g('viewCountText') else '0'
                    ow=c.get('ownerText',{}).get('runs',[{}])[0]; u=ow.get('navigationEndpoint',{}).get('browseEndpoint',{}).get('canonicalBaseUrl','')
                    o.append((int(v) if v.isdigit() else 0,g('publishedTimeText'),g('lengthText'),c['title']['runs'][0]['text'][:90],ow.get('text',''),u,c.get('videoId')))
                for k in x.values(): w(k)
            elif isinstance(x,list): [w(k) for k in x]
        w(d)
    except Exception as e: print(q,type(e).__name__)
    return o
if __name__=='__main__':
    S={}
    with P(3) as X:
        for r in X.map(go,sys.argv[2:]):
            for v in r: S[v[6]]=v
    for v in sorted(S.values(),reverse=True)[:45]: print(*v,sep=' | ')
