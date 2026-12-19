# Stimmen sowjetbuerger (19.12.2026, 622 Credits: Helmut 575, Oxi 47) - aus factory/series ausführen, T=../takes/sowjetbuerger
# ElevenLabs: Helmut flow ynMsDM6Ixyd681t3RU5z gen HdhdHXNPwB6PwgZSkV4f (Scribe-Knoten cCCElfqcVgJbVa4LPQYs); Oxi flow QyigdW11INzILp0SBk1H gen Gjz1XbxZxhQL9VoYUabO
# helmut.words.json stammt aus creative_transcribe_audio (Take über 60 s liefert keine Wortzeiten); Scribe traf alle 163 Wörter
python vo_split.py sowjetbuerger $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python word_times.py sowjetbuerger
python words_el.py sowjetbuerger $T/helmut.mp3 --oxi $T/oxi.mp3 --tempo 1.1
python mkdur.py sowjetbuerger --tight --min60
