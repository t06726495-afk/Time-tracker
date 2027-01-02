# watch.py OUT MODEL VIDEO_ID PROMPTFILE [start end fps]: asks Gemini about a PUBLIC YouTube video. Needs GEMINI_API_KEY in the environment. 503 = busy, try again or use a lighter model
import sys,os,json,urllib.request,urllib.error
out,model,vid,pf=sys.argv[1:5]; part={'file_data':{'file_uri':f'https://www.youtube.com/watch?v={vid}'}}
if len(sys.argv)>5: a,b,f=sys.argv[5:8]; part['video_metadata']={'start_offset':a+'s','end_offset':b+'s','fps':float(f)}
body={'contents':[{'parts':[part,{'text':open(pf).read()}]}],'generationConfig':{'temperature':.2}}
r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',json.dumps(body).encode(),{'Content-Type':'application/json','x-goog-api-key':os.environ['GEMINI_API_KEY']})
try: d=json.load(urllib.request.urlopen(r,timeout=170))
except urllib.error.HTTPError as e: print(out,e.code,e.read().decode()[:700]); sys.exit(1)
t=''.join(p.get('text','') for p in d['candidates'][0]['content']['parts'] if not p.get('thought')); open(out,'w').write(t); print(out,d['candidates'][0].get('finishReason'),json.dumps(d.get('usageMetadata'))[:400])
