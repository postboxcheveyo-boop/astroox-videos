titan-fliegen-3d (22.12.2026): Helmut-Aufnahme aus takes/titan-fliegen (Schlussfrage abgeschnitten, 0 Credits), Oxi neu mit eigener Stimme (72 Credits)
ElevenLabs Oxi: Flow 2FjUzCpV75KUwHfabDyn, gen XXkBp8slianhku3QNbVv
Neu aufbauen (in /home/claude/fx/series, T=../takes/titan-fliegen-3d):
  python3 vo_split.py titan-fliegen-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.13
  python3 word_times.py titan-fliegen-3d && python3 words_el.py titan-fliegen-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.13
  python3 ../series3d/mk3d.py titan-fliegen-3d
