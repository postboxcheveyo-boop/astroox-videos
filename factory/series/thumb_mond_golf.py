import sys, os; sys.argv = ["x", "mond-golf"]; os.chdir("/home/claude/fx/series"); sys.path.insert(0, ".")
import vid_mond_golf as M
from common import *
from oxi import draw_on
from kit6 import txt, earthp
out = "/home/claude/astroox-videos/mond-golf.png"
im = bg((6, 8, 18), (30, 32, 46)).convert("RGB")
paste_c(im, earthp(110, 0.3), 860, 760, 1.0)
d = ImageDraw.Draw(im, "RGBA")
rng = random.Random(3)
for _ in range(140):
    x, y, r = rng.uniform(0, 1080), rng.uniform(0, 1300), rng.uniform(1, 3)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(rng.uniform(80, 220))))
M.ground(d, 1.0, 1350)
M.golfer(d, 420, 1400, 1.9, 1.0, swing=1.0)
pts = [(560 + 520 * u, 1390 - 620 * math.sin(math.pi * 0.55 * u)) for u in np.linspace(0, 0.85, 30)]
d.line(pts, fill=A(GOLD, 0.8), width=8)
M.ball(d, pts[-1][0], pts[-1][1], 26, 1.0, glow=0.8)
im = im.convert("RGB")
im = draw_on(im, 900, 1560, 0.7, "shock", "wow", 0.5, True)
d = ImageDraw.Draw(im, "RGBA")
pop_text(im, "GOLF AUF", F("black", 150), CREAM, 540, 230, 1)
pop_text(im, "DEM MOND", F("black", 150), CREAM, 540, 390, 1)
pop_text(im, "NUR 37 METER?!", F("black", 100), ORANGE, 540, 560, 1)
M.pill_k(d, 540, 1760, "Apollo 14 · nachgemessen", F("black", 54), A(M.INK, 1), A(GOLD, 1))
im.convert("RGB").save(out)
