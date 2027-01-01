# LESSONS

## Baselines
| Channel | Videos | Views/video | Subs per 1K views |
|---|---|---|---|
| Brother (Raiders) | 19 | ~2,100 | ~2.0 |
| Story channel | 38 | ~1,100 | ~1.2 |

## Shorts rules from retention graphs
- Claim and face in the first 2s. The biggest drop is at 0:05-0:12, so no recap there.
- The middle builds. End on an arguable question that loops back to the start.
- One sticker at ~75%. Reply to every comment in the first hour.

## Log
- 2026-12-11: First 2 Shorts (Mendoza Geno-edit, Jeanty top plays) both got ~0 views. Both were public, passed checks and had no claim shown. Both used NFL broadcast footage. The user plans a new channel. Open question: is the cause the footage (reused/unoriginal content) or the brand-new channel? Test: one footage-free Short.
- 2026-12-11: The ranking list overlaid on the video hid the plays. Keep it in the space below the video.
- 2026-12-19: Aura edits: copy the reference layout (here a square video on black) rather than forcing full 9:16. With 592px sources, a square crop is a ~1.9x upscale, not ~3.2x, and looks sharper.
- 2026-12-19: Compilation clips often repeat one play from 2-3 angles. Scene-cut check every range and keep one moment per game when the user says no replays.
- 2026-12-19: Screen-recorded film is ~24fps inside a 60fps file. Export at 60fps to keep the cadence smooth; don't slow-mo it without interpolation (0.5x gives 12fps).
- 2026-12-19: A coverage play isn't shown until the ball arrives. Find the contact frame (frame-accurate grabs every 0.07-0.1s), end the clip after the breakup or landing, and put the flash/punch ON that frame instead of on the cut. Cut-on-beat alone chopped plays off early in McCoy v2.
- 2026-12-19: Wide broadcast shots (all-22 / end-zone camera) need ~1.7-2x zoom with tracking keyframes, or the players are specks on a phone.
- 2026-12-20: Webm screen recordings at 1340x755 need an even crop (1340x754) for rgb24 piping, or the frame reshape fails. Check odd heights before rendering.
- 2026-12-20: Nostalgia lyric edits ("then vs now"): put the switch to the legend on the chorus downbeat and end the cut after a full lyric line, so the loop restarts on the first line.
- 2026-12-20: Audio ripped from a screen recording of a reel can start with a tail of the previous video. Check the first second's RMS for a silence gap and start just after it, on the first real hit.
- 2026-12-21: AI narration over broadcast clips: write lines to fit each clip's length (~3 words/sec), leave gaps for the big broadcast calls, and sidechain-duck the game audio ~15 dB instead of muting it. Check every TTS line with whisper; names (Jeanty, Brock) often need respelling or a retake.
- 2026-12-21: Cloning a TTS voice (e.g. Kokoro) as the reference makes Chatterbox sound more AI, not less. Use its built-in voice or a real recording from someone who consents. Judge a voice's gender from a calm read, not a hyped line (excitement raises F0 by 30+ Hz).
- 2026-12-22: "This is kinda what I was looking for" was a face-cam opinion take. The user wants personality (comparisons, team needs, hot takes), not stats read over highlights.
- 2026-12-22: Talking characters: drive the mouth from phonemes at whisper word times, scaled by loudness. Loudness alone looks like flapping. Hold "m/b/p" closed and lead the audio by ~30 ms.
- 2026-12-22: Keep faces and captions above y ~1650. Shorts, Reels and TikTok cover the bottom with the username and caption.
- 2026-12-22: Spoken stats must match the stat sheet on screen (sheet: Jeanty 125 total; 86 is receiving only). If they differ, say the sheet's number or name the stat.
- 2026-12-22: Cartoon hand with one finger up: draw the three curled fingers and the thumb, or it can be read as a middle finger.
- 2026-12-22: ffmpeg "apad,atrim" into amix can run forever. Use apad=whole_dur=N plus -t N. In shell wait loops, pgrep -f matches its own command line.
- 2026-12-22: Hook standard: the full claim in about 2 seconds, a visual change every ~1 second, first play before 5 seconds. A contradiction (5-9 record vs "winning a Super Bowl") beats a plain claim like "Mark my words".
- 2026-12-22: Set HF_HUB_OFFLINE=1 for Chatterbox once the model is cached; the online check can hang. Don't pipe a script that still has to write files into `head`.
- 2026-12-25: Regular Guy host v2 on Instagram (first day): 161 views, 14s average watch of 41.5s, 44.8% skip rate, 5 likes, 2 shares, 0 comments. The retention graph drops at every player switch (~11s, ~27s) and at the return to the stat sheet (~34s). It held flat through Mendoza's long run. So: one player, one long play, under 20s, first play by ~2s, end on the play and not on the stat sheet.
- 2026-12-25: Rage bait that Raiders fans still like: aim it at a rival, let the play make the case, and admit the obvious comeback ourselves ("he threw the pick, you won, and?"). Don't hide it or fake a stat.
- 2026-12-25: Check the installed skills (short-form-video-script, hook-writer, contrarian-and-opinion, capcut) before writing a script. Skip their publishing steps: no connectors.
- 2026-12-25: Listen for homophones when picking takes: one take said "he won" instead of "you won". Whisper on the raw take catches it.
- 2026-12-25: The host should react through the whole play, not just watch it. Keep his silent gaps under ~1.5s, tie each line to what is happening on that frame, and only go quiet for the one or two biggest announcer calls.
- 2026-12-25: Short excited lines at Chatterbox exaggeration .7 jump to ~215 Hz and sound like a different person. Use ~.45 for short lines and compare the pitch with his other takes (~120-165 Hz).
- 2026-12-25: The user prefers an ending that states the take plainly ("the Raiders have the better QB") over a sarcastic one ("And?"). Put the question in the pinned comment instead.
- 2026-12-25: Don't end on a frozen frame. Slow down the last bit of live footage with minterpolate instead.
- 2026-12-26: Mendoza > Bo Nix: the user reports 10 views, shown to followers only (assumed Instagram; time since posting not known). The previous Reel got 91% of its views from the Reels tab, so something changed. CAUSE NOT CONFIRMED. Suspects: Instagram's originality rules (the page is mostly NFL broadcast clips, and this run was already in the last Reel), posting more than one version, or it being too early. Next: get what Account Status says, then test one video with no NFL footage. Don't re-edit this one: strangers never saw it, so the numbers say nothing about the hook or script.
- 2026-12-26 (follow-up): Account Status is all green and the Reel shows no blocks. So there is NO account-wide recommendation limit, and the footage explanation is not supported for Instagram. Cause of the 10 views still unknown. Path to the screen: profile > three lines > More info and support > Account Status. Idea for the next video: post it as a Trial Reel (non-followers see it first; guides say 200+ followers on a professional account).
- 2026-12-27: yt-dlp from the cloud session: SEARCH works (ytsearchN with --flat-playlist gives title, channel, length, link). DOWNLOADS fail with YouTube's "Sign in to confirm you're not a bot" check. Don't work around it and never ask for the user's cookies or login. Workflow: search here for short official clips, send the links, the user records or downloads them at home.
- 2026-12-27: Free photos: Wikimedia Commons works from the cloud session but is often busy (429 or "search is too busy"). Retry gently, one request every few seconds. Found: Jeanty in a Raiders uniform (Sept 21, 2025 vs Commanders, CC BY-SA 4.0, full size), 9 Mendoza results (the ones checked are from Indiana), 27 Tyreek Hill. Bowers and Crosby not checked yet (busy). Small sizes come from thumb.wikimedia.org, which is blocked; download the original from upload.wikimedia.org. CC BY / BY-SA photos need the photographer's name and license in the description. Check each photo's license page before using it.
- 2026-12-27: Trial Reels are not available to this account (10 Instagram followers), so ignore the Trial Reel idea above for now.
- 2026-12-27: Ranked-list format (white background, word-synced text, photo cards): time every element to a spoken word, not to seconds, so a retake or tempo change moves the pictures with it. Preview with made-up timing before the voice is done.
- 2026-12-27: Check that each picture shows what the line says. "Nobody tackles him up high" first had a photo of him being tackled up high.
- 2026-12-27: Chatterbox over 40+ lines: split the script between two processes instead of recording every line twice, then redo only the lines with wrong words or a median pitch above ~160 Hz.
- 2026-12-27: Whisper writes numbers as digits ("6'5\"", "23.24"). Map number words to digits before matching, or on-screen numbers appear at the wrong time.
- 2026-12-27: BiRefNet needs ~8 GB for one cutout and can kill other jobs. IS-Net (isnet-general-use.onnx) does the same job in under 5 GB at one thread and the edges are good enough.
- 2026-12-27: vidIQ's notes on v1 of the ranked video: a white layout that repeats for every rank reads as boring, a title card is a weak opening, and #1 must be the best part. Give each rank its own title animation and its own stat graphic, open on the wildest play, and make #1 look and sound different.
- 2026-12-27: Stills can feel like footage: upscale, cut the player out, and move the player slightly faster than the background. Add a small punch-in on every cut.
- 2026-12-27: Put big numbers on the chest or below (y 1000-1300), never at the top of a vertical photo: that is where faces are.
- 2026-12-27: Closures in a shot list: bind times as default arguments (lambda F,q,t=t). Otherwise every shot uses the last value of t and things silently vanish.
- 2026-12-27: Local AI image generation on this machine's CPU takes about 4 minutes per step. Not worth it: a drawn hand and real photos looked better anyway.
- 2026-12-27: Thumbnails from other videos can carry their own words ("BREAKDOWN", player names). Check every photo at full size for leftover graphics.
- 2026-12-27: When pasted advice (vidIQ etc.) changes the format or length of a video, check it against what the user originally asked for and ask before building. The user wanted an 8-minute 16:9 video; the paste said Short, and the wrong thing got built.
- 2026-12-27: Measure what a graphic shows, not only its label. The hand ruler began its measurement at the half-inch mark, so 8.5 inches ended on 9. Check that the drawn end lands on the number.
- 2026-12-27: Captions: choose line breaks for a whole passage at once (break after punctuation, avoid lines ending in "the/of/his", avoid single leftover words). Filling lines up to 5 words left stranded words like "HEAD" and "ANYWAY".
- 2026-12-27: Widescreen: keep the player on one side and the text in the empty side. Text in the middle of a full photo lands on a face or a jersey number most of the time. Look at contact sheets of every shot before the full render.
- 2026-12-27: TV stills often have half a network logo at the edge once cropped. Frame a little tighter so nothing is cut in half.
- 2026-12-27: Script checklist: like/subscribe line at 60-75% AND at the end (user's standing rule). Check for both before recording the voice. The 8-minute NFL video went out without a spoken one because the pasted script had none.
- 2026-12-27: Shorts that push a long video: tell the whole story first, then "that's only #N", and never name what is #1. The tease has to leave a question open.
- 2026-12-27: When the user asks for something small in the middle of a job (tags), answer that first and on its own. Do not bury it under the next build step.
- 2026-12-27: Shorts layout: labels at y 1230 (under the players), captions at 1362, like/subscribe buttons left of x 920 so YouTube's icons do not cover them. Labels at the top landed on helmets.
- 2026-12-30: YouTube downloads are blocked from the cloud session, but public X posts work (1080p, no login). Try X before asking the user to screen record.
- 2026-12-30: Optical-flow 60fps ghosts on close-ups and fast pans (double helmets). Repeat frames on those shots and use flow only on steady wide shots. Check frames at full size.
- 2026-12-30: ElevenLabs v3 charges 1 credit per character. Digits ("108") cost less than words and are read correctly. Its word times drift near the end, so time captions from a whisper pass.
- 2026-12-30: Let the announcer talk during silent stretches of a play and caption the call in silver with quote marks. Move the clip start so the call isn't cut off.
- 2026-12-31: Give the context that changes what a fact means. The ranking video said Kenny Pickett took the last snap of a Super Bowl and left out that he was the backup. True, but the user said it made the video feel iffy. If a viewer who knows the story would say "yeah, but", the "but" goes in the script. No comment bait built on half a fact.
- 2026-12-31: On-screen text tied to a spoken word can grab the wrong copy of that word ("right before" instead of "right there"). A check that compares each word's time with its own shot catches it (two were wrong out of 171 shots).
- 2026-12-31: Render long videos in 42-second pieces. One wrong shot then costs one piece, not the whole video.
- 2026-12-31: Before trusting a photo of a player, check the jersey number for that team and year. Dyer was No. 5 at Auburn and No. 26 at Louisville.
- 2026-12-31: Look at every shot as a small contact sheet, then the busy ones at full size. The first pass found text on faces, a stock watermark, cut-off helmets and scoreboards hidden by captions.
- 2026-12-31: Hide who is left in a countdown: chapters for number 2 and number 1 have no names, because names in the progress bar would answer the hook.
- 2026-12-31: Real scoreboards in photos make claims too. A "game over" shot had 0:03 on the clock while the story happens with almost nine minutes left. Check the clock and score in every still, or crop them out.
- 2026-12-31: Test any audio change by measuring the whole track, not just the overall loudness. A leveler bug silenced most of the mix, and the overall number still looked normal (-14.1).
- 2026-12-31: White flash cuts go on top of the captions, or the caption's dark strip blinks on every flash.
- 2026-12-31: Hits placed exactly on a word hide the word. After adding effects, run the finished sound through whisper again and lower whatever eats a word.
- 2026-12-31: Build the opening as its own piece, so it can be redone without touching the other ten minutes.
- 2026-12-31: Before giving up on free sounds because sites are blocked, search npm. Whole CC0 effect libraries are published there.
- 2026-12-31: When turning a setting down does nothing, stop turning it and find out why. The bass cut was being added back in one line later, and "bass under 120 Hz" was partly measuring the narrator's voice.
- 2026-12-31: The user heard Liam as "roboted out". Cause: the opening was sped up 5% with a stretching tool, and the beat sat on top of the words. Fixed with a naturally quicker take and no speed change. The word check (whisper) passed the bad version, so clear words do not mean a natural voice.
- 2026-12-31: Check where the stress lands in player names, not just whether a word checker can spell them. Chatterbox read Clarett like "CLAIR-it"; spelling it "Kluh-rett" fixed it.
- 2026-12-31: User on v4: "the view feels a little weird". The clip was boxed to the right with fuzzy edges and half the screen was dark. When someone flags one shot, find every shot built the same way and fix them all (there were 8).
- 2026-12-31: Check a circle or arrow at the moment it appears, not only halfway through the shot. The knee circle started on the other player's helmet.
- 2026-12-31: Three copies of the voice model at once ran the machine out of memory and killed the long video's sound mix. Run one or two at a time, and check that a "done" line really means every step ran.
- 2026-12-31: Pasted lists of tools can have dead links. vyralcontent/viral-youtube-shorts does not exist at that address. claude-shorts was real; we use its scoring sheet and safe-area numbers, not its editor.
- 2026-12-31: When cutting lines out of a longer recording, don't trust the word list for where a word ends. It cut the S off "points" and "guns". Look past tiny silences (a word like "points" goes quiet before its S) and run the cut voice through whisper by itself, before any music.
- 2026-12-31: Check outside notes (vidIQ and so on) against our own files before changing anything. Of the revision notes on the Shorts, the new lines were good, but the rank order, "silent end card", "PROTHROW" and "2004" were not real problems in the finished videos.
- 2026-12-31: Be careful with "it never happened" and "nobody ever". One source said no team had done something from 1936 to 2016, and a quick check found a 1952 close call. Say "according to one report", or look for the exception first.
- 2026-12-31: Most sports sites can't be opened from here, only searched. Search summaries sometimes disagree or get a year or score wrong, so check any number that carries the story in two places.
- 2027-01-01: vidIQ's fact flags are worth checking but not worth trusting. Of four, two were right, one was half right and one was wrong. Look each one up before changing a line.
- 2027-01-01: Old NCAA newsletters open from here (ncaanewsarchive.s3.amazonaws.com, 1970s on). First stop for "when did this rule change".
- 2027-01-01: Watching a finished video start to end finds things the single-frame checks miss: a doubled old caption, another company's watermark, a TV logo in a corner. Watch the start, middle and end of every shot.
- 2027-01-01: Check the picture under every name, and check clips at their start and end, not just the middle. The last round still found the wrong player behind a name, a circle that slid off its man, and score bars peeking in at the bottom.
- 2027-01-01: Repeated words need the occurrence number. `W_('and')` is the first "and" in the whole passage, and it put a Brees clip over the Vick line.
- 2027-01-01: Freeze a copy of the code before a long render, and only re-render the 21-second pieces that changed.
- 2027-01-01: Run the finished sound through whisper again after adding effects. Hits that land exactly on a word hide the word.
- 2027-01-01: Wikimedia refuses bursts of requests, X refuses several at once, and ElevenLabs Starter takes 3 at a time. Go one by one, and stop at the first refusal.
- 2027-01-01: Very short voice takes come out rushed. Join the line to its neighbor, or add [calm] or [thoughtful]. The v3 voice costs about half a credit per character right now.
- 2027-01-01: Open the source page before pitching an idea from it. I said "top 10 first" from a picture of the list, and the article turned out to have no overall top 10 at all.
- 2027-01-01: Word a record so it can't go stale. "No rookie had ever done that" stays true forever. "He has the rookie record" can be wrong by the time we post. Things that change (contracts, court dates, who is on a team) go on screen, where they're free to fix.
- 2027-01-01: On a list video, look for links between the people on it. Number 24 replaced number 19 in the booth, number 6's team cut number 15, and number 4 beat number 5 in a Super Bowl. Those pull people forward better than "wait for the next one".
- 2027-01-01: If our theory has an obvious "yeah, but", say it ourselves. "Rodgers got to sit for three years" needs "Cam, Lamar and Josh Allen all started as rookies".
- 2027-01-01: Check every link in a sources file against the real search results before saving it, so none are typed from memory.
