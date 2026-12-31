#!/bin/bash
# go.sh [first last]: renders 42-second pieces, four at a time
mkdir -p parts; T=$(python3 -c "from plan import TOT; print(int(TOT*60))" 2>/dev/null); N=2520; L=$(( (T+N-1)/N ))
for i in $(seq ${1:-0} ${2:-$((L-1))}); do a=$((i*N)); b=$((a+N)); [ $b -gt $T ] && b=$T; echo "$i $a $b"; done | xargs -P4 -L1 bash -c 'python3 render.py part $1 $2 parts/tmp_$0.mp4 && mv parts/tmp_$0.mp4 parts/$(printf %02d $0).mp4 && echo done $0' 
echo ALLDONE
