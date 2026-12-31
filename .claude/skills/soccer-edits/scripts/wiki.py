# free photos from Wikimedia Commons, with licence and photographer. usage: wiki.py "search words" [how many]
import sys,json,urllib.request as u,urllib.parse as p,re,time
def ask(q):
    r=u.Request('https://commons.wikimedia.org/w/api.php?'+p.urlencode(q),headers={'User-Agent':'photo-finder/1.0 (personal video project)'}); return json.load(u.urlopen(r,timeout=25))
for s in sys.argv[1:]:
    d=ask(dict(action='query',format='json',generator='search',gsrsearch=s+' filetype:bitmap',gsrnamespace=6,gsrlimit=20,prop='imageinfo',iiprop='url|size|extmetadata|timestamp')); print('==',s)
    P=sorted((d.get('query') or {}).get('pages',{}).values(),key=lambda x:x['index'])
    for x in P:
        i=x['imageinfo'][0]; m=i['extmetadata']; g=lambda k:re.sub('<[^>]+>','',m.get(k,{}).get('value','')).strip().replace('\n',' ')
        if min(i['width'],i['height'])<900: continue
        print(f"{i['width']}x{i['height']} | {g('LicenseShortName')} | {g('Artist')[:40]} | {g('DateTimeOriginal')[:10]} | {x['title'][5:][:85]}")
    time.sleep(2)
