#!/bin/bash
cd /home/claude/fx/series
for n in "$@"; do
  while ! grep -q "DONE" log_vo_$n.txt 2>/dev/null; do sleep 20; done
  python audio.py $n > render_$n.log 2>&1 && python render_one.py $n >> render_$n.log 2>&1 && python mixcheck.py $n >> render_$n.log 2>&1
  echo "ALLDONE $n" >> render_$n.log
done
