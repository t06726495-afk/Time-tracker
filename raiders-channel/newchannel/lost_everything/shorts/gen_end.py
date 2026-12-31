# gen_end.py: voice B reads the closing line of each Short
import sys,os,torch,torchaudio as ta
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(1); m=ChatterboxTTS.from_pretrained(device='cpu'); m.prepare_conditionals('ref/p345.wav',exaggeration=.5)
L={7:"And he's only number seven. The full countdown is on the channel.",6:"And that's only number six. The full countdown is on the channel.",3:"And he's only number three. The full countdown is on the channel."}
for sd in [int(c) for c in sys.argv[2].split(',')]:
    for k in [int(c) for c in sys.argv[1]]:
        o=f'out/end_{k}_s{sd}.wav'
        if os.path.exists(o): continue
        torch.manual_seed(sd); w=m.generate(L[k],exaggeration=.5,cfg_weight=.3,temperature=.7); ta.save(o,w,m.sr); print(o,round(w.shape[-1]/m.sr,2),flush=True)
