"""Two more thumbnail options for long video 3."""
import sys, math, cv2, numpy as np
sys.path.insert(0, "/home/claude/fx/long")
import importlib.util as u
s = u.spec_from_file_location("sc", "/home/claude/fx/long/sonne/scenes.py"); SC = u.module_from_spec(s); s.loader.exec_module(SC)
from engine import W, H, Canvas, GOLD, WHITE, CYAN, RED, CREAM, clamp
from art import space_bg, gradient_bg
import art, cairocffi as cairo
SC.cv_t[0] = 0.0
def save(img, name):
    cv2.imwrite(f"/home/claude/fx/long/sonne/{name}", cv2.resize(img[:, :, :3], (1280, 720), interpolation=cv2.INTER_AREA))

# ---- Option B: before / after split
day = gradient_bg((0.22, 0.48, 0.9), (0.75, 0.86, 0.97))
night = space_bg(1.0, 1, drift=(0, 0), dim=1.0)
img = day.copy(); img[:, W // 2:] = night[:, W // 2:]
cv = Canvas(img)
SC.sun(cv, 420, 260, 120)
c = cv.c; c.save(); c.rectangle(W // 2, 0, W // 2, H); c.clip(); SC.night_sky(cv, 1.0, n=700, ymax=760); c.restore()
c.save(); c.rectangle(0, 0, W // 2, H); c.clip(); SC.landscape(cv, y0=800, col=(0.15, 0.32, 0.12)); c.restore()
c.save(); c.rectangle(W // 2, 0, W // 2, H); c.clip(); SC.landscape(cv, y0=800, lights=1.0); c.restore()
cv.circle(1440, 260, 120, stroke=(0.8, 0.8, 0.9), lw=6, a=0.8, dash=[18, 14])
cv.line([(W // 2, 0), (W // 2, H)], WHITE, 10, 1)
cv.rrect(W // 2 - 300, 430, W // 2 + 300, 610, 30, fill=(0.03, 0.03, 0.08), a=0.92, stroke=(1, 1, 1, 0.6), lw=4)
cv.text("8:20", W // 2, 525, 150, "black", GOLD, 1, track=2)
cv.text("JETZT", 480, 960, 96, "black", WHITE, 1, track=3)
cv.text("8 MIN SPÄTER", 1440, 960, 96, "black", WHITE, 1, track=3)
cv.done(); save(img, "Thumbnail Sonne weg B.png")

# ---- Option C: frozen dark Earth, huge temperature
img = space_bg(2.0, 2, drift=(0, 0), dim=0.85); cv = Canvas(img)
cv.glow(1450, 560, 700, (0.4, 0.6, 1.0), 0.22)
cv.image(SC.iceearth_s(), 1480, 560, 400 / SC.EARTH_R)
cv.circle(1480, 560, 404, fill=(0, 0, 0.04), a=0.35)
for p in np.random.default_rng(3).random((140, 3)):
    cv.circle(1080 + p[0] * 800, 140 + p[1] * 840, 2 + 4 * p[2], fill=(0.85, 0.95, 1), a=0.55)
cv.circle(250, 230, 105, stroke=(0.75, 0.75, 0.85), lw=6, a=0.9, dash=[16, 12])
cv.text("SONNE?", 250, 395, 54, "black", GOLD, 1)
cv.text("−240 °C", 540, 620, 190, "black", CYAN, 1, track=2)
cv.text("OHNE SONNE", 540, 800, 100, "black", WHITE, 1, track=3)
cv.done(); save(img, "Thumbnail Sonne weg C.png")
print("ok")
