weinen-im-all – Aufnahmen 23.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 490 Credits, Oxi pZAYVvMsEfWO2GZq8aRA 34 Credits)
ElevenLabs: Helmut Flow QRkBmEOuFnlfmQeoZqey (gen y4kaQslAhkISmtZKA9f6, Wortzeiten über Scribe), Oxi Flow y3IlKakoWRcrciQosTrS (gen 2qjWfrZq4SqjsG1KCIu0)
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p weinen-im-all && cp ../takes/weinen-im-all/* weinen-im-all/
  python3 vo_split.py weinen-im-all weinen-im-all/helmut.mp3 --oxi weinen-im-all/oxi.mp3 --tempo 1.1
  python3 word_times.py weinen-im-all && python3 words_el.py weinen-im-all weinen-im-all/helmut.mp3 --oxi weinen-im-all/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py weinen-im-all
