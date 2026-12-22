# usage: compose.py char src_t0 "Header line 1" "line 2" out.mp4
import sys, json, subprocess, glob, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
name, t0, h1, h2, OUT = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
import os; SRC = os.environ['SRC']  # path to the source highlight video
W, H, FPS = 1080, 1920, 60; FY = 345; CX, CY = 14, 1078
IN = '/usr/share/fonts/opentype/inter/InterDisplay-'
tr = json.load(open(f'{name}_track.json')); n = len(tr['frames']) * 2
def hdr():
    im = Image.new('RGBA', (W, 340)); d = ImageDraw.Draw(im); y = 172
    for txt, sz in ((h1, 60), (h2, 46)):
        f = ImageFont.truetype(IN + 'Bold.otf', sz); a, b = f.getmetrics(); w = f.getlength(txt) + 48; hh = a + b + 14; x = (W - w) / 2
        d.rounded_rectangle([x, y, x + w, y + hh], 16, fill='white'); d.text((x + 24, y + 7), txt, font=f, fill='black'); y += hh - 4
    return np.array(im)
def over(dst, rgba, x, y):
    h, w = rgba.shape[:2]; y1 = min(H, y + h); x1 = min(W, x + w); 
    if y1 <= y: return
    s = rgba[:y1 - y, :x1 - x]; a = s[..., 3:4].astype(np.float32) / 255; r = dst[y:y1, x:x1]; r[:] = (r * (1 - a) + s[..., :3] * a + .5).astype(np.uint8)
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
def sticker(f):
    im = cv2.cvtColor(cv2.imread(f, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA); p = 12
    im = cv2.copyMakeBorder(im, p, 0, p, p, cv2.BORDER_CONSTANT); a = im[..., 3].astype(np.float32) / 255
    o = cv2.GaussianBlur(cv2.dilate(im[..., 3], K), (0, 0), .9).astype(np.float32) / 255
    A = np.maximum(a, o); rgb = im[..., :3] * a[..., None] + np.array([232, 236, 242], np.float32) * (1 - a[..., None])
    fade = np.clip((im.shape[0] - np.arange(im.shape[0])) / 70, 0, 1)[:, None]
    return np.dstack([rgb, A * fade * 255]).clip(0, 255).astype(np.uint8)
CY += 48 if name == 'bones' else 0
chars = [sticker(f) for f in sorted(glob.glob(f'fr_{name}/*.png'))]
# captions: stacked words to the character's right
chunks = []; cur = []
for w in tr['words']:
    cur.append(w)
    if len(cur) == 3 or w['w'][-1] in '.,?!': chunks.append(cur); cur = []
if cur: chunks.append(cur)
for i in range(1, len(chunks)):
    if len(chunks[i]) == 1 and len(chunks[i-1]) == 3 and chunks[i-1][-1]['w'][-1] not in '.,?!': chunks[i].insert(0, chunks[i-1].pop())
cache = {}
def cap(ci, act):
    if (ci, act) in cache: return cache[ci, act]
    c = chunks[ci]; BW = 365; im = Image.new('RGBA', (BW + 20, 420)); d = ImageDraw.Draw(im); tx = [w['w'].upper().strip('.,') for w in c]
    size = 78
    while max(ImageFont.truetype(IN + 'ExtraBold.otf', size).getlength(t) for t in tx) > BW: size -= 2
    f = ImageFont.truetype(IN + 'ExtraBold.otf', size); lines = [[]]
    for k, t in enumerate(tx):
        if lines[-1] and f.getlength(' '.join([tx[q] for q in lines[-1]] + [t])) > BW: lines.append([])
        lines[-1].append(k)
    lh = size * 1.12; y = (420 - lh * len(lines)) / 2
    for L in lines:
        x = 8
        for k in L: d.text((x, y), tx[k], font=f, fill=(255, 216, 77) if k == act else 'white', stroke_width=5, stroke_fill='black'); x += f.getlength(tx[k] + ' ')
        y += lh
    cache[ci, act] = np.array(im); return cache[ci, act]
rd = subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',str(t0),'-i',SRC,'-frames:v',str(n),'-vf',f'crop=1080:810:0:504,fps={FPS}','-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE)
en = subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','15','-threads','2','-pix_fmt','yuv420p',OUT], stdin=subprocess.PIPE)
HD = hdr(); last = np.zeros((810, W, 3), np.uint8)
for i in range(n):
    b = rd.stdout.read(W * 810 * 3)
    if len(b) == W * 810 * 3: last = np.frombuffer(b, np.uint8).reshape(810, W, 3)
    T = i / FPS; fr = np.zeros((H, W, 3), np.uint8); fr[FY:FY + 810] = last; over(fr, HD, 0, 0)
    u = min(1, T / .28); off = int(620 * (1 - u) ** 3 - 26 * np.sin(np.pi * u) * (u < 1))
    over(fr, chars[min(i // 2, len(chars) - 1)], CX, CY + off)
    for ci, c in enumerate(chunks):
        e = min(chunks[ci + 1][0]['s'] if ci + 1 < len(chunks) else 99, c[-1]['e'] + .7)
        if c[0]['s'] <= T + .02 < e: over(fr, cap(ci, max([k for k, w in enumerate(c) if w['s'] <= T + .02])), 598, 1165)
    en.stdin.write(fr.tobytes())
en.stdin.close(); en.wait(); rd.stdout.close(); print(OUT, n / FPS)
