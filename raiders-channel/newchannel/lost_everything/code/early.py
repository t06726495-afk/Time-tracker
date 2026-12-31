# early.py: finds on-screen text timed by a word spoken outside its own shot
import re,plan
src=open('plan.py').read(); SH=plan.SH; W=plan.w
out=[]
for ln,l in enumerate(src.split('\n'),1):
    m=re.match(r"\s*t=(.+?); ?S\(t,",l)
    if not m: continue
    try: t0=eval(m.group(1),vars(plan))
    except Exception as e: continue
    nx=[x['t'] for x in SH if x['t']>t0+.02]; t1=min(nx) if nx else plan.TOT
    for q in re.findall(r"w\('[^)]*\)(?:[-+]\.?\d+\.?\d*)?",l[m.end():]):
        try: v=eval(q,vars(plan))
        except Exception as e: out.append((ln,q,str(e))); continue
        if v<t0-.35 or v>t1+.6: out.append((ln,q,round(v,1),'shot',round(t0,1),round(t1,1)))
print(len(out)); [print(o) for o in out]
