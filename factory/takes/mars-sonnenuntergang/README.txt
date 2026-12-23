mars-sonnenuntergang – Aufnahmen 23.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 478 Credits, Oxi pZAYVvMsEfWO2GZq8aRA 47 Credits)
ElevenLabs: Helmut Flow XO93Bq4OMTnokMA1ml4e (gen nW5YB4PQzKAZLZIUAjm3, Wortzeiten aus creative_transcribe_audio, 0 Credits), Oxi Flow eoeeHzl1ujoBzdAFfoAj (gen z6R7YNtPcAmVwrIL27am)
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p mars-sonnenuntergang && cp ../takes/mars-sonnenuntergang/* mars-sonnenuntergang/
  python3 vo_split.py mars-sonnenuntergang mars-sonnenuntergang/helmut.mp3 --oxi mars-sonnenuntergang/oxi.mp3 --tempo 1.1
  python3 word_times.py mars-sonnenuntergang && python3 words_el.py mars-sonnenuntergang mars-sonnenuntergang/helmut.mp3 --oxi mars-sonnenuntergang/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py mars-sonnenuntergang
