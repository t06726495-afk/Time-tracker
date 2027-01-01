# mov.py v : share of moving footage / photos / graphics, and the longest runs without any real footage
import sys,os,importlib
v=sys.argv[1]; os.environ['VID']=v; sys.argv=['x']; P=importlib.import_module('plan_'+v); SH=P.SH if hasattr(P,'SH') else __import__('Q').SH
SH=sorted(SH,key=lambda s:s['t']); [s.__setitem__('d',(SH[i+1]['t'] if i+1<len(SH) else s['t']+16)-s['t']) for i,s in enumerate(SH)]
import collections; C=collections.Counter(); R=[]
def kind(b):
    n=type(b).__name__
    if n in('M_',):
        it=b.__call__.__closure__; its=[c.cell_contents for c in (type(b).__call__.__closure__ or []) if isinstance(c.cell_contents,list)]; ks={kind(x[0]) for x in its[0]} if its else {'?'}; return 'clip' if 'clip' in ks else 'photo'
    if n in('H_',): its=[c.cell_contents for c in (type(b).__call__.__closure__ or [])]; ks={kind(x) for x in its if callable(x) and not isinstance(x,type)}; return 'clip' if 'clip' in ks else 'photo'
    if n=='BkC': return 'dimclip'
    if n=='Bk': return 'dimphoto'
    if n in('Cl','Cm') or 'lip' in n: return 'clip'
    if n in('Ph','Pan','Photo'): return 'photo'
    return n
for s in SH:
    k='card' if getattr(s['bg'],'card',False) else kind(s['bg']); C[k]+=s['d']; R.append((s['t'],s['d'],k))
T=sum(C.values()); print(v,{k:f'{x:.0f}s {x/T*100:.0f}%' for k,x in C.most_common()})
run=[]; st=None
for t,d,k in R:
    if k in('clip','dimclip'):
        if st is not None: run.append((t-st,st,t)); st=None
    elif st is None: st=t
if st is not None: run.append((R[-1][0]+R[-1][1]-st,st,R[-1][0]+R[-1][1]))
run.sort(reverse=True); print('longest runs with no footage:',[f'{L:.0f}s {a:.0f}-{b:.0f}' for L,a,b in run[:10]])
