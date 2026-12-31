# Voice B: the saved trailer announcer

The user picked this voice on 2026-12-31 for reading names on title cards, and asked to keep it for later. Deep, calm, movie trailer feel. Liam still does all the narration.

**How to use him again:** `voice_b.py` does everything (instructions at the top of the file).
1. `python voice_b.py ref` downloads his 4 recordings and rebuilds the reference clip. It comes out identical every time.
2. `python voice_b.py say NAME "Number seven... Michael Dyer." 21 34` records the line twice. Keep the better one.
3. Cut out the part you need with `pick.py`, then `python voice_b.py finish IN.wav OUT.wav` for the trailer sound.

**What works**
- Always give him a lead-in ("Number seven...") and cut it off. A name alone glitches.
- Check the front of the cut. The end of "seven" can stick to the next word.
- Spell hard names how they sound: Perrilloux is "Perraloo", Clarett is "Kluh-rett" (plain "Clarett" came out with the stress in the wrong place).
- Turn the music and booms down to about 40% while he talks.
- Good for names, numbers and titles. Not for long narration.

**Credit line (needed in the description of every video he is in):**
Announcer voice made with the VCTK Corpus (Veaux, Yamagishi, MacDonald), CC BY 4.0

He is speaker p345 in VCTK, a set of recordings made for building speech tools. Licence: https://creativecommons.org/licenses/by/4.0/ and source: https://doi.org/10.7488/ds/2645
