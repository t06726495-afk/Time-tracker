# rec.py KEY [KEY..]: record lines with Liam (eleven_v3) and keep per-letter times
import sys,json,base64,subprocess
L=json.load(open('script.json'))
for a in sys.argv[1:]:
    k,_,tag=a.partition(':'); out=f'vo/{k}{"_"+tag if tag else ""}'
    body={"text":L[k],"model_id":"eleven_v3","voice_settings":{"stability":0.5,"similarity_boost":0.75}}
    r=subprocess.run(['curl','-sS','-m','100','-D',out+'.h','-X','POST','https://api.elevenlabs.io/v1/text-to-speech/TX3LPaxmHKxFdv7VOQHJ/with-timestamps?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps(body)],capture_output=True,text=True)
    d=json.loads(r.stdout)
    if 'audio_base64' not in d: print(k,'ERR',str(d)[:300]); continue
    open(out+'.mp3','wb').write(base64.b64decode(d['audio_base64'])); al=d['alignment']; json.dump(al,open(out+'.json','w'))
    ws=[];cur='';s=e=0
    for c,x,y in zip(al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds']):
        if c.isspace():
            if cur: ws.append((cur,s,e))
            cur=''
        else:
            if not cur: s=x
            cur+=c; e=y
    if cur: ws.append((cur,s,e))
    json.dump(ws,open(out+'.w.json','w')); cost=[l for l in open(out+'.h') if l.lower().startswith('character-cost')]
    print(k,'%.2fs'%ws[-1][2],len(ws),'words wpm %.0f'%(len(ws)/(ws[-1][2]-ws[0][1])*60),cost[0].strip() if cost else '')
