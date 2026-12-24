dino-asteroid-3d - 24.12.2026. Alte Helmut-Zeilen aus takes/dino-asteroid (helmut_alt, ohne «Zweitens …»), neue Zeilen helmut_neu + helmut_neu2 (368 Credits), Oxi neue Stimme (54 Credits; oxi_ganz enthaelt zusaetzlich «Baden im Krater? Juhu!»).
ElevenLabs: Helmut Flow pzFON1XtU807CVcv64VU und WTnAfkLcbkndt7Ny5WZ5, Oxi Flow fEtFtxdqpDonEfYg2car
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/dino-asteroid-3d):
  python3 $T/mischen.py
  python3 vo_split.py dino-asteroid-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.13
  python3 word_times.py dino-asteroid-3d && python3 words_el.py dino-asteroid-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.13
  python3 ../series3d/mk3d.py dino-asteroid-3d
