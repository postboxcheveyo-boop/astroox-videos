#!/bin/bash
# usage: convert.sh <name> fakt|story   — split, time, render and check one converted short
n=$1; mode=$2; cd /home/claude/fx/series
python vo_split.py $n ../takes/$n/helmut.mp3 --oxi ../takes/$n/oxi.mp3 --tempo 1.1 2>&1 | tail -1
python word_times.py $n >/dev/null 2>&1 || echo WT_FAIL
if [ "$mode" = fakt ]; then python mkdur.py $n --fakt | tail -1; else python mkdur.py $n --min60 | tail -1; fi
v=vid_${n//-/_}.py; grep -q oxi_scene $v || printf '\nfrom oxi import oxi_scene\ndef post(V, im, t, i): return oxi_scene(im, V, t, "%s")\n' $n >> $v
python audio.py $n >/dev/null 2>&1 || echo AUDIO_FAIL
python render_new.py $n $n > /tmp/r_$n.log 2>&1 || { echo RENDER_FAIL; tail -3 /tmp/r_$n.log; }
python mixcheck_new.py $n 2>&1 | grep MEAN
echo "# vo_split.py $n helmut.mp3 --oxi oxi.mp3 --tempo 1.1 ; word_times.py ; mkdur.py --$( [ $mode = fakt ] && echo fakt || echo min60 )" > ../takes/$n/README.txt
