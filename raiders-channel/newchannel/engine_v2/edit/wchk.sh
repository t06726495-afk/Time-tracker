# wchk.sh v file out : listens to the finished mix in four parts, one after the other
for i in 0 1 2 3; do timeout 500 python3 mixchk.py $1 $2 $i 4 ${4:-2} > ../ck/$3$i.txt 2>&1; done
