# engine_v3: the two looks made on 2027-01-02

Only the files that are new or changed since `engine_v2/edit/`. Copy `engine_v2/edit/` into a work folder first, then put these on top. `WORK` is the work folder and `REPO` is this repo, so fix those two paths before running anything. Code only: no video, photo or audio.

## What each new file does
- `look.py` is the style layer. `VID=o` is the coach's chalkboard (Outsmarted). `VID=n` is the bright draft room with index cards and marker (#1 Pick). It changes fonts, labels, stamps, backgrounds and cuts without touching the shot list.
- `look3.py` redraws the big graphics for each look: title cards, field, clocks, lists, trade boards, the draft card.
- `qt.py` puts real quotes on screen one line at a time, as they are said.
- `mixlib.py` makes the sound. Chalk and a film projector are made from scratch. Small sounds keep 0.9 seconds of air between them. There are no whooshes on cuts after the opening.
- `sh.py v a b frac out.jpg` draws shots a to b on one sheet. `pk.py v out.jpg frac i j k` draws only the shots you name.
- `empt.py file [limit]` finds empty or frozen picture in a finished video. It works in gray, so red on green looks empty to it. Look at the frames before believing it.
- `up.py` sends a small copy to Gemini. `p_crit.txt` is the first review prompt and `p_crit2.txt` is the second one. The key comes from the environment. Ask the user before sending any unposted video.

## Making the next look
Don't reuse these two. Write a new branch in `look.py` with its own fonts, background, label and stamp, and a new set of graphics like `look3.py`. Then draw every shot with `sh.py` before rendering.
