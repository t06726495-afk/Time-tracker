"""Find the videos that blew up on a channel, long videos only.
Needs yt-dlp. No login, no API key.
Usage: python channel_scan.py CHANNEL_ID_OR_@HANDLE [more ...]
Prints views, how many times the channel's usual (median) video, minutes, title.
"""
import json, statistics, subprocess, sys

def scan(ch, newest=60, min_sec=480):
    base = f"https://www.youtube.com/{ch}" if ch.startswith("@") else f"https://www.youtube.com/channel/{ch}"
    r = subprocess.run(["yt-dlp", "--flat-playlist", "--no-warnings", "--playlist-end", str(newest), "-J", base + "/videos"],
                       capture_output=True, text=True, timeout=90)
    d = json.loads(r.stdout)
    v = [(e.get("view_count") or 0, int(e["duration"] / 60), e["title"])
         for e in d["entries"] if (e.get("duration") or 0) >= min_sec]
    return d.get("channel") or ch, v

for ch in sys.argv[1:]:
    name, v = scan(ch)
    if not v:
        print(name, "no long videos"); continue
    mid = statistics.median(x[0] for x in v) or 1
    print(f"\n{name}: {len(v)} long videos, usual {int(mid):,}")
    for views, mins, title in sorted(v, reverse=True)[:8]:
        print(f"  {views:>10,}  {views / mid:5.1f}x  {mins}m  {title}")
