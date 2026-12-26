schwarz-3d - 26.12.2026. Alte Helmut-Zeilen aus takes/schwarz (helmut_alt), 6 neue Zeilen helmut_neu (205 Credits), Oxi neue Stimme (40 Credits).
ElevenLabs: Helmut Flow xFuDkj96cLMUTVsSju9p (gen MlSDn8QZsLodH5cTQSAK), Oxi Flow 1bELkZ4kfEPYQRY0wdo5 (gen IO7y0UN7ikb5a3isWnan)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/schwarz-3d):
  python3 $T/mischen.py ; python3 vo_split.py schwarz-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py schwarz-3d && python3 words_el.py schwarz-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py schwarz-3d
