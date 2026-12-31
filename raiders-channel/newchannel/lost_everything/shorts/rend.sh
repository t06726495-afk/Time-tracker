#!/bin/bash
# rend.sh NAME workers: renders one Short in pieces and joins it with its sound
n=$1; T=$(SHORT=$n python3 -c "import short; print(round(short.TOT*60))"); S=480; mkdir -p seg; rm -f seg/${n}_*.mp4
for a in $(seq 0 $S $((T-1))); do echo $a; done | SHORT=$n xargs -P$2 -I{} bash -c "b=\$(({}+$S)); [ \$b -gt $T ] && b=$T; python3 short.py part {} \$b seg/${n}_\$(printf %05d {}).mp4"
echo "rendered $n $T"
