"""Das Rätselsignal aus der Küche (Fabrik-Short 4, Helmut + Oxi): Perytone am Parkes-Teleskop, 1998-2015"""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((5, 8, 26), (26, 22, 60)), "tag": ((24, 74, 142), (206, 136, 96)), "labor": ((12, 26, 42), (34, 70, 86)),
          "sturm": ((26, 30, 48), (84, 88, 112)), "mittag": ((30, 92, 160), (232, 176, 96)), "kueche": ((44, 34, 74), (128, 84, 96)), "akte": ((40, 28, 30), (92, 62, 48))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=50, bpm=108, seed=2015, minor=True)
def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "blitz": return "akte" if V.lt("blitz", 2) - 0.1 <= t < V.lt("blitz", 3) - 0.1 else "labor"
    if k == "hirsch": return "sturm" if t < V.lt("hirsch", 1) - 0.1 else "mittag"
    if k == "jagd": return "akte" if t < V.lt("jagd", 1) - 0.1 else "labor" if t < V.lt("jagd", 2) - 0.1 else "kueche"
    return dict(hook="tag", schuessel="tag", uhr="mittag", test="kueche", welle="tag", echt="space", end="kueche")[k]
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass
INK, STEEL, PALE, EARTH = (20, 16, 30), (150, 160, 176), (236, 238, 244), (150, 82, 50)
Q = 3
_c = {}
def canvas(w, h):
    im = Image.new("RGBA", (w * Q, h * Q), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def q_(p): return [(x * Q, y * Q) for x, y in p]
def put(im, spr, x, y, s=1.0, rot=0.0, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    spr = spr.resize((max(2, int(spr.width * s / Q)), max(2, int(spr.height * s / Q))), Image.LANCZOS)
    if rot: spr = spr.rotate(rot, expand=True, resample=Image.BICUBIC)
    paste_c(im, spr, x, y, a)

# ---------------------------------------------------------------- sprites
def bowl():
    """dish from the side, opening up; 560 x 560, pivot in the centre"""
    if "bowl" in _c: return _c["bowl"]
    im, d = canvas(560, 560); cx, cy = 280, 280
    par = [(cx + x, cy - 110 + 100 * (1 - (x / 240) ** 2)) for x in range(-240, 241, 8)]
    back_ = [(cx + x, cy - 110 + 134 * (1 - (abs(x) / 240) ** 2.6)) for x in range(240, -241, -8)]
    d.polygon(q_([(cx - 60, cy + 10), (cx + 60, cy + 10), (cx + 34, cy + 56), (cx - 34, cy + 56)]), fill=STEEL, outline=INK)
    d.polygon(q_(par + back_), fill=(176, 186, 202)); d.line(q_(par + back_ + par[:1]), fill=INK, width=6 * Q, joint="curve")
    for x in range(-200, 201, 40): d.line(q_([(cx + x, cy - 110 + 100 * (1 - (x / 240) ** 2)), (cx + x * 0.86, cy - 110 + 134 * (1 - (abs(x * 0.86) / 240) ** 2.6))]), fill=(110, 120, 140), width=4 * Q)
    for x in (-170, 0, 170): d.line(q_([(cx + x, cy - 110 + 100 * (1 - (x / 240) ** 2)), (cx, cy - 230)]), fill=INK, width=7 * Q); d.line(q_([(cx + x, cy - 110 + 100 * (1 - (x / 240) ** 2)), (cx, cy - 230)]), fill=PALE, width=3 * Q)
    d.rounded_rectangle([(cx - 34) * Q, (cy - 262) * Q, (cx + 34) * Q, (cy - 212) * Q], 8 * Q, fill=PALE, outline=INK, width=5 * Q)
    _c["bowl"] = im; return im
def tower():
    if "tower" in _c: return _c["tower"]
    im, d = canvas(300, 260)
    d.polygon(q_([(70, 20), (230, 20), (258, 250), (42, 250)]), fill=(222, 212, 196)); d.line(q_([(70, 20), (230, 20), (258, 250), (42, 250), (70, 20)]), fill=INK, width=6 * Q, joint="curve")
    d.polygon(q_([(196, 23), (228, 23), (254, 247), (210, 247)]), fill=(190, 178, 164))
    for y in (96, 172): d.line(q_([(60 - (y - 96) * 0.12, y), (240 + (y - 96) * 0.12, y)]), fill=(150, 138, 126), width=5 * Q)
    for y in (48, 122):
        for x in (96, 140, 184): d.rounded_rectangle([(x - 14) * Q, y * Q, (x + 14) * Q, (y + 30) * Q], 4 * Q, fill=(60, 84, 116), outline=INK, width=3 * Q)
    d.rectangle([130 * Q, 200 * Q, 166 * Q, 248 * Q], fill=(96, 62, 44), outline=INK, width=4 * Q); _c["tower"] = im; return im
def dish(im, x, y, s, tilt, k=1.0):
    """whole telescope; (x, y) = ground under the tower, tilt in degrees to the left"""
    put(im, tower(), x, y - 125 * s, s, 0, k); put(im, bowl(), x, y - 290 * s, s, tilt, k)
def focus(x, y, s, tilt):
    a = math.radians(tilt); return x - 235 * s * math.sin(a), y - 290 * s - 235 * s * math.cos(a)

def house(lit=True, dark=False):
    """staff building with a kitchen window; 420 x 300"""
    if (lit, dark) in _c: return _c[(lit, dark)]
    im, d = canvas(420, 300); L_ = INK
    wall, roof, win = ((22, 20, 34),) * 3 if dark else ((196, 120, 78), (126, 136, 150), (255, 226, 140) if lit else (70, 90, 120))
    d.rectangle([40 * Q, 120 * Q, 380 * Q, 290 * Q], fill=wall, outline=L_, width=6 * Q)
    if not dark:
        for x in range(70, 380, 30): d.line(q_([(x, 124), (x, 286)]), fill=(168, 98, 62), width=3 * Q)
    d.polygon(q_([(14, 126), (90, 30), (330, 30), (406, 126)]), fill=roof); d.line(q_([(14, 126), (90, 30), (330, 30), (406, 126), (14, 126)]), fill=L_, width=6 * Q, joint="curve")
    if not dark:
        for j in range(1, 11): d.line(q_([(90 + 240 * j / 11, 34), (14 + 392 * j / 11, 122)]), fill=(96, 106, 122), width=3 * Q)
        d.rounded_rectangle([196 * Q, 160 * Q, 350 * Q, 250 * Q], 6 * Q, fill=win, outline=L_, width=6 * Q); d.rectangle([78 * Q, 172 * Q, 146 * Q, 288 * Q], fill=(92, 56, 40), outline=L_, width=5 * Q); d.ellipse([128 * Q, 226 * Q, 138 * Q, 236 * Q], fill=GOLD)
        if lit:
            d.rounded_rectangle([226 * Q, 196 * Q, 300 * Q, 242 * Q], 4 * Q, fill=PALE, outline=L_, width=4 * Q); d.rectangle([234 * Q, 204 * Q, 276 * Q, 234 * Q], fill=(60, 50, 60)); d.rectangle([283 * Q, 204 * Q, 293 * Q, 212 * Q], fill=(70, 210, 120)); d.line(q_([(200, 244), (346, 244)]), fill=(150, 98, 62), width=6 * Q)
    _c[(lit, dark)] = im; return im

def mug(d, x, y, s):
    d.arc([(x + 26 * s) * Q, (y - 30 * s) * Q, (x + 74 * s) * Q, (y + 22 * s) * Q], -90, 90, fill=INK, width=int(17 * s * Q)); d.arc([(x + 28 * s) * Q, (y - 26 * s) * Q, (x + 69 * s) * Q, (y + 18 * s) * Q], -90, 90, fill=(90, 190, 220), width=int(9 * s * Q))
    d.rounded_rectangle([(x - 44 * s) * Q, (y - 48 * s) * Q, (x + 44 * s) * Q, (y + 48 * s) * Q], 12 * s * Q, fill=(90, 190, 220), outline=INK, width=int(6 * s * Q)); d.rectangle([(x - 40 * s) * Q, (y - 14 * s) * Q, (x + 40 * s) * Q, (y + 6 * s) * Q], fill=WHITE)
def oven(open_=0.0, on=False, digits="0:30"):
    """microwave from the front, 700 x 420; the door is hinged on the left"""
    o = round(clamp(open_) * 14) / 14; key = ("oven", o, on, digits)
    if key in _c: return _c[key]
    im, d = canvas(700, 420); x0, y0, x1, y1 = 150, 50, 680, 370
    for x in (190, 620): d.rectangle([x * Q, 368 * Q, (x + 34) * Q, 390 * Q], fill=INK)
    d.rounded_rectangle([x0 * Q, y0 * Q, x1 * Q, y1 * Q], 26 * Q, fill=PALE, outline=INK, width=8 * Q)
    ix0, iy0, ix1, iy1 = x0 + 28, y0 + 34, 530, y1 - 34
    inner = (255, 190, 90) if on or o > 0.05 else (58, 50, 66)
    d.rounded_rectangle([ix0 * Q, iy0 * Q, ix1 * Q, iy1 * Q], 16 * Q, fill=inner, outline=INK, width=6 * Q)
    if on or o > 0.05: d.polygon(q_([(ix0 + 8, iy1 - 8), (ix0 + 50, iy1 - 60), (ix1 - 50, iy1 - 60), (ix1 - 8, iy1 - 8)]), fill=(226, 150, 62))
    d.ellipse([(ix0 + 70) * Q, (iy1 - 62) * Q, (ix1 - 70) * Q, (iy1 - 16) * Q], fill=(210, 224, 232) if on or o > 0.05 else (96, 92, 108), outline=INK, width=4 * Q)
    mug(d, (ix0 + ix1) / 2 - 8, iy1 - 88, 1.12)
    if o < 0.05:                                                        # closed: glass with a fine grid, handle
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(g); dg.rounded_rectangle([ix0 * Q, iy0 * Q, ix1 * Q, iy1 * Q], 16 * Q, fill=(24, 18, 34, 60 if on else 110), outline=INK, width=6 * Q)
        for x in range(ix0 + 14, ix1 - 6, 14): dg.line(q_([(x, iy0 + 6), (x, iy1 - 6)]), fill=(20, 16, 30, 70), width=2 * Q)
        for y in range(iy0 + 14, iy1 - 6, 14): dg.line(q_([(ix0 + 6, y), (ix1 - 6, y)]), fill=(20, 16, 30, 70), width=2 * Q)
        dg.polygon(q_([(ix0 + 30, iy0 + 12), (ix0 + 84, iy0 + 12), (ix0 + 44, iy0 + 120), (ix0 + 14, iy0 + 120)]), fill=(255, 255, 255, 46)); im.alpha_composite(g); d = ImageDraw.Draw(im)
        d.rounded_rectangle([536 * Q, (iy0 + 10) * Q, 552 * Q, (iy1 - 10) * Q], 8 * Q, fill=STEEL, outline=INK, width=4 * Q)
    d.rounded_rectangle([568 * Q, 84 * Q, 662 * Q, 132 * Q], 8 * Q, fill=(16, 30, 30), outline=INK, width=4 * Q); d.text((615 * Q, 108 * Q), digits, font=F("black", 34 * Q), fill=(110, 255, 150), anchor="mm")
    for j in range(9): x, y = 586 + (j % 3) * 29, 162 + (j // 3) * 34; d.rounded_rectangle([(x - 11) * Q, (y - 11) * Q, (x + 11) * Q, (y + 11) * Q], 5 * Q, fill=(190, 198, 212))
    d.rounded_rectangle([572 * Q, 270 * Q, 658 * Q, 330 * Q], 12 * Q, fill=(255, 110, 80), outline=INK, width=4 * Q)
    if o >= 0.05:                                                       # door swings towards us to the left
        a = o * 1.95; hx = x0 + 10; ex = hx + 390 * math.cos(a); g = 44 * math.sin(a)
        pts = [(hx, y0 + 10), (ex, y0 + 10 - g), (ex, y1 - 10 + g), (hx, y1 - 10)]
        d.polygon(q_(pts), fill=(206, 212, 224)); d.line(q_(pts + pts[:1]), fill=INK, width=8 * Q, joint="curve")
        m = lambda u, v: (hx + (ex - hx) * u, (y0 + 10 - g * u) * (1 - v) + (y1 - 10 + g * u) * v)
        d.polygon(q_([m(0.14, 0.14), m(0.84, 0.14), m(0.84, 0.86), m(0.14, 0.86)]), fill=(74, 66, 88), outline=INK)
    _c[key] = im; return im

def stag(flap):
    """winged stag, side view facing right; 620 x 560"""
    f = round(flap * 6) / 6; key = ("stag", f)
    if key in _c: return _c[key]
    im, d = canvas(620, 560); B, D_, L_ = (166, 104, 60), (128, 76, 44), (236, 206, 160)
    def poly(p, c, w=6): d.polygon(q_(p), fill=c); d.line(q_(p + p[:2]), fill=INK, width=w * Q, joint="curve")
    def curve(p, n=12):                                                 # closed Catmull-Rom
        o = []; N_ = len(p)
        for i in range(N_):
            a, b, c, e = p[i - 1], p[i], p[(i + 1) % N_], p[(i + 2) % N_]
            for j in range(n):
                u = j / n; o.append(tuple(0.5 * (2 * b[z] + (c[z] - a[z]) * u + (2 * a[z] - 5 * b[z] + 4 * c[z] - e[z]) * u * u + (3 * b[z] - a[z] - 3 * c[z] + e[z]) * u ** 3) for z in (0, 1)))
        return o
    def wing(c, dx):
        up = 190 * f; tip = [(250 + dx, 300), (200 + dx, 250 - up * 0.5), (120 + dx, 190 - up * 0.75), (30 + dx, 190 - up), (70 + dx, 240 - up * 0.75), (60 + dx, 262 - up * 0.55), (112 + dx, 282 - up * 0.45), (112 + dx, 306 - up * 0.3), (166 + dx, 318 - up * 0.15), (190 + dx, 345), (290 + dx, 350)]
        poly(tip, c)
        for a, b in (((240 + dx, 310), tip[3]), ((245 + dx, 318), tip[5]), ((250 + dx, 326), tip[7])): d.line(q_([a, (lerp(a[0], b[0], 0.72), lerp(a[1], b[1], 0.72))]), fill=(150, 160, 190), width=4 * Q)
    wing((196, 206, 230), 70)
    for pts in ([(210, 385), (238, 392), (214, 452), (232, 520), (212, 522), (190, 455)], [(352, 385), (378, 380), (404, 440), (388, 508), (370, 506), (380, 446)]): poly(pts, D_, 5)
    poly(curve([(196, 322), (270, 306), (350, 304), (398, 290), (430, 222), (470, 208), (478, 262), (440, 342), (400, 392), (300, 396), (214, 396), (182, 362)]), B)
    for pts in ([(232, 390), (264, 392), (250, 452), (272, 528), (250, 530), (226, 456)], [(376, 388), (408, 376), (446, 424), (440, 500), (420, 500), (420, 436)]): poly(pts, B, 5)
    poly([(196, 330), (164, 316), (178, 356)], L_, 5)
    for g in (0, 22):                                                   # antlers
        for p in ([(470 + g, 196), (452 + g, 140), (472 + g, 84), (462 + g, 44)], [(454 + g, 142), (418 + g, 108), (410 + g, 74)], [(468 + g, 100), (504 + g, 72), (508 + g, 44)]): d.line(q_(p), fill=INK, width=17 * Q, joint="curve"); d.line(q_(p), fill=L_, width=9 * Q, joint="curve")
    poly(curve([(446, 190), (488, 184), (530, 214), (566, 232), (562, 254), (516, 260), (470, 252), (444, 226)]), B)
    poly([(452, 196), (414, 178), (436, 214)], D_, 5); d.ellipse([496 * Q, 204 * Q, 512 * Q, 220 * Q], fill=INK); d.ellipse([552 * Q, 230 * Q, 570 * Q, 246 * Q], fill=INK)
    wing((240, 244, 255), 110); _c[key] = im; return im

# ---------------------------------------------------------------- drawn helpers
def outback(d, k=1.0, y=1120):
    d.rectangle([0, y, W, H], fill=A(EARTH, k)); rng = random.Random(6)
    d.line([0, y, W, y], fill=A((196, 112, 70), k), width=10)
    for _ in range(26):
        x = rng.uniform(0, W); yy = y + rng.uniform(16, 300); r = rng.uniform(8, 22)
        for g in (-1, 0, 1): d.line([x, yy, x + g * r * 0.8, yy - r], fill=A((112, 120, 62), k), width=5)
def zap(d, p0, p1, k, t, col=RED, w=14, n=9, amp=34, seed=1):
    """jagged signal bolt, re-rolled a few times per second"""
    if k <= 0: return
    rng = random.Random(seed * 100 + int(t * 9)); dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    pts = [p0] + [(p0[0] + dx * j / n + nx * rng.uniform(-amp, amp), p0[1] + dy * j / n + ny * rng.uniform(-amp, amp)) for j in range(1, n)] + [p1]
    d.line(pts, fill=A(INK, k * 0.8), width=w + 10, joint="curve"); d.line(pts, fill=A(col, k), width=w, joint="curve"); d.line(pts, fill=A((255, 230, 220), k), width=max(2, w // 3), joint="curve")
def waves(d, x, y, a0, a1, r0, r1, t, k, col=RED, n=5, w=12):
    """expanding arcs between the angles a0..a1 (degrees)"""
    for j in range(n):
        u = (t * 0.9 + j / n) % 1.0; r = lerp(r0, r1, u); d.arc([x - r, y - r, x + r, y + r], a0, a1, fill=A(col, k * (1 - u) ** 0.7 * min(1, u * 6)), width=w)
def measure(d, x0, x1, y, k, label, col=WHITE, size=52):
    c = (x0 + x1) / 2; h = (x1 - x0) / 2 * eo(k)
    d.line([c - h, y, c + h, y], fill=A(col, k), width=8)
    for g in (-1, 1): d.line([c + g * h, y - 24, c + g * h, y + 24], fill=A(col, k), width=8)
    pill_k(d, c, y, label, F("black", size), A(INK, k), col + (int(255 * k),), padx=22, h=size + 22)
def scope(d, x0, y0, x1, y1, t, k, peaks, label=None, col=LIME, amp=0.8):
    """measuring screen; peaks = [(u 0..1, height 0..1), ...]"""
    d.rounded_rectangle([x0 - 22, y0 - 22, x1 + 22, y1 + 22], 34, fill=A((196, 204, 218), k), outline=A(INK, k), width=8); d.rounded_rectangle([x0, y0, x1, y1], 18, fill=A((8, 26, 26), k), outline=A(INK, k), width=6)
    for j in range(1, 10): x = lerp(x0, x1, j / 10); d.line([x, y0 + 6, x, y1 - 6], fill=A((40, 92, 84), k * 0.7), width=2)
    for j in range(1, 5): y = lerp(y0, y1, j / 5); d.line([x0 + 6, y, x1 - 6, y], fill=A((40, 92, 84), k * 0.7), width=2)
    base = lerp(y0, y1, 0.86); pts = []; rng = random.Random(int(t * 12))
    for j in range(161):
        u = j / 160; v = rng.uniform(-0.018, 0.018) + sum(h * math.exp(-((u - p) / 0.012) ** 2) for p, h in peaks); pts.append((lerp(x0 + 10, x1 - 10, u), base - v * (y1 - y0) * amp))
    d.line(pts, fill=A(col, k), width=7, joint="curve")
    for p, h in peaks:
        if h > 0.5: d.ellipse([lerp(x0 + 10, x1 - 10, p) - 11, base - h * (y1 - y0) * amp - 11, lerp(x0 + 10, x1 - 10, p) + 11, base - h * (y1 - y0) * amp + 11], fill=A(RED, k))
    if label: txt(d, (x0 + 22, y0 + 18), label, font=F("black", 38), fill=A(WHITE, k), anchor="lt")
def ufo(d, x, y, s, k, t):
    y += 8 * math.sin(t * 5); d.pieslice([x - 60 * s, y - 70 * s, x + 60 * s, y + 50 * s], 180, 360, fill=A((150, 230, 255), k), outline=A(INK, k), width=6)
    d.ellipse([x - 24 * s, y - 56 * s, x + 24 * s, y - 4 * s], fill=A(LIME, k), outline=A(INK, k), width=4)
    for g in (-1, 1): d.ellipse([x + g * 10 * s - 6 * s, y - 38 * s, x + g * 10 * s + 6 * s, y - 20 * s], fill=A(INK, k))
    d.ellipse([x - 130 * s, y - 26 * s, x + 130 * s, y + 40 * s], fill=A((190, 120, 230), k), outline=A(INK, k), width=6)
    for j in range(5): xx = x + (j - 2) * 44 * s; d.ellipse([xx - 9 * s, y + 2 * s, xx + 9 * s, y + 20 * s], fill=A(GOLD if (int(t * 6) + j) % 2 else WHITE, k))
def burst(d, x, y, r, t, k, col=(150, 225, 255)):
    """radio flash that spreads in all directions"""
    soft_glow(d, x, y, r * 0.35, col, k)
    for j in range(16): a = j * math.pi / 8 + 0.2; L = r * (0.75 + 0.25 * math.sin(t * 21 + j * 2.1)); d.line([x, y, x + L * math.cos(a), y + L * math.sin(a)], fill=A(col, k), width=9)
    d.ellipse([x - r * 0.3, y - r * 0.3, x + r * 0.3, y + r * 0.3], fill=A(WHITE, k))

AUS = [(114, -22), (113.6, -26), (115.7, -32), (115, -34.2), (118, -35), (121, -33.9), (124, -33), (126, -32.3), (129, -31.6), (131.5, -31.5), (134, -33), (135.8, -34.8), (137.8, -33), (138, -35.5), (140, -38), (143.5, -38.8), (146.3, -39), (148, -37.9), (150, -37.3), (151.2, -34), (153, -31), (153.5, -28), (152.9, -25.5), (150.7, -23), (149, -20.5), (146.3, -19), (145.5, -15), (143.8, -14.3), (142.5, -10.8), (141.7, -14), (140.8, -17.5), (139, -17.4), (136, -15.5), (136.8, -12.2), (133, -11.5), (130.8, -12.5), (129.5, -15), (127, -14), (125, -15.5), (122.2, -18), (119, -20), (116, -20.8)]
def aus(p, cx, cy, s): return cx + (p[0] - 134) * s * 0.9, cy - (p[1] + 26) * s

# ---------------------------------------------------------------- scenes
def hook(V, im, d, t, sc):
    t1 = V.lt("hook", 1) - 0.1; u = eio((t - t1) / 0.6); outback(d)
    x, s = lerp(470, 300, u), lerp(1.02, 0.72, u); tilt = -14
    dish(im, x, 1128, s, tilt); d = ImageDraw.Draw(im, "RGBA"); fx_, fy = focus(x, 1128, s, tilt)
    if u < 0.5:
        hit = 0.5 + 0.5 * abs(math.sin(t * 5)); zap(d, (1060, 600), (fx_ + 24, fy), 1 - u * 2, t, w=18, amp=40); burst(d, fx_, fy, 70 * hit + 30, t, (1 - u * 2) * 0.9, (255, 110, 90))
        head(im, d, clamp((t + 0.15) / 0.25), "WER STÖRT HIER?", "17 Jahre lang Rätselsignale", subk=clamp((t - 0.2) / 0.3), subcol=GOLD)
    if u > 0:                                                           # searchlight finds a dark shape
        hx = lerp(1180, 770, u); sw = 40 * math.sin(t * 2.2) * (1 - eo((t - t1 - 0.8) / 0.6))
        d.polygon([(fx_, fy + 30), (hx - 180 + sw, 1128), (hx + 180 + sw, 1128)], fill=A((255, 244, 180), 0.34 * u)); put(im, house(dark=True), hx, 1010, 0.82, 0, u); d = ImageDraw.Draw(im, "RGBA")
        txt(d, (hx, 1010), "?", font=F("black", 150), fill=A(RED, u), anchor="mm"); measure(d, 300, 770, 1172, kw(V, t, "hook", 1, "100"), "100 m")
        zap(d, (hx - 70, 910), (fx_ + 40, fy + 10), 0.9 * u * (0.4 + 0.6 * (int(t * 3) % 2)), t, w=10, amp=24, seed=4)
        head(im, d, clamp((t - t1) / 0.3), "GANZ NAH!", "Der Täter sitzt nebenan", subk=clamp((t - t1 - 0.3) / 0.3), subcol=GOLD)

def jumbo(d, x, y, half, k):
    """top view, nose up; half = half the wingspan"""
    s = half / 322; P = lambda p, c: (d.polygon([(x + a * s, y + b * s) for a, b in p], fill=A(c, k)), d.line([(x + a * s, y + b * s) for a, b in p + p[:2]], fill=A(INK, k), width=6, joint="curve"))
    for g in (-1, 1):
        P([(g * 24, -90), (g * 322, 130), (g * 322, 152), (g * 24, 60)], (214, 222, 236)); P([(g * 18, 270), (g * 110, 330), (g * 110, 348), (g * 12, 330)], (214, 222, 236))
        for q in (0.36, 0.68): xx, yy = x + g * 322 * q * s, y + (-90 + 220 * q) * s; d.rounded_rectangle([xx - 13 * s, yy - 44 * s, xx + 13 * s, yy + 16 * s], 10, fill=A(STEEL, k), outline=A(INK, k), width=4)
    P([(0, -354), (18, -330), (31, -280), (32, 190), (18, 290), (0, 354), (-18, 290), (-32, 190), (-31, -280), (-18, -330)], WHITE); d.line([x, y + 250 * s, x, y + 346 * s], fill=A(ORANGE, k), width=int(14 * s))
    d.line([(x - 18 * s, y - 318 * s), (x, y - 328 * s), (x + 18 * s, y - 318 * s)], fill=A(INK, k), width=8)
def schuessel(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("schuessel", 1) - 0.1; t2 = V.lt("schuessel", 2) - 0.1
    if t < t1:
        pts = [aus(p, 440, 860, 17.5) for p in AUS]; d.polygon([(a + 10, b + 14) for a, b in pts], fill=A(INK, k * 0.5)); d.polygon(pts, fill=A((226, 150, 86), k)); d.line(pts + pts[:2], fill=A(INK, k), width=8, joint="curve")
        tx, ty = aus((146.6, -42), 440, 860, 17.5); d.polygon([(tx - 26, ty - 22), (tx + 26, ty - 22), (tx + 8, ty + 26), (tx - 8, ty + 26)], fill=A((226, 150, 86), k), outline=A(INK, k))
        kp = back(kw(V, t, "schuessel", 0, "Parkes", 0.4)); px, py = aus((148.26, -33), 440, 860, 17.5)
        if kp > 0.02:
            for j in range(3): r = 24 + 90 * ((t * 0.8 + j / 3) % 1); d.ellipse([px - r, py - r, px + r, py + r], outline=A(RED, 1 - (r - 24) / 90), width=7)
            d.ellipse([px - 15, py - 15, px + 15, py + 15], fill=RED, outline=WHITE, width=5); pill_k(d, px - 170, py - 8, "Parkes", F("black", 50), (255, 255, 255, 245), INK + (255,), h=74)
            dish(im, 890, 820, 0.46 * kp, 12 * math.sin(t * 0.9)); d = ImageDraw.Draw(im, "RGBA")
        head(im, d, k, "AUSTRALIEN", "Parkes-Teleskop", subk=kw(V, t, "schuessel", 0, "Parkes"), subcol=GOLD)
    else:
        kk = eo((t - t1) / 0.35); cx, cy, r = 455, 890, 268 * (0.85 + 0.15 * kk)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((210, 218, 230), kk), outline=A(INK, kk), width=9)
        for q in (0.8, 0.6, 0.4, 0.2): d.ellipse([cx - r * q, cy - r * q, cx + r * q, cy + r * q], outline=A((150, 160, 180), kk), width=4)
        for j in range(24): a = j * math.pi / 12; d.line([cx + r * 0.2 * math.cos(a), cy + r * 0.2 * math.sin(a), cx + r * 0.97 * math.cos(a), cy + r * 0.97 * math.sin(a)], fill=A((160, 170, 190), kk), width=3)
        kj = eio((t - t2) / 0.7)
        if kj <= 0:
            for j in range(3): a = -math.pi / 2 + j * 2 * math.pi / 3; d.line([cx, cy, cx + r * 0.75 * math.cos(a), cy + r * 0.75 * math.sin(a)], fill=A(INK, kk), width=10)
            d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=A(PALE, kk), outline=A(INK, kk), width=7)
        else: jumbo(d, cx, lerp(1500, cy - 40, kj), r, 1.0)
        measure(d, cx - r, cx + r, 1192, kw(V, t, "schuessel", 1, "64"), "64 m")
        if t < t2: head(im, d, kl(V, t, "schuessel", 1), "64 METER BREIT", "nur diese eine Schüssel", subk=kw(V, t, "schuessel", 1, "breit"), subcol=GOLD)
        else: head(im, d, clamp((t - t2) / 0.3), "WIE EIN JUMBO", "gleich breit wie seine Flügel", subk=kw(V, t, "schuessel", 2, "samt"), subcol=GOLD)

def blitz(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t2, t3 = V.lt("blitz", 2) - 0.1, V.lt("blitz", 3) - 0.1; tb = V.wt("blitz", 0, "Radioblitze")
    if t < t2 or t >= t3:
        pk = [(p, h * clamp((t - tb - j * 0.28) / 0.12)) for j, (p, h) in enumerate(((0.16, 0.8), (0.42, 0.95), (0.71, 0.7)))]
        scope(d, 80, 620, 1000, 1010, t, k, pk, "Teleskop-Daten"); t1 = V.lt("blitz", 1) - 0.1
        if t < t1: head(im, d, k, "RADIOBLITZE!", "aufgezeichnet ab 1998", subk=kw(V, t, "blitz", 0, "1998"), subcol=GOLD)
        elif t < t2:
            ks = eo((t - t1) / 0.3); cx, cy, r = 300, 1060, 100; d.rectangle([cx - 14, cy - r - 30, cx + 14, cy - r], fill=A(STEEL, ks), outline=A(INK, ks), width=5); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((250, 248, 240), ks), outline=A(INK, ks), width=12)
            u = clamp((t - t1) / 1.5) * 0.25; d.pieslice([cx - r + 16, cy - r + 16, cx + r - 16, cy + r - 16], -90, -90 + 360 * u, fill=A(RED, ks)); a = -math.pi / 2 + 2 * math.pi * u; d.line([cx, cy, cx + 74 * math.cos(a), cy + 74 * math.sin(a)], fill=A(INK, ks), width=9)
            head(im, d, clamp((t - t1) / 0.3), "SO KURZ!", "kürzer als 1 Sekunde", subk=kw(V, t, "blitz", 1, "1"), subcol=RED)
        else:
            ku = back(clamp((t - t3) / 0.4)); ufo(d, 330 + 14 * math.sin(t * 2), 1075, 0.95 * ku, clamp(ku), t); head(im, d, clamp((t - t3) / 0.25), "ALIENS?!", "sagt Oxi", subk=clamp((t - t3 - 0.2) / 0.3))
    else:
        kk = eo((t - t2) / 0.35)
        for j in range(9):                                              # archive shelf
            x = 110 + j * 84; h = 330 + 24 * ((j * 7) % 3); on = j == 5; y1 = 1120
            d.rounded_rectangle([x, y1 - h, x + 74, y1], 8, fill=A([(196, 96, 80), (90, 140, 170), (220, 180, 96), (120, 160, 110)][j % 4], kk), outline=A(INK, kk), width=6); d.rounded_rectangle([x + 12, y1 - h + 34, x + 62, y1 - h + 150], 6, fill=A((250, 246, 232), kk), outline=A(INK, kk), width=3)
            lab = Image.new("RGBA", (116, 50), (0, 0, 0, 0)); ImageDraw.Draw(lab).text((58, 25), str(1998 + j), font=F("black", 36), fill=INK, anchor="mm"); paste_c(im, lab.rotate(90, expand=True), x + 37, y1 - h + 92, kk)
        d = ImageDraw.Draw(im, "RGBA"); d.rectangle([80, 1120, 900, 1146], fill=A((110, 70, 44), kk), outline=A(INK, kk), width=5)
        mx = lerp(860, 225, eio((t - t2 - 0.1) / 1.3)); my = 870 + 18 * math.sin(t * 3); d.ellipse([mx - 120, my - 120, mx + 120, my + 120], fill=A((190, 230, 255), 0.28 * kk)); magnifier(d, mx, my, 120, kk)
        kz = clamp((t - t2 - 1.3) / 0.3); zap(d, (mx - 80, my), (mx + 80, my), kz, t, w=12, amp=40, n=7)
        head(im, d, clamp((t - t2) / 0.3), "ERST JAHRE SPÄTER", "im Datenarchiv entdeckt", subk=kw(V, t, "blitz", 2, "fallen"), subcol=GOLD)

def hirsch(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("hirsch", 1) - 0.1
    if t < t1:
        fl = max(0, math.sin((t - sc["start"]) * 7)) ** 3
        for x0, sd in ((330, 2), (640, 5)): zap(d, (x0, 850), (x0 + 30, 1170), k, t, (255, 232, 120), 16, 6, 60, sd)
        for dx, dy, r in ((-210, 40, 120), (-90, -40, 160), (80, -50, 175), (220, 30, 130), (0, 60, 150)): d.ellipse([480 + dx - r - 6, 760 + dy - r * 0.8 - 6, 480 + dx + r + 6, 760 + dy + r * 0.8 + 6], fill=A(INK, k))
        for dx, dy, r in ((-210, 40, 120), (-90, -40, 160), (80, -50, 175), (220, 30, 130), (0, 60, 150)): d.ellipse([480 + dx - r, 760 + dy - r * 0.8, 480 + dx + r, 760 + dy + r * 0.8], fill=A(lerpc((112, 120, 146), (220, 224, 240), fl * 0.6), k))
        txt(d, (480, 765), "?", font=F("black", 230), fill=A(WHITE, k), anchor="mm"); ks = kw(V, t, "hirsch", 0, "Kein", 0.3)
        if ks > 0: stamp(im, "KEIN BEWEIS", RED, 480, 1010, ks, rot=-6, size=88)
        head(im, d, k, "GEWITTER?", "Nur eine Vermutung", subk=kw(V, t, "hirsch", 0, "Gewitter"), subcol=GOLD)
    else:
        kk = eo((t - t1) / 0.4); x, y = lerp(-100, 455, kk), 860 + 22 * math.sin(t * 2.4)
        for j, (cx, cy) in enumerate(((180, 1090), (560, 1140), (860, 700))):
            cx += 14 * math.sin(t * 0.5 + j)
            for dx, r in ((-70, 46), (0, 64), (70, 48)): d.ellipse([cx + dx - r, cy - r * 0.8, cx + dx + r, cy + r * 0.8], fill=A(WHITE, 0.5 * kk))
        put(im, stag(0.5 + 0.5 * math.sin(t * 6)), x, y, 1.08, 4 * math.sin(t * 1.4), kk); d = ImageDraw.Draw(im, "RGBA")
        head(im, d, clamp((t - t1) / 0.3), "PERYTONE", "Hirsch mit Flügeln", subk=kl(V, t, "hirsch", 2), subcol=CREAM)

def uhr(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("uhr", 1) - 0.1; noon = eo((t - t1) / 0.4)
    x0, x1, y = 90, 830, 1120; X = lambda h: lerp(x0, x1, h / 24)
    h_ = lerp(6, 12, eio((t - sc["start"]) / (t1 - sc["start"] + 0.3)))
    for hh in np.linspace(6, 18, 25): d.ellipse([X(hh) - 4, 1000 - 350 * math.sin((hh - 6) / 12 * math.pi) - 4, X(hh) + 4, 1000 - 350 * math.sin((hh - 6) / 12 * math.pi) + 4], fill=A(WHITE, 0.6 * k))
    sy = 1000 - 350 * math.sin((h_ - 6) / 12 * math.pi); soft_glow(d, X(h_), sy, 62, (255, 230, 120), k); d.ellipse([X(h_) - 58, sy - 58, X(h_) + 58, sy + 58], fill=A((255, 214, 70), k), outline=A((255, 150, 40), k), width=7)
    d.rounded_rectangle([x0 - 24, 800, x1 + 24, 1180], 30, fill=A((16, 26, 52), 0.86 * k))
    d.rectangle([X(9), 816, X(17), y], fill=A(GOLD, 0.16 * k))
    for hh in range(24):                                                # schematic: more in the daytime, peak around noon
        v = 0.08 + (0.45 if 9 <= hh < 17 else 0) + 0.45 * math.exp(-((hh - 12) / 1.5) ** 2); g = eo((t - sc["start"] - 0.2 - hh * 0.03) / 0.4); hot = 11 <= hh <= 12
        d.rounded_rectangle([X(hh) + 3, y - 255 * v * g, X(hh + 1) - 3, y], 6, fill=A(lerpc(CYAN, RED, noon) if hot else lerpc(CYAN, (70, 110, 140), noon), k))
    for hh in (0, 6, 12, 18, 24): txt(d, (X(hh), y + 30), f"{hh}", font=F("black", 36), fill=A(GOLD if hh == 12 else WHITE, k), anchor="mm")
    txt(d, (x0 - 4, 822), "Schema", font=F("bold", 32), fill=A(WHITE, 0.75 * k), anchor="lt"); txt(d, (x1 + 4, 822), "Uhrzeit", font=F("bold", 32), fill=A(WHITE, 0.75 * k), anchor="rt")
    if t < t1: head(im, d, k, "MEIST TAGSÜBER", "nachts viel seltener", subk=kw(V, t, "uhr", 0, "tagsüber"), subcol=CREAM)
    else: head(im, d, clamp((t - t1) / 0.3), "MITTAGSZEIT!", "da häufen sie sich", subk=kw(V, t, "uhr", 1, "Mittagszeit"), subcol=CREAM)

def jagd(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1, t2 = V.lt("jagd", 1) - 0.1, V.lt("jagd", 2) - 0.1
    if t < t1:
        x, y = 440, lerp(1300, 860, k); P = canvas(540, 600) if "poster" not in _c else None
        if P:
            im_, dp = P; dp.rectangle([8 * Q, 8 * Q, 532 * Q, 592 * Q], fill=(244, 226, 184), outline=INK, width=7 * Q)
            dp.text((270 * Q, 76 * Q), "GESUCHT", font=F("black", 92 * Q), fill=(140, 40, 30), anchor="mm"); dp.rectangle([100 * Q, 136 * Q, 440 * Q, 450 * Q], fill=(206, 182, 136), outline=INK, width=5 * Q)
            dp.polygon(q_([(300, 170), (200, 310), (262, 310), (232, 425), (346, 268), (280, 268), (330, 170)]), fill=INK); dp.text((372 * Q, 390 * Q), "?", font=F("black", 90 * Q), fill=(140, 40, 30), anchor="mm")
            dp.text((270 * Q, 498 * Q), "Der Signal-Störer", font=F("black", 48 * Q), fill=INK, anchor="mm"); dp.text((270 * Q, 550 * Q), "1998 bis heute", font=F("bold", 36 * Q), fill=(90, 70, 50), anchor="mm")
            for a, b in ((30, 30), (510, 30)): dp.ellipse([(a - 10) * Q, (b - 10) * Q, (a + 10) * Q, (b + 10) * Q], fill=(200, 50, 40), outline=INK, width=3 * Q)
            _c["poster"] = im_
        put(im, _c["poster"], x, y, 1.0, 2.5 * math.sin(t * 1.5), k); d = ImageDraw.Draw(im, "RGBA")
        head(im, d, kl(V, t, "jagd"), "2015: DIE JAGD", "Emily Petroff und ihr Team", subk=kw(V, t, "jagd", 0, "Emily"), subcol=GOLD)
    elif t < t2:
        kk = eo((t - t1) / 0.35); cx, cy, r = 455, 1090, 370; g = eio((t - V.wt("jagd", 1, "funkt")) / 1.5); v = lerp(0.6, 2.5, g) + 0.03 * math.sin(t * 17); ang = lambda f: math.pi + math.pi * (f - 0.5) / 3.5
        d.rounded_rectangle([cx - r - 40, cy - r - 46, cx + r + 40, cy + 84], 50, fill=A((206, 212, 224), kk), outline=A(INK, kk), width=9); d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=A((16, 30, 40), kk), outline=A(INK, kk), width=7)
        d.arc([cx - r + 34, cy - r + 34, cx + r - 34, cy + r - 34], math.degrees(ang(2.3)), math.degrees(ang(2.6)), fill=A(RED, kk * (0.45 + 0.55 * g)), width=42)
        for j in range(8):
            f = 0.5 + j * 0.5; a = ang(f); d.line([cx + (r - 10) * math.cos(a), cy + (r - 10) * math.sin(a), cx + (r - 44) * math.cos(a), cy + (r - 44) * math.sin(a)], fill=A(WHITE, kk), width=7)
            if 0 < j < 7: txt(d, (cx + (r - 84) * math.cos(a), cy + (r - 84) * math.sin(a)), f"{f:.1f}".replace(".", ","), font=F("black", 36), fill=A(GOLD if f == 2.5 else WHITE, kk), anchor="mm")
        a = ang(v); d.line([cx, cy, cx + (r - 118) * math.cos(a), cy + (r - 118) * math.sin(a)], fill=A(ORANGE, kk), width=14); d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=A(STEEL, kk), outline=A(INK, kk), width=6); txt(d, (cx, cy + 54), "Gigahertz", font=F("black", 40), fill=A(INK, kk), anchor="mm")
        head(im, d, clamp((t - t1) / 0.3), "EINE SPUR!", "rund 2,5 Gigahertz", subk=kw(V, t, "jagd", 1, "2"), subcol=RED)
    else:
        kk = back(clamp((t - t2) / 0.4)); soft_glow(d, 455, 870, 230, (255, 200, 110), 0.8 * clamp(kk)); put(im, oven(0, True, "0:20"), 420, 870, 1.12 * kk, 1.5 * math.sin(t * 22), clamp(kk)); d = ImageDraw.Draw(im, "RGBA")
        head(im, d, clamp((t - t2) / 0.3), "EINE MIKROWELLE!", "funkt genau in diesem Bereich", subk=kw(V, t, "jagd", 2, "Mikrowelle"), subcol=GOLD)

def test(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1, t2, t3 = V.lt("test", 1) - 0.05, V.wt("test", 2, "Tür") - 0.1, V.wt("test", 3, "Boom") - 0.05
    tn = V.wt("test", 1, "Nichts"); tp = V.wt("test", 1, "piept"); o = eo((t - t2) / 0.35); on = t < tp or tn + 0.4 < t < t2 + 0.1
    left = max(0, int(math.ceil(tp - t))) if t < tp else (max(1, 9 - int((t - tn) * 2.2)) if t > tn + 0.4 else 0); digits = f"0:{left:02d}" if t < t2 else "0:04"
    d.rectangle([0, 862, W, 884], fill=A((170, 116, 80), k), outline=A(INK, k), width=5)
    put(im, oven(o, on, digits), 455 + (2 * math.sin(t * 40) if on else 0), 718, 0.88, 0, k); d = ImageDraw.Draw(im, "RGBA")
    if o > 0: waves(d, 470, 735, -38, 32, 250, 620, t, o, RED, 5, 14); waves(d, 470, 735, 150, 215, 320, 560, t, o * 0.8, RED, 4, 14)
    if tp <= t < tn + 0.2:
        for g in (-1, 1): d.arc([700 - 30, 590 - 40, 700 + 50 + 20 * ((t * 4) % 1), 590 + 40], -50, 50, fill=A(GOLD, 1), width=8)
    h = clamp((t - t3) / 0.12); scope(d, 80, 930, 790, 1165, t, k, [(0.55, 0.95 * h)] if h > 0 else [], "Teleskop", amp=0.72)
    if tn <= t < V.lt("test", 2) - 0.05: stamp(im, "NICHTS!", CYAN, 470, 1060, clamp((t - tn) / 0.25), rot=-5, size=80)
    if h > 0: burst(d, 80 + 10 + 0.55 * 690, 930 + 235 * 0.2, 46 * back(h), t, 1, (255, 120, 90))
    if t < t1: head(im, d, k, "DER KÜCHENTEST", "Tasse Wasser, Tür zu, Start", subk=kw(V, t, "test", 0, "Küchen"), subcol=GOLD)
    elif t < V.lt("test", 2) - 0.05: head(im, d, clamp((t - t1) / 0.3), "SIE LÄUFT …", "und das Teleskop bleibt still", subk=kw(V, t, "test", 1, "Nichts"), subcol=CYAN)
    elif t < t3: head(im, d, clamp((t - V.lt("test", 2) + 0.05) / 0.3), "TÜR ZU FRÜH AUF!", "bevor sie fertig ist", subk=kw(V, t, "test", 2, "früh"), subcol=GOLD)
    else: head(im, d, clamp((t - t3) / 0.2), "BOOM!", "Das Rätselsignal ist da!", subk=kw(V, t, "test", 3, "Das"), subcol=GOLD)

def welle(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("welle", 1) - 0.1; hit = eo((t - t1 - 0.2) / 0.4); t2 = V.lt("welle", 2) - 0.1
    outback(d, k); put(im, house(), 225, 1010, 0.8, 0, k); dish(im, 775, 1128, 0.74, 24, k); d = ImageDraw.Draw(im, "RGBA"); fx_, fy = focus(775, 1128, 0.74, 24)
    ks = eo((t - V.wt("welle", 0, "entwischen")) / 0.3); wx, wy = 262, 1035; L = math.hypot(fx_ - wx, fy - wy); a = math.degrees(math.atan2(fy - wy, fx_ - wx))
    if ks > 0 and t < t2: waves(d, wx, wy, a - 26, a + 26, 60, L, t, ks, RED, 7, 13)
    if hit > 0 and t < t2: burst(d, fx_, fy, 80 * hit + 14 * math.sin(t * 18), t, hit, (255, 120, 90))
    measure(d, 225, 775, 1172, eo((t - sc["start"] - 0.3) / 0.4) * (1 - eo((t - t2) / 0.2)), "100 m")
    if t < t1: head(im, d, k, "ERWISCHT!", "Radiowellen entwischen kurz", subk=ks, subcol=GOLD)
    elif t < t2: head(im, d, clamp((t - t1) / 0.3), "VOLLTREFFER", "Das Teleskop hört alles", subk=kw(V, t, "welle", 1, "hört"), subcol=GOLD)
    else:
        head(im, d, clamp((t - t2) / 0.25), "TÄTER GEFUNDEN", "der Hunger!", subk=clamp((t - t2 - 0.3) / 0.3), subcol=GOLD)

def soup(d, x, y, s, k, t):
    for j in range(3): pts = [(x + (j - 1) * 34 * s + 9 * s * math.sin(yy / 13 + t * 5 + j), y - 34 * s - yy * s) for yy in range(0, 70, 5)]; d.line(pts, fill=A(WHITE, 0.7 * k), width=int(8 * s), joint="curve")
    d.pieslice([x - 90 * s, y - 100 * s, x + 90 * s, y + 80 * s], 0, 180, fill=A((90, 190, 220), k), outline=A(INK, k), width=6); d.ellipse([x - 90 * s, y - 34 * s, x + 90 * s, y + 14 * s], fill=A((230, 110, 50), k), outline=A(INK, k), width=6)
    for dx, dy, c in ((-40, -12, LIME), (10, -4, GOLD), (44, -14, LIME)): d.ellipse([x + (dx - 9) * s, y + (dy - 6) * s, x + (dx + 9) * s, y + (dy + 6) * s], fill=A(c, k))

def echt(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1, t2 = V.lt("echt", 1) - 0.1, V.lt("echt", 2) - 0.1
    if t < t2:
        gx, gy = 400, 820; galaxy(d, gx, gy, 340, t, k, flat=0.5, n=1000, rot=0.15); bx, by = gx + 170, gy - 60; kb = kw(V, t, "echt", 0, "Blitze", 0.2); tb = V.wt("echt", 0, "Blitze")
        if kb > 0:
            for j in range(4):                                          # the flash spreads in all directions
                r = ((t - tb) * 190 + j * 110) % 620
                if r < (t - tb) * 420: d.ellipse([bx - r, by - r * 0.8, bx + r, by + r * 0.8], outline=A((150, 225, 255), 0.85 * (1 - r / 620)), width=8)
            burst(d, bx, by, 80 + 20 * math.sin(t * 15), t, kb)
        if t > t1: ke = eo((t - t1) / 0.4); paste_c(im, earthp(70, 0.2 + t * 0.03), 160, 1120, ke); d = ImageDraw.Draw(im, "RGBA"); txt(d, (262, 1120), "Erde", font=F("black", 44), fill=A(WHITE, ke), anchor="lm")
        if t < t1: head(im, d, k, "DIE GIBT ES WIRKLICH", "echte Radioblitze", subk=kb, subcol=CYAN)
        else: head(im, d, clamp((t - t1) / 0.3), "VON WEIT DRAUSSEN", "aus fernen Galaxien", subk=kw(V, t, "echt", 1, "Galaxien"), subcol=CYAN)
    else:
        kk = eo((t - t2) / 0.35); ks = eo((t - V.wt("echt", 3, "Sonne")) / 0.35); kd = t - V.wt("echt", 3, "3") + 0.15
        burst(d, 250, 830, 150 + 18 * math.sin(t * 14), t, kk); txt(d, (250, 1040), "1 Blitz", font=F("black", 58), fill=A(CYAN, kk), anchor="mm"); txt(d, (250, 1100), "1/1000 Sekunde", font=F("black", 33), fill=A(WHITE, kk), anchor="mm")
        if ks > 0:
            txt(d, (495, 830), "=", font=F("black", 150), fill=A(WHITE, ks), anchor="mm"); soft_glow(d, 745, 740, 100, (255, 190, 70), ks); d.ellipse([635, 630, 855, 850], fill=A((255, 206, 64), ks), outline=A((255, 140, 40), ks), width=8)
            for j in range(12): a = j * math.pi / 6 + t * 0.4; d.line([745 + 124 * math.cos(a), 740 + 124 * math.sin(a), 745 + 156 * math.cos(a), 740 + 156 * math.sin(a)], fill=A((255, 180, 60), ks), width=12)
        for j in range(3):
            q = back(clamp((kd - j * 0.14) / 0.3))
            if kd - j * 0.14 > 0: x, y, w = 605 + j * 140, 1010, 60 * q; d.rounded_rectangle([x - w, y - 66 * q, x + w, y + 66 * q], 14, fill=(250, 248, 240), outline=INK, width=6); d.rectangle([x - w + 4, y - 62 * q, x + w - 4, y - 28 * q], fill=(230, 70, 60)); txt(d, (x, y + 18), str(j + 1), font=F("black", max(10, int(70 * q))), fill=INK + (255,), anchor="mm")
        if kd > 0.4: txt(d, (745, 1110), "Tage Sonnenenergie", font=F("black", 42), fill=A(GOLD, clamp((kd - 0.4) / 0.2)), anchor="mm")
        head(im, d, clamp((t - t2) / 0.3), "UNFASSBAR STARK", "manche Blitze schaffen das", subk=kw(V, t, "echt", 2, "Energie"), subcol=CYAN)

def end(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); to = V.wt("end", 0, "früh"); u = t - V.lt("end"); o = eo((t - to) / 0.35); n = max(1, 4 - int(u / 0.5)) if t < to else 1
    d.rectangle([0, 1112, W, 1136], fill=A((170, 116, 80), k), outline=A(INK, k), width=5); put(im, oven(o, t < to, f"0:{n:02d}"), 425, 915, 1.14, 1.2 * math.sin(t * 30) if t < to else 0, k); d = ImageDraw.Draw(im, "RGBA")
    if o > 0: waves(d, 440, 930, -42, 30, 380, 640, t, 0.8 * o, RED, 4, 14)
    end_cta(V, im, d, t, "ZU FRÜH AUF?", "Schreib es!", "JA oder NEIN?")

DRAW = dict(hook=hook, schuessel=schuessel, blitz=blitz, hirsch=hirsch, uhr=uhr, jagd=jagd, test=test, welle=welle, echt=echt, end=end)

def sfx(V, fx):
    story_sfx(V, fx); W_ = V.wt
    for j in range(5): fx.crackles(0.1 + j * 0.6, 0.4 + j * 0.6, 22, 0.07)
    fx.impact(V.lt("hook", 1), 0.5); fx.ding(W_("schuessel", 0, "Parkes"), 1568, 0.12); fx.rumble(V.lt("schuessel", 2) - 0.2, 1.8, 0.35)
    tb = W_("blitz", 0, "Radioblitze")
    for j in range(3): fx.beep(tb + j * 0.28, 1300, 0.1, 0.05)
    for j in range(5): fx.tick(V.lt("blitz", 1) + j * 0.26, 0.08)
    fx.rise(V.lt("blitz", 3) - 0.1, 1.4, 400, 1200, 0.05); fx.crack(V.lt("hirsch") - 0.3, 0.2); fx.rumble(V.lt("hirsch"), 1.8, 0.16); fx.impact(W_("hirsch", 0, "Kein"), 0.5); fx.chime(V.lt("hirsch", 1) - 0.1)
    fx.ding(V.lt("uhr", 1), 1046, 0.16); fx.ding(V.lt("uhr", 1) + 0.35, 1046, 0.12); fx.impact(V.lt("jagd"), 0.45); fx.rise(W_("jagd", 1, "funkt"), 1.5, 250, 700, 0.05); fx.ding(V.lt("jagd", 2) - 0.1, 1568, 0.14)
    fx.drone(V.lt("test"), W_("test", 1, "piept") - V.lt("test"), 120, 0.05)
    for j in range(3): fx.beep(W_("test", 1, "piept") + j * 0.16, 1900, 0.09, 0.05)
    fx.buzzer(W_("test", 1, "Nichts") + 0.1, 0.05); fx.pop(W_("test", 2, "Tür"), 500, 0.3); fx.impact(W_("test", 3, "Boom"), 0.95); fx.crackles(W_("test", 3, "Boom"), W_("test", 3, "Boom") + 0.8, 40, 0.08)
    fx.rise(W_("welle", 0, "entwischen"), 1.2, 300, 900, 0.05); fx.impact(V.lt("welle", 1) + 0.1, 0.5); fx.boing(V.lt("welle", 2) - 0.1, 0.12)
    fx.impact(W_("echt", 0, "Blitze"), 0.6); fx.drone(V.lt("echt", 1), 2.0, 82, 0.05); fx.impact(V.lt("echt", 2), 0.5)
    for j in range(3): fx.pop(W_("echt", 3, "3") - 0.1 + j * 0.14, 700 + 120 * j, 0.16)
    fx.drone(V.lt("end"), 1.3, 120, 0.05); fx.pop(W_("end", 0, "früh"), 500, 0.3)

# Oxi: (x, y, size, flip); glides between spots
def spot(V, t):
    k = V.at(t)["key"]
    if k == "hook": return (900, 1010, 0.62, True) if t < V.lt("hook", 1) - 0.1 else (960, 720, 0.44, True)
    if k == "schuessel": return (905, 1040, 0.56, True) if t < V.lt("schuessel", 1) - 0.1 else (905, 1020, 0.62, True)
    if k == "blitz": return (890, 1085, 0.48, True) if t < V.lt("blitz", 2) - 0.1 else (955, 1060, 0.46, True) if t < V.lt("blitz", 3) - 0.1 else (800, 1040, 0.66, True)
    if k == "jagd": return (900, 1010, 0.62, True) if t < V.lt("jagd", 1) - 0.1 else (955, 1060, 0.46, True) if t < V.lt("jagd", 2) - 0.1 else (915, 1060, 0.5, True)
    if k == "welle": return (500, 1010, 0.4, False) if t < V.lt("welle", 2) - 0.1 else (500, 930, 0.74, False)
    if k == "echt": return (900, 1060, 0.52, True) if t < V.lt("echt", 2) - 0.1 else (455, 1065, 0.36, False)
    return dict(hirsch=(920, 1050, 0.52, True), uhr=(960, 1070, 0.5, True), test=(935, 1040, 0.52, True), end=(930, 1010, 0.56, True))[k]
def post(V, im, t, i):
    x = y = s = 0.0; n = 8
    for j in range(n): a, b, c, fl = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n
    fl = spot(V, t)[3]
    if t < 0.4: x += 300 * (1 - eo(t / 0.4))
    pose, face = _auto(V, t)
    if V.wt("test", 3, "Boom") < t < V.S("test")["end"]: pose, face = "shock", "wow"
    ts = V.lt("welle", 2) - 0.1
    out = draw_on(im, x, y, s, pose, face, t, fl)
    if ts < t < V.S("welle")["end"]: d = ImageDraw.Draw(out, "RGBA"); soup(d, 500, 1080, 1.05, eo((t - ts) / 0.3), t)
    return out
