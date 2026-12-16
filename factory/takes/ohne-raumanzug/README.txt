# Stimmen ohne-raumanzug (16.12.2026, 516 Credits) - aus factory/series ausführen, T=../takes/ohne-raumanzug
python vo_split.py ohne-raumanzug $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python word_times.py ohne-raumanzug
python words_el.py ohne-raumanzug $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python mkdur.py ohne-raumanzug --tight --min60
