# ev.py: loads a plan and writes down when every graphic does something you could hear. EV = [(name, time, info...)]
import os,inspect,importlib
VID=os.environ['VID']; G=importlib.import_module('Go2' if VID=='o' else 'Gn2'); EV=[]; import look as _lk
def wrap(n,get):
    if not hasattr(G,n): return
    f=getattr(G,n); sg=inspect.signature(f)
    def g(*a,**k):
        b=sg.bind(*a,**k); b.apply_defaults()
        for e in get(b.arguments): EV.append((n,)+tuple(e))
        return f(*a,**k)
    setattr(G,n,g)
num=lambda x:isinstance(x,(int,float)) and x<1e8
wrap('slam',lambda a:[] if a['t'] in _lk.DROP else [(a['t0'],a['s'],a['t'])]); wrap('stamp',lambda a:[(a['t0'],a['t'],a['s'])]); wrap('flag',lambda a:[(a['t0'],a['dur'],a['x1'])]); wrap('count',lambda a:[(a['t0'],a['t0']+a['dur'],a['v1'])]); wrap('typed',lambda a:[(a['t0'],a['t0']+len(a['t'])/a['cps'],a['t'][:20])])
wrap('ring',lambda a:[(a['t0'],'ring')]); wrap('pring',lambda a:[(a['t0'],'ring')]); wrap('follow',lambda a:[(a['t0'],'ring')]); wrap('path',lambda a:[(a['t0'],a['dur'])]); wrap('calflip',lambda a:[(t,i) for i,t in enumerate(a['times'])]); wrap('calpg',lambda a:[(a['t0'],0)])
wrap('board',lambda a:[(a['t0'],a['hot'] if a['hot'] else 0)]); wrap('clk',lambda a:[(a['t0'],a['hot'] or 0)]); wrap('vault',lambda a:[(a['tc_'],a['tl'] or 0)]); wrap('swap',lambda a:[(a['ta'],a['tb'])]); wrap('tmo',lambda a:[(a['tl'],)]); wrap('posts',lambda a:[(a['tk'],a['dur'],a['good'])])
wrap('mcard',lambda a:[(a['t0'],a['ts'] or 0)]); wrap('wins',lambda a:[(t,i) for i,t in enumerate(a['ts'])]); wrap('jwall',lambda a:[(a['t0'],a['dur'])]); wrap('drop',lambda a:[(a['tl'],)]); wrap('poof',lambda a:[(a['tp'],)]); wrap('hilite',lambda a:[(t,) for t in a['ts']]); wrap('pins',lambda a:[(t,i) for i,t in enumerate(a['ts'])]); wrap('xmarks',lambda a:[(t,i) for i,t in enumerate(a['ts'])])
wrap('xlist',lambda a:[(t,bool(r[1])) for r,t in zip(a['rows'],a['t0s'])]); wrap('kick2',lambda a:[(a['tk'],a['tf'])]); wrap('span',lambda a:[(a['t0'],a['dur'])]); wrap('figure',lambda a:[(a['td'],)]); wrap('likesub',lambda a:[(a['tl'],'like'),(a['ts'],'sub')]); wrap('whirl',lambda a:[(a['t0'],a['t1'])]); wrap('spr',lambda a:[(a['t0'],abs(a['dx'])+abs(a['dy']))]); wrap('note',lambda a:[(a['t0'],a['t'])])
None; wrap('Grid9',lambda a:[(t,i) for i,t in enumerate(a['tin'])]+[(t,'st') for t in (a['ts'] or [])] if isinstance(a['tin'],(list,tuple)) else []); wrap('montage',lambda a:[(i[1],j) for j,i in enumerate(a['items']) if len(i)>1 and num(i[1])])
wrap('Wall',lambda a:[(t,'in',i) for i,t in enumerate(a['tin'])]+([(a['td'],'dark',0)] if num(a['td']) else [])+([(a['tq'],'q',0)] if num(a['tq']) else [])); wrap('teams',lambda a:[(t,'in') for t in a['tin']]+[(t,'name') for t in (a['tname'] or [])]+[(t,'tro',i) for i,t in enumerate(a['tro'] or [])]); wrap('coaches',lambda a:[(t,'in') for t in a['tin']]+[(t,'drop') for t in a['tdrop'] if num(t)]); wrap('pricetag',lambda a:[(a['t0'],a['t1'] if a['v0']!=a['v1'] else 0,a['td'])]); wrap('token',lambda a:[(k[0],i) for i,k in enumerate(a['K'])]); wrap('stack',lambda a:[(t,i) for i,t in enumerate(a['ts'])]); wrap('checks',lambda a:[(t,i) for i,t in enumerate(a['ts'])]); wrap('standings',lambda a:[(a['t0'],a['tl'] or a['t0']+.3)]); wrap('drafts',lambda a:[(a['t0'],a['dur'])]); wrap('curves',lambda a:[(a['t0'],a['t1'])]); wrap('doorbtn',lambda a:[(a['ta'],0),(a['tb'],1)]); wrap('trophies',lambda a:[(t,i) for i,t in enumerate(a['ts'])]); wrap('sign',lambda a:[(a['t0'],'sign')])
wrap('keys',lambda a:[(t,i) for i,t in enumerate(a['ts'])]); wrap('flipnum',lambda a:([(a['t0'],'in')] if num(a['t0']) and a['t0']>0 else [])+([(a['tf'],'flip')] if num(a['tf']) else [])); wrap('trapcards',lambda a:[(t,'in',i) for i,t in enumerate(a['tin'])]+([(a['tfix'],'fix',0)] if num(a['tfix']) else [])+([(a['tred'],'red',0)] if num(a['tred']) else []))
wrap('plane',lambda a:[(a['t0'],a['dur'])]); wrap('forsale',lambda a:[(a['t0'],0)]); wrap('plates',lambda a:[(a['t0'],0)] if a['t0']>0 else []); wrap('meter',lambda a:[(a['t0'],a['dur'])]); wrap('mover',lambda a:[(k[0],i) for i,k in enumerate(a['K'])]); wrap('confetti',lambda a:[(a['t0'],0)]); wrap('qbgrid',lambda a:[(t,'in',i) for i,t in enumerate(a['tin']) if t>0]+([(a['tdark'],'dark',0)] if num(a['tdark']) and a['tdark']>0 else [])+[(t,'hi',i) for i,t in enumerate(sorted(a['thi'].values())) if t>0]+([(a['tlast'],'last',0)] if num(a['tlast']) else []))
wrap('silo',lambda a:[(a['t0'],'in')]+([(a['td'],'drop')] if num(a['td']) else [])); wrap('comment',lambda a:[(a['t0'],'box'),(a['ty'],'type')]); wrap('mystery',lambda a:([(a['t0'],'in')] if a['t0']>0 else [])+([(a['tf'],'turn')] if num(a['tf']) else [])+([(a['peek'][0],'peek')] if a['peek'] else []))
if os.environ.get('EARLY'):   # only for early2.py: plain text too
    for n_ in ('tc','words','label','low','note','tag','pop'):
        if hasattr(G,n_):
            ks=list(inspect.signature(getattr(G,n_)).parameters); tk=[k for k in ks if k in('t0','tl','t1','tn','t_','tm','tb')]; wrap(n_,lambda a,ks=ks,n_=n_:[(v,k,str([x for x in a.values() if isinstance(x,str)][:2])) for k,v in a.items() if k.startswith('t') and k!='t1' and num(v) and v>1])
wrap('hlp',lambda a:[(a['thl'],)]+([(x,'pen',i) for i,x in enumerate(a['at']) if num(x)] if a.get('at') else [])); wrap('hlpc',lambda a:[(a['thl'],)]+[(x,'pen',i) for i,x in enumerate(a['at'] or []) if num(x)]); wrap('decade',lambda a:[(a['t0'],a['dur'])])
import ph
_S=ph.S; _n=[0]; OWN=[]   # every event remembers the shot it was made for, so things outside their shot stay silent
def S2(t,*a,**k):
    _S(t,*a,**k); q=ph.SH[-1]; OWN.extend([q]*(len(EV)-_n[0])); _n[0]=len(EV)
ph.S=S2
Q=importlib.import_module('plan_'+VID); Q.endshots(); OWN+=[None]*(len(EV)-len(OWN)); AL=list(zip(EV,OWN)); EV[:]=sorted([e for e,q in AL if q is not None and q['t']-.30<=e[1]<=q['t']+q['d']+.05],key=lambda e:e[1]); LOST=sorted([(e,q['t'] if q else None,q['t']+q['d'] if q else None) for e,q in AL if q is None or e[1]>q['t']+q['d']+.05],key=lambda e:e[0][1])
if __name__=='__main__':
    print('NOT SEEN (timed after their shot):'); [print('  ',*[round(x,2) if isinstance(x,float) else x for x in e],'shot',round(a or 0,2),round(b or 0,2)) for e,a,b in LOST]
    import collections; print(collections.Counter(e[0] for e in EV)); H=sorted({round(t,2) for x in Q.SH for t in []}); [print(e[0],round(e[1],2),*[round(x,2) if isinstance(x,float) else x for x in e[2:]]) for e in EV if e[1]<50]
