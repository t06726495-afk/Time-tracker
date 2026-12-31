import torch, torchaudio as ta, sys
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(2); m=ChatterboxTTS.from_pretrained(device='cpu'); s=int(sys.argv[1])
L=[("1","You guys said Ashton Gentee was a bust. Look at him now.",.5),("2","Last four games? One oh eight. Eighty three. One twenty five. One fifty seven.",.45),("3","He's seventh in the whole NFL in total yards. And he just broke a forty three year old Marcus Allen record.",.5),("4","So who's still calling him a bust? If you never doubted him, like and follow.",.5)]
for k,t,e in L: torch.manual_seed(s); w=m.generate(t,exaggeration=e,cfg_weight=.42); ta.save(f'jv/{k}_s{s}.wav',w,m.sr); print(k,s,round(w.shape[-1]/m.sr,2),flush=True)
