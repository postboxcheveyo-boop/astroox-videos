finsternis2027-3d - 22.12.2026. Alte Helmut-Zeilen aus takes/finsternis2027 (helmut_alt), neue Zeilen helmut_neu (192 Credits), Oxi neue Stimme (56 Credits).
ElevenLabs: Flow 7UakWGyikRPtd2aVtHu3 (Helmut gen FOFYICfme4WlIzsoSsPY, Oxi gen ClERwTvpwttnffcJUcSt)
Neu aufbauen ohne Credits (in /home/claude/fx/series, T=../takes/finsternis2027-3d):
  python3 $T/mischen.py   (setzt helmut.mp3 zusammen; Ergebnis liegt schon hier)
  python3 vo_split.py finsternis2027-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 word_times.py finsternis2027-3d && python3 words_el.py finsternis2027-3d $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py finsternis2027-3d
Nachtrag 22.12. 23:58: helmut_neu2 (75 Credits, gen ZvC1GoMkaFtBdiJZ6c7C): «Südspanien» und «totale Finsternis» (2028 dauert eine ringförmige Finsternis länger).
