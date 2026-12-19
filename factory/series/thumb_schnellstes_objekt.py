import sys, os; sys.argv = ["x", "schnellstes-objekt"]; os.chdir("/home/claude/fx/series"); sys.path.insert(0, ".")
import vid_schnellstes_objekt as M
from common import *
from oxi import draw_on
im = bg((4, 8, 24), (60, 30, 30)).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
for x, y, r, ph, b in STARS[:140]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=A(WHITE, b * 0.8))
M.sun_big(im, 120, 1050, 300); d = ImageDraw.Draw(im, "RGBA")
M.zoom_streak(d, 1080, 600, 640, 950, 1.0)
M.probe(d, 640, 950, 1.3, 1.0, ang=math.atan2(950 - 1050, 640 - 120))
pop_text(im, "SCHNELLER", F("black", 150), CREAM, 540, 250, 1)
pop_text(im, "ALS ALLES!", F("black", 150), GOLD, 540, 420, 1)
M.pill_k(d, 540, 1420, "692'000 km/h", F("black", 90), A(M.INK, 1), A(GOLD, 1))
im = draw_on(im, 860, 1700, 0.9, "shock", "wow", 0.5, True)
im.convert("RGB").save("/home/claude/astroox-videos/schnellstes-objekt.png")
