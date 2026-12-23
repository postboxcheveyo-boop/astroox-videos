mars-einheiten-3d - 23.12.2026. Alte Helmut-Zeilen aus takes/mars-einheiten (helmut_alt), eine neue Zeile aus helmut_neu (52 Credits), Oxi neue Stimme (51 Credits, oxi_ganz = mit «Klingt nach Teamwork!», oxi = ohne).
ElevenLabs: Helmut Flow uLnIuWlUnjoa6Gn5pGDA (session fNjLov9POSGp77kAjEUh), Oxi Flow eKm6BFmJVpjKjVunicsL (session e21JNbjE52PWd1s6J1bd)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/mars-einheiten-3d):
  python3 $T/mischen.py   (setzt helmut.mp3 zusammen und kuerzt lange Pausen in den Zeilen; Ergebnis liegt schon hier)
  python3 vo_split.py mars-einheiten-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.165
  python3 word_times.py mars-einheiten-3d && python3 words_el.py mars-einheiten-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.165
  python3 ../series3d/mk3d.py mars-einheiten-3d
