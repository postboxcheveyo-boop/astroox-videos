sonne-planeten-3d - 31.12.2026. Alte Helmut-Zeilen aus takes/sonne-planeten (helmut_alt), 9 neue Zeilen helmut_neu (347 Credits), Oxi neue Stimme (43 Credits).
ElevenLabs: Helmut Flow J07S8gXHcmIHBKjuikX8 (gen 7ByY2znI7n1UoCsDNC2z), Oxi Flow 1PvwfZP0EsEsZn8zSq7m (gen zXaWKXaRjOREVusaoNFN)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/sonne-planeten-3d):
  python3 $T/mischen.py ; python3 vo_split.py sonne-planeten-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py sonne-planeten-3d && python3 words_el.py sonne-planeten-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py sonne-planeten-3d
