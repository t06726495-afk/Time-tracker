"""Lip-sync + acting track. usage: lips.py spec.json   (spec: wav, words[], timing[], cues) -> writes frames json @30fps"""
import json, sys, re, difflib, subprocess, numpy as np
from misaki import en
FPS = 30
spec = json.load(open(sys.argv[1])); g2p = en.G2P(trf=False, british=False, fallback=None)
LEX = {'ashton': 'æʃtən', 'jeanty': 'dʒɛnti', 'jermod': 'dʒɜɹmɑd', 'mccoy': 'məkOY', 'nix': 'nɪks', 'mendoza': 'mɛndOzə', 'bowers': 'bWəɹz', 'crosby': 'kɹɔzbi', 'fernando': 'fəɹnændO', 'mccaffrey': 'məkæfɹi', 'afc': 'AɛfsI', '9': 'nIn', '10': 'tɛn', '24': 'twɛntifɔɹ', '110': 'əhʌndɹədəntɛn', '5-9': 'fIvəndnIn', '56-yard': 'fɪftisɪksjɑɹd'}
def phon(w):
    k = re.sub(r"[^a-z0-9'-]", '', w.lower())
    if k in LEX: return LEX[k]
    return ''.join(t.phonemes or '' for t in g2p(w)[1])
# viseme: (w, h, teeth, tongue, bottom teeth)
V = dict(rest=(108,0,1,0,0), M=(92,0,1,0,0), A=(118,72,1,0,0), AE=(134,58,1,.1,0), E=(136,42,1,.2,0), I=(140,28,1,.3,1), O=(80,62,.5,0,0), U=(58,34,.2,0,0),
         F=(106,14,2.4,0,0), L=(112,40,1,1,0), S=(124,20,1.7,0,1), R=(84,32,.6,.2,0), TH=(112,26,1,.9,0), K=(112,34,1,.1,0), SH=(74,30,1.5,0,1))
MAP = {**dict.fromkeys('mbp','M'), **dict.fromkeys('fv','F'), **dict.fromkeys('ɑaɐʌIW','A'), 'æ':'AE', **dict.fromkeys('ɛeAə','E'), **dict.fromkeys('iɪᵻj','I'),
       **dict.fromkeys('ɔoOQY','O'), **dict.fromkeys('uʊw','U'), 'l':'L', **dict.fromkeys('szn','S'), **dict.fromkeys('td','S'), **dict.fromkeys('ɹɜɾ','R'),
       **dict.fromkeys('θð','TH'), **dict.fromkeys('kɡghŋ','K'), **dict.fromkeys('ʃʒʧʤ','SH')}
DUR = dict(M=.8, F=.9, A=1.7, AE=1.6, E=1.4, I=1.2, O=1.7, U=1.2, L=.8, S=.8, R=.9, TH=.8, K=.7, SH=1.0)
# audio envelope
a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',spec['wav'],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout, np.float32)
dur = len(a) / 16000; n = int(np.ceil(dur * FPS)) + 1
env = np.array([np.sqrt(np.mean(a[max(0,int((i/FPS-.02)*16000)):int((i/FPS+.03)*16000)+1]**2)) if i/FPS < dur else 0 for i in range(n)]); env = env / (np.percentile(env, 92) + 1e-6)
# word times: character-level alignment of the real script to whisper's words, one spoken line at a time
def align(script, timing):
    hy = ''; ht = []
    for w in timing:
        c = re.sub(r'[^a-z0-9]', '', w['w'].lower())
        for k in range(len(c)): ht.append((w['s'] + (w['e']-w['s'])*k/len(c), w['s'] + (w['e']-w['s'])*(k+1)/len(c)))
        hy += c
    ref = ''; own = []
    for i, w in enumerate(script):
        c = re.sub(r'[^a-z0-9]', '', w.lower()); ref += c; own += [i] * len(c)
    xs, ys = [0], [timing[0]['s']]
    for b in difflib.SequenceMatcher(None, ref, hy, autojunk=False).get_matching_blocks():
        for k in range(b.size): xs += [b.a + k + .01, b.a + k + .99]; ys += [ht[b.b+k][0], ht[b.b+k][1]]
    xs.append(len(ref)); ys.append(timing[-1]['e']); o = []
    for i, w in enumerate(script):
        idx = [k for k, q in enumerate(own) if q == i]; o.append(dict(w=w, s=float(np.interp(idx[0] + .01, xs, ys)), e=float(np.interp(idx[-1] + .99, xs, ys))))
    return o
words = [w for l in spec.get('lines') or [spec] for w in align(l['words'], l['timing'])]
# visemes per ms
T = np.arange(0, n / FPS, .005); tgt = np.tile(np.array(V['rest'], float), (len(T), 1))
for w in words:
    v = [MAP[c] for c in phon(w['w']) if c in MAP] or ['E']; d = np.array([DUR[x] for x in v]); t = w['s'] + (w['e'] - w['s']) * np.concatenate([[0], np.cumsum(d) / d.sum()])
    for x, t0, t1 in zip(v, t, t[1:]): tgt[(T >= t0 - .03) & (T < t1 - .03)] = V[x]
k = np.exp(-.5 * (np.arange(-14, 15) * .005 / .022) ** 2); k /= k.sum()
sm = np.stack([np.convolve(np.pad(tgt[:, c], 14, 'edge'), k, 'valid') for c in range(5)], 1)
fr = np.stack([np.interp(np.arange(n) / FPS, T, sm[:, c]) for c in range(5)], 1)
loud = np.clip(.55 + .55 * env, .0, 1.18); loud[env < .06] = 0
# acting
rng = np.random.default_rng(spec.get('seed', 3)); t = np.arange(n) / FPS
def smooth(x, s): kk = np.exp(-.5 * (np.arange(-int(4*s*FPS)-1, int(4*s*FPS)+2) / (s * FPS)) ** 2); kk /= kk.sum(); p = len(kk)//2; return np.convolve(np.pad(x, p, 'edge'), kk, 'valid')
def spring(target, f=3.2, z=.55):       # snappy with a little overshoot
    y = v = 0.0; o = []
    for x in target:
        for _ in range(8): acc = (2*np.pi*f)**2 * (x - y) - 2*z*2*np.pi*f*v; v += acc/(FPS*8); y += v/(FPS*8)
        o.append(y)
    return np.array(o)
hitw = {h.lower() for h in spec.get('hits', [])}; hit = np.zeros(n)
for w in words:
    if re.sub(r'[^a-z0-9]', '', w['w'].lower()) in hitw: hit[(t >= w['s'] - .05) & (t < w['s'] + .22)] = 1
arm = np.zeros(n)
for a0, a1 in spec.get('arm', []): arm[(t >= a0) & (t < a1)] = 1
look = np.zeros(n); frown = np.zeros(n)
for a0, a1 in spec.get('look', []): look[(t >= a0) & (t < a1)] = 1      # watching the play, big smile
for a0, a1 in spec.get('frown', []): frown[(t >= a0) & (t < a1)] = 1
look = spring(look, 2.6, .8); frown = spring(frown, 3, .7)
arm = spring(arm, 2.4, .62); hs = spring(hit, 4, .5); e2 = smooth(env, .06)
blink = np.zeros(n); tb = max(rng.uniform(.5, 1.2), spec.get('blink0', 0))
while tb < n / FPS:
    blink = np.maximum(blink, np.clip(1.25 - np.abs(t - tb) / .062, 0, 1)); tb += rng.uniform(1.6, 3.4)
for a0, a1 in spec.get('noblink', []): blink[(t >= a0) & (t < a1)] = 0
out = []
for i in range(n):
    out.append(dict(w=round(fr[i,0],1), h=round(float(fr[i,1]*loud[i]),1), teeth=round(fr[i,2],2), tongue=round(fr[i,3],2), bot=int(fr[i,4] > .5), smile=round(float(.6 + .55*look[i] - .5*frown[i]),2),
        blink=round(float(blink[i]),2), brow=round(float(.15 + .85*np.clip(hs[i],-.2,1.2)*(1-frown[i]) + .55*look[i] - .95*frown[i]),3), tilt=round(float(2.2*np.sin(t[i]*2.1+.6) + 1.2*np.sin(t[i]*3.7) - 4.5*arm[i] + 2.5*hs[i]),2),
        dx=round(float(6*np.sin(t[i]*1.7)),1), dy=round(float(-7*e2[i] - 16*hs[i] + 5),1), sq=round(float(.012*e2[i] + .030*hs[i] - .008),4),
        breath=round(float(np.sin(t[i]*2.6)),2), lx=round(float(.55*np.clip(arm[i],0,1) + .45*look[i] + .10*np.sin(t[i]*.9)),2), ly=round(float(np.clip(-.55*arm[i] - .85*look[i],-1,1)),2),
        arm=round(float(np.clip(arm[i],0,1.12)),3), wig=round(float(np.sin(t[i]*9)*np.clip(arm[i],0,1)),2)))
json.dump(dict(fps=FPS, dur=dur, words=words, frames=out), open(spec['out'], 'w')); print(spec['out'], n, [(w['w'], round(w['s'],2)) for w in words])
