eismonde-3d - 22.12.2026. Alte Helmut-Zeilen aus takes/eismonde (helmut_alt, ohne «Erstens …»), neue Zeilen helmut_neu (290 Credits), Oxi neue Stimme (48 Credits).
ElevenLabs: Helmut Flow O7fscdd9z4h2RIGuAqON (gen QL5o2PMLzxnyL1CPPx0j), Oxi Flow D6nZlYfivVWXfD5tVIQ0 (gen 4bVegCHxKRouMTl7rm3C)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/eismonde-3d):
  python3 $T/mischen.py ; python3 vo_split.py eismonde-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py eismonde-3d && python3 words_el.py eismonde-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py eismonde-3d
platzhalter.py: stumme Zeitachse fuer die Vorschau, solange Aufnahmen fehlen (in vo/ ueberschreibt sie die echten Zeiten!)
