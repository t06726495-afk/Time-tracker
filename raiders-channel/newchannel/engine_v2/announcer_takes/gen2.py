# gen2.py: Voice B reads the title cards for both videos (lead-in first, it gets cut off)
import os,time,torch,torchaudio as ta,sys
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(3); m=ChatterboxTTS.from_pretrained(device='cpu'); m.prepare_conditionals('voice_b_ref.wav',exaggeration=.5)
L=dict(oa='The Fake Slide.',ob='The Kickoff Nobody Wanted.',oc='The Hidden Ball.',od="The Team That Wasn't There.",oe='The Accident.',of='The Signing Day.',og='The Fumble on Purpose.',oh='The Fake Injury.',oi='Twelve Men.',
 na='Why everybody wants it.',nb="Trap one... You're still the worst team.",nc='Trap two... Your coach is gone.',nd='Trap three... The money.',ne='Trap four... The price.',nf='Trap five... He can say no.',ng='The one who got out.',nh='So... what do you do with it?')
for s in [int(c) for c in sys.argv[1].split(',')]:
    for k,t in L.items():
        if len(sys.argv)>2 and k not in sys.argv[2:]: continue
        o=f'out/{k}_s{s}.wav'
        if os.path.exists(o): continue
        t0=time.time(); torch.manual_seed(s); w=m.generate('Number seven... '+t,exaggeration=.5,cfg_weight=.28,temperature=.7); ta.save(o,w,m.sr); print(o,round(w.shape[-1]/m.sr,2),'took',round(time.time()-t0),flush=True)
print('ANNDONE')
