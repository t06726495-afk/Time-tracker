#!/bin/bash
# final checks on one finished Short: size, loudness, black/frozen frames, spoken words, frame sheet
F=../../$1.mp4; T=c_$1
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames -of compact $F > $T.a
ffmpeg -hide_banner -nostats -i $F -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):" >> $T.a &
ffmpeg -hide_banner -nostats -i $F -an -vf "scale=180:320,blackdetect=d=0.05:pix_th=0.06,freezedetect=n=0.0006:d=0.5" -f null - 2>&1 | grep -oE "black_start.*|freeze_(start|duration).*" > $T.b &
ffmpeg -v error -y -i $F -vf "fps=1/1.5,scale=216:384,tile=18x1" -frames:v 1 $T.jpg &
python3 tr.py $F 0 40 > $T.c 2>/dev/null & wait; echo "== $1"; cat $T.a $T.b $T.c
