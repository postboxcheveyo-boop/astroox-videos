gewicht-3d - 27.12.2026. Alte Helmut-Zeilen aus takes/gewicht (helmut_alt), 8 neue Zeilen helmut_neu (269 Credits), Oxi neue Stimme (39 Credits).
ElevenLabs: Helmut Flow M3v0DoxKOkla38oMG37O (gen bJs2MfIfKvwsGL2eEp53), Oxi Flow cq7NuzSrzjETPcKUSTAL (gen pnqRSN35RKil3LVX5QWk)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/gewicht-3d):
  python3 $T/mischen.py ; python3 vo_split.py gewicht-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py gewicht-3d && python3 words_el.py gewicht-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py gewicht-3d
