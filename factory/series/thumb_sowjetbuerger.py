import sys, os; sys.argv = ["x", "sowjetbuerger"]; os.chdir("/home/claude/fx/series"); sys.path.insert(0, ".")
import vid_sowjetbuerger as M
from common import *
from oxi import draw_on
im = bg((8, 14, 40), (70, 20, 30)).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
for x, y, r, ph, b in STARS[:140]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=A(WHITE, b * 0.8))
M.ussr_map(im, 40, 820, 1.0, 0.9, 0.6, back=0.3, t=0.4); d = ImageDraw.Draw(im, "RGBA")
M.put(im, M.mir(), 540, 690, 1.0, -8, 1.0); d = ImageDraw.Draw(im, "RGBA")
M.put(im, M.passport("sov", 0.4), 830, 1400, 0.8, 10, 1.0); d = ImageDraw.Draw(im, "RGBA")
stamp(im, "UNGÜLTIG?", RED, 830, 1400, 1.0, rot=-14, size=56)
pop_text(im, "SEIN LAND", F("black", 150), CREAM, 540, 250, 1)
pop_text(im, "IST WEG!", F("black", 150), GOLD, 540, 420, 1)
M.pill_k(d, 300, 1420, "311 Tage im All", F("black", 64), A(M.INK, 1), A(GOLD, 1))
im = draw_on(im, 240, 1700, 0.9, "shock", "wow", 0.5, False)
im.convert("RGB").save("/home/claude/astroox-videos/sowjetbuerger.png")
