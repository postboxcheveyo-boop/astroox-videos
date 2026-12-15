import sys, math, numpy as np, cv2
sys.path.insert(0, "/home/claude/fx/long"); sys.path.insert(0, "/home/claude/fx/long/bh")
import engine
from bhrender import BHView
TW, TH = 1280, 720
v = BHView("thumb", TW, TH, 28, 7, 46, -11, 1, -6)
img = v.render(2.0, exposure=1.45, bloom=0.8)
bgra = engine.rgb_to_bgra(img)
engine.W, engine.H = TW, TH   # canvas works on this size
import art
cv = engine.Canvas(bgra)
# vignette left so the text reads
g = __import__("cairocffi").LinearGradient(0, 0, 760, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0.75); g.add_color_stop_rgba(1, 0, 0, 0, 0)
cv.c.set_source(g); cv.c.rectangle(0, 0, 760, TH); cv.c.fill()
cv.glow(905, 445, 120, engine.RED, 0.35)
art.astronaut(cv, 905, 450, 0.42, rot=0.55, sx=0.62, sy=1.9, wave=0.6)
def big(s, x, y, size, col):
    c = cv.c; cv.font("black", size); c.save(); c.move_to(x, y); c.text_path(s)
    c.set_source_rgba(0, 0, 0, 1); c.set_line_width(size * 0.16); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill(); c.restore()
big("KEIN", 60, 300, 168, engine.WHITE)
big("ZURÜCK", 60, 470, 168, engine.GOLD)
cv.done()
cv2.imwrite("/home/claude/fx/long/sl/Thumbnail Schwarzes Loch.png", bgra[:, :, :3])
print("ok")
