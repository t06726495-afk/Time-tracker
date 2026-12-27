#!/bin/bash
# renders only from frame $1 on, in four parts (n0..n3), then done2.txt
cd "$(dirname "$0")"; rm -f n?.mp4 done2.txt; A=$1; N=$(python3 -c "import plan;print(plan.N)"); L=$((N-A))
for i in 0 1 2 3; do python3 render.py part $((A+i*L/4)) $((A+(i+1)*L/4)) n$i.mp4 2> n$i.log & done; wait; date +%s > done2.txt
