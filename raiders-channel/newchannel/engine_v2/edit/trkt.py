# when is every tracked circle on screen? wraps trk() and follow() and prints shot, start, end
import sys,os,importlib
v=sys.argv[1]; os.environ['VID']=v; sys.argv=['x']; import ph,Gc
L=[]; o1=ph.trk
def w1(c,name,t0,T0,*a,**k): L.append((name,t0,T0,k.get('t1',a[2] if len(a)>2 else 1e9))); return o1(c,name,t0,T0,*a,**k)
ph.trk=w1; P=importlib.import_module('plan_'+v); SH=sorted(P.SH if hasattr(P,'SH') else __import__('Q').SH,key=lambda s:s['t'])
for n,t0,T0,t1 in L:
    i=[k for k,s in enumerate(SH) if s['t']<=t0+.1][-1]; e=min(t1,SH[i+1]['t']); print(n,round(t0,2),round(e,2))
