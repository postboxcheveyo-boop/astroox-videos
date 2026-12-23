leonov-woelfe - Aufnahmen 23.12.2026 (eleven_v4, Helmut 495 Credits, Oxi 40 Credits; Wortzeiten Helmut ueber creative_transcribe_audio, 0 Credits)
ElevenLabs: Helmut Flow 703NjkG16HXdVJInAjMQ (session 8CUIaMQVhjhgJBgXmMho), Oxi Flow pOgvP77QQquJqYphjHJM (session CKvcFCqrYFZrcgwyJRam)
Ohne neue Credits neu aufbauen (in /home/claude/fx/series):
  mkdir -p leonov-woelfe && cp ../takes/leonov-woelfe/* leonov-woelfe/
  python3 vo_split.py leonov-woelfe leonov-woelfe/helmut.mp3 --oxi leonov-woelfe/oxi.mp3 --tempo 1.1
  python3 word_times.py leonov-woelfe && python3 words_el.py leonov-woelfe leonov-woelfe/helmut.mp3 --oxi leonov-woelfe/oxi.mp3 --tempo 1.1
  python3 ../series3d/mk3d.py leonov-woelfe
