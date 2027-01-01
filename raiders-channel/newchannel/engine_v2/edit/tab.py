# tab.py v t0 t1 : every shot with its background and the words spoken over it
import sys,os,importlib,json
v=sys.argv[1]; a,b=float(sys.argv[2]),float(sys.argv[3]); os.environ['VID']=v; sys.argv=['x']; P=importlib.import_module('plan_'+v); import mov_k as K
W=json.load(open(f'words_{v}.json')); SH=sorted(P.SH,key=lambda s:s['t'])
for i,s in enumerate(SH):
    t=s['t']; e=SH[i+1]['t'] if i+1<len(SH) else t+16
    if e<a or t>b: continue
    w=' '.join(x[0] for x in W if t-.15<=x[1]<e-.15); print(f"{i:3d} {t:6.1f} {e-t:4.1f} {K.name(s['bg']):34s} {w[:110]}")
