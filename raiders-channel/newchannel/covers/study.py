"""study.py: see which covers win on a topic BEFORE designing ours. Free: no account, no key, no login.
Usage: python study.py OUT.png [--ours COVER.jpg ...] "search" "search" ...
Takes the long videos YouTube shows for each search, looks up what each channel usually gets, and draws the covers
that beat their own channel the most. With --ours, our covers are mixed in so you can see if they hold up.
If YouTube asks for a sign-in, stop there and don't work around it. Pictures stay in WORK/study, never in the repo.
"""
import json, os, statistics, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
D = os.path.join(os.environ.get("WORK", "."), "study", "covers"); os.makedirs(D, exist_ok=True)
SKIP = {"NFL", "NFL Throwback", "NFL Films", "ESPN", "ESPN College Football", "WatchMojo.com"}   # official and giant channels

def flat(u, n=60):
    r = subprocess.run(["yt-dlp", "--flat-playlist", "--no-warnings", "--playlist-end", str(n), "-J", u], capture_output=True, text=True, timeout=60)
    try: return [e for e in json.loads(r.stdout)["entries"] if e]
    except Exception: print("no answer:", u[-60:], r.stderr.strip()[-120:]); return []
def usual(c):   # middle view count of the newest long videos; UULF + channel id = long videos only
    v = [e["view_count"] for e in flat("https://www.youtube.com/playlist?list=UULF" + c[2:]) if e.get("view_count") and (e.get("duration") or 0) >= 240]
    return c, statistics.median(v) if len(v) >= 8 else None

def main(a):
    out, a, ours = a[0], a[1:], []
    while "--ours" in a: i = a.index("--ours"); ours.append(a[i + 1]); del a[i:i + 2]
    with ThreadPoolExecutor(5) as X:
        V = {e["id"]: e for L in X.map(lambda q: flat("ytsearch30:" + q, 30), a) for e in L if (e.get("duration") or 0) >= 360 and (e.get("view_count") or 0) >= 15000 and e.get("channel") not in SKIP}
        U = dict(X.map(usual, sorted({e["channel_id"] for e in V.values() if e.get("channel_id")})))
    R = sorted(((e["view_count"] / U[e["channel_id"]], e) for e in V.values() if U.get(e.get("channel_id"))), key=lambda x: -x[0])[:20]
    if not R: sys.exit("nothing found")
    open(D + "/u.txt", "w").write("\n".join(f'url = "https://i.ytimg.com/vi/{e["id"]}/mqdefault.jpg"\noutput = "{D}/{e["id"]}.jpg"' for _, e in R)); subprocess.run(["curl", "-s", "-Z", "-K", D + "/u.txt"])
    I = [(f'{D}/{e["id"]}.jpg', f'{e["view_count"] / 1000:.0f}K  {r:.0f}x  {e["channel"][:20]}', e["title"]) for r, e in R]
    for k, p in enumerate(ours): I.insert(min(1 + 6 * k, len(I)), (p, "OURS", os.path.basename(p)))
    f = lambda s, b="Bold": ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{b}.otf", s)
    w, h = 300, 169; S = Image.new("RGB", (5 * (w + 10) + 10, -(-len(I) // 5) * (h + 48) + 10), (15, 15, 15)); d = ImageDraw.Draw(S)
    for i, (p, top, t) in enumerate(I):
        x, y = 10 + i % 5 * (w + 10), 10 + i // 5 * (h + 48)
        try: S.paste(Image.open(p).convert("RGB").resize((w, h), Image.LANCZOS), (x, y))
        except OSError: pass
        d.rounded_rectangle((x + w - 48, y + h - 24, x + w - 6, y + h - 6), 4, fill=(18, 18, 18)); d.text((x + w - 43, y + h - 23), "12:34", font=f(12), fill="white")
        d.text((x, y + h + 3), top, font=f(14), fill=(255, 210, 60) if top == "OURS" else (80, 215, 125)); d.text((x, y + h + 22), t[:44], font=f(12, "Regular"), fill=(200, 200, 200))
    S.save(out); print(len(V), "videos,", len(U), "channels, best", len(R), "drawn in", out)
    for r, e in R: print(f'{e["view_count"]:>10,} {r:6.1f}x  {(e["channel"] or "")[:22]:22} {e["title"][:80]}')
if __name__ == "__main__": main(sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__)
