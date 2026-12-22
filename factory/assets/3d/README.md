# astroox 3D-Bibliothek (Stand 22.12.2026)

Bausteine für den 3D-Look der neuen Videos. Übersicht aller Bausteine: `library.json`.

| Ordner/Datei | Inhalt | erzeugt mit |
|---|---|---|
| `oxi/<clip>.webm` + `.json` | 15 Oxi-Animationen (24 fps, 720x1280, Alpha, ohne Gesicht) + Visier-Gitter pro Bild | `factory/blender/oxi_lib.py`, gepackt mit `pack_library.py oxi` |
| `objects/<name>.webm` | Raumsonde, Rakete, Satellit, Kapsel, Teleskop, Asteroid (48 Drehbilder, Alpha) | `factory/blender/objects3d.py` |
| `planets/<name>.jpg` | Texturen der Planeten (prozedural, ausser Erde aus `factory/blender/textures`) | `factory/series3d/planets.py` |
| `caption_style.json` | Untertitel-Stil wie im Oxi-Test (Poppins Bold, oben, 2–4 Wörter, orange/blau) | |
| `palette.json` | Farben (Oxi, Visier, Hintergrund, Licht) | |

Die Engine dazu: `factory/series3d/engine.py`, Szenen-Anleitung: `factory/series3d/scenes/README.md`, Beispiel: `scenes/pluto2.py`.
3D-Schrift (Zahlen, Titel) wird pro Video mit `factory/blender/text3d.py` gerendert (ca. 5 s pro Text, Zwischenspeicher `/home/claude/cache3d`).

**Einrichtung in einer neuen Sitzung** (einmal): `pip install --break-system-packages bpy opencv-python-headless`,
dann wie in `factory/blender/README.md` beschrieben `scene.py`, `timing.json` (aus `blender/scripts/saturn_test/`) und `sky.exr` nach `/home/claude/` kopieren.
Neue Oxi-Posen: in `oxi_lib.py` unter `CLIPS` und in `pose()` ergänzen, rendern (ca. 2–4 s pro Bild), packen, `library.json` ergänzen.
Keine KI-Bilder oder KI-Videos (Regel 0).
