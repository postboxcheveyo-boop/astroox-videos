apollo13-filter - Aufnahmen 23.12.2026 (eleven_v4, Helmut 478 Credits, Oxi 30 Credits)
ElevenLabs: Helmut Flow GKqTHld232v8vOYLSxeG (session cLl1bB2OgwLsXULuUBKV, gen bqiT9TKsXLket4a0pDoM), Oxi Flow uJRETO90DxEGDBTnTaMc (session DolIVfaFCjLJjsCq8uU4, gen b3aXC6OOR5oy3GUJZqVt)
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p apollo13-filter && cp ../takes/apollo13-filter/* apollo13-filter/
  python3 vo_split.py apollo13-filter apollo13-filter/helmut.mp3 --oxi apollo13-filter/oxi.mp3 --tempo 1.1
  python3 word_times.py apollo13-filter && python3 words_el.py apollo13-filter apollo13-filter/helmut.mp3 --oxi apollo13-filter/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py apollo13-filter
