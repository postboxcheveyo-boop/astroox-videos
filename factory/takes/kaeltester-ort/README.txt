# Stimmen kaeltester-ort (18.12.2026, 543 Credits: Helmut 492, Oxi 51) - aus factory/series ausführen, T=../takes/kaeltester-ort
# ElevenLabs: Helmut flow OjM4fkx9nCzJ7g4TC5Yv gen ucFCiwIx4agBDaTrpktA; Oxi flow IXwoUWJGT70wnwaOIhMh gen NOGuisCRgwnce4NYNi5R
# helmut.words.json stammt aus creative_transcribe_audio (Take über 60 s liefert keine Wortzeiten)
python vo_split.py kaeltester-ort $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python word_times.py kaeltester-ort
python words_el.py kaeltester-ort $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python mkdur.py kaeltester-ort --tight --min60
