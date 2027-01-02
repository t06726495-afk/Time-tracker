import sys,os,json,time,urllib.request as U, urllib.error
U.HTTPError=urllib.error.HTTPError
K={'x-goog-api-key':os.environ['GEMINI_API_KEY']}; B='https://generativelanguage.googleapis.com'
def up(p):
    n=os.path.getsize(p); r=U.urlopen(U.Request(B+'/upload/v1beta/files',json.dumps({'file':{'display_name':'clip'}}).encode(),{**K,'X-Goog-Upload-Protocol':'resumable','X-Goog-Upload-Command':'start','X-Goog-Upload-Header-Content-Length':str(n),'X-Goog-Upload-Header-Content-Type':'video/mp4','Content-Type':'application/json'}),timeout=30)
    d=json.load(U.urlopen(U.Request(r.headers['X-Goog-Upload-URL'],open(p,'rb').read(),{'X-Goog-Upload-Offset':'0','X-Goog-Upload-Command':'upload, finalize'}),timeout=100))['file']
    while d.get('state')=='PROCESSING': time.sleep(3); d=json.load(U.urlopen(U.Request(f"{B}/v1beta/{d['name']}",headers=K),timeout=30))
    return d['name'],d['uri'],d['state']
def ask(out,uri,pf,models,seg=None):
    part={'file_data':{'file_uri':uri,'mime_type':'video/mp4'}}
    if seg: part['video_metadata']={'start_offset':f'{seg[0]}s','end_offset':f'{seg[1]}s','fps':seg[2]}
    body=json.dumps({'contents':[{'parts':[part,{'text':open(pf).read()}]}],'generationConfig':{'temperature':.2}}).encode()
    for m in models:
        try:
            d=json.load(U.urlopen(U.Request(f'{B}/v1beta/models/{m}:generateContent',body,{**K,'Content-Type':'application/json'}),timeout=230)); t=''.join(p.get('text','') for p in d['candidates'][0]['content']['parts'] if not p.get('thought')); open(out,'w').write(t+'\nMODEL '+m); print('done',out,m,flush=True); return
        except U.HTTPError as e: s=e.read().decode(); print(out,m,e.code,'day' if 'PerDay' in s or 'per day' in s else 'minute' if 'per minute' in s else '',flush=True); time.sleep(5)
        except Exception as e: print(out,m,type(e).__name__,flush=True)
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor as P
    V=['onepick','outsmarted']
    with P(2) as X: F=dict(zip(V,X.map(lambda v:up(v+'.mp4'),V)))
    json.dump(F,open('files.json','w')); print({k:v[2] for k,v in F.items()},flush=True)
    M=['gemini-3-flash-preview','gemini-3.8-flash','gemini-3.7-flash','gemini-3.6-flash','gemini-3.5-flash','gemini-3.5-flash-lite','gemini-3.1-flash-lite']
    with P(2) as X: list(X.map(lambda v:ask(f'crit_{v}.txt',F[v][1],'p_crit.txt',M),V))
