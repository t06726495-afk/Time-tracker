#!/bin/bash
# renders the video in four parts at once, then done.txt
cd "$(dirname "$0")"; rm -f part*.mp4 done.txt
N=$(python3 -c "import plan;print(plan.N)")
for i in 0 1 2 3; do python3 render.py part $((i*N/4)) $(((i+1)*N/4)) part$i.mp4 2> part$i.log & done; wait; date +%s > done.txt
