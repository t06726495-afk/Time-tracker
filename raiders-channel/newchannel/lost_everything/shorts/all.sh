#!/bin/bash
# all.sh: renders the three Shorts in pieces, four at a time
for n in prothro clarett dyer; do T=$(SHORT=$n python3 -c "import short; print(round(short.TOT*60))"); for a in $(seq 0 420 $((T-1))); do b=$((a+420)); [ $b -gt $T ] && b=$T; echo "$n $a $b"; done; done > jobs.txt
xargs -P4 -L1 bash -c 'SHORT=$0 python3 short.py part $1 $2 seg/$0_$(printf %05d $1).mp4' < jobs.txt; echo ALL3DONE
