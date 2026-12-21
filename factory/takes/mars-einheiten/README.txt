mars-einheiten – Aufnahmen 21.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 631 Credits, Oxi kWMPlWxejKeWQl1yXPc7 36 Credits)
helmut.words.json = Scribe-Wortzeiten (creative_transcribe_audio, 0 Credits), 171 Wörter.
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p mars-einheiten && cp ../takes/mars-einheiten/* mars-einheiten/
  python3 vo_split.py mars-einheiten mars-einheiten/helmut.mp3 --oxi mars-einheiten/oxi.mp3 --tempo 1.1
  python3 word_times.py mars-einheiten && python3 words_el.py mars-einheiten mars-einheiten/helmut.mp3 --oxi mars-einheiten/oxi.mp3 --tempo 1.1
  python3 mkdur.py mars-einheiten --tight --min60
