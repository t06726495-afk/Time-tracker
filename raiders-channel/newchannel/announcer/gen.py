# gen.py SEED voice voice ...: each announcer voice reads the seven title cards
import sys,os,time,torch,torchaudio as ta
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(2); m=ChatterboxTTS.from_pretrained(device='cpu'); print('loaded',flush=True)
L=[(7,'Number seven... Michael Dyer.'),(5,'Number five... Ryan Perraloo.'),(6,'Number six... Tyrone Prothro.'),(4,'Number four... Marcus Lattimore.'),(3,'Number three... Maurice Kluh-rett.'),(2,'Number two... Marcus Dupree.'),(1,'Number one... Ernie Davis.')]
only=[int(c) for c in os.environ.get('ONLY','765')]; L=[(k,t,.35 if k==1 else .5) for k,t in L if k in only]; seeds=[int(c) for c in sys.argv[1].split(',')]
for v in sys.argv[2:]:
    m.prepare_conditionals(f'ref/{v}.wav',exaggeration=.5)
    for seed in seeds:
     for k,t,e in L:
        o=f'out/{v}_{k}_s{seed}.wav'
        if os.path.exists(o): continue
        t0=time.time(); torch.manual_seed(seed); w=m.generate(t,exaggeration=e,cfg_weight=.28,temperature=.7); ta.save(o,w,m.sr); print(o,round(w.shape[-1]/m.sr,2),'s took',round(time.time()-t0),flush=True)
