# how many seconds sit on a plain background instead of a real photo or clip
import os,sys; os.environ['VID']=sys.argv[1]
import importlib; Q=importlib.import_module('plan_'+sys.argv[1]); Q.endshots(); import collections; C=collections.Counter(); T=0
for i,q in enumerate(Q.SH):
    b=q.get('bg'); n=type(b).__name__ if not callable(b) or hasattr(b,'__class__') else '?'; C[n]+=q['d']; T+=q['d']
for k,v in C.most_common(): print(f'{k:14s} {v:7.1f}s {100*v/T:5.1f}%')
print(list(Q.SH[5].keys()))
