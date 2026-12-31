---
name: soccer-edits
description: Makes soccer/football Shorts edits from start to finish - finding clips and photos, cutting to the song, sound effects, and the listening check. Use for every soccer edit, Short, clip hunt, photo hunt or sound pass in this project, and before sending any edit.
---

# Soccer edits

The scripts are in `scripts/` next to this file. Work in a folder outside the repository (the scratchpad), never commit videos, songs or clips.

```bash
scripts/setup.sh WORK_FOLDER
```

That makes `env/` (Python tools), `fonts/`, `sfxpack/` and `clap/`. Run everything below from the work folder with `env/bin/python`. Add `-I` for every script except `mix.py`, `heard.py` and `ears.py`.

## Hard rules

- Never post or upload anything unless the user says yes to that exact video.
- Free tools only. Never ask for a password, key or cookie in chat.
- Never make up scores, stats, quotes or transfer news. Check each on-screen fact against a source with a date, and drop it if sources disagree (an unsure age, for example).
- If a site is blocked, do not work around it. Say which site and why, use the backup, and ask the user to allow it.
- Match footage can get copyright claims: name the riskiest clips every time (World Cup, Champions League and other UEFA, Premier League and LaLiga match footage first).

## Style

- 1080x1440, 30 fps, full-screen crop, about 18 seconds, short hook, no thumbnail.
- Pace: known name about 1.3 s, reveal about 2.1 s, first name (with the title) and last reveal about 2.5 s. Half a second less per section was too fast.
- Close 4K-style shots of players celebrating or just standing there. Not scoring, not warming up.
- All new clips: nothing that was in an earlier video, and never the same play twice from another angle.
- Light slow motion is fine if it looks good. No made-up in-between frames on close-ups or fast camera moves.
- Format that works: white known name, cut on the beat, coloured reveal with one short fact under it. Five players, the biggest one last, small reveals all the way through.

## 1. Find clips

Best source: public X posts from clubs, leagues, competitions and broadcasters. Fan accounts often have watermarks.

1. Web search only x.com with player, opponent and date or moment. Live blogs often embed the official posts too.
2. `xinfo.py env/bin/yt-dlp ID...` shows who posted it, when, and the size.
3. `xget.py env/bin/yt-dlp x ID...` downloads the best quality and makes a contact sheet in `x/sheets/`. `pile.py x/sheets out.png ID...` puts sheets in one picture.
4. `dense.py out.png x/ID.mp4:START:END:8` is the close look before using anything. Check: right player, right match and season, live angle and not a replay, no watermark or score bug in the way.
5. Logos and score bugs: crop them out first (`ffmpeg -vf crop=...`), or use `follow.py` to follow the head and stay clear of a box.

YouTube: searching works, downloading usually hits a "confirm you're not a bot" page. Do not try to get past it. Send the user the link and they will screen record it.

```bash
env/bin/yt-dlp --flat-playlist --print "%(id)s | %(channel)s | %(duration_string)s | %(title)s" "ytsearch10:QUERY"
```

Keep a list of every source with its link, and give it to the user.

## 2. Find photos

- `wiki.py "search words"` lists free Wikimedia Commons photos with licence and photographer. Go slowly, it limits fast use. Save the credit.
- YouTube stills need no download of the video: `https://i.ytimg.com/vi/VIDEO_ID/maxresdefault.jpg`, also `maxres1.jpg`, `maxres2.jpg`, `maxres3.jpg`.
- Check shirt number, club and season. Crop out logos, tickers and text.
- `photo.py photo.jpg out.mp4 SECONDS x,y,w,h` sharpens it, cuts the player out and moves them a little faster than the background. About 50 seconds per photo. Look at `out-cut.png` before using it.

## 3. Build the edit

1. Copy `shots_example.py`, fill in the shots, and put the cuts on the song's beats, with every reveal on the first beat of a bar.
   - New song: `beats.py song.wav .5 .95` finds the beat and the loud spots, `hits.py song.wav FIRST BEAT 4,7,9.5,...` checks that every cut lands on a hit. Start where the drop or the main line lands on a reveal. Keep the pace above: use half beats rather than shorter sections.
   - Songs with silent gaps before the beat make whooshes stick out: turn those down by ear check, not only by the usual volumes.
   - Song too short: `longsong.py song.m4a longer.m4a BEAT A B E` repeats a stretch of it without a gap.
   - `win.py shots.json sheet.png CUT,FRAMES,...` shows whether each clip has enough clean footage for its section.
   - Countries: `flags.sh fr cm ...`, then show the flag they play for and an arrow to the flag they could have had.
2. `names.py shots.json v.mp4` renders it.
3. `strip.py v.mp4 sheet.png CUT,FRAMES,...` shows three frames of every shot. Look for logos at the edges, cut-off faces and text that is too small.

## 4. Sound effects

Pack: npm `@fastmotion/sfx` (320 sounds, CC0). Extra: Openverse, CC0 only, if `api.openverse.org` is allowed.

- Go easy: a whoosh on the cuts, one riser into the biggest moment, one boom when it lands. Add more only if the user asks.
- The song leads. Hits land on the beat and on the frame, and sit under the music.
- Only the one or two biggest booms ring out. Cut the others to under half a second.
- Clicks only when something pops on screen. No cartoon pops. No effects on injuries.
- If there is a voice, turn effects down while it talks.

`sounds_example.json` is a plan that passed the check: `[sound, second it hits, volume against the song in dB, longest length in seconds or null]`. The volumes only fit that song part: check a new song or new cuts with `heard.py` and adjust.

`mix.py sounds.json song.m4a v.mp4 FINAL.mp4` makes the finished video at about -14 LUFS. `heard.py sounds.json song.m4a` shows whether each effect stands out of the song. About +3 to +7 dB in its best band is enough for a whoosh.

## 5. Listening check, every edit

You cannot hear, so never say it sounds good without running this.

1. `ears.py NEW.mp4 REFERENCE.mp4`: always next to a soccer edit the user likes. If there is none, ask for one.
   - "mess", "cartoon" or "distorted" more than 0.1 above the reference for a few lines in a row: fix it. One odd line means nothing.
   - Deep bass more than about 4 dB above the reference: fix it.
   - It is bad with tiny clicks, so ignore it there.
2. Loudness near -14 LUFS, peak under -1 dB: `ffmpeg -i NEW.mp4 -af ebur128=peak=true -f null -`
3. If turning something down changes nothing, stop and find out why.
4. If there is a voice, run it through whisper after the effects are in and make sure every word is still there.
5. `repeats.py shots.json OLDER.mp4 ...` looks for shots from earlier videos. It is only a hint: compare high scores by eye, and compare post numbers with the list of clips already used.
6. Count frames and look at every cut in the finished file.

## 6. Send it

Send only the finished video with the song, no no-music copy unless the user asks for one. Then, in plain words: title, description, pinned comment, what sounds were added, what the check found, the source links and the riskiest clips. Ask the user to listen once with headphones and once on their phone.
