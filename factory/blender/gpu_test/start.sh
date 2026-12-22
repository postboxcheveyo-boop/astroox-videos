#!/bin/bash
# Oxi-Grafikkarten-Test fuer einen gemieteten Computer (Ubuntu mit NVIDIA). Laedt alles selbst, rendert ca. 60 Bilder, misst die Zeit.
set -e
B="${BASIS:-https://raw.githubusercontent.com/postboxcheveyo-boop/astroox-videos/main/factory/blender}"
D="${ZIEL:-/workspace}/oxi_test"; mkdir -p "$D/blend" "$D/textures" "$D/bilder"; cd "$D"
echo "1/4 Systempakete ..."
if [ "$(id -u)" = 0 ]; then apt-get update -qq || true; apt-get install -y -qq curl libxrender1 libxi6 libxkbcommon0 libsm6 libice6 libgl1 libegl1 libxxf86vm1 libxfixes3 >/dev/null || true; fi
echo "2/4 Blender-Dateien ..."
curl -fsSL "$B/blend/erde_mit_ringen.blend" -o blend/erde_mit_ringen.blend
curl -fsSL "$B/textures/sky.exr" -o textures/sky.exr
curl -fsSL "$B/gpu_test/gpu_test.py" -o gpu_test.py
echo "3/4 Blender installieren (ca. 2-4 Min.) ..."
python3 -m pip install -q --break-system-packages uv 2>/dev/null || python3 -m pip install -q uv
python3 -m uv venv -q --clear --python 3.13 venv
python3 -m uv pip install -q --python venv/bin/python bpy==5.3.1
echo "4/4 Rendern ..."
venv/bin/python gpu_test.py blend/erde_mit_ringen.blend bilder "$@" 2>&1 | grep -E ">>>|=====|Geraet|Normal|Schoener|Geht nicht|FEHLER|Error" || true
[ -f bilder/ergebnis.txt ] || { echo "Es hat nicht geklappt. Bitte den Text oben an Claude schicken."; exit 1; }
venv/bin/python -c "import shutil;shutil.make_archive('oxi_test_ergebnis','zip','bilder')"
echo "Fertig. Datei zum Herunterladen: $D/oxi_test_ergebnis.zip"
echo "WICHTIG: Danach den Miet-Computer mit 'Terminate' loeschen, sonst laufen Kosten weiter."
