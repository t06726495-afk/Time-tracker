import json,sys
W=json.load(open(f'words_{sys.argv[1]}.json'))
for p in sys.argv[2:]: print(p,' '.join(f'{q[0]}@{q[1]:.1f}' for q in W if q[3]+str(q[4])==p))
