#!/bin/bash
# jn.sh NAME OUT: joins the pieces with the finished sound
for f in seg/$1_*.mp4; do echo "file '$f'"; done > $1.txt
ffmpeg -v error -y -f concat -safe 0 -i $1.txt -i $1.m4a -map 0:v -map 1:a -c copy -movflags +faststart $2
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames -show_entries format=duration,size -of csv=p=0 $2
