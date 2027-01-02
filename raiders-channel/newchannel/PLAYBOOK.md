# Long-video script playbook

Built from four football videos that did far better than their channel size, plus the useful rules in youtube-agent-skill (MIT, Jake Schincariol). Learn the structure. Never reuse their sentences.

## What the hits do
| Video | Length | Words/min | First item starts |
|---|---|---|---|
| 7 NFL Stars Who Lost Everything (1.7M views) | 15:49 | 149 | 0:57 |
| Why You Shouldn't Win 15 Games (723k) | 15:48 | 156 | 0:50 |
| What if the NFL Expanded to 36 Teams (210k) | 14:48 | 209 | about 0:45 |
| WORST QB in Every Season of the 2010s (1.2M) | 33:48 | 170 | 0:35 |

- They open on the topic. No channel intro and no early subscribe pitch.
- "Lost Everything", per story (about 2 min): how big they were, the money, the few strange details, the moment it broke, where they are now. Counts down 7 to 1. Ends on a question and one like/subscribe line.
- "15 Games" sets up why something looks great, then flips it at about 1:45.

## Our rules
1. 12-14 minutes until the channel is verified (15-minute cap): 1,800-2,100 words at 150 wpm.
2. The first 15 seconds match the title and open a question. First story by 0:45.
3. One idea per beat. Every beat says what is ON SCREEN.
4. Each story needs one exact moment it changed, and a different shape from the last one. Theirs repeat the same shape 7 times; ours shouldn't.
5. Every name, number, date and legal claim gets a current, dated source before recording. Say "charged", "accused" or "convicted" exactly as the source does.
6. Like/subscribe: a short line at 60-75% and again at the end.
7. Five hook options, pick by reading them out loud. Don't trust hookscore.py: it rated the 1.7M video's opening 48, "WEAK", and its own notes say it barely separates hits from misses.

## The opening and the sound (the user's standard from 2026-12-31)
Taken from two football videos the user sent (a Madden franchise video and a "levels of NFL draft busts" video). Use on every long video.
- First 30 seconds: a new picture every 0.4-1.3 seconds, one big word per beat, a hit or whoosh on every cut. Say the topic in the first sentence, stack the wildest facts, then drop the music for the turn ("Then... they lost it all").
- End the opening on the open question, half a second of near silence, then the first title card with a boom.
- Pictures that appear in a row each get their own click. Things that leave get a different sound.
- Riser into every title card, then a boom. The riser is quiet, because he's still talking.
- Small sounds tied to what's on screen: stamp thud, typing, page turn, lock, counter ticks, mouse clicks on like/subscribe.
- Loudness: big hits about as loud as the voice, whooshes a bit under, clicks well under. Everything above the deep bass drops while he talks, or the hit eats the word ("ALL" and "guess" both vanished in the first mix).
- No effects on injuries, illness or death.
- Check the mix against videos the user likes, not against a guess: compare the 25-75 Hz level, the loud and quiet moments, and how many sounds per second. The first mix had about 8-10 dB too much deep bass in the opening. Target: 25-75 Hz about 13-17 dB under the total.
- Only the one or two biggest hits ring out. Cut the other booms to under half a second, or their tails pile up.
- Counters get about 4 quiet ticks, not one per number. No cartoon pops.
- Never speed up or stretch the voice, not even 5%. It turns robotic. Need it faster? Cut pauses or record a faster take. robo.py scores how clean the voice is: raw Liam takes sit around 8 dB, and 6.5 was heard as robotic.
- In the opening, the beat and effects drop about 60% while he talks.
- ears.py is a small listener (free CLAP model). Good for "does this sound like a documentary or a mess" and for whooshes and booms. Bad at very short clicks: it calls them all pops.
- Free sounds: npm package `@fastmotion/sfx` (320 effects, CC0, no credit needed). Each file lists the exact moment it lands. The ElevenLabs key has no permission for sound effects.

## Learned from the vidIQ pass on video 1 (2026-12-31)
vidIQ said its reasons were general advice, not YouTube data. So the fact rules are firm, and the retention ideas stay "to test" until our own graphs back them up.

**Firm (fact and wording):**
- Keep the time span attached to the number. "In 1990 he made the NFL. It was 15 games" was wrong, because the 15 games were over two seasons.
- Small connecting words are claims too. "Had to settle for its backup plan" said more than the source did.
- If sources word a quote differently, use something they all agree on, like the article's title.
- A callback has to match what the opening scene really showed.
- Read it out loud for clumsy repeats ("the first one is one").

**To test (fill in from the retention graph):**
| Idea | How video 1 uses it | Result |
|---|---|---|
| Don't answer the hook's question until about 70% | Dupree moved from 27% to 69% | |
| Never put two stories with the same kind of fall back to back | Dyer and Perrilloux split up by Prothro | |
| Court and contract parts: one fact per line, say what they gave up | Clarett section rewritten | |
| Like/subscribe line also points at the hook's answer | "One of them is the guy who played all fifteen" at 67% | |
| A line between players that teases the next fall ("The next guy's took three weeks") | After every player | |

**Prompt that worked:** tell it not to change facts or add claims, make it list old line, new line and why, make it say if the reason is data or general advice, and ask for the 3 weakest spots. The weak spots were worth more than the line edits.

## Learned from the vidIQ pass on videos 2 and 3 (2027-01-01)
Again, vidIQ said every line edit was general advice, not YouTube data.
**Firm (for the ear):**
- A listener can't look back. Any "it", "one", "that guy" or "those guys" has to point at something said in the same breath. Say the noun again.
- Say which season. "In the 2025 season, the Bears won", not "by 2025".
- Every section needs a line into the next one, even right after the big reveal. Ask the next question out loud ("So is the answer to just trade the pick?").
**Structure (to test on the retention graph):**
- Once the hook's answer is out, the next section has to be the best one left. We had Pitt's signing class right after the 72-year answer. Now the answer goes straight into the finale, and the two share a person.
- A section with no single play to picture goes in the middle, never after the payoff.
- Two ideas in one section feel like two sections. Move the second one where it does a job (the Browns moved to the ending, next to the teams that never picked first).
- A list with the same outcome over and over: shrink it to one short line each.
**Checking its facts (4 flags, 2 right, 1 half right, 1 wrong):**
- Right: the 1973 limit was voted in January, not "later that year", and "70 extra" was really 70 total.
- Half right: the 1953 rule change. Sources disagree, so the script says so.
- Wrong: Russell's $36 million. So look up every flag before changing anything.
- Checking a flag can improve the story. The Pitt limit had small print that let that class through.

## Transcripts
`yt-dlp --skip-download --write-auto-subs --sub-langs en --sub-format vtt -o "%(id)s" URL`, then `python3 transcript.py FILE.vtt`. Works on some videos. If YouTube asks for a sign-in, skip that video. No MCP server needed.

## Game clips on screen (the user's note on v4, 2026-12-31)
- Clips fill the whole screen. Never push a clip to one side in a box with blurry edges and a dark empty half. Words go on top of the footage, in a corner the play is not using.
- A timer on screen has to match the real game clock at that moment.
- End a kick on the whole goalpost, so people see it go in.
- Circles follow the player frame by frame. Read the player's spot off a grid every 4 frames. A circle that sits still ends up on the wrong man.
- `wide.py` cuts square clips to 16:9 and cleans modern ones (Real-ESRGAN). It does not help 2003-2005 footage much.

## Real voices and real footage (learned building videos 2 and 3, 2027-01-01)
The first three versions of both videos were mostly photos and graphics. They only got good when real footage and real voices went in, so plan those at the script stage.
- **Real voices.** A coach or announcer saying the line himself beats another graphic. 1.3 to 3.4 seconds each, 8 or 9 in a 12-minute video, dropped into the gap between two of Liam's sentences.
- **Open on one.** "Oh, he faked the slide!" and "With the first pick" (with the trap slamming shut on it) are the first sounds of the two videos. Then Liam starts.
- Listen to the sound already inside every clip you download. Most of the best lines were sitting there.
- Check every word of a quote with two speech-to-text models, on the quote alone. Put the speaker and the date on screen. If the name isn't captioned in the source, write THE TV CALL.
- Liam's recording is never touched. Only the silent gap gets wider. The music drops to a third and the effects to under a third while the quote plays. `bites.py` does this.
- Real quotes and clips can draw a copyright claim. Keep them short, and the video should still work if one has to come out.
- **Footage.** Throwback accounts, film historians, fans and beat reporters on X have clips that YouTube search never shows. Ask for one post at a time with pauses. About half have no video.
- Measure the share of moving footage before the first full render (`mov.py X`). Under about a third, go find more. The longest stretch without any should be under 30 seconds if footage exists.
- No footage of the real play? Dim a real photo or old film behind the graphic, not an empty room. Old film of other teams gets labelled: REAL 1933 FILM, DIFFERENT TEAMS.
- Crop out other companies' watermarks, burned-in captions and score boxes. Rebuild a table as our own graphic instead of showing someone else's.

## Checking the pictures (every one of these was a real mistake we caught)
- Every face, against the source title, the jersey or a caption. Two wrong players were in the #1 Pick video until an audit.
- A name on screen must sit on that person's picture. Mendoza's photo was behind "KIRK COUSINS, TRADED" until the last round.
- Every moving shot at its start and its end (`clipsheet.py`). TV logos, cut-off score bars and someone walking in front of the camera only show up there.
- Every circle that follows a player, every half second (`circ.py`). One slid off its player in the last second. Slowing the clip fixed it.
- The mood has to match the word. A head hanging down or an angry face does not say "happier".
- Every clock. Never make up digits for a game clock. Find the real times or leave it out.
- Every scoreboard in the background. Another game's score box had slipped in.
- Every underline, circle and cross-out at full size. A red line was crossing out the wrong team.
- Small labels over a crowd or jersey need a dark chip behind them, or nobody can read them.

## Shorts cut from a long video (set up 2026-12-31)
- No new voice credits: cut together lines Liam already recorded. Only shorten the pauses. Never change his speed.
- Score every story first with the claude-shorts sheet (AgriciDaniel/claude-shorts, MIT): hook 30%, makes sense alone 25%, emotion 20%, packed 15%, ending 10%. Pick stories that have real game clips.
- Never use the story that answers the long video's hook, and never name number 1.
- Shape: strongest line first (it can come from the end of the story), then the story, then the end card. Best if the ending leads back into the first line, so it loops.
- The hook words are already on screen in the very first frame. That frame is what people see while scrolling.
- Stay under 60 seconds. YouTube is stricter with claimed footage on Shorts over a minute.
- Tall crop: the window follows the player. Keep him between y 500 and 1050, big words around y 1200, captions at y 1395, nothing important below 1470 or right of 940.
- End card: the countdown list with only this player's name showing, "ONLY #6", "FULL VIDEO ON THE CHANNEL", like and subscribe pressed. Voice B says "And that's only number six. The full countdown is on the channel."
- The like and subscribe buttons also pop up once at 60-75% with clicks and no words, so the story does not stop.
- Never fill the bottom of a tall crop with a mirror image: it shows upside-down players. `fillbot()` in tall.py paints plain grass there instead.
- When a Short jumps back in time, say it out loud ("Three weeks earlier") and show it big. A small label is not enough.
- Leave the best play alone: one name card, captions, no other big words on top of it.
- New line needed but no credits? Look for the words in old recordings first (splice.py). Join words from lines that start the same way.

## One-person crime story (studied 2026-12-31, sent by the user)
"How a College Football Star Became FBI's Most Wanted" by Adam Wienckowski, 21:44, 1.46M views (checked). The channel has 4,480 subs (checked).

**His own channel is the lesson.** Same maker, same quality, 8 videos:
- Hits: Owen Hanson 1.4M, Pablo Escobar and Colombian football 954k, the hunt for Tom Brady's stolen jersey 884k. One person or one object, a sport everybody knows, and a crime.
- Misses: "I Exposed the NFL's Darkest Secret" 46k, WWE owner 20k, "I Exposed the UFC's Shady Secret" 10k, DraftKings 2.6k. A business or an issue, not a person in trouble.

**What to copy (measured from the first 5.5 minutes):**
- Opens on the most dangerous minute of the story, late in it (0:00-0:41): who, where, what he owes, then "One wrong word and he's dead. The question is, how did he get here?" The scene only comes back at about 14:59, so the question stays open for two thirds of the video.
- "One wrong word" is white text on black, nothing else, then one picture. Biggest line = emptiest screen.
- Slower than ours: 134 words a minute in the opening (ours is 163 overall). A new shot about every 2 seconds in the opening, 2.5-3.4 after. The cuts carry the speed, not the voice.
- The person tells about half of it himself, from old interviews. That is why it feels real.
- Money and deadlines go up all the way: $75,000 a day, $1M a day, owes $3.2M, owes $4M.
- Each chapter ends on the next problem ("why keep taking a cut when he can run the whole business?").
- Objects as graphics: labeled bottles, a stopwatch stopping at 4.60, a sealed envelope from each school, a tryout list on a door with one name.
- One joke for a light moment: a game-style "Achievement unlocked: First crime committed".
- Years and places on screen at every jump in time.
- Says "according to Owen" and "he claims" when only he can back it up.

**What not to copy:**
- The title stretches it. He was a walk-on, third-string tight end, and we found nothing saying he was on the FBI's Most Wanted list. Same problem as our Pickett line.
- Some pictures look AI-made (the kid in the driveway, the men with guns at the table). Our rule: use one only if it can pass.
- Long interview clips from other people's podcasts are the biggest claim risk. Keep them short and talk over the point.

## Clickable titles (from about 60 searches, 2026-12-31)
The user wants ideas "more click baity and virally engaging". What the huge titles share:
- **Somebody is accused or hiding something.** "The Game the NFL Wants YOU TO FORGET" 16.8M, the NCAA one 4.6M, "Most RIGGED Moments in NFL History" 4.2M, "These NFL Players Believe Their Super Bowls were Rigged. Why?" 3.8M on 65.8k subs.
- **One person, one shocking thing.** "He Was So Violent...The NFL BANNED Him" 912k, "He 'Died' On Live TV" 3.4M.
- **The same subject with a flat title dies.** "Gambling Scandals That Shocked Football" 2.9k. "I Exposed the NFL's Darkest Secret" 46k (says nothing real).
- Rule for ours: name one shocking TRUE thing, leave out the how or why. Title and cover say different things. If the shocking part is a claim, the title says who claims it or asks it as a question, and the video gives the denial too.
- **The user's 10K rule (2026-12-31):** don't pick an idea if a video over 10K views already covers the exact same topic. A new angle, or the same idea with a different person, is fine. Search the exact names before pitching.

## Long-form idea or Short idea? (2026-12-31)
The user: "these just feel like titles of shorts not long form". Right. "He Fumbled on Purpose" is one moment. Test: if the title's question can be answered in 60 seconds, it's a Short.
- A long title promises **a whole group** (Every, 7, These), **a question that needs 12 minutes** (Why, How), or **a story that keeps getting worse**.
- The one-moment line still gets used: as the cover text and as the Short that pushes the long video.
- **Find ideas by scanning whole small channels**, not only by searching our own ideas: `python newchannel/channel_scan.py @handle`. Look for 10x or more over that channel's usual. The idea came from AgriciDaniel/claude-youtube (MIT), which was read, not installed.

| Long video | Views | Subs | Times its usual |
|---|---|---|---|
| These NFL Players Believe Their Super Bowls were Rigged. Why? (36m) | 3.8M | 65.8k | 224x |
| Why You Shouldn't Win 15 Games In an NFL Season (15m) | 723k | 2,190 | 156x |
| These Cities NEED Pro Sports Teams (18m) | 320k | 6,490 | 39x |
| How The Longest Win Streaks in College Football Ended (31m) | 1.0M | 9,220 | 24x |
| Heisman Winners Who Never Played in the NFL (14m) | 169k | 678 | 17x |
| Every Time Someone Outsmarted The Entire NFL (40m) | 1.2M | 26k | 16x |
| 7 NFL Stars Who Lost Everything Within 5 Years (15m) | 1.7M | about 1,790 | 15x |

## Eight videos the user sent (2027-01-01)
Raw views fool you. Compare each one with what is normal for its own channel (`python newchannel/channel_scan.py @handle`).

| Video | Views | Channel's usual | Times |
|---|---|---|---|
| The War On Creativity In Modern Sports (The Rem Hive, 9 videos) | 129K | 1.1K | 117x |
| Every 2026 First Round Pick Already on Fraud Watch (Jayse NBA) | 115K | 6.6K | 18x |
| Meet the Worst NFL QB Ever (Stark Raving Sports) | 177K | 25K | 7x |
| What if College Football Didn't Have Conferences? (Dalton's Ideas) | 40K | 7K | 6x |
| The Fake Call That Cost An NFL Team $250,000 (FieldFlix) | 204K | 156K | 1.3x |
| 23 WR Recruits RANKED ABOVE Malachi Toney (TheHuddleHouse, one day old) | 8.4K | 10.5K | 0.8x |
| 17 QB Recruits RANKED ABOVE Jared Goff (TheHuddleHouse) | 6K | 10.5K | 0.6x |

How College Football's Losingest Team Won It All (g0at, 254K, almost two hours) couldn't be compared: the channel page didn't open.

- **On a "ranked above" list, the name sets the ceiling.** All 169 of TheHuddleHouse's long videos checked. Best result per quarterback: Baker Mayfield 226K, Shedeur Sanders 226K, Patrick Mahomes 165K, Joe Burrow 158K, Jalen Hurts 70K, Brock Purdy 64K, Dak Prescott 15K, Lamar Jackson 14K, Jared Goff 13K.
- **A flop doesn't kill a good idea.** The same star usually flopped first and hit on a later try, when the channel was bigger: Mayfield 2.8K then 226K, Mahomes 2.9K then 165K, Hurts 2.4K then 70K, Burrow 2.1K, 72K, then 158K. So if one of ours dies on a brand-new channel, redo it later with a new cover.
- **"PERFECT rated" is the strongest version.** Seven long videos, the middle one at 95K (best 401K and 290K). The 36 quarterback "ranked above" ones sit at 9K in the middle, and the whole channel at 2.2K.
- They've done Aaron Rodgers only as Shorts, about the three junior college quarterbacks ranked above him (36K and 10K). No long one.
- To list every long video on a channel without the Shorts: `yt-dlp --flat-playlist` on `https://www.youtube.com/playlist?list=UULF` plus the channel ID without its first two letters.
- **One big argument can carry a tiny channel.** The Rem Hive's other hit is also an argument (295K, 268x). Lists are safer, arguments go further.
- **Covers:** one or two big people, zero to five words, plain background, one color that pops. The words react to the title instead of repeating it ("Alone." "No Longer Needed" "It's looking bad"). Our first Lost Everything cover repeated it.

## Our cover style (version 3, 2027-01-02)
Steps and code: `covers/README.md`.

**What 324 covers showed.** Six best and six worst long videos from each of 27 sports channels, so channel size can't explain the difference.

| | Hits | Flops |
|---|---|---|
| One person on the cover | 54% | 56% |
| Three or more people | 30% | 26% |
| No words | 35% | 39% |
| One to four words | 56% | 47% |
| Five or more words | 9% | 14% |
| Arrow or circle (play clip channels) | 14 of 18 | 9 of 18 |

The top rows are 102 hits and 102 flops from 17 story channels, counted by eye.

- **The topic decides most of it.** Hits and flops on the same channel look alike. A great cover won't save a weak idea, so the 10K check and the idea come first.
- What leaned the right way: few words, more color (hits were more colorful on 18 of 25 channels), and a mark on the play.
- White words on a red strip or box: six hits, two flops. Some thumbnail guides say to avoid red and white because YouTube uses those colors. Our count is small. We tried the strip on version 2 and the user said it still wasn't at the level of the examples, so it's gone.
- **On our topics:** rule and trick videos win with a bright game frame and an arrow or circle. Videos about busts win with faces, a then and now, or a number ("26 years, 26 busts", "Total plays in NFL: 4"). "Drafted before" videos win with the star next to the draft list, his own name circled.

**Our style**
- **Start from one sharp press photo.** That is the whole difference. A screenshot of TV footage can't match it, whatever goes on top.
- Face or player fills about half the picture and looks toward the words.
- Plain dark textured wall in one color, or the photo's own background, dark and blurred.
- One to four big white serif words inside the picture. Small line, then one giant word. No strips, no stickers.
- Show the first thing people see in the video when you can. The fake slide does that.
- The best picture argues with the words: a 49ers cap and "Zero NFL games."
- Don't use a sad photo of today for someone who is doing well now (Maurice Clarett).
- Go easy on AI enlarging. Zoom in on the finished cover: smeared jersey numbers or painted skin mean turn it down and keep more of the real frame.
- Words on a picture of a gesture must match the gesture. A referee with both hands on the head is calling too many men on the field, so "That's legal?" would have been wrong.
- YouTube lets a channel test up to three covers on one video, once the channel has advanced features. Load A and B there when it does.

## What makes a video look AI (2027-01-02)
Gemini watched these through `watch/watch.py`. Times and counts are its own, only partly checked by us.

| | BobJuke (two videos) | The 1.5M cartel video |
|---|---|---|
| Uploads | 115 in two weeks, nearly all 7 to 8.5 minutes | small channel |
| Real person talking | never | about 34 times |
| Music | one loop the whole way | changes with the story, about 9 times |
| Pictures | stills with zooms and floating specks, same cards every time | old footage, interviews, documents, phone video |
| Opening | 2 to 5 seconds a shot | about 1.7 seconds a shot |

BobJuke's middle video has 349 views. One video (117K) is 38% of all the channel's views.

- **Fast cuts are not the problem.** The hit cuts faster than we do. Every shot is a new piece of proof, not an effect on an old one.
- Let the real person say it: interviews, press conferences, TV calls. Stop the narrator for it.
- Change the music when the story turns.
- One joke or format break the viewer hasn't seen from us before (the hit used a game-style "achievement unlocked").
- Never use: one look for every video, a caption under every line, specks, the same photo twice, a loop under everything.

## Getting to monetized (2027-01-02, from a 30-day plan video the user sent, checked)
**The video's numbers are going out of date.** For new channels, YouTube's ad tier goes from 4,000 to 8,000 qualified watch hours in 365 days (or 20M Shorts views in 90 days) on February 1, 2027. It still needs 1,000 subscribers. Source: YouTube Help and the YouTube blog, read through search excerpts because the pages are blocked here.
- The 500-subscriber tier (3 uploads in 90 days, 3,000 hours) gives fan funding and shopping, not ad money.
- Shorts feed watch time doesn't count toward the hours.
- 8,000 hours is about 120,000 views at 4 minutes watched, or 96,000 at 5. Minutes watched matter as much as views.

**Keep**
- Every video points to the next one that fits it, by name, in the last line and the end screen. Go back and add end screens to old videos once a better match is up.
- When one works, make the logical sequel, not a copy. Each video should be able to become a series.
- Study outliers: small channels where one video beat their normal by a lot (`covers/study.py`).
- Title and cover before the script. Editing last.
- Read four numbers: impressions, click rate, average view duration, returning viewers. Change one thing at a time.

**Skip or bend**
- "Shorts don't matter" is only true for watch hours. Ours stay at one per long video, as a door to it.
- Two or three long videos in week one: one good one a week beats that while the channel is new and the look is being fixed.
- Thirty days to monetized isn't realistic for us.

## First Team Football, studied (2027-01-02)
40 long videos, 7.3M views, middle video 109K. Gemini watched the top three, the last three and the one the user liked (college money, 235K). Counts are Gemini's.

| Video | Views | Shot length | Real audio | Host on camera |
|---|---|---|---|---|
| Joe Burrow | 793K | 1.5 to 2.5 s, 0.7 s in the opening | 9 | no |
| NFL technology | 765K | 1.5 to 3 s | 2 | no |
| Manning family | 687K | 2 to 3 s | 7 | no |
| College money (user's pick) | 235K | 2 to 4 s | 1 | no |
| Stadiums | 22K, one day old | 3 to 6 s | 3 | about 35% |
| Cold weather | 85K | 2 to 4 s | 10 in the first 6 minutes | about 15% |
| TV deals | 3.3K | 2 to 4 s | about 30, not checked | about 10% |

**Same in all seven**
- No word-by-word captions. Words on screen are only numbers, names, dates and highlighted article lines.
- The music changes with the story.
- Graphics explain something: family tree, map, trade diagram, how the SkyCam cables work, salary chart. None are decoration.

**Best ideas to borrow**
- One big question in the first 20 seconds, answered near the end. Burrow promises a "scary situation" at 0:05 and pays it off at 18:54.
- A strange true detail nobody knows (his dad's 200-to-1 Heisman bet).
- The line that closes one part opens the next ("And at LSU, he got his shot").
- Each video has its own paper, color and graphic style.

**Corrections to our own notes**
- Lots of real audio is good but not required: the top three have 9, 2 and 7. Ours have 8 and 9. Use it where it is the best moment, no quota.
- A face on camera is not required either.
- Voice: Gemini called the top three AI, then human, then AI again. Unknown.
