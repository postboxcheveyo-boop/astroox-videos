#!/bin/bash
cd /home/claude/fx/series
for n in "$@"; do
  python make_vo.py $n > log_vo_$n.txt 2>&1 && python word_times.py $n >> log_vo_$n.txt 2>&1 && echo "DONE $n" >> log_vo_$n.txt
done
