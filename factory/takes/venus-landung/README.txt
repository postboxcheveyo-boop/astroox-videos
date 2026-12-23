venus-landung – Aufnahmen 23.12.2026 (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP 531 Credits, Oxi pZAYVvMsEfWO2GZq8aRA 39 Credits)
ElevenLabs: Helmut Flow cCIuRU7GPmhwdr2n3OLY (gen rlVnehrSquAjZ0AilyCJ, Wortzeiten aus creative_transcribe_audio, 0 Credits), Oxi Flow QB4U6Pd9KGQEORFwy58B (gen QmbOuoTLLC3XGtSsTMaw)
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p venus-landung && cp ../takes/venus-landung/* venus-landung/
  python3 vo_split.py venus-landung venus-landung/helmut.mp3 --oxi venus-landung/oxi.mp3 --tempo 1.1
  python3 word_times.py venus-landung && python3 words_el.py venus-landung venus-landung/helmut.mp3 --oxi venus-landung/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py venus-landung
