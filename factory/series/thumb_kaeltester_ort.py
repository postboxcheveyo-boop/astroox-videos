import sys, os; sys.argv = ["x", "kaeltester-ort"]; os.chdir("/home/claude/fx/series"); sys.path.insert(0, ".")
import vid_kaeltester_ort as M
from common import *
from oxi import draw_on
im = bg((4, 8, 24), (30, 60, 110)).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
for x, y, r, ph, b in STARS[:140]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=A(WHITE, b * 0.8))
M.put(im, M.nebula(True), 540, 960, 2.0, 0, 1); d = ImageDraw.Draw(im, "RGBA")
M.therm(d, 920, 760, 1220, 0.03, 1, M.ICE)
pop_text(im, "KÄLTER ALS", F("black", 140), CREAM, 540, 250, 1)
pop_text(im, "DAS ALL!", F("black", 150), CYAN, 540, 420, 1)
M.pill_k(d, 680, 1480, "-272 °C", F("black", 90), A(M.INK, 1), A(M.ICE, 1))
im = draw_on(im, 220, 1620, 1.0, "shock", "wow", 0.5, False)
im.convert("RGB").save("/home/claude/astroox-videos/kaeltester-ort.png")
