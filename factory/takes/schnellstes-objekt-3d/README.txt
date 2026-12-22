schnellstes-objekt-3d (22.12.2026): Helmut-Aufnahme aus takes/schnellstes-objekt (Schlussfrage abgeschnitten, 0 Credits), Oxi neu mit eigener Stimme (85 Credits)
ElevenLabs Oxi: Flow DRzjyAJBSgTiIxaPuQJN, gen P6IVeuyXswmKbOfKJ4Bx
Neu aufbauen (in /home/claude/fx/series, T=../takes/schnellstes-objekt-3d):
  python3 vo_split.py schnellstes-objekt-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py schnellstes-objekt-3d && python3 words_el.py schnellstes-objekt-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py schnellstes-objekt-3d
