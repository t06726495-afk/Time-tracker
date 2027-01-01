# Covers (version 2, 2027-01-01)

Covers are pictures, so they never go in this repo. Only the code is here.

## The look
- One real photo or a real frame from the video, bright enough to stand out on a dark page.
- One to four words in Source Serif 4 Black, ending in a period.
- The words sit on a torn strip of red paper. That strip is our signature, so people know it's us without a channel name.
- On a play, one circle around the thing to look at.
- The words react to the title and never repeat it.

## Steps for every new cover
1. **Study first.** `python study.py sheet.png "search" "search"` shows which covers beat their own channel on that topic. Takes about 20 seconds. No account, no key.
2. Look through the video's own clips for one real moment. Open the original photo before changing its colors.
3. Draw A and B. They should be different ideas, not the same one in two colors.
4. Run `phone.py`: 168 and 120 pixels wide, time badge on, dark, light, and black and white. Nothing important in the bottom right corner.
5. Run `study.py` again with `--ours cover.jpg` to see ours on the page with the real ones.
6. Look at it full size for bad cutouts, halos and faces that look AI-made.
7. Check every word like a fact in the script. If sources disagree, it stays off the cover.

Naming: a new idea gets a new letter, a touch-up of the same idea gets a number (A, A2, B).

## Files
| File | Makes |
|---|---|
| `study.py` | The winning covers on any topic, with ours mixed in if you want |
| `T.py` | Shared tools: torn strip, marker circle, cutouts, text, contrast check |
| `cut.py` | Cuts people out of photos (IS-Net, Apache-2.0) |
| `slide_frame.py`, `slide_enlarge.py` | Pulls the fake slide frame out of the replay and enlarges it (Real-ESRGAN, BSD-3) |
| `lost_A.py`, `lost_B.py` | Lost Everything |
| `pick_A.py`, `pick_B.py` | #1 Pick |
| `outsmarted_A.py`, `outsmarted_B.py` | Outsmarted |
| `phone.py` | Saves everything at 1280x720 and does the phone test |
| `sheet.py` | Side-by-side pictures to show the user |

Set `WORK` to the folder that holds `lost/`, `two/` and `thumb/`, go into `thumb/`, then run the scripts. Order: `cut.py pr cd la yg`, the two slide scripts, the covers, `phone.py`.

Fonts are free to use (SIL Open Font License): `npm i @fontsource/source-serif-4`, turned into .ttf with fontTools and saved as `thumb/fonts/SrcB.ttf`. Inter was already installed.
