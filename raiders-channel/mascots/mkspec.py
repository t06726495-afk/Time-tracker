import json
P = json.load(open('plan.json')); T = json.load(open('th.json')); L = []; HK = json.load(open('hook.json')); D = P['shift']; sh = lambda q: [(a - D, b - D) for a, b in q]
for l in P['lines']:
    b = l['b'] or 99; sp = HK['tempo'] if l is P['lines'][0] or l is P['lines'][1] else 1; tm = [dict(w=w['w'], s=max(0, w['s'] - l['a']) / sp + l['t'], e=(w['e'] - l['a']) / sp + l['t']) for w in T[l['f']] if w['s'] >= l['a'] - .12 and w['s'] < b - .02]
    L.append(dict(words=l['cap'].replace('|', ' ').split(), timing=tm)); print(' '.join(w['w'] for w in tm))
json.dump(dict(wav='host_voice.wav', out='host_track.json', seed=7, blink0=3.3, lines=L,
  hits=['59','raiders','bowl','laugh','nobody','24','winning','super','core','one','best','9','110','stop','power','threedown','mccaffrey','rookie','two','56yard','house','jermod','fourthround','firstrounder','nix','follow','true','both','problem','wrong'],
  arm=[(HK['bowl'] - .05, HK['laugh'] - .1), (HK['list'], HK['cut'] - .25)] + sh([(8.4,9.5),(16.85,17.8),(28.2,29.5),(32.95,33.9),(38.3,39.3),(42.75,43.85)]), look=sh([(12.5,14.15),(22.5,26.35),(29.75,30.4)]), frown=[(HK['laugh'] - .05, HK['list'] - .05)] + sh([(15.4,16.7)])), open('host_spec.json', 'w'))
