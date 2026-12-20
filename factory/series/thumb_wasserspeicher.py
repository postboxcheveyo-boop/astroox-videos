import sys, os; sys.argv = ["x", "wasserspeicher"]; os.chdir("/home/claude/fx/series"); sys.path.insert(0, ".")
import vid_wasserspeicher as M
from common import *
from oxi import draw_on
from kit6 import earthp, txt
out = sys.argv[1] if False else "/home/claude/astroox-videos/wasserspeicher.png"
im = bg((4, 14, 40), (20, 60, 120)).convert("RGB")
M.put(im, M.cloud(), 560, 1000, 1.3, 1.0)
M.quasar(im, 560, 1000, 1.0, 0.4, 1.4)
paste_c(im, earthp(110, 0.6), 200, 1420, 1.0)
d = ImageDraw.Draw(im, "RGBA")
txt(d, (200, 1570), "alle Ozeane", font=F("black", 44), fill=A(M.SKY, 1), anchor="mm")
im = draw_on(im, 900, 1420, 0.75, "shock", "wow", 0.5, True)
d = ImageDraw.Draw(im, "RGBA")
pop_text(im, "140 BILLIONEN", F("black", 136), CREAM, 540, 240, 1)
pop_text(im, "OZEANE WASSER!", F("black", 116), M.SKY, 540, 400, 1)
M.pill_k(d, 540, 1720, "Der grösste Wasserspeicher im All", F("black", 54), A(M.INK, 1), A(GOLD, 1))
im.convert("RGB").save(out)
