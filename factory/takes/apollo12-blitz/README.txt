apollo12-blitz – Aufnahmen 23.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 546 Credits, Oxi pZAYVvMsEfWO2GZq8aRA 34 Credits)
ElevenLabs: Helmut Flow lk7rhZzuSkNYoQRwDFcZ (gen PCckl2dNnlRl2crkr4eQ, Wortzeiten aus creative_transcribe_audio, 0 Credits), Oxi Flow VBxYjFPuaNbdsQ139gqO (gen md8xZdnVuImw99y62xUH)
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p apollo12-blitz && cp ../takes/apollo12-blitz/* apollo12-blitz/
  python3 vo_split.py apollo12-blitz apollo12-blitz/helmut.mp3 --oxi apollo12-blitz/oxi.mp3 --tempo 1.1
  python3 word_times.py apollo12-blitz && python3 words_el.py apollo12-blitz apollo12-blitz/helmut.mp3 --oxi apollo12-blitz/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py apollo12-blitz
