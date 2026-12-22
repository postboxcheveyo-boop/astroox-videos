sl-reise-3d - 22.12.2026. Alte Helmut-Zeilen aus takes/sl-reise (helmut_alt), neue Zeilen helmut_neu (231 Credits), Oxi neue Stimme (57 Credits).
ElevenLabs: Flow iyx5AgxAvCSGJwn2STxb (Helmut gen MfQ2LoVJOSvIdqeNntTE, Oxi gen c7vFglrgeISSOfBYRMJE)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/sl-reise-3d):
  python3 $T/mischen.py   (setzt helmut.mp3 zusammen; Ergebnis liegt schon hier)
  python3 vo_split.py sl-reise-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py sl-reise-3d && python3 words_el.py sl-reise-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py sl-reise-3d
