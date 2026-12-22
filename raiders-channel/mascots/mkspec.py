import json
P = json.load(open('plan.json')); T = json.load(open('th.json')); L = []
for l in P['lines']:
    b = l['b'] or 99; tm = [dict(w=w['w'], s=max(0, w['s'] - l['a']) + l['t'], e=w['e'] - l['a'] + l['t']) for w in T[l['f']] if w['s'] >= l['a'] - .12 and w['s'] < b - .02]
    L.append(dict(words=l['cap'].replace('|', ' ').split(), timing=tm)); print(' '.join(w['w'] for w in tm))
json.dump(dict(wav='host_voice.wav', out='host_track.json', seed=7, lines=L,
  hits=['mark','winning','super','core','one','best','9','110','stop','power','threedown','mccaffrey','rookie','two','56yard','house','jermod','fourthround','firstrounder','nix','follow','true','both','problem','wrong'],
  arm=[(.12,1.2),(5.3,6.95),(8.4,9.5),(16.85,17.8),(28.2,29.5),(32.95,33.9),(38.3,39.3),(42.75,43.85)], look=[(12.5,14.15),(22.5,26.35),(29.75,30.4)], frown=[(15.4,16.7)]), open('host_spec.json', 'w'))
