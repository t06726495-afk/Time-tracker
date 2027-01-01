# full.sh file out t1 t2 ... : full frames of a finished video, 2 across
f=$1; o=$2; shift 2; i=0; rm -f WORK/two/ck/_g*.jpg
for t in "$@"; do ffmpeg -y -v error -ss $t -i $f -frames:v 1 -vf "scale=990:-1,drawtext=text='$t':x=w-110:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black" -q:v 3 ../ck/_g$(printf %02d $i).jpg & i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait
python3 - "$o" <<'P'
import cv2,glob,sys,numpy as np
I=[cv2.imread(f) for f in sorted(glob.glob('../ck/_g*.jpg'))]; I+=[np.zeros_like(I[0])]*(len(I)%2); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]),[1,86])
P
