#!/bin/bash
cd "$(dirname "$0")"
for r in "0 2 m2" "1 2 d7" "1 3 d11" "1 5 d19" "1 11 d43" "1 17 d67" "1 41 d163"; do
 set -- $r
 nice ./cs2 $1 $2 3000 100000 3 0 1 > r_$3_k3_B3000.txt 2>&1
 nice ./cs2 $1 $2 400 100000 4 0 1 > r_$3_k4_B400.txt 2>&1
 echo "done $3 $(date +%T)" >> runall.log
done
echo ALLDONE >> runall.log
