#!/bin/bash
# pcfr.sh v dir piece ... : low-res frames (4 a second) straight from rendered pieces
v=$1; d=$2; shift 2
for p in "$@"; do n=$((10#$p)); nice -n 5 ffmpeg -v error -y -threads 1 -i pc/${v}_$p.mp4 -vf "fps=4:start_time=0,scale=480:270:flags=area" -q:v 4 -start_number $((n*84+1)) fr/$d/%05d.jpg; done
