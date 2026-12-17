"""Zwei Thumbnails: A = Mond zerfällt über der Küste «MOND WEG!», B = Erde kippt «ERDE KIPPT?»"""
import sys, math; sys.path.insert(0, "/home/claude/fx/long/mond-weg")
from kit import *
OUT = "/home/claude/fx/long/../lang/mond-weg"; sys.path.insert(0, "/home/claude/fx/long"); import mascot as M
def save(img, n): cv2.imwrite(f"{OUT}/{n}.png", cv2.resize(img[:, :, :3], (1280, 720), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_PNG_COMPRESSION, 9])
# A
img = mix(starnight(0, 1.1), moonnight(), .35); cv = Canvas(img); x, y, r = 1330, 480, 390; cv.glow(x, y, 820, (.75, .85, 1), .6); rng = np.random.default_rng(4)
globe(cv, x, y, r, "mond", 0, 0, 0, (-.35, .25, 1), amb=.25); cv.done()
m = img.copy(); bg_ = mix(starnight(0, 1.1), moonnight(), .35); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); n = art.fbm(H, W, 22, 40, 4, 9); e = np.clip(((x + 40 - xx) / 300 + (n - .5) * 2.6 + .25) * 3, 0, 1)[..., None]; img = (m * e + bg_ * (1 - e)).astype(np.uint8).copy(order="C"); cv = Canvas(img)
for k in range(330):      # Splitter fliegen nach rechts weg
    u = rng.random() ** 1.3; an = rng.uniform(-1.15, 1.15); px, py = x + 40 + u * 620, y + math.sin(an) * r * (.9 + .4 * u); s = (1 - u) * 17 + 3; a0 = rng.random() * 6; g = rng.uniform(.5, .95); poly(cv, [(px + s * math.cos(a0 + q), py + s * math.sin(a0 + q)) for q in (0, 1.9, 3.6, 5.0)], (g, g, g * .95), 1 - .6 * u)
cv.circle(x, y, r, stroke=(.8, .88, 1), lw=7, a=.55, dash=[26, 22]); hills(cv, 990, 25, (.015, .02, .05), .5)
cv.text("MOND", 90, 330, 270, "black", WHITE, 1, anchor="l", shadow=.9); cv.text("WEG!", 90, 600, 300, "black", GOLD, 1, anchor="l", shadow=.9); M.draw(cv.c, 330, 905, .95, "shock", "wow", .5); cv.done(); save(img, "thumb_A")
# B
img = space_bg(0, 2, drift=(0, 0), dim=.9); cv = Canvas(img); sun(cv, 1990, 520, 330); X, Y, R = 1080, 560, 350; globe(cv, X, Y, R, "erde", 25, 78, light=(1, .1, .75), amb=.14); axis(cv, X, Y, R, 78, RED, ext=1.28); arc_deg(cv, X, Y, 465, 8, 62, RED, 22); s, c = math.sin(math.radians(68)), math.cos(math.radians(68)); tx, ty = X + 465 * s, Y - 465 * c; poly(cv, [(tx - 55, ty - 22), (tx + 45, ty - 40), (tx + 8, ty + 55)], RED)
cv.text("ERDE", 70, 250, 250, "black", WHITE, 1, anchor="l", shadow=.95); cv.text("KIPPT?", 70, 490, 250, "black", GOLD, 1, anchor="l", shadow=.95); moon(cv, 330, 830, 120, 1, glow=1); cross(cv, 330, 830, 250); cv.done(); save(img, "thumb_B")
