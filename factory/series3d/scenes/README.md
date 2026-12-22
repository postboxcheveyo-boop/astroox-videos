# Szenen-Dateien für die 3D-Engine (Stand 22.12.2026)

Seit dem 3D-Look entsteht jedes neue Short so:

1. **Skript, Prüfer, Stimmen, Wortzeiten, Länge:** genau wie bisher (FACTORY.md: `lines.py`, `vo_split.py`, `word_times.py`, `mkdur.py --fakt` bzw. `--min60`). Mindestens 61 s.
2. **Szenen-Datei** `factory/series3d/scenes/<name>.py` schreiben (statt `vid_<name>.py`). Vorlage: `pluto2.py`.
3. **Vorschau:** `python3 engine.py <name> --preview 2,10,20,...` → `/home/claude/fx/series/<name>/prev3d/`. Bilder anschauen, Layout korrigieren.
4. **Rendern:** `nohup python3 engine.py <name> &` → `/home/claude/fx/series/<name>/<name>-3d.mp4` (ca. 30–40 Min. pro Short ohne Grafikkarte).

## Aufbau einer Szenen-Datei

```python
MOOD = "mysterious"            # Musik aus der Sound-Bibliothek
HIGHLIGHT = ["pluto", ...]     # Wörter, die im Untertitel farbig werden (Zahlen werden immer farbig)
def setup(E): T.update(text3d([...])); PROBE.extend(object3d("probe"))   # 3D-Schrift und Objekte einmal rendern
SCENES = { "<key>": dict(bg=..., oxi=(x, y, grösse), oxi_clips=[...], face=..., oxi_face=..., under=[fn], over=[fn]), ... }
def sfx(E): return [(zeit, "kategorie", lautstärke), ...]   # zusätzliche Effekte aus factory/assets/library.json
```

- **bg** (Hintergrund):
  - `dict(type="planet", planet="mars", cam0=dict(dist=3.6, lon=-20, lat=8, tz=-.3), cam1=dict(...), sun=(-60, 12))` – 3D-Planet, Kamera fährt während der Szene von cam0 nach cam1. Planeten: sun, mercury, venus, earth, moon, mars, jupiter, saturn (mit Ringen), uranus, neptune, pluto. `dist` = Abstand in Planetenradien (3–4 = gross im Bild, 8–12 = klein), `tz` verschiebt den Planeten nach oben (negativ) oder unten.
  - `dict(type="sky", lon0=40, lon1=46)` – Sternenhimmel mit langsamem Schwenk.
- **oxi** = (x, y der Füsse, Grösse). Grösse 0.75–0.85 wirkt wie im Test-Video. Oxi steht unten rechts (x 800–880, y 1860–1900), Grafiken im Bereich y 550–1250 links/mittig, Untertitel oben (y 225–465) frei lassen.
- **oxi_clips**: Clips am Anfang der Szene (danach automatisch idle bzw. talk, wenn Oxi spricht). Clips: idle, talk, wave, point_r, point_l, shock, cheer, think, sad, shiver, shrug, thumbs, laugh, spin (siehe `factory/assets/3d/library.json`). Geschnitten wird nur an Clip-Enden, beim Szenenwechsel sofort.
- **face**: Gesicht, wenn Oxi zuhört (happy, joy, wow, think, sad, meh). **oxi_face**: Gesicht, wenn Oxi spricht (Standard talk). Der Mund bewegt sich automatisch mit Oxis Stimme.
- **under / over**: Funktionen `fn(img, c)` zeichnen Grafiken hinter bzw. vor Oxi. `c` enthält t (Sekunden), k (0..1 Szenen-Fortschritt), lt (Zeit in der Szene), sc, V (Zeitachse), E (Engine).
  Helfer: `pop(img, id, x, y, grösse, t, startzeit)` (3D-Schrift springt herein), `over(img, sprite, x, y, grösse)`, `planet_sprite("moon", durchmesser_px)`, `E.V.wt(key, zeile, "wort")` (Startzeit eines Wortes).
- **text3d**: echte 3D-Schrift aus Blender (Poppins Bold), `color` = Vorderseite, `side` = Seitenfarbe (hex). Zahlen ohne Apostroph schreiben ("1600 km"), weil Poppins das Hochkomma unschön setzt.
- **object3d**: Drehbilder aus `factory/assets/3d/objects/` (probe, rocket, satellite, capsule, telescope, ufo_rock); fehlt eines, rendert Blender es einmal (ca. 2 Min.).

## Regeln
- Keine KI-Bilder oder KI-Videos (Regel 0). Alles kommt aus Blender, dem Planeten-Raytracer oder wird gezeichnet.
- Fakten und Zahlen nur aus dem geprüften Skript. Grafiken zeigen dieselben Zahlen wie der Text.
- Pro Szene höchstens 2–3 Grafiken, gross und klar. Keine Grafik über Oxis Kopf oder über den Untertiteln.
