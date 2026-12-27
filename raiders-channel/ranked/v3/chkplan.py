import plan as p,os
from photos import P
E=sorted([(round(s['d'],2),i,round(s['t'],1)) for i,s in enumerate(p.SH)]); print(len(p.SH),'shots, total %.1f'%p.END,p.N,'frames; longest',E[-14:],'shortest',E[:8])
use={s['bg'].n for s in p.SH if isinstance(s['bg'],p.Photo)}; print('missing',[n for n in use if not os.path.exists(f'pp/{n}_m.png') and not os.path.exists(f'../v2/pp/{n}_m.png')]); print('unused',[n for n in P if n not in use])
