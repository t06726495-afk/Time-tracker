# rec.py KEY[:tag] ..: record one script chunk with Liam (eleven_v3), keep per-letter times
import sys,json,base64,subprocess
C=dict(json.load(open('chunks.json')))
for a in sys.argv[1:]:
    k,_,tag=a.partition(':'); out=f'vo/{k}{"_"+tag if tag else ""}'
    body={"text":'\n\n'.join(C[k]),"model_id":"eleven_v3","voice_settings":{"stability":0.5,"similarity_boost":0.75}}
    r=subprocess.run(['curl','-sS','-m','110','-D',out+'.h','-X','POST','https://api.elevenlabs.io/v1/text-to-speech/TX3LPaxmHKxFdv7VOQHJ/with-timestamps?output_format=mp3_44100_128','-H','content-type: application/json','-H','xi-api-key: placeholder','-d',json.dumps(body)],capture_output=True,text=True)
    try: d=json.loads(r.stdout)
    except ValueError: print(k,'BAD',r.stdout[:200],r.stderr[:200]); continue
    if 'audio_base64' not in d: print(k,'ERR',str(d)[:300]); continue
    open(out+'.mp3','wb').write(base64.b64decode(d['audio_base64'])); al=d['alignment']; ws=[];cur='';s=e=0
    for c,x,y in zip(al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds']):
        if c.isspace():
            if cur: ws.append((cur,s,e))
            cur=''
        else:
            if not cur: s=x
            cur+=c; e=y
    if cur: ws.append((cur,s,e))
    json.dump(ws,open(out+'.w.json','w')); cost=[l for l in open(out+'.h') if 'cost' in l.lower() or 'credit' in l.lower()]
    print(k,'%.2fs'%ws[-1][2],len(ws),'words wpm %.0f'%(len(ws)/(ws[-1][2]-ws[0][1])*60),*[c.strip() for c in cost],flush=True)
