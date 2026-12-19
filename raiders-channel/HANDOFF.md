# HANDOFF

## Status (2026-12-09)
- Research done. The plan in PLAN.md is still waiting for approval.
- Brother channel analysis is BLOCKED: the link was a placeholder "[LINK]".
- v3 APPROVED by the user 2026-12-10, ready to post. Re-edited the user's "Geno -> Mendoza" Short (v3: Geno lowered, the user's own like/subscribe animation at 17.3s; v2 before that) and sent it with a thumbnail. It KEEPS NFL broadcast footage, which the user chose knowing the claim risk.
  Still unconfirmed: that the Geno clips are interceptions, and which game this Mendoza TD is from.

## Next
1. Get the brother channel link and the chosen channel name.
2. Get numbers on the v2 Short after 48h and log them in LESSONS.md.
3. Script footage-free videos 1-5 for approval.

## 2026-12-10: Jeanty top plays Short (v1 sent)
- Ranking format: 5 slots, #1 left as "???" so it becomes comment bait. Order: Jets, Seahawks, Broncos run, Broncos TD.
- Subtitles were transcribed from the broadcast commentary; the name is spelled Jeanty.
- The 7s Jets clip (0cd96af8) wasn't used: it's the same play as the 22s Jets clip.
- Sound: only a whoosh on each cut (made here). Like/subscribe animation at about 75%.
- Reusable build script pattern is in the scratchpad (tp5/build.sh). Save it to the repo once the template is approved.

## 2026-12-10: Jeanty top plays v2 (sent)
- Restyled to match the user's sports-ranking example: 3-line multi-color Anton title with emoji, slots 1-4 on the left with funny colored labels, no "VS" labels, no subtitles.
- Broncos: switched to the live play (not the replay). That leaves 3 plays: #4 Jets, #3 Seahawks, #2 Broncos TD; #1 is "??? YOU TELL ME".
- Anton font (OFL) downloaded to the scratchpad. Overlay script: tp6/ov.py.

## 2026-12-10: Jeanty top plays v3 (sent)
- All 4 plays: #5 Jets, #4 Seahawks, #3 Broncos run, #2 Broncos TD pass. #1 is left blank and never revealed; the video ends straight on the TD and loops back to the start, with a whoosh on the loop cut.
- The user's Broncos file only has the run as a REPLAY (0-4.5s); the live run isn't in it. Ask for a recording of the live run if they want it swapped.
- v4 (2026-12-10): #3 is now the live Broncos run (the user's clip b414aa39, 3rd & 3, 3.3-16.2s). 42s total, loops back to the start.
- v5 (2026-12-10): ends right as Jeanty reaches the end zone; like/subscribe animation at the start of the last clip, sped to 2s. 39.6s total. Final candidate.

## 2026-12-11: Bowers top plays v1 (sent)
- Same ranking format, new colors (white/silver/cyan title, gold numbers). #5 Jets diving TD, #4 Chiefs TD, #3 Jaguars catch, #2 Broncos jump-ball TD, #1 blank, loops back to the start.
- Commentary names Bowers on the Broncos, Chiefs and Jaguars plays. Jets catcher not confirmed by audio (looks like #89). The Broncos TD is from his rookie year, so the title avoids "this year".
- The user is moving to a new channel (the old one got ~0 impressions). Keywords and bio are in CHANNEL.md.
- Bowers v2: ranking list moved BELOW the video (y 1380-1700) so it no longer covers the plays; sticker to its right. Use this layout from now on.

## 2026-12-12: Derek Carr edit (user's own edit, reformatted)
- Converted from 1080x1440 with black bars to full 9:16: the video band is zoomed to 1240px tall and crops the sides, but Carr stays in frame in every shot checked. Blurred fill top and bottom.
- Lyric captions in the soccer-edit style: lowercase italic, word-by-word build, "everywhere" big in red. Timed with whisper (medium) word timestamps.
- The user's baked-in subscribe button got cropped off the left edge, so I re-added their like/subscribe animation at 14.0s for 2s, bottom-right.
- Higher-quality export (CRF 16, keyframe every 1s, single pass) to cut down YouTube glitches.

## 2026-12-16: Josh Jacobs top runs v1 (sent)
- Same ranking layout (list below the video). #5 Broncos TD, #4 Chiefs TD, #3 Seahawks long TD, #2 86-yd OT walk-off at Seattle (full 29s run), #1 blank, loops.
- New colors: white/silver title, orange-red "RUNS", gold subline, white numbers. Exported in one pass at CRF 16 with a keyframe every second.
- The user's clips had NO audio track, so the only sound is the whooshes. Offer a music bed if they want one.
- Overlay script: tp8/ov.py (scratchpad).

## 2026-12-19: "Best TE in the league" edit (McBride -> Bowers), waiting on clips
- Song: taken from the user's reference video (scratchpad bow/song.wav), 20s, ~96 BPM, beat drop at 5.27s.
- Plan: McBride 0-5.27s (setup text "YOU'RE THE BEST TIGHT END IN THE LEAGUE"), hard cut on the drop to Bowers 5.27-20s, cuts on beats (bow/beats.txt), with flashes, zoom punches, shake, grade and speed ramps.
- Need: 3-4 McBride clips and 12-15 Bowers clips, with audio and at full quality.
