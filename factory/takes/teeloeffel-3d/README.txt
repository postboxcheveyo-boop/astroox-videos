teeloeffel-3d - 25.12.2026. Alte Helmut-Zeilen aus takes/teeloeffel (helmut_alt), 4 neue Zeilen helmut_neu (137 Credits), Oxi neue Stimme (40 Credits).
ElevenLabs: Helmut Flow oVH5cpt9ECkZ78PAKzdm (gen 5jx6YqraG3fZAU32Bs9T), Oxi Flow IeIM4MDVSv04H9CRSpYC (gen j6ZAbJ3vQeULONQM9njQ)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/teeloeffel-3d):
  python3 $T/mischen.py ; python3 vo_split.py teeloeffel-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py teeloeffel-3d && python3 words_el.py teeloeffel-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py teeloeffel-3d
