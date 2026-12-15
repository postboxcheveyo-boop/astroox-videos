"""YouTube thumbnail for long video 2: a giant star filling the frame, the Sun as a dot."""
import sys, cv2, math
sys.path.insert(0, "/home/claude/fx/long"); sys.path.insert(0, "/home/claude/fx/long/sterne")
import importlib.util as u
s = u.spec_from_file_location("sc", "/home/claude/fx/long/sterne/scenes.py"); SC = u.module_from_spec(s); s.loader.exec_module(SC)
from engine import W, H, Canvas, GOLD, WHITE, CYAN
from art import space_bg
img = space_bg(3.0, 2, drift=(0, 0), dim=0.7); cv = Canvas(img)
cv.image(SC.star_s("deep"), 1400, 600, 760 / SC.SPR_R)
cv.glow(1400, 600, 1100, (1, 0.35, 0.1), 0.25)
# the Sun: tiny dot with a ring and arrow
sx, sy = 380, 640
cv.glow(sx, sy, 22, (1, 0.85, 0.4), 1.0); cv.circle(sx, sy, 3.5, fill=(1, 1, 0.85))
cv.circle(sx, sy, 62, stroke=GOLD, lw=8)
cv.line([(sx + 44, sy + 44), (sx + 130, sy + 130)], GOLD, 14)
cv.text("DIE SONNE", sx, sy + 200, 70, "black", WHITE, 1, track=2)
cv.text("1 PIXEL?", 420, 220, 190, "black", GOLD, 1, track=2)
cv.text("2150 × GRÖSSER", 1400, 980, 72, "black", WHITE, 1, track=2)
cv.done()
out = cv2.resize(img[:, :, :3], (1280, 720), interpolation=cv2.INTER_AREA)
cv2.imwrite("/home/claude/fx/long/sterne/Thumbnail Groesste Sterne.png", out)
print("ok")
