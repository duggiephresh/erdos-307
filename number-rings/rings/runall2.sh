#!/bin/bash
cd "$(dirname "$0")"
L="$1"
for r in $L; do
 IFS=: read t n nm <<< "$r"
 nice ./cs2 $t $n 3000 100000 3 0 1 > runs/${nm}_k3_B3000.txt 2>&1
 nice ./cs2 $t $n 400 100000 4 0 1 > runs/${nm}_k4_B400.txt 2>&1
 nice ./cs2 $t $n 120 100000 5 0 1 > runs/${nm}_k5_B120.txt 2>&1
 echo "done $nm $(date +%T)" >> runall2.log
done
