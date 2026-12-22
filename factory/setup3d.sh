#!/bin/bash
# 3D-Umgebung fuer die Buehne v2 (nach setup.sh). Aufruf: bash factory/setup3d.sh   -> «3D ready»
set -e
REPO=$(cd "$(dirname "$0")/.." && pwd); B="$REPO/factory/blender"
python3 -c "import bpy" 2>/dev/null || pip install --break-system-packages -q "bpy==5.3.1" >/dev/null 2>&1 || pip install --break-system-packages -q bpy >/dev/null
python3 -c "import cv2, soundfile, PIL, scipy" 2>/dev/null || pip install --break-system-packages -q opencv-python-headless soundfile pillow scipy >/dev/null
mkdir -p /home/claude/fx /home/claude/v2 /home/claude/props3d /home/claude/out
ln -sfn "$REPO/factory/series" /home/claude/fx/series; ln -sfn "$REPO/factory/assets" /home/claude/fx/assets
cp -u "$B/scripts/saturn_test/scene.py" "$B/scripts/saturn_test/timing.json" "$B/textures/sky.exr" /home/claude/
F=/usr/share/fonts/truetype/google-fonts; mkdir -p $F; for f in "$REPO"/factory/fonts/Poppins-*.ttf; do [ -f "$F/$(basename "$f")" ] || cp "$f" $F/; done
[ -f /home/claude/v2/sky.npy ] || python3 - "$B/textures/sky.exr" <<'PY'
import bpy, sys, numpy as np      # OpenCV kann EXR nicht ueberall lesen, Blender immer
i = bpy.data.images.load(sys.argv[1]); w, h = i.size; a = np.empty(w * h * 4, np.float32); i.pixels.foreach_get(a); np.save("/home/claude/v2/sky.npy", a.reshape(h, w, 4)[::-1, :, :3].astype(np.float32))
PY
cd "$REPO/factory/series3d" && python3 -c "import stage3d, planets; planets.sky(); print('3D ready')"
