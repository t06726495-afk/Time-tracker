"""Full host video. host.py plan.json audio   -> voice.wav, whoosh+game mix, host_track spec
                   host.py plan.json video part/parts out.mp4   -> renders that share of the frames"""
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
full = grab(1.5); CARD = full[650:1444].copy(); ROW = [(0, 198), (198, 395), (395, 592), (592, 790)]          # Mendoza, Jeanty, Bowers, McCoy
CARD_Y = 335
HEAD = np.zeros((230, W, 4), np.uint8); y = 0
for t, s, e in (('Mark my words', 60, '🏆'), ('Raiders win a Super Bowl with this core', 44, None)):
    p = pill(t, s, emoji=e); x = (W - p.shape[1]) // 2; r = HEAD[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:] / 255.; r[..., :3] = r[..., :3] * (1 - a) + p[..., :3] * a; r[..., 3] = np.maximum(r[..., 3], p[..., 3]); y += p.shape[0] - 4
def head2(rows):
    o = np.zeros((230, W, 4), np.uint8); y = 0
    for t, s, e in rows:
        p = pill(t, s, emoji=e); x = (W - p.shape[1]) // 2; r = o[y:y + p.shape[0], x:x + p.shape[1]]; a = p[..., 3:] / 255.; r[..., :3] = r[..., :3] * (1 - a) + p[..., :3] * a; r[..., 3] = np.maximum(r[..., 3], p[..., 3]); y += p.shape[0] - 4
    return o
HOOKHEAD = head2((('The 5-9 Raiders will win', 58, None), ('a Super Bowl with this core', 58, '🏆')))
SMALL = pill('Raiders win a Super Bowl with this core', 42, emoji='🏆')
AGE = {i: pill(f'AGE {a}', 40, (0, 0, 0), (255, 216, 77), (20, 6), 14) for i, a in enumerate(P['ages'])}
NEED = [pill(t, 62, (255, 255, 255), (20, 22, 27), (34, 16), 22) for t in P['needs']]
for q in NEED:  # silver outline
    c = q[..., 3].copy(); e = c - cv2.erode(np.pad(c, 5), np.ones((11, 11), np.uint8))[5:-5, 5:-5]; q[e > 60, :3] = (214, 218, 226)
CHECK = pill("WHAT'S MISSING", 50, (0, 0, 0), (255, 216, 77), (28, 10), 16); TAG = pill('@daily_raiderzzz', 50, (0, 0, 0), (255, 255, 255), (26, 12), 18)
POPS = [(a, b, pill(t, 46, (0, 0, 0), (255, 216, 77), (26, 12), 18)) for a, b, t in P.get('pops', [])]
STAT = {i: grab(t)[1345:1505].copy() for i, t in P['stat_t'].items()}
# ---- character
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
def sticker(f, big=1.0):
    im = cv2.cvtColor(cv2.imread(f, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA); p = int(12 * big); im = cv2.copyMakeBorder(im, p, 0, p, p, cv2.BORDER_CONSTANT)
    a = im[..., 3].astype(np.float32) / 255; o = cv2.GaussianBlur(cv2.dilate(im[..., 3], K if big == 1 else cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(15 * big) | 1,) * 2)), (0, 0), .9).astype(np.float32) / 255; A = np.maximum(a, o)
    rgb = im[..., :3] * a[..., None] + np.array([232, 236, 242], np.float32) * (1 - a[..., None]); fade = np.clip((im.shape[0] - np.arange(im.shape[0])) / (70 * big), 0, 1)[:, None]
    return np.dstack([rgb, A * fade * 255]).clip(0, 255).astype(np.uint8)
files = sorted(glob.glob('fr_host/*.png')); last = (-1, None)
def char(i):
    global last
    if last[0] != i: last = (i, sticker(files[min(i, len(files) - 1)]))
    return last[1]
HK = P.get('hook'); BF = sorted(glob.glob('fr_big/*.png')) if HK else []; blast = (-1, None); BIGK = 900 / 560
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
SLAM = [(HK['num'], slam_text('5-9', 440, (255, 66, 60), 5)), (HK['bowl'], slam_text('SUPER BOWL', 210, (255, 216, 77), 0, True)), (HK['laugh'], slam_text("DON'T LAUGH", 190, (255, 255, 255), -4))] if HK else []
def mix(a, b, u): return a + (b - a) * ease(u)
# ---- captions: chunks are hand-split in the plan with "|"
WD = json.load(open('host_track.json'))['words']; chunks = []; k = 0
for L in P['lines']:
    for c in L['cap'].split('|'):
        n = len(c.split()); ws = WD[k:k + n]; k += n; chunks.append([dict(w=t, s=w['s'], e=w['e']) for t, w in zip(c.split(), ws)])
assert k == len(WD), (k, len(WD))
cache = {}
def cap(ci, act):
    if (ci, act) in cache: return cache[ci, act]
    c = chunks[ci]; BW = 395; im = Image.new('RGBA', (BW + 24, 420)); d = ImageDraw.Draw(im); tx = [w['w'].upper().strip('.,') for w in c]; size = 80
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
    w, h = W / z, 810 / z; x = np.clip(cx * W - w / 2, 0, W - w); y = np.clip(cy * 810 - h / 2, 0, 810 - h)
    if z < 1.003: return fr
    o = cv2.warpAffine(fr, np.float32([[z, 0, -x * z], [0, z, -y * z]]), (W, 810), flags=cv2.INTER_CUBIC); b = cv2.GaussianBlur(o, (0, 0), 1.6); return cv2.addWeighted(o, 1.45, b, -.45, 0)
enc = subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','fast','-crf','16','-threads','1','-g','60','-pix_fmt','yuv420p',sys.argv[4]], stdin=subprocess.PIPE)
cur, clip = None, None
for i in range(f0, f1):
    T = i / FPS; si = max(j for j, s in enumerate(SEC) if s['t'] <= T + 1e-6); S = SEC[si]; dt = T - S['t']; fr = np.zeros((H, W, 3), np.uint8)
    if si != cur:
        if clip: clip.close(); clip = None
        cur = si
        if S['kind'] == 'clip': clip = Clip(S['src'] + dt)
    if S['kind'] == 'card':
        CY = 1085; c = CARD.copy()
        if S.get('ages'):
            on = [j for j, a in enumerate(S['ages']) if T >= a]
            if on and T < S['ages'][-1] + .75:
                f = np.full(len(CARD), .38, np.float32); r = ROW[on[-1]]; f[r[0]:r[1]] = 1.0; c = (c * f[:, None, None]).astype(np.uint8)
        hk = HK if si == 0 else None
        if hk:
            on = [q for q in SLAM if T >= q[0]] if T < hk['list'] else []
            if on: c = (c * (1 - .80 * min(1, (T - SLAM[0][0]) / .06))).astype(np.uint8)
            if T < .28: z = 1 + .16 * (1 - ease(T / .28)); c = cv2.warpAffine(c, np.float32([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * len(c) / 2]]), (W, len(c)), flags=cv2.INTER_CUBIC)
        nd = S.get('needs'); dim = ease((T - nd[0] + .25) / .25) * (1 - ease((T - S['clear']) / .25)) if nd else 0
        if dim > 0: c = (c * (1 - .91 * dim)).astype(np.uint8)
        fr[CARD_Y:CARD_Y + len(c)] = c; over(fr, HOOKHEAD if HK else HEAD, 0, 118)
        if hk and on:
            t0, im = on[-1]; u = min(1, (T - t0) / .12); p = scaled(im, 1.75 - .75 * u ** 2 + .035 * max(0, T - t0 - .12)); over(fr, p, W // 2 - p.shape[1] // 2, CARD_Y + 397 - p.shape[0] // 2, min(1, .25 + u))
        for j, a in enumerate(S.get('ages', [])):
            if T >= a: p = scaled(AGE[j], max(.05, back((T - a) / .22))); over(fr, p, 955 - p.shape[1] // 2, CARD_Y + ROW[j][0] + 138 - p.shape[0] // 2)
        if dim > 0:
            for q, (p0, tt) in enumerate(zip([CHECK] + NEED, [nd[0] - .2] + nd)):
                if T >= tt: p = scaled(p0, max(.05, back((T - tt) / .24))); over(fr, p, W // 2 - p.shape[1] // 2, CARD_Y + (120 if q == 0 else 160 + 150 * q) - p.shape[0] // 2, dim)
    else:
        CY = 1125; img = camera(clip.next(), S, S['src'] + dt); fr[382:382 + 810] = img
        over(fr, SMALL, (W - SMALL.shape[1]) // 2, 128); st = STAT[S['stat']]; u = back(dt / .3); xo = int((1 - u) * 500)
        a, b = max(0, -xo), max(0, xo); w = W - a - b; fr[212:212 + 160, b:b + w] = st[:, a:a + w]
        if P['tag'] <= T < S['t'] + S['len']: p = scaled(TAG, max(.05, back((T - P['tag']) / .25))); over(fr, p, W // 2 - p.shape[1] // 2, 1090 - p.shape[0] // 2)
        for a, b, q in POPS:
            if a <= T < b: p = scaled(q, max(.05, back((T - a) / .25))); over(fr, p, W // 2 - p.shape[1] // 2, 1090 - p.shape[0] // 2)
    # section change: quick flash + settle
    if si and dt < .10: fr = cv2.addWeighted(fr, 1, np.full_like(fr, 255), .30 * (1 - dt / .10), 0)
    if si and SEC[si - 1]['kind'] != S['kind']: CY = int(round((1125 if CY == 1085 else 1085) + (CY - (1125 if CY == 1085 else 1085)) * ease(dt / .25)))
    if HK and T < HK['list'] + .20:
        z = 1.22 if T < HK['laugh'] else 1.62; z = mix(1.34, 1.22, T / .3) if T < .3 else z
        if HK['laugh'] <= T < HK['laugh'] + .12: z = mix(1.22, 1.62, (T - HK['laugh']) / .12)
        bw = 584; x = 540 - bw * z / 2; y = CY + 6
        if T >= HK['list']: u = (T - HK['list']) / .20; z = mix(1.62, 1.0, u); x = mix(540 - bw * 1.62 / 2, 14, u); y = mix(CY + 6, CY, u)
        b = bigchar(i // 2); over(fr, scaled(b, z * bw / b.shape[1]), int(x), int(y))
    else: over(fr, char(i // 2), 14, CY)
    for ci, c in enumerate(chunks):
        if HK and T < HK['list'] - .02: break
        e = min(chunks[ci + 1][0]['s'] if ci + 1 < len(chunks) else END, c[-1]['e'] + .5)
        if c[0]['s'] <= T + .02 < e or (ci == 0 and T < c[0]['s']): over(fr, cap(ci, max([q for q, w in enumerate(c) if w['s'] <= T + .02] or [0])), 600, CY + 90)
    if HK and T < HK['list']:                    # hit: flash + shake on every slam
        for t0, _ in SLAM:
            q = T - t0
            if 0.05 <= q < .30:
                a = 16 * (1 - (q - .05) / .25); fr = cv2.warpAffine(fr, np.float32([[1, 0, a * np.sin(q * 95)], [0, 1, a * np.cos(q * 80)]]), (W, H))
                if q < .12: fr = cv2.addWeighted(fr, 1, np.full_like(fr, 255), .22 * (1 - (q - .05) / .07), 0)
    enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait(); print(sys.argv[4], f1 - f0)
