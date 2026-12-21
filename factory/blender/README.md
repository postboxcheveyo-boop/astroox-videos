# Blender-Dateien: Oxi in 3D und «Erde mit Ringen»

Stand 22.12.2026, Blender 5.3 (Python-Paket `bpy`), Render-Engine Cycles, 24 Bilder/s, 720x1280 (Export auf 1080x1920).

## blend/
| Datei | Inhalt |
|---|---|
| `oxi_figur.blend` | Nur Oxi, neutrale Pose, ohne Animation. Ausgangspunkt für neue Szenen. |
| `erde_mit_ringen.blend` | Oxis ganze Animation aus dem Ringe-Video (Bild 0–685, 5 Szenen), mit Schneehügel und Licht. Durchsichtiger Hintergrund. |
| `saturn_test.blend` | Erster 3D-Test: Oxi vor Saturn (Bild 0–253), komplette Szene. |
| `alpen.blend` | Alpen-Kulisse der Abendszene. |
| `asteroid.blend` | Asteroid. |

Die Animation ist pro Bild eingebacken (Keyframes). Grössere Änderungen macht man besser in den Skripten und erzeugt die Datei neu.
**Erde, Ringe, Sterne und Asteroiden-Trümmer des Ringe-Videos sind nicht in Blender**, sie kommen aus `bg.c`, `bgr.py` und `comp.py`.

## textures/
| Datei | Inhalt |
|---|---|
| `sky.exr` | Sternenhimmel 8192x4096 (selbst erzeugt). Die .blend-Dateien greifen relativ darauf zu, Ordner nicht verschieben. |
| `earth-*.jpg/png`, `clouds.png` | Erde: Tag, Nacht, Höhen, Wasser, Wolken. Aus dem npm-Paket `three-globe`, Lizenz in `LICENSE_three-globe.txt`. |
| `alpen_terr.png` | Fertig gerenderte Alpen für `comp.py`. |
| `asteroid/` | 24 Drehbilder des Asteroiden für `comp.py`. |

## scripts/erde_mit_ringen/
| Datei | Aufgabe |
|---|---|
| `oxi.py` | Oxis Posen, Mimik, Licht und Rendering (nutzt die Figur aus `saturn_test/scene.py`) |
| `bg.c`, `bgr.py` | Eigener Renderer für Erde, Atmosphäre, Ringe, Schatten, Himmel |
| `comp.py` | Setzt alles zusammen: Kamera, Asteroid, Schnee, Untertitel, Export |
| `terr.py`, `rock.py` | Alpen und Asteroid |
| `timing.py`, `timing.json` | Sprech-Startzeiten und Mundbewegung aus der Lautstärke |
| `mix.py` | Tonmischung |

## scripts/saturn_test/
`scene.py` baut Oxi und die Saturn-Szene (von allen anderen Skripten gebraucht). `timing.py`, `timing.json`, `mix.py`, `comp.py` wie oben.

## scripts/hilfen/
`blend_export.py` erzeugt die .blend-Dateien neu, `sky_npy.py` macht aus `sky.exr` die Datei `sky.npy` für `bgr.py`, `sky_kleiner.py` verkleinert `sky.exr`.

## Ringe-Video neu rendern
Die Skripte erwarten feste Ordner unter `/home/claude`. Aus `factory/blender/`:

```bash
pip install bpy opencv-python-headless pillow numpy
mkdir -p /home/claude/v2/rk /home/claude/dl/package/example/{img,clouds}
cp scripts/saturn_test/scene.py textures/sky.exr /home/claude/
cp scripts/erde_mit_ringen/* scripts/hilfen/sky_npy.py /home/claude/v2/
cp textures/earth-* /home/claude/dl/package/example/img/
cp textures/clouds.png /home/claude/dl/package/example/clouds/
cp textures/alpen_terr.png /home/claude/v2/terr.png
cp textures/asteroid/*.png /home/claude/v2/rk/
cd /home/claude/v2
python3 sky_npy.py ../sky.exr sky.npy
gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC bg.c -o bg.so -lm
python3 oxi.py ox 5 0-685          # ca. 1 Std. ohne Grafikkarte
python3 comp.py 45,205,460,600     # Kontrollbilder nach k/ (Ordner vorher anlegen)
python3 mix.py && python3 comp.py  # Ton und Export nach final.mp4, ca. 12 Min.
```

Nicht enthalten sind die Tonspuren für `timing.py` und `mix.py`: h1–h3 (Helmut), o1–o2 (Oxi), mu (Musik), s1–s3 (Effekte), jeweils als .wav mit 48 kHz, Sprache mono, Rest stereo. `timing.json` liegt fertig bei. Benötigte Schrift: Poppins Bold unter `/usr/share/fonts/truetype/google-fonts/`.
