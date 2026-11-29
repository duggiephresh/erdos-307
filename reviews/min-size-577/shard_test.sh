#!/bin/zsh
# Shard/thread partition test: union of shards (and any thread/split setting) must equal the 1-thread run.
cd ${0:a:h}
X=$1; N=$2; D=$3; shift 3
T="--target-num $N --target-den $D $@"
nice -n 15 ./mpv2 $X ${=T} | grep LEAF | sort > sh_ref.txt
for sd in 1 3 25; do
  rm -f sh_u.txt
  for i in 0 1 2; do nice -n 15 ./mpv2 $X ${=T} --threads 4 --split-depth $sd --shard $i/3 2>>sh_err.txt | grep LEAF >> sh_u.txt; done
  echo "X=$X t=$N/$D $@ split=$sd: ref=$(wc -l < sh_ref.txt) union=$(wc -l < sh_u.txt) uniq=$(sort -u sh_u.txt | wc -l) diff=$(sort sh_u.txt | diff - sh_ref.txt | wc -l)"
done
