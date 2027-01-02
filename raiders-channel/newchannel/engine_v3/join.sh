# join.sh v name : puts the mix on the picture, sets the loudness
v=$1; n=$2; cd WORK/two/ed2
ffmpeg -y -v error -i out/${v}_video.mp4 -i mu/mix_$v.wav -map 0:v -map 1:a -c:v copy -af "volume=${G:-4.6}dB,alimiter=limit=0.70:attack=2:release=60:level=false" -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart out/$n.mp4; ffmpeg -hide_banner -nostats -i out/$n.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -vE "Parsed_ebur128_0.*t:" | grep -E "I:|LRA:|Peak:" ; ls -la out/$n.mp4
