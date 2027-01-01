# diffpc.py v old_plan new_plan : which 21-second pieces have to be rendered again (compares every shot's start, length and plan line)
import sys,os,importlib,traceback
v,A,B=sys.argv[1:4]; os.environ['VID']=v; sys.path.insert(0,'.')
import ph
def load(m):
    ph.SH.clear(); src=open(m+'.py').read().split('\n'); tags=[]; S0=ph.S
    def S2(t,*a,**k):
        f=sys._getframe(1)
        while f and not f.f_code.co_filename.endswith(m+'.py'): f=f.f_back
        S0(t,*a,**k); tags.append(src[f.f_lineno-1] if f else '')
    ph.S=S2; 
    try: p=importlib.import_module(m); p.endshots()
    finally: ph.S=S0
    sh=[(round(x['t'],3),round(x['d'],3)) for x in p.SH]; return list(zip(sh,tags)) if len(sh)==len(tags) else [(s,'?') for s in sh]
a=load(A); b=load(B); sa=set(a); ch=[x for x in b if x not in sa]; gone=[x for x in a if x not in set(b)]
P=set()
for (t,d),_ in ch+gone:
    for k in range(int(max(0,t-.6)//21),int((t+d+.6)//21)+1): P.add(k)
print(len(a),len(b),'changed shots',len(ch),[round(x[0][0],1) for x in ch]); print('pieces',' '.join('%d'%k for k in sorted(P)))
