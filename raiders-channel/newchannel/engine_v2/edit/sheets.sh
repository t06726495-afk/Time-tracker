# sheets.sh v i0 i1 frac name : contact sheet in 3 parallel pieces, 640x360 tiles
v=$1; a=$2; b=$3; f=$4; n=$5; export VID=$v PLAN=plan_$v; s=$(( (b-a+2)/3/3*3 )); [ $s -lt 3 ] && s=3
for j in 0 1 2; do x=$((a+j*s)); y=$((x+s)); [ $j = 2 ] && y=$b; [ $x -lt $b ] && python3 render.py sheet ../ck/$n$j.jpg $x $y $f & done; wait
python3 - <<P
import cv2,numpy as np,os
R=[cv2.imread('../ck/$n%d.jpg'%j) for j in range(3) if os.path.exists('../ck/$n%d.jpg'%j)]; cv2.imwrite('../ck/$n.jpg',np.vstack(R),[1,86]); [os.remove('../ck/$n%d.jpg'%j) for j in range(3) if os.path.exists('../ck/$n%d.jpg'%j)]
P
