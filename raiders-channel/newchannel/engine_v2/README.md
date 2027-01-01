# engine_v2: the code behind the two long videos of January 2027

Code only. No video, photo or audio files are kept here. `WORK` stands for the work folder and `REPO` for this repo, so fix those two paths before running anything.

## find/ : getting pictures and footage
- `ytg.py SET`: stills from public YouTube thumbnails (`SET.q` holds "key search words" lines).
- `xslow4.py list.txt`: videos from public X posts, one at a time with a pause. Lines must be `user/ID`. Asking for several at once gets refused.
- `views.py`: YouTube search with view counts, for the 10K rule.
- `strip.py file t0 t1 n out.jpg`: contact sheet of a clip.

## edit/ : building a video (`o` = Outsmarted, `n` = #1 Pick)
1. `voice2.py` joins Liam's takes and caps the pauses. `words_X.json` has every word's time.
2. `photos.py` + `prep.py` cut and clean the pictures. `clips.py` cuts the footage.
3. `plan_o.py` / `plan_n.py`: one line per shot, timed to words. `W_('word',2)` is the third time he says it in that passage.
4. Checks before a render: `late.py plan_X` (loops that grab the wrong value), `early2.py X` (things that show up before he says them).
5. `render.py at t…` for single frames, `rend.sh X [pieces]` for the real thing (21-second pieces, four at a time, from a frozen copy of the code).
6. `mix_X.py` builds the sound from the events in the plan, `join.sh X name` puts it on the picture and sets the loudness.
7. Checks after: `watch.py` (sheet of every shot), `gap.py X frames` (spots where nothing changes), `mixchk.py` (whisper listens to the finished sound).
8. More checks, each one added because it caught a real mistake:
   - `clipsheet.py X out_`: every moving shot at its start and end. Finds TV logos, score bars and people walking past the camera.
   - `trkt.py X` lists when each circle is on, `circ.py X out name t0 t1…` shows it every half second.
   - `csheet.py clip step out`: a contact sheet of one clip, for picking the right moment.
   - `bright.py X frames` (dark share), `mov.py X` (share of moving footage), `pcat.sh X out.jpg t…` (full-size frames from finished pieces).
   - `wchk.sh X file name`: whisper on the whole finished video, in four parts at once.
9. Real quotes: `bites.py` cuts and levels them, `qt.py` draws the words on screen in time.

## announcer_takes/ : the announcer voice for the title cards
See `../announcer/VOICE_B.md`.
