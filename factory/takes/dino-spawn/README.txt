dino-spawn – Aufnahmen 1.1.2027 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 938 Credits, Oxi pZAYVvMsEfWO2GZq8aRA 69 Credits)
ElevenLabs: Helmut Flow BnRITOhpgVECEzIgykFW (gen aoPD2cOc7HoVmi6uKDvZ, Wortzeiten aus creative_transcribe_audio), Oxi Flow RZKYDxSk0kv9gg4attN6 (gen X5EfIDB51r4gOZ8m6osc)
oxi.words.json ist ohne die Regie-Tags ([shocked] usw.) gespeichert: sonst schneidet vo_split.py falsch.
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p dino-spawn && cp ../takes/dino-spawn/* dino-spawn/
  python3 vo_split.py dino-spawn dino-spawn/helmut.mp3 --oxi dino-spawn/oxi.mp3 --tempo 1.14
  python3 word_times.py dino-spawn && python3 words_el.py dino-spawn dino-spawn/helmut.mp3 --oxi dino-spawn/oxi.mp3 --tempo 1.14
  python3 ../series3d/mk3d.py dino-spawn
Status: fertig gerendert (66,8 s) und dem Nutzer geschickt. Nicht einplanen, nicht automatisch posten, ausser er sagt es.
3D-Höhepunkt (Three.js, auf ausdrücklichen Wunsch des Nutzers nachträglich eingebaut): three/szenen/dino_glasregen.js ersetzt die ganze Szene «glas» (37,6–44,7 s). Vor fertig.py rendern, siehe three/README.md.
Hook und «da» (0-14,3 s) ebenfalls als eine Three.js-Kamerafahrt: three/szenen/dino_anfang.js (Wunsch des Nutzers, 1.1.2027; zusammen rund 21 s, Ausnahme nur für dieses Video).
Hinweis Render-Station: Teilnamen müssen im Szenen-Code in Anführungszeichen stehen, sonst fehlen sie im Paket. Nach einem «fehler» nahm die Seite keine neuen Aufträge an, bis der Nutzer sie neu lud.
