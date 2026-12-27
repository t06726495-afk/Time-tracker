#!/bin/bash
# renders the Shorts in two halves each, joins them and sets loudness: ./go.sh B J M
cd "$(dirname "$0")"; rm -f done.txt
for k in "$@"; do ( export SK=$k; N=$(python3 -c "import plan;print(plan.N)"); H=$((N/2)); nice -n 5 python3 render.py part 0 $H p_${k}0.mp4 2> p_${k}0.log & nice -n 5 python3 render.py part $H $N p_${k}1.mp4 2> p_${k}1.log & wait
 printf "file 'p_${k}0.mp4'\nfile 'p_${k}1.mp4'\n" > l_$k.txt; case $k in B) O=Short_1_Saquon;; J) O=Short_2_Mailata;; M) O=Short_3_Metcalf;; esac
 read I TP L TH OF <<< $(ffmpeg -hide_banner -i mix_$k.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p' | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['input_i'],d['input_tp'],d['input_lra'],d['input_thresh'],d['target_offset'])")
 ffmpeg -v error -y -f concat -safe 0 -i l_$k.txt -i mix_$k.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$I:measured_TP=$TP:measured_LRA=$L:measured_thresh=$TH:offset=$OF:linear=true,aresample=48000" -c:a aac -b:a 192k -movflags +faststart ../../$O.mp4 ) & done; wait; date +%s > done.txt
