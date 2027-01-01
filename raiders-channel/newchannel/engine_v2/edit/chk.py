# chk.py o|n : load the plan, list shot count, very short and very long shots
import os,sys; v=sys.argv[1]; os.environ['VID']=v; os.environ['PLAN']='plan_'+v
m=__import__('plan_'+v); a,b=m.endshots(); print(len(m.SH),'shots; short',a); print('long',b); print('end',round(m.SH[-1]['t'],1),'TOT',round(m.TOT,1)); print('cards',{k:(round(x,2)) for k,x in m.CT.items()})
