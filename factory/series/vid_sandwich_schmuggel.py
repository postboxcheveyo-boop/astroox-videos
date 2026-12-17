"""Das geschmuggelte Sandwich im All (Fabrik-Short 3, Helmut + Oxi): Gemini 3, 1965"""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((5, 8, 26), (26, 22, 60)), "saal": ((48, 24, 20), (104, 58, 36)), "kapsel": ((18, 32, 42), (44, 74, 84)),
          "kueche": ((20, 44, 70), (52, 92, 120)), "orbit": ((6, 20, 52), (24, 62, 116)), "start": ((24, 52, 110), (222, 140, 92))}
STAR_WEIGHT = {"space": 1.0, "orbit": 0.8}
MUSIC = dict(root=52, bpm=104, seed=1965, minor=False)
def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "start": return "start" if t < V.lt("start", 1) - 0.1 else "kapsel"
    if k == "kruemel": return "kueche" if t < V.lt("kruemel", 2) - 0.1 else "kapsel"
    if k == "shuttle": return "start" if t < V.lt("shuttle", 2) - 0.1 else "orbit"
    return {"hook": "saal", "biss": "kapsel", "weg": "kapsel", "kongress": "saal", "tortilla": "orbit"}.get(k, "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass
INK, SKIN, CRUST, BREAD, MEAT, MUST = (20, 16, 30), (255, 208, 170), (132, 78, 38), (206, 152, 92), (206, 84, 86), (246, 196, 64)
SUIT, GREY, STEEL = (232, 234, 240), (160, 168, 184), (112, 124, 142)
Q = 3

# ---------------------------------------------------------------- sprites (drawn 3x, cached)
_c = {}
def sandwich(bite=False):
    """corned beef on rye, seen from the front; 420 x 260"""
    if bite in _c: return _c[bite]
    im = Image.new("RGBA", (420 * Q, 260 * Q), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def slab(x0, y0, x1, y1, r, c, w=6): d.rounded_rectangle([x0 * Q, y0 * Q, x1 * Q, y1 * Q], r * Q, fill=c, outline=INK, width=w * Q)
    slab(24, 168, 396, 232, 24, CRUST); d.rounded_rectangle([36 * Q, 176 * Q, 384 * Q, 208 * Q], 14 * Q, fill=BREAD)
    for j in range(3):
        pts = [(18 * Q, (126 + j * 16) * Q)]
        for x in range(18, 404, 6): pts.append((x * Q, (128 + j * 16 + 7 * math.sin(x / 13 + j * 2)) * Q))
        pts += [(402 * Q, (156 + j * 10) * Q), (18 * Q, (156 + j * 10) * Q)]
        d.polygon(pts, fill=lerpc(MEAT, (236, 132, 124), j * 0.35)); d.line(pts[:-2], fill=INK if j == 0 else (160, 52, 60), width=(5 if j == 0 else 3) * Q, joint="curve")
    pts = [(x * Q, (122 + 5 * math.sin(x / 19)) * Q) for x in range(40, 384, 4)]
    d.line(pts, fill=MUST, width=12 * Q, joint="curve")
    for x in (110, 250, 330): d.ellipse([(x - 9) * Q, 118 * Q, (x + 9) * Q, 152 * Q], fill=MUST)
    d.pieslice([24 * Q, 26 * Q, 396 * Q, 210 * Q], 180, 360, fill=CRUST, outline=INK, width=6 * Q); d.rectangle([27 * Q, 114 * Q, 393 * Q, 121 * Q], fill=BREAD); d.line([24 * Q, 121 * Q, 396 * Q, 121 * Q], fill=INK, width=4 * Q)
    d.arc([60 * Q, 46 * Q, 330 * Q, 190 * Q], 200, 262, fill=(196, 134, 80), width=10 * Q)
    rng = random.Random(8)
    for _ in range(26):
        a = rng.uniform(math.pi * 1.08, math.pi * 1.92); q = rng.uniform(0.3, 0.88); x, y = 210 + 178 * q * math.cos(a), 116 + 84 * q * math.sin(a)
        d.ellipse([(x - 4) * Q, (y - 2) * Q, (x + 4) * Q, (y + 2) * Q], fill=(88, 50, 26))
    if bite:
        m = im.getchannel("A"); dm = ImageDraw.Draw(m)
        for x, y, r in ((404, 86, 46), (372, 138, 40), (398, 196, 48)): dm.ellipse([(x - r) * Q, (y - r) * Q, (x + r) * Q, (y + r) * Q], fill=0)
        im.putalpha(m)
    _c[bite] = im; return im
def put(im, spr, x, y, s=1.0, rot=0.0, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    spr = spr.resize((max(2, int(spr.width * s / Q)), max(2, int(spr.height * s / Q))), Image.LANCZOS)
    if rot: spr = spr.rotate(rot, expand=True, resample=Image.BICUBIC)
    paste_c(im, spr, x, y, a)

def crew(name, mouth="smile", look=0):
    """astronaut bust, helmet open; 300 x 330"""
    key = (name, mouth, look)
    if key in _c: return _c[key]
    im = Image.new("RGBA", (300 * Q, 330 * Q), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    E = lambda x, y, r, c, w=0: d.ellipse([(x - r) * Q, (y - r) * Q, (x + r) * Q, (y + r) * Q], fill=c, outline=INK if w else None, width=w * Q)
    d.rounded_rectangle([24 * Q, 222 * Q, 276 * Q, 400 * Q], 60 * Q, fill=SUIT, outline=INK, width=6 * Q)
    d.rounded_rectangle([86 * Q, 214 * Q, 214 * Q, 246 * Q], 14 * Q, fill=GREY, outline=INK, width=5 * Q)
    d.rounded_rectangle([88 * Q, 268 * Q, 212 * Q, 304 * Q], 8 * Q, fill=(50, 70, 120)); d.text((150 * Q, 286 * Q), name, font=F("black", 25 * Q), fill=WHITE, anchor="mm")
    E(150, 122, 112, SUIT, 6); E(150, 128, 84, (46, 58, 84), 5); E(150, 134, 68, SKIN)
    hair = (94, 58, 36) if name == "YOUNG" else (60, 44, 36)
    d.pieslice([82 * Q, 66 * Q, 218 * Q, 202 * Q], 200, 340, fill=hair)
    for s in (-1, 1):
        x = 150 + s * 25; E(x, 128, 12, WHITE); E(x + look * 5, 129, 6, INK)
        d.line([(x - 12) * Q, 107 * Q, (x + 12) * Q, (103 if s * look >= 0 else 110) * Q], fill=hair, width=5 * Q)
    if mouth == "smile": d.arc([124 * Q, 138 * Q, 176 * Q, 176 * Q], 20, 160, fill=INK, width=5 * Q)
    elif mouth == "open": d.ellipse([130 * Q, 150 * Q, 170 * Q, 186 * Q], fill=(120, 30, 40), outline=INK, width=4 * Q)
    elif mouth == "chew": d.ellipse([160 * Q, 144 * Q, 202 * Q, 180 * Q], fill=lerpc(SKIN, (250, 130, 110), 0.4)); d.line([134 * Q, 168 * Q, 164 * Q, 164 * Q], fill=INK, width=5 * Q)
    _c[key] = im; return im

def crumb(d, x, y, r, a, k, seed=0):
    rng = random.Random(seed); pts = [(x + r * rng.uniform(0.7, 1.15) * math.cos(a + j * math.pi / 3), y + r * rng.uniform(0.7, 1.15) * math.sin(a + j * math.pi / 3)) for j in range(6)]
    d.polygon(pts, fill=A((218, 164, 100) if seed % 3 else (156, 98, 52), k), outline=A(INK, k))
def drift(d, x, y, t, k, n=26, R=260, r=15, seed=3, sy=0.75):
    """crumbs leave (x, y), slow down and keep floating: no gravity"""
    if t <= 0: return
    rng = random.Random(seed)
    for j in range(n):
        a, sp = rng.uniform(0, 6.283), rng.uniform(0.35, 1.0); u = 1 - math.exp(-t * rng.uniform(0.7, 1.5))
        px = x + R * sp * u * math.cos(a) + 12 * math.sin(t * 0.9 + j); py = y + R * sp * sy * u * math.sin(a) + 10 * math.cos(t * 0.8 + j * 2)
        crumb(d, px, py, r * rng.uniform(0.5, 1.1), t * rng.uniform(-1.5, 1.5), k * clamp(t * 6), j + seed)

# ---------------------------------------------------------------- scenes
def hook(V, im, d, t, sc):
    tk = V.wt("hook", 0, "USKongress"); t1 = V.lt("hook", 1) - 0.1
    for j in range(7): d.polygon([(540 - 40, 520), (540 + 40, 520), (540 + 420, 1060), (540 - 420, 1060)], fill=A((255, 226, 160), 0.035 + 0.002 * j))
    d.ellipse([140, 1000, 940, 1120], fill=(84, 44, 26), outline=INK, width=7); d.ellipse([170, 1000, 910, 1088], fill=(150, 88, 50))     # witness stand
    d.ellipse([270, 985, 810, 1065], fill=(244, 242, 234), outline=INK, width=6); d.ellipse([330, 998, 750, 1050], fill=(222, 220, 212))
    s = 1.35 * (0.82 + 0.18 * back(clamp((t + 0.12) / 0.35))); wob = 2.5 * math.sin(t * 34) * clamp((t - t1) / 0.3)
    put(im, sandwich(), 540 + wob, 872, s, 1.5 * math.sin(t * 2))
    d = ImageDraw.Draw(im, "RGBA")
    if t < t1:
        kt = eo((t - 0.5) / 0.4)                                        # evidence tag
        if kt > 0:
            x, y = 815, lerp(560, 690, kt); d.line([(700, 800), (x - 70, y - 4)], fill=A((240, 240, 240), kt), width=5)
            d.rounded_rectangle([x - 130, y - 62, x + 130, y + 62], 18, fill=A((250, 244, 224), kt), outline=A(INK, kt), width=6)
            txt(d, (x, y - 22), "BEWEIS", font=F("black", 44), fill=A(INK, kt), anchor="mm"); txt(d, (x, y + 26), "Nr. 1", font=F("black", 42), fill=A(RED, kt), anchor="mm")
        kk = clamp((t - tk) / 0.3)
        if kk > 0: stamp(im, "US-KONGRESS", RED, 440, 1110, kk, rot=-5, size=76)
        head(im, d, clamp((t + 0.15) / 0.25), "NASA IN NÖTEN", "wegen dieses Sandwichs", subk=clamp((t - 0.2) / 0.3))
    else:
        drift(d, 540, 850, t - t1, 1, 30, 430, 17, 5, 0.5)
        head(im, d, clamp((t - t1) / 0.3), "GEFÄHRLICHES BROT?", "Was soll daran schlimm sein?", subk=clamp((t - t1 - 0.3) / 0.3))

def titan(d, x, y, s, k, fl, t):
    """two-stage launcher with a small black and white capsule, (x, y) = base centre"""
    w, h = 44 * s, 380 * s
    if fl > 0:
        f = 170 * s * fl * (0.9 + 0.1 * math.sin(t * 40))
        for q, c in ((1.0, (255, 150, 40)), (0.6, (255, 240, 180))): d.polygon([(x - w * 0.8 * q, y), (x + w * 0.8 * q, y), (x, y + f * q)], fill=A(c, k))
    d.rectangle([x - w, y - h, x + w, y], fill=A((214, 218, 226), k), outline=A(INK, k), width=5)
    d.rectangle([x + w * 0.35, y - h + 3, x + w - 3, y - 3], fill=A((176, 182, 194), k))
    for q in (0.34, 0.66): d.rectangle([x - w, y - h * q - 8 * s, x + w, y - h * q + 8 * s], fill=A((60, 66, 82), k))
    d.polygon([(x - w, y - h), (x + w, y - h), (x + w * 0.5, y - h - 74 * s), (x - w * 0.5, y - h - 74 * s)], fill=A((34, 38, 50), k), outline=A(INK, k))
    d.polygon([(x - w * 0.5, y - h - 74 * s), (x + w * 0.5, y - h - 74 * s), (x + w * 0.26, y - h - 112 * s), (x - w * 0.26, y - h - 112 * s)], fill=A((236, 238, 244), k), outline=A(INK, k))

def torso(im, d, x, y, k, pocket, t):
    """suit close-up: the sandwich peeks out of the leg pocket. pocket 0..1 = how far it sticks out"""
    d.rounded_rectangle([x - 300, y - 290, x + 300, y + 300], 90, fill=A(SUIT, k), outline=A(INK, k), width=8)
    for yy in (-190, -120): d.line([x - 290, y + yy, x + 290, y + yy], fill=A((196, 202, 214), k), width=8)
    d.line([x - 190, y - 290, x - 190, y + 300], fill=A((196, 202, 214), k), width=8)
    put(im, sandwich(), x + 20, lerp(y + 120, y - 40, pocket), 0.82, 3 * math.sin(t * 2), k)
    d = ImageDraw.Draw(im, "RGBA")
    d.rounded_rectangle([x - 180, y + 10, x + 220, y + 250], 34, fill=A((214, 218, 228), k), outline=A(INK, k), width=8)
    d.rounded_rectangle([x - 162, y + 28, x + 202, y + 232], 24, outline=A((150, 158, 176), k), width=5)
    d.ellipse([x + 5, y + 110, x + 35, y + 140], fill=A(GREY, k), outline=A(INK, k), width=5)
    return d

def start(V, im, d, t, sc):
    t1 = V.lt("start", 1) - 0.1; k = eo((t - sc["start"]) / 0.35)
    if t < t1:
        go = V.wt("start", 0, "startet"); u = max(0, t - go); y = 1085 - 120 * clamp(u / 2.8) ** 1.6
        d.rectangle([0, 1120, W, H], fill=(44, 62, 60)); d.rectangle([0, 1120, W, 1134], fill=(80, 106, 92))
        d.rectangle([690, 600, 734, 1125], fill=(120, 66, 52), outline=INK, width=5)
        for yy in range(630, 1110, 70): d.line([690, yy, 734, yy + 50], fill=INK, width=5)
        d.rectangle([380, 1090, 710, 1125], fill=(96, 102, 118), outline=INK, width=6)
        if t > go - 0.6: smoke(d, 545, min(1080, y + 30), t, clamp((t - go + 0.6) / 0.5), 1.5)
        titan(d, 545, y, 0.82, k, clamp((t - go + 0.5) / 0.3), t)
        head(im, d, kl(V, t, "start"), "1965", "Gemini 3 startet ins All", subk=kw(V, t, "start", 0, "John"))
    else:
        kk = eo((t - t1) / 0.35); p = eio((t - V.wt("start", 1, "geschmuggeltes")) / 0.7)
        d = torso(im, d, 560, 850, kk, p, t)
        head(im, d, clamp((t - t1) / 0.3), "GESCHMUGGELT!", "Sandwich mit Corned Beef", subk=kw(V, t, "start", 1, "Corned"), subcol=GOLD)

def cabin(d, k, t):
    d.rounded_rectangle([50, 575, 1030, 1180], 90, fill=A((86, 98, 112), k), outline=A(INK, k), width=8)
    d.rounded_rectangle([84, 608, 996, 1150], 66, fill=A((46, 56, 70), k))
    for x in (290, 790):                                               # two small windows
        d.ellipse([x - 88, 628, x + 88, 742], fill=A((10, 16, 40), k), outline=A(STEEL, k), width=12)
        for j in range(5): d.ellipse([x - 60 + j * 27, 655 + (j * 31) % 60, x - 55 + j * 27, 660 + (j * 31) % 60], fill=A(WHITE, k))
    d.rounded_rectangle([420, 620, 660, 760], 18, fill=A((70, 82, 98), k), outline=A(INK, k), width=6)
    for j in range(6):
        x, y = 462 + (j % 3) * 78, 660 + (j // 3) * 62; on = int(t * 2 + j * 1.7) % 3
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=A((20, 26, 38), k), outline=A((190, 198, 210), k), width=4)
        a = -2.4 + 0.5 * on + 0.1 * math.sin(t * 5 + j); d.line([x, y, x + 15 * math.cos(a), y + 15 * math.sin(a)], fill=A(GOLD, k), width=4)

def biss(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); out = eio((t - V.wt("biss", 0, "zieht")) / 0.8); t1 = V.lt("biss", 1); go = eio((t - t1 + 0.1) / 0.8)
    tb = V.wt("biss", 1, "beisst") + 0.3; tz = V.wt("biss", 1, "zerbröselt"); bit = t > tb
    cabin(d, k, t)
    put(im, crew("YOUNG", "smile", -1), 760, 975, 1.1, 1.5 * math.sin(t * 1.4), k)
    put(im, crew("GRISSOM", "open" if t1 - 0.1 < t < tb else "chew" if bit else "smile", 1), 310, 975, 1.1, -1.5 * math.sin(t * 1.3), k)
    d = ImageDraw.Draw(im, "RGBA"); d.rounded_rectangle([60, 1128, 1020, 1180], 26, fill=A((86, 98, 112), k), outline=A(INK, k), width=6)
    x, y = lerp(740, 448, go), lerp(1120, 1010, out) + 6 * math.sin(t * 2.2)
    if bit: x += 70 * eio((t - tb - 0.15) / 0.5); y -= 10
    if out > 0.02:
        spr = sandwich(bit)
        if bit: spr = spr.transpose(Image.FLIP_LEFT_RIGHT)
        put(im, spr, x, y, 0.62 * eo(out * 1.6), 8 * math.sin(t * 1.5), 1); d = ImageDraw.Draw(im, "RGBA")
    if bit: drift(d, x - 90, y, t - tb, 1, 14, 130, 11, 2); drift(d, x - 40, y - 10, t - tz, 1, 34, 420, 15, 11, 0.55)
    if t < t1 - 0.05: head(im, d, k, "ÜBERRASCHUNG!", "knapp 2 Stunden nach dem Start", subk=kw(V, t, "biss", 0, "2"), subcol=CYAN)
    elif t < tz: head(im, d, kl(V, t, "biss", 1), "EIN BISSEN …", "Kommandant Gus Grissom", subk=kw(V, t, "biss", 1, "Gus"), subcol=GOLD)
    else: head(im, d, clamp((t - tz) / 0.25), "ES BRÖSELT!", "überall Krümel", subk=clamp((t - tz - 0.3) / 0.3), subcol=RED)

def lungs(d, cx, cy, s, k):
    d.rounded_rectangle([cx - 13 * s, cy - 180 * s, cx + 13 * s, cy - 60 * s], 12, fill=A((235, 180, 180), k), outline=A(INK, k), width=4)
    for g in (-1, 1):
        d.line([(cx, cy - 75 * s), (cx + g * 52 * s, cy - 30 * s)], fill=A((235, 180, 180), k), width=int(20 * s)); pts = []
        for a in np.linspace(0, 2 * math.pi, 48, endpoint=False):
            px, py = 72 * s * math.cos(a), 135 * s * math.sin(a)
            if py > 0: px += g * 16 * s * (py / (135 * s))
            if px * g < 0: px *= 0.66
            pts.append((cx + g * 92 * s + px, cy + 18 * s + py))
        d.polygon(pts, fill=A((236, 130, 142), k)); d.line(pts + pts[:2], fill=A(INK, k), width=7, joint="curve")

def kruemel(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("kruemel", 1); t2 = V.lt("kruemel", 2) - 0.1; tl = V.wt("kruemel", 2, "Oder") - 0.05
    if t < t2:
        # left: kitchen, crumbs fall / right: space, crumbs float
        kr = eo((t - t1 + 0.1) / 0.35)
        def pane(x0, x1, col, kk): d.rounded_rectangle([x0, 570, x1, 1170], 40, fill=A(col, kk), outline=A(WHITE, kk * 0.9), width=6)
        pane(50, 525, (238, 206, 160), k); d.rounded_rectangle([56, 1090, 519, 1164], 30, fill=A((150, 98, 62), k))
        for x in (130, 250, 370): d.rectangle([x, 600, x + 96, 640], fill=A((214, 172, 120), k))
        put(im, sandwich(True), 290, 760, 0.8, 4 * math.sin(t * 2), k); d = ImageDraw.Draw(im, "RGBA")
        rng = random.Random(4)
        for j in range(22):
            t0 = sc["start"] + 0.2 + rng.random() * 2.0; x = 170 + rng.random() * 250; u = t - t0
            if u > 0: crumb(d, x, min(1088 - rng.random() * 8, 840 + 620 * u * u), 8 + 7 * rng.random(), u * 4 if 840 + 620 * u * u < 1085 else j, k, j)
        if kr > 0:
            pane(555, 1030, (12, 18, 48), kr)
            for j in range(22): d.ellipse([580 + (j * 97) % 420, 600 + (j * 61) % 540, 584 + (j * 97) % 420, 604 + (j * 61) % 540], fill=A(WHITE, kr * 0.8))
            put(im, sandwich(True), 790, 800 + 10 * math.sin(t * 1.7), 0.8, 14 * math.sin(t * 0.9) - 10, kr); d = ImageDraw.Draw(im, "RGBA")
            drift(d, 800, 850, t - t1 + 0.4, kr, 24, 200, 14, 6, 1.3)
        pill_k(d, 287, 1128, "Küche", F("black", 40), A(WHITE, k), (30, 20, 20, int(255 * k))); pill_k(d, 792, 1128, "Weltall", F("black", 40), A(CYAN, kr), (10, 14, 34, int(255 * kr)))
        if t < t1 - 0.05: head(im, d, k, "ZU HAUSE: EGAL", "Krümel fallen runter")
        else: head(im, d, kl(V, t, "kruemel", 1), "IM ALL: SIE SCHWEBEN", "und landen überall", subk=kl(V, t, "kruemel", 1, off=0.5), subcol=CYAN)
    elif t < tl:
        kk = eo((t - t2) / 0.3); u = t - t2
        d.rounded_rectangle([70, 590, 1010, 1160], 40, fill=A((62, 74, 92), kk), outline=A(INK, kk), width=8)
        rng = random.Random(9)
        for j in range(6):
            x, y = 220 + (j % 3) * 320, 730 + (j // 3) * 270; bad = u > 0.7 + j * 0.14
            d.ellipse([x - 104, y - 104, x + 104, y + 104], fill=A((18, 24, 38), kk), outline=A((190, 198, 212), kk), width=12)
            for q in range(9): a = 2.4 + q * 0.56; d.line([x + 76 * math.cos(a), y + 76 * math.sin(a), x + 90 * math.cos(a), y + 90 * math.sin(a)], fill=A(WHITE, kk), width=5)
            a = 3.9 + (1.5 * math.sin(t * 19 + j * 2) if bad else 0.12 * math.sin(t * 2 + j)); d.line([x, y, x + 72 * math.cos(a), y + 72 * math.sin(a)], fill=A(RED if bad else LIME, kk), width=9); d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=A(WHITE, kk))
        for j in range(34):                                             # crumbs drift into the gaps between the dials
            gx = rng.choice([380, 700, 70, 1010]) + rng.uniform(-16, 16); gy = rng.uniform(620, 1130); sx, sy_ = rng.uniform(150, 930), rng.uniform(560, 1180); q = eio(u / rng.uniform(0.8, 1.7)); crumb(d, lerp(sx, gx, q), lerp(sy_, gy, q), 14 * rng.uniform(0.6, 1.1), t, kk, j)
        head(im, d, kk, "HINTER DIE GERÄTE", "Gefahr für die Technik", subk=kw(V, t, "kruemel", 2, "Instrumente"), subcol=RED)
    else:
        kk = eo((t - tl) / 0.3); u = t - tl; lungs(d, 440, 890, 1.45 + 0.03 * math.sin(t * 4), kk); rng = random.Random(2)
        for j in range(18):
            q = clamp((u - rng.random() * 1.1) / 1.0); g = rng.choice((-1, 1)); x0 = 440 + rng.uniform(-160, 160); ex, ey = 440 + g * rng.uniform(80, 200), 890 + rng.uniform(-60, 170)
            x, y = (lerp(x0, 440, q * 2), lerp(570, 780, q * 2)) if q < 0.5 else (lerp(440, ex, q * 2 - 1), lerp(780, ey, q * 2 - 1)); crumb(d, x, y, 12, t + j, kk, j)
        head(im, d, clamp((t - tl) / 0.3), "EINGEATMET?", "Krümel in der Lunge", subk=kw(V, t, "kruemel", 2, "Lunge"), subcol=RED)

def weg(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); p = 1 - eio((t - V.wt("weg", 0, "steckt")) / 0.9); t1 = V.lt("weg", 1)
    d = torso(im, d, 400, 860, k, p, t)
    drift(d, 400, 760, 2 + t - sc["start"], k * 0.9, 14, 330, 11, 7, 0.7)
    cx, cy, r = 835, 740, 140; ks = eo((t - sc["start"] - 0.3) / 0.35); u = clamp((t - t1) / 1.6) * 0.5
    if ks > 0:
        d.rectangle([cx - 20, cy - r - 46, cx + 20, cy - r], fill=A(GREY, ks), outline=A(INK, ks), width=5); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((250, 248, 240), ks), outline=A(INK, ks), width=14)
        d.pieslice([cx - r + 18, cy - r + 18, cx + r - 18, cy + r - 18], -90, -90 + 360 * u, fill=A(ORANGE, ks))
        for j in range(12): a = j * math.pi / 6; d.line([cx + (r - 34) * math.cos(a), cy + (r - 34) * math.sin(a), cx + (r - 20) * math.cos(a), cy + (r - 20) * math.sin(a)], fill=A(INK, ks), width=6)
        a = -math.pi / 2 + 2 * math.pi * u; d.line([cx, cy, cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a)], fill=A(RED, ks), width=10); d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=A(INK, ks))
    if t < t1 - 0.05: head(im, d, k, "SCHNELL WEG DAMIT", "zurück in die Tasche", subk=kw(V, t, "weg", 0, "schnell"))
    else: head(im, d, clamp((t - t1) / 0.3), "UNTER 1 MINUTE", "dann ist alles vorbei", subk=kw(V, t, "weg", 1, "vorbei"), subcol=LIME)

def capitol(d, x, y, s, k):
    C, S_ = (240, 236, 226), (206, 200, 188)
    d.rectangle([x - 400 * s, y - 130 * s, x + 400 * s, y], fill=A(C, k), outline=A(INK, k), width=6)
    for j in range(17):
        xx = x - 376 * s + j * 47 * s; d.rectangle([xx - 8 * s, y - 108 * s, xx + 8 * s, y - 16 * s], fill=A(S_, k))
    d.rectangle([x - 150 * s, y - 170 * s, x + 150 * s, y], fill=A(C, k), outline=A(INK, k), width=6); d.polygon([(x - 168 * s, y - 168 * s), (x + 168 * s, y - 168 * s), (x, y - 232 * s)], fill=A(C, k), outline=A(INK, k))
    for j in range(6): xx = x - 120 * s + j * 48 * s; d.rectangle([xx - 11 * s, y - 154 * s, xx + 11 * s, y - 14 * s], fill=A(S_, k), outline=A((150, 144, 134), k))
    d.rectangle([x - 100 * s, y - 300 * s, x + 100 * s, y - 214 * s], fill=A(C, k), outline=A(INK, k), width=6)
    for j in range(7): xx = x - 78 * s + j * 26 * s; d.rectangle([xx - 6 * s, y - 288 * s, xx + 6 * s, y - 226 * s], fill=A(S_, k))
    d.pieslice([x - 92 * s, y - 420 * s, x + 92 * s, y - 180 * s], 180, 360, fill=A(C, k), outline=A(INK, k), width=6)
    for g in (-0.5, 0, 0.5): d.arc([x - 92 * s * abs(g) - 1, y - 418 * s, x + 92 * s * abs(g) + 1, y - 182 * s], 180 if g <= 0 else 270, 270 if g <= 0 else 360, fill=A(S_, k), width=5)
    d.rectangle([x - 18 * s, y - 456 * s, x + 18 * s, y - 412 * s], fill=A(C, k), outline=A(INK, k), width=5); d.line([x, y - 456 * s, x, y - 496 * s], fill=A(INK, k), width=8)
    for j in range(3): d.rectangle([x - (180 + 26 * j) * s, y + j * 16 * s, x + (180 + 26 * j) * s, y + (j + 1) * 16 * s], fill=A(S_, k), outline=A(INK, k), width=3)

def kongress(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("kongress", 1) - 0.1
    if t < t1:
        capitol(d, 500, 1120, 1.0, k); kd = clamp((t - V.wt("kongress", 0, "dumm")) / 0.3)
        if kd > 0:
            s = back(kd); x, y = 790, 690
            d.polygon([(x - 110, y + 70 * s), (x - 20, y + 80 * s), (x - 150, y + 190)], fill=A(WHITE, kd), outline=A(INK, kd)); d.rounded_rectangle([x - 215 * s, y - 100 * s, x + 215 * s, y + 100 * s], 60, fill=A(WHITE, kd), outline=A(INK, kd), width=9)
            txt(d, (x, y), "DUMM!", font=F("black", max(10, int(108 * s))), fill=A(RED, kd), anchor="mm")
        head(im, d, k, "WASHINGTON KOCHT", "Anhörung im US-Kongress", subk=kw(V, t, "kongress", 0, "Abgeordneter"), subcol=GOLD)
    else:
        kk = eo((t - t1) / 0.35); y = lerp(1300, 860, kk)
        d.rounded_rectangle([215, y - 300, 795, y + 300], 22, fill=A((250, 246, 232), kk), outline=A(INK, kk), width=8)
        txt(d, (505, y - 235), "VERSPRECHEN", font=F("black", 58), fill=A(INK, kk), anchor="mm"); d.line([270, y - 190, 740, y - 190], fill=A(INK, kk), width=6)
        put(im, sandwich(), 505, y - 70, 0.78, 0, kk); d = ImageDraw.Draw(im, "RGBA")
        x0 = clamp((t - t1 - 0.4) / 0.35)
        if x0 > 0: r = 150; d.ellipse([505 - r, y - 70 - r, 505 + r, y - 70 + r], outline=A(RED, x0), width=24); d.line([505 - r * 0.7, y - 70 - r * 0.7, 505 + r * 0.7 * (2 * x0 - 1), y - 70 + r * 0.7 * (2 * x0 - 1)], fill=A(RED, x0), width=24)
        for j, w_ in enumerate((420, 360)): d.line([300, y + 130 + j * 40, 300 + w_, y + 130 + j * 40], fill=A((190, 184, 170), kk), width=12)
        ks = clamp((t - V.wt("kongress", 1, "nie")) / 0.3)
        if ks > 0: stamp(im, "NIE WIEDER!", RED, 505, y + 215, ks, rot=-7, size=92)
        head(im, d, clamp((t - t1) / 0.3), "DIE NASA SCHWÖRT:", "keine Sandwiches mehr", subk=clamp((t - t1 - 0.4) / 0.3), subcol=GOLD)

def tortilla(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); kt = eo((t - V.wt("tortilla", 0, "Tortillas")) / 0.4); kb = clamp((t - V.wt("tortilla", 0, "statt")) / 0.35)
    paste_c(im, earthp(330, 0.2 + t * 0.012), 540, 1560, k); iss(im, 540, 655 + 6 * math.sin(t * 1.2), 0.95, k, 4 * math.sin(t * 0.5)); d = ImageDraw.Draw(im, "RGBA")
    if kt > 0:                                                         # rolled tortilla: no crumbs
        x, y = 320, 930 + 10 * math.sin(t * 1.8); s = back(kt)
        d.ellipse([x - 205 * s, y - 150 * s, x + 205 * s, y + 150 * s], fill=A((244, 218, 160), kt), outline=A(INK, kt), width=8); rng = random.Random(14)
        for _ in range(20):
            a, q = rng.uniform(0, 6.28), rng.random() ** 0.5 * 0.82; r = rng.uniform(7, 19); px, py = x + 205 * q * s * math.cos(a), y + 150 * q * s * math.sin(a); d.ellipse([px - r, py - r * 0.7, px + r, py + r * 0.7], fill=A((204, 150, 84), kt))
        d.ellipse([x + 100, y + 70, x + 220, y + 190], fill=A((70, 180, 80), kt), outline=A(WHITE, kt), width=7); d.line([(x + 130, y + 130), (x + 153, y + 156), (x + 192, y + 104)], fill=A(WHITE, kt), width=15, joint="curve")
    if kb > 0:
        x, y = 775, 930 + 10 * math.sin(t * 1.8 + 1); put(im, sandwich(True), x, y, 0.85, -6, kb); d = ImageDraw.Draw(im, "RGBA"); drift(d, x + 60, y, t - V.wt("tortilla", 0, "statt") + 0.2, kb, 12, 170, 12, 3)
        for g in (-1, 1): d.line([x - 105, y - 105 * g, x - 105 + 210 * kb, y - 105 * g + 210 * g * kb], fill=A(RED, kb), width=26)
    head(im, d, k, "HEUTE: TORTILLAS", "bröseln fast nicht", subk=kw(V, t, "tortilla", 0, "Tortillas"), subcol=LIME)

def orbiter(d, x, y, s, k, fl, t):
    """shuttle stack from the front: tank, two boosters, orbiter; (x, y) = base centre"""
    P = lambda pts, c: (d.polygon([(x + a * s, y + b * s) for a, b in pts], fill=A(c, k)), d.line([(x + a * s, y + b * s) for a, b in pts + pts[:1]], fill=A(INK, k), width=5, joint="curve"))
    if fl > 0:
        for g in (-1, 1):
            f = 210 * fl * (0.9 + 0.1 * math.sin(t * 43 + g))
            for q, c in ((1, (255, 150, 40)), (0.6, (255, 240, 180))): d.polygon([(x + (g * 96 - 26 * q) * s, y), (x + (g * 96 + 26 * q) * s, y), (x + g * 96 * s, y + f * q * s)], fill=A(c, k))
    P([(-56, -30), (-56, -440), (-34, -505), (0, -540), (34, -505), (56, -440), (56, -30)], (240, 240, 244))              # STS-1: the tank was still white
    for g in (-1, 1): P([(g * 96 - 25, 0), (g * 96 - 25, -400), (g * 96, -460), (g * 96 + 25, -400), (g * 96 + 25, 0)], (226, 230, 238))
    P([(-30, -120), (-128, -14), (-128, 8), (128, 8), (128, -14), (30, -120)], (206, 212, 224)); P([(-36, 10), (-36, -280), (-20, -340), (0, -362), (20, -340), (36, -280), (36, 10)], (250, 250, 252))
    P([(-6, 14), (-6, -120), (6, -120), (6, 14)], (190, 196, 210)); P([(-22, -296), (-14, -326), (14, -326), (22, -296)], (34, 40, 58))

def shuttle(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("shuttle", 2) - 0.1
    if t < t1:
        go = V.wt("shuttle", 1, "allerersten"); u = max(0, t - go); y = 1085 - 100 * clamp(u / 2.6) ** 1.6
        d.rectangle([0, 1120, W, H], fill=(44, 62, 60)); d.rectangle([0, 1120, W, 1134], fill=(80, 106, 92)); d.rectangle([250, 1088, 680, 1125], fill=(96, 102, 118), outline=INK, width=6)
        if t > go - 0.6: smoke(d, 465, min(1080, y + 40), t, clamp((t - go + 0.6) / 0.5), 1.9)
        orbiter(d, 465, y, 0.8, k, clamp((t - go + 0.5) / 0.3), t)
        kj = eo((t - V.wt("shuttle", 1, "Kommandant")) / 0.35)
        if kj > 0: put(im, crew("YOUNG", "smile", -1), 850, 715, 0.8 * kj, 2 * math.sin(t * 2), kj)
        d = ImageDraw.Draw(im, "RGBA")
        if t < V.wt("shuttle", 1, "1981") - 0.05: head(im, d, k, "UND JOHN YOUNG?")
        else: head(im, d, kw(V, t, "shuttle", 1, "1981"), "1981", "erster Flug des Space Shuttle", subk=kw(V, t, "shuttle", 1, "allerersten"))
    else:
        kk = eo((t - t1) / 0.35); paste_c(im, earthp(330, 0.2 + t * 0.012), 540, 1560, kk); d = ImageDraw.Draw(im, "RGBA"); x, y = 440, lerp(1250, 860, kk) + 5 * math.sin(t * 1.6)
        d.rounded_rectangle([x - 300, y - 290, x + 300, y + 290], 34, fill=A((250, 246, 232), kk), outline=A(INK, kk), width=8)
        txt(d, (x, y - 225), "SPEISEKARTE", font=F("black", 66), fill=A(INK, kk), anchor="mm"); txt(d, (x, y - 165), "Space Shuttle", font=F("black", 38), fill=A((90, 100, 130), kk), anchor="mm"); d.line([x - 240, y - 128, x + 240, y - 128], fill=A(INK, kk), width=6)
        kc = eo((t - V.wt("shuttle", 2, "Corned")) / 0.35)
        put(im, sandwich(), x, y + 5, 0.95 * back(kc), 2 * math.sin(t * 3), kc); d = ImageDraw.Draw(im, "RGBA"); txt(d, (x, y + 165), "Corned Beef", font=F("black", 62), fill=A(RED, kc), anchor="mm")
        ko = clamp((t - V.wt("shuttle", 2, "Beef") - 0.35) / 0.3)
        if ko > 0: stamp(im, "OFFIZIELL", (60, 170, 80), x + 60, y + 250, ko, rot=-6, size=80)
        if t > V.lt("shuttle", 3) - 0.1:
            rng = random.Random(21); u = t - V.lt("shuttle", 3) + 0.1
            for j in range(46):
                px = rng.uniform(40, 1040); py = 540 + ((rng.random() * 620 + u * rng.uniform(120, 260)) % 640); w = 10 + 8 * abs(math.sin(t * 6 + j)); d.rectangle([px - w / 2, py - 9, px + w / 2, py + 9], fill=A((ORANGE, GOLD, CYAN, LIME, PINK)[j % 5], clamp(u * 4)))
        head(im, d, clamp((t - t1) / 0.3), "ENDLICH ERLAUBT!", "Corned Beef an Bord", subk=kw(V, t, "shuttle", 2, "Corned"), subcol=LIME)

def pizza(d, x, y, r, k):
    d.pieslice([x - r, y - r * 1.1, x + r, y + r], 60, 120, fill=A(CRUST, k), outline=A(INK, k), width=5); d.polygon([(x - r * 0.46, y + r * 0.66), (x + r * 0.46, y + r * 0.66), (x, y - r * 0.7)], fill=A(MUST, k), outline=A(INK, k))
    for a, b in ((-0.12, 0.42), (0.17, 0.3), (0.0, 0.0)): d.ellipse([x + a * r - 14, y + b * r - 14, x + a * r + 14, y + b * r + 14], fill=A(RED, k))
def teddy(d, x, y, r, k):
    B, L_ = (170, 110, 64), (222, 176, 126)
    for g in (-1, 1): d.ellipse([x + g * r * 0.62 - r * 0.32, y - r * 0.95, x + g * r * 0.62 + r * 0.32, y - r * 0.31], fill=A(B, k), outline=A(INK, k), width=5)
    d.ellipse([x - r * 0.85, y - r * 0.75, x + r * 0.85, y + r * 0.85], fill=A(B, k), outline=A(INK, k), width=6); d.ellipse([x - r * 0.4, y + r * 0.02, x + r * 0.4, y + r * 0.62], fill=A(L_, k)); d.ellipse([x - r * 0.14, y + r * 0.1, x + r * 0.14, y + r * 0.3], fill=A(INK, k))
    for g in (-1, 1): d.ellipse([x + g * r * 0.34 - 8, y - r * 0.2 - 8, x + g * r * 0.34 + 8, y - r * 0.2 + 8], fill=A(INK, k))

def end(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); tb = V.lt("end")
    for j in range(5):                                                 # things float out of the pocket
        q = eo((t - tb - 0.15 - j * 0.28) / 0.6)
        if q <= 0: continue
        ex, ey = ((200, 665), (430, 665), (660, 650), (290, 800), (560, 800))[j]; x, y = lerp(400, ex, q) + 9 * math.sin(t * 1.4 + j), lerp(960, ey, q) + 9 * math.cos(t * 1.2 + j * 2)
        if j == 0: pizza(d, x, y, 100, q)
        elif j == 1: teddy(d, x, y, 66, q)
        elif j == 2: put(im, sandwich(), x, y, 0.5, 14 * math.sin(t + 1), q); d = ImageDraw.Draw(im, "RGBA")
        elif j == 3: d.rounded_rectangle([x - 74, y - 34, x + 74, y + 34], 12, fill=A((110, 62, 36), q), outline=A(INK, q), width=5); [d.line([x - 37 + a * 37, y - 32, x - 37 + a * 37, y + 32], fill=A((70, 38, 22), q), width=5) for a in range(3)]
        else: d.ellipse([x - 52, y - 52, x + 52, y + 52], fill=A((250, 250, 250), q), outline=A(INK, q), width=5); [d.regular_polygon((x + 34 * math.cos(a), y + 34 * math.sin(a), 15), 5, fill=A(INK, q)) for a in np.linspace(0, 6.28, 6)[:-1]]; d.regular_polygon((x, y, 19), 5, fill=A(INK, q))
    y = 1050; x = 400
    d.rounded_rectangle([x - 260, y - 130, x + 260, y + 120], 40, fill=A((214, 218, 228), k), outline=A(INK, k), width=8); d.rounded_rectangle([x - 240, y - 110, x + 240, y + 100], 28, outline=A((150, 158, 176), k), width=5); d.rectangle([x - 236, y - 136, x + 236, y - 112], fill=A((60, 66, 84), k))
    txt(d, (x, y), "?", font=F("black", 170), fill=A(ORANGE, k), anchor="mm")
    end_cta(V, im, d, t, "WAS SCHMUGGELST DU?", "Schreib es!", "in die Kommentare")

DRAW = dict(hook=hook, start=start, biss=biss, kruemel=kruemel, weg=weg, kongress=kongress, tortilla=tortilla, shuttle=shuttle, end=end)

def sfx(V, fx):
    story_sfx(V, fx)
    def crunch(t0, n=9, g=0.09): fx.crackles(t0, t0 + 0.6, n * 4, g)
    fx.impact(V.wt("hook", 0, "USKongress"), 0.6); crunch(V.lt("hook", 1), 6, 0.06)
    go = V.wt("start", 0, "startet"); fx.rumble(go - 0.5, 2.6, 0.4); fx.boing(V.wt("start", 1, "geschmuggeltes"), 0.12); fx.beep(V.lt("biss", 0) + 0.3, 1400, 0.09, 0.03); fx.beep(V.lt("biss", 0) + 0.55, 1400, 0.09, 0.03)
    crunch(V.wt("biss", 1, "beisst") + 0.3, 9, 0.13); crunch(V.wt("biss", 1, "zerbröselt"), 12, 0.1)
    for j in range(9): fx.tick(V.lt("kruemel") + 0.8 + j * 0.16, 0.06)
    fx.drone(V.lt("kruemel", 1), 1.8, 110, 0.04); fx.buzzer(V.wt("kruemel", 2, "Instrumente"), 0.05); fx.heartbeat(V.wt("kruemel", 2, "Oder"), 0.4)
    for j in range(6): fx.tick(V.lt("weg", 1) + j * 0.26, 0.07)
    fx.ding(V.wt("weg", 1, "vorbei"), 1568, 0.13); fx.impact(V.wt("kongress", 0, "dumm"), 0.6); fx.impact(V.wt("kongress", 1, "nie"), 0.5)
    fx.ding(V.wt("tortilla", 0, "Tortillas"), 1568, 0.13); fx.buzzer(V.wt("tortilla", 0, "statt"), 0.05)
    go = V.wt("shuttle", 1, "allerersten"); fx.rumble(go - 0.5, 3.0, 0.45); fx.ding(V.wt("shuttle", 2, "Corned"), 1568, 0.14); fx.chime(V.lt("shuttle", 3) - 0.1)
    for j in range(5): fx.pop(V.lt("end") + 0.2 + j * 0.28, 600 + 90 * j, 0.14)

# Oxi: (x, y, size, flip) per scene (and per second half); glides between spots
def spot(V, t):
    k = V.at(t)["key"]
    if k == "start": return (890, 985, 0.62, True) if t < V.lt("start", 1) - 0.1 else (935, 1020, 0.56, True)
    if k == "kruemel": return (960, 560, 0.36, True) if t < V.lt("kruemel", 2) - 0.1 else (870, 985, 0.62, True) if t > V.wt("kruemel", 2, "Oder") - 0.05 else (935, 1085, 0.42, True)
    if k == "kongress": return (930, 1040, 0.52, True)
    if k == "shuttle": return (880, 1010, 0.54, True) if t < V.lt("shuttle", 2) - 0.1 else (895, 970, 0.64, True)
    return dict(hook=(900, 1045, 0.5, True), biss=(945, 1085, 0.44, True), weg=(870, 1035, 0.6, True), tortilla=(548, 1045, 0.4, False), end=(885, 960, 0.68, True))[k]
def post(V, im, t, i):
    x = y = s = 0.0; n = 8                                              # short moving average = smooth glide
    for j in range(n): a, b, c, fl = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n
    fl = spot(V, t)[3]
    if t < 0.4: x += 300 * (1 - eo(t / 0.4))
    pose, face = _auto(V, t)
    if V.wt("biss", 1, "zerbröselt") < t < V.S("biss")["end"]: pose, face = "shock", "wow"
    return draw_on(im, x, y, s, pose, face, t, fl)
