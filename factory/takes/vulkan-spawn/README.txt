vulkan-spawn – Aufnahmen 31.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 606 Credits, Oxi pZAYVvMsEfWO2GZq8aRA 48 Credits)
ElevenLabs: Helmut Flow 7Ae3MYDVzS30wFcx4NxC (gen et78fUgp7xM4StRxqBU2, Wortzeiten aus creative_transcribe_audio, 0 Credits), Oxi Flow e69JT2ZwuqhuQOFJU5Sr (gen 4uvHpGeAZI4M2Vmgcb7a)
helmut.mp3 ist die ganze Aufnahme; helmut_kurz.mp3 ohne «Dein Backofen …» und «Und sie ist extrem zäh.» (so im fertigen Video).
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p vulkan-spawn && cp ../takes/vulkan-spawn/* vulkan-spawn/
  python3 vo_split.py vulkan-spawn vulkan-spawn/helmut_kurz.mp3 --oxi vulkan-spawn/oxi.mp3 --tempo 1.14
  python3 word_times.py vulkan-spawn && python3 words_el.py vulkan-spawn vulkan-spawn/helmut_kurz.mp3 --oxi vulkan-spawn/oxi.mp3 --tempo 1.14
  python3 ../series3d/mk3d.py vulkan-spawn
Status: fertig gerendert (79,8 s). Der Nutzer lädt das Video probeweise SELBER hoch: nicht einplanen, nicht automatisch posten.
