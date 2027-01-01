# still.py o|n [gap]: stretches where nothing new happens on screen (no cut, no text, no effect) longer than gap seconds
import os,sys,io,contextlib
os.environ['VID']=sys.argv[1]; os.environ['EARLY']='1'; gap=float(sys.argv[2]) if len(sys.argv)>2 else 2.6
with contextlib.redirect_stdout(io.StringIO()): import ev
SH=ev.Q.SH; T=sorted([(x['t'],'cut') for x in SH]+[(e[1],e[0]) for e in ev.EV if e[0] not in('spr','corner','shade')]); import ph
out=[]
for (a,na),(b,nb) in zip(T,T[1:]):
    if b-a<gap: continue
    i=max(k for k,x in enumerate(SH) if x['t']<=a+.01); k=type(SH[i]['bg']).__name__
    if k in('Clip','Field'): continue
    says=' '.join(q[0] for q in ph.WD if a<=q[1]<b); out.append((b-a,a,i,k,getattr(SH[i]['bg'],'n',''),na,says))
tot=sum(o[0] for o in out); print(len(out),'still stretches, %.0f s in all'%tot)
for o in sorted(out,key=lambda o:o[1]): print('%.1fs at %.1f shot %d %s %s after %s | %s'%o)
