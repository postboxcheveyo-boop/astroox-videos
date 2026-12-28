sonne-aus-3d - 28.12.2026. Alte Helmut-Zeilen aus takes/sonne-aus (helmut_alt), 7 neue Zeilen helmut_neu (220 Credits), Oxi neue Stimme (67 Credits).
ElevenLabs: Helmut Flow Ct7ZgViQVgEtOJ0rLNjH (gen HIC1Ma0zOmoJGgYwlqQr), Oxi Flow 13wvPeRVyR2u1hNmFseS (gen RaDwsObJ2imdpZhS78FR)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/sonne-aus-3d):
  python3 $T/mischen.py ; python3 vo_split.py sonne-aus-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py sonne-aus-3d && python3 words_el.py sonne-aus-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py sonne-aus-3d
