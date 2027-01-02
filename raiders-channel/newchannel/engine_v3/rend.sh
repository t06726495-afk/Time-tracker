# rend.sh v [piece numbers...] : renders 21-second pieces (all, or just the named ones), 4 at a time, then joins them
v=$1; shift; export VID=$v PLAN=plan_$v; cd WORK/two/ed2; mkdir -p pc out; S=$(cd ..; pwd)/snap_${v}_$$; mkdir -p $S; cp *.py $S/; for f in *; do case $f in *.py|__pycache__|out|pc|fr) ;; *) ln -s $(pwd)/$f $S/$f;; esac; done   # a frozen copy of the code, so edits during a render can't mix versions
T=$(python3 -c "
import json; q=json.load(open('words_$v.json')); print(int((q[-1][2]+16)*60))")
n=$(( (T+1259)/1260 )); L="$*"; [ -z "$L" ] && L=$(seq 0 $((n-1)))
echo "frames $T pieces $n doing: $L"; date
echo $L | tr ' ' '\n' | xargs -P ${J:-4} -I{} sh -c 'a=$(( {}*1260 )); b=$(( a+1260 )); [ $b -gt '$T' ] && b='$T'; OMP_NUM_THREADS=1 python3 '$S'/render.py part $a $b pc/'$v'_$(printf %02d {}).tmp.mp4 && mv pc/'$v'_$(printf %02d {}).tmp.mp4 pc/'$v'_$(printf %02d {}).mp4 && echo done {} $(date +%T)'
rm -rf $S; ls pc/${v}_??.mp4 | sed "s#pc/#file '#;s#\$#'#" > pc/$v.txt; ffmpeg -y -v error -f concat -safe 0 -i pc/$v.txt -c copy out/${v}_video.mp4 && ffprobe -v error -show_entries format=duration -of csv=p=0 out/${v}_video.mp4; date
