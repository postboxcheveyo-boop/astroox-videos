"""Scenes for long video 2: Die grössten Sterne, die wir kennen.
Core idea: one continuous 'size ladder' world (units: km), a camera with log-interpolated zoom."""
import math, sys
import numpy as np, cv2, cairocffi as cairo
sys.path.insert(0, "/home/claude/fx/long")
from engine import (W, H, Canvas, to_surface, clamp, lerp, eo, eio, back, GOLD, ORANGE, CREAM, RED, CYAN, WHITE, DIM, rgb)
import art
from art import space_bg, gradient_bg, sphere, tex_star, surf, astronaut

INK = (0.07, 0.05, 0.10)
RSUN = 695700.0
AU = 149.6e6
def C(img): return Canvas(img)

# ------------------------------------------------------------------ sprites
PAL = {
    "blue":   [(0.45, 0.6, 1.0), (0.7, 0.8, 1.0), (0.9, 0.95, 1.0), (1, 1, 1)],
    "white":  [(0.8, 0.85, 1.0), (0.92, 0.94, 1.0), (1, 1, 1), (1, 1, 1)],
    "yellow": [(0.95, 0.45, 0.05), (1.0, 0.7, 0.2), (1.0, 0.88, 0.5), (1.0, 0.97, 0.8)],
    "orange": [(0.75, 0.25, 0.03), (0.95, 0.5, 0.12), (1.0, 0.7, 0.35), (1.0, 0.85, 0.6)],
    "red":    [(0.45, 0.05, 0.02), (0.8, 0.2, 0.05), (1.0, 0.42, 0.12), (1.0, 0.65, 0.35)],
    "deep":   [(0.3, 0.02, 0.02), (0.6, 0.1, 0.03), (0.9, 0.28, 0.08), (1.0, 0.5, 0.2)],
    "ylw2":   [(0.85, 0.55, 0.1), (1.0, 0.8, 0.3), (1.0, 0.92, 0.6), (1, 1, 0.9)],
}
GLOWC = {"blue": (0.5, 0.7, 1.0), "white": (0.85, 0.9, 1.0), "yellow": (1.0, 0.7, 0.25), "orange": (1.0, 0.55, 0.2),
         "red": (1.0, 0.3, 0.1), "deep": (0.9, 0.2, 0.08), "ylw2": (1.0, 0.85, 0.4)}
G = 0.35   # glow fraction of the sprite radius
def star_s(kind):
    return surf(f"star_{kind}", lambda: sphere(1024, tex_star(PAL[kind]), GLOWC[kind], glow=G, lit=False, glow_amt=0.7, limb=0.55))
def tex_jup(lat, lon):
    b = np.sin(lat * 9) * 0.5 + 0.5
    n = art.fbm(512, 1024, 4, 8, 4, 77)[((0.5 - lat / np.pi) * 511).astype(int).clip(0, 511), ((lon / (2 * np.pi) + 0.5) * 1023).astype(int) % 1024]
    c1, c2 = np.array([0.85, 0.72, 0.55]), np.array([0.65, 0.45, 0.3])
    t = np.clip(b * 0.8 + n * 0.4 - 0.2, 0, 1)[..., None]
    return c1 * (1 - t) + c2 * t
def jupiter_s(): return surf("jupiter", lambda: sphere(700, tex_jup, (0.9, 0.8, 0.6), glow=0.05, glow_amt=0.4))
SPR_R = 512 / (1 + G)   # radius of the disk inside the star sprite

# ------------------------------------------------------------------ the ladder
# name, label, radius in km, sprite kind, sub-label
OBJ = [
    ("neutron", "Neutronenstern", 10.0, "blue", "≈ 20 km"),
    ("erde", "Erde", 6371.0, "earth", ""),
    ("wd", "Weisser Zwerg", 6000.0, "white", "≈ so gross wie die Erde"),
    ("jupiter", "Jupiter", 69911.0, "jupiter", ""),
    ("proxima", "Proxima Centauri", 0.154 * RSUN, "red", "Roter Zwerg"),
    ("sonne", "Sonne", RSUN, "yellow", "1,4 Mio. km"),
    ("sirius", "Sirius", 1.71 * RSUN, "white", "1,7 × Sonne"),
    ("pollux", "Pollux", 9.06 * RSUN, "orange", "9 × Sonne"),
    ("arktur", "Arktur", 25.4 * RSUN, "orange", "25 × Sonne"),
    ("aldebaran", "Aldebaran", 45.1 * RSUN, "orange", "45 × Sonne"),
    ("rigel", "Rigel", 78.9 * RSUN, "blue", "79 × Sonne"),
    ("antares", "Antares", 680 * RSUN, "red", "680 × Sonne"),
    ("beteigeuze", "Beteigeuze", 750 * RSUN, "red", "≈ 750 × Sonne"),
    ("uy", "UY Scuti", 909 * RSUN, "deep", "≈ 900 × Sonne"),
    ("vy", "VY Canis Majoris", 1420 * RSUN, "red", "≈ 1400 × Sonne"),
    ("st218", "Stephenson 2-18", 2150 * RSUN, "deep", "≈ 2150 × Sonne"),
]
IDX = {o[0]: i for i, o in enumerate(OBJ)}
# world positions: each object sits right of the previous one (centres on y = 0)
XPOS = []
x = 0.0
for i, o in enumerate(OBJ):
    r = o[2]
    if i: x += OBJ[i - 1][2] + r * 0.18 + r
    XPOS.append(x)

def draw_obj(cv, i, cx, cy, Rpx, a=1.0, sx=1.0, kind=None):
    if Rpx < 0.25 or a <= 0.01: return
    if cx + Rpx * 1.5 < -50 or cx - Rpx * 1.5 > W + 50: return
    kind = kind or OBJ[i][3]
    if Rpx < 2.0:   # sub-pixel: a soft dot so it never vanishes completely
        cv.glow(cx, cy, 6, GLOWC.get(kind, (1, 1, 1)), 0.7 * a); cv.circle(cx, cy, 1.2, fill=WHITE, a=a); return
    if kind == "earth": s = art.earth_s(); sc = Rpx / (350 / 1.08)
    elif kind == "jupiter": s = jupiter_s(); sc = Rpx / (350 / 1.05)
    else: s = star_s(kind); sc = Rpx / SPR_R
    cv.image(s, cx, cy, sc, a=a, sx=sc * sx if sx != 1.0 else None, sy=sc if sx != 1.0 else None)

class Cam:
    """camera keyed on objects: show object k with its radius = frac * H/2, centred at screen x = sxf * W"""
    @staticmethod
    def key(k, frac=0.62, sxf=0.6):
        i = IDX[k]; R = OBJ[i][2]
        scale = frac * (H / 2) / R            # px per km
        cx = XPOS[i] - (sxf - 0.5) * W / scale  # world x at screen centre
        return (math.log(scale), cx)
    @staticmethod
    def mix(a, b, u):
        ls = lerp(a[0], b[0], u); s0, s1, s = math.exp(a[0]), math.exp(b[0]), math.exp(ls)
        w = (1 / s - 1 / s0) / (1 / s1 - 1 / s0) if abs(1 / s1 - 1 / s0) > 1e-30 else u   # keeps the zoom feeling natural
        return (ls, lerp(a[1], b[1], clamp(w)))

def ladder(cv, cam, upto=None, labels=(), lab_a=1.0, only=None, yc=560):
    ls, cxw = cam; scale = math.exp(ls)
    n = len(OBJ) if upto is None else IDX[upto] + 1
    for i in range(n):
        if only is not None and OBJ[i][0] not in only: continue
        sx = W / 2 + (XPOS[i] - cxw) * scale; R = OBJ[i][2] * scale
        draw_obj(cv, i, sx, yc, R)
    for k, a in labels:
        i = IDX[k]; sx = W / 2 + (XPOS[i] - cxw) * scale; R = OBJ[i][2] * scale
        if a <= 0.01: continue
        ty = max(215, yc - R - 70)
        cv.text(OBJ[i][1].upper(), sx, ty, 50, "black", WHITE, a * lab_a, track=3)
        if OBJ[i][4]: cv.text(OBJ[i][4], sx, ty + 50, 34, "xb", GOLD, a * lab_a)

def keys_path(S, steps, t):
    """steps: list of (time, key); returns interpolated camera"""
    if t <= steps[0][0]: return steps[0][1]
    for (t0, k0), (t1, k1) in zip(steps, steps[1:]):
        if t < t1: return Cam.mix(k0, k1, eio((t - t0) / (t1 - t0)))
    return steps[-1][1]

def stars_bg(S, region=0, dim=0.55):
    return space_bg(S.t, region, drift=(3, 1), dim=dim)

def orbit(cv, cx, cy, r, col, label, a=1.0, ry=0.38):
    if a <= 0.01: return
    c = cv.c; c.save(); c.translate(cx, cy); c.scale(1, ry)
    cv.circle(0, 0, r, stroke=col, lw=4 / ry ** 0.5, a=a, dash=[14, 10]); c.restore()
    cv.text(label, cx + r * 0.72, cy - r * ry * 0.72 - 28, 34, "black", col, a)

def light_dot(cv, cx, cy, r, t, period, a=1.0, ry=1.0, col=(1, 1, 0.85)):
    ang = t / period * 2 * math.pi
    pts = [(cx + r * math.cos(ang - j * 0.02), cy + ry * r * math.sin(ang - j * 0.02)) for j in range(30)]
    cv.line(pts, col, 6, 0.7 * a); cv.glow(*pts[0], 30, col, 0.8 * a); cv.circle(*pts[0], 6, fill=WHITE, a=a)

# ====================================================================== intro
def sc_hook(S, tl):
    img = stars_bg(S, 0); cv = C(img)
    k_e = S.k(S.w(1, "Million") - 0.3, 0.6); shrink = eio((S.lt - S.l0(2) - 0.3) / 2.6)
    R = lerp(380, 30, shrink)
    cx = lerp(960, 520, shrink)
    cv.image(art.sun_s(), cx, 540, R / (350 / 1.5) * (1 + 0.01 * math.sin(S.t * 2)), a=eo(S.lt / 0.8))
    if k_e > 0 and shrink < 0.5:
        cv.image(art.earth_s(), cx + R + 120, 540, 0.035, a=k_e * (1 - shrink * 2))
        cv.text("ERDE", cx + R + 120, 590, 30, "xb", CYAN, k_e * (1 - shrink * 2))
        n = int(1_300_000 * eo((S.lt - S.w(1, "Million")) / 1.4))
        cv.pill(W / 2, 120, f"≈ {n:,} ERDEN".replace(",", "'"), 46, GOLD, INK, a=k_e * (1 - shrink * 2))
    if shrink > 0:
        # the limb of a giant red star appears on the right
        gx = lerp(3400, 2600, shrink)
        cv.image(star_s("deep"), gx, 540, 1900 / SPR_R, a=shrink)
        cv.text("STAUBKORN", cx, 540 + R + 50, 34, "black", CREAM, S.k(S.w(2, "Staubkorn") - 0.2, 0.4))
    cv.fade((0, 0, 0), 1 - eo(S.lt / 1.5))
    cv.done(); return img

def sc_teaser(S, tl):
    img = stars_bg(S, 1); cv = C(img)
    t1, t2, t3 = S.l0(1) - 0.2, S.l0(2) - 0.2, S.l0(3) - 0.2
    t4 = S.l0(4) - 0.2
    if S.lt < t1:   # overview: all stars from tiny to huge, quick sweep
        cam = keys_path(S, [(0.0, Cam.key("sonne", 0.25, 0.5)), (t1 + 0.3, Cam.key("st218", 0.55, 0.5))], S.lt)
        ladder(cv, cam)
    elif S.lt < t2:  # Beteigeuze dimming
        k = clamp((S.lt - t1) / (t2 - t1))
        cv.image(star_s("red"), W / 2, 540, 330 / SPR_R)
        cv.c.save(); cv.c.translate(W / 2, 540); cv.c.scale(1, 0.75)
        cv.glow(0, 170, 330, (0, 0, 0), 0.85 * eio(k * 1.6)); cv.c.restore()
        cv.text("BETEIGEUZE", W / 2, 140, 52, "black", WHITE, 1, track=4)
    elif S.lt < t3:  # WOH G64 transforms
        k = eio((S.lt - t2) / (t3 - t2 - 0.3))
        cv.image(star_s("red"), W / 2, 540, lerp(360, 220, k) / SPR_R, a=1 - k)
        cv.image(star_s("ylw2"), W / 2, 540, lerp(360, 220, k) / SPR_R, a=k)
        cv.text("WOH G64", W / 2, 140, 52, "black", WHITE, 1, track=4)
    elif S.lt < t4:  # heavy small vs. huge
        cv.image(star_s("deep"), 1500, 540, 600 / SPR_R)
        cv.image(star_s("blue"), 560, 540, 70 / SPR_R); cv.glow(560, 540, 260, (0.6, 0.8, 1), 0.6)
        cv.text("SCHWER", 560, 400, 40, "black", CYAN, 1); cv.text("GROSS", 1500, 140, 40, "black", ORANGE, 1)
    else:           # light running around the biggest one
        cv.image(star_s("deep"), W / 2, 540, 400 / SPR_R)
        light_dot(cv, W / 2, 540, 410, S.lt, 3.0, ry=1.0)
        cv.pill(W / 2, 120, "STUNDEN FÜR DAS LICHT", 44, GOLD, INK, a=S.k(t4 + 0.3, 0.4))
    cv.done(); return img

def sc_title(S, tl):
    img = stars_bg(S, 2, 0.7); cv = C(img)
    cv.image(star_s("deep"), W / 2, 1650, 1300 / SPR_R, a=0.9)
    cv.fade((0, 0, 0), 0.25)
    k1, k2, k3 = S.k(0.15, 0.7), S.k(0.45, 0.7), S.k(1.1, 0.6)
    cv.text("DIE GRÖSSTEN STERNE,", W / 2, 400 + 30 * (1 - k1), 92, "black", WHITE, k1, track=2)
    cv.text("DIE WIR KENNEN", W / 2, 510 + 30 * (1 - k2), 104, "black", GOLD, k2, track=3)
    cv.line([(W / 2 - 330 * k3, 600), (W / 2 + 330 * k3, 600)], CREAM, 3, 0.7 * k3)
    cv.text("astroox", W / 2, 660, 40, "xb", CREAM, k3 * 0.9, track=8)
    cv.fade((0, 0, 0), eio((S.lt - S.dur + 0.5) / 0.5))
    cv.done(); return img

def sc_card(S, tl):
    k = S.d["chapter"]
    img = space_bg(S.t, k % 4, drift=(30, 6), dim=0.75); cv = C(img)
    cv.fade((0, 0, 0), 0.35 + 0.65 * (1 - eo(S.lt / 0.5)))
    k1, k2, k3 = S.k(0.2, 0.6), S.k(0.4, 0.7), S.k(0.5, 1.0)
    sc = lerp(1.0, 1.04, S.lt / S.dur)
    cv.text(f"KAPITEL {k}", W / 2, 440, 38, "black", GOLD, k1, track=10, scale=sc)
    cv.text(S.d["title"], W / 2, 540, 96, "black", WHITE, k2, scale=sc * lerp(0.96, 1, k2))
    cv.line([(W / 2 - 280 * k3, 620), (W / 2 + 280 * k3, 620)], GOLD, 3, 0.8 * k3)
    cv.fade((0, 0, 0), eio((S.lt - S.dur + 0.45) / 0.45))
    cv.done(); return img

# ====================================================================== chapter 1
def sc_neutron(S, tl):
    img = stars_bg(S, 3); cv = C(img)
    k = S.k(S.l0(1) - 0.3, 0.8)
    cx, cy, R = W / 2, 540, 120
    spin = S.t * (1.0 + 6 * S.k(S.l0(3) - 0.2, 1.2))
    for sgn in (1, -1):   # pulsar beams
        a0 = spin + (0 if sgn > 0 else math.pi)
        c = cv.c; c.save(); c.translate(cx, cy); c.rotate(a0)
        g = cairo.LinearGradient(0, 0, 900, 0); g.add_color_stop_rgba(0, 0.6, 0.8, 1, 0.55 * k); g.add_color_stop_rgba(1, 0.6, 0.8, 1, 0)
        c.new_path(); c.move_to(0, 0); c.line_to(900, -70); c.line_to(900, 70); c.close_path(); c.set_source(g); c.fill(); c.restore()
    cv.glow(cx, cy, 300, (0.6, 0.8, 1), 0.5 * k)
    cv.image(star_s("blue"), cx, cy, R / SPR_R, a=k)
    kd = S.kio(S.w(1, "20") - 0.2, S.l0(3), 0.4)
    cv.arrow(cx, cy + R + 60, cx - R, cy + R + 60, GOLD, 5, 20, kd); cv.arrow(cx, cy + R + 60, cx + R, cy + R + 60, GOLD, 5, 20, kd)
    cv.text("≈ 20 km", cx, cy + R + 110, 46, "black", GOLD, kd)
    cv.pill(W / 2, 120, "SO GROSS WIE EINE STADT", 44, CYAN, INK, a=S.kio(S.w(1, "Stadt") - 0.3, S.l0(2), 0.3))
    cv.pill(W / 2, 120, "SCHWERER ALS DIE SONNE", 44, GOLD, INK, a=S.kio(S.w(2, "schwerer") if False else S.w(2, "wiegt") - 0.2, S.l0(3), 0.3))
    cv.pill(W / 2, 120, "HUNDERTE UMDREHUNGEN PRO SEKUNDE", 44, WHITE, INK, a=S.k(S.w(3, "hunderte") - 0.2, 0.3))
    cv.done(); return img

def sc_zwerge(S, tl):
    img = stars_bg(S, 0); cv = C(img)
    t_rd = S.l0(2) - 0.4
    cam = keys_path(S, [(0.0, Cam.key("wd", 0.35, 0.62)), (t_rd, Cam.key("wd", 0.35, 0.62)), (t_rd + 2.4, Cam.key("proxima", 0.45, 0.62))], S.lt)
    ladder(cv, cam, upto="proxima", labels=[("erde", S.kio(0.3, t_rd, 0.4)), ("wd", S.kio(0.3, t_rd, 0.4)), ("jupiter", S.k(t_rd + 1.6, 0.5)), ("proxima", S.k(S.w(3, "Proxima") - 0.2, 0.5))])
    cv.pill(W / 2, 110, "DIE HÄUFIGSTEN STERNE", 42, RED, WHITE, a=S.kio(S.w(2, "häufigsten") - 0.3, S.l0(3), 0.3))
    cv.done(); return img

def sc_sonne(S, tl):
    img = stars_bg(S, 1); cv = C(img)
    cam = keys_path(S, [(0.0, Cam.key("proxima", 0.45, 0.62)), (2.2, Cam.key("sonne", 0.62, 0.6))], S.lt)
    ladder(cv, cam, upto="sonne", labels=[("sonne", S.k(0.8, 0.5)), ("jupiter", 0.0), ("proxima", S.kio(0, 1.8, 0.4))])
    k8 = S.kio(S.w(2, "8") - 0.3, S.l0(3), 0.3)
    if k8 > 0:
        ph = (S.lt - S.w(2, "8")) / 2.5 % 1
        x0, x1 = 1600, 1880
        cv.line([(x0, 540), (lerp(x0, x1, ph), 540)], (1, 1, 0.7), 5, k8); cv.glow(lerp(x0, x1, ph), 540, 26, (1, 1, 0.7), k8)
        cv.pill(W / 2, 110, "LICHT: GUT 8 MINUTEN BIS ZUR ERDE", 42, GOLD, INK, a=k8)
    k99 = S.kio(S.w(3, "99") - 0.3, S.l0(4), 0.3)
    if k99 > 0:
        cv.pill(W / 2, 110, "99,8 % DER MASSE IM SONNENSYSTEM", 42, GOLD, INK, a=k99)
    cv.done(); return img

def ladder_scene(S, tl, seq, region=2, extra=None):
    """seq: list of (line_index, object key, frac, sxf) – the camera moves to each object when its line starts"""
    img = stars_bg(S, region); cv = C(img)
    steps = []; prev_t = 0.0
    for j, (li, k, frac, sxf) in enumerate(seq):
        t = 0.0 if j == 0 else S.l0(li) - 0.6
        steps.append((t, Cam.key(k, frac, sxf)))
        if j: steps.insert(-1, (t - 0.001 if False else t, steps[-2][1])) if False else None
    path = []
    for j, (t, key) in enumerate(steps):
        if j == 0: path.append((t, key))
        else: path.append((t, path[-1][1])); path.append((t + 2.4, key))
    cam = keys_path(S, path, S.lt)
    labs = []
    for j, (li, k, frac, sxf) in enumerate(seq):
        t_on = 0.0 if j == 0 else S.l0(li) - 0.6 + 1.6
        t_off = S.dur + 9 if j == len(seq) - 1 else S.l0(seq[j + 1][0]) - 0.4
        labs.append((k, S.kio(t_on, t_off, 0.4)))
    ladder(cv, cam, upto=seq[-1][1], labels=labs)
    if extra: extra(S, cv, cam)
    return img, cv

def sc_leiter1(S, tl):
    def ex(S, cv, cam):
        kp = S.kio(S.w(3, "Planet") - 0.3, S.l0(4) - 0.2, 0.3)
        if kp > 0:
            ls, cxw = cam; sc = math.exp(ls); i = IDX["pollux"]; px = W / 2 + (XPOS[i] - cxw) * sc; R = OBJ[i][2] * sc
            ang = S.t * 0.8; cv.c.save(); cv.c.translate(px, 560); cv.c.scale(1, 0.3); cv.circle(0, 0, R * 1.9, stroke=CYAN, lw=3, a=kp, dash=[8, 8]); cv.c.restore()
            cv.circle(px + R * 1.9 * math.cos(ang), 560 + R * 1.9 * 0.3 * math.sin(ang), 9, fill=CYAN, a=kp)
            cv.pill(W / 2, 110, "MIT EIGENEM PLANETEN", 42, CYAN, INK, a=kp)
        cv.pill(W / 2, 110, "HELLSTER STERN AM NACHTHIMMEL", 42, WHITE, INK, a=S.kio(S.w(0, "hellste") - 0.3, S.l0(2), 0.3))
        cv.pill(W / 2, 110, "SO WIRD AUCH UNSERE SONNE ENDEN", 42, GOLD, INK, a=S.k(S.w(5, "Sonne") - 0.3, 0.3))
    img, cv = ladder_scene(S, tl, [(0, "sonne", 0.25, 0.4), (0, "sirius", 0.3, 0.6), (2, "pollux", 0.45, 0.6), (4, "arktur", 0.5, 0.6)], 2, ex)
    cv.done(); return img

def sc_leiter2(S, tl):
    def ex(S, cv, cam):
        kb = S.kio(S.w(2, "zehntausende") - 0.3, S.l0(3) + 0.3, 0.4)
        if kb > 0:
            ls, cxw = cam; sc = math.exp(ls); i = IDX["rigel"]; px = W / 2 + (XPOS[i] - cxw) * sc
            cv.glow(px, 560, 900, (0.6, 0.75, 1.0), 0.5 * kb)
            cv.pill(W / 2, 110, "ZEHNTAUSENDE MALE HELLER", 42, CYAN, INK, a=kb)
        cv.pill(W / 2, 110, "DAS WAR ERST DER ANFANG", 44, GOLD, INK, a=S.k(S.w(3, "Anfang") - 0.3, 0.3))
    img, cv = ladder_scene(S, tl, [(0, "arktur", 0.3, 0.5), (0, "aldebaran", 0.5, 0.6), (1, "rigel", 0.55, 0.6)], 3, ex)
    cv.done(); return img

def sc_antares(S, tl):
    def ex(S, cv, cam):
        ls, cxw = cam; sc = math.exp(ls); i = IDX["sonne"]; px = W / 2 + (XPOS[i] - cxw) * sc
        k = S.kio(0.6, S.l0(1) + 0.4, 0.3)
        if k > 0:
            cv.circle(px, 560, 40, stroke=GOLD, lw=4, a=k); cv.text("SONNE", px, 500, 32, "black", GOLD, k)
        cv.pill(W / 2, 110, "KÜHLER = RÖTER", 44, RED, WHITE, a=S.k(S.w(2, "rot") - 0.3, 0.3))
    img, cv = ladder_scene(S, tl, [(0, "rigel", 0.4, 0.5), (1, "antares", 0.6, 0.6)], 0, ex)
    cv.done(); return img

def sc_beteigeuze(S, tl):
    def ex(S, cv, cam):
        ls, cxw = cam; sc = math.exp(ls); i = IDX["beteigeuze"]; px = W / 2 + (XPOS[i] - cxw) * sc
        k = S.k(S.w(2, "Umlaufbahn") - 0.4, 0.6)
        if k > 0:
            for r_au, col, lab in ((1.0, CYAN, "Erde"), (1.52, RED, "Mars")):
                orbit(cv, px, 560, r_au * AU * sc, col, lab, k)
        cv.pill(W / 2, 110, "MIT BLOSSEM AUGE SICHTBAR", 42, WHITE, INK, a=S.kio(S.w(1, "Auge") - 0.3, S.l0(2), 0.3))
    img, cv = ladder_scene(S, tl, [(0, "antares", 0.4, 0.45), (0, "beteigeuze", 0.6, 0.6)], 1, ex)
    cv.done(); return img

def sc_dimming(S, tl):
    img = stars_bg(S, 1); cv = C(img)
    k = eio((S.lt - S.l0(1)) / 3.0) * (1 - 0.0)
    cx, cy, R = 760, 540, 360
    cv.image(star_s("red"), cx, cy, R / SPR_R)
    if k > 0:
        cv.c.save(); cv.c.translate(cx, cy + R * 0.35); cv.c.scale(1.2, 0.7)
        cv.glow(0, 0, R * 1.1, (0.02, 0.0, 0.0), 0.9 * k); cv.c.restore()
    kd = S.k(S.l0(4) - 0.2, 0.8)
    if kd > 0:
        for p in np.random.default_rng(3).random((140, 4)):
            ang = math.pi * (0.15 + 0.7 * p[0]); d = R * (1.05 + 0.5 * p[1])
            cv.circle(cx + d * math.cos(ang), cy + d * math.sin(ang) * 0.9, 4 + 8 * p[2], fill=(0.35, 0.22, 0.15), a=0.5 * kd)
        cv.pill(cx, 120, "STAUBWOLKE", 44, CREAM, INK, a=kd)
    # brightness meter
    km = S.k(0.3, 0.5)
    lvl = 1 - 0.68 * eio((S.lt - S.l0(1)) / 2.5)
    cv.rrect(1420, 260, 1520, 820, 20, fill=(0.05, 0.05, 0.1), a=0.8 * km, stroke=(1, 1, 1, 0.3))
    cv.rrect(1430, 810 - 540 * lvl, 1510, 810, 14, fill=ORANGE, a=km)
    cv.text("HELLIGKEIT", 1470, 230, 30, "xb", CREAM, km)
    cv.text(f"{int(lvl * 100)} %", 1600, 810 - 540 * lvl, 44, "black", WHITE, km, anchor="l")
    cv.pill(cx, 120, "ENDE 2019", 44, GOLD, INK, a=S.kio(0.2, S.l0(1), 0.3))
    cv.pill(cx, 120, "AUCH OHNE TELESKOP SICHTBAR", 40, WHITE, INK, a=S.kio(S.l0(2) - 0.2, S.l0(3), 0.3))
    cv.pill(cx, 120, "EXPLODIERT SIE?", 44, RED, WHITE, a=S.kio(S.l0(3) - 0.2, S.l0(4) - 0.2, 0.3))
    cv.done(); return img

def sc_supernova(S, tl):
    t2 = S.l0(1) - 0.3
    if S.lt < t2:
        img = stars_bg(S, 0); cv = C(img)
        f = eio((S.lt - 0.6) / 1.6)
        cv.image(star_s("red"), W / 2, 540, 300 * (1 - f * 0.9) / SPR_R, a=1 - f)
        cv.glow(W / 2, 540, 200 + 1400 * f, (1, 0.95, 0.9), clamp(f * 4) * (1 - f) ** 1.5)
        cv.circle(W / 2, 540, 300 + 900 * f, stroke=(0.6, 0.8, 1), lw=20 * (1 - f) + 2, a=0.6 * f * (1 - f) * 3)
        kn = clamp((f - 0.5) * 2)
        if kn > 0:
            rr = 150 + 260 * f
            for j in range(48):
                ang = j / 48 * 2 * math.pi + 0.15 * math.sin(j * 2.1)
                cv.glow(W / 2 + rr * (1 + 0.08 * math.sin(j * 3.7)) * math.cos(ang), 540 + rr * (1 + 0.08 * math.sin(j * 3.7)) * math.sin(ang), 75, (1, 0.45, 0.25) if j % 2 else (0.5, 0.7, 1), 0.35 * kn)
            cv.glow(W / 2, 540, 40, (0.8, 0.9, 1), kn); cv.circle(W / 2, 540, 5, fill=WHITE, a=kn)
        cv.pill(W / 2, 120, "IN DEN NÄCHSTEN 100'000 JAHREN", 42, GOLD, INK, a=S.k(S.w(0, "100") - 0.3, 0.3))
    else:
        img = gradient_bg((0.25, 0.5, 0.85), (0.65, 0.8, 0.95)); cv = C(img)
        k = S.k(t2, 0.6)
        cv.image(art.sun_s(), 1550, 260, 0.35)
        cv.c.save(); cv.c.rectangle(0, 860, W, 220); cv.src((0.12, 0.22, 0.12)); cv.c.fill(); cv.c.restore()
        cv.glow(560, 330, 140, (1, 1, 1), 0.9 * k); cv.circle(560, 330, 12, fill=WHITE, a=k)
        cv.text("BETEIGEUZE", 560, 420, 40, "black", WHITE, k)
        cv.pill(W / 2, 120, "SOGAR AM TAG SICHTBAR", 44, GOLD, INK, a=k)
    cv.done(); return img

# ====================================================================== chapter 3: giants
def sc_uyscuti(S, tl):
    img = stars_bg(S, 2); cv = C(img)
    old = 1708 * RSUN; new = 909 * RSUN
    sh = eio((S.lt - S.w(2, "kleiner")) / 1.6)
    R_km = lerp(old, new, sh)
    scale = 0.62 * (H / 2) / old
    cv.image(star_s("deep"), 1150, 560, R_km * scale / SPR_R)
    cv.text("UY SCUTI", 1150, 120, 52, "black", WHITE, S.k(0.3, 0.5), track=3)
    cv.text("≈ 1700 × SONNE" if sh < 0.5 else "≈ 900 × SONNE", 1150, 175, 38, "xb", GOLD, S.k(0.6, 0.5))
    kg = S.kio(S.w(1, "Gaia") - 0.4, S.l1(2) + 0.6, 0.4)
    if kg > 0:   # Gaia satellite with a sun shield
        gx, gy = 330, 420
        c = cv.c; c.save(); c.translate(gx, gy)
        c.new_path(); c.arc(0, 40, 120, 0, math.pi); c.close_path(); cv.src((0.2, 0.35, 0.7), kg); c.fill()
        cv.rrect(-40, -40, 40, 40, 8, fill=(0.85, 0.75, 0.4), a=kg); cv.circle(0, -50, 16, fill=(0.8, 0.8, 0.85), a=kg)
        c.restore()
        cv.text("GAIA", gx, gy + 110, 40, "black", CYAN, kg)
        cv.line([(gx + 60, gy - 20), (1150 - 400, 560)], CYAN, 3, kg * 0.7, dash=[12, 10])
    cv.pill(W / 2, 1000 - 130, "NEUE MESSUNG, NEUE ANTWORT", 40, WHITE, INK, a=S.k(S.w(3, "Wissenschaft") - 0.4, 0.3))
    cv.done(); return img

def sc_vycma(S, tl):
    def ex(S, cv, cam):
        ls, cxw = cam; sc = math.exp(ls); i = IDX["vy"]; px = W / 2 + (XPOS[i] - cxw) * sc
        ko = S.kio(S.w(2, "Jupiter") - 0.6, S.l0(3) - 0.2, 0.5)
        for r_au, col, lab in ((1.52, RED, "Mars"), (5.2, ORANGE, "Jupiter")):
            orbit(cv, px, 560, r_au * AU * sc, col, lab, ko)
        kn = S.kio(S.w(3, "Nebel") - 0.6, S.l0(4) - 0.2, 0.6)
        if kn > 0:
            for p in np.random.default_rng(8).random((60, 5)):
                ang = p[0] * 2 * math.pi; d = OBJ[i][2] * sc * (1.2 + 0.9 * p[1])
                cv.glow(px + d * math.cos(ang), 560 + d * math.sin(ang), 120 + 160 * p[2], (0.9, 0.4, 0.3), 0.25 * kn)
        kl = S.k(S.w(4, "6") - 0.4, 0.5)
        if kl > 0:
            light_dot(cv, px, 560, OBJ[i][2] * sc * 1.03, S.lt, 6.0, kl)
            cv.rrect(80, 170, 560, 350, 24, fill=(0.03, 0.03, 0.08), a=0.85 * kl, stroke=(1, 1, 1, 0.3))
            cv.text("LICHT EINMAL HERUM", 320, 210, 28, "xb", DIM, kl, track=2)
            cv.text("VY CMa: 6 Stunden", 320, 260, 40, "black", GOLD, kl)
            cv.text("Sonne: 14,5 Sekunden", 320, 310, 34, "xb", CREAM, S.k(S.w(4, "fünfzehn") if False else S.w(4, "15") - 0.3, 0.4) * kl)
    img, cv = ladder_scene(S, tl, [(0, "beteigeuze", 0.35, 0.45), (0, "vy", 0.6, 0.6)], 3, ex)
    cv.done(); return img

def sc_woh(S, tl):
    img = stars_bg(S, 0); cv = C(img)
    k = eio((S.lt - S.w(2, "2014")) / 3.0)
    R = lerp(360, 230, k)
    cv.image(star_s("red"), 1100, 560, R / SPR_R, a=1 - k)
    cv.image(star_s("ylw2"), 1100, 560, R / SPR_R, a=k)
    cv.text("WOH G64", 1100, 120, 52, "black", WHITE, S.k(0.3, 0.5), track=3)
    cv.text("Grosse Magellansche Wolke", 1100, 175, 34, "xb", DIM, S.k(0.6, 0.5))
    cv.pill(380, 400, "FRÜHER: ROTER ÜBERRIESE", 32, RED, WHITE, a=S.kio(S.l0(1) - 0.2, S.l1(2) + 2, 0.3))
    cv.pill(380, 500, "SEIT 2014: GELBER HYPERRIESE", 32, GOLD, INK, a=S.k(S.w(2, "gelber") - 0.3, 0.3))
    cv.pill(380, 600, "BALD EINE SUPERNOVA?", 32, WHITE, INK, a=S.k(S.w(3, "explodiert") - 0.3, 0.3))
    cv.done(); return img

def sc_stephenson(S, tl):
    t_pix = S.l0(7) - 0.3
    def ex(S, cv, cam):
        ls, cxw = cam; sc = math.exp(ls); i = IDX["st218"]; px = W / 2 + (XPOS[i] - cxw) * sc; R = OBJ[i][2] * sc
        ko = S.kio(S.w(3, "Saturn") - 0.6, S.l0(4) - 0.2, 0.5)
        for r_au, col, lab in ((5.2, ORANGE, "Jupiter"), (9.5, CREAM, "Saturn")):
            orbit(cv, px, 560, r_au * AU * sc, col, lab, ko)
        k10 = S.kio(S.w(4, "10") - 0.3, S.l0(5) - 0.2, 0.3)
        if k10 > 0:
            n = int(10_000_000_000 * eo((S.lt - S.w(4, "10")) / 1.6))
            cv.pill(W / 2, 110, f"{n:,} SONNEN".replace(",", "'"), 46, GOLD, INK, a=k10)
        kl = S.kio(S.w(5, "9") - 0.4, t_pix, 0.4)
        if kl > 0:
            light_dot(cv, px, 560, R * 1.02, S.lt, 9.0, kl)
            cv.pill(W / 2, 110, "LICHT: ≈ 9 STUNDEN · FLUGZEUG: ÜBER 1000 JAHRE", 36, CYAN, INK, a=kl)
    if S.lt < t_pix:
        seq = [(0, "vy", 0.4, 0.4), (1, "st218", 0.62, 0.55)]
        img, cv = ladder_scene(S, tl, seq, 2, ex)
    else:   # the sun is not even a pixel
        img = stars_bg(S, 2); cv = C(img)
        k = S.k(t_pix, 0.6)
        RB = 1000.0
        cv.image(star_s("deep"), 1500, 1250, RB / SPR_R)
        scale = RB / OBJ[IDX["st218"]][2]
        rs = RSUN * scale
        sx, sy = 520, 380
        cv.circle(sx, sy, 0.5, fill=(1, 0.95, 0.7), a=k)
        cv.circle(sx, sy, 60, stroke=WHITE, lw=4, a=k)
        cv.line([(sx + 42, sy + 42), (sx + 120, sy + 120)], WHITE, 10, k)
        cv.text("HIER IST DIE SONNE", sx, sy - 100, 40, "black", WHITE, k)
        cv.text(f"NUR {rs * 2:.1f} PIXEL BREIT".replace(".", ","), sx, sy + 170, 46, "black", GOLD, S.k(t_pix + 0.8, 0.4))
    cv.done(); return img

# ====================================================================== chapter 4: limits
def sc_grenze(S, tl):
    img = stars_bg(S, 3, 0.45); cv = C(img)
    names = [("Beteigeuze", 750), ("UY Scuti", 909), ("VY CMa", 1420), ("Stephenson 2-18", 2150)]
    k = S.k(0.2, 0.8)
    x0, y0, hmax = 420, 760, 520
    for j, (n, r) in enumerate(names):
        kk = eo((S.lt - 0.3 - j * 0.25) / 0.7)
        h = hmax * r / 2200 * kk
        col = RED if r < 1500 else ORANGE
        cv.rrect(x0 + j * 330, y0 - h, x0 + j * 330 + 200, y0, 14, fill=col, a=k)
        cv.text(n, x0 + j * 330 + 100, y0 + 40, 30, "xb", CREAM, k)
        cv.text(f"{r}", x0 + j * 330 + 100, y0 - h - 30, 36, "black", WHITE, kk)
    kl = S.k(S.w(1, "1500") - 0.3, 0.5)
    ly = y0 - hmax * 1500 / 2200
    cv.line([(330, ly), (1560, ly)], GOLD, 5, kl, dash=[18, 12]); cv.text("GRENZE? ≈ 1500", 1580, ly, 36, "black", GOLD, kl, anchor="l")
    kq = S.k(S.w(3, "darüber") if False else S.l0(3) - 0.2, 0.4)
    cv.text("?", x0 + 3 * 330 + 100, y0 - hmax * 2150 / 2200 - 100, 120, "black", GOLD, kq)
    kb = S.kio(S.w(2, "instabil") - 0.4, S.l0(3) - 0.2, 0.3)
    if kb > 0:   # outer layers blowing away from the tallest bar
        for p in np.random.default_rng(4).random((50, 3)):
            ph = (p[0] + S.lt * 0.6) % 1; xx = x0 + 3 * 330 + 100 + (p[1] - 0.5) * 220 + ph * 260; yy = y0 - hmax * 2150 / 2200 - ph * 180
            cv.circle(xx, yy, 4 + 6 * p[2], fill=ORANGE, a=kb * (1 - ph))
    cv.pill(W / 2, 110, "SEHR UNSICHER", 44, WHITE, INK, a=S.k(S.l0(4) - 0.3, 0.3))
    cv.done(); return img

def sc_duenn(S, tl):
    img = stars_bg(S, 1, 0.45); cv = C(img)
    k = S.k(S.l0(1) - 0.4, 0.6)
    for j, (lab, n, col) in enumerate((("LUFT", 900, CYAN), ("ROTER ÜBERRIESE", 6, ORANGE))):
        x0 = 260 + j * 760; y0 = 280
        cv.rrect(x0, y0, x0 + 620, y0 + 520, 24, fill=(0.03, 0.03, 0.08), a=0.85 * k, stroke=(1, 1, 1, 0.3))
        rng = np.random.default_rng(10 + j)
        for p in rng.random((n, 3)):
            px = x0 + 20 + p[0] * 580 + 6 * math.sin(S.t * 3 + p[2] * 9); py = y0 + 20 + p[1] * 480 + 6 * math.cos(S.t * 3 + p[2] * 7)
            cv.circle(px, py, 6, fill=col, a=k)
        cv.text(lab, x0 + 310, y0 + 570, 38, "black", col, k)
    cv.pill(W / 2, 110, "100'000-MAL DÜNNER ALS LUFT", 44, GOLD, INK, a=S.k(S.w(1, "100") - 0.3, 0.3))
    cv.done(); return img

def sc_r136(S, tl):
    img = stars_bg(S, 2); cv = C(img)
    k = S.k(0.2, 0.6)
    cv.image(star_s("deep"), 1450 + 300, 560, 900 / SPR_R, a=k)
    rx, ry_ = 520, 560
    kb = S.k(S.w(1, "R136a1") - 0.3, 0.6)
    cv.glow(rx, ry_, 380 * (1 + 0.6 * S.k(S.w(4, "5") - 0.3, 0.6)), (0.6, 0.8, 1.0), 0.7 * kb)
    cv.image(star_s("blue"), rx, ry_, 900 * 40 / 2150 / SPR_R * 2.2, a=kb)
    cv.text("R136a1", rx, 330, 52, "black", WHITE, kb, track=2)
    cv.text("STEPHENSON 2-18", 1500, 120, 40, "black", ORANGE, k)
    km = S.k(S.w(2, "200") - 0.3, 0.6)
    if km > 0:
        cv.text("MASSE", rx - 200, 760, 30, "xb", DIM, km, anchor="l")
        cv.rrect(rx - 200, 790, rx - 200 + 600 * km, 830, 12, fill=CYAN, a=km); cv.text("≈ 200 × Sonne", rx - 200, 870, 36, "black", CYAN, km, anchor="l")
        cv.text("GRÖSSE: ≈ 40 × SONNE", rx - 200, 930, 32, "xb", CREAM, S.k(S.w(2, "40") - 0.3, 0.4), anchor="l")
    cv.pill(rx, 120, "8 × HEISSER ALS DIE SONNE", 40, WHITE, INK, a=S.kio(S.l0(3) - 0.2, S.l0(4) - 0.2, 0.3))
    cv.pill(rx, 120, "5 MILLIONEN × HELLER", 44, GOLD, INK, a=S.k(S.w(4, "5") - 0.3, 0.3))
    cv.done(); return img

# ====================================================================== chapter 5: death
def sc_tod(S, tl):
    img = stars_bg(S, 0, 0.5); cv = C(img)
    k1 = S.k(S.w(1, "10") - 0.4, 1.2); k2 = S.k(S.l0(2) - 0.2, 0.8)
    cv.image(art.sun_s(), 330, 400, 0.22, a=S.k(0.3, 0.5)); cv.image(star_s("red"), 330, 700, 120 / SPR_R, a=S.k(0.5, 0.5))
    cv.rrect(500, 380, 500 + 1250 * k1, 420, 12, fill=GOLD, a=S.k(0.3, 0.5)); cv.text("SONNE: ≈ 10 MILLIARDEN JAHRE", 500, 340, 34, "black", GOLD, k1, anchor="l")
    cv.rrect(500, 680, 500 + max(6, 1250 * 0.002 * k2) , 720, 6, fill=RED, a=k2); cv.text("RIESEN: WENIGE MILLIONEN JAHRE", 500, 640, 34, "black", RED, k2, anchor="l")
    cv.pill(W / 2, 110, "GRÖSSER = KÜRZERES LEBEN", 42, WHITE, INK, a=S.kio(0.2, S.l0(1), 0.3))
    cv.done(); return img

def sc_explosion(S, tl):
    t_bh = S.w(1, "Neutronenstern") - 0.3; t_dust = S.l0(2) - 0.3
    if S.lt < t_bh:
        img = stars_bg(S, 2); cv = C(img)
        f = eio((S.lt - 0.3) / 2.0)
        cv.image(star_s("red"), W / 2, 540, 330 * (1 - 0.95 * f) / SPR_R, a=1 - f)
        cv.glow(W / 2, 540, 250 + 1600 * f, (1, 0.95, 0.9), clamp(f * 4) * (1 - f) ** 1.5)
        cv.circle(W / 2, 540, 120 + 900 * f, stroke=(0.6, 0.8, 1), lw=24 * (1 - f) + 2, a=clamp(f * 3) * (1 - f))
        kn = clamp((f - 0.5) * 2)
        if kn > 0:
            rr = 150 + 300 * f
            for j in range(48):
                ang = j / 48 * 2 * math.pi + 0.15 * math.sin(j * 1.7)
                cv.glow(W / 2 + rr * (1 + 0.08 * math.sin(j * 2.9)) * math.cos(ang), 540 + rr * (1 + 0.08 * math.sin(j * 2.9)) * math.sin(ang), 80, (1, 0.45, 0.25) if j % 2 else (0.5, 0.7, 1), 0.35 * kn)
            cv.glow(W / 2, 540, 40, (0.8, 0.9, 1), kn); cv.circle(W / 2, 540, 5, fill=WHITE, a=kn)
        cv.pill(W / 2, 120, "SUPERNOVA", 50, GOLD, INK, a=S.k(S.w(0, "Supernova") - 0.3, 0.3))
    elif S.lt < t_dust:
        img = art.bh_bg("far", S.t, zoom=1.2, exposure=1.0); cv = C(img)
        cv.pill(W / 2, 120, "NEUTRONENSTERN ODER SCHWARZES LOCH", 42, WHITE, INK, a=S.k(t_bh, 0.4))
    else:
        img = stars_bg(S, 3); cv = C(img)
        k = S.k(t_dust, 0.6)
        for j, (el, nm) in enumerate((("Ca", "Kalzium"), ("Fe", "Eisen"), ("O", "Sauerstoff"), ("C", "Kohlenstoff"))):
            kk = eo((S.lt - t_dust - 0.2 - j * 0.35) / 0.5)
            x = 420 + j * 360; y = 520 + 20 * math.sin(S.t + j)
            cv.rrect(x - 120, y - 140, x + 120, y + 140, 24, fill=(0.95, 0.92, 0.85), a=kk)
            cv.text(el, x, y - 20, 120, "black", INK, kk, shadow=0); cv.text(nm, x, y + 90, 30, "xb", INK, kk, shadow=0)
        cv.pill(W / 2, 120, "DU BIST AUS STERNENSTAUB", 46, GOLD, INK, a=S.k(S.w(3, "Sternenstaub") - 0.3, 0.3))
    cv.done(); return img


# ====================================================================== how we measure
def sc_messen(S, tl):
    img = stars_bg(S, 1, 0.5); cv = C(img)
    t1, t2, t3, t4, t5 = (S.l0(i) - 0.2 for i in (1, 2, 3, 4, 5))
    if S.lt < t2:   # telescope view: the star is only a point
        k = S.k(0.2, 0.6)
        cv.circle(W / 2, 540, 400, stroke=(0.8, 0.85, 0.9), lw=10, a=k)
        c = cv.c; c.save(); c.new_path(); c.arc(W / 2, 540, 395, 0, 2 * math.pi); c.clip()
        cv.glow(W / 2, 540, 60, (1, 0.6, 0.35), k); cv.circle(W / 2, 540, 4, fill=WHITE, a=k)
        for p in np.random.default_rng(5).random((40, 3)):
            cv.circle(W / 2 - 390 + p[0] * 780, 150 + p[1] * 780, 1.5 + p[2] * 1.5, fill=WHITE, a=0.6 * k)
        c.restore()
        cv.line([(W / 2 - 420, 540), (W / 2 - 330, 540)], (0.8, 0.85, 0.9), 3, 0.6 * k); cv.line([(W / 2 + 330, 540), (W / 2 + 420, 540)], (0.8, 0.85, 0.9), 3, 0.6 * k)
        cv.pill(W / 2, 1000, "NUR EIN LICHTPUNKT", 44, WHITE, INK, a=S.k(t1, 0.4))
    else:
        cx, cy = 560, 520
        kt = eio((S.lt - t3) / 1.5)
        kind_r = 1 - kt
        cv.image(star_s("red"), cx, cy, lerp(120, 300, eio((S.lt - t3 - 1.0) / 2.0)) / SPR_R)
        # brightness meter
        kb = S.k(t2, 0.5); lvl = eo((S.lt - t2 - 0.3) / 1.2)
        x0 = 1150
        cv.text("HELLIGKEIT", x0 + 50, 230, 30, "xb", CREAM, kb)
        cv.rrect(x0, 260, x0 + 100, 820, 20, fill=(0.05, 0.05, 0.1), a=0.8 * kb, stroke=(1, 1, 1, 0.3))
        cv.rrect(x0 + 10, 810 - 540 * 0.95 * lvl, x0 + 90, 810, 14, fill=GOLD, a=kb)
        # temperature (colour) bar
        kc = S.k(t2 + 1.2, 0.5)
        x1 = 1450
        cv.text("FARBE", x1 + 50, 230, 30, "xb", CREAM, kc)
        steps = 40
        for j in range(steps):
            u = j / (steps - 1)
            col = (lerp(1.0, 0.6, u), lerp(0.3, 0.8, u) if u < 0.5 else lerp(0.55, 0.85, u), lerp(0.1, 1.0, u))
            cv.rrect(x1, 810 - (j + 1) * 14, x1 + 100, 810 - j * 14 + 1, 0, fill=col, a=kc)
        cv.text("kühl", x1 + 120, 790, 28, "xb", RED, kc, anchor="l"); cv.text("heiss", x1 + 120, 280, 28, "xb", CYAN, kc, anchor="l")
        mk = S.k(t3, 0.5)
        cv.arrow(x1 - 60, 780, x1 - 10, 780, WHITE, 5, 16, mk)
        kr = S.kio(S.w(3, "riesig") - 0.3, t4, 0.3)
        cv.pill(W / 2, 110, "HELL + KÜHL = RIESIG", 46, GOLD, INK, a=kr)
        if S.lt > t4:   # distance uncertain → size wobbles
            kd = S.k(t4, 0.5)
            cv.line([(160, 950), (1760, 950)], CREAM, 4, kd)
            span = 260 * (0.5 + 0.5 * math.sin(S.t * 2.2))
            cv.rrect(1300 - span, 930, 1300 + span, 970, 20, fill=ORANGE, a=0.5 * kd)
            cv.text("ENTFERNUNG ?", 1300, 900, 34, "black", ORANGE, kd)
            cv.circle(160, 950, 12, fill=CYAN, a=kd); cv.text("ERDE", 160, 900, 30, "xb", CYAN, kd)
            cv.pill(W / 2, 110, "UNSICHERE ENTFERNUNG = UNSICHERE GRÖSSE", 38, WHITE, INK, a=S.k(t5, 0.4))
    cv.done(); return img

def sc_sonnende(S, tl):
    img = stars_bg(S, 0, 0.45); cv = C(img)
    t1, t2 = S.l0(1) - 0.2, S.l0(2) - 0.2
    cx, cy = W / 2, 560
    au = 330
    ko = S.k(0.2, 0.6)
    grow = eio((S.lt - S.w(0, "bläht") + 0.2) / 3.0)
    shrink = eio((S.lt - S.w(2, "Weißer") if False else S.lt - S.w(2, "Zwerg") + 0.6) / 1.8) if S.lt > t2 else 0.0
    R = lerp(18, 0.95 * au, grow)
    if shrink > 0:
        cv.image(star_s("red"), cx, cy, R * (1 - shrink) / SPR_R, a=1 - shrink)
        cv.image(star_s("white"), cx, cy, 9 / SPR_R, a=shrink); cv.glow(cx, cy, 80, (0.85, 0.9, 1), shrink * 0.8)
        cv.text("WEISSER ZWERG", cx, cy + 80, 40, "black", WHITE, shrink)
    else:
        kind = "yellow" if grow < 0.25 else "orange" if grow < 0.55 else "red"
        cv.image(star_s(kind), cx, cy, R / SPR_R)
    for r_au, col, lab in ((0.39, DIM, "Merkur"), (0.72, ORANGE, "Venus"), (1.0, CYAN, "Erde")):
        orbit(cv, cx, cy, r_au * au, col, "", ko * 0.75, ry=0.35)
        cv.text(lab, cx, cy + 0.35 * r_au * au + 24, 28, "black", col, ko * clamp(1 - grow * 2))
    # planets swallowed when inside the radius
    for r_au, col, sp in ((0.39, DIM, 2.0), (0.72, ORANGE, 1.3), (1.0, CYAN, 1.0)):
        ang = S.t * sp * 0.5 + r_au * 5
        px, py = cx + r_au * au * math.cos(ang), cy + 0.35 * r_au * au * math.sin(ang)
        inside = r_au * au < R * 0.98 and shrink == 0
        if not inside and not (shrink > 0 and r_au < 0.8): cv.circle(px, py, 10, fill=col, a=ko)
    cv.pill(W / 2, 110, "IN ≈ 5 MILLIARDEN JAHREN", 44, GOLD, INK, a=S.kio(S.w(0, "fünf") - 0.3, t1, 0.3))
    cv.pill(W / 2, 110, "MERKUR UND VENUS: VERSCHLUCKT", 42, RED, WHITE, a=S.kio(t1 + 0.3, t2, 0.3))
    cv.pill(W / 2, 110, "KEINE SUPERNOVA", 44, WHITE, INK, a=S.k(t2 + 0.2, 0.3))
    cv.done(); return img

# ====================================================================== wrap-up
def sc_fazit(S, tl):
    img = stars_bg(S, 2); cv = C(img)
    cam = keys_path(S, [(0.0, Cam.key("sonne", 0.3, 0.35)), (S.l1(0) + 0.5, Cam.key("st218", 0.55, 0.55))], S.lt)
    labs = [("sonne", S.kio(S.l0(1) - 0.2, S.dur + 5, 0.4)), ("st218", S.kio(S.l1(0) - 0.5, S.dur + 5, 0.4))]
    ladder(cv, cam, labels=labs)
    ls, cxw = cam; sc = math.exp(ls); i = IDX["sonne"]; px = W / 2 + (XPOS[i] - cxw) * sc
    kc = S.k(S.l0(1) - 0.2, 0.5)
    cv.circle(px, 560, 30, stroke=GOLD, lw=4, a=kc)
    k = S.k(S.w(2, "Kommentare") - 0.4, 0.5)
    if k > 0:
        c = cv.c; c.save(); c.translate(W / 2, 135); c.scale(back(k), back(k))
        cv.rrect(-520, -50, 520, 50, 50, fill=WHITE, a=k); c.new_path(); c.move_to(-420, 40); c.line_to(-450, 90); c.line_to(-370, 45); cv.src(WHITE, k); c.fill()
        cv.text("WELCHER STERN HAT DICH ÜBERRASCHT?", 0, 0, 40, "black", INK, k, shadow=0); c.restore()
    cv.done(); return img

def sc_ende(S, tl):
    img = stars_bg(S, 0, 0.5); cv = C(img)
    cv.image(star_s("deep"), W / 2, 1900, 1400 / SPR_R, a=0.8)
    k = S.k(0.2, 0.8)
    cv.text("astroox", W / 2, 140, 64, "black", WHITE, k, track=10)
    cv.text("JEDEN TAG EIN WELTALL-FAKT", W / 2, 205, 30, "xb", GOLD, k, track=6)
    cv.fade((0, 0, 0), eio((S.lt - S.dur + 1.2) / 1.2))
    cv.done(); return img

def sc_default(S, tl):
    img = stars_bg(S, 0); cv = C(img); cv.text(S.d["scene"], W / 2, H / 2, 60); cv.done(); return img

SCENES = {"hook": sc_hook, "teaser": sc_teaser, "__title": sc_title, "__card": sc_card, "neutron": sc_neutron, "zwerge": sc_zwerge,
          "sonne": sc_sonne, "leiter1": sc_leiter1, "leiter2": sc_leiter2, "antares": sc_antares, "beteigeuze": sc_beteigeuze,
          "dimming": sc_dimming, "supernova": sc_supernova, "uyscuti": sc_uyscuti, "vycma": sc_vycma, "woh": sc_woh,
          "stephenson": sc_stephenson, "grenze": sc_grenze, "duenn": sc_duenn, "r136": sc_r136, "tod": sc_tod,
          "explosion": sc_explosion, "messen": sc_messen, "sonnende": sc_sonnende, "fazit": sc_fazit, "ende": sc_ende, "__default": sc_default}

def overlay(cv, tl, t):
    seg = max((s for s in tl["segs"] if s["start"] <= t), key=lambda s: s["start"], default=None)
    if seg and seg["scene"] in ("__title", "__card", "ende"): return
    cv.text("astroox", W - 60, H - 46, 26, "black", WHITE, 0.35, anchor="r", shadow=0.4, track=3)
