#!/usr/bin/env python3
"""Pull official game clips from public X posts that a game's live blog embeds.

  python3 clips.py OUT_DIR PAGE_URL [PAGE_URL ...] [--only jeanty,mendoza] [--accounts NFL,Raiders]

1. Reads each page (Yahoo Sports live blogs work well) and collects the X posts in it.
2. Reads each post's text and keeps posts with a video from the accounts asked for.
3. Downloads them at the best quality and makes sheet.jpg to look through.
No login and no cookies. A post that needs either is skipped.
"""
import argparse, concurrent.futures as cf, json, os, re, subprocess, sys
from PIL import Image, ImageDraw

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36"
POST = re.compile(r"(?:twitter|x)\.com(?:\\?/|%2F)(\w+)(?:\\?/|%2F)status(?:\\?/|%2F)(\d+)")

def run(cmd, t=90):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=t)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(cmd, 1, "", "timed out")

def posts(page):
    r = run(["curl", "-sL", "-m", "40", "-A", UA, page])
    found = {i: a for a, i in POST.findall(r.stdout)}
    print(f"{len(found):3} posts in {page[:90]}")
    return found

def info(item):
    pid, acc = item
    r = run(["yt-dlp", "-J", "--no-playlist", f"https://x.com/{acc}/status/{pid}"])
    try:
        d = json.loads(r.stdout)
    except ValueError:
        return None
    if not d: return None
    d = (d.get("entries") or [d])[0]
    return dict(id=pid, account=acc, date=d.get("upload_date"), seconds=d.get("duration"),
                text=re.sub(r"\s+", " ", d.get("description") or d.get("title") or ""))

def fetch(p, out):
    f = os.path.join(out, p["id"] + ".mp4")
    if not os.path.exists(f):
        run(["yt-dlp", "-q", "-f", "bv*+ba/b", "--merge-output-format", "mp4", "--no-playlist",
             "--playlist-items", "1", "-o", f, f"https://x.com/{p['account']}/status/{p['id']}"], 120)
    if not os.path.exists(f): return None
    r = run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
             "stream=width,height:format=duration", "-of", "json", f])
    d = json.loads(r.stdout); s = d["streams"][0]
    p.update(file=f, size=f"{s['width']}x{s['height']}", seconds=float(d["format"]["duration"]))
    run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf", f"fps=8/{p['seconds']},scale=300:-2,tile=8x1",
         "-frames:v", "1", f[:-4] + ".jpg"])
    return p

def main():
    a = argparse.ArgumentParser()
    a.add_argument("out"); a.add_argument("pages", nargs="+")
    a.add_argument("--only", default=""); a.add_argument("--accounts", default="NFL,Raiders,NFLonCBS,ClutchPoints")
    a = a.parse_args(); os.makedirs(a.out, exist_ok=True)
    accs = {x.lower() for x in a.accounts.split(",")}; words = [w for w in a.only.lower().split(",") if w]
    with cf.ThreadPoolExecutor(6) as ex:
        found = {}
        for d in ex.map(posts, a.pages): found.update(d)
        found = {i: s for i, s in found.items() if s.lower() in accs}
        got = [p for p in ex.map(info, found.items()) if p]
        print(f"{len(got)} of {len(found)} posts from those accounts have a video")
        for p in sorted(got, key=lambda p: p["id"]): print(f"  {p['id']} {p['date']} @{p['account']}: {p['text'][:110]}")
        keep = [p for p in got if not words or any(w in p["text"].lower() for w in words)]
        clips = sorted(filter(None, ex.map(lambda p: fetch(p, a.out), keep)), key=lambda p: p["id"])
    json.dump(clips, open(os.path.join(a.out, "clips.json"), "w"), indent=1)
    if not clips: sys.exit("No clips matched.")
    rows = [(p, Image.open(p["file"][:-4] + ".jpg")) for p in clips]
    sheet = Image.new("RGB", (max(i.width for _, i in rows), sum(i.height + 20 for _, i in rows)))
    dr = ImageDraw.Draw(sheet); y = 0
    for p, im in rows:
        t = f"{p['id']}  @{p['account']}  {p['size']}  {p['seconds']:.1f}s  {p['text'][:140]}"
        dr.text((4, y + 4), t.encode("latin-1", "ignore").decode("latin-1"), fill="white"); sheet.paste(im, (0, y + 20)); y += im.height + 20
    sheet.save(os.path.join(a.out, "sheet.jpg"), quality=88)
    print(f"Downloaded {len(clips)} clips. Look at sheet.jpg and clips.json in the output folder.")

main()
