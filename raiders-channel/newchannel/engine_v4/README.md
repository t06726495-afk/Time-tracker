# engine_v4: the contact sheet look (Lost Everything version 2, 2027-01-02)

A light table with a strip of seven film frames, a red grease pencil, a film countdown, and real photos and clips that fill the screen. Code only: no video, photo or audio. `WORK` is the work folder and `REPO` is this repo.

Copy `engine_v2/edit/`, then `engine_v3/`, then these files into one work folder. `plan5.py` is the shot list and `film.py` draws everything new.

- `plan5.py` every shot, timed to the spoken words.
- `film.py` the strip, the title frames, the light table, the prints, the countdown, the shades behind words.
- `music_l.py` and `mix_l.py` a different music feel for each player, plus camera, pencil, film and card sounds. No effects over injury, illness or death.
- `bash rend.sh` renders 21-second pieces. `bash rend.sh 4 9` redoes only those two and joins everything again.
- `atl.py out.jpg t0 t1 step` draws the plan at those times without rendering. `qs.py out.jpg 4 5` looks at finished pieces.
- `wc.py video.mp4` listens to the finished video and lists script words it did not hear.
- `join.sh` puts the sound on and sets the loudness.
