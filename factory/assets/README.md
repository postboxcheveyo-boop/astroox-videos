# astroox Sound-Bibliothek (ElevenLabs, 17.12.2026)

Einmalig erzeugt mit ElevenLabs (Flow «astroox Sound-Bibliothek»): 6 Musikstücke à 75 s (eleven_music_v2_5, instrumental)
und 36 Soundeffekte (eleven_text_to_sound_v3). Kosten zusammen rund 3'500 Credits.

Dazu am 25.12.2026 vier weitere Stücke à 60 s (`suspense_2`, `suspense_3`, `playful_2`, `mysterious_2`; zusammen 1'800 Credits), damit nicht jeden Tag dasselbe läuft. Regel zum Abwechseln: FACTORY.md, «Musik abwechseln».

- `library.json`: Kategorien, Dateien, Längen, Loop-Bereich der Musik
- `soundlib.py`: laden, zufällige Variante, Musikbett mit Loop und Überblendung, Stimmungswechsel pro Kapitel
- Shorts: `series/audio.py` benutzt die Bibliothek automatisch für neue Videos (Datei `pro.txt` von mkdur.py)
- Lange Videos: in `long/<name>/sound.py` über `soundlib` (siehe FACTORY.md)

Musik normalisiert auf ca. -16 LUFS, Effekte auf -1 dBFS Spitze. Die Lautstärke immer im Mix setzen.
Neue Sounds: mit ElevenLabs erzeugen (generations_count 1), wie oben normalisieren, in library.json eintragen.
