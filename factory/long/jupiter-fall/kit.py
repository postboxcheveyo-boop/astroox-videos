"""Bausteine (Kopie aus mond-weg/kit.py) + Jupiter-Textur für «Was wäre, wenn du in Jupiter fällst?»"""
import math, sys, json, os
import numpy as np, cv2, cairocffi as cairo
sys.path.insert(0, "/home/claude/fx/long")
from engine import (W, H, Canvas, to_surface, clamp, lerp, eo, eio, back, GOLD, ORANGE, CREAM, RED, CYAN, WHITE, DIM)
import art
from art import space_bg, gradient_bg, surf
HERE = os.path.dirname(os.path.abspath(__file__))
INK = (0.07, 0.05, 0.10); ICE = (0.75, 0.88, 1.0); GREEN = (0.35, 0.85, 0.5); SEA = (0.10, 0.33, 0.55); NIGHT = (0.02, 0.025, 0.05); MOONC = (0.92, 0.93, 0.88)
PY = 160      # Höhe der Titel-Pillen (unter dem Kapitel-Schild)

# ------------------------------------------------------------------ Kugeln
_tex = {}
def tex(name):
    if name not in _tex:
        if name == "erde": t = cv2.imread(f"{HERE}/../mond-weg/erde_2048.jpg")[..., ::-1]
        elif name == "jupiter": t = _jup_tex()
        elif name == "mond": t = _moon_tex()
        elif name == "mars":
            n = art.fbm(512, 1024, 4, 8, 6, 61)[..., None]; n2 = art.fbm(512, 1024, 3, 5, 5, 9)
            t = np.array([0.80, 0.42, 0.24]) * (0.65 + 0.6 * n); t = t * (1 - 0.45 * np.clip((n2 - 0.52) * 5, 0, 1))[..., None]
            la = np.abs(np.linspace(90, -90, 512))[:, None, None]; k = np.clip((la - 80 + 6 * n) / 3, 0, 1); t = (np.clip(t * (1 - k) + 0.95 * k, 0, 1) * 255).astype(np.uint8)
        elif name == "jung":
            n = art.fbm(512, 1024, 6, 12, 6, 23)[..., None]; k = np.clip((n - 0.5) * 7, 0, 1)
            t = (np.clip(np.array([0.22, 0.10, 0.08]) * (1 - k) + np.array([1.0, 0.48, 0.12]) * k, 0, 1) * 255).astype(np.uint8)
        _tex[name] = t
    return _tex[name]
def _jup_tex():
    h, w = 1024, 2048; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); la = 90 - yy / h * 180; lo = xx / w * 360 - 180
    n = art.fbm(h, w, 6, 24, 6, 41); n2 = art.fbm(h, w, 16, 48, 5, 7)
    lw = la + 3.0 * (n - .5) + 1.4 * np.sin(lo / 7 + la / 2) * (n2 - .35)
    pal = np.array([(0.62, 0.50, 0.42), (0.80, 0.66, 0.50), (0.94, 0.90, 0.80), (0.74, 0.52, 0.36), (0.93, 0.86, 0.72), (0.96, 0.93, 0.84), (0.70, 0.47, 0.32), (0.92, 0.85, 0.72), (0.78, 0.60, 0.44), (0.90, 0.85, 0.76), (0.66, 0.54, 0.46)], np.float32)
    edges = np.linspace(-80, 80, len(pal)).astype(np.float32); fi = np.interp(lw, edges, np.arange(len(pal), dtype=np.float32)); i0 = np.floor(fi).astype(int); fr = fi - i0; i1 = np.minimum(i0 + 1, len(pal) - 1)
    fr = np.clip((fr - .5) * 2.2 + .5, 0, 1); fr = (fr * fr * (3 - 2 * fr))[..., None]; col = pal[i0] * (1 - fr) + pal[i1] * fr
    col = col * (1 + (np.clip((n2 - .5) * .35, -.15, .15))[..., None])
    col = col * (1 - .25 * np.clip((np.abs(la) - 55) / 30, 0, 1))[..., None]
    r = np.sqrt(((lo - 30) / 13) ** 2 + ((la + 22) / 6.5) ** 2); th = np.arctan2(la + 22, (lo - 30) / 2); sw = .5 + .5 * np.sin(th * 2 + r * 9)
    k = np.clip((1.05 - r) * 6, 0, 1)[..., None]; red = np.array([0.80, 0.36, 0.22]) * (0.85 + .25 * sw[..., None]); col = col * (1 - k) + red * k
    ring = np.exp(-((r - 1.15) / .12) ** 2)[..., None]; col = col * (1 - .25 * ring) + np.array([1, .96, .9]) * .25 * ring
    return (np.clip(col, 0, 1) * 255).astype(np.uint8)
def _moon_tex():
    h, w = 1024, 2048; n = art.fbm(h, w, 8, 16, 7, 31); v = 0.70 + 0.28 * (n - 0.5)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); la = 90 - yy / h * 180; lo = xx / w * 360 - 180; wob = 16 * (art.fbm(h, w, 5, 10, 5, 5) - 0.5)
    for lo0, la0, a, b, d in ((-18, 33, 17, 14, .26), (18, 27, 11, 9, .28), (30, 8, 13, 9, .28), (51, -5, 10, 10, .24), (59, 17, 6, 6, .3), (-40, -18, 8, 8, .22), (-55, 8, 16, 26, .24), (-16, -21, 13, 8, .2), (35, -15, 6, 7, .2), (-23, 6, 10, 7, .18)):
        r = np.sqrt(((lo - lo0) / a) ** 2 + ((la - la0) / b) ** 2) + wob / 14; v -= d * np.clip((1.12 - r) * 3.5, 0, 1) * (0.8 + 0.4 * n)
    rng = np.random.default_rng(7)
    for k in range(420):
        lo0, la0 = rng.uniform(-180, 180), math.degrees(math.asin(rng.uniform(-.95, .95))); rad = 0.7 + 3.0 * rng.random() ** 5; cs = max(.2, math.cos(math.radians(la0)))
        x0, x1, y0, y1 = int((lo0 - 2 * rad / cs + 180) / 360 * w), int((lo0 + 2 * rad / cs + 180) / 360 * w) + 1, int((90 - la0 - 2 * rad) / 180 * h), int((90 - la0 + 2 * rad) / 180 * h) + 1
        x0, y0 = max(0, x0), max(0, y0); sl = np.s_[y0:y1, x0:x1]
        if v[sl].size == 0: continue
        dx, dy = (lo[sl] - lo0) * cs / rad, (la[sl] - la0) / rad; r = np.sqrt(dx * dx + dy * dy)
        v[sl] += 0.13 * np.exp(-((r - 1) / .16) ** 2) * (1 + .6 * (dy - dx)) - 0.09 * np.clip(1 - r, 0, 1)
    for lo0, la0, R in ((-11, -43, 62), (-20, 10, 20), (-38, 8, 14)):      # Strahlenkrater (Tycho, Kopernikus, Kepler)
        cs = math.cos(math.radians(la0)); dx, dy = (lo - lo0) * cs, la - la0; r = np.sqrt(dx * dx + dy * dy); th = np.arctan2(dy, dx)
        ray = np.clip(np.sin(th * 9 + 1) * np.sin(th * 5 + 2) * 1.6, 0, 1); v += 0.16 * ray * np.exp(-r / R * 2.2) + 0.22 * np.exp(-(r / 2.6) ** 2)
    v = np.clip(v, 0, 1); return (np.stack([v, v * .985, v * .94], -1) * 255).astype(np.uint8)

_grid = {}
def globe(cv, x, y, r, name="erde", lon=0.0, tilt=0.0, pitch=0.0, light=(-0.55, 0.35, 0.75), a=1.0, amb=0.06, atmo=None, dark=0.0):
    """Kugel mit Textur. tilt: Grad im Bild (+ = Nordpol nach rechts), pitch: Nordpol zum Zuschauer, light: (rechts, oben, nach vorn)"""
    if a <= 0.01 or r < 1: return
    if atmo is None: atmo = {"erde": (0.4, 0.65, 1.0), "mars": (1, 0.6, 0.4), "jung": (1, 0.4, 0.1), "jupiter": (1, 0.85, 0.6)}.get(name)
    if atmo: cv.glow(x, y, r * 1.22, atmo, 0.55 * a * (1 - dark), inner=0.8)
    q = 1.0 if r < 330 else 330 / r
    R = max(4, int(round(r * q))); S = 2 * R + 4
    if R not in _grid:
        yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); nx, ny = (xx - S / 2 + .5) / R, -(yy - S / 2 + .5) / R; d2 = nx * nx + ny * ny
        if len(_grid) > 60: _grid.clear()
        _grid[R] = (nx, ny, np.sqrt(np.clip(1 - d2, 0, 1)), np.clip((1 - np.sqrt(d2)) * R + .5, 0, 1))
    nx, ny, nz, al = _grid[R]; T = tex(name); th, tw = T.shape[:2]
    c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt)); bx, by = c * nx - s * ny, s * nx + c * ny
    cp, sp = math.cos(math.radians(pitch)), math.sin(math.radians(pitch)); by, bz = cp * by + sp * nz, cp * nz - sp * by
    la = cv2.phase(np.sqrt(np.clip(1 - by * by, 0, 1)), np.abs(by)) * np.sign(by); lo = cv2.phase(bz, bx)
    u = ((lo + math.radians(lon) + math.pi) / (2 * math.pi) % 1.0 * tw).astype(np.float32); v = ((0.5 - la / math.pi) * (th - 1)).astype(np.float32)
    col = cv2.remap(T, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(np.float32)
    Lv = np.array(light, float); Lv /= np.linalg.norm(Lv); lam = np.clip((nx * Lv[0] + ny * Lv[1] + nz * Lv[2]) * 1.15 + .04, 0, 1)
    sh = (amb + (1 - amb) * lam) * (1 - dark)
    out = np.empty((S, S, 4), np.uint8)
    for i in range(3): out[..., i] = np.clip(col[..., 2 - i] * sh * al, 0, 255)
    out[..., 3] = al * 255
    sf_ = cairo.ImageSurface.create_for_data(memoryview(out).cast("B"), cairo.FORMAT_ARGB32, S, S, S * 4); sf_._keep = out
    cv.image(sf_, x, y, r / R, a=a)
def moon(cv, x, y, r, a=1.0, phase=None, glow=0.5, rot=0.0):
    """phase: None = voll; 0..1 = Zyklus (0 neu, .25 zunehmend halb, .5 voll, .75 abnehmend halb)"""
    if a <= 0.01: return
    if glow: cv.glow(x, y, r * 2.6, (0.75, 0.82, 1), 0.35 * glow * a, inner=.2)
    if phase is None: L = (0.05, .1, 1)
    else: p = 2 * math.pi * phase; L = (math.sin(p), 0.0, -math.cos(p))
    globe(cv, x, y, r, "mond", 0, rot, 0, L, a, amb=0.05 if phase is not None else .25)
def axis(cv, x, y, r, tilt, col=GOLD, a=1.0, ext=1.35, front=True, label=None):
    """Achse durch die Kugel (aussen sichtbar), tilt wie bei globe"""
    s, c = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
    cv.line([(x + s * r * .99, y - c * r * .99), (x + s * r * ext, y - c * r * ext)], col, 7, a); cv.line([(x - s * r * .99, y + c * r * .99), (x - s * r * ext, y + c * r * ext)], col, 7, a)
    cv.circle(x + s * r * ext, y - c * r * ext, 10, fill=col, a=a)
    if label: cv.text(label, x + s * (r * ext + 46), y - c * (r * ext + 40), 30, "black", col, a)
def arc_deg(cv, x, y, r, a0, a1, col, lw=6, a=1.0):
    """Bogen von a0 nach a1 Grad, gemessen von senkrecht oben nach rechts"""
    if a <= .01: return
    n = max(2, int(abs(a1 - a0) / 3) + 2); cv.line([(x + r * math.sin(math.radians(lerp(a0, a1, i / (n - 1)))), y - r * math.cos(math.radians(lerp(a0, a1, i / (n - 1))))) for i in range(n)], col, lw, a)

# ------------------------------------------------------------------ Landschaften
def mix(a, b, k): return a if k <= 0.003 else b if k >= .997 else cv2.addWeighted(a, 1 - k, b, k, 0)
_gb = {}
def grad(top, bot):
    k = (top, bot)
    if k not in _gb: _gb[k] = gradient_bg(top, bot)
    return _gb[k].copy()
_sn = {}
def _starsky():
    """dichter Sternenhimmel mit Milchstrasse und hellem Horizont (einmal berechnet)"""
    rng = np.random.default_rng(11); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = (yy - 900 + xx * .62) / 1.18; n = art.fbm(H, W, 6, 10, 6, 17); n2 = art.fbm(H, W, 10, 18, 5, 29)
    band = np.exp(-(d / 190) ** 2) * (.35 + 1.1 * n) * (1 - .75 * np.clip((n2 - .5) * 5, 0, 1) * np.exp(-(d / 90) ** 2)); im = np.stack([.50 * band + .035, .42 * band + .022, .40 * band + .014], -1)
    h = np.clip((yy - 420) / 480, 0, 1)[..., None] ** 2; im += h * np.array([.16, .11, .06])
    for k in range(5200):
        x, y = rng.integers(2, W - 2), rng.integers(2, H - 2)
        if k % 2 and rng.random() > band[y, x] * 2.5: continue
        b = .25 + .75 * rng.random() ** 2.5; c = np.array([1, .95, .85]) if rng.random() < .6 else np.array([.75, .88, 1]); im[y, x] += c * b
        if b > .6: cv2.circle(im, (int(x), int(y)), 1 + int(b > .9), tuple(float(v) for v in c * b), -1, cv2.LINE_AA)
        if b > .95: im[y - 5:y + 6, x] += .25; im[y, x - 5:x + 6] += .25
    return cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2BGRA)
def starnight(t, dim=1.0):
    k = round(dim, 2)
    if "s" not in _sn: _sn["s"] = _starsky()
    if k not in _sn: _sn[k] = cv2.convertScaleAbs(_sn["s"], alpha=k); _sn[k][..., 3] = 255
    return _sn[k].copy()
def moonnight(): return grad((0.07, 0.11, 0.24), (0.22, 0.29, 0.46))
def day(): return grad((0.20, 0.47, 0.86), (0.70, 0.85, 0.97))
def poly(cv, pts, col, a=1.0):
    c = cv.c; c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); cv.src(col, a); c.fill()
def hills(cv, y0, amp, col, seed=0.0, a=1.0): poly(cv, [(0, H)] + [(x, y0 - amp * math.sin(x / 290 + seed) - amp * .45 * math.sin(x / 110 + 2 * seed)) for x in range(0, W + 41, 40)] + [(W, H)], col, a)
def water(cv, y, t, col=SEA, a=1.0, amp=6, x0=0, x1=W, bottom=H, foam=.6):
    pts = [(x, y + amp * math.sin(x / 70 + t * 1.4) + amp * .5 * math.sin(x / 31 - t * 1.1)) for x in range(int(x0), int(x1) + 21, 20)]
    poly(cv, [(x0, bottom)] + [(min(p[0], x1), p[1]) for p in pts] + [(x1, bottom)], col, a); cv.line([(min(p[0], x1), p[1]) for p in pts], (.85, .95, 1), 4, foam * a, cap=cairo.LINE_CAP_BUTT)
def tree(cv, x, y, s, col, a=1.0):
    cv.line([(x, y), (x, y - 150 * s)], col, 22 * s, a)
    for dx, dy, r in ((0, -230, 85), (-60, -180, 60), (62, -185, 62), (-25, -290, 55), (40, -270, 52)): cv.circle(x + dx * s, y + dy * s, r * s, fill=col, a=a)
def person(cv, x, y, s, col, a=1.0, walk=0.0):
    cv.circle(x, y - 150 * s, 19 * s, fill=col, a=a); cv.line([(x, y - 122 * s), (x, y - 65 * s)], col, 32 * s, a); w = 16 * math.sin(walk)
    for q in (-1, 1): cv.line([(x, y - 62 * s), (x + (6 + w) * q * s, y - 4 * s)], col, 14 * s, a); cv.line([(x, y - 118 * s), (x + (20 + w * .6) * q * s, y - 70 * s)], col, 10 * s, a)
def house(cv, x, y, w, h, floors=1, col=(.05, .06, .1), lit=1.0, roof=True, cols=2, a=1.0):
    cv.rrect(x, y - h, x + w, y, 2, fill=col, a=a)
    if roof: poly(cv, [(x - 8, y - h), (x + w / 2, y - h - w * .42), (x + w + 8, y - h)], tuple(c * .8 for c in col), a)
    fh = h / floors
    for f in range(floors):
        for q in range(cols):
            wx = x + w * (q + .5) / cols
            cv.rrect(wx - w * .09, y - h + fh * (f + .25), wx + w * .09, y - h + fh * (f + .72), 2, fill=(1, .82, .45), a=(.25 + .7 * lit) * a if (q * 3 + f * 5 + int(x)) % 4 else .2 * a)
def box(cv, x, y, top, val, col=GOLD, a=1.0, w=420, size=60):
    if a <= .01: return
    cv.rrect(x - w / 2, y - 70, x + w / 2, y + 70, 24, fill=(.03, .03, .08), a=.85 * a, stroke=(1, 1, 1, .3)); cv.text(top, x, y - 32, 28, "xb", DIM, a, track=2); cv.text(val, x, y + 22, size, "black", col, a)
def pill(cv, s, k, bg=GOLD, size=44, y=PY, x=W / 2): cv.pill(x, y, s, size, bg, INK, a=k)
def note(cv, s, a=.8, x=W / 2, y=826): cv.text(s, x, y, 24, "xb", DIM, a, track=2)
def check(cv, x, y, s, col=GREEN, a=1.0): cv.line([(x - .45 * s, y), (x - .1 * s, y + .35 * s), (x + .5 * s, y - .4 * s)], col, s * .2, a)
def cross(cv, x, y, s, col=RED, a=1.0): cv.line([(x - s * .4, y - s * .4), (x + s * .4, y + s * .4)], col, s * .18, a); cv.line([(x + s * .4, y - s * .4), (x - s * .4, y + s * .4)], col, s * .18, a)
def corona(cv, x, y, r, a=1.0, t=0.0):
    cv.glow(x, y, r * 3.2, (.95, .95, 1), .55 * a, inner=.25)
    for j in range(26):
        an = j / 26 * 2 * math.pi + .1 * math.sin(j * 5); L = r * (1.5 + .75 * abs(math.sin(j * 2.4)) + .05 * math.sin(t * 1.3 + j)); w = .09
        poly(cv, [(x + r * .98 * math.cos(an - w), y + r * .98 * math.sin(an - w)), (x + L * math.cos(an), y + L * math.sin(an)), (x + r * .98 * math.cos(an + w), y + r * .98 * math.sin(an + w))], (1, 1, 1), .20 * a)
    cv.circle(x, y, r * 1.02, stroke=(1, 1, 1), lw=r * .05, a=a); cv.circle(x, y, r, fill=(0, 0, .01), a=a)
SUN_R = 350 / 1.5
def sun(cv, x, y, r, a=1.0): cv.image(art.sun_s(), x, y, r / SUN_R, a=a)
