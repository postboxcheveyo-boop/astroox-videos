import sys, os; sys.argv = ["x", "mars-einheiten"]; os.chdir("/home/claude/fx/series"); sys.path.insert(0, ".")
import vid_mars_einheiten as M
from common import *
from oxi import draw_on
from kit6 import txt
from vid_mars import mars
out = "/home/claude/astroox-videos/mars-einheiten.png"
im = bg((26, 8, 6), (80, 30, 18)).convert("RGB")
paste_c(im, mars(330, 0.4), 640, 1150, 1.0)
d = ImageDraw.Draw(im, "RGBA")
M.mco(d, 330, 820, 1.2, 1.0, ang=0.35, glow=0.8)
im = draw_on(im, 900, 1500, 0.75, "shock", "wow", 0.5, True)
d = ImageDraw.Draw(im, "RGBA")
pop_text(im, "125 MIO. $", F("black", 150), CREAM, 540, 240, 1)
pop_text(im, "WEG – WEGEN", F("black", 110), M.USC, 540, 400, 1)
pop_text(im, "EINER EINHEIT", F("black", 110), M.USC, 540, 530, 1)
M.pill_k(d, 540, 1720, "Der teuerste Einheiten-Fehler", F("black", 54), A(M.INK, 1), A(GOLD, 1))
im.convert("RGB").save(out)
