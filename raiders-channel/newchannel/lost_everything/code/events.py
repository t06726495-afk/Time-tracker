# events.py: runs the shot plan and writes down when every moving graphic happens
import G,json,inspect
EV=[]
def wrap(n,get):
    f=getattr(G,n)
    def g(*a,**k):
        b=inspect.signature(f).bind(*a,**k); b.apply_defaults()
        for e in get(b.arguments): EV.append((n,)+tuple(e))
        return f(*a,**k)
    setattr(G,n,g)
wrap('stamp',lambda a:[(a['t0'],a['t'])]); wrap('count',lambda a:[(a['t0'],a['t0']+a['dur'],a['v1'])]); wrap('typed',lambda a:[(a['t0'],a['t0']+len(a['t'])/a['cps'],a['t'][:20])]); wrap('ring',lambda a:[(a['t0'],'ring')]); wrap('doors',lambda a:[(i[2],i[3],i[0]) for i in a['items']]); wrap('likesub',lambda a:[(a['tl'],'like'),(a['ts'],'sub')]); wrap('calflip',lambda a:[(t,'cal') for t in a['times']]); wrap('sign',lambda a:[(a['t0'],'sign')]); wrap('scoreboard',lambda a:[(a['t0'],a['a'],a['sa'],a['b'],a['sb'],a['off'])]); wrap('ligs',lambda a:[(a['ts'],'snap')]); wrap('knees',lambda a:[(a['tL'],'L'),(a['tR'],'R')]); wrap('slots',lambda a:[(v[1],v[0]) for v in a['vals'] if v[1]]); wrap('bars',lambda a:[(a['t0'],a['t1'])]); wrap('cross',lambda a:[(a['t0'],'x')]); wrap('depth',lambda a:[(a['t1'],'d1'),(a['t2'],'d2')]); wrap('twodeals',lambda a:[(a['t1'],'1'),(a['t2'],'2')]); wrap('bignum',lambda a:[(a['t0'],a['n'])]); wrap('pin',lambda a:[(a['t0'],a['name'])]); wrap('pct',lambda a:[(a['t0'],a['v1'])]); wrap('progress',lambda a:[(a['t0'],a['lab'])]); wrap('Spot',lambda a:[(a['t0'],'spot')]); wrap('yards',lambda a:[(a['t0'],a['n'])])
import plan
EV.sort(key=lambda e:e[1])
if __name__=='__main__':
    for e in EV:
        if e[1]>25: print(e[0],round(e[1],2),e[2:],'|',' '.join(q[0] for q in plan.WD if e[1]-1<q[1]<e[1]+.8))
    print([ (round(x['t'],1),x['tr'],type(x['bg']).__name__) for x in plan.SH if x['tr'] in('whip','zoom','flash')])
