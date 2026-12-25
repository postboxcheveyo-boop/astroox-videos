"""YouTube-Thumbnail eines Shorts als JPG (Windsor nimmt hoechstens 2 MB): python3 factory/yt_thumbs/machen.py <videodatei ohne .mp4> [bild.png]
Liest <name>.png im Repo-Hauptordner (oder das angegebene Bild) und schreibt factory/yt_thumbs/<name>.jpg (1080x1920). Das PNG bleibt unveraendert.
Der Posting-Agent laedt dieses JPG nach dem Upload bei YouTube hoch."""
import sys, os
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); n = sys.argv[1].removesuffix(".mp4"); q = sys.argv[2] if len(sys.argv) > 2 else f"{H}/../../{n}.png"; z = f"{H}/{n}.jpg"
im = Image.open(q).convert("RGB"); assert im.height > im.width, f"nicht im Hochformat: {im.size}"
for g in (92, 88, 82, 75):
    im.save(z, quality=g, optimize=True)
    if os.path.getsize(z) < 1.9e6: break
assert os.path.getsize(z) < 1.9e6; print("YT-THUMBNAIL", os.path.normpath(z), im.size, os.path.getsize(z) // 1000, "KB")
