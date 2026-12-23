tunnel-erde-3d - 23.12.2026. Alte Helmut-Zeilen aus takes/tunnel-erde (helmut_alt), 2 neue Zeilen helmut_neu (71 Credits), Oxi neue Stimme (59 Credits).
ElevenLabs: Helmut Flow vq4D7WQzmfhFe8pTTT9i (gen POiayM3Gih31iswDBPgx), Oxi Flow TmnP03VTKGLO3t5DK6Rh (gen yTjg7louzNHE3Ol3Np8B)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/tunnel-erde-3d):
  python3 $T/mischen.py ; python3 vo_split.py tunnel-erde-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.13
  python3 word_times.py tunnel-erde-3d && python3 words_el.py tunnel-erde-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.13
  python3 ../series3d/mk3d.py tunnel-erde-3d
