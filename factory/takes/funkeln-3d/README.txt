funkeln-3d - 2.1.2027. Eine alte Helmut-Zeile («Darum leuchtet ein Planet ruhig.») aus takes/funkeln (helmut_alt), der Rest neu (823 Credits), Oxi neue Stimme (72 Credits).
ElevenLabs: Helmut Flow d5rQDABRX4cbVT8ragu6 (gen e9ajmbSk1s7ocp70jaeO), Oxi Flow ny8KSQMdLs13zgDjEP28 (gen KFC1bksBp8tvh8900V28)
Neu aufbauen ohne Credits (in /home/claude/fx/series):
  python3 ../takes/funkeln-3d/mischen.py
  mkdir -p funkeln-3d && cp ../takes/funkeln-3d/* funkeln-3d/
  python3 vo_split.py funkeln-3d funkeln-3d/helmut.mp3 --oxi funkeln-3d/oxi.mp3 --tempo 1.1
  python3 word_times.py funkeln-3d && python3 words_el.py funkeln-3d funkeln-3d/helmut.mp3 --oxi funkeln-3d/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py funkeln-3d
