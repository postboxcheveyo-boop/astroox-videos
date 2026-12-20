# Stimmen tunnel-erde (20.12.2026, 542 Credits: Helmut 502, Oxi 40) - aus factory/series ausführen, T=../takes/tunnel-erde
# ElevenLabs: Helmut flow 2qEUcL2R9za4f4ssamOO gen WlLDuuCGuTn7GUnsWS1X (Scribe-Knoten cu8WorrH82BUxOliRZiF); Oxi flow M7Ey1SU7BHlyE9Eeybgd gen ycS1aftWgOkVcJuj4gZ8
# helmut.words.json stammt aus creative_transcribe_audio (Take über 60 s liefert keine Wortzeiten); Scribe traf alle 160 Wörter
python vo_split.py tunnel-erde $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python word_times.py tunnel-erde
python words_el.py tunnel-erde $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python mkdur.py tunnel-erde --tight --min60
