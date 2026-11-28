#!/bin/bash
PY=~/Projects/erdos-307/.venv/bin/python
while read -r r m b k; do
  f=out_${r}_${m}_${b}_${k}.txt
  nice $PY search.py $r $m $b $k > $f 2>&1
  echo "== $r $m $b $k: $(grep -c HIT $f) hitlines; $(tail -1 $f)"
done
