import sys, os; sys.argv = ["x", "skylab-strafzettel"]; os.chdir("/home/claude/fx/series"); sys.path.insert(0, ".")
import vid_skylab_strafzettel as M
from common import *
from oxi import draw_on
im = bg((14, 10, 34), (150, 64, 44)).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
for x, y, r, ph, b in STARS[:120]:
    if y < 1100: d.ellipse([x - r, y - r, x + r, y + r], fill=A(WHITE, b * 0.8))
d = M.falling(im, d, 0.3, 1, 420, 800, 1.4)
M.put(im, M.ticket(), 760, 1290, 1.45, 8, 1); d = ImageDraw.Draw(im, "RGBA")
pop_text(im, "STRAFZETTEL", F("black", 134), CREAM, 540, 260, 1)
pop_text(im, "FÜR DIE NASA!", F("black", 132), ORANGE, 540, 430, 1)
im = draw_on(im, 230, 1560, 1.0, "shock", "wow", 0.5, False)
im.convert("RGB").save("/home/claude/astroox-videos/skylab-strafzettel.png")
