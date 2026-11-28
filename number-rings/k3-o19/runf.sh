#!/bin/bash
# usage: runf.sh B smin smax tag...
B=$1; s0=$2; s1=$3; shift 3
for nm in "$@"; do
 case $nm in d11) a="1 3 11";; d19) a="1 5 19";; d7) a="1 2 7";; m2) a="0 2 8";; d43) a="1 11 43";; esac
 start=$(date +%s)
 nice -n 15 perl -e 'alarm shift; exec @ARGV' 1100 ./frame2 $a $B $s0 $s1 > f_${nm}_B${B}_s${s0}-${s1}.txt
 echo "== $nm B=$B $(( $(date +%s)-start ))s"; grep FUNNEL f_${nm}_B${B}_s${s0}-${s1}.txt; echo "hits $(grep -c HIT f_${nm}_B${B}_s${s0}-${s1}.txt)"
done
