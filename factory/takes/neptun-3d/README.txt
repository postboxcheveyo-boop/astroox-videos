neptun-3d - 27.12.2026. 7 alte Helmut-Zeilen aus takes/neptun (helmut_alt), 10 neue helmut_neu (271 Credits), Oxi neue Stimme (81 Credits).
ElevenLabs: Helmut Flow ZrLHN9J2RK00pBbYd6Z3 (gen JOIj8vxLVJChUwlsNT0n), Oxi Flow OcBpVv76Dg3Whulqt4Ad (gen n5vUaENJR4g8Lnz8GoRp)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/neptun-3d):
  python3 $T/mischen.py ; python3 vo_split.py neptun-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.15
  python3 word_times.py neptun-3d && python3 words_el.py neptun-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.15
  python3 ../series3d/mk3d.py neptun-3d
