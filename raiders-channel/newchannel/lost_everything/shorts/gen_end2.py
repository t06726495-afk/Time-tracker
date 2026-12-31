# gen_end2.py: voice B reads the closing lines. y7 = YouTube, i6/i3/i7 = Instagram
import sys,os,torch,torchaudio as ta
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(3); m=ChatterboxTTS.from_pretrained(device='cpu'); m.prepare_conditionals('ref/p345.wav',exaggeration=.5)
I=" The full countdown is on YouTube. Link in bio."
L=dict(y7="And that's only number seven. The full countdown is on the channel.",i6="And that's only number six."+I,i3="And he's only number three."+I,i7="And that's only number seven."+I)
for sd in (21,34,55):
    for k in L:
        o=f'out/end_{k}_s{sd}.wav'
        if os.path.exists(o): continue
        torch.manual_seed(sd); w=m.generate(L[k],exaggeration=.5,cfg_weight=.3,temperature=.7); ta.save(o,w,m.sr); print(o,round(w.shape[-1]/m.sr,2),flush=True)
print('GEN2DONE',flush=True)
