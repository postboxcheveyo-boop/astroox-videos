# Stimmen sandwich-schmuggel (16.12.2026, 534 Credits; am 17.12. aus ElevenLabs wiederhergestellt) - aus factory/series ausführen, T=../takes/sandwich-schmuggel
python vo_split.py sandwich-schmuggel $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python word_times.py sandwich-schmuggel
python words_el.py sandwich-schmuggel $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python mkdur.py sandwich-schmuggel --tight --min60
