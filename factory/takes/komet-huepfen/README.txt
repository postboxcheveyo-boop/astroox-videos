komet-huepfen – Aufnahmen 23.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 485 Credits, Oxi pZAYVvMsEfWO2GZq8aRA 57 Credits)
ElevenLabs: Helmut Flow f5okpPSKGgx4U14YOY5M (gen dvZZtnJfKTniWCZ9SG1Q, Wortzeiten über Scribe), Oxi Flow TYz0Kk3hlmQQ8RC1GUkg (gen O1pD6eO8HSCMqIQmLeLw)
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p komet-huepfen && cp ../takes/komet-huepfen/* komet-huepfen/
  python3 vo_split.py komet-huepfen komet-huepfen/helmut.mp3 --oxi komet-huepfen/oxi.mp3 --tempo 1.1
  python3 word_times.py komet-huepfen && python3 words_el.py komet-huepfen komet-huepfen/helmut.mp3 --oxi komet-huepfen/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py komet-huepfen
