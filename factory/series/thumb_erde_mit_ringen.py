import sys, os; sys.argv = ["x", "erde-mit-ringen"]; os.chdir("/home/claude/fx/series"); sys.path.insert(0, ".")
import vid_erde_mit_ringen as M
from common import *
from oxi import draw_on
im = bg((4, 8, 24), (30, 50, 110)).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
for x, y, r, ph, b in STARS[:140]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=A(WHITE, b * 0.8))
M.put(im, M.ringed_earth(250, 0.32, 0.05), 540, 1000, 1.0); d = ImageDraw.Draw(im, "RGBA")
pop_text(im, "DIE ERDE", F("black", 150), CREAM, 540, 250, 1)
pop_text(im, "MIT RING?!", F("black", 150), GOLD, 540, 420, 1)
M.pill_k(d, 540, 1420, "vor 466 Mio. Jahren?", F("black", 70), A(M.INK, 1), A(M.SAND, 1))
im = draw_on(im, 860, 1700, 0.9, "shock", "wow", 0.5, True)
im.convert("RGB").save("/home/claude/astroox-videos/erde-mit-ringen.png")
