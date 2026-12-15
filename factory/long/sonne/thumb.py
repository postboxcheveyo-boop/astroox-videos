"""Thumbnail video 3: half Sun / half darkness, Earth in the dark, '8:20' timer."""
import sys, cv2, math
sys.path.insert(0, "/home/claude/fx/long")
import importlib.util as u
s = u.spec_from_file_location("sc", "/home/claude/fx/long/sonne/scenes.py"); SC = u.module_from_spec(s); s.loader.exec_module(SC)
from engine import W, H, Canvas, GOLD, WHITE, CYAN, RED
from art import space_bg
import art
img = space_bg(2.0, 1, drift=(0, 0), dim=0.8); cv = Canvas(img)
SC.cv_t[0] = 0
cv.image(art.sun_s(), 430, 560, 330 / SC.SUN_R)
c = cv.c; c.save(); c.rectangle(430, 0, 600, H); c.clip()   # right half of the sun "erased"
c.restore()
cv.circle(430, 560, 335, stroke=(0.6, 0.6, 0.7), lw=6, dash=[18, 14], a=0.0)
# cut the sun in half: cover right half with dark + dashed outline
c.save(); c.new_path(); c.arc(430, 560, 333, -math.pi / 2, math.pi / 2); c.close_path(); c.clip()
cv.src((0.01, 0.01, 0.03)); c.paint(); c.restore()
c.save(); c.new_path(); c.arc(430, 560, 330, -math.pi / 2, math.pi / 2); cv.src((0.7, 0.7, 0.8), 0.8); c.set_line_width(6); c.set_dash([18, 14]); c.stroke(); c.restore()
SC.earth(cv, 1500, 640, 170, dark=0.55)
cv.text("8:20", 1420, 250, 210, "black", GOLD, 1, track=2)
cv.text("SONNE WEG?", 1300, 960, 110, "black", WHITE, 1, track=2)
cv.done()
cv2.imwrite("/home/claude/fx/long/sonne/Thumbnail Sonne weg.png", cv2.resize(img[:, :, :3], (1280, 720), interpolation=cv2.INTER_AREA))
print("ok")
