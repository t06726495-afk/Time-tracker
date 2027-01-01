# late.py plan_x: functions and lambdas in the plan that read a name which changes later
import ast,sys,collections
src=open(sys.argv[1]+'.py').read(); T=ast.parse(src); cnt=collections.Counter()
for n in ast.walk(T):
    pass
def assigned(body):
    for s in body:
        for n in ast.walk(s):
            if isinstance(n,(ast.FunctionDef,ast.Lambda)) : continue
            if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store): yield n.id
# only module level stores (skip inside functions/lambdas/comprehensions)
class V(ast.NodeVisitor):
    def __init__(s): s.c=collections.Counter()
    def visit_FunctionDef(s,n): s.c[n.name]+=1
    def visit_Lambda(s,n): pass
    def visit_ListComp(s,n): pass
    def visit_GeneratorExp(s,n): pass
    def visit_DictComp(s,n): pass
    def visit_Name(s,n):
        if isinstance(n.ctx,ast.Store): s.c[n.id]+=1
v=V(); v.visit(T); multi={k for k,c in v.c.items() if c>1}
for n in ast.walk(T):
    if isinstance(n,(ast.Lambda,ast.FunctionDef)):
        a=n.args; own={x.arg for x in a.args+a.kwonlyargs+a.posonlyargs}|({a.vararg.arg} if a.vararg else set())
        body=n.body if isinstance(n.body,list) else [n.body]; loc={m.id for b in body for m in ast.walk(b) if isinstance(m,ast.Name) and isinstance(m.ctx,ast.Store)}; inner={x.arg for b in body for m in ast.walk(b) if isinstance(m,(ast.Lambda,ast.FunctionDef)) for x in m.args.args}
        use={m.id for b in body for m in ast.walk(b) if isinstance(m,ast.Name) and isinstance(m.ctx,ast.Load)}; bad=(use&multi)-own-loc-inner
        if bad: print(n.lineno,getattr(n,'name','lambda'),sorted(bad))
