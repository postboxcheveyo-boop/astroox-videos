# Stimmen mikrowellen-signal (17.12.2026, 617 Credits) - aus factory/series ausführen, T=../takes/mikrowellen-signal
# helmut.words.json stammt aus creative_transcribe_audio (Take über 60 s liefert keine Wortzeiten)
python vo_split.py mikrowellen-signal $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python word_times.py mikrowellen-signal
python words_el.py mikrowellen-signal $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python mkdur.py mikrowellen-signal --tight --min60
