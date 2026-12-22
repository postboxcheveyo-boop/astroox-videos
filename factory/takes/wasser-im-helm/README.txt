wasser-im-helm – Aufnahmen 22.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 513 Credits, Oxi pZAYVvMsEfWO2GZq8aRA 55 Credits)
ElevenLabs: Helmut Flow dHYPJCaESooDtd2rb2Bn (session 43IbclrV0BRhW3LvGQyD, gen J9Ood008iDW8WDO0vHjW), Oxi Flow kRjCRIk2RvoDSJTTichU (session Jd1BpzXg2cB6j6iABhqU, gen L6xsEEp77Ve2E2m8WHEy)
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p wasser-im-helm && cp ../takes/wasser-im-helm/* wasser-im-helm/
  python3 vo_split.py wasser-im-helm wasser-im-helm/helmut.mp3 --oxi wasser-im-helm/oxi.mp3 --tempo 1.1
  python3 word_times.py wasser-im-helm && python3 words_el.py wasser-im-helm wasser-im-helm/helmut.mp3 --oxi wasser-im-helm/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py wasser-im-helm
