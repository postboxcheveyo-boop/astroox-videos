# erde-blitz – realistischer Look (Test-Short, 2.1.2027)
Eigener Renderweg: Three.js r188 im headless Chromium, danach Titel/Untertitel/Oxi in Python. Rund 15 Minuten Render auf 2 Kernen.
1. Ordner nach `/home/claude/blitz` kopieren (Pfade sind dort fest), `three.module.js` und `three.core.js` (npm `three`, build/) nach `three/`, Oxi-Animationen (.webm) dazu.
2. Stimmen: `factory/takes/erde-blitz/README.txt`, danach `zeit.json` wie abgelegt.
3. `python3 render.py 0 2 & python3 render.py 1 2 & wait`, `python3 comp.py 0 9999 v.mp4`, `python3 ton.py`, mit ffmpeg zusammenfügen.
Probebilder: `python3 comp.py p 0,1.5,3 probe.jpg` (Sekunden).
Texturen: Erde NASA Blue Marble / Black Marble (Paket three-globe, MIT), Mond aus dem three.js-Repo. Wolken, Galaxie, Magnetar-Kruste und Rauschen selbst gerechnet (`tex.py`). Keine KI-Bilder.
Oxi: Die Clips aus `factory/assets/3d/oxi` haben kein Gesicht. Es kommt erst mit `series3d/face.py` (draw_face) und der .json des Clips aufs Visier; beide mitkopieren. Musik: `python3 ton.py <stück>` (jetzt epic, suspense_2 gefiel dem Nutzer nicht).
