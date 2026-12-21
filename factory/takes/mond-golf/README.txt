mond-golf – Aufnahmen 21.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 579 Credits, Oxi kWMPlWxejKeWQl1yXPc7 39 Credits)
ElevenLabs: Helmut Flow l315oW8qFeJL6Ez6eN1X (gen lzvOuVToOwFO9trhJXuw), Oxi Flow 3z59KI2iQmOSHAohofwX (gen sklchlLikZDuvjfHAAVr)
helmut.words.json = Scribe-Wortzeiten (creative_transcribe_audio, 0 Credits).
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p mond-golf && cp ../takes/mond-golf/* mond-golf/
  python3 vo_split.py mond-golf mond-golf/helmut.mp3 --oxi mond-golf/oxi.mp3 --tempo 1.1
  python3 word_times.py mond-golf && python3 words_el.py mond-golf mond-golf/helmut.mp3 --oxi mond-golf/oxi.mp3 --tempo 1.1
  python3 mkdur.py mond-golf --tight --min60
