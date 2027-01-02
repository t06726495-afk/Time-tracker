# compare.py: several clips in one question, to check a claim Gemini made. Edit the list at the bottom
import os,sys,json,urllib.request,time
def ask(out,models,vids,prompt):
    parts=[]
    for v,a,b in vids: parts+= [{'text':f'Clip {len(parts)//2+1}:'},{'file_data':{'file_uri':f'https://www.youtube.com/watch?v={v}'},'video_metadata':{'start_offset':f'{a}s','end_offset':f'{b}s'}}]
    body=json.dumps({'contents':[{'parts':parts+[{'text':prompt}]}],'generationConfig':{'temperature':0.1}}).encode()
    for m in models:
        try:
            r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',data=body,headers={'Content-Type':'application/json','x-goog-api-key':os.environ['GEMINI_API_KEY']})
            j=json.load(urllib.request.urlopen(r,timeout=100)); t=''.join(p.get('text','') for p in j['candidates'][0]['content']['parts']); open(out,'w').write(m+'\n'+t); print(out,'ok',m); return
        except urllib.error.HTTPError as e: print(out,m,e.code,e.read().decode()[:0]); time.sleep(3)
        except Exception as e: print(out,m,type(e).__name__)
V='Listen only to the NARRATOR in each clip. Clip 3 shows the host talking on camera. 1) Is the narrator of clip 1 the same person as clip 3? Is the narrator of clip 2 the same person as clip 3? Say same, different or not sure, with a percent confidence and what you hear (pitch, accent, breaths, mic sound). 2) For clips 1 and 2 separately: human or computer voice? List evidence on BOTH sides and a percent confidence. Do not guess to please me; not sure is a fine answer.'
C='List every moment in this clip where the narrator STOPS and you can clearly hear someone else talking or the original game or broadcast sound. One line each: start - end, who or what, the first words heard. Do not count footage that only plays under the narrator. End with the total.'
M=['gemini-3-flash-preview','gemini-2.5-flash','gemini-3.5-flash-lite','gemini-3.1-flash-lite']
import threading
T=[threading.Thread(target=ask,args=a) for a in [('v_voice.txt',M,[('_Fv2oJZKQkM',40,130),('_FwJBVNyTIw',60,150),('nZZnsxceHzA',663,702)],V),('v_voice2.txt',M[1:]+M[:1],[('KaBeeRp1T-E',80,170),('5VXaCnf8qVI',60,120),('nZZnsxceHzA',663,702)],V),('v_cold.txt',M,[('vWnjVfOuDk4',0,360)],C)]]
[t.start() for t in T]; [t.join() for t in T]
