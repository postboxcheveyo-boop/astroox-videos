"""Szenen: Was wäre, wenn du in Jupiter fällst?"""
import math, sys, os
import numpy as np, cv2, cairocffi as cairo
sys.path.insert(0, "/home/claude/fx/long"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from art import clock

SAND = (0.93, 0.80, 0.60); BROWN = (0.55, 0.36, 0.22); LAVA = (1.0, 0.45, 0.12); METAL = (0.78, 0.82, 0.90); STINK = (0.55, 0.80, 0.25)
def sp(S, region=0, dim=.6): return space_bg(S.t, region, drift=(3, 1), dim=dim)
def jup(cv, x, y, r, lon=0.0, a=1.0, light=(-0.45, 0.25, 0.85)): globe(cv, x, y, r, "jupiter", lon, 3, 0, light, a, amb=.12)

# ------------------------------------------------------------------ Hintergründe der Tiefe
_dp = {}
def deep(S, k):
    """Hintergrund in der Tiefe k (0 = Wolkenobergrenze, 1 = Kern), mit treibenden Teilchen"""
    stops = [(0, (.78, .66, .52), (.55, .40, .28)), (.2, (.30, .22, .18), (.16, .10, .08)), (.45, (.30, .10, .05), (.55, .20, .06)),
             (.7, (.35, .30, .36), (.75, .55, .40)), (1.0, (.95, .55, .20), (1.0, .85, .55))]
    for j in range(len(stops) - 1):
        if stops[j][0] <= k <= stops[j + 1][0]: break
    u = (k - stops[j][0]) / (stops[j + 1][0] - stops[j][0]); top = tuple(lerp(a, b, u) for a, b in zip(stops[j][1], stops[j + 1][1])); bot = tuple(lerp(a, b, u) for a, b in zip(stops[j][2], stops[j + 1][2]))
    key = (tuple(round(v, 2) for v in top), tuple(round(v, 2) for v in bot))
    if key not in _dp:
        if len(_dp) > 40: _dp.clear()
        _dp[key] = gradient_bg(*key)
    img = _dp[key].copy(); cv = Canvas(img); n = int(40 + 120 * k)
    for j in range(n):
        x = (j * 397 + 31 * math.sin(j)) % W; y = (j * 211 - S.t * (40 + 30 * (j % 3))) % H; cv.circle(x, y, 2 + (j % 3), fill=(1, .9, .7), a=.10 + .12 * k)
    return img, cv

# ------------------------------------------------------------------ Figuren
def capsule(cv, x, y, s=1.0, rot=0.0, heat=0.0, chute=0.0, a=1.0, crush=0.0):
    if a <= .01: return
    c = cv.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * (1 + .25 * crush), s * (1 - .45 * crush))
    if chute > .01:
        for q in (-1, 1): cv.line([(q * 40, -40), (q * 150 * chute, -260 * chute)], CREAM, 3, a)
        c.save(); c.translate(0, -270 * chute); c.scale(chute, chute); poly(cv, [(-170, 20)] + [(170 * math.cos(math.pi * (1 - i / 16)), -95 * math.sin(math.pi * i / 16) + 20) for i in range(17)] + [(170, 20)], ORANGE, a)
        for q in (-85, 0, 85): cv.line([(q, 20), (q * .6, -70)], (1, 1, 1), 3, .4 * a)
        c.restore()
    if heat > .01:
        cv.glow(0, 70, 190 * (.6 + .4 * heat), (1, .6, .25), .9 * heat * a)
        for j in range(7): poly(cv, [(-80 + j * 4, 60), (-30 + j * 10 + 12 * math.sin(j * 3), 260 + 40 * math.sin(j)), (80 - j * 4, 60)], (1, .75 - .05 * j, .35), .08 * heat * a)
    poly(cv, [(-45, -55), (45, -55), (82, 50), (-82, 50)], (.82, .84, .88), a); cv.rrect(-88, 46, 88, 74, 14, fill=(.35, .22, .16), a=a)
    cv.circle(0, -5, 20, fill=(.45, .75, 1), a=a, stroke=WHITE, lw=4); cv.rrect(-22, -72, 22, -55, 6, fill=(.6, .62, .68), a=a); c.restore()
def probe(cv, x, y, s=1.0, chute=1.0, heat=0.0, a=1.0, glow_red=0.0):
    """Galileo-Abstiegssonde (Kegel) am Fallschirm"""
    if a <= .01: return
    c = cv.c; c.save(); c.translate(x, y); c.scale(s, s)
    if chute > .01:
        for q in (-1, 0, 1): cv.line([(q * 30, -30), (q * 120, -230)], CREAM, 3, a)
        poly(cv, [(-150, -220)] + [(150 * math.cos(math.pi * (1 - i / 14)), -220 - 80 * math.sin(math.pi * i / 14)) for i in range(15)] + [(150, -220)], (.95, .95, .92), a)
        for q in range(-2, 3): cv.line([(q * 60, -220), (q * 40, -290)], ORANGE, 6, .8 * a)
    if heat > 0: cv.glow(0, 60, 150, (1, .6, .3), heat * a)
    poly(cv, [(-34, -38), (34, -38), (70, 30), (-70, 30)], (.75, .62, .35), a); cv.rrect(-74, 26, 74, 48, 10, fill=(.45, .30, .18), a=a)
    if glow_red > 0: cv.glow(0, 0, 140, (1, .35, .1), glow_red * a); poly(cv, [(-34, -38), (34, -38), (70, 30), (-70, 30)], (1, .5, .2), glow_red * a)
    c.restore()
def orbiter(cv, x, y, s=1.0, a=1.0, rot=0.0):
    """Galileo-Mutterschiff: Schirmantenne, Körper, Ausleger"""
    if a <= .01: return
    c = cv.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    cv.line([(-160, 30), (160, 30)], (.6, .6, .65), 6, a); cv.line([(0, 30), (0, 140)], (.6, .6, .65), 6, a); cv.circle(0, 150, 14, fill=(.4, .4, .45), a=a)
    cv.rrect(-40, -10, 40, 70, 8, fill=(.85, .78, .45), a=a); poly(cv, [(-110, -10), (0, -90), (110, -10)], (.92, .93, .95), a)
    for q in range(-4, 5): cv.line([(0, -90), (q * 27, -10)], (.7, .7, .75), 2, a)
    c.restore()
def juno(cv, x, y, s=1.0, rot=0.0, a=1.0, vault=0.0):
    if a <= .01: return
    c = cv.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for j in range(3):
        an = j * 2 * math.pi / 3; c.save(); c.rotate(an); cv.rrect(55, -26, 330, 26, 4, fill=(.15, .22, .45), a=a, stroke=(.6, .7, 1, .6)); [cv.line([(55 + q * 55, -26), (55 + q * 55, 26)], (.6, .7, 1), 2, .5 * a) for q in range(1, 5)]; c.restore()
    poly(cv, [(60 * math.cos(i * math.pi / 3), 60 * math.sin(i * math.pi / 3)) for i in range(6)], (.85, .85, .80), a); cv.circle(0, 0, 34, fill=(.95, .95, .92), a=a, stroke=(.6, .6, .6), lw=3)
    if vault > 0: cv.rrect(-30, -30, 30, 30, 4, fill=(.62, .64, .70), a=vault * a, stroke=WHITE, lw=4)
    c.restore()
def elephant(cv, x, y, s, col, a=1.0):
    c = cv.c; c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1.4, 1); cv.circle(0, -70, 60, fill=col, a=a); c.restore()
    for dx in (-60, -25, 25, 60): cv.rrect(dx - 14, -40, dx + 14, 0, 6, fill=col, a=a)
    cv.circle(85, -95, 40, fill=col, a=a); cv.line([(115, -90), (130, -40), (120, -10)], col, 16, a); c.save(); c.translate(70, -95); c.scale(.7, 1); cv.circle(0, 0, 34, fill=tuple(v * .85 for v in col), a=a); c.restore()
    cv.line([(-85, -80), (-100, -40)], col, 6, a); c.restore()
def thermo(cv, x, y, h, frac, val, col=RED, a=1.0, label=None):
    if a <= .01: return
    cv.rrect(x - 22, y - h, x + 22, y, 22, fill=(.1, .1, .14), a=.85 * a, stroke=WHITE, lw=4); cv.circle(x, y + 10, 40, fill=col, a=a, stroke=WHITE, lw=4)
    hh = (h - 30) * clamp(frac); cv.rrect(x - 11, y - 15 - hh, x + 11, y, 11, fill=col, a=a)
    cv.text(val, x + 60, y - 15 - hh, 54, "black", col, a, anchor="l")
    if label: cv.text(label, x, y + 92, 28, "xb", WHITE, a)
def bar(cv, x, y0, w, h, col, label, val, a=1.0):
    if a <= .01: return
    cv.rrect(x - w / 2, y0 - h, x + w / 2, y0, 10, fill=col, a=a); cv.text(val, x, y0 - h - 40, 52, "black", col, a); cv.text(label, x, y0 + 40, 30, "xb", WHITE, a)
def person_s(cv, x, y, s, col, a=1.0): person(cv, x, y, s, col, a)

# Tiefenleiste links: wo bin ich?
STATIONS = [("WOLKEN", 0.0), ("WASSERWOLKEN", .16), ("180 km", .27), ("700 km", .40), ("FLÜSSIG", .54), ("METALL", .70), ("KERN", .90)]
def gauge(cv, k, a=1.0, upto=1.0):
    if a <= .01: return
    x, y0, y1 = 70, 200, 790; y = lambda f: lerp(y0, y1, f)
    cv.rrect(x - 9, y0 - 10, x + 9, y1 + 10, 9, fill=(0, 0, 0), a=.45 * a)
    for j in range(40): f = j / 39; cv.line([(x, y(f)), (x, y(f) + 16)], deep_col(f), 12, a)
    for s, f in STATIONS:
        if f > upto + .01: continue
        cv.line([(x + 14, y(f)), (x + 30, y(f))], WHITE, 3, .7 * a); cv.text(s, x + 40, y(f), 22, "xb", WHITE, .75 * a, anchor="l")
    capsule(cv, x, y(clamp(k)), .22, a=a); cv.glow(x, y(clamp(k)), 34, GOLD, .6 * a)
def deep_col(f):
    pts = [(0, SAND), (.2, (.35, .25, .2)), (.45, (.6, .2, .06)), (.7, METAL), (1, (1, .8, .4))]
    for j in range(len(pts) - 1):
        if pts[j][0] <= f <= pts[j + 1][0]: u = (f - pts[j][0]) / (pts[j + 1][0] - pts[j][0]); return tuple(lerp(a, b, u) for a, b in zip(pts[j][1], pts[j + 1][1]))
    return pts[-1][1]
def section(cv, x, y, r, a=1.0, show_core=0.0, fuzzy=0.0, cut_label=True):
    """Querschnitt von Jupiter (Viertel ausgeschnitten): Gas, flüssiger und metallischer Wasserstoff, Kern"""
    if a <= .01: return
    for j in range(60, 0, -1):
        f = j / 60; col = deep_col(1 - f); cv.circle(x, y, r * f, fill=col, a=a)
    if show_core > 0:
        if fuzzy < .5: cv.circle(x, y, r * .18, fill=(.45, .35, .30), a=show_core * a * (1 - fuzzy * 2), stroke=WHITE, lw=4)
        for j in range(30, 0, -1): cv.circle(x, y, r * .5 * j / 30, fill=(.42, .32, .28), a=.10 * show_core * a * fuzzy)
        cv.circle(x, y, r * .5, stroke=(1, 1, 1), lw=3, a=.5 * show_core * a * fuzzy, dash=[10, 10])
    cv.circle(x, y, r, stroke=(1, .95, .85), lw=4, a=.8 * a)

# ====================================================================== Einstieg
def sc_hook(S, tl):
    t1, t2 = S.l0(1) - .3, S.l0(2) - .3; img = sp(S, 0); cv = Canvas(img)
    if S.lt < t1:
        z = lerp(380, 470, S.lt / max(t1, .1)); jup(cv, 960, 520, z, -S.t * 6 - 40); pill(cv, "KEINE OBERFLÄCHE", S.k(S.w(0, "Oberfläche") - .2, .3), WHITE)
    else:
        u = eio((S.lt - t1) / 1.2); section(cv, 960, 520, 360); jup(cv, 960, 520, 360, -S.t * 6 - 40, a=1 - u)
        k = S.k(t1 + .8, .4)
        for j, (s, w) in enumerate((("FELS", "Fels"), ("STRAND", "Strand"), ("BODEN", "Stelle"))):
            kk = S.k(S.w(1, w) - .1, .3); X = 430 + j * 1060 if j < 2 else 960; Y = 300 if j < 2 else 860
            if j < 2: cv.pill(X, Y, s, 40, WHITE, INK, a=kk * k); cross(cv, X + 120, Y, 50, a=kk * k)
        ka = S.k(t2, .4); cv.arrow(960, 140, 960, 470, GOLD, 10, 34, ka); cv.text("BODEN?", 1140, 300, 64, "black", GOLD, ka)
        capsule(cv, 960, lerp(-80, 120, eio((S.lt - S.w(1, "springst")) / 1.4)), .5, a=S.k(S.w(1, "springst") - .2, .3))
    cv.done(); return img
def sc_teaser(S, tl):
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4)); img, cv = deep(S, .15)
    labels = [("EIS", SAND), ("BLITZE", (.85, .9, 1)), ("METALL", METAL), ("?", GOLD)]
    if S.lt < t1 or S.lt >= t2:
        x0, x1 = 300, 1620; cv.line([(x0, 500), (x1, 500)], CREAM, 6, .7)
        for j, (s, col) in enumerate(labels):
            X = lerp(x0, x1, j / 3); kk = S.k(S.w(0, ("Eis", "Blitze", "Metall", "Metall")[j]) - .1, .3) if j < 3 else S.k(t2, .3)
            cv.circle(X, 500, 64, fill=(.05, .04, .06), a=.8 * kk, stroke=col, lw=6); cv.text(s, X, 500, 44 if j < 3 else 90, "black", col, kk)
        if S.lt >= t2: pill(cv, "KOMMST DU JEMALS UNTEN AN?", S.k(t2 + .1, .3), WHITE); pill(cv, "DIE ANTWORT ÜBERRASCHT", S.kio(t3, t4, .3), GOLD, y=760)
        if S.lt >= t4: u = eio((S.lt - S.w(4, "Spring")) / 1.0); capsule(cv, lerp(300, 1620, u), 500 - 200 * math.sin(math.pi * u), .5, rot=u * 1.4)
    else:
        u = clamp((S.lt - t1 - .5) / (t2 - t1 - 1.2)); probe(cv, 760, 380 + 120 * u, .9, glow_red=.0)
        clock(cv, 1320, 450, 150, u * 58 / 60 * 2 * math.pi, "", a=S.k(t1, .3)); cv.text(f"{int(58 * u)} MIN", 1320, 680, 60, "black", GOLD, S.k(t1, .3))
        if u >= 1: cross(cv, 760, 300, 120, a=.9)
    cv.done(); return img
def sc_title(S, tl):
    img = sp(S, 1, .7); cv = Canvas(img); jup(cv, W / 2, 1180, 820, -S.t * 3, a=1); cv.fade((0, 0, 0), .25)
    k1, k2, k3 = S.k(.4, .7), S.k(.7, .7), S.k(1.2, .6); capsule(cv, W / 2, lerp(-100, 300, eio(S.lt / S.dur)), .45, heat=.6)
    cv.text("WAS WÄRE, WENN DU", W / 2, 470 + 30 * (1 - k1), 90, "black", WHITE, k1, track=2); cv.text("IN JUPITER FÄLLST?", W / 2, 585 + 30 * (1 - k2), 110, "black", GOLD, k2, track=2)
    cv.line([(W / 2 - 330 * k3, 665), (W / 2 + 330 * k3, 665)], CREAM, 3, .7 * k3); cv.text("astroox", W / 2, 720, 40, "xb", CREAM, k3 * .9, track=8)
    cv.fade((0, 0, 0), eio((S.lt - S.dur + .5) / .5)); cv.done(); return img
CH_DEPTH = {1: 0, 2: .03, 3: .14, 4: .26, 5: .45, 6: .70, 7: .90}
def sc_card(S, tl):
    k = S.d["chapter"]; f = CH_DEPTH.get(k, .5); img, cv = deep(S, f); cv.fade((0, 0, 0), .35 + .65 * (1 - eo(S.lt / .5))); k1, k2, k3 = S.k(.2, .6), S.k(.4, .7), S.k(.5, 1.0)
    x0, x1 = W / 2 - 420, W / 2 + 420; cv.line([(x0, 320), (x1, 320)], CREAM, 4, .6 * k1)
    for j in range(7): X = lerp(x0, x1, j / 6); cv.circle(X, 320, 14 if j == k - 1 else 8, fill=GOLD if j == k - 1 else CREAM, a=k1)
    capsule(cv, lerp(x0, x1, (k - 1) / 6), 250, .3, a=k1)
    cv.text(f"KAPITEL {k}", W / 2, 440, 38, "black", GOLD, k1, track=10); cv.text(S.d["title"], W / 2, 545, 96, "black", WHITE, k2, scale=lerp(.96, 1.02, k2 * .6 + .4 * S.lt / S.dur))
    cv.line([(W / 2 - 280 * k3, 630), (W / 2 + 280 * k3, 630)], GOLD, 3, .8 * k3); cv.fade((0, 0, 0), eio((S.lt - S.dur + .45) / .45)); cv.done(); return img

# ====================================================================== 1 Der Aufprall
def sc_eintritt(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3)); img = sp(S, 2); cv = Canvas(img)
    if S.lt < t1:
        u = eio(S.lt / max(t1, .1)); jup(cv, 1250, 560, lerp(120, 330, u), -S.t * 5); capsule(cv, lerp(380, 820, u), lerp(260, 440, u), .45, rot=-.9)
        cv.arrow(lerp(380, 820, u) + 80, lerp(260, 440, u) + 40, lerp(380, 820, u) + 200, lerp(260, 440, u) + 95, GOLD, 8, 28, S.k(S.w(0, "zieht") - .2, .3))
    elif S.lt < t2:
        jup(cv, 1500, 1100, 900, -S.t * 5); u = eio((S.lt - t1) / 2.2); v = 59.5 * u; capsule(cv, 700, 520, .7, rot=-.6, heat=.3 * u)
        cv.circle(1180, 430, 200, fill=(.03, .03, .08), a=.85, stroke=WHITE, lw=5)
        for j in range(13): an = math.radians(-220 + j * 260 / 12); cv.line([(1180 + 170 * math.cos(an), 430 + 170 * math.sin(an)), (1180 + 190 * math.cos(an), 430 + 190 * math.sin(an))], WHITE, 4)
        an = math.radians(-220 + 260 * u); cv.line([(1180, 430), (1180 + 160 * math.cos(an), 430 + 160 * math.sin(an))], RED, 10); cv.text(f"{v:.0f}", 1180, 500, 80, "black", GOLD); cv.text("KM PRO SEKUNDE", 1180, 570, 26, "xb", WHITE)
    elif S.lt < t3:
        img = grad((.12, .18, .24), (.06, .09, .12)); cv = Canvas(img); k = S.k(t2, .4)
        poly(cv, [(430, 380), (700, 300), (1000, 330), (1330, 300), (1560, 380), (1580, 560), (1350, 700), (900, 720), (520, 650), (380, 520)], (.25, .38, .30), k); cv.text("SCHWEIZ", 1000, 640, 30, "xb", DIM, k, track=6)
        zx, zy, gx, gy = 1040, 380, 480, 600; u = clamp((S.lt - S.w(2, "Zürich")) / 3.8); cv.circle(zx, zy, 14, fill=WHITE, a=k); cv.circle(gx, gy, 14, fill=WHITE, a=k)
        cv.text("ZÜRICH", zx, zy - 46, 36, "black", WHITE, k); cv.text("GENF", gx, gy + 50, 36, "black", WHITE, k); cv.line([(zx, zy), (lerp(zx, gx, u), lerp(zy, gy, u))], GOLD, 8, k)
        capsule(cv, lerp(zx, gx, u), lerp(zy, gy, u), .25, rot=1.2, a=k); box(cv, 1300, 600, "ZEIT", f"{3.8 * u:.1f} s".replace(".", ","), a=k, w=320)
    else:
        img = sp(S, 1); cv = Canvas(img); k = S.k(t3, .5); jup(cv, 800, 500, 330, -S.t * 5, a=.35 + .65 * (1 - S.k(S.w(3, "1000") - .4, .6)))
        n = int(1000 * clamp((S.lt - S.w(3, "1000") + .3) / 2.0)); rng = np.random.default_rng(3)
        pts = [(800 + 310 * math.sqrt(q) * math.cos(p), 500 + 310 * math.sqrt(q) * math.sin(p)) for q, p in zip(rng.random(1000), rng.random(1000) * 6.283)]
        for x, y in pts[:n]: cv.circle(x, y, 7, fill=(.35, .6, 1), a=.85)
        globe(cv, 1450, 500, 21, "erde", S.t * 20, 23.5); cv.text("1 ERDE", 1450, 570, 30, "black", WHITE, k); pill(cv, "ÜBER 1000 ERDEN PASSEN HINEIN", S.k(S.w(3, "1000") - .1, .3))
    cv.done(); return img
def sc_feuer(S, tl):
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4)); img, cv = deep(S, 0)
    if S.lt < t1:
        img = sp(S, 2); cv = Canvas(img); jup(cv, 960, 1500, 1100, -S.t * 4); capsule(cv, 960 + 8 * math.sin(S.t * 30), 420, .9, heat=S.k(.3, 1.2)); pill(cv, "WIE EINE STERNSCHNUPPE", S.k(S.w(0, "Sternschnuppe") - .2, .3), WHITE)
    elif S.lt < t2:
        img = sp(S, 2); cv = Canvas(img); jup(cv, 960, 1500, 1100, -S.t * 4); probe(cv, 700, 430, 1.0, chute=0, heat=.9); cv.text("GALILEO-SONDE", 700, 640, 40, "black", WHITE, S.k(t1, .3))
        box(cv, 1320, 430, "AUFPRALL", "47 KM/S", a=S.k(S.w(1, "47") - .2, .3), w=420); note(cv, "7. DEZEMBER 1995", y=560, x=1320, a=S.k(t1 + .5, .4))
    elif S.lt < t3:
        k = S.k(t2, .4); thermo(cv, 600, 700, 480, 1.0 * eio((S.lt - t2) / 1.5), "16'000 °C", RED, k, "GAS VOR DEM HITZESCHILD")
        thermo(cv, 1200, 700, 480, .34 * eio((S.lt - S.w(2, "Oberfläche") + .3) / 1.0), "5'500 °C", GOLD, S.k(S.w(2, "Oberfläche") - .4, .3), "SONNENOBERFLÄCHE")
    elif S.lt < t4:
        k = S.k(t3, .4); u = eio((S.lt - t3 - .3) / 2.0); probe(cv, 620, 520 + 40 * math.sin(S.t * 20) * (1 - u), 1.1, chute=0, heat=.5 * (1 - u))
        for j in range(4): cv.arrow(620, 260 - j * 0, 620, 380, CREAM, 10, 30, .0)
        box(cv, 1250, 480, "ABBREMSUNG", f"{228 * u:.0f}-FACHES GEWICHT", a=k, w=700, size=46)
    else:
        k = S.k(t4, .4); tb = S.w(4, "Darum") - .3
        if S.lt < tb:
            person(cv, 560, 720, 1.6, CREAM, k); cv.text("1 MENSCH BEI 228 g", 560, 790, 30, "xb", WHITE, k); cv.text("=", 860, 560, 120, "black", WHITE, k)
            for j in range(3): elephant(cv, 1060 + j * 230, 720, .9, (.62, .62, .66), S.k(t4 + .5 + .3 * j, .3))
            cv.text("KNAPP 3 ELEFANTEN", 1290, 790, 30, "xb", WHITE, S.k(t4 + 1.2, .3))
        else:
            ch = eio((S.lt - S.w(4, "Fallschirm") + .1) / .8); capsule(cv, 960, 520 + 160 * ch, .9, heat=.4 * (1 - ch), chute=ch); pill(cv, "WIE LANGE HÄLT SIE?", S.k(S.w(4, "lange") - .2, .3), RED)
    cv.done(); return img

# ====================================================================== 2 Wolken aus Eis
def clouds_top(S, cv, img):
    T = tex("jupiter"); y0 = 420; band = T[y0:y0 + 300]; off = int(S.t * 25) % band.shape[1]
    view = np.roll(band, -off, axis=1)[:, :1100]; view = cv2.resize(view, (W + 200, H + 200)); view = view[100:100 + H, 100:100 + W]
    img[..., :3] = view[..., ::-1]; img[..., 3] = 255
def sc_wolken(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3)); img, cv = deep(S, .02); clouds_top(S, cv, img); cv = Canvas(img); cv.fade((0, 0, 0), .15)
    capsule(cv, 960 + 20 * math.sin(S.t), 300, .55, chute=1)
    if t1 <= S.lt < t2:
        pill(cv, "OBERSTE SCHICHT: AMMONIAKEIS", S.k(t1, .3), WHITE)
        k = S.k(S.w(1, "Putzmittel") - .3, .3); cv.rrect(1350, 470, 1500, 760, 26, fill=(.3, .75, .95), a=k); cv.rrect(1390, 400, 1460, 470, 8, fill=WHITE, a=k); cv.text("NH₃", 1425, 620, 54, "black", WHITE, k)
    elif t2 <= S.lt < t3: thermo(cv, 1450, 720, 420, .12, "-108 °C", ICE, S.k(t2, .3), "OBEN IN DEN WOLKEN")
    elif S.lt >= t3:
        k = S.k(t3, .3)
        for j in range(6): y = 500 + j * 50; x = (S.t * 900 + j * 300) % (W + 600) - 300; cv.arrow(x, y, x + 260, y, WHITE, 6, 22, .6 * k)
        cv.rrect(560, 620, 1360, 780, 20, fill=(0, 0, 0), a=.55 * k); cv.rrect(600, 650, 600 + 700 * 1.0, 690, 12, fill=RED, a=S.k(S.w(3, "540") - .2, .4)); cv.rrect(600, 710, 600 + 700 * 370 / 540, 750, 12, fill=WHITE, a=S.k(S.w(3, "Formel") - .2, .4))
        cv.text("JUPITER-WIND 540 KM/H", 620, 670, 26, "xb", INK, S.k(S.w(3, "540") - .2, .4), anchor="l", shadow=0); cv.text("FORMEL 1 ≈ 370 KM/H", 620, 730, 26, "xb", INK, S.k(S.w(3, "Formel") - .2, .4), anchor="l", shadow=0)
    gauge(cv, 0, S.k(.2, .5), upto=0)
    cv.done(); return img
def sc_fleck(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3))
    if S.lt < t1:
        img = sp(S, 3); cv = Canvas(img); jup(cv, 1260, 900, 900, -S.t * 3 + 120)
        cx, cy = 900, 500; k = S.k(.4, .5); c = cv.c; c.save(); c.translate(cx, cy); c.scale(1.6, 1)
        for j in range(8, 0, -1): cv.circle(0, 0, 130 * j / 8, fill=(.80 - .03 * j, .36 + .02 * j, .22 + .02 * j), a=.9 * k)
        c.restore(); globe(cv, 1450, 360, 165 / 1.3 * 1.0, "erde", S.t * 10, 23.5, a=S.k(S.w(0, "Erde") - .3, .3)); cv.text("ERDE", 1450, 530, 30, "black", WHITE, S.k(S.w(0, "Erde") - .3, .3))
        pill(cv, "GROSSER ROTER FLECK", k, RED); note(cv, "FLECK HEUTE ≈ 1,3 ERDDURCHMESSER BREIT", y=780)
    elif S.lt < t3:
        img, cv = deep(S, .05); k = S.k(t1, .3); box(cv, 600, 420, "SCHWERKRAFT", "2,4-FACH", a=k, w=440)
        kk = S.k(t2, .3); u = eio((S.lt - t2 - .5) / 1.2); cv.rrect(1150, 520, 1450, 760, 40, fill=(.2, .45, .35), a=kk); cv.rrect(1220, 470, 1380, 530, 20, stroke=(.2, .45, .35), a=kk, lw=14)
        cv.rrect(1100, 760, 1500, 800, 6, fill=(.6, .6, .65), a=kk); cv.text(f"{lerp(10, 24, u):.0f} KG", 1300, 650, 70, "black", WHITE, kk); cv.text("10 KG AUF DER ERDE", 1300, 850 - 30, 26, "xb", WHITE, kk)
    else:
        img, cv = deep(S, .1); k = S.k(t3, .4); capsule(cv, 960, 420 + 60 * eio((S.lt - t3) / 2), .7, chute=1)
        for j in range(9): x = 400 + j * 140 + 30 * math.sin(S.t + j); y = 700 - ((S.t * 40 + j * 70) % 300); cv.circle(x, y, 40 + 10 * (j % 3), fill=STINK, a=.25 * k * S.k(S.w(3, "stinken") - .2, .5))
    gauge(cv, .02 if S.lt < t3 else .06, S.k(.2, .5), upto=0); cv.done(); return img

# ====================================================================== 3 Gewitter aus der Tiefe
def sc_stink(S, tl):
    t1, t2 = S.l0(1) - .3, S.l0(2) - .3; img, cv = deep(S, .08 + .07 * clamp((S.lt - t2) / 4))
    for j in range(12): x = 200 + j * 140 + 30 * math.sin(S.t * .7 + j); y = 640 - ((S.t * 30 + j * 90) % 400); cv.circle(x, y, 50 + 12 * (j % 3), fill=STINK, a=.18 * (1 - S.k(t2, 1)))
    capsule(cv, 960, 330 + 30 * math.sin(S.t * .8), .55, chute=1)
    pill(cv, "2. SCHICHT: AMMONIUMHYDROGENSULFID", S.kio(.3, t2, .3), STINK, size=38)
    if t1 <= S.lt < t2:
        k = S.k(S.w(1, "Stinkbomben") - .3, .3); cv.circle(1400, 620, 80, fill=(.25, .35, .2), a=k, stroke=WHITE, lw=4); cv.line([(1400, 540), (1440, 480)], (.6, .5, .3), 8, k); cv.text("STINKBOMBE", 1400, 750, 30, "black", WHITE, k)
    if S.lt >= t2:
        k = S.k(t2 + .4, 1.0)
        for j in range(5): x = 300 + j * 330; h = 260 + 80 * (j % 2); [cv.circle(x + 60 * math.sin(q + j), 800 - q * 55, 90 - q * 8, fill=(.85, .88, .95), a=.35 * k) for q in range(int(h / 55))]
        pill(cv, "WOLKEN AUS WASSER", S.k(S.w(2, "Wasser") - .2, .3), (.85, .9, 1))
    gauge(cv, .1, S.k(.2, .5), upto=.16); cv.done(); return img
def bolt(cv, x, y, h, a, seed=0, lw=8):
    pts = [(x, y)]; rng = np.random.default_rng(seed)
    for j in range(1, 9): pts.append((x + rng.uniform(-45, 45), y + h * j / 8))
    cv.line(pts, (1, 1, .85), lw, a); cv.line(pts, (.7, .8, 1), lw * 3, .25 * a)
def sc_blitze(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3)); img, cv = deep(S, .16)
    if S.lt < t2:
        b = 780; sc = 5.6; k = S.k(.3, .4); u = eio((S.lt - .4) / 1.6)
        poly(cv, [(300, b), (460, b - 100 * sc * u), (620, b - 100 * sc * u - 30), (760, b - 100 * sc * u), (900, b)], (.85, .87, .92), .85 * k)
        poly(cv, [(1260, b), (1300, b - 10 * sc), (1340, b - 10 * sc - 6), (1380, b)], (.85, .87, .92), .85 * S.k(S.w(0, "Erde") - .2, .3))
        cv.text("100 km", 600, b - 100 * sc * u - 70, 50, "black", GOLD, k); cv.text("10 km", 1320, b - 80, 40, "black", WHITE, S.k(S.w(0, "Erde") - .2, .3)); cv.text("JUPITER", 600, b + 40, 28, "xb", WHITE, k); cv.text("ERDE", 1320, b + 40, 28, "xb", WHITE, S.k(S.w(0, "Erde") - .2, .3))
        if S.lt >= t1:
            for j in range(11): kk = S.k(t1 + .15 * j, .2); poly(cv, [(1460, b - j * 49.6), (1500, b - j * 49.6 - 49.6), (1540, b - j * 49.6)], (.55, .55, .62), kk); cv.line([(1488, b - j * 49.6 - 40), (1500, b - j * 49.6 - 49.6), (1512, b - j * 49.6 - 40)], WHITE, 5, kk)
            cv.text("11 × EVEREST", 1500, b + 40, 28, "xb", WHITE, S.k(t1 + 1.6, .3))
    elif S.lt < t3:
        fl = (math.sin(S.t * 17) > .6) * S.k(t2, .2)
        if fl: cv.fade((1, 1, .95), .25)
        bolt(cv, 520, 160, 560, .4 + .6 * fl, int(S.t * 3)); k = S.k(S.w(2, "100") - .3, .3)
        cv.rrect(900, 300, 1600, 700, 24, fill=(0, 0, 0), a=.6 * k); cv.rrect(950, 600, 980, 640, 4, fill=WHITE, a=k); cv.text("ERDE", 965, 670, 24, "xb", WHITE, k)
        cv.rrect(1050, 640 - 300 * eio((S.lt - S.w(2, "100")) / 1.2), 1500, 640, 8, fill=GOLD, a=k); cv.text("ÜBER 100-MAL STÄRKER", 1275, 350, 40, "black", GOLD, k); pill(cv, "GEMESSEN VON JUNO", S.k(S.w(2, "Juno") - .2, .3), WHITE)
    else:
        u = clamp((S.lt - t3) / 4); probe(cv, 960, lerp(260, 520, u), .8, a=S.k(t3 + .2, .5)); pill(cv, "HIER WAR SCHON EINMAL JEMAND", S.k(t3 + .4, .3))
    gauge(cv, .16, S.k(.2, .5), upto=.16); cv.done(); return img

# ====================================================================== 4 58 Minuten
def sc_galileo(S, tl):
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4)); img, cv = deep(S, .2)
    if S.lt < t1: probe(cv, 960, 520 + 20 * math.sin(S.t), 1.0); pill(cv, "7. DEZEMBER 1995", S.k(.3, .3), WHITE)
    elif S.lt < t2:
        k = S.k(t1, .3); probe(cv, 520, 560, .8, a=k); cv.text("337 KG", 520, 700, 50, "black", GOLD, k); cv.text("=", 860, 560, 110, "black", WHITE, k)
        for j in range(4): person(cv, 1060 + j * 150, 740, 1.3, CREAM, S.k(S.w(1, "4") - .2 + .15 * j, .3))
    elif S.lt < t3:
        probe(cv, 760, 520, .9); k = S.k(t2, .3)
        for j, (s, w) in enumerate((("WIND", "Wind"), ("WÄRME", "Wärme"), ("DRUCK", "Druck"))): kk = S.k(S.w(2, w) - .1, .3); cv.pill(1350, 330 + j * 120, s, 44, (CYAN, GOLD, WHITE)[j], INK, a=kk)
        for j in range(3): r = ((S.t * 120 + j * 60) % 180); arc_deg(cv, 760, 300, 40 + r, -40, 40, GREEN, 5, (1 - r / 180) * S.k(S.w(2, "funkt") - .2, .3))
    elif S.lt < t4:
        probe(cv, 700, 640, .7); orbiter(cv, lerp(1100, 1500, clamp((S.lt - t3) / 5)), 230, .8)
        for j in range(4): r = ((S.t * 140 + j * 70) % 280); arc_deg(cv, 700, 520, 40 + r, 10, 70, GREEN, 5, 1 - r / 280)
        cv.text("MUTTERSCHIFF", lerp(1100, 1500, clamp((S.lt - t3) / 5)), 400, 30, "black", WHITE, S.k(t3, .3))
    else:
        u = clamp((S.lt - t4) / max(.5, S.w(4, "Dann") - t4 - .2)); off = S.lt > S.w(4, "Dann") - .1; probe(cv, 620, 560, .8)
        clock(cv, 1250, 470, 170, u * 58 / 60 * 2 * math.pi, "", a=1); cv.text(f"{58 * u:.0f}:00", 1250, 720, 70, "black", RED if off else GOLD)
        if not off:
            for j in range(3): r = ((S.t * 120 + j * 60) % 180); arc_deg(cv, 620, 340, 40 + r, -40, 40, GREEN, 5, 1 - r / 180)
        else: cross(cv, 620, 300, 110, a=S.k(S.w(4, "Dann"), .2)); pill(cv, "FUNKSTILLE", S.k(S.w(4, "Dann"), .2), RED)
    gauge(cv, .2 + .07 * clamp((S.lt - t4) / 6), S.k(.2, .5), upto=.27); cv.done(); return img
def sc_funk(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3)); img, cv = deep(S, .27)
    if S.lt < t1: probe(cv, 960, 480, .8, chute=1); box(cv, 1450, 450, "TIEFE", f"{180 * eio((S.lt - .3) / 2):.0f} KM", a=S.k(.3, .3), w=360)
    elif S.lt < t2:
        img = grad((.20, .45, .70), (.01, .05, .15)); cv = Canvas(img); k = S.k(t1, .3); u = eio((S.lt - t1 - .3) / 2.5); y0, y1 = 190, 790
        cv.line([(400, y0), (400, y1)], WHITE, 4, k); [cv.line([(380, lerp(y0, y1, j / 11)), (420, lerp(y0, y1, j / 11))], WHITE, 3, k) for j in range(12)]
        cv.text("0 m", 360, y0, 28, "xb", WHITE, k, anchor="r"); cv.text("220 m", 360, y1, 28, "xb", WHITE, k, anchor="r")
        sy = lerp(y0 + 40, y1 - 40, u); c = cv.c; c.save(); c.translate(900, sy); c.scale(1.6, 1); cv.circle(0, 0, 60, fill=(.95, .75, .2), a=k); c.restore(); cv.rrect(880, sy - 85, 940, sy - 50, 8, fill=(.95, .75, .2), a=k); cv.circle(950, sy, 18, fill=(.5, .8, 1), a=k)
        box(cv, 1400, 450, "DRUCK", f"{lerp(1, 23, u):.0f}-FACH", a=S.k(S.w(1, "23") - .3, .3), w=380)
    elif S.lt < t3:
        u = clamp((S.lt - t2) / (t3 - t2)); probe(cv, 960, lerp(440, 640, u), .8, chute=1 - eio(u * 2), glow_red=eio(u * 1.5), a=1 - eio((u - .7) / .3))
        if u > .75: [cv.circle(960 + 200 * math.cos(j) * (u - .7), 640 - 200 * math.sin(j * 1.3) * (u - .7), 6, fill=LAVA, a=1 - u) for j in range(20)]
    else:
        k = S.k(t3, .4); cv.rrect(560, 380, 1360, 620, 24, fill=(0, 0, 0), a=.6 * k, stroke=(1, 1, 1, .4)); cv.text("AB HIER:", 960, 450, 44, "black", GOLD, k); cv.text("MESSUNGEN VON AUSSEN", 960, 520, 50, "black", WHITE, k); cv.text("+ EXPERIMENTE IM LABOR", 960, 580, 32, "xb", DIM, k)
    gauge(cv, .27, S.k(.2, .5), upto=.27); cv.done(); return img

# ====================================================================== 5 Ein Meer ohne Ufer
def sc_meer(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3)); kd = .27 + .13 * clamp(S.lt / max(t2, 1)); img, cv = deep(S, kd)
    if S.lt < t1:
        thermo(cv, 650, 720, 460, .30, "400 °C", GOLD, S.k(.3, .3), "PIZZAOFEN"); cv.rrect(1050, 450, 1450, 720, 30, fill=(.45, .25, .18), a=S.k(S.w(0, "Pizzaofen") - .2, .3)); cv.circle(1250, 650, 90, fill=(1, .5, .15), a=S.k(S.w(0, "Pizzaofen") - .2, .3), stroke=(0, 0, 0), lw=8)
    elif S.lt < t2:
        k = S.k(t1, .3); thermo(cv, 600, 720, 460, .75 * eio((S.lt - t1) / 1.5), "ÜBER 1000 °C", LAVA, k, "IN KNAPP 700 KM TIEFE")
        box(cv, 1300, 450, "DRUCK", "1000-FACH", a=S.k(S.w(1, "Druck") - .2, .3), w=420)
    elif S.lt < t3:
        img = grad((.10, .35, .60), (.0, .02, .08)); cv = Canvas(img); k = S.k(t2, .3)
        poly(cv, [(0, 300), (500, 320), (760, 420), (880, 760), (1040, 760), (1160, 420), (1420, 320), (W, 300), (W, H), (0, H)], (.22, .18, .16), k)
        cv.text("MARIANENGRABEN", 960, 820 - 20, 34, "black", WHITE, k); cv.arrow(1250, 520, 1000, 740, GOLD, 8, 28, S.k(S.w(2, "unten") - .2, .3)); cv.text("≈ 1000-FACHER DRUCK", 1350, 480, 40, "black", GOLD, S.k(S.w(2, "unten") - .2, .3))
    else:
        u = eio((S.lt - t3) / 4); n = int(60 + 500 * u); rng = np.random.default_rng(5)
        for j in range(n): x, y = rng.uniform(150, 1770), rng.uniform(170, 830); cv.circle(x, y, 5, fill=(1, .8, .6), a=.6)
        capsule(cv, 960, 480, .6); pill(cv, "IMMER DICHTER", S.k(S.w(3, "dichter") - .2, .3), WHITE)
    gauge(cv, kd, S.k(.2, .5), upto=.40); cv.done(); return img
def sc_ufer(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3)); kd = .45 + .08 * clamp(S.lt / max(t3, 1)); img, cv = deep(S, kd)
    if S.lt < t1:
        k = S.k(.3, .4); x0, x1, y0, y1 = 400, 1520, 220, 780
        for j in range(60): f = j / 59; cv.rrect(x0, lerp(y0, y1, f), x1, lerp(y0, y1, f) + 12, 0, fill=tuple(lerp(a, b, f) for a, b in zip((.55, .30, .18), (.25, .35, .70))), a=k)
        cv.text("GAS", x0 + 60, y0 + 60, 44, "black", WHITE, k, anchor="l"); cv.text("FLÜSSIGER WASSERSTOFF", x0 + 60, y1 - 60, 44, "black", WHITE, S.k(S.w(0, "flüssigem") - .2, .3), anchor="l")
        cv.text("WO IST DIE GRENZE?", 1200, 500, 40, "black", GOLD, S.k(1.5, .3))
    elif S.lt < t2:
        k = S.k(t1, .3); water(cv, 520, S.t, (.2, .4, .7), .8 * k, 18, 500, 1420, 700); cross(cv, 960, 480, 280, a=S.k(S.w(1, "Welle") - .2, .3)); pill(cv, "KEINE OBERFLÄCHE", k, RED)
    elif S.lt < t3:
        u = eio((S.lt - t2) / 4); img = mix(img, grad((.25, .35, .70), (.12, .18, .45)), u * .7); cv = Canvas(img)
        rng = np.random.default_rng(9)
        for j in range(int(150 + 600 * u)): x, y = rng.uniform(150, 1770), rng.uniform(170, 830); cv.circle(x, y, 5, fill=(.85, .9, 1), a=.5)
        capsule(cv, 960, 400 + 160 * u, .6); pill(cv, "NEBEL WIRD ZU FLÜSSIGKEIT", S.k(t2 + .2, .3), WHITE)
    else:
        img = grad((.20, .28, .60), (.10, .12, .30)); cv = Canvas(img); capsule(cv, 960, 420, .6); cv.glow(960, 1050, 600, (.8, .85, 1), .7 * S.k(S.w(3, "tief") - .2, 1.0))
        pill(cv, "WANN BIN ICH EINGETAUCHT?", S.kio(t3, S.w(3, "Und") - .2, .3), WHITE)
    gauge(cv, kd, S.k(.2, .5), upto=.54); cv.done(); return img

# ====================================================================== 6 Ein Meer aus Metall
def sc_metall(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3)); img, cv = deep(S, .62)
    if S.lt < t1:
        k = S.k(.3, .3); u = eio((S.lt - .4) / 2.2); cv.circle(960, 470, 250, fill=(.03, .03, .08), a=.85 * k, stroke=WHITE, lw=6)
        for j in range(11): an = math.radians(-220 + j * 26); cv.line([(960 + 210 * math.cos(an), 470 + 210 * math.sin(an)), (960 + 240 * math.cos(an), 470 + 240 * math.sin(an))], WHITE, 4, k)
        an = math.radians(-220 + 260 * u); cv.line([(960, 470), (960 + 200 * math.cos(an), 470 + 200 * math.sin(an))], RED, 12, k); cv.text("2 MIO.-FACH", 960, 580, 60, "black", GOLD, k); cv.text("LUFTDRUCK DER ERDE", 960, 640, 26, "xb", WHITE, k)
    elif S.lt < t2:
        k = S.k(t1, .3); kk = S.k(S.w(1, "Elefanten") - .4, .4)
        c = cv.c; cv.rrect(560, 610, 860, 820, 120, fill=(.94, .74, .58), a=k); cv.rrect(620, 620, 800, 760, 70, fill=(.99, .86, .82), a=k, stroke=(.8, .6, .55), lw=4)
        for j in range(40): row, col = divmod(j, 8); elephant(cv, 610 + col * 24 - row * 4, 600 - row * 26, .16, (.62, .62, .66), kk * S.k(S.w(1, "Elefanten") - .4 + .02 * j, .2))
        box(cv, 1330, 470, "AUF 1 CM²", "2000 TONNEN", a=S.k(S.w(1, "2000") - .2, .3), w=520)
    elif S.lt < t3:
        k = S.k(t2, .3); u = eio((S.lt - S.w(2, "Metall") + .2) / 1.0)
        for j in range(12):
            x, y = 400 + (j % 6) * 220, 380 + (j // 6) * 220; cv.circle(x, y, 40, fill=(.9, .4, .3), a=k)
            an = S.t * 3 + j; r = lerp(80, 80 + 110 * ((S.t * .7 + j * .3) % 1), u); cv.circle(x + r * math.cos(an), y + r * math.sin(an), 12, fill=CYAN, a=k)
        pill(cv, "WASSERSTOFF WIRD ZU METALL", S.k(S.w(2, "Metall") - .2, .3), METAL); note(cv, "ELEKTRONEN WANDERN FREI  ·  8000 BIS 10'000 °C", a=k)
    else:
        img = grad((.75, .78, .85), (.35, .38, .45)); cv = Canvas(img); k = S.k(t3, .4)
        for j in range(14): y = 250 + j * 42; cv.line([(x, y + 14 * math.sin(x / 90 + S.t * 2 + j)) for x in range(150, 1800, 30)], WHITE, 4, .35 * k)
        for j in range(5): x = (S.t * 400 + j * 350) % 1700 + 100; bolt(cv, x, 300 + 80 * (j % 2), 160, .7 * S.k(S.w(3, "Strom") - .2, .3), j + int(S.t * 4), 5)
        pill(cv, "LEITET STROM", S.k(S.w(3, "Strom") - .2, .3), CYAN)
    gauge(cv, .7, S.k(.2, .5), upto=.70); cv.done(); return img
def sc_magnet(S, tl):
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4)); img = sp(S, 1); cv = Canvas(img)
    if S.lt < t1:
        jup(cv, 760, 500, 290, -S.t * 40); clock(cv, 1380, 450, 150, (S.t * 2) % (2 * math.pi), "", a=S.k(S.w(0, "zehn") - .3, .3)); cv.text("1 TAG < 10 STUNDEN", 1380, 670, 40, "black", GOLD, S.k(S.w(0, "zehn") - .3, .3))
    elif S.lt < t2:
        k = S.k(t1, .3); x, y = 960, 520; cv.circle(x, y, 230, stroke=(.5, .5, .55), lw=14, a=k); [cv.line([(x, y), (x + 230 * math.cos(S.t * 4 + j * .52), y + 230 * math.sin(S.t * 4 + j * .52))], (.6, .6, .65), 3, k) for j in range(12)]
        cv.rrect(x + 200, y - 280, x + 250, y - 180, 10, fill=RED, a=k); cv.circle(x + 225, y - 200, 22, fill=(.3, .3, .35), a=k); cv.glow(1400, 300, 120, (1, .95, .6), k * (.6 + .4 * math.sin(S.t * 8))); cv.circle(1400, 300, 50, fill=(1, .95, .7), a=k)
        pill(cv, "WIE EIN FAHRRAD-DYNAMO", k, WHITE)
    elif S.lt < t4:
        jup(cv, 960, 500, 170, -S.t * 20); k = S.k(t2, .5)
        for j in range(1, 6):
            L = 1.6 + j * .9; pts = []
            for i in range(61):
                th = math.radians(10 + i * 160 / 60); r = 170 * L * math.sin(th) ** 2
                if r < 170: continue
                pts.append((r * math.sin(th), -r * math.cos(th)))
            for q in (-1, 1):
                if len(pts) > 1: cv.line([(960 + q * x, 500 + y) for x, y in pts], CYAN, 4, .55 * k)
        box(cv, 1520, 270, "MAGNETFELD", "16- BIS 54-MAL", a=S.k(S.w(2, "16") - .3, .3), w=500, size=50); cv.text("SO STARK WIE AUF DER ERDE", 1520, 370, 24, "xb", WHITE, S.k(S.w(2, "16") - .3, .3))
        if S.lt >= t3: kv = S.k(S.w(3, "Tresor") - .3, .4); juno(cv, 420, 330, .55, S.t * .5, a=S.k(t3, .3), vault=kv); cv.text("JUNO: TRESOR AUS TITAN", 420, 560, 32, "black", WHITE, kv)
    else:
        img, cv = deep(S, .78); cv.text("?", 960, 480, 380, "black", GOLD, S.k(S.w(4, "Rätsel") - .3, .4)); capsule(cv, 960, 250, .4)
    gauge(cv, .78, S.k(.2, .5) * (1 if S.lt >= t4 else 0), upto=.70); cv.done(); return img

# ====================================================================== 7 Der verschwommene Kern
def sc_kern(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3)); img = sp(S, 3); cv = Canvas(img)
    if S.lt < t2:
        section(cv, 820, 500, 340, show_core=1); globe(cv, 1450, 500, 61, "erde", S.t * 10, 23.5, a=S.k(S.w(0, "Erde") - .3, .3)); cv.text("ERDE", 1450, 600, 30, "black", WHITE, S.k(S.w(0, "Erde") - .3, .3))
        pill(cv, "ALTES BILD: FESTER KERN", S.k(.3, .3), WHITE); cv.text("GESTEIN + EIS", 820, 500, 26, "black", WHITE, S.k(.6, .3))
        if S.lt >= t1: u = eio((S.lt - t1) / 1.5); capsule(cv, 820, lerp(150, 500 - 61 - 30, u), .3); cv.text("GELANDET?", 1100, 400, 40, "black", GOLD, S.k(t1 + 1, .3))
    elif S.lt < t3:
        jup(cv, 960, 520, 280, -S.t * 8); an = S.t * .9; jx, jy = 960 + 420 * math.cos(an), 520 + 160 * math.sin(an); juno(cv, jx, jy, .3, S.t)
        for j in range(5): cv.line([(jx, jy), (lerp(jx, 960, .4 + .1 * j), lerp(jy, 520, .4 + .1 * j))], GREEN, 3, .35)
        pill(cv, "JUNO MISST DIE SCHWERKRAFT", S.k(t2, .3), WHITE); note(cv, "SEIT 2016 BEI JUPITER", a=S.k(t2 + .4, .3))
    else:
        u = eio((S.lt - S.w(3, "Rand") + .5) / 1.6); section(cv, 960, 500, 340, show_core=1, fuzzy=u); pill(cv, "KEIN KLARER RAND", S.k(S.w(3, "Rand") - .2, .3), RED)
    gauge(cv, .9, .0); cv.done(); return img
def sc_brei(S, tl):
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4)); img, cv = deep(S, .9)
    if S.lt < t1:
        img = grad((.12, .10, .14), (.05, .04, .06)); cv = Canvas(img); k = S.k(.2, .3); x0, x1, y0, y1 = 760, 1160, 260, 780
        poly(cv, [(x0, y0), (x1, y0), (x1 - 30, y1), (x0 + 30, y1)], (.75, .38, .12), .85 * k)
        for j in range(30): y = lerp(y1 - 20, y0 + 120, (j / 30) ** .7); x = 960 + 140 * math.sin(j * 1.3 + S.t * .3) * (1 - j / 40); cv.circle(x, y, 26 - j * .6, fill=WHITE, a=(.55 - j * .016) * k)
        cv.line([(x0, y0), (x0 + 30, y1), (x1 - 30, y1), (x1, y0)], WHITE, 5, .7 * k); pill(cv, "WIE ZUCKER IM TEE", S.k(S.w(0, "Zucker") - .2, .3), WHITE)
    elif S.lt < t2:
        img = sp(S, 3); cv = Canvas(img); section(cv, 960, 500, 340, show_core=1, fuzzy=1); k = S.k(t1 + .3, .4)
        cv.line([(960, 500), (1300, 500)], WHITE, 3, k, dash=[10, 8]); cv.line([(960, 470), (1130, 470)], GOLD, 8, k); cv.text("≈ HALBER RADIUS", 1045, 420, 32, "black", GOLD, k)
    elif S.lt < t3:
        k = S.k(t2, .3); thermo(cv, 600, 720, 460, .95, "20'000 °C", LAVA, k, "IM ZENTRUM"); thermo(cv, 1200, 720, 460, .27, "5'500 °C", GOLD, S.k(S.w(2, "Sonne") - .4, .3), "SONNENOBERFLÄCHE")
    elif S.lt < t4:
        k = S.k(t3, .3); b = 760; cv.rrect(560, b - 14, 760, b, 4, fill=(.3, .55, .9), a=k); cv.text("PAZIFIKGRUND", 660, b + 40, 28, "xb", WHITE, k)
        u = eio((S.lt - S.w(3, "40") + .3) / 1.4); cv.rrect(1060, b - 560 * u, 1360, b, 8, fill=LAVA, a=k); cv.text("40'000-FACH", 1210, b - 560 * u - 50, 60, "black", LAVA, S.k(S.w(3, "40") - .3, .3)); cv.text("JUPITERS KERN", 1210, b + 40, 28, "xb", WHITE, k)
    else:
        img = sp(S, 0); cv = Canvas(img); u = clamp((S.lt - t4) / 3.5); jx = 960
        if u < .5: cv.circle(lerp(300, 820, u * 2), lerp(200, 430, u * 2), 60, fill=(.5, .45, .4)); section(cv, jx, 520, 300, show_core=1, fuzzy=0)
        else: section(cv, jx, 520, 300, show_core=1, fuzzy=eio((u - .5) * 2)); cv.glow(jx, 520, 200, LAVA, .6 * (1 - u))
        pill(cv, "VERMUTUNG: EIN RIESEN-EINSCHLAG", S.k(t4 + .2, .3), WHITE)
    cv.done(); return img

# ====================================================================== Fazit
def sc_fazit(S, tl):
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4)); img, cv = deep(S, .95)
    if S.lt < t1: cv.text("?", 960, 470, 380, "black", GOLD, S.k(.2, .3)); capsule(cv, 960, 230, .4)
    elif S.lt < t2:
        k = S.k(t1, .3); cv.text("KEIN UNTEN", 960, 330, 110, "black", WHITE, k)
        for j, (s, w) in enumerate((("HEISSER", "heisser"), ("DICHTER", "dichter"), ("ENGER", "enger"))): cv.pill(560 + j * 400, 560, s, 50, (LAVA, METAL, GOLD)[j], INK, a=S.k(S.w(1, w) - .2, .3))
    elif S.lt < t3:
        u = clamp((S.lt - t2) / (t3 - t2)); capsule(cv, 960, 480, .9, crush=eio(u * 1.4), heat=eio(u), a=1 - eio((u - .75) / .25))
        for j, s in enumerate(("ZERDRÜCKT", "GESCHMOLZEN", "VERDAMPFT")): cv.pill(560 + j * 400, 760, s, 40, WHITE, INK, a=S.k(S.w(2, ("zerdrückt", "geschmolzen", "verdampft")[j]) - .1, .3))
    elif S.lt < t4:
        u = eio((S.lt - t3) / 4); rng = np.random.default_rng(2)
        for j in range(160): x0, y0 = 960 + rng.normal(0, 30), 480 + rng.normal(0, 30); x1, y1 = rng.uniform(150, 1770), rng.uniform(170, 830); cv.circle(lerp(x0, x1, u), lerp(y0, y1, u), 6, fill=CYAN, a=.9)
        pill(cv, "DU WIRST EIN TEIL VON JUPITER", S.k(S.w(3, "Teil") - .3, .3))
    else:
        img = sp(S, 2); cv = Canvas(img); jup(cv, 1200, 560, 420, -S.t * 4); u = clamp((S.lt - t4 - .5) / 2.5); x, y = lerp(300, 900, u), lerp(200, 430, u)
        cv.line([(x - 80, y - 30), (x, y)], (1, .9, .6), 4, .8 * (1 - u * .3)); cv.glow(x, y, 20, (1, .9, .6), .9)
    cv.done(); return img
def sc_echt(S, tl):
    t1, t2 = S.l0(1) - .3, S.l0(2) - .3; img = sp(S, 1); cv = Canvas(img)
    if S.lt < t2:
        jup(cv, 960, 1250, 900, -S.t * 3); u = clamp((S.lt - t1) / 4) if S.lt >= t1 else 0; orbiter(cv, lerp(700, 960, u), lerp(300, 420, u), .9, rot=u * .6)
        if u > 0: cv.glow(lerp(700, 960, u), lerp(300, 420, u) + 60, 120, (1, .6, .3), .7 * u)
        pill(cv, "AUCH DAS MUTTERSCHIFF", S.kio(.3, t1, .3), WHITE); pill(cv, "21. SEPTEMBER 2003", S.k(t1 + .1, .3))
    else:
        k = S.k(t2, .3); globe(cv, 760, 500, 260, "mond", 40, 0, a=k); cv.circle(760, 500, 258, fill=(.92, .88, .80), a=.6 * k); c = cv.c; c.save(); c.translate(760, 500); c.scale(1, 1)
        for j in range(30): cv.line([(-240 + j * 16, -80 + 30 * math.sin(j)), (-230 + j * 16, 60 + 40 * math.cos(j))], (.6, .45, .3), 3, .5 * k)
        c.restore(); cv.text("EUROPA", 760, 200, 44, "black", WHITE, k); cv.text("OZEAN UNTER DEM EIS?", 1350, 300, 40, "black", CYAN, S.k(S.w(2, "Ozean") - .3, .3))
        kb = S.k(S.w(2, "Bakterie") - .3, .3); c.save(); c.translate(1350, 470); c.scale(1.6, 1); cv.circle(0, 0, 70, fill=GREEN, a=kb); c.restore(); [cv.line([(1350 + 110 * math.cos(j), 470 + 70 * math.sin(j)), (1350 + 150 * math.cos(j), 470 + 95 * math.sin(j))], GREEN, 5, kb) for j in np.linspace(0, 6.28, 9)]; cross(cv, 1350, 470, 260, a=kb)
    cv.done(); return img
def sc_frage(S, tl):
    img, cv = deep(S, .3); capsule(cv, 700, 520, .8, chute=1); k = S.k(.3, .5); kb = back(k) if k > 0 else 0
    if k > 0: c = cv.c; c.save(); c.translate(1250, 420); c.scale(kb, kb); cv.rrect(-430, -70, 430, 70, 60, fill=WHITE); poly(cv, [(-300, 50), (-380, 130), (-250, 50)], WHITE); cv.text("WÜRDEST DU MITFALLEN?", 0, 0, 50, "black", INK, shadow=0); c.restore()
    cv.done(); return img
def sc_ende(S, tl):
    img = sp(S, 0, .55); cv = Canvas(img); jup(cv, W / 2, 1500, 760, -S.t * 3); k = S.k(.2, .8); cv.text("astroox", W / 2, 130, 64, "black", WHITE, k, track=10); cv.text("JEDEN TAG EIN WELTALL-FAKT", W / 2, 195, 30, "xb", GOLD, k, track=6)
    cv.fade((0, 0, 0), eio((S.lt - S.dur + 1.2) / 1.2)); cv.done(); return img
def sc_default(S, tl): img = sp(S); cv = Canvas(img); cv.text(S.d["scene"], W / 2, H / 2, 60); cv.done(); return img

SCENES = {"hook": sc_hook, "teaser": sc_teaser, "__title": sc_title, "__card": sc_card, "eintritt": sc_eintritt, "feuer": sc_feuer, "wolken": sc_wolken, "fleck": sc_fleck,
          "stink": sc_stink, "blitze": sc_blitze, "galileo": sc_galileo, "funk": sc_funk, "meer": sc_meer, "ufer": sc_ufer, "metall": sc_metall, "magnet": sc_magnet,
          "kern": sc_kern, "brei": sc_brei, "fazit": sc_fazit, "echt": sc_echt, "frage": sc_frage, "ende": sc_ende, "__default": sc_default}
OXI = {"hook": (1795, 835, .5, True)}
def overlay(cv, tl, t):
    seg = max((s for s in tl["segs"] if s["start"] <= t), key=lambda s: s["start"], default=None)
    if seg and seg["scene"] in ("__title", "__card", "ende"): return
    cv.text("astroox", W - 60, H - 46, 26, "black", WHITE, .35, anchor="r", shadow=.4, track=3)
