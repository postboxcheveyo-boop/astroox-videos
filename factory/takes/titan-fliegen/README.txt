# Stimmen titan-fliegen (20.12.2026, 573 Credits: Helmut 530, Oxi 43) - aus factory/series ausführen, T=../takes/titan-fliegen
# ElevenLabs: Helmut flow lt2GxVzq6jyCUcExX7Hh gen oCtkzWIamQfaN28r4Nlr (Scribe-Knoten gq6SSKnoVlXewzMK63jx); Oxi flow 5IayXbh4LG5rku6TrsZ7 gen lrGX45X3cR1pMitzPZzL
# helmut.words.json stammt aus creative_transcribe_audio (Take über 60 s liefert keine Wortzeiten); Scribe traf alle 162 Wörter
# CER 20-24 % bei flug/0 und flug/1 nur wegen «km/h» (angezeigt) vs. «Kilometer pro Stunde» (gesprochen), Aufnahme korrekt
python vo_split.py titan-fliegen $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python word_times.py titan-fliegen
python words_el.py titan-fliegen $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python mkdur.py titan-fliegen --tight --min60
