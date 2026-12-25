"""Mendoza vs Nix short. nix.py nixplan.json video part/parts out.mp4"""
import sys, json, subprocess, os, glob, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
P = json.load(open(sys.argv[1])); SRC = os.environ['SRC']; W, H, FPS = 1080, 1920, 60
END = P['end']; N = round(END * FPS); SEC = P['sections']; IN = '/usr/share/fonts/opentype/inter/InterDisplay-'
part, parts = map(int, sys.argv[3].split('/')); f0, f1 = N * part // parts, N * (part + 1) // parts
F = lambda n, s: ImageFont.truetype(IN + n + '.otf', s)
ease = lambda u: 1 - (1 - min(1, max(0, u))) ** 3
def back(u): u = min(1, max(0, u)) - 1; return 1 + 2.4 * u ** 3 + 1.4 * u ** 2
def over(dst, rgba, x, y, op=1.0):
    h, w = rgba.shape[:2]; X0, Y0, X1, Y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if X1 <= X0 or Y1 <= Y0: return
    s = rgba[Y0 - y:Y1 - y, X0 - x:X1 - x]; a = s[..., 3:4].astype(np.float32) * (op / 255); r = dst[Y0:Y1, X0:X1]; r[:] = (r * (1 - a) + s[..., :3] * a + .5).astype(np.uint8)
def pill(txt, sz, fg=(0, 0, 0), bg=(255, 255, 255), pad=(24, 7), r=16, emoji=None):
    f = F('Bold', sz); a, b = f.getmetrics(); tw = f.getlength(txt); ew = int(sz * 1.25) if emoji else 0
    im = Image.new('RGBA', (int(tw + ew + 2 * pad[0]) + 2, a + b + 2 * pad[1])); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=bg); d.text((pad[0], pad[1]), txt, font=f, fill=fg)
    if emoji:
        e = Image.new('RGBA', (136, 128)); ImageDraw.Draw(e).text((0, 0), emoji, font=ImageFont.truetype(P['emoji'], 109), embedded_color=True); s = int(sz * 1.08); e = e.resize((int(s * 136 / 128), s), Image.LANCZOS)
        im.alpha_composite(e, (int(pad[0] + tw + sz * .22), (im.height - s) // 2))
    return np.array(im)
def scaled(im, s): return cv2.resize(im, (max(1, int(im.shape[1] * s)), max(1, int(im.shape[0] * s))), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
def grab(t): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(t),'-i',SRC,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout, np.uint8).reshape(H, W, 3)
# ---- character
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
def sticker(f, big=1.0):
    im = cv2.cvtColor(cv2.imread(f, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA); p = int(12 * big); im = cv2.copyMakeBorder(im, p, 0, p, p, cv2.BORDER_CONSTANT)
    a = im[..., 3].astype(np.float32) / 255; o = cv2.GaussianBlur(cv2.dilate(im[..., 3], K if big == 1 else cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(15 * big) | 1,) * 2)), (0, 0), .9).astype(np.float32) / 255; A = np.maximum(a, o)
    rgb = im[..., :3] * a[..., None] + np.array([232, 236, 242], np.float32) * (1 - a[..., None]); fade = np.clip((im.shape[0] - np.arange(im.shape[0])) / (70 * big), 0, 1)[:, None]
    return np.dstack([rgb, A * fade * 255]).clip(0, 255).astype(np.uint8)
files = sorted(glob.glob('fr_nix/*.png')); last = (-1, None)
def char(i):
    global last
    if last[0] != i: last = (i, sticker(files[min(i, len(files) - 1)]))
    return last[1]
HK = P.get('hook'); BF = sorted(glob.glob('fr_nixbig/*.png')) if HK else []; blast = (-1, None); BIGK = 900 / 560
def bigchar(i):
    global blast
    if blast[0] != i: blast = (i, sticker(BF[min(i, len(BF) - 1)], BIGK))
    return blast[1]
def slam_text(txt, sz, col, rot=0, emoji=False, stroke=16):
    f = F('ExtraBold', sz)
    while f.getlength(txt) > 990: sz -= 4; f = F('ExtraBold', sz)
    a, b = f.getmetrics(); eh = 250 if emoji else 0; im = Image.new('RGBA', (int(f.getlength(txt)) + 90, a + b + 60 + eh)); d = ImageDraw.Draw(im)
    if emoji:
        e = Image.new('RGBA', (136, 128)); ImageDraw.Draw(e).text((0, 0), P['trophy'], font=ImageFont.truetype(P['emoji'], 109), embedded_color=True); e = e.resize((276, 260), Image.LANCZOS); im.alpha_composite(e, ((im.width - 276) // 2, 6))
    d.text((45, 24 + eh), txt, font=f, fill=col, stroke_width=stroke, stroke_fill='black'); return np.array(im.rotate(rot, Image.BICUBIC, expand=True))
def mix(a, b, u): return a + (b - a) * ease(u)
# ---- captions: chunks are hand-split in the plan with "|"
WD = json.load(open('nix_track.json'))['words']; chunks = []; k = 0
for L in P['lines']:
    for c in L['cap'].split('|'):
        n = len(c.split()); ws = WD[k:k + n]; k += n; chunks.append([dict(w=t, s=w['s'], e=w['e']) for t, w in zip(c.split(), ws)])
assert k == len(WD), (k, len(WD))
cache = {}
def cap(ci, act):
    if (ci, act) in cache: return cache[ci, act]
    c = chunks[ci]; BW = 395; im = Image.new('RGBA', (BW + 24, 420)); d = ImageDraw.Draw(im); tx = [w['w'].upper().strip('.,').replace('QBS', 'QBs') for w in c]; size = 80
    while max(F('ExtraBold', size).getlength(t) for t in tx) > BW: size -= 2
    f = F('ExtraBold', size); lines = [[]]
    for q, t in enumerate(tx):
        if lines[-1] and f.getlength(' '.join([tx[z] for z in lines[-1]] + [t])) > BW: lines.append([])
        lines[-1].append(q)
    lh = size * 1.12; y = (420 - lh * len(lines)) / 2
    for L in lines:
        x = 8
        for q in L: d.text((x, y), tx[q], font=f, fill=(255, 216, 77) if q == act else 'white', stroke_width=6, stroke_fill='black'); x += f.getlength(tx[q] + ' ')
        y += lh
    cache[ci, act] = np.array(im); return cache[ci, act]
# ---- footage
class Clip:
    def __init__(s, t): s.p = subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',f'{t:.4f}','-i',SRC,'-vf','crop=1080:810:0:504,fps=60','-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE); s.f = None
    def next(s):
        b = s.p.stdout.read(W * 810 * 3)
        if len(b) == W * 810 * 3: s.f = np.frombuffer(b, np.uint8).reshape(810, W, 3)
        return s.f
    def close(s): s.p.stdout.close(); s.p.kill(); s.p.wait()
def camera(fr, sec, st):
    ks = sec['cam']; ts = [q[0] for q in ks]; cx, cy, z = (np.interp(st, ts, [q[j] for q in ks]) for j in (1, 2, 3))
    w, h = W / z, 810 / z; x = np.clip(cx * W - w / 2, 0, W - w); y = np.clip(cy * 810 - h / 2, 0, 792 - h)
    if z < 1.003: return fr
    o = cv2.warpAffine(fr, np.float32([[z, 0, -x * z], [0, z, -y * z]]), (W, 810), flags=cv2.INTER_CUBIC); b = cv2.GaussianBlur(o, (0, 0), 1.6); return cv2.addWeighted(o, 1.45, b, -.45, 0)
enc = subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','fast','-crf','16','-threads','1','-g','60','-pix_fmt','yuv420p',sys.argv[4]], stdin=subprocess.PIPE)

HEAD = pill("I'd take Mendoza over Bo Nix", 60)
s = grab(8); ROWIM = s[1345:1505].copy(); s2 = s[1540:1605].copy()                     # his stat row and the "+ 70 rush yds, 1 rush TD" line
CUT, C0, FZ, END4 = P['cut'], P['src0'], P['freeze'], P['srcend']                      # sheet->clip, clip start in the source, freeze time
SL = [(t, slam_text(x, z, tuple(c), r)) for t, x, z, c, r in P['slams']]; EL = [(t, slam_text(x, z, tuple(c), r), y, g, h) for t, x, z, c, r, y, g, h in P['endslams']]
ASK = pill('DOES NIX SCORE HERE?', 62, (0, 0, 0), (255, 216, 77), (30, 14), 20); TAG = pill('ROOKIE #15', 44, (0, 0, 0), (255, 216, 77), (20, 8), 14); HND = pill('@daily_raiderzzz', 46, (0, 0, 0), (255, 255, 255), (24, 10), 16)
def callcap(txt):                                                        # what the announcer says, in silver so it reads as a different voice
    td = txt[0] == 'T'; f = F('ExtraBold', 74 if td else 62); BW = 440; lines = ['']
    while max(f.getlength(q) for q in txt.split()) > BW: f = F('ExtraBold', f.size - 2)
    for q in txt.split():
        if lines[-1] and f.getlength(lines[-1] + ' ' + q) > BW: lines.append(q)
        else: lines[-1] = (lines[-1] + ' ' + q).strip()
    im = Image.new('RGBA', (BW + 24, 420)); d = ImageDraw.Draw(im); lh = f.size * 1.14; y = (420 - lh * len(lines)) / 2
    for q in lines: d.text((8, y), q, font=f, fill=(255, 216, 77) if td else (190, 198, 210), stroke_width=6, stroke_fill='black'); y += lh
    return np.array(im)
CALL = [(a, b, callcap(t)) for a, b, t in P['call']]
def shake(fr, q):
    if .05 <= q < .30:
        a = 16 * (1 - (q - .05) / .25); fr = cv2.warpAffine(fr, np.float32([[1, 0, a * np.sin(q * 95)], [0, 1, a * np.cos(q * 80)]]), (W, H))
        if q < .12: fr = cv2.addWeighted(fr, 1, np.full_like(fr, 255), .22 * (1 - (q - .05) / .07), 0)
    return fr
def slam(fr, t0, im, T, x, y):
    u = min(1, (T - t0) / .12); p = scaled(im, 1.75 - .75 * u ** 2 + .02 * max(0, T - t0 - .12)); over(fr, p, x - p.shape[1] // 2, y - p.shape[0] // 2, min(1, .25 + u))
def guy(fr, i, z, x, y): b = bigchar(i); over(fr, scaled(b, z * 584 / b.shape[1]), int(x), int(y))
class Slow(Clip):                                                       # celebration slowed to fill the ending (slow.mp4: src 17.35-18.12 at 1/4.6 speed, motion-interpolated)
    def __init__(s, t): s.p = subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',f'{t:.4f}','-i','slow.mp4','-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE); s.f = None
slow = None
CAM = P['cam']; MK = P['mark']; clip = None; held = None
for i in range(f0, f1):
    T = i / FPS; fr = np.zeros((H, W, 3), np.uint8); over(fr, HEAD, (W - HEAD.shape[1]) // 2, 122)
    if T < CUT:                                                       # ---- hook: his stat sheet, then the claim
        z = 1 + .18 * (1 - ease(T / .28)); im = cv2.warpAffine(ROWIM, np.float32([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * 80]]), (W, 160), flags=cv2.INTER_CUBIC)
        fr[262:422] = im; fr[430:430 + s2.shape[0]] = s2
        for j, (t0, q) in enumerate(SL):
            if T >= t0: slam(fr, t0, q, T, W // 2, P['slamy'][j])
        guy(fr, i // 2, mix(1.36, 1.24, T / .3), 540 - 292 * mix(1.36, 1.24, T / .3), 1091)
        for t0, _ in SL: fr = shake(fr, T - t0)
    else:
        if clip is None:
            clip = Clip(min(C0 + T - CUT, END4))
            if T >= FZ: held = clip.next()
        st = min(T, FZ) - CUT
        if T < FZ: held = clip.next()
        if T >= FZ:
            slow = slow or Slow(T - FZ); held = slow.next()
        img = camera(held, dict(cam=CAM), C0 + st)
        if T >= FZ:                                                   # freeze: slow push in, dim, answer slams
            q = T - FZ; z = 1 + .05 * q; img = cv2.warpAffine(img, np.float32([[z, 0, (1 - z) * W * .47], [0, z, (1 - z) * 405]]), (W, 810)); img = (img * (1 - .48 * ease(q / .25))).astype(np.uint8)
        fr[382:1192] = img; u = back((T - CUT) / .3); xo = int((1 - u) * 500); a, b = max(0, -xo), max(0, xo); w = W - a - b; fr[212:372, b:b + w] = ROWIM[:, a:a + w]
        S0 = C0 + st
        if S0 < P['markend']:                                         # tag and arrow over Mendoza before the snap goes off
            mx, my = (np.interp(S0, [q[0] for q in MK], [q[j] for q in MK]) for j in (1, 2)); ks = [q[0] for q in CAM]; cx, cy, z = (np.interp(S0, ks, [q[j] for q in CAM]) for j in (1, 2, 3))
            x0 = np.clip(cx * W - W / z / 2, 0, W - W / z); y0 = np.clip(cy * 810 - 405 / z, 0, 792 - 810 / z); X = int((mx * W - x0) * z); Y = int(382 + (my * 810 - y0) * z - 74 + 7 * np.sin(T * 9))
            g = min(1, (T - CUT) / .2); cv2.fillPoly(fr, [np.int32([[X - 25, Y - 34], [X + 25, Y - 34], [X, Y]])], (255, 216, 77), cv2.LINE_AA); p = scaled(TAG, max(.05, back(g))); over(fr, p, min(X - p.shape[1] // 2, W - p.shape[1] - 14), Y - 38 - p.shape[0])
        if P['ask'][0] <= T < P['ask'][1]: p = scaled(ASK, max(.05, back((T - P['ask'][0]) / .25))); over(fr, p, W // 2 - p.shape[1] // 2, 1078 - p.shape[0] // 2)
        if P['hnd'][0] <= T < P['hnd'][1]: p = scaled(HND, max(.05, back((T - P['hnd'][0]) / .25))); over(fr, p, W // 2 - p.shape[1] // 2, 1078 - p.shape[0] // 2)
        if T - CUT < .10: fr = cv2.addWeighted(fr, 1, np.full_like(fr, 255), .30 * (1 - (T - CUT) / .10), 0)
        if T < CUT + .2: v = (T - CUT) / .2; guy(fr, i // 2, mix(1.24, 1.0, v), mix(540 - 292 * 1.24, 14, v), mix(1091, 1125, v))
        elif T >= FZ - .06: z = mix(1.0, P['endz'], (T - FZ + .06) / .16); guy(fr, i // 2, z, mix(14, 540 - 292 * P['endz'], (T - FZ + .06) / .16), 1128)
        else: over(fr, char(i // 2), 14, 1125)
        on = [q for q in EL if T >= q[0]]
        for t0, q, y, g, h in on:
            if g == on[-1][3]: slam(fr, t0, q, T, W // 2, y)
        for t0, q, y, g, h in EL: fr = shake(fr, T - t0) if h else fr
    if CUT <= T < FZ - .06:
        for a, b, q in CALL:
            if a <= T < b: p = scaled(q, .9 + .1 * back((T - a) / .18)); over(fr, p, 585, 1215 + (420 - p.shape[0]) // 2)
        for ci, c in enumerate(chunks):
            e = min(chunks[ci + 1][0]['s'] if ci + 1 < len(chunks) else END, c[-1]['e'] + .5)
            if c[0]['s'] <= T + .02 < e and c[0]['s'] >= CUT - .1: over(fr, cap(ci, max([q for q, w in enumerate(c) if w['s'] <= T + .02] or [0])), 600, 1215)
    enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait(); print(sys.argv[4], f1 - f0)
