#!/bin/bash
cd "$(dirname "$0")"
t=$1; n=$2; nm=$3
nice ./cs2 $t $n 900 200000 4 0 1 > runs/${nm}_k4_B900.txt 2>&1
nice ./cs2 $t $n 250 200000 5 0 1 > runs/${nm}_k5_B250.txt 2>&1
echo "big $nm $(date +%T)" >> runbig.log
