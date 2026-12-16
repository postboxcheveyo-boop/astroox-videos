import sys, importlib
sys.path.insert(0, "/home/claude/fx/series")
name = sys.argv[1]; specs = [tuple(float(v) for v in a.split(":")) for a in sys.argv[2:]]
sys.argv = [sys.argv[0], name]
from common import *
from oxi import oxi
from PIL import Image
mod = importlib.import_module("vid_" + name.replace("-", "_"))
V = Video(name); fr = Frame(V, mod); ims = []
for (tt, x, y, s) in specs:
    mod.post = lambda V, im, t, i, x=x, y=y, s=s: oxi(im, V, t, x=x, y=y, s=s, enter=0)
    fr.reset_for(tt); ims.append(fr.render(int(tt * FPS)).convert("RGB").resize((360, 640)))
o = Image.new("RGB", (360 * len(ims), 640))
for i, im in enumerate(ims): o.paste(im, (i * 360, 0))
o.save(f"/tmp/oxm_{name}.jpg", quality=85); print("ok")
