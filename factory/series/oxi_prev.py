"""Preview Oxi on an existing short without touching it: python oxi_prev.py <name> x y s t1 t2 ..."""
import sys, importlib
sys.path.insert(0, "/home/claude/fx/series")
name, x, y, s = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
ts = [float(a) for a in sys.argv[5:]]
sys.argv = [sys.argv[0], name]
from common import *
from oxi import oxi
mod = importlib.import_module("vid_" + name.replace("-", "_"))
mod.post = lambda V, im, t, i: oxi(im, V, t, x=x, y=y, s=s)
V = Video(name); fr = Frame(V, mod)
from PIL import Image
ims = []
for tt in ts:
    fr.reset_for(tt); ims.append(fr.render(int(tt * FPS)).convert("RGB").resize((360, 640)))
o = Image.new("RGB", (360 * len(ims), 640))
for i, im in enumerate(ims): o.paste(im, (i * 360, 0))
o.save(f"/tmp/oxp_{name}.jpg", quality=85); print("ok", name, DUR)
