#!/bin/bash
# re.sh NAME TOTAL workers start...: renders only these pieces again
n=$1; T=$2; k=$3; shift 3; for a in "$@"; do echo $a; done | SHORT=$n xargs -P$k -I{} bash -c "b=\$(({}+480)); [ \$b -gt $T ] && b=$T; python3 short.py part {} \$b seg/${n}_\$(printf %05d {}).mp4"
