import torch, torchaudio as ta, sys, json, os
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(2); m=ChatterboxTTS.from_pretrained(device='cpu'); print('loaded',flush=True); s=int(sys.argv[1])
for k,t,e in [x for x in json.load(open('lines.json')) if x[0] in sys.argv[2].split(',')]:
    f=f'vo/{k}_s{s}.wav'
    if os.path.exists(f): continue
    torch.manual_seed(s); w=m.generate(t,exaggeration=e,cfg_weight=.42); ta.save(f,w,m.sr); print(k,s,round(w.shape[-1]/m.sr,2),flush=True)
print('DONE',flush=True)
