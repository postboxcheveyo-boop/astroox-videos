import sys, importlib
sys.path.insert(0, "/home/claude/fx/series")
from common import *
name = sys.argv[1]; mod = importlib.import_module("vid_" + name.replace("-", "_"))
V = Video(name)
if sys.argv[2] == "auto":
    ts = []
    for s in V.scenes:
        ts.append(round(min(s["end"] - 0.3, s["lines"][-1]["t1"] - 0.2), 2))
        if len(s["lines"]) > 1 or s["key"] == "hook": ts.append(round(s["lines"][0]["t0"] + 1.0, 2))
else: ts = [float(x) for x in sys.argv[2:]]
ts = sorted(ts)
run(name, mod, "preview", ts)
from PIL import Image
import glob, os
fs = [f"/home/claude/fx/series/{name}/prev/p_{t:05.2f}.jpg" for t in ts]
cols = 6; rows = (len(fs) + cols - 1) // cols
s = Image.new("RGB", (cols * 216, rows * 384))
for i, f in enumerate(fs): s.paste(Image.open(f).resize((216, 384)), ((i % cols) * 216, (i // cols) * 384))
s.save(f"/home/claude/fx/series/{name}/prev/sheet.jpg"); print(ts)
