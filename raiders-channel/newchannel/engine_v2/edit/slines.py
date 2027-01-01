# slines.py o|n : shot index, start, length, plan line -> shotlines_X.txt
import os,sys,re
v=sys.argv[1]; os.environ['VID']=v
import ph
LN=[]; S0=ph.S
def S(t,*a,**k): n=len(ph.SH); S0(t,*a,**k); ph.SH[-1]['ln']=sys._getframe(1).f_lineno
ph.S=S; src=open(f'plan_{v}.py').read(); g={'__name__':f'plan_{v}','__file__':f'plan_{v}.py'}
exec(compile(src,f'plan_{v}.py','exec'),g)
ph.SH.sort(key=lambda x:x['t']); T=ph.TOT; out=[]
for i,x in enumerate(ph.SH):
    d=(ph.SH[i+1]['t'] if i+1<len(ph.SH) else T)-x['t']; out.append(f"{i} {x['t']:.2f} {d:.2f} {x['ln']} {type(x['bg']).__name__} {getattr(x['bg'],'n','')}")
open(f'shotlines_{v}.txt','w').write('\n'.join(out)); print(len(out),'shots')
