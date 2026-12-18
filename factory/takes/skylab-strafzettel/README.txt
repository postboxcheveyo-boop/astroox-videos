# Stimmen skylab-strafzettel (18.12.2026, 619 Credits) - aus factory/series ausführen, T=../takes/skylab-strafzettel
# helmut.words.json stammt aus creative_transcribe_audio (Take über 60 s liefert keine Wortzeiten)
python vo_split.py skylab-strafzettel $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python word_times.py skylab-strafzettel
python words_el.py skylab-strafzettel $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python mkdur.py skylab-strafzettel --tight --min60
