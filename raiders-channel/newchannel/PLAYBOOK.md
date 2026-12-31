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

## Transcripts
`yt-dlp --skip-download --write-auto-subs --sub-langs en --sub-format vtt -o "%(id)s" URL`, then `python3 transcript.py FILE.vtt`. Works on some videos. If YouTube asks for a sign-in, skip that video. No MCP server needed.
