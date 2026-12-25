"""usage: nixplan.py takeM1 takeM2 takeR2 takeR3 takeR4 takeM3 takeEnd (file names without .wav) -> nixplan.json, nix_spec.json, nix_voice.wav, nix_mix.wav (needs tm.json from timing.py)"""
import json, subprocess, sys, os
SRC = os.environ['SRC']; T = json.load(open('tm.json')); f = [f'../cb/lines6/{k}.wav' for k in sys.argv[1:8]]; TR = .07
at = lambda i, pre: next(w for w in T[f[i]] if w['w'].lower().strip('.,?!').startswith(pre)); ends = [T[x][-1]['e'] - TR for x in f]
C0, FSRC = 4.0, 17.35                                        # clip start, freeze (all in source time)
t1 = .10; cut = round(t1 + ends[0] + .10, 3); t2 = cut + .05; fz = round(cut + FSRC - C0, 3); t4 = round(fz + .02, 3); end = round(t4 + ends[6] + .30, 2)
r2, r3, r4 = 5.22, 6.86, 10.18; q = round(max(11.62, r4 + ends[4] + .08), 3); ts = [t1, t2, r2, r3, r4, q, t4]       # breaks the first tackle ~5.7, second ~9.1 (announcer: one man to beat), stumbles ~10.4
caps = ["I'd take Mendoza|over Bo Nix.|Today.", "He's a rookie.|Third|and two.|Watch this.", "Look at him|break tackles.", "There aren't|many QBs|that can|do that.", "And he's still|on his feet!", "Broncos fans,|be honest.|Does Nix|score here?", "The Broncos|might have won,|but the Raiders|have the better|quarterback."]
said = [c.replace('QBs', 'quarterbacks') for c in caps]
w = lambda i, pre: round(at(i, pre)['s'] - TR + ts[i], 3)
ylw, wht, red = (255, 216, 77), (255, 255, 255), (255, 66, 60)
P = dict(end=end, cut=cut, src0=C0, freeze=fz, srcend=FSRC, emoji='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', trophy='\U0001F3C6', sections=[], lines=[dict(cap=c) for c in caps], hook=dict(on=1),
 slams=[(.12, 'MENDOZA', 196, wht, 0), (w(0, 'bo') - .04, '> BO NIX', 196, ylw, 0)], slamy=[655, 880], endz=1.42,
 endslams=[(w(6, 'bronc') - .04, 'BRONCOS', 170, wht, -3, 670, 0, 1), (w(6, 'bronc') - .04, 'MIGHT HAVE WON', 128, wht, -3, 850, 0, 0),     # time, text, size, colour, tilt, y, group, thump
  (w(6, 'raid') - .04, 'RAIDERS HAVE THE', 122, wht, 0, 640, 1, 0), (w(6, 'better') - .04, 'BETTER QB', 215, ylw, 0, 850, 1, 1)],
 call=[[round(c + 2.4 - C0 + cut, 2), round(d + 2.4 - C0 + cut, 2), x] for c, d, x in ((8.44, 9.44, '\u201cONE MAN TO BEAT!\u201d'), (14.12, 14.86, 'TOUCHDOWN!'))],
 ask=[w(5, 'does') - .05, fz - .1], hnd=[cut + 2.75, cut + 5.2], markend=5.7, mark=[[4.0,.895,.34],[4.6,.88,.35],[5.0,.885,.36],[5.45,.835,.37],[5.7,.79,.37]],
 cam=[[4.0,.78,.42,1.22],[4.6,.80,.43,1.28],[5.45,.78,.45,1.36],[5.9,.745,.46,1.38],[6.3,.755,.47,1.38],[7.2,.72,.475,1.38],[8.2,.68,.475,1.38],[9.17,.72,.47,1.38],[10.1,.69,.475,1.4],[11.07,.57,.475,1.4],[12.0,.56,.48,1.4],[13.0,.6,.46,1.4],[13.9,.56,.475,1.4],[14.9,.5,.48,1.4],[15.4,.52,.48,1.4],[16.27,.45,.48,1.42],[17.35,.48,.485,1.42]])
json.dump(P, open('nixplan.json', 'w'))
L = [dict(words=c.replace('|', ' ').split(), timing=[dict(w=q['w'], s=max(0, q['s'] - TR) + t, e=q['e'] - TR + t) for q in T[x]]) for c, x, t in zip(said, f, ts)]
json.dump(dict(wav='nix_voice.wav', out='nix_track.json', seed=11, blink0=2.6, noblink=[(0, cut + 2.6), (q, q + ends[5]), (fz - .2, end)], lines=L, hits=['mendoza','nix','today','rookie','two','watch','honest','score','look','tackles','many','quarterbacks','feet','won','raiders','better'],
  arm=[(w(6, 'better') - .12, end), (r2 - .1, r2 + 1.35), (w(0, 'to') - .1, cut - .22), (w(1, 'watch') - .05, w(1, 'watch') + .8), (w(5, 'does'), w(5, 'does') + 1.1)], look=[(cut + 2.3, r2 - .05), (r3 + ends[3] + .05, r4 - .1), (q + ends[5] + .15, fz - .05)], frown=[(t4, w(6, 'raid') - .1)]), open('nix_spec.json', 'w'))
def ff(inp, fc, out, *x): subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[o]','-t',str(end),'-ar','48000',*x,out], check=True, timeout=40)
inp, fc = [], []
for i, (x, t) in enumerate(zip(f, ts)): inp += ['-ss', str(TR), '-i', x]; fc.append(f"[{i}:a]aresample=48000,afade=t=in:d=0.012,adelay={int(t*1000)}[v{i}]")
fc.append(f"[v0][v1][v2][v3][v4][v5][v6]amix=inputs=7:normalize=0:duration=longest,highpass=f=75,equalizer=f=3000:t=q:w=1.2:g=1.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,apad=whole_dur={end}[o]"); ff(inp, fc, 'nix_voice.wav', '-ac', '1')
g = FSRC - C0 + .8; st = "aformat=sample_rates=48000:channel_layouts=stereo"; hits = [q[0] for q in P['slams']] + [q[0] for q in P['endslams'] if q[7]]
fc = [f"[1:a]{st},afade=t=in:d=0.10,afade=t=out:st={g-.75}:d=0.75,adelay={int(cut*1000)}:all=1,volume=-3dB,apad=whole_dur={end}[g]", f"[2:a]{st},volume=-9dB,asplit=2[w0][w1]", "[w0]adelay=10:all=1[x0]", f"[w1]adelay={int((cut-.16)*1000)}:all=1[x1]",
 f"[3:a]{st},volume=-4dB,asplit={len(hits)}" + ''.join(f'[h{i}]' for i in range(len(hits)))] + [f"[h{i}]adelay={int((t+.05)*1000)}:all=1[y{i}]" for i, t in enumerate(hits)]
fc += ["[x0][x1]" + ''.join(f'[y{i}]' for i in range(len(hits))) + f"amix=inputs={2+len(hits)}:normalize=0:duration=longest,apad=whole_dur={end}[s]", f"[0:a]{st},volume=7dB,asplit[v][k]", "[g][k]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=400:knee=4[gd]", "[v][gd][s]amix=inputs=3:normalize=0,alimiter=limit=0.89:level=0[o]"]
ff(['-i', 'nix_voice.wav', '-ss', str(C0), '-t', str(g), '-i', SRC, '-i', '../tp5/whoosh.wav', '-i', 'thump.wav'], fc, 'nix_mix.wav')
print('cut', cut, 'q', q, 'lines', [(round(t, 2), round(t + e, 2)) for t, e in zip(ts, ends)], 'freeze', fz, 'end', end, [(round(a, 2), b) for a, b, *_ in P['slams'] + P['endslams']])
