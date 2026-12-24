wasserspeicher-3d - 24.12.2026. Alte Helmut-Zeilen aus takes/wasserspeicher (helmut_alt), 3 neue Zeilen helmut_neu (96 Credits), Oxi neue Stimme (56 Credits).
ElevenLabs: Helmut Flow XMAXzROnvaQraFec60VW (gen reWqaAIizzYlekbbxWU6), Oxi Flow jTuGplVQJLJxCX12r355 (gen 3Uwy4ehUyZ9z2gDFkQQv)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/wasserspeicher-3d):
  python3 $T/mischen.py ; python3 vo_split.py wasserspeicher-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py wasserspeicher-3d && python3 words_el.py wasserspeicher-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py wasserspeicher-3d
