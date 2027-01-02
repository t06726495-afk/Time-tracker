# Covers (version 3, 2027-01-02)

Covers are pictures, so they never go in this repo. Only the code is here.

## The look
- One sharp press photo of one person. The face or the player fills about half the picture.
- A plain dark wall in one color, or the photo's own background, dark and blurred.
- One to four white words in Source Serif 4 Black: a small line, then one giant word.
- Nothing important in the bottom right corner (the time badge sits there).
- The words react to the title and never repeat it.

## Steps for every new cover
1. `study.py sheet.png "search"` shows which covers beat their own channel on that topic.
2. `find.py TAG 25 "search"`, then `best.py TAG 24`, shows only the sharp stills. Both run inside `lvl/`.
3. Prove who it is: the video's title, a caption or the jersey number. Never by looks. `same.py` checks whether another named video uses the same photo.
4. Read the helmet and jersey lettering. Gibberish means the picture is AI-made, so skip it.
5. Cut out with `masks.py`, draw A and B as two different ideas.
6. Zoom in at full size: edges, halos, see-through spots.
7. `CHK=1 python3 lost_A.py` prints word contrast. Aim for 4.5 or more.
8. `phone.py` exports 1280x720 and draws the phone test. `mix.py` puts ours between the user's examples.
9. Check every word like a fact in the script.

Light and color changes are fine. Never change a face, body or jersey, never mirror a photo, never put someone in a place they weren't.

## Files
| File | Does |
|---|---|
| `photos.py` | Downloads the six photos |
| `masks.py`, `lattimore_shirt.py` | Cutouts (IS-Net, Apache-2.0), then adds Lattimore's shirt back |
| `K.py` | Shared tools |
| `lost_A.py` to `outsmarted_B.py` | One cover each |
| `phone.py`, `mix.py` | Export and tests |
| `find.py`, `best.py`, `same.py`, `study.py` | Finding and checking photos |

Set `WORK` to a folder that has `two/ed/isnet.onnx` and `thumb/fonts/SrcB.ttf`. Order: `photos.py`, `masks.py`, `lattimore_shirt.py`, the six covers, `phone.py`. `mix.py` also needs the user's examples saved as `lvl/refs.png`.

Font: Source Serif 4 (SIL Open Font License), `npm i @fontsource/source-serif-4`, turned into .ttf with fontTools.

## Photo sources (YouTube stills)
| Cover | Video | Channel |
|---|---|---|
| Lost A | `6dn1FMm766o` Marcus Lattimore, Getting Drafted by the San Francisco 49ers | Collin Kushner |
| Lost B | `Jueu3QZR71U` Marcus Lattimore's Story | MattBeGreat |
| Pick A | `xhGJ2coOuuo` The Texans Ruined David Carr | The Gameday Giants |
| Pick B | `qNRqjHjKL_k` This Crazy Stat Explains Bryce Young's Slow Start | The Way I See it |
| Outsmarted A | `4-_YxQZXuME` 2021 ACC Champion Pitt | see video |
| Outsmarted B | `7W0t-cr0sTc` What Did Dan Lanning Have To Say After Oregon's Loss To Indiana? | 105.1 The Fan |
