sonne-flug-3d - 2.1.2027. Alte Helmut-Zeilen aus takes/sonne-flug (helmut_alt), 8 neue Zeilen helmut_neu (565 Credits), Oxi neue Stimme (88 Credits).
ElevenLabs: Helmut Flow sRDjdi62A5kH4BY0AbAw (gen cm7GsGaYiFVDIst0AC8V), Oxi Flow p70fw8BuADmD7iQbACmu (gen ActJEzrsB5kUjuA2poxR)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/sonne-flug-3d):
  python3 $T/mischen.py ; python3 vo_split.py sonne-flug-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py sonne-flug-3d && python3 words_el.py sonne-flug-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py sonne-flug-3d
