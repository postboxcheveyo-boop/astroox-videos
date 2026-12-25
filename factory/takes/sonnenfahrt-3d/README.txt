sonnenfahrt-3d - 25.12.2026. Alte Helmut-Zeilen aus takes/sonnenfahrt (helmut_alt), 6 neue Zeilen helmut_neu (202 Credits), Oxi neue Stimme (31 Credits).
ElevenLabs: Helmut Flow z2YCNB6XpBoVbVZ8iqPE (gen MvBpvfLUWZcijurZfKFC), Oxi Flow CmJT2XDSfYcNbAD7CS19 (gen mhR0GnY2BQ3PtfSJjOda)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/sonnenfahrt-3d):
  python3 $T/mischen.py ; python3 vo_split.py sonnenfahrt-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py sonnenfahrt-3d && python3 words_el.py sonnenfahrt-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py sonnenfahrt-3d
