#!/bin/bash
# Aufnahmen -> Zeiten, ohne Credits: bash bauen.sh
set -e
cd /home/claude/fx/series; T=../takes/perihel-3d; python3 $T/mischen.py; T=/home/claude/astroox-videos/factory/takes/perihel-3d
python3 vo_split.py perihel-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python3 word_times.py perihel-3d && python3 words_el.py perihel-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python3 ../series3d/mk3d.py perihel-3d
