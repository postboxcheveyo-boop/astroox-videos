earthrise-3d - 22.12.2026. Alte Helmut-Zeilen aus takes/earthrise (helmut_alt), neue Zeilen helmut_neu (296 Credits), Oxi neue Stimme (56 Credits).
ElevenLabs: Helmut Flow EjWfsuFIEdynRi4hVq9f (gen BMTqJJ6AeRi5jlUUFC1E), Oxi Flow 4tGE0CvusTh1UJISKrJ7 (gen ku7DtGVo8BmeAF1QNAjZ)
Neu aufbauen ohne Credits (in /home/claude/fx/series):
  python3 ../takes/earthrise-3d/mischen.py   (setzt helmut.mp3 aus alt + neu zusammen; Ergebnis liegt schon hier)
  mkdir -p earthrise-3d && cp ../takes/earthrise-3d/* earthrise-3d/
  python3 vo_split.py earthrise-3d earthrise-3d/helmut.mp3 --oxi earthrise-3d/oxi.mp3 --tempo 1.1
  python3 word_times.py earthrise-3d && python3 words_el.py earthrise-3d earthrise-3d/helmut.mp3 --oxi earthrise-3d/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py earthrise-3d
