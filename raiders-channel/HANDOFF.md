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

## 2026-12-19: "Best TE in the league" aura edit v1 (McBride -> Bowers), sent
- Song: Fancy (Iggy Azalea ft. Charli XCX), taken from the user's reference video (scratchpad bow/song.wav), 20s, ~96 BPM. Cuts sit on the onsets (librosa beat - 0.02s); the drop is at 5.25s.
- Layout copies the reference: square 1080x1080 video centred on a black 9:16 frame (y 420-1500). Small red "POV" over white Anton "YOU'RE THE BEST TIGHT END IN THE LEAGUE" with an RGB split that pulses on the beat, shown 0-5.25s only.
- McBride 0-5.25 (walk-up, helmet, end-zone catch vs Seahawks, celebration, McBRIDE 85 back). Drop: white flash, zoom punch and shake into Bowers: yell under the lights, nameplate, Chargers diving TD, Ravens, low angle, Falcons, Broncos (home), Chiefs leap, Denver sideline TD, run-out, BOWERS 89, helmet close-up. Loops back to the start.
- No replays: every clip was scene-cut checked; one moment per game. Left out: the Chargers end-zone angle (42-46s), the Jaguars multi-angle play (0-23s), the Rams clip (a block, not a catch) and the 1:13-1:30 Chiefs footage.
- Renderer: scratchpad te/render.py (OpenCV): sub-pixel zoom/pan, beat bumps, flashes, bloom, S-curve, split tone, radial chromatic aberration, vignette, grain. Exported at 60fps (the source is ~24fps film in a 60fps screen recording), CRF 16, 62 MB.
- Like/subscribe sticker at 15.35-17.10s (trimmed before its cursor-only tail), bottom-right.
- Source limit: the clips are 592px tall, so the square is a ~1.9x upscale. Grain and sharpening hide some of it.
- No on-screen end question (the aura format has none); the question is in the caption and pinned comment instead.
- v2 (2026-12-19): like/subscribe sticker removed at the user's request. Added the handle tag "@daily_raiderzzz" in the reference's "HD" style: small white Inter Display Medium Italic with an RGB split, centred at 73% of the square's height. It appears on the drop (5.25s), fades out 6.15-6.45. For aura edits, use the handle tag instead of the sticker.


## 2026-12-19: Jermod McCoy "POV: steal of the draft" edit v1 (sent)
- Facts checked: Raiders traded up for McCoy at No. 101 (Round 4) in the 2026 draft; he slid over knee concerns (Raiders.com, NFL.com, ABC7). He wore #3 at Tennessee (utsports.com roster).
- Song: National Treasures (Drake), from the user's Instagram music-picker recording (scratchpad mc/song_full.wav). That recording loops at ~30.5s; usable 0.8-30s. Edit uses song 0.81-14.51 (13.7s), starting on "Out in the six, I'm a national treasure".
- All Tennessee footage (user's 2 YouTube compilations). Intro 0-4.44s: 5 close-ups, cuts every ~0.93s, soft zoom-blur. Drop at 4.44s ("R.I.P. Kobe" line): flash/punch/shake + @daily_raiderzzz tag. Then Alabama leap, Vandy sideline dive, Oklahoma flip, shush, NC State hit, NC State punch-out, Florida breakup, helmet tap, Florida celebration. Zoom-blur and whip-pan transitions.
- Text: "POV / STEAL OF THE DRAFT" the whole time; "4TH ROUND. PICK 101." from 11.64s.
- Left out: a second angle of the Alabama breakup, repeat angles of the Vandy and NC State plays, and compilation A ~0:22-0:26 (a phone notification is visible).
- Renderer: scratchpad mc/render2.py. 60fps, CRF 16, 41 MB. No sticker.
- v2 (2026-12-19): "POV / STEAL OF THE DRAFT" now shows only for the first 1.88s (first 2 clips), at the user's request. Fixed clip 3 (Alabama sideline close-up): it now starts at 39.40s; 39.00 was still on a wide shot.

## 2026-12-19: Jermod McCoy "steal of the draft" v3 (rebuilt, sent)
- User feedback on v2: some coverage clips cut before he actually made the play. Wanted each play shown through the moment, celebrations shown celebrating, Tennessee first then Raiders, and better overall.
- New Raiders clips from the user: Broncos end-zone breakup and 49ers sideline breakup (from McCoy's own IG carousel, broadcast footage), plus a fan video of his Chargers INT, with the celebration (raidersunitedkingdom). I zoomed in on the jersey to confirm the Broncos defender is #28.
- Fact checked: his first NFL interception came Dec 13, 2026 vs the Chargers, a diving end-zone pick of Herbert (KLTV 12/14, Yahoo, Review-Journal, BVM Sports 12/17). His Raiders number is #28.
- Song 0.81-21.52 (20.7s), ending at the end of the "They hate me so much" line so it loops.
- Timeline (video seconds):
  - 0-3.7: intro close-ups (standing, black uniform, Alabama sideline, Florida stare). The POV line runs 0-1.88s.
  - 3.7-5.6: the ball in the air, then the drop lands as his hand reaches it vs Alabama (4.44). The @daily_raiderzzz tag shows on the drop.
  - Then the Tennessee plays, each through the finish:
    - Vandy diving INT, through the landing
    - Oklahoma breakup + flip
    - NC State hit, through the takedown
    - NC State punch-out at 1.4x (the source is ~16fps slow-mo), until the ball is on the ground
    - Florida leap at the sideline, running off
    - Florida celebration close-up
    - shush
  - 13.98: Raiders. Tunnel photo of #28 with a big flash, Broncos end-zone breakup (zoomed 2x) until the ball is loose, #28 walking off past the Broncos sideline, 49ers sideline breakup (1.7x zoom), Chargers INT + flip, then the celebration with the ball while the crowd goes up.
  - "4TH ROUND. PICK 101." from 19.09 (as he lands with the INT) to the end.
- New in the renderer: impact "hits" (flash/punch/shake) in the middle of a clip, on the actual catch/contact frame, lined up with a song onset. Per-source crops: a square from the IG carousel band (y 720-1505, x 0-1030), and a 540px column from the fan video.
- Shot boundaries checked with scdet. Every clip ends before the next angle/replay starts (e.g. Oklahoma replay at 55.84, Vandy at 31.49, NC State at 67.91).
- Renderer: scratchpad mc3/render3.py. 60fps, CRF 16, 69 MB. Cover = tunnel photo of #28 with POV text (McCoy_steal_v3_cover.jpg).
- v4 (2026-12-19), at the user's request: shorter, 15.6s (song 0.81-16.42, ends as the "charges like COVID" line finishes, so it loops back to the intro).
  - Removed 3 Tennessee clips: the NC State punch-out, the Florida leap and the Florida celebration.
  - Removed the Raiders tunnel still. The Broncos breakup now opens the Raiders section with the bigger flash.
  - Removed the "4TH ROUND. PICK 101." end text; the user puts that in the description. Ends on a plain clip: #28 holding the INT ball while the crowd goes up.
  - Order: intro close-ups -> Alabama drop -> Vandy INT -> Oklahoma flip -> NC State hit -> shush -> Broncos PBU -> #28 walk-off -> 49ers PBU -> Chargers INT -> celebration.
  - Renderer: scratchpad mc3/render4.py. 52 MB. The tunnel cover is not in the video anymore, so it is for the Instagram cover upload only.

## 2026-12-20: Jeanty -> Jacobs "the cool kids" (v1, sent)
- Reference from the user: an IG nostalgia edit set to "Cool Kids" by Echosmith (Kyren Williams, then Todd Gurley). The user's request: the same edit with Ashton Jeanty (#2, now) first, then Raiders-era Josh Jacobs (#28) from the chorus. Audio taken from the reference video, as with Bowers.
- Song 0.07-15.30 of the reference audio (15.2s). It ends right after "they seem to fit in", so it loops back to "yeah they're invincible". The switch to Jacobs lands at 7.80, on the chorus ("I wish that I could be like the cool kids"), with a big white flash.
- Copied from the reference:
  - square video on black
  - desaturated, contrasty, cool grade
  - motion-blur cuts
  - small lowercase italic lyric captions in the middle, built word by word. Key words in red: invincible, background, cool kids, fit in.
  - a small @daily_raiderzzz tag at the bottom of the square for the whole video, like the reference's maker tag. There is no separate drop tag and no sticker.
- Jeanty clips:
  - Broncos close-up by the 8:44 clock (the hook)
  - close angle of the 3rd-and-3 run behind his blockers. The wide angle of that run is NOT used.
  - Seahawks run
  - Jets run
  - Jets celebration with #89
  - Broncos TD run past the diving defender, then into the end zone
- Jacobs clips:
  - Seahawks OT walk-off, the close sideline shot (live)
  - Chiefs broken tackle
  - Broncos run past #31 into the end zone
  - Seahawks long TD: the sideline run, then the close-up crossing the goal line and the "JACOBS 28" celebration (the end shot)
- No replay of the same play from another angle.
- Lyric timings from faster-whisper (small model) word stamps on jj/ref.wav (saved in jj/words.txt).
- Renderer: scratchpad jj/render_cool.py (= head.py + _trans.py + _helpers.py + tail.py). 60fps, CRF 16, 70 MB, -11.2 LUFS. Cover: Jeanty_to_Jacobs_cover.jpg, a split with Jeanty on top, Jacobs below, and "the cool kids" across the seam.
- Known nit: the first caption word fades in over the first 3 frames.
- v2 (2026-12-20), at the user's request: cut the first 0.30s. The reference audio has 0.00-0.31s of leftover sound from before the song, then silence until the drum + "Yeah" at ~0.40. Now video frame 18 on, audio from 0.37, so it opens on the drum hit and on a clean #2 helmet frame. 14.93s, 69 MB.

## 2026-12-21: "Raiders young stars" narrated with Chatterbox (v1, sent)
- The user sent their own 45s video: a stat card for Mendoza, Jeanty, Bowers and McCoy ("all 24 or younger"), then one clip each from the Dec 20, 2026 Broncos game, then "Who's the best of the four?". They asked for narration by a realistic 20-30-year-old fan voice, using open-source Chatterbox (no ElevenLabs).
- Fact check (all Dec 20-21, 2026 sources: Las Vegas Sun, KLTV 12/21, Athlon, NBC Sports PFT, raiders.com recap, Silver and Black Pride). Broncos 31, Raiders 30. Mendoza: 224 passing yards, 2 TD, a 56-yard TD run, 70 rushing yards. Jeanty: 4 catches, 86 yards, TD (the shovel pass in the clip). Bowers: 9 catches, 110 yards. McCoy: 2 INTs off Bo Nix, both led to Raiders field goals (KLTV). Ages: Bowers born 12/13/2002 (24), Jeanty 12/2/2003 (23), Mendoza 10/1/2003 (23), McCoy 8/16/2005 (21).
- Script and placement (video seconds):
  - 0.15 "The Raiders' future is already here, and none of them are over twenty-four."
  - 4.6 "Fernando Mendoza threw for two twenty-four and two scores. But watch this. Third and two, Broncos up four, and the rookie keeps it."
  - 12.9 "Fifty-six yards, all the way to the house." The broadcast TD call (16.2) is left in the gap.
  - 18.6 "Then Ashton Jeanty on the shovel pass. Four catches, eighty-six yards, and the touchdown."
  - 25.65 "Brock Bowers? Nine catches, a hundred and ten yards. Linebackers can't run with him, and safeties can't bring him down."
  - 35.85 "And the rookie corner, Jermod McCoy, picked off Bo Nix twice. Both turned into points." "picked off" lands on the INT.
  - 42.75 "So who's the best of the four?" (matches the end text, loops)
- Voice: the default Chatterbox voice reads as higher/feminine (F0 ~163 Hz). I used Kokoro's synthetic am_michael voice (an open voice pack, not a real person) as the reference clip and cloned it with Chatterbox: exaggeration 0.55-0.7, cfg_weight 0.45, seed 11 (seed 21 for the L1/L4/L5 retakes). F0 ~125 Hz. Every line was checked with whisper. Spell Jeanty "Jeen-tee" and write "Raiders future" with no apostrophe, or the model mumbles them.
- Mix: the voice is EQ'd and compressed. The game commentary stays, sidechain-ducked about 15 dB under the voice (threshold 0.05, ratio 3), so the crowd and the calls come back between lines. -13.4 LUFS. The video stream is copied untouched. File: Raiders_young_stars_narrated.mp4.
- Rebuilding the tools (the scratchpad is temporary):
  - python3.13 venv; torch 2.6.0 + torchaudio from PyPI (download.pytorch.org is blocked)
  - chatterbox-tts 0.1.7 --no-deps + its deps (skip gradio/pykakasi/spacy-pkuseg)
  - setuptools<81 (perth watermarker needs pkg_resources)
  - kokoro 0.9.4 + misaki 0.9.4 with --ignore-requires-python, spacy 3.8 + en_core_web_sm
  - Hugging Face downloads work
  - Speed: ~5x realtime on 4 CPU cores
- v2 (2026-12-21), user feedback: Jeanty is pronounced "gen-tee", the opening should be more baity, and the Kokoro-cloned voice sounded too AI.
  - Switched to Chatterbox's own built-in voice: no reference clip, exaggeration 0.5-0.55, cfg 0.45. Read calmly it is male (F0 ~125-140 Hz). My first test read it hyped at 163 Hz and I wrongly called it feminine. The Turbo model's built-in voice IS female (~209 Hz); don't use it for this.
  - New opener: "The Raiders have the best young core in the NFL. Prove me wrong in the comments." Jeanty is written "Jen-tee" (whisper hears "Genti").
  - Chosen takes: lines2 L1_s17, L2_s17, L3b_s5, L4_s17, L5_s5, L6_s5, L7_s5.
  - New timing, cued to the plays:
    - "touchdown" lands as Jeanty reaches the end zone (24.4)
    - Bowers starts at 27.4, so the broadcast line "one of the best tight ends in football, without a doubt" plays in the gap
    - "picked off" lands on the INT (38.8)
    - the broadcast's "one man to beat" and the TD call ("miracle") play in the gaps
  - Lighter compression and a faint room echo, so the voice sounds less studio-dry. -14.2 LUFS. File: Raiders_young_stars_narrated_v2.mp4.
  - The most realistic option left: clone a 15-30s clip of the user's own voice (or a friend's, with their OK).

## 2026-12-22: "Mark my words" Super Bowl prediction (v1, sent)
- The user picked the "save this / prediction" format and asked for: "Mark my words, the Raiders are winning a Super Bowl with this core", then explain how good they are, like the young-stars narration.
- Built on the user's young-stars video, restyled so it isn't a straight repost:
  - The old top text is blacked out and replaced with the user's white-box style: "Mark my words 🏆 / Raiders win a Super Bowl / with this core", plus a small gray "DEC 2026 PREDICTION" tag (the receipt).
  - Word-by-word narration captions in the empty bottom space (y 1620): uppercase Inter ExtraBold, the active word in yellow. Name pairs stay together; captions are capped at 940px wide.
  - From 42.3s it cuts back to the four-player card (held) for the closer, so it ends on the card and loops to the card.
  - The stat cards are kept from the user's video.
- Narration (Chatterbox built-in voice):
  - opener N1 (lines3/N1_s17): "Mark my words. The Raiders are winning a Super Bowl with this core."
  - the explanation lines from narration v2: L2_s17, L3b_s5, L4_s17, L5_s5, L6_s5, at the same times (keeps "touchdown" and "picked off" on the plays)
  - closer: N7a_s29 "And none of them are over twenty-four." at 42.35, then N7b_s5 "Screenshot this. When they lift that trophy, I want my flowers. Tell me I'm wrong." at 45.0
- Game audio ducked as before and faded out at the cut to the card, so the closer is voice only. 49.6s, -14.1 LUFS, 30 MB.
- Renderer: scratchpad sb/render_sb.py (words.json comes from sb/words.py: whisper word stamps with name spelling fixes). File: Raiders_SuperBowl_prediction.mp4.

## 2026-12-22: Talking mascots, 3 options (sent, waiting for the user's pick)
- Why: the user liked a face-cam creator reel (a person talking over the stat card, giving opinions, comparisons and team needs). They asked if an animated mascot in the corner would be weird, then asked for "a few different animated people": a Raiders-style mascot, a normal guy, and one of my choice.
- All three are original drawings. No team logo, shield, helmet, eyepatch or crossed swords. Keep it that way: this is a fan page.
  1. The Captain: old pirate captain, football pin on the hat, raises a hook. Voice: Chatterbox built-in, pitched to 0.88, bass boost.
  2. The Regular Guy: curly hair, stubble, black hoodie, points a finger. Voice: Chatterbox built-in, no pitch change.
  3. Bones: skeleton superfan, spiked shoulder pads, #1 foam finger. Voice: pitched to 0.94 with a short hollow echo.
- Sample: Mascot_options.mp4 (14.0s, 1080x1920, 60fps, ~-15.6 LUFS). Lineup picture: mascots/lineup.png.
- Layout: header y 172, footage y 345-1155, character bottom-left under the footage, captions to its right. Everything sits higher than in the prediction video so the app's username and caption don't cover it.
- Rebuild (code in mascots/):
  1. timing.py: whisper word times. Run with the system python3.
  2. A spec json per line: wav, words, timing, hits (punch words), arm (raise times), seed, out.
  3. lips.py: words -> phonemes (misaki) -> mouth shapes, plus blinks, brows and head motion at 30fps. Run in the Chatterbox venv. Add new player names to LEX.
  4. shoot.js: renders transparent PNG frames with Playwright. page.html needs Anton.ttf next to it (foam finger text).
  5. SRC=<video> compose.py: footage + character + captions. Expects frames in fr_<name>/ and <name>_track.json.
- Facts in the lines were already checked for the earlier videos (McCoy 4th-round pick, 2 INTs off Bo Nix). "Three-down weapon" and the Super Bowl call are opinion.
- Next: the user picks one (or asks for changes), then build the full take in the reference style. The script was already sent in chat.

## 2026-12-22: Regular Guy host video v1 (sent)
- The user picked the Regular Guy: "Use the regular guy but still start with the stat sheets". File: Raiders_host_v1.mp4 (44.2s, 1080x1920, 60fps, -14.2 LUFS, 36 MB) plus Raiders_host_cover.jpg.
- Structure:
  - 0-7.35: opens on the user's four-player stat sheet, guy underneath. "AGE 23/23/24/21" tags pop in on "not one of them is over twenty-four".
  - 7.35: Bowers. 14.25: Jeanty. 20.65: Mendoza. 30.45: McCoy. Each player's stat row is pinned above his clip. Tracking zoom ~1.4x so the players aren't specks.
  - 37.75-44.2: back to the stat sheet. "WHAT'S MISSING: a true WR1 / fix the O-line / fix the D-line", then "Tell me I'm wrong", which loops into "Mark my words".
- "Fourth-round pick" lands on the frame of McCoy's INT. The guy goes quiet and looks up at the play for the broadcast calls. The @daily_raiderzzz tag shows on "Follow".
- Facts checked 2026-12-22:
  - Jeanty vs Broncos: 125 scrimmage yds (39 rush + 86 rec), 1 TD (CBS, NBC, Yahoo). Matches the stat sheet.
  - Jeanty 688 receiving yds leads all RBs; McCaffrey second with 663 (Yahoo, StatMuse; 550 before Week 15 + 113 vs the Chargers). TRUE THROUGH WEEK 15 ONLY. Re-check before reusing.
  - "Best tight end", "three-down weapon" and the Super Bowl call are opinion.
- Rebuild (mascots/, with SRC set): mkplan.py (timeline, captions, audio mix) -> timing.py -> mkspec.py -> lips.py -> shoot.js in 4 parts -> host.py "video k/4" in 4 parts -> concat + loudnorm.
- Voice takes (Chatterbox built-in): N1_s17, H2_s17, H3_s17, G_s29, H4d_s17, H5_s29, B2_s5 (cut to start at "Jermod"), H7_s17, H8_s29, H9_s17.
- Known: Bones' tallest spike clips at the top of his frame when he bounces. Fix the viewBox in chars.js if he gets used.

### v2 of the Regular Guy host video: new hook (sent 2026-12-22)
- User: "Needs a much better and snappy hook". v1 took 3.7s to finish the claim and 7.35s to reach the first play.
- New hook: "The 5-9 Raiders are winning a Super Bowl. Don't laugh. Nobody on this list is over twenty-four." Claim done by ~2.2s, first play at 4.68s. Total 41.5s, -14.4 LUFS. Files: Raiders_host_v2.mp4, Raiders_host_cover_v2.jpg.
- Visuals: the stat sheet is still frame 1 (punch-in), the guy is big and centered, "5-9" slams at 0.20, the trophy + "SUPER BOWL" at 1.46, face punch-in on "DON'T LAUGH" at 2.28, ages fire 0.17s apart from 3.08. Thump on the first two slams, whoosh at the start and on cuts.
- "Mark my words" is no longer spoken. The headline on the first and last screens is now "The 5-9 Raiders will win a Super Bowl with this core".
- 5-9 checked: 5-8 on the game's scoreboard plus the 31-30 loss on Dec 20 (recaps say 5-9). ONLY TRUE UNTIL THE NEXT GAME (vs Titans). Re-check before reusing.
- Everything after the hook is v1, moved up 2.67s. Hook takes, trims and hit times are in mascots/hook.json; big close-up frames come from shoot.js at 900px into fr_big/.

## 2026-12-25: "Mendoza > Bo Nix" rage-bait short v1 (sent)
- Files: Mendoza_vs_Nix_v1.mp4 (18.8s, 1080x1920, 60fps, -14.6 LUFS, 17.7 MB) and Mendoza_vs_Nix_cover.jpg.
- The user wants takes that annoy rival fans but that Raiders fans agree with. One player, one play: the live 3rd-and-2, 56-yard TD run, uncut from the snap.
- Script (Chatterbox built-in voice, exaggeration .65-.75, cfg .42, HF_HUB_OFFLINE=1):
  - M1 seed 67 "I'd take Mendoza over Bo Nix. Today."
  - M2 seed 67 "He's a rookie. Third and two. Watch this."
  - M3 seed 17 "Broncos fans, be honest. Does Nix score here?"
  - M4 seed 29 "Yeah, he threw the pick. Yeah, you won. And?"
- Timeline: stat row + "MENDOZA > BO NIX" slams 0-2.17; the play 2.17-15.5; question at 9.97, right after the broadcast's "one man to beat"; freeze on the end zone 15.5-18.8 with "HE THREW THE PICK / YOU WON / AND?"; loops into the first line.
- When he is quiet, the announcer's calls are captioned in silver with quote marks. "TOUCHDOWN!" is our own label, so no quote marks (whisper hears "miracle" there).
- Facts (Dec 20 game, Broncos 31-30): Mendoza 17/24, 224 yds, 2 TD, 1 INT, 70 rush yds and the 56-yd TD. Nix 30/42, 326 yds, 3 TD, 2 INT. Nix had the bigger passing day, so the take is framed as opinion and the video concedes the pick and the loss. No Nix numbers on screen. Both QBs listed healthy on Dec 25.
- Rebuild (mascots/, SRC set): takes in ../cb/lines6 -> timing.py tm.json -> nixplan.py 67 67 17 29 -> lips.py nix_spec.json -> shoot.js at 560 (fr_nix) and 900 (fr_nixbig) -> nix.py "video k/4" x4 -> concat + loudnorm.
- Next: compare its retention with host v2 after 48h.

### v2 of Mendoza > Bo Nix (sent 2026-12-25)
- User: too much quiet time while Mendoza runs; wanted lines like "look at him break tackles, there aren't many QBs that can do that". File: Mendoza_vs_Nix_v2.mp4 (18.8s, -14.3 LUFS). Same cover.
- Added: 5.22 "Look at him break tackles." (as the first defender dives), 6.86 "There aren't many quarterbacks that can do that.", 10.18 "And he's still on his feet!" (the stumble). The Nix question moved to 11.62. He is quiet only for the broadcast's "one man to beat" (~9-10s) and the TD call (~14-15.5s). Longest gap is 1.5s; it was 5.5s in v1.
- Takes, in order: nixplan.py M1_s67 M2_s67 R2c_s17 R3_s17 R4_s17 M3_s17 M4_s29. R2c is exaggeration .45, R3 .6, R4 .7, all seed 17.

### v3 of Mendoza > Bo Nix: new ending (sent 2026-12-25)
- User: drop "Yeah, he threw the pick. Yeah, you won. And?" and say "The Broncos might have won, but the Raiders have the better QB". File: Mendoza_vs_Nix_v3.mp4 (18.4s, -14.2 LUFS). Same cover.
- Ending line: 15.54, take E2_s67 (exaggeration .6). On screen: "BRONCOS / MIGHT HAVE WON", then "RAIDERS HAVE THE / BETTER QB". It loops into "I'd take Mendoza over Bo Nix."
- The frozen end frame is gone. The ending plays the celebration in slow motion (teammates pick him up, the ref signals TD). The source cuts to the next play at 18.18, so 18.12 is the last usable frame.
- slow.mp4 must exist next to nix.py: ffmpeg -ss 17.35 -t 0.77 -i $SRC -vf "crop=1080:810:0:504,mpdecimate,setpts=4.6*(PTS-STARTPTS),minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:vsbmc=1" -an -c:v libx264 -crf 10 -g 1 -pix_fmt yuv420p slow.mp4
- Takes, in order: nixplan.py M1_s67 M2_s67 R2c_s17 R3_s17 R4_s17 M3_s17 E2_s67.

## 2026-12-27: "Every Physical Advantage in the NFL, Ranked" v1 (for the user's separate NFL YouTube account)
- User: "write the script and use chatterbox as the voice and edit like the one I sent you and make the MMA video but for the nfl". Reference: the UFC "every physical advantage" video. Same idea and look, our own wording. They have 60 subs and don't want copyright or monetization warnings for now; tools must stay free.
- This is NOT the Raiders page: no Regular Guy, no @daily_raiderzzz tag.
- File: NFL_Physical_Advantages_v1.mp4 (2:51, 1920x1080, 60fps, -14.8 LUFS, 51 MB) plus NFL_Physical_Advantages_thumb.jpg ("SIZE or SPEED?").
- Order, 8 to 1: big hands (Burrow, Mahomes), long arms (Campbell, Garrett), height (Evans), jumping (Jefferson), size and strength (Henry, Mailata), flexibility (Von Miller), explosiveness (Barkley, Garrett), speed (Hill; John Ross as the counterexample). Ends on "if you think size beats speed, tell me why".
- Look: near-white background, Montserrat Black in black and red, words slide up exactly when he says them, tilted photo cards with caption pills, cutout players for the section titles, hand-drawn red circles. New visual every ~2.25s (76 shots). The reference has no music, so this has none: voice plus quiet whooshes.
- Facts checked 2026-12-27. The ones that can go out of date: Garrett's 23 sacks is the record (2025 season), Hill's 23.24 mph is the fastest ball carrier since tracking began in 2016, Mahomes has 3 rings. Garrett was traded to the Rams in June 2026 and Evans is now a 49er: the script says "last season" and names no current team.
- Campbell's 14 pressures is Next Gen Stats' count (most in a game in 2025).
- Rebuild (code in ranked/):
  1. lines.json = script (key, text, exaggeration). gen.py SEED records it with Chatterbox (~7x real time per process, two at most).
  2. words.py = word times; pick.json = which seed per line. Used: seed 17 for I1-E3 and 67 for the rest, except A3 67, B2 5, D3 29, E1 5, E2 5, F3 29.
  3. yt.py / yt2.py = still pictures (video covers and stored frames) by topic; cutout2.py + clean.py = background removal (IS-Net, Apache-2.0, from Hugging Face).
  4. plan.py = every shot, timed to a word with at('A3','exactly'). eng.py = drawing. Font: npm @fontsource/montserrat, converted to ttf.
  5. render.py fake/stills = contact sheets; render.py info; mix.py; render.py video K 4 in 4 parts; concat; loudnorm. thumb.py = thumbnail.
- Pictures are not in the repo (it is public).
- Next: first-day retention graph and click rate from YouTube Studio. Same engine works for other lists; only lines.json and plan.py change.

## 2026-12-27 (later): NFL video v2 in progress, voice first
- User on v1: voice is "a little to giddy and fast"; the first 30 seconds matter most, so really hook people; wants smooth narration with some emotion like the MMA video. The "no 11labs" rule is lifted for this video: use ElevenLabs, and get the audio approved BEFORE rebuilding the picture.
- Measured: MMA narrator 114 Hz, 205 words/min, long connected sentences. v1 was 129 Hz, 216 words/min, short choppy sentences. So v2 needs a rewritten script with longer sentences, not only a new voice.
- ElevenLabs works from here (model eleven_v3, 1 credit per character). Free accounts can only use the built-in voices through the API. Samples sent: Brian, Chris, Adam, Eric (Voice_samples.mp4). ElevenLabs allows one free account per person, so use one account only, no rotating.
- v2 plan: hook built on size vs speed, play breakdowns in steps (Von Miller strip sack, Jefferson's 4th and 18, Barkley's hurdle), fewer text-only screens, sharper pictures. More frames of those plays are listed in yt_c.json (work folder, not in the repo).
- The MMA video has no AI pictures: only photos, cutouts, words, arrows and circles. Use AI images only where a photo can't show the point, and drop them if they look fake.
- 2026-12-27: new ElevenLabs key works (10,000 credits a month; about 1,950 used on samples). Script v2 is in ranked/script_v2.md. The new opening was recorded with Chris, Brian and Will. Chris measured closest to the MMA narrator (113 Hz, 180 words/min vs 114 Hz). Waiting for the user's voice pick before recording the rest.
- New facts in v2, checked: Sirianni's quote on Barkley ("I think he's the only one in the world that can do that"), Evans tied Rice for most straight 1,000-yard seasons, Sports Info Solutions found zero correlation between hand size and passing value, SI says a safety had two hands on the Jefferson ball, Miller's second strip sack came in the 4th quarter.

## 2026-12-27 (evening): NFL video v2, vertical Short (sent)
- The user picked LIAM as the voice and pasted vidIQ feedback on v1: last line garbled, all ranks look the same, open on the hurdle, #1 needs a moment where speed changed a game. They asked for a 9:16 Short under 3:00, dark high-contrast look, rank ladder always visible, stat graphics, a music drop before "Speed", and an end card with the question.
- File: NFL_Ranked_Short.mp4 (1080x1920, 60fps, 2:57.7, -14 LUFS) plus NFL_Ranked_Short_cover.jpg ("HE'S ONLY #2"). The script used is ranked/v2/script.json; script_v2.md (5 minute version) is superseded.
- YouTube blocks any Short over 1 minute that gets a Content ID claim, so there is no TV footage and no licensed music: stills moved in two layers, own graphics, own music.
- Build (code in ranked/v2/):
  1. rec.py KEY = record a section with ElevenLabs (key is added by the environment, never in the code). voice.py = tighten pauses, speed 1.14x, 0.85s silence before "speed.", writes voice.wav + words.json.
  2. photos.py = which still and crop each name means (pick.json has the file names). prep.py = upscale (Real-ESRGAN general x4v3, BSD-3), cut out the player (IS-Net), save mask.
  3. veng.py = engine (photo with the player moving in front of the background, cutouts, text, counters). gfx.py = stat graphics. plan.py = all 94 shots, each timed to a spoken word with w(section, word, nth).
  4. render.py sheet A B .7 = contact sheet of shots; render.py part A B out.mp4 = frames A to B. Run 4 parts at once, then concat.
  5. music.py = soundtrack made from scratch (no samples). mix.py = voice + ducked music + soft whooshes on cuts. cover.py = cover.
- Safe zones used: main text x 110-910, y 180-1480. The bottom 400 px and the right edge are covered by the Shorts buttons.
- Trimmed from vidIQ's script for time: "bigger target / longer legs", "the play didn't even count", "the defense backs up". Added on-screen: Evans' yards for all 11 seasons (StatMuse, Buccaneers.com, Fox Sports).
- Photos and audio are not in the repo (it is public).
- Next: ask for the retention graph after a day or two. Look at 0-3s, the #8 section, and whether people stay for the drop at 2:19.

## 2026-12-27 (night): FORMAT CORRECTION from the user
- The NFL ranked video is supposed to be a LONG-FORM YouTube video, about 8 minutes, 16:9, like the MMA reference (which runs about 8 minutes). The 2:57 vertical Short was the wrong format: it followed the "9:16, under 3:00" line in the pasted vidIQ notes. Those notes also said to change that line for long-form, and it was not checked with the user.
- v1 (2:51) was also far shorter than the reference.
- Offered, waiting for the user's go: 8-minute 16:9 version. Keep Liam, the dark look, the rank ladder, the stat graphics and the drop before "speed". Drop the 1.14x speed-up that was only there to fit 3:00.
- Voice budget (estimate): about 4,470 ElevenLabs credits left, and about 4,800 more characters needed at natural pace if the existing takes are reused. Little or no room for retakes. One account only.

## 2026-12-27 (late): NFL video v3, the 8-minute 16:9 version
- The user said "make it" and pasted vidIQ's long-form prompt (16:9, 8-to-1 order, dark look, rank ladder, stat graphics held long enough to read, music drop before "Speed", 8 second end screen).
- File: NFL_Ranked_8min.mp4 (1920x1080, 60fps, 8:05.7). Thumbnails: NFL_Ranked_8min_thumbnail_A.jpg ("ONLY #2") and _B.jpg ("SIZE OR SPEED #1?"). Posting text with chapters: ranked/v3/POST.md.
- Voice: same ElevenLabs voice (Liam) at natural pace. new.json = the lines recorded for this version, words.json = every word with its time. About 1,000 credits left this month on the one account.
- Code in ranked/v3/ (built on v2): photos.py + prep.py = 132 widescreen stills. port.py turns v2's engine into veng.py. gfx.py and gfx2.py = stat graphics. plan.py = 203 shots tied to spoken words. render.py = ladder, captions, transitions. go.sh renders 4 parts at once. music.py + mix.py = soundtrack and mix. cover.py = thumbnails.
- It is moving stills and drawn graphics, not game clips (YouTube downloads don't work from here). No game audio.
- Section starts: 0:00 intro, 0:28 #8, 1:17 #7, 2:11 #6, 2:48 #5, 3:41 #4, 4:36 #3, 5:29 #2, 6:11 #1, 7:51 question, 7:57 end screen.
- The end screen needs the video and subscribe button added in YouTube Studio.
- Next: ask for the retention graph after 2-3 days. Compare the drop at each title card, and check whether people reach 6:11.

## STANDING RULE from the user (2026-12-27): like and subscribe lines
- Every narrated video from now on says "If you're enjoying this, like and subscribe" (or close to it) in TWO places: once at 60-75% of the runtime, and once at the end.
- Write both lines into the script before recording, so nothing has to be re-timed later. Put the middle one between two sections or stories, never in the middle of a play.
- Shorts (15-25s), planned unless the user says otherwise: on-screen text at 60-75%, short spoken line at the end.
- Added to the 8-minute NFL video after the user said "okay add it": NFL_Ranked_8min_v2.mp4 (8:09.5). Middle line at 5:29 (67%), after #3 and before #2, with LIKE and SUBSCRIBE buttons pressed on the spoken words. End line over the end screen at 8:01. Everything before 5:29 is unchanged. New section starts: 5:32 #2, 6:15 #1, 7:55 question, 8:01 end screen.
- likesub() in gfx2.py draws the buttons, reuse it. go2.sh FRAME renders only from that frame on (cut the old part at a keyframe, then concat).
- Six Short ideas came out of the long video. The user asked for the 3 best and set the format (next section). Unused: Hill's run that didn't count, Jefferson's catch, Wasp, Pickett.

## Three Shorts that push the 8-minute video (2026-12-27, delivered)
- FORMAT the user asked for: the hook IS the story, boom, then "that's only the 4th biggest physical advantage", then "watch the full video to see the rest". Try different versions of that tease.
- Files: Short_1_Saquon (0:22, "only the second biggest"), Short_2_Mailata (0:26, "only the fourth biggest, guess what beat it"), Short_3_Metcalf (0:26, "not even the fastest guy on my list, that guy's run didn't even count"). Each has a cover. Packages in ranked/shorts/POST.md.
- Wasp was swapped out: it is about speed, which is #1, so it would spoil the long video. Never name #1 in a Short.
- Like/subscribe: buttons on screen at about 65-75%, spoken line at the end, buttons pressed on the words.
- Code: ranked/shorts/. SK=B|J|M picks the Short. voice.py reuses Liam's lines from the long video (v3/voice.wav + words.json) and only the new hooks/teases were recorded. go.sh B J M renders in about 2 minutes, chk.sh NAME checks a finished file.
- ElevenLabs free plan: only 2 requests at the same time. By my own count about 300 credits are left this month.
- Next: ask how each Short did after 2 days (viewed vs swiped away, and how many people went on to the long video), then make more in the version that worked best.

## YouTube stats and posting setup (2026-12-30, in progress)
- The user asked for this, so it is an exception to "no connectors". Free only. NFL channel only.
- Stats first: analytics/Code.gs + analytics/appsscript.json go in a Google Sheet the user owns (Extensions > Apps Script). Read-only on YouTube, runs daily, fills the tabs Videos, Traffic, Retention, Daily, Status. Claude reads the sheet with the Google Sheets connection. Tested with fake data only, not on the real channel yet.
- Check the Status tab first: right channel name, and any "Not available" lines. If it picks the wrong channel (brand account problem), stop and fix that first. Never put the sheet link or ID in this public repo.
- "Viewed vs. swiped away" is not collected, so ask for a screenshot.
- Posting second: Metricool (free plan about 20 posts a month) can upload as Unlisted, then the user makes it public. Our own uploader would be locked to private by YouTube. Never upload without the user's OK for that video.
- Long video at about 2 days 4 h: 49 impressions, 4 views, 36 s average, 100% browse. No Shorts were posted before then. The user said they would post Saquon by hand.
- WORKING (2026-12-30): the script ran on the right channel and Claude can read the sheet (the user shared it with the account Claude uses). It refreshes about 8am Pacific. Impressions and click rate are not supported by this API, so ask for screenshots of those and of "viewed vs. swiped away".
- Baseline from the sheet: the 30-day challenge Shorts (Nov 15 to Dec 16) got 32,623 views, median about 1,130, best 1,498, 29 of 30 over 750, almost all from the Shorts feed. They gained 42 subs, 27 of them in the first 10 days. Median watched 61%. So the channel is NOT dead or shadow banned. Nothing broke out past 1,500.
- Three older long videos (now private) got 12, 42 and 13 views. Long videos have never been pushed on this channel. No uploads Dec 17 to 26.
- Judge Saquon, Mailata and Metcalf against about 1,130 views and 61% watched. Then look at whether the long video gains views from them.
- Day 27 lost over half its viewers between about 5 and 11 seconds. Check that window on every Short.
- Metricool is connected to the right channel (free plan). It needs a public link to the video file. GitHub releases are blocked for this session, and the user said NO to committing video files to this public repo (a copy stays in the history). Never do that. The user posts by hand for now. Saquon was not up as of 2026-12-30 01:14 UTC.
- Untested option: the user links Google Drive inside Metricool, puts the video in Drive and shares the link. That is about as much work as uploading by hand.

## Jeanty "They called him a bust" Reel for the Raiders Instagram (2026-12-30, script drafted, not built)
- User's idea: people said Jeanty was a bust, look at him now, stat cards since the Cleveland game, 7th in total yards.
- Checked totals: Browns 42 rush + 66 rec = 108, Chargers 54+29 = 83, Broncos 39+86 = 125 (1 receiving TD), Titans 101+56 = 157 (1 rushing TD). 473 in 4 games. Season 1,439 total yards (695 rush, 744 rec), 7th in the NFL on StatMuse. Broke Marcus Allen's 43-year-old Raiders record for total yards in a player's first two seasons (2,760). RE-CHECK the rank after Jan 3 (at Arizona). Say "total yards", never just "yards".
- Script (~20s): "They called Ashton Jeanty a bust. Look at him now. Last four games. 108 yards. 83. 125. 157. That's seventh in the whole NFL in total yards. And he just broke a Marcus Allen record that stood for 43 years. So who's still calling him a bust? If you never doubted him, like and follow."
- CLIPS: public X posts download in 1080p with yt-dlp and no login (user approved x.com, api.x.com, video.twimg.com on 2026-12-30). Find posts with a web search limited to x.com, or the user pastes links. Posts from the NFL account are the cleanest. NFL Plus and ESPN Aus posts failed.
- Already found (post IDs): Miami TD 2099250879039713588, Rams sideline catch 2114475459605942773 (second half is a replay), Rams TD 2114492709000102117, Seahawks catch and run 2122113545580249133, Denver 68-yard TD 2124635264018772035 (no scoreboard) or 2124635137446957245 (scoreboard), mic'd up version 2124983148551209008 (burned-in captions).
- Still missing: anything from the last four games (Titans TD run, Broncos 20-yard shovel pass TD, Browns catch). Never put older clips under those games' stat cards.
- FOUND (2026-12-30): Titans 7-yard TD run = NFL post 2137304789293961325 (7.0s). Broncos 20-yard shovel pass TD = NFL post 2134783057052000716 (14.3s). Both 1080p, live angle. Browns 31-yard screen catch not found, so use a stat card only for the Browns and Chargers games.

## Automatic clip finder: clips/clips.py (2026-12-30)
- Yahoo Sports live blogs embed the NFL's and Raiders' own X posts. clips.py reads the blog pages, lists every post with its text, downloads the matches in 1080p and makes sheet.jpg. Find the blog with a web search limited to sports.yahoo.com ("Raiders vs X live updates Week N").
- Needs yt-dlp, ffmpeg and Pillow, plus these hosts, all approved by the user: x.com, api.x.com, video.twimg.com, sports.yahoo.com, t.co.
- It only finds plays that were posted, and only gives what the post shows. Check the sheet for replays before cutting.
- Turned down: Apify/Dumpling (they get around YouTube's block) and NFL.com (the tool poses as the NFL's own player). Next Raiders game: Jan 3 at Arizona.

## Jeanty Reel built (2026-12-30), waiting for the user to post
- Files in jeanty/: rec.py (voice), interp.py + segs.txt (30 to 60 fps), snd.py then fixw.py (sound, word times), ed.py (picture; needs veng/gfx/gs and the Montserrat fonts from the NFL Shorts engine). Clips come from clips/clips.py and the X post IDs above. POST.md is the package.
- Voice: Liam, 192 credits. That used up this month's free ElevenLabs credits (1 left). Use Chatterbox until they reset.
- Script: "You guys said Jeanty was a bust. Look at him now. Last 4 games? 108. 83. 125. 157. 7th in the NFL in total yards. And he broke a 43 year old Marcus Allen record. Still a bust? Like and follow."

## Saquon Short, first numbers (2026-12-29, about 3.5 hours after posting, user screenshot)
- About 1k views (user), 581 engaged views, 53.1% stayed / 46.9% swiped, 0:15 average of 22.1s (about 68%), 12 likes, 0 shares. Growth went flat after about 2 hours.
- Read: views are in the channel's normal range (median about 1,130), so no sign of an account block. Those who stay watch well; the opening loses nearly half. Possible cause, not proven: it opens on a still photo.
- Next: hold Mailata and Metcalf until their first 2 seconds use real footage (try X). Still need the brother's stayed/swiped number.
- 2026-12-30, the 1k ceiling (user's point, and the data backs it): across the 30 "Day" Shorts, the 8 best watched (72-133%) had a median of 1,181 views and the 8 worst (40-48%) had 1,191. Correlation of % watched with views is 0.23. Two of the NBA Shorts reached 1,241 and 1,300. So better watch time has NOT bought more views here. No video ever had more than 68% engaged views. Not settled: failing the swipe test every time, or a channel-level limit. Next check: stayed/swiped for Day 16 (133% watched) and Day 29 (115%). If they are 70%+, test a new channel. Don't tell the user that better retention alone will fix it.
- 2026-12-30, stayed to watch (from the user): Day 29 = 51% (1,243 views), Day 16 = 68% (1,228 views, 133% watched). A 17-point gap made no difference to views, so the evidence now leans to a channel-level ceiling (two videos, not proof). Recommended: a new-channel test with 5-10 Shorts, success = several well past 1,500. Mailata and Metcalf tell people to watch the full video, so the 8-minute video must be on the new channel first. Waiting for the user's go-ahead.
- 2026-12-30, UPDATE: new-channel plan paused. The user has a second channel with the same ceiling (one video reached 2k, with better stats). The brother's soccer channel also stalls just past 1k, then gets a second and sometimes third surge to 7-20k, with stats sometimes better, sometimes worse. So a fresh channel alone is not the likely fix. Next: compare the brother's channel, the second channel and the 2k video (topic, length, format, sound, when the surge starts). Possible test after that: 3 new soccer Shorts in the brother's style on the second channel.
- 2026-12-30, the difference after the 1k stop (from the user): his Shorts stop near 1.1k, get 2-3 views an hour for a few hours, then die. The brother's stop near 1.3-1.5k, keep getting 50-100 an hour, and with good stats get a big push 10-12 hours later (up to 1,000 an hour). So the number to watch is views per hour in hours 3-10 after posting: 50+ means YouTube is still showing it. This gives a same-day answer for any test. Proposed test: 3 new soccer Shorts in the brother's style on the second channel.
- 2026-12-30: the user already tried a different format (animation) on the channel and hit the same ceiling; the old NBA Shorts did too. So format is unlikely to be the cause. "Trust score": YouTube publishes no such thing (the pages about it mostly sell checkers). The nearest real thing is "channel history", which YouTube Help ties to feature access only, not to reach. Green checks mean no strikes or claims; they don't measure reach. Next: compare Settings > Channel > Feature eligibility on the user's two channels and the brother's.
- 2026-12-30: feature eligibility ruled out (the user has everything on, the brother has nothing on and still surges). User's theory: both of their channels started with AI animation, so YouTube may treat them as low quality. It fits, not proven. Another version: YouTube learned the wrong audience from the animated videos. The Saquon Short is a different style but was posted on the animated channel, so it doesn't test this. New-channel test is back on: a clean channel that never had animation, real footage and rankings only. Waiting for the go-ahead.

## Research: warming up a channel / "trust score" (2026-12-30, from search results; YouTube's help pages could not be opened here)
- No YouTube source for warm-up or a trust score. Warm-up plans come from tool sellers and show no test data.
- Closest official thing: YouTube Help says a new channel takes time to gain credibility and needs a "critical mass of content". One weak video doesn't penalize a channel, but often posting videos that don't resonate can hurt it over time. No minimum posting pace, breaks are fine, new formats don't inherently confuse it.
- Shorts signals YouTube names: chose to watch vs swiped, average duration, average % viewed, likes, surveys.
- Oct 1, 2026 originality change: re-uploads reach fewer people in the Shorts feed. Commentary, real editing and storytelling count as original, so clips need our narration and graphics. Plain clip edits are at risk.
- Shorts views bug in December, marked fixed Dec 21-22; users still complain. It doesn't explain the 1k ceiling, which started in November.
- 2026-12-31: the user says the 8-minute video has 1 real view and the rest are their own. The sheet fits (4 live views; both tracked views came from the home/subscription feed). Saquon was at 991 live views about 15 hours after posting, so the 10-12 hour push never came. The user believes it's the account; recommendation is to stop posting on it and start clean. Waiting for a yes on the channel kit.
- 2026-12-31: the user said to use "the Chatterbox voice from the Jeanty video" from now on. That Reel's voice was really Liam (ElevenLabs, out of credits); told them. Default is now Chatterbox's built-in voice, seed 17, exaggeration .45-.5, cfg .42 (jeanty/chatterbox_sample.py). Sent the same Jeanty script in it as a sample; waiting to hear if they like it. Mailata, Metcalf and the 8-minute video already have Liam's voice baked in and need no credits.
- 2026-12-31: phone verification is limited to 2 channels per number per year; both are used. Deleting channels is not confirmed to free it. The user is aging a new channel.
- 2026-12-31: the user hated the Chatterbox sample. Chatterbox is NOT the default any more; don't use it for new videos. Liam (ElevenLabs) is the voice they like. Until credits reset: the user's own voice, or wait.

## 2026-12-31: FRESH START (read this first)
- The user made a new Google account and YouTube channel, uses it as their main account, and is waiting a few days before posting. New content, name, profile, everything. Don't carry over old formats, characters or branding by default. Keep only the lessons and analytics.
- Goals: videos they like and know about, not a tiny niche, growth, and making money. Money now matters (it didn't on the old channels), so plan for original commentary rather than raw clips.
- I sent 10 questions about taste, voice, format, time and money. Next: turn the answers into 2-3 channel concepts, then name, profile and first videos. Build nothing before that.
- Lessons to keep: no cartoon animation, no Chatterbox voice, varied videos, real footage plus commentary, judge Shorts by views/hour in hours 3-12.

### New channel: the user's answers and reference research (2026-12-31)
- Football, NFL and/or college (my choice). Watches NFL > CFB > MLB > a little NBA. Not a one-team channel. Wants rankings, history, what-ifs, "why this happened". Not much arguing. Prefers no own voice or face, but open to both. I make the videos; they help with ideas, scripts and finding footage. Goals: 200 subs in a month, 500-1,000 by summer, about $1,000 a month in a year.
- References (public view counts, Dec 31): Kai The Beach Kid, 87 long videos, median 107k, 20-30 min, best "WORST QB in every season of the 2010s" 1.2M, also 150+ Shorts. The MMA broski, 22 videos, median 11k, 3 videos make up 80% of views. Football Explainer, latest 150 videos, median 10k, best "Every College Football Story Too Dark For Netflix" 561k, no Shorts.
- "Why it sucks to be an NFL kicker" and "every physical advantage in football" are already copied by many tiny channels, mostly under 5k views. Don't copy the MMA titles straight across.
- College-to-pro stories do well: "What happened to every Heisman winner" has been a 1M+ hit for several channels (all bigger ones).
- Limits: unverified channels cap uploads at 15 min. A full free month of ElevenLabs is only about one 11-minute video.
- Three concepts offered, waiting for a pick: (1) Saturdays To Sundays: college stars to the NFL, what happened and why [recommended]; (2) Forgotten Downs: football history, dark stories, what-ifs; (3) Ball Knowledge Files: best/worst of every season rankings. Handles @SaturdaysToSundays, @ForgottenDowns, @BallKnowledgeFiles looked unclaimed on Dec 31.
- ElevenLabs free plan: 10,000 credits, no commercial license, attribution needed. Starter: $6/month, 30,000 credits, commercial license. User decides; not needed until the channel earns.
- DECIDED 2026-12-31: one all-around football channel (NFL + college). The three concepts are now series on it, not separate channels. The user's point, and right: same audience, and Kai mixes types too. Keep one look, voice and length across all of them. Proposed name: Saturdays To Sundays. Proposed first three: biggest bust from every draft since 2010; the season that killed a powerhouse; worst college QB hype/ranking. Waiting on the name and first video.

### New channel: 5 tested video ideas (2026-12-31)
Channel gets made Sunday Jan 3; first post about a week later. Instagram waits until this channel shows good stats.
Method: 53 YouTube searches with yt-dlp (`ytsearch30:`), kept videos with 10x+ more views than subs, then searched each new idea for existing copies. Get sub counts from the channel search filter (`&sp=EgIQAg%3D%3D`); the first number on a channel page can belong to a different channel.
1. 7 College Football Stars Who Lost Everything Before the NFL <- Not For Long, "7 NFL Stars Who Lost Everything Within 5 Years", 1.7M on 1,790 subs, Dec 2026. No close copy found.
2. Everything Legal in College Football That's Illegal in the NFL <- Gridiron Evolution, "Why Football Has Two Completely Different Rulebooks", 267k on 2,550. Closest: GOLIM, 19k views.
3. Why You Don't Want the #1 Pick <- Sapphire Steve, "Why You Shouldn't Win 15 Games", 723k on 2,190. Closest: FivePoints, "The Curse of the #2 Overall Pick", 254k.
4. NFL Superstars Nobody Wanted in College <- Past Interference, "Heisman Winners Who Never Played in the NFL", 169k on 650. Single-player versions are big; no big list found.
5. What If the NFL Draft Never Existed? <- Dalton's Ideas, "What if the NFL Expanded to 36 Teams?", 210k on 6,490. Nearly empty.
Dropped, already made: draft bust from every year (ThatsGoodSports, 1.1M), fallen powerhouses, banned plays, team names, realigned divisions, players drafted before X.
- 2026-12-31: the user pasted advice on free script skills and transcript MCPs. Read youtube-agent-skill and kept its useful rules in newchannel/PLAYBOOK.md. No MCP or connector added: transcripts already work through yt-dlp for some videos. claude-youtube wasn't looked at. Still waiting on which of the 5 ideas to script first (recommended: Lost Everything).

### New channel, video 1: "Lost Everything" script v1 (2026-12-31, sent, waiting for the user's notes)
- Files: newchannel/lost_everything/SCRIPT.md (spoken lines + on-screen notes) and SOURCES.md (links per player, what was left out and why).
- Order: Dyer, Perrilloux, Dupree, Prothro, Lattimore, like/subscribe at 64%, Clarett, Davis. About 1,740 words, about 11.5 min spoken, near 12 with pauses. A little under the 12-14 target on purpose: no padding.
- Dupree did reach the NFL (15 games), so the opening turns that into the mystery. The other six played zero regular season games.
- Facts were checked through search results. Before recording: check the Ernie Davis quote against the magazine page.
- Next: user notes, then the voice decision (Liam after credits reset, a paid plan, or the user's own voice), then photos and clips. Voice needs about 9,500 ElevenLabs credits, which is nearly a whole free month.

### "Lost Everything" script v2, after the vidIQ pass (2026-12-31, sent)
- New order: Dyer, Prothro, Perrilloux, Lattimore, Clarett, like/subscribe at 67%, Dupree, Davis. Old order is in git history (v1).
- vidIQ changed 3 lines. Kept 2 ("first number", "that SUV"). Dropped "Four left..." because moving Dupree fixes the same problem better.
- Fixed after its flags: Dupree's 15 games are over two seasons, McCoy wording, Dyer run was with just over two minutes left. The Davis quote was replaced with the article's title, so that check is done.
- No 2026 update found for Prothro. The script says "as of late 2025".
- User said "not yet" on the voice. Don't push it. They also made a new email for a second free ElevenLabs account; told them no, one account only.
- vidIQ's next-video ideas, view counts confirmed: Heisman winners who never played (169.7K views on a 653-sub channel), top recruits "what happened to them" (401.7K views, TheHuddleHouse, 46.7K subs), full Dupree story (weakest: MattBeGreat already has a 28-min one with 228K, and he's in video 1).

### "Lost Everything" video built (2026-12-31)
- Files in newchannel/lost_everything/: SCRIPT.md (v3: teaser lines between players, like/subscribe before number 2), SOURCES.md, POST.md (title, description, tags, pinned comment), code/. The video, covers, photos and voice are NOT in the repo (user's rule). They were sent in chat.
- 11:08 long, 1080p60, 171 shots, Liam (eleven_v3, about 7,700 of 10,000 credits). About 2,280 credits left this month.
- Build order: photos.py + prep.py (stills, upscale, cutouts), clips.py (cut clips), plan.py (shots tied to spoken words), go.sh (renders 42-second pieces, 4 at a time), music.py, mix.py, cover.py.
- Fixing one shot: edit plan.py, then `./go.sh N N` for the 42-second piece it's in, then join again. No full re-render needed.
- Footage: broadcast clips from public X posts, stills from YouTube thumbnails. A copyright claim is possible. The user has said they don't care about claims at this stage.
- NOT branded with a channel name, because the name isn't confirmed. The channel gets made Sunday Jan 3, first post about a week later.
- The free ElevenLabs plan has no commercial license. Fine now, matters once the channel earns.
- Next: the user's notes, one Short from this video, then the channel kit.

### "Lost Everything" v2: new opening and sound effects (2026-12-31, sent)
- The user sent two videos and asked for their risers, clicks and whooshes, plus a super exciting opening. This replaces the older "only a whoosh on cuts" rule for the new channel.
- 11:13 long. New 30-second opening (24 shots, was 6), new Liam takes (392 credits, about 1,900 left this month), a fast beat of its own, about 470 effects in total (143 in the opening).
- Code: plan_i.py (opening), voice_new.py, music2.py, mix2.py, sfx.py, events.py (reads the time of every graphic so effects land on it), go_i.sh, join.sh. The rest of the video was not re-rendered.
- The stories start 4.75 seconds later than in v1. Chapter times in POST.md are updated.
- Checks: 97.7% of the script heard correctly in the final sound (the misses are numbers and names), -14.1 LUFS, no effects during Prothro's injury or the Ernie Davis story except one low boom on his title card.
- Next: the user's notes, one Short from this video, then the channel kit.

### "Lost Everything" v3: sound cleaned up (2026-12-31, sent)
- The user sent a reel (no message with it) saying Claude edits on mute, with three free tools: Openverse (free sounds), the real-sound skill, and earshot (Leonxlnx/earshot, listens to audio). Openverse is blocked by this environment's network. Adding earshot was blocked by the session's permission check, so it was not installed.
- Used a public CLAP model instead (ears.py) and compared the mix with the two videos the user sent. Fixes: deep bass in the opening down about 6 dB, boom tails shortened, counter ticks cut, cartoon pops removed. 476 effects became 388.
- Picture unchanged. Same length and same chapter times.

### "Lost Everything" v4: voice fix (2026-12-31, sent, waiting on the user's ears)
- User: "listen to his voice it's like roboted out". No timestamp given. The opening was the only sped-up part, so that is what was fixed: new take Nd, no speed change, more room over the beat. Opening is now 31.55 s (was 30.25), so the video is 11:15 and the chapter times moved 1-2 seconds (POST.md is updated).
- The stories were never sped up and measure clean. If the user still hears it there, it is Liam himself on eleven_v3: get a timestamp and re-record that line.
- ElevenLabs: about 8,500 of 10,000 credits used this month.

### Announcer voice for the title cards (2026-12-31, samples sent, waiting on the user's pick)
- User: a Chatterbox voice should read the name out at the start of each section, give a few to choose from. This is the one approved use of Chatterbox; Liam still narrates.
- Sent announcer_voices.mp4 with the first three names on the real cards: A = jmk clean (cleanest, my pick), B = p345 a bit lower with body, C = aew through stadium speakers, D = rms clean.
- Where the voices come from: jmk, aew, rms are CMU ARCTIC speakers, p345 is a VCTK speaker (CC BY 4.0, needs a credit line). All recorded for building speech tools. Do not clone Liam or any real announcer.
- Code: newchannel/announcer/ (refs.py makes the reference clips, gen.py records, pick.py cuts and scores, sample.py lays them on the cards). robo.py is in lost_everything/code.
- Have it say "Number seven... Michael Dyer." and cut out the name; a name alone glitches. exaggeration .5, cfg .28, two or more seeds. Spell Perrilloux "Perraloo". About 25 seconds per take.
- After the pick: record all seven, put them in mix2.py 0.20 s after each card lands, music and booms down to about 40% under the name. Ernie Davis (number 1) should be read quietly, no stadium sound. The cards have 1.6 to 2.4 s with no narration, so the picture and chapter times do not change.

### "Lost Everything" v5: announcer names added (2026-12-31, sent)
- User picked voice B and said to save it for later. Saved in newchannel/announcer/VOICE_B.md (how to use him) and voice_b.py (rebuilds him from scratch, checked: identical). The user also got the reference clip as a file, since no audio goes in the repo.
- All seven names are in, 0.20 s after each card lands (Ernie Davis 0.45 s, quieter). Picture, length (11:15) and chapter times did not change.
- POST.md has a new credit line that must stay in the description (VCTK, CC BY 4.0).

### "Lost Everything" v5 picture fix (2026-12-31, sent; file name ends in _v5)
- User sent a screenshot at 0:52: "I feel like the view feels a little weird". All 8 boxed clips now fill the screen (Dyer 0:33-0:55, Prothro 1:47-2:01, Clarett 5:54-6:07). The timer follows the TV clock and the knee circle follows the knee.
- Same length (11:15), same chapters, same description. Sound the same except for small effect changes.

### Three Shorts from "Lost Everything" (2026-12-31)
- User asked to install what was needed and make the 3 best Shorts without using more ElevenLabs credits. Zero credits used.
- Prothro 0:57, Clarett 0:59, Dyer 0:56. The first Prothro and Clarett files sent had clipped word endings and were replaced (final file names end in _v3). Titles, tags, comments and the scoring table: newchannel/lost_everything/shorts/POST_SHORTS.md.
- Code is in the same folder: cut.py (voice from old lines), tall.py (tall crop that follows the player), short.py + spec_*.py (picture), smix.py (music and effects), gen_end.py (Voice B's closing line), rend.sh and jn.sh. V.py and VG.py are L.py and G.py with the screen set to 1080x1920 (one sed each, see the top of short.py).
- Voice B now also says the closing line on Shorts. That is a small step past "names on title cards", so check that the user likes it.
- Nothing is posted. The long video goes up first. Next in line for a Short: Lattimore, if we find game clips.
- v3 (2026-12-31): the user sent a revised script for all three. Added "Three weeks earlier" (Prothro) and "Denver still drafted him in the third round" (Clarett), changed "But that isn't the end. And in September" to "But in September", and Dyer now ends "And that's only number seven". All free: splice.py joins words Liam already said. Two big text cards came off The Catch so the play has room.
- Rank numbers in the user's note (Prothro 4, Clarett 2) came from an older order. The long video has Prothro 6 and Clarett 3, so nothing changed there.
- Instagram versions exist too (ig.sh NAME): "Follow for more" and "Full countdown on YouTube, link in bio". Instagram for the new channel still waits until it grows, so these are just ready.

### Reference video: Owen Hanson documentary (2026-12-31)
- User: "this video was pretty good and has 1.5 million views on a channel ith less than 5k subs". They sent the link, the transcript and 3 screen recordings. They didn't ask for a video. Breakdown is in newchannel/PLAYBOOK.md ("One-person crime story").
- Offered as a next long video: Nevin Shapiro, the Miami booster. Facts found so far: about $930M Ponzi scheme behind a grocery business, 20 years in 2011, told Yahoo Sports he gave benefits to 72 athletes (his claim), commuted by Biden in December 2024. Competition: one 679k video (Pablito's Way), then almost nothing over 51k. Long interviews of him exist. Don't name players as guilty of anything.
- Backups: Darryl Henley (41 years, plot against his own judge; biggest video 208k). Sam Hurd is crowded (1.6M and 441k).

### 5 more video ideas (2026-12-31, sent, waiting on the user's pick)
The user asked for "5 more of your best video ideas", not just crime. About 40 YouTube searches. Weaker proof than the first five: most of these hits are from big channels (FlemLo Raps 942k subs, KTO about 1M), not tiny ones.
1. The Biggest Fakes in Football History (recommended). Kevin Hart's fake Cal signing (FlemLo, 3.9M), Bishop Sycamore (UrinatingTree, 1.25M), Ron Weaver, age 30 at Texas under a borrowed name (FlemLo, 372k), Plainfield Teachers College, a 1941 team that didn't exist. No list version found.
2. The Night Before the Super Bowl Went Completely Wrong. Stanley Wilson, Eugene Robinson, Barret Robbins, Max McGee. KTO's Robbins video has 1.03M. No list found. Post about Feb 7: Super Bowl LXI is Feb 14, 2027. Robbins was having a manic episode and died at 52, so no jokes there. McGee's night out is disputed by a Packers coach.
3. NFL Players Who Quit in the Middle of a Game. Vontae Davis (FlemLo, 990k), Antonio Brown (Jomboy, 1.59M), Moss 2005, Blount, De'Vondre Campbell. No YouTube list found. Davis died April 1, 2024, at 35, cause undetermined. Tell his part with respect: no jokes, not in the title or cover.
4. Could the Best College Team Beat the Worst NFL Team? The real answer: college all-stars played the NFL champs 1934-1976 and won 9. Madden versions get 0.9-1.7M. KTO already did the all-star game (1.71M), so ours has to answer the question, not retell it. Game totals differ by source.
5. The Failed Physical That Changed Football. Dolphins doctors, Drew Brees, then Saban to Alabama. NFL's own what-if 300k, KTO's Brees what-if 599k. Sean Payton disputes Saban's version.
Checked and dropped: Texas A&M's money and no titles (best close match 38k), players who caused rule changes (1.4M and 780k already), 222-0 (Jon Bois, 2.4M), most expensive coach firings (15k).

### 5 more ideas, second batch (2026-12-31, sent, waiting on the user's pick)
The user said "5 more". This time picked from hits on small channels where possible. Sub counts checked.
1. The Undefeated Teams That Got Robbed (now recommended as video 2). Auburn 2004, UCF 2017, Florida State 2023 (13-0, first unbeaten power conference champ left out). Gridiron Lore, "The Biggest Snub in Sports History", 235k on 5,940 subs; Isaac Punts on UCF, 634k on 199k. Post before the title game on Jan 25, 2027.
2. Every Time Somebody Outsmarted College Football. Troybert did the NFL version, 1.25M on 26k. No college version found. Pickett's fake slide (rule changed 2022), Oregon's 12 men vs Ohio State 2024 (may not have been on purpose, say so).
3. How the Worst Losing Streaks in College Football Finally Ended. Flip of T rock NFL, "How the Longest Win Streaks in College Football Ended", 1.01M on 9,220. Prairie View A&M lost 80 straight, 1989-1998, then beat Langston 14-12, the team that started it. Columbia 44, Northwestern 34. Videos on Prairie View alone are small (13-21k); KTO's worst team ever has 572k.
4. Why Tiny Towns Own College Football. Maapify, "The Death of College Football in the Northeast", 776k, and "The NFL Team That Shouldn't Exist", 906k, on 107k. Mostly maps, so few clips and little claim risk. Clemson: about 16,000 people, 81,500 seats (2017 numbers, recheck).
5. NFL Stars Who Almost Played Baseball. Brady (Expos, 18th round, 1995), Mahomes (Tigers, 37th, 2014), Kyler Murray (A's, 9th overall, 2018), Elway (Yankees, 2nd, 1981). Fits the user's MLB and A's interest. Least proof: no big video on it found.
Suggested order: Lost Everything, Robbed before Jan 25, Fakes, Super Bowl night around Feb 7.
Checked and dropped: Wrong Way Riegels / one-play careers (6k), crazy recruiting stories (171k on about 1M subs), Colts midnight move (998k already), one-year wonders and Heisman rankings (done many times).

### Clickbait batch (2026-12-31, sent, waiting on the user's pick)
The user: "I need something more click baity and virally engaging". Title formula is in newchannel/PLAYBOOK.md.
1. "Did This Coach Throw the Super Bowl?" (recommended). Raiders vs Bucs, Super Bowl XXXVII. Tim Brown said Callahan sabotaged it, Jerry Rice agreed. MUST include: Callahan denied it, Brown softened it days later, Gannon and Romanowski disagreed. Barret Robbins part told with respect. Best week: about Feb 7.
2. "He Fumbled on Purpose". Dennis Lundy, Northwestern vs Iowa 1994, admitted fumbling at the 1 to win a $400 bet, one month in prison for lying to a grand jury. Could be the lead of a "games that were really fixed" list. Toledo not checked.
3. "This NFL Player Fell Into the Ocean. Alone." Rob Konrad, 2015, boat left on autopilot, swam 9 miles with no life jacket. Reports say 9 to 10 hours, his own timeline points to more. Corrected: news clips of him have 21k and 67k, a podcast 2k, one story-style video 83; "NFL Players Who ALMOST DIED" list has 1.0M.
4. "One Video Cost Him Millions in 10 Minutes". Laremy Tunsil's draft night. Loss estimates run $7M to $16M, so say that. Secret Base did it, 2.4M; do a list of draft nights instead. Fits April. La'el Collins not checked.
5. "Fired Before His First Game". Mike Price (Alabama 2003, never coached a game), George O'Leary (Notre Dame, 5 days, resume lies; he resigned), Bobby Petrino (Arkansas 2012, check the crash details). No list found.
If picked, number 1 replaces "The Night Before the Super Bowl" in the posting order.

### Google AI's idea list, checked against the user's 10K rule (2026-12-31)
The user pasted a list and asked "does any of this help". Results:
- HELPS: forgotten betting rings. That is our "He Fumbled on Purpose" story, and it is bigger than first thought: four ex-Northwestern football players indicted in December 1998 (Lundy, Gamble, Senters, Gill), and Kevin Pendergast, the Notre Dame kicker whose field goal beat Texas A&M 24-21 in the 1994 Cotton Bowl, got Northwestern basketball players to shave points in 1995. No video on it found. NOW THE TOP PICK. Check sentences against a news source.
- HELPS: Emmitt Smith and the Packers what-if. Dallas moved from 21 to 17 for Emmitt; Green Bay picked 18 and 19 (Tony Bennett, Darrell Thompson). No what-if video found. No proof found that Green Bay wanted Emmitt, so don't claim it. Google's title ("Saved the Green Bay Packers") doesn't fit; use "The Packers Were One Pick Away From Emmitt Smith".
- MAYBE: money wasted per win. No copy found over 10K, but near ones are small (most expensive firings 15k). All graphics, so cheap to make.
- SKIP: Phillip Adams (a 90k video exists; six people killed, two of them kids; "nobody can explain" ignores the CTE finding), SMU death penalty (1.1M, 249k), dead leagues (KTO 2.2M), one-hit wonders (KTO 5.8M), 1905 football deaths (189k), forward pass what-if (all guessing, almost no footage), physical traits (the user already made that video on the old channel).
- Our own ideas under the same rule: the Callahan Super Bowl one has a 21k video on the exact topic, so it needs a new angle (Super Bowl week still fits). Tunsil fails (2.4M). Fired Before His First Game passes.

### CURRENT TOP 5 (2026-12-31, all searched against the user's 10K rule; replaces the orders above)
1. "He Fumbled on Purpose" / cover FOR $400. Northwestern betting story. Nothing found.
2. "He Won a Good Guy Award. Hours Later, He Was Arrested." / cover NIGHT BEFORE THE SUPER BOWL. Eugene Robinson leads, then Stanley Wilson, Barret Robbins, Max McGee (disputed). No list found; videos on Robinson alone are under 2k. Robbins alone has 1.03M, so never title it around him. Post about Feb 7.
3. "The College Football Star Who Never Existed" / cover EVERYONE BELIEVED IT. Johnny Chung of Plainfield Teachers (1941) leads the fakes list, then Weaver, Hart, Bishop Sycamore. No list found; Hart and Bishop Sycamore alone are over 1M, so keep them short.
4. "Fired Before His First Game" / cover 5 MONTHS. 0 GAMES. Nothing found.
5. "The Packers Were One Pick Away From Emmitt Smith" / cover ONE PICK. Nothing found.
Dropped: robbed undefeated teams (69k list, 235k and 634k singles), Raiders Super Bowl (21k), Tunsil (2.4M).
Post order: Lost Everything, 1, 3 or 4, then 2 around Feb 7. Still waiting on a yes before scripting.

### CURRENT TOP 5, LONG-FORM VERSION (2026-12-31, replaces the top 5 above)
The user said the last five felt like Shorts titles, then pasted a list of YouTube skills. claude-youtube was read and its competitor-scan step used; nothing installed. The TubeLab skills need an account, youtube-data-skills needs an API key and Google sign-in, Kapwing's needs vidIQ: skipped under the user's rules.
All searched against the 10K rule. No copy found.
1. "Every Time Someone Outsmarted College Football" / cover THEY HAD TO CHANGE THE RULES (recommended). Copies Troybert's NFL version. Checked so far: Pickett's fake slide, Oregon's 12 men (may not have been on purpose). Needs about 8 more, checked.
2. "These College Players Bet on Their Own Games. Then the Feds Showed Up." / cover HE FUMBLED ON PURPOSE. Northwestern: Lundy, the Notre Dame kicker, prison. Little game footage exists. The other three football players were charged with lying; don't say they fixed games.
3. "How the Worst Losing Streaks in College Football Finally Ended" / cover 0-80. Prairie View 80, Columbia 44, Northwestern 34 (then the Rose Bowl on January 1, 1996).
4. "Why You Don't Want the #1 Pick" / cover IT'S A TRAP. AP, April 2026: of 19 QBs taken first this century, only Eli Manning won a Super Bowl with his original team, and he was traded there on draft day. Save for April.
5. "7 College Coaches Who Lost Everything Overnight" / cover FIRED IN 5 DAYS is wrong for O'Leary (he resigned), use GONE IN 5 DAYS. Three checked: O'Leary, Mike Price, Petrino. Needs four more.
Extra what-if: "These Cities NEED a College Football Team", from Dalton's Ideas (320k on 6,490). Mostly maps.

### TWO SCRIPTS WRITTEN: ideas 1 and 4 (2026-12-31)
The user picked 1 and 4 and asked for one vidIQ message covering both, with the same rules as last time.
- newchannel/outsmarted_cfb/ SCRIPT.md (about 1,900 words, 12 minutes) and SOURCES.md
- newchannel/number_one_pick/ SCRIPT.md (about 1,750 words, 11 minutes) and SOURCES.md
- newchannel/VIDIQ_MESSAGE.txt: the message to paste, prompt on top, both scripts under it
Next: wait for vidIQ's reply, check every changed fact against SOURCES.md, then update the scripts. No voice or video work until the user says yes.
Number 1 Pick is planned for April. Its SOURCES.md has a recheck list (Super Bowl LXI, 28 or 29 players, the Raiders coach). Outsmarted can go any time.

### vidIQ's reply on both scripts, and scripts v2 (2027-01-01)
The user pasted vidIQ's full reply and said "take all this in learn and adapt and then make both". Both SCRIPT.md files are now v2, and what we learned is in PLAYBOOK.md.
- Outsmarted: Pitt moved ahead of Nebraska so the 72-year answer runs straight into the Oregon finale. Pitt section rewritten (limit voted in January 1973, didn't count that fall's class). Like/subscribe at 69%.
- Number 1 Pick: new title "Why Your Team Doesn't Want the #1 Pick". Browns moved to the ending, coach list shortened, question added after Eric Fisher. Like/subscribe at 62%. Post in JANUARY, not April (Dolphins about to lock up the pick).
- Voice: told the user the $1 Starter month is 30,000 credits. The two scripts need about 20,000. Waiting for them to upgrade the SAME account. Don't record before they say it's done.
- VIDIQ_MESSAGE.txt is the v1 text that was sent to vidIQ.

### BOTH VIDEOS BUILT (2027-01-01, sent, waiting on the user's OK to post)
The user upgraded ElevenLabs ($1 month) and asked for both videos, then five rounds of watching and fixing.
- **Outsmarted** (video 1): 12:34. Finished file `outsmarted_final.mp4`, covers `outsmarted_A.jpg` and `outsmarted_B.jpg`.
- **#1 Pick** (video 2): 11:13. Finished file `onepick_final.mp4`, covers `onepick_A.jpg` and `onepick_B.jpg`. A little under the 12-minute target because the approved script is shorter.
- Titles, descriptions, chapters, tags and pinned comments: `newchannel/outsmarted_cfb/POST.md` and `newchannel/number_one_pick/POST.md`. Every quote, clip and on-screen fact: the SOURCES.md next to each.
- The code is in `newchannel/engine_v2/`. No video, photo or audio is in the repo (the user's rule), so the files only live in the session and in what was sent to the user.
**What the five rounds changed**
1. Timing, missing pictures, words covering faces.
2. Every face checked. Two wrong players came out of the #1 Pick video. Made-up clock digits, another game's score box, a stand-in referee photo and a red line over the wrong team came out of Outsmarted.
3. Dark spots, still stretches, real newspaper pages read line by line, sound checked with whisper.
4. Real footage and 15 short real quotes (17 after round 5). Moving footage went from 9% to 37% in #1 Pick and from 15% to 30% in Outsmarted (counting the animated fields).
5. Watched both start to end. New openings: the announcer yelling "Oh, he faked the slide!" and "With the first pick" with the trap slamming shut. Then every moving shot was checked at its start and end. That caught the worst one: Fernando Mendoza's photo behind Kirk Cousins's name. It also caught a circle that drifted off Eric Fisher, another game's scoreboard behind Cam Newton, TV logos and cut-off score bars, a doubled caption, two watermarks, an undated film label, and angry or sad faces under "RAMS HAPPIER" and "LIONS HAPPIER".
**No public footage found for:** the 2006 Wisconsin kickoffs, the 2010 Music City Bowl, LSU and Tennessee 2010, Cal 2010, David Carr's sacks, Sam Bradford's rookie year, Jay Berwanger. Those parts use photos and graphics.
**Recheck right before posting the #1 Pick video:** which team has clinched the 2027 first pick, Klint Kubiak still coaching the Raiders, no first overall pick winning Super Bowl LXI with his own team (February 14, 2027), and Mendoza's stats.
**Post order:** Lost Everything about January 10, #1 Pick about January 17, Outsmarted about January 24. Nothing gets posted without the user's OK for that video.
**If a claim shows up:** each quote is one short clip, so it can be cut without touching Liam.

### NEXT VIDEO: 24 QBs graded above Aaron Rodgers (2027-01-01, script written, waiting on the user)
The user sent TheHuddleHouse's video on the 18 perfect-rated college recruits (288,892 views, 8:24) and Shane P. Hallam's draft grades, and wants that format for NFL prospects, by position. Then said "keep going".
- **The idea:** "What Happened to the 24 QBs Graded ABOVE Aaron Rodgers?" Hallam's quarterback list has 25 names and Rodgers is the last one. We keep a running score, the 24 against Rodgers, in MVPs and Super Bowls won as the starter. Final: the 24 have 2 MVPs and 5 rings, Rodgers has 4 MVPs and 1 ring.
- **Files:** `newchannel/above_rodgers/` has SCRIPT.md (about 2,030 words, about 13:50 with the name cards), SOURCES.md (every fact with a link, the recheck list) and VIDIQ_MESSAGE.txt (ready to paste).
- **Next step:** the user runs it through vidIQ and says go. Don't spend voice credits before that. The voice key can't read the balance, so ask the user to check it.
- **Correction to the first plan:** "top 10 first" was wrong. The article (draftsharks.com, which opens now) ranks inside each position only. It has no overall top 10 and no grade numbers.
- **10K rule:** nobody has done this quarterback list. "Number 1 at every position" is blocked (KTO, "Most Generational Prospect At Every Position Since 2000", 568k). "Players drafted before Rodgers" has been done a lot, but that is a different list. TheHuddleHouse also has two Shorts on the three junior college quarterbacks ranked above him (36K, 10K), another different list.
- **Same format, still open:** 24 running backs graded above Christian McCaffrey, and 18 defensive linemen graded above Aaron Donald (the grades version; "drafted before Aaron Donald" is taken).
- **Post it around January 31, before February 13 (MVP) and February 14 (Super Bowl).** After that the score can change.
- YouTube downloads ask for a sign-in again from this session. Don't work around it. Look on X for the Geno Smith and Andrew Luck clips.

### The user's eight reference videos (2027-01-01, sent as screenshots with no words)
Taken as examples to learn from. What they showed is in PLAYBOOK.md ("Eight videos the user sent").
- **Changed because of it:** a cover C for Lost Everything, since replaced by the new covers (see the last section).
- **Not changed:** the 24 QBs video keeps its idea and title. Rodgers is a big name, and TheHuddleHouse has only done him in two Shorts about a different list. The user still hasn't said whether to record it or wait for vidIQ.
- **Idea 1, recommended: "The Only QBs With a PERFECT Game and a 0.0."** Every quarterback who has had both the best possible passer rating (158.3) and the worst (0.0). It uses "only" and "perfect", the strongest pattern in the user's examples, and every story has its own high and low. Cover: one quarterback split in half, 158.3 and 0.0. Nothing like it found. The closest are NFL Throwback's "Best & Worst Games by QB Legends" (102K, a clip reel) and "GREAT GAMES BY BAD QUARTERBACKS" (311K). Checked so far:
  - Peyton Manning broke the career passing yards record on November 15, 2015 and was [benched in the same game](https://www.cbsnews.com/colorado/news/manning-benched-after-4th-pick-broncos-fall-to-chiefs-29-13/), 5 of 20 for 35 yards and four interceptions, [a 0.0](https://www.foxnews.com/sports/icymi-in-nfls-week-10-peytons-career-low-rating-of-0-0.print). He also had [four perfect games](https://www.si.com/nfl/colts/news/peyton-manning-week-peyton-perfection-homecoming), one of them in the playoffs.
  - Geno Smith did both in one season, 2014: pulled in the first quarter against Buffalo after going [2 of 8 with three interceptions](https://www.si.com/nfl/2014/10/26/nfl-week-8-geno-smith-benched-new-york-jets) (works out to 0.0), then [a perfect 158.3](https://www.cbssports.com/nfl/news/geno-smith-ends-year-with-a-bang-records-perfect-1583-qb-rating) in the last game.
  - [Wikipedia's list of 0.0 games](https://en.wikipedia.org/wiki/List_of_NFL_players_who_have_posted_a_passer_rating_of_zero) says 16 players have done both, and names Johnny Unitas, Joe Namath and Terry Bradshaw too. Other pages say 11 to 14. Settle the count (it depends on the minimum number of throws) before putting a number in the title.
- **Idea 2: "What If the Worst Team Got the #1 Recruit Every Year?"** Nothing like it found. Don't say "draft" in the title, because RBT's "What if College Football had a Fantasy Draft?" (128K) is a video game video with close words. Checked so far:
  - UTEP went [0-12 in 2017](https://kvia.com/news/2017/11/25/miners-fall-to-uab-in-season-finale-28-7-utep-ends-2017-season-without-a-win/), then Trevor Lawrence was [the No. 1 recruit for 2018](https://www.si.com/college/2018/01/31/recruiting-national-signing-day-rankings-quarterbacks) (247Sports Composite).
  - Kent State had [the worst record in 2023](https://en.wikipedia.com/wiki/2023_Kent_State_Golden_Flashes_football_team) (1-11), then Jeremiah Smith was [No. 1 for 2024](https://www.cbssports.com/college-football/news/can-ohio-states-jeremiah-smith-no-1-recruit-in-2024-set-new-standard-for-freshman-receivers).
  - Kent State was [the only winless FBS team in 2024](https://inkl.com/news/kent-state-completes-winless-season-with-loss-to-buffalo), then Bryce Underwood was [No. 1 for 2025](https://www.cbssports.com/college-football/news/five-star-qb-bryce-underwood-commits-to-michigan-no-1-overall-2025-prospect-flips-pledge-from-lsu-in-shocker). So Kent State gets both, back to back.
  - Still to do: every other year, a rule for ties (several years have more than one 1-11 team), what to do with 2020, and who finished last in 2026. No logos or faked jerseys: show the real player in his real uniform with the team's name next to him.
- **Idea 3: the dumbest paperwork mistakes in NFL history.** No list found, and the single stories are under 6K. Checked so far: the Broncos released Elvis Dumervil in 2013 when his new deal came in [minutes past the deadline](https://www.si.com/nfl/2013/03/15/broncos-lose-elvis-dumervil-thanks-to-baffling-fax-related-gaffe) (reports say six or seven), and the Browns lost the AJ McCarron trade in 2017 because [the league never got their half of the paperwork in time](https://www.cbssports.com/nfl/news/everything-that-went-wrong-in-the-botched-browns-bengals-swap-of-aj-mccarron). Needs about five more, each checked.
- **Idea 4: NFL players with a perfect 10 athletic score.** Open, but there are at least 31 of them, so "the only N" isn't true unless it's narrowed (quarterbacks only, or first-rounders only).
- **Blocked by the 10K rule:** Prairie View's 80 losses, worst head coach ever, highest-paid college players, the end of hard hits (204K), the death of the fullback (282K), how college football lost its soul (302K).

### Covers, version 3 (2027-01-02, sent, waiting on the user's pick)
The user said of version 2: "i still feel like its not at the same level". Ours were blurry TV frames with a red strip, and their examples are sharp press photos. So every cover was started over from a press photo.
- **Lost Everything:** A "Zero NFL games." (Lattimore, 49ers cap), B "Done at 23." (Lattimore, head down).
- **#1 Pick:** A "He went first." (David Carr), B "It's a trap." (Bryce Young).
- **Outsmarted:** A "Banned" (the fake slide), B "12 men. On purpose?" (Dan Lanning).
- A is my pick for each. Checked at phone size, for word contrast, and on a page with the user's eight examples.
- The cap photo of Lattimore has one source (an interview with him, where the other photos show #38). No second source found.
- Two strong-looking finds were AI-made (gibberish on the helmets) and were thrown out.
- Code, photo sources and steps: `newchannel/covers/`. It rebuilds all six exactly.

### Covers, version 2 (2027-01-01, replaced by version 3)
The user asked "can you make better thumbnails", got six, then pasted a list of thumbnail skills and connectors. Version 2 came from using what was free on that list.
- **Lost Everything:** A "Zero NFL games." (Lattimore's draft day frame in a 49ers hat), B the same words over three players.
- **#1 Pick:** A "76 sacks later." (David Carr, then and later), B "He went first." (Bryce Young).
- **Outsmarted:** A "Banned." (the fake slide, knee circled), B "12 men. On purpose?" (Dan Lanning).
- A is my pick for each. All real photos. The words sit on a torn red strip on five of the six. Every older cover is retired.
- Code, steps and the study tool: `newchannel/covers/`. Pictures are only in the session's scratchpad, never in the repo.
- **The pasted list:** read four of the five skills (claude-youtube, TubeLab thumbnail-concepts, claude-youtube-editor, Charlie Hills). Nothing installed. TubeLab needs an account, so its method (study 50 or more covers first) is now our own `study.py`. claude-youtube-editor draws the picture and the face with Gemini and needs Google billing. Charlie Hills writes prompts for Gemini. thumbnail-generator, not opened, puts faces on people with Gemini and costs money per picture. Our covers use real photos, so none of the drawing was needed. vidIQ, Kapwing and Higgsfield are connectors, and the rule is no connectors.
- What the study found is in PLAYBOOK.md ("Our cover style").
- **For the 24 QBs video:** two channels won with the star next to the draft list, his name circled (Lateral 345K, Fantasy Phenoms 629K). So plan Rodgers next to Hallam's list with line 25 circled, and "He was last."
- Close to Lost Everything but a different list: Tapes & Numbers, "College Football Legends Who Never Stood A Chance In The NFL" (219K).
- Left out: the referee (not sharp, and the signal means something else), and a then-and-now of Clarett (Clarett is doing well now, so a sad photo of today tells the wrong story).
- **Still open from before:** write the perfect game and 0.0 script next, or record the 24 QBs script (about 6,000 voice credits). Don't start either without a yes.

### Getting away from the AI look (2027-01-02, open)
- The user says the videos look AI and bland, like early AI websites, and sent BobJuke as an example of it.
- The user approved Gemini for watching public YouTube videos. It works. Code and prompts: `newchannel/watch/`. Findings are at the end of PLAYBOOK.md.
- Proposed, waiting on a yes: re-edit the first minute of Outsmarted with the new rules, no new voice credits. Also asked for 2 or 3 videos whose editing the user loves, and for the user's own takes or hands on camera.
- The user likes First Team Football (youtube.com/@firstteamfootball). Studied, see the end of PLAYBOOK.md. The Outsmarted first minute test is still waiting on a yes.

### THE VIDEO SYSTEM (2027-01-02, read this first)
- The user wants a content machine that makes videos as close to organic as possible. It is in `newchannel/SYSTEM.md`. Check scripts with `newchannel/script_check.py`. Study new videos with `newchannel/watch/`.
- Idea that fits the main finding: rank the unluckiest college football teams with our own count. Ten YouTube searches found nothing over 10K on that exact topic (one video on 2021 Nebraska alone has 39K). NFL draft data is free and reachable here. The college game data we tried was blocked (403), so find a source before promising it.
- Waiting on a yes: re-edit the first minute of Outsmarted with this system (chalkboard and rulebook look, existing voice).
- YouTube transcripts worked for eight videos, then asked for a sign-in. We stopped there.

### BOTH VIDEOS RE-EDITED (2027-01-02, version 2)
- The user asked for a Gemini rewatch and a better edit of both. Liam's recordings are the same and no voice credits were used. Version 1 of each is kept in the scratchpad.
- **Outsmarted:** `outsmarted_v2.mp4`, 12:49. Coach's chalkboard look: rules written on the board in plain English, chalk fields and clocks, a hand-drawn map, longer real clips (the TV calls, the coaches talking). Chalk and film projector sounds.
- **#1 Pick:** `onepick_v2.mp4`, 11:27. Bright draft room look: index cards, marker, photo prints. No metal teeth, no calendars. Each chapter has its own music.
- Gemini scores after the edit. Outsmarted: hook 9, sound 8, editing 6, graphics 5. Its picture "mistakes" were mostly not in the video, the real ones were fixed after, and it was not scored again. #1 Pick, scored again after its fixes: hook 9, graphics 8, editing 7, sound 5. After that the music in "The one who got out" was changed to a brighter sound, and that has not been scored.
- Chapter times and end screen times changed. Both `POST.md` files are up to date.
- Code: `newchannel/engine_v3/`. Use a new look for the next video, not one of these two.
- Still waiting on the user: an A or B cover for each, the channel name, an OK to post each video, and the next job (perfect game and 0.0 script, or recording the 24 QBs).

### LOST EVERYTHING RE-EDITED (2027-01-02, version 2 on the new system)
- The user said yes to re-editing it like the other two. Liam's recordings are the same and no voice credits were used. The old version (v5) is kept in the scratchpad.
- **Look: the contact sheet.** A light table with a strip of seven film frames. Players are negatives until their turn, and the last two frames stay blank so nothing is given away. Red grease pencil, a film countdown for Perrilloux's three numbers, real photos and clips that fill the screen. No stamps, no calendars, no silhouettes, no cartoon car.
- **Sound:** a different music feel for each player, piano and strings only for Ernie Davis, and camera, pencil, film and card sounds. None over injury, illness or death.
- New real footage of the 2002 title game: the interception, Clarett's strip, the winning touchdown and the scoreboard.
- 11:59 long. Like and subscribe at 8:08 (68%) and at the end. Chapter times changed, `POST.md` is up to date.
- Code: `newchannel/engine_v4/`.
- Gemini scores (two looks): hook 9 and 9, graphics 7 and 7, editing 6 and 6, sound 5 and then 4. Real problems it found were fixed: a ten second number screen, two long dark stretches, a small photo, the same hospital hallway twice, loud pencil and shutter sounds, and a silent gap. The last three fixes came after its second look, so they have not been scored.
- Claims that were wrong: it called real photos of Clarett, Lattimore and Sonia Sotomayor AI-made, called 2025 and 2026 dates future errors, and said one beat plays for 11 minutes (measured: it changes with every story, and there are no drums for Ernie Davis).
- All three finished videos are now on the new system, each with its own look. Use a new look for the next one.
- Still waiting on the user: an A or B cover for each, the channel name, an OK to post each video, and the next job (recording the 24 QBs, or writing the perfect game and 0.0 script).

### CHANNEL SETUP AND A THIRD PASS ON THE EDITS (2027-01-02)
- The user said: not another video yet, give name ideas, do the rest of the setup without a name, watch the edits, make the videos better, and do more research. They also said cover A on all three is okay.
- **Channel kit:** `newchannel/setup/CHANNEL_SETUP.md`. Seven names with free handles, description, keywords, Instagram bio, settings and a Sunday checklist. The pick is Bad Snap. The profile picture and banner wait for the name.
- **Outsmarted v3:** same length, same voice, same sound. Real photos went behind words that sat on an empty board, a typing cursor that made Winona's 3 look like 31 is gone, and Paterno's name is off his face.
- **#1 Pick v3:** same length, same voice, same sound. The empty 1936 to 2015 timeline now runs over real draft photos. The Bears stadium photo no longer says 2023, because a fan in it wears a Caleb Williams jersey (drafted 2024).
- **Lost Everything v3:** same as v2 except the first caption, which now shows "He's still on his feet!" in the first second.
- **Caption bug, all three videos:** when a quote's last word was merged into the line before it, the first line vanished. It hit one quote in each video. Fixed in `qt.py` in both engines.
- Gemini's newest scores. Outsmarted (gemini-3.8-flash): hook 9, story 9, editing 8, graphics 8, sound 9. Lost Everything (a lighter model): hook 9, story 10, editing 8, graphics 7, sound 9. #1 Pick (the lighter model): hook 9, story 8, editing 9, graphics 8, sound 9. Different models score differently, so don't read these as gains over the older scores. The last small fixes in all three came after that look.
- Research: "What is working right now" in `newchannel/SYSTEM.md`.
- Chapter times did not move, so the posting packages are still right.
- Waiting on the user: the channel name, and an OK before each video is posted. Nothing new gets recorded until they say so.

### SIX SHORTS, TWO PER LONG VIDEO (2027-01-02)
- The user asked for "2 extremley engaging shorts for each video" with "crazy good hooks". All six are cut from Liam's existing lines, so no voice credits were used. Voice B says the closing line.
- **Lost Everything:** Prothro ("31 to 3. 4th quarter." / "Why?") and Clarett ("Guess who was driving."). These replace the older Prothro and Clarett Shorts.
- **#1 Pick:** 28 First Picks (28 faces in about 4 seconds, "How many won it all?") and The Trade ("They finished last. No #1 pick.").
- **Outsmarted:** Fake Slide ("This is now illegal.") and Fake Team ("Undefeated." then "It didn't exist.").
- Nothing big is given away: Eric Fisher, Dupree, Davis and who played the 15 games are never named as the answer.
- 1080x1920, 60fps, 41 to 58 seconds. Titles, descriptions, tags and pinned comments: `newchannel/shorts6/POST_SIX_SHORTS.md`. Code: `newchannel/shorts6/`.
- Post each pair on the two days after its long video, and set Related video to that long video.
- These have not been sent to Gemini. Ask the user first.
