urknall-3d - 22.12.2026. Alte Helmut-Zeilen aus takes/urknall (helmut_alt, ohne «Erstens …»), neue Zeilen helmut_neu (304 Credits), Oxi neue Stimme (48 Credits).
ElevenLabs: Helmut Flow 3ZLsG1gTB9gVTzRzyMFZ (gen SiNipxpkaH2xorPtw8Sg), Oxi Flow ejTmb5kzQBWRm3XXy5MK (gen lhnA0BI1bsYeBZzdWItc)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/urknall-3d):
  python3 $T/mischen.py   (setzt helmut.mp3 zusammen; Ergebnis liegt schon hier)
  python3 vo_split.py urknall-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py urknall-3d && python3 words_el.py urknall-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py urknall-3d
