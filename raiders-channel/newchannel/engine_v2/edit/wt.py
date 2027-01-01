import json,sys
W=json.load(open(f'words_{sys.argv[1]}.json')); last=None; out=[]
for i,q in enumerate(W):
    k=q[3]+str(q[4])
    if k!=last: out.append(f'\n{k}: '); last=k; new=True
    else: new=W[i-1][0][-1] in '.?!' 
    if new: out.append(f'<{q[1]:.1f}>')
    out.append(q[0]+' ')
print(''.join(out))
