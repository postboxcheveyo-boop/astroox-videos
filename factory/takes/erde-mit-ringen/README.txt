# Stimmen erde-mit-ringen (19.12.2026, 555 Credits: Helmut 511, Oxi 44) - aus factory/series ausführen, T=../takes/erde-mit-ringen
# ElevenLabs: Helmut flow m5x3dER5ybtwq7QIDShY gen vvTaQA8iZT3LLUr1h4q3 (Scribe-Knoten JrWt3XTECBXXJpZjPw8r); Oxi flow kpV1CU1I34zkRS2eDwvs gen c4NKRiNkihr6c0o8aLjJ
# helmut.words.json stammt aus creative_transcribe_audio (Take über 60 s liefert keine Wortzeiten); Scribe traf alle 157 Wörter
# Zeile 2 (Saturns) hat bei Whisper 11 % CER, Scribe hört «Saturns Ringe» richtig -> behalten
python vo_split.py erde-mit-ringen $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python word_times.py erde-mit-ringen
python words_el.py erde-mit-ringen $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python mkdur.py erde-mit-ringen --tight --min60
