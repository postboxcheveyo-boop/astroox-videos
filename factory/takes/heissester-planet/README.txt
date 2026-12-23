heissester-planet – Aufnahmen 23.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 553 Credits, Oxi pZAYVvMsEfWO2GZq8aRA 43 Credits)
ElevenLabs: Helmut Flow 4G69ZJOALfK0i4cAP3zM (gen XVzCK7c9Hp0eteMfbLV1, Wortzeiten aus creative_transcribe_audio, 0 Credits), Oxi Flow jpGW6In6iuaxv8NV83Zy (gen w8xPbdAHs12qgCYIBKkJ)
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p heissester-planet && cp ../takes/heissester-planet/* heissester-planet/
  python3 vo_split.py heissester-planet heissester-planet/helmut.mp3 --oxi heissester-planet/oxi.mp3 --tempo 1.14
  python3 word_times.py heissester-planet && python3 words_el.py heissester-planet heissester-planet/helmut.mp3 --oxi heissester-planet/oxi.mp3 --tempo 1.14
  python3 ../series3d/mk3d.py heissester-planet
