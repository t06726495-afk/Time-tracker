# pcat.sh v out t1 t2 ... : full frames straight from the rendered pieces (21 s each), 2 across
v=$1; o=$2; shift 2; i=0; rm -f ../ck/_h*.jpg
for t in "$@"; do p=$(python3 -c "print('%02d %.3f'%(int($t//21),$t%21))"); set -- $p; ffmpeg -y -v error -ss $2 -i pc/${v}_$1.mp4 -frames:v 1 -vf "scale=990:-1,drawtext=text='$t':x=w-110:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black" -q:v 3 ../ck/_h$(printf %02d $i).jpg & i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait
python3 - "$o" <<'P'
import cv2,glob,sys,numpy as np
F=[cv2.imread(f) for f in sorted(glob.glob('../ck/_h*.jpg'))]
while len(F)%2: F.append(F[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(F[i:i+2]) for i in range(0,len(F),2)]),[1,86]); print(len(F))
P
