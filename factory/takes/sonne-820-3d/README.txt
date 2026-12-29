sonne-820-3d - 29.12.2026. Alte Helmut-Zeilen aus takes/sonne-820 (helmut_alt), 9 neue Zeilen helmut_neu (335 Credits), Oxi neue Stimme (37 Credits).
ElevenLabs: Helmut Flow 7lgfM3nbgNTeXtBSp90K (gen MSwQ2ckly2YHrzUa6bTz), Oxi Flow PnH0fmbsEWyUBKy9aacy (gen emRI38Ah8rk1a10XG5do)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/sonne-820-3d):
  python3 $T/mischen.py ; python3 vo_split.py sonne-820-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py sonne-820-3d && python3 words_el.py sonne-820-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py sonne-820-3d
