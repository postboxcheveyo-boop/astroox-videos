filzstift – Aufnahmen 22.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 495 Credits, Oxi pZAYVvMsEfWO2GZq8aRA 58 Credits)
ElevenLabs: Helmut Flow lCmkUzwYgZq1cGwoTolM (gen ld53jRblA5nkobxap3Ol), Oxi Flow u46IXBJmm8Jw9XfFDQrA (gen E9KBybT0nF6NAW8wYXxo)
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p filzstift && cp ../takes/filzstift/* filzstift/
  python3 vo_split.py filzstift filzstift/helmut.mp3 --oxi filzstift/oxi.mp3 --tempo 1.1
  python3 word_times.py filzstift && python3 words_el.py filzstift filzstift/helmut.mp3 --oxi filzstift/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py filzstift
