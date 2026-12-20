import sys, os; sys.argv = ["x", "titan-fliegen"]; os.chdir("/home/claude/fx/series"); sys.path.insert(0, ".")
import vid_titan_fliegen as M
from common import *
from oxi import draw_on
im = bg((120, 70, 25), (215, 140, 60)).convert("RGB")
M.landscape(im, 0.4, ground=1500)
d = ImageDraw.Draw(im, "RGBA")
M.wings(d, 540, 950, 1.5, 0.3, 1.0, 1.0)
im = draw_on(im, 540, 950, 0.95, "wave", "wow", 0.5, False)
d = ImageDraw.Draw(im, "RGBA")
pop_text(im, "FLIEGEN", F("black", 170), CREAM, 540, 250, 1)
pop_text(im, "AUF TITAN?!", F("black", 140), GOLD, 540, 420, 1)
M.pill_k(d, 540, 1640, "ohne Motor, nur mit Flügeln", F("black", 62), A(M.INK, 1), A(M.AMBER, 1))
im.convert("RGB").save(sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith(".png") else "/home/claude/astroox-videos/titan-fliegen.png")
