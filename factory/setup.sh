#!/bin/bash
# Prepare a fresh session for the astroox factory. Run from anywhere: bash factory/setup.sh
set -e
REPO=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p /home/claude/fx
ln -sfn "$REPO/factory/series" /home/claude/fx/series
ln -sfn "$REPO/factory/long" /home/claude/fx/long
pip install --break-system-packages -q numpy pillow soundfile scipy num2words sherpa-onnx cairocffi opencv-python-headless >/dev/null
if [ ! -f /usr/share/fonts/opentype/inter/InterDisplay-Black.otf ]; then
  mkdir -p /usr/share/fonts/opentype/inter && cp "$REPO"/factory/fonts/*.otf /usr/share/fonts/opentype/inter/ && fc-cache -f >/dev/null 2>&1 || true
fi
command -v ffmpeg >/dev/null || (apt-get update -q && apt-get install -y -q ffmpeg)
mkdir -p /tmp/sx
[ -d /tmp/sx/sherpa-onnx-whisper-small ] || curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C /tmp/sx
python3 -c "import sys; sys.path.insert(0,'/home/claude/fx/series'); import common, oxi, asr; print('factory ready')"
