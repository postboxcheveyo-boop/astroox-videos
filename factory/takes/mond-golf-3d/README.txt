mond-golf-3d - 30.12.2026. Alte Helmut-Zeilen aus takes/mond-golf (helmut_alt), 1 neue Zeile helmut_neu (39 Credits), Oxi neue Stimme (oxi_alt 39 + oxi_neu 11 Credits).
ElevenLabs: Helmut Flow stqWoL5pju9URVrH4nAZ, Oxi Flows QBhsbreZh7KfRPQnqKop, S2ohrVcVhplsWYyKHkT4
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/mond-golf-3d):
  python3 $T/mischen.py helmut ; python3 $T/mischen.py oxi ; python3 vo_split.py mond-golf-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py mond-golf-3d && python3 words_el.py mond-golf-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py mond-golf-3d
