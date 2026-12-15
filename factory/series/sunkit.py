"""Shared drawing for the three teaser shorts of long video 3 (Sonne verschwindet).
Draws with the long-video cairo engine in portrait, on top of the kit background."""
import sys, math
sys.path.insert(0, "/home/claude/fx/long")
import engine
engine.W, engine.H = 1080, 1920
import importlib.util as _u
_s = _u.spec_from_file_location("sonne_scenes", "/home/claude/fx/long/sonne/scenes.py")
SS = _u.module_from_spec(_s); _s.loader.exec_module(SS)   # sun(), earth(), planet_s(), moon_s(), thermo(), counter_box(), night_sky()
import numpy as np, cv2, cairocffi as cairo
from PIL import Image
from engine import clamp, lerp, eo, eio, GOLD, ORANGE, CREAM, RED, CYAN, WHITE, DIM

W, H = 1080, 1920

def begin(im, t):
    SS.cv_t[0] = t
    arr = cv2.cvtColor(np.array(im.convert("RGB")), cv2.COLOR_RGB2BGRA)
    return arr, engine.Canvas(arr)

def commit(im, arr, cv):
    cv.done()
    im.paste(Image.fromarray(cv2.cvtColor(arr, cv2.COLOR_BGRA2RGB)))

def mmss(sec): return f"{int(sec // 60)}:{int(sec % 60):02d}"

PLANETS = {
    "Venus": ((0.9, 0.8, 0.6), (1, 0.9, 0.7), 40), "Mars": ((0.8, 0.35, 0.2), (0.6, 0.25, 0.15), 41),
    "Jupiter": ((0.85, 0.72, 0.55), (0.65, 0.45, 0.3), 42), "Saturn": ((0.9, 0.8, 0.55), (0.75, 0.65, 0.45), 43),
    "Neptun": ((0.35, 0.5, 0.9), (0.25, 0.35, 0.8), 44)}
def planet(cv, name, x, y, r, a=1.0):
    c1, c2, sd = PLANETS[name]
    if a <= 0.01: return
    cv.glow(x, y, r * 2.2, c2, 0.5 * a)
    cv.image(SS.planet_s(name, c1, c2, sd), x, y, r / 190, a=a)
    if name == "Saturn":
        c = cv.c; c.save(); c.translate(x, y); c.rotate(-0.35); c.scale(1, 0.28)
        cv.circle(0, 0, r * 1.9, stroke=(0.85, 0.78, 0.6), lw=r * 0.35, a=0.75 * a); c.restore()

def orbit_release(cv, cx, cy, R, t_now, t_rel, sp=0.55, slow=0.35, moon=False):
    """Earth orbiting (cx, cy); from t_rel on it flies along the tangent. Returns earth position."""
    cv.circle(cx, cy, R, stroke=WHITE, lw=3, a=0.25, dash=[14, 12])
    a0 = min(t_now, t_rel) * sp + 1.2
    if t_now < t_rel:
        px, py = cx + R * math.cos(a0), cy + R * math.sin(a0)
    else:
        dt = t_now - t_rel; v = R * sp * slow
        x0, y0 = cx + R * math.cos(a0), cy + R * math.sin(a0)
        px, py = x0 - math.sin(a0) * v * dt, y0 + math.cos(a0) * v * dt
        cv.line([(x0, y0), (px, py)], CYAN, 4, 0.7, dash=[14, 10])
    SS.earth(cv, px, py, 46)
    if moon:
        ma = t_now * 2.2
        cv.image(SS.moon_s(), px + 95 * math.cos(ma), py + 95 * math.sin(ma), 14 / (250 / 1.04))
    return px, py
