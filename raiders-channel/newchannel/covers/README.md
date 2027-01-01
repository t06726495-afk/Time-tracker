# Covers (new style, 2027-01-01)

The user asked "can you make better thumbnails". The old ones had thick outlines, ray bursts and metal spikes. The ones the user sends as examples are one real photo and a few plain words.

Covers are pictures, so they never go in this repo. Only the code is here.

## The look
- One real photo or a real frame from the video. Full screen, or people cut out on a plain textured background.
- One to four words, in Source Serif 4 Black, ending in a period. White on dark photos, black and red on light ones.
- No outline around the letters, just one soft shadow.
- One color that pops. Torn paper edges when two pictures or a headline meet.
- The words react to the title and never repeat it.

## Before sending a cover
1. Run `phone.py`. It draws YouTube's time badge on and shows the covers 168 and 120 pixels wide, in dark mode, light mode and black and white.
2. Keep words out of the bottom right: nothing past three quarters of the way across in the bottom quarter.
3. Look at it full size for cutout mistakes and smeared faces. If a face looks AI-made, use another photo.
4. Check every word like a fact in the script. If sources disagree, it stays off the cover.

## Files
| File | Makes |
|---|---|
| `T.py` | Shared tools: cutouts, black and white, torn paper, text, shadows |
| `cut.py` | Cuts people out of photos (IS-Net, Apache-2.0) |
| `slide_frame.py`, `slide_enlarge.py` | Pulls the fake slide frame out of the replay and enlarges it (Real-ESRGAN, BSD-3) |
| `lost_A.py`, `lost_B.py` | Lost Everything |
| `pick_A.py`, `pick_B.py` | #1 Pick |
| `outsmarted_A.py`, `outsmarted_B.py` | Outsmarted |
| `phone.py` | Saves everything at 1280x720 and does the phone test |
| `sheet.py` | Old covers next to the new ones |

Set `WORK` to the folder that holds `lost/`, `two/` and `thumb/`, go into `thumb/`, then run the scripts. Order: `cut.py pr cd la pe yg`, the two slide scripts, the covers, `phone.py`.

Fonts are free to use (SIL Open Font License): `npm i @fontsource/source-serif-4`, turned into .ttf with fontTools and saved as `thumb/fonts/SrcB.ttf`. Inter was already installed.
