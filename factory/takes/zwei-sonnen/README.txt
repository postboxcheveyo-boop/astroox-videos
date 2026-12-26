zwei-sonnen – Aufnahmen 26.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 536 Credits, Oxi pZAYVvMsEfWO2GZq8aRA 51 Credits)
ElevenLabs: Helmut Flow zMlN7A9iePNe4xriAjaW (gen g2HaTqkB3z3PNIW6t1NM, Wortzeiten aus creative_transcribe_audio, 0 Credits), Oxi Flow K9Ll1JYfiwcSL7VZ8VDM (gen JZiahA2kTRHGZhQL9AU4)
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p zwei-sonnen && cp ../takes/zwei-sonnen/* zwei-sonnen/
  python3 vo_split.py zwei-sonnen zwei-sonnen/helmut.mp3 --oxi zwei-sonnen/oxi.mp3 --tempo 1.13
  python3 word_times.py zwei-sonnen && python3 words_el.py zwei-sonnen zwei-sonnen/helmut.mp3 --oxi zwei-sonnen/oxi.mp3 --tempo 1.13
  python3 ../series3d/mk3d.py zwei-sonnen
