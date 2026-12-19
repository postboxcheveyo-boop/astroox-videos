# Stimmen schnellstes-objekt (19.12.2026, 583 Credits: Helmut 536, Oxi 47) - aus factory/series ausführen, T=../takes/schnellstes-objekt
# ElevenLabs: Helmut flow SPrcn7nnUDHxK4S4F7sh gen eZNlqsE8lUnSgyrECf0F (Scribe-Knoten 34oVEESY3VWJ8r1oew31); Oxi flow 4O8gOaX35aYkYfgHkjRN gen Nab0bn9OSwHAUZL3D8mG
# helmut.words.json stammt aus creative_transcribe_audio (Take über 60 s liefert keine Wortzeiten); Scribe traf alle 172 Wörter
# Zeile 5 (692'000) hat bei Whisper 11 % CER nur wegen der Zahlenschreibweise -> behalten
python vo_split.py schnellstes-objekt $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python word_times.py schnellstes-objekt
python words_el.py schnellstes-objekt $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python mkdur.py schnellstes-objekt --tight --min60
