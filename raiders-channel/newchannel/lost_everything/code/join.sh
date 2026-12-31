#!/bin/bash
# join.sh: new opening + rest of the first piece + pieces 01-15, with the finished sound
ffmpeg -v error -y -i mix.wav -af "volume=4.6dB,alimiter=limit=0.70:attack=2:release=60:level=false" -ar 48000 -c:a aac -b:a 256k audio2.m4a
(for i in newp/i0 newp/i1 newp/i2a newp/i2b newp/i3 newp/r0; do echo "file '$i.mp4'"; done; for i in $(seq -w 1 15); do echo "file 'parts/$i.mp4'"; done) > list2.txt
ffmpeg -v error -y -f concat -safe 0 -i list2.txt -i audio2.m4a -map 0:v -map 1:a -c copy -movflags +faststart out/7_college_stars_who_lost_everything.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -show_entries format=duration,size -of default=nw=1 out/7_college_stars_who_lost_everything.mp4
