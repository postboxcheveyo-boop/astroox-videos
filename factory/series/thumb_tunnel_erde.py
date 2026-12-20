import sys, os; sys.argv = ["x", "tunnel-erde"]; os.chdir("/home/claude/fx/series"); sys.path.insert(0, ".")
import vid_tunnel_erde as M
from common import *
from oxi import draw_on
im = bg((4, 8, 24), (18, 30, 70)).convert("RGBA")
d = M.xsec(im, 1.0, 0.3, cx=540, cy=1050, r=430)
M.faller(im, 860, 1.0, x=540, s=0.42, rot=180, spd=0.9)
d = ImageDraw.Draw(im, "RGBA")
M.pin(d, 540, 620, "Spanien", CREAM, 1.0); M.pin(d, 540, 1480, "Neuseeland", GOLD, 1.0, below=True)
im = draw_on(im, 190, 1400, 0.75, "shock", "wow", 0.5, False)
d = ImageDraw.Draw(im, "RGBA")
pop_text(im, "38 MINUTEN", F("black", 150), CREAM, 540, 240, 1)
pop_text(im, "DURCH DIE ERDE?!", F("black", 112), GOLD, 540, 400, 1)
M.pill_k(d, 540, 1700, "Spring rein – und halt dich fest!", F("black", 58), A(M.INK, 1), A(GOLD, 1))
im.convert("RGB").save("/home/claude/astroox-videos/tunnel-erde.png")
