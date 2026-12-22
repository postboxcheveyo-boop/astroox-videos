ehtfoto-3d - 22.12.2026. Alte Helmut-Zeilen aus takes/ehtfoto (helmut_alt), neue Zeilen helmut_neu (313 Credits), Oxi neue Stimme (48 Credits).
ElevenLabs: Helmut Flow MHGTcMCuUKPb9nLyHU5y (gen 5IpXpHQBKlTDUprkHHoM), Oxi Flow m4dEFQvmFV4A4PkVdp6H (gen X9Y3ujCbubs2Nof5QJZz)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/ehtfoto-3d):
  python3 $T/mischen.py
  python3 vo_split.py ehtfoto-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.15
  python3 word_times.py ehtfoto-3d && python3 words_el.py ehtfoto-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.15
  python3 ../series3d/mk3d.py ehtfoto-3d
