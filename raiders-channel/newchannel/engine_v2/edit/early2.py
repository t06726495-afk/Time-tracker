# early2.py v: text, counters and stamps that are already up when their shot starts because the wrong "first" word was picked (timed 0.35 s to 60 s before the shot)
import os,sys; os.environ['VID']=sys.argv[1]; os.environ['EARLY']='1'
import ev
SKIP={'spr','montage','Wall','Grid9','teams','coaches','qbgrid','calflip','board','clk','span','decade','drafts'}
for e,q in ev.AL:
    if q is None or e[0] in SKIP: continue
    d=q['t']-e[1]
    if .35<d<400 and e[1]>0: print(f"{q['t']:.2f}",e[0],[round(x,2) if isinstance(x,float) else x for x in e[1:]])
    if e[0]=='count' and e[2]<=e[1]: print('NEGATIVE',f"{q['t']:.2f}",e)
