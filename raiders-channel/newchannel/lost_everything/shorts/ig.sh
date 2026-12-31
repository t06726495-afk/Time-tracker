#!/bin/bash
# ig.sh NAME: the Instagram version. Re-renders only the pieces with a button or the end card, borrows the rest from the YouTube version
n=$1; IG=1 SHORT=$n python3 - > ig_$n.txt <<'P'
import short as s
T=round(s.TOT*60); H=[(t*60-40,t*60+90) for k,t,*_ in s.EV if k=='sub' and t<s.TC]+[(s.TC*60-10,T)]
for a in range(0,T,420): print(s.NM,a,min(a+420,T),int(any(x<a+420 and y>a for x,y in H)))
P
rm -f seg/ig_${n}_*; while read -r m a b x; do p=$(printf %05d $a); [ $x = 0 ] && ln -s ${n}_$p.mp4 seg/ig_${n}_$p.mp4; done < ig_$n.txt
grep " 1$" ig_$n.txt | IG=1 xargs -P${2:-2} -L1 bash -c 'SHORT=$0 python3 short.py part $1 $2 seg/ig_$0_$(printf %05d $1).mp4'
IG=1 SHORT=$n python3 smix.py; for f in seg/ig_${n}_*.mp4; do echo "file '$f'"; done > j_$n.txt
ffmpeg -v error -y -f concat -safe 0 -i j_$n.txt -i ${n}_ig.m4a -map 0:v -map 1:a -c copy -movflags +faststart $3; echo IGDONE $n
