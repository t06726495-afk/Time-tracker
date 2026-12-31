#!/bin/bash
# go_i.sh: renders the new opening (0-1815) in four pieces; r0 is the rest of the old first piece (1530-2520)
export PLAN=plan_i; rm -f newp/i*.mp4
[ -f newp/r0.mp4 ] || (unset PLAN; python3 render.py part 1530 2520 newp/r0.mp4)
for q in "0 0 480" "1 480 960" "2 960 1400" "3 1400 1815"; do set -- $q; (python3 render.py part $2 $3 newp/i$1.mp4; echo i$1) & done; wait; echo ALLDONE
