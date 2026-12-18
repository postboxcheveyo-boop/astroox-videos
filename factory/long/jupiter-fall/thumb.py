"""Zwei Thumbnails: A = Querschnitt ohne Boden «KEIN BODEN!», B = Kapsel glüht über Jupiter «58 MINUTEN»"""
import sys, math, os; sys.path.insert(0, "/home/claude/fx/long/jupiter-fall"); sys.path.insert(0, "/home/claude/fx/long")
from kit import *
import scenes as SC, mascot as M
OUT = "/home/claude/fx/long/../lang/jupiter-fall"
def save(img, n): cv2.imwrite(f"{OUT}/{n}.png", cv2.resize(img[:, :, :3], (1280, 720), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_PNG_COMPRESSION, 9])
# A: Jupiter aufgeschnitten, Kapsel stürzt ins Leere
img = space_bg(0, 0, drift=(0, 0), dim=.8); cv = Canvas(img); x, y, r = 1330, 560, 470
SC.section(cv, x, y, r); c = cv.c; c.save(); c.new_path(); c.move_to(x, y); c.arc(x, y, r + 2, -math.pi / 2, math.pi); c.close_path(); c.clip(); globe(cv, x, y, r, "jupiter", -40, 3, 0, (-.45, .25, .85), amb=.15); c.restore()
cv.line([(x, y - r), (x, y + 30)], GOLD, 10, .9, dash=[26, 18]); SC.capsule(cv, x + 6, y - r + 120, .9, heat=.6); cv.text("?", x + 170, y + 40, 220, "black", GOLD, 1, shadow=.9)
cv.text("KEIN", 80, 300, 250, "black", WHITE, 1, anchor="l", shadow=.95); cv.text("BODEN!", 80, 540, 250, "black", GOLD, 1, anchor="l", shadow=.95); M.draw(cv.c, 330, 880, 1.0, "shock", "wow", .5); cv.done(); save(img, "thumb_A")
# B: glühende Kapsel über Jupiter
img = space_bg(0, 2, drift=(0, 0), dim=.8); cv = Canvas(img); globe(cv, 1150, 1450, 1150, "jupiter", 60, 3, 0, (-.3, .5, .8), amb=.15)
SC.capsule(cv, 1350, 330, 1.5, rot=-.35, heat=1.0); cv.text("58", 80, 330, 330, "black", GOLD, 1, anchor="l", shadow=.95); cv.text("MINUTEN", 80, 560, 170, "black", WHITE, 1, anchor="l", shadow=.95)
cv.text("IN JUPITER", 90, 700, 90, "black", WHITE, 1, anchor="l", shadow=.95); cv.done(); save(img, "thumb_B")
