pluto-planet-3d - 1.1.2027. 2 alte Helmut-Zeilen aus takes/pluto-planet (helmut_alt), 14 neue helmut_neu (797 Credits), Oxi neue Stimme (176 Credits).
ElevenLabs: Helmut Flow kr9vJqoLInSqvzOWnf9V (gen iIwBneIz9diymxryOHuS), Oxi Flow VIMa1BF3CNOuhAw7lX9r (gen Rubel7JgSI128gqoyGsI)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/pluto-planet-3d):
  python3 $T/mischen.py ; python3 vo_split.py pluto-planet-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py pluto-planet-3d && python3 words_el.py pluto-planet-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py pluto-planet-3d
