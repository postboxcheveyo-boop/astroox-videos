"""Was passiert im All ohne Raumanzug? (Fabrik-Short 2, Helmut + Oxi)"""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((4, 6, 22), (22, 18, 52)), "rot": ((34, 8, 22), (84, 22, 40)), "berg": ((20, 44, 92), (84, 120, 168)),
          "kalt": ((8, 24, 52), (30, 64, 104)), "halle": ((26, 30, 40), (62, 66, 78))}
STAR_WEIGHT = {"space": 1.0, "rot": 0.4, "kalt": 0.6}
MUSIC = dict(root=50, bpm=100, seed=1966, minor=True)
def theme_for(V, t): return {"luft": "rot", "spucke": "berg", "kalt": "kalt", "jim": "halle", "luftda": "halle"}.get(V.at(t)["key"], "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass
INK, SKIN, SHIRT, JEANS, HAIR = (20, 16, 30), (255, 205, 165), (255, 205, 60), (70, 110, 200), (110, 60, 35)
TONGUE, WATER = (240, 110, 125), (170, 225, 255)

# ---------------------------------------------------------------- figures (master 3x, cached)
Q = 3
def _pen(d):
    def L(p, w, c):
        p = [(x * Q, y * Q) for x, y in p]
        for ww, cc in ((w + 8, INK), (w, c)):
            d.line(p, fill=cc, width=int(ww * Q), joint="curve")
            for x, y in (p[0], p[-1]): d.ellipse([x - ww * Q / 2, y - ww * Q / 2, x + ww * Q / 2, y + ww * Q / 2], fill=cc)
    def E(x, y, r, c, o=True):
        if o: d.ellipse([(x - r - 4) * Q, (y - r - 4) * Q, (x + r + 4) * Q, (y + r + 4) * Q], fill=INK)
        d.ellipse([(x - r) * Q, (y - r) * Q, (x + r) * Q, (y + r) * Q], fill=c)
    return L, E
_pc = {}
def person(fat=1.0, face="open"):
    """man in a T-shirt, 300 x 300; fat = limb/body thickness; face open | shut (unconscious)"""
    key = (round(fat * 25), face)
    if key in _pc: return _pc[key]
    im = Image.new("RGBA", (300 * Q, 300 * Q), (0, 0, 0, 0)); d = ImageDraw.Draw(im); L, E = _pen(d); f = fat
    L([(135, 175), (103, 215), (110, 262)], 26 * f, JEANS); L([(165, 175), (200, 212), (235, 202)], 26 * f, JEANS)
    L([(125, 122), (78, 98), (55, 58)], 19 * f, SKIN); L([(175, 122), (222, 102), (248, 66)], 19 * f, SKIN)
    L([(150, 120), (150, 170)], 56 * f, SHIRT)
    r = 36 * (1 + (f - 1) * 0.45); y0 = 68 - (f - 1) * 22
    E(150, y0, r, SKIN)
    d.pieslice([(150 - r) * Q, (y0 - r) * Q, (150 + r) * Q, (y0 + r) * Q], 182, 358, fill=HAIR)
    for x in (137, 164):
        if face == "open": E(x, y0 + 1, 7.5, WHITE, False); E(x + 1, y0 + 1, 3.6, INK, False)
        else: d.arc([(x - 7) * Q, (y0 - 5) * Q, (x + 7) * Q, (y0 + 7) * Q], 10, 170, fill=INK, width=3 * Q)
    if face == "open": d.ellipse([140 * Q, (y0 + 12) * Q, 160 * Q, (y0 + 31) * Q], fill=(120, 30, 40)); d.ellipse([143 * Q, (y0 + 21) * Q, 157 * Q, (y0 + 31) * Q], fill=TONGUE)
    else: d.line([143 * Q, (y0 + 20) * Q, 157 * Q, (y0 + 20) * Q], fill=INK, width=3 * Q)
    if len(_pc) > 60: _pc.clear()
    _pc[key] = im; return im
MOUTH = (0, -60)                                      # mouth relative to the sprite centre
def suit(air=1.0, face="open"):
    """test engineer in a white pressure suit, 240 x 380, standing; air 1 = firm, 0 = limp"""
    key = ("s", round(air * 12), face)
    if key in _pc: return _pc[key]
    im = Image.new("RGBA", (240 * Q, 380 * Q), (0, 0, 0, 0)); d = ImageDraw.Draw(im); L, E = _pen(d); w = 0.72 + 0.28 * air
    C, G = (236, 238, 244), (170, 176, 190)
    for s in (-1, 1):
        L([(120 + s * 24, 235), (120 + s * 30, 295), (120 + s * 32, 350)], 40 * w, C); L([(120 + s * 32, 356), (120 + s * 44, 356)], 22, G)
        L([(120 + s * 44, 145), (120 + s * 72, 195), (120 + s * 76, 235)], 32 * w, C); E(120 + s * 77, 246, 14, G)
    L([(120, 150), (120, 225)], 88 * w, C)
    d.rounded_rectangle([98 * Q, 165 * Q, 142 * Q, 200 * Q], 6 * Q, fill=(90, 110, 150))
    E(120, 72, 52, C); E(120, 74, 39, (40, 60, 100)); E(120, 78, 30, SKIN, False)
    d.pieslice([90 * Q, 48 * Q, 150 * Q, 108 * Q], 190, 350, fill=HAIR)
    for x in (109, 131):
        if face == "open": E(x, 78, 4.5, INK, False)
        else: d.arc([(x - 6) * Q, 73 * Q, (x + 6) * Q, 83 * Q], 10, 170, fill=INK, width=3 * Q)
    if face == "open": d.ellipse([113 * Q, 88 * Q, 127 * Q, 101 * Q], fill=(120, 30, 40))
    else: d.line([112 * Q, 95 * Q, 128 * Q, 95 * Q], fill=INK, width=3 * Q)
    d.arc([86 * Q, 40 * Q, 154 * Q, 108 * Q], 200, 250, fill=(255, 255, 255, 200), width=4 * Q)
    _pc[key] = im; return im

def put(im, spr, x, y, s=1.0, rot=0.0, a=1.0):
    if a <= 0.01: return
    spr = spr.resize((max(2, int(spr.width * s / Q)), max(2, int(spr.height * s / Q))), Image.LANCZOS)
    if rot: spr = spr.rotate(rot, expand=True, resample=Image.BICUBIC)
    paste_c(im, spr, x, y, a)
def at_rot(x, y, off, s, rot):
    a = math.radians(-rot); return x + s * (off[0] * math.cos(a) - off[1] * math.sin(a)), y + s * (off[0] * math.sin(a) + off[1] * math.cos(a))

def bubbles(d, x, y, t, k, R=90, n=16, size=13, up=0.0, seed=3):
    """small bubbles popping out of (x, y); cold boiling: no flames, no steam"""
    rng = random.Random(seed)
    for j in range(n):
        a, sp, ph, r0 = rng.uniform(0, 6.28), rng.uniform(0.7, 1.3), rng.random(), rng.uniform(0.5, 1.0); u = (t * sp + ph) % 1
        bx, by = x + R * u * math.cos(a), y + R * u * math.sin(a) - up * u; r = size * r0 * (0.5 + 0.7 * u); kk = k * (1 - u) ** 0.5
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=A(WATER, kk * 0.35), outline=A(WATER, kk), width=3)
        d.ellipse([bx - r * 0.5, by - r * 0.55, bx - r * 0.1, by - r * 0.15], fill=A(WHITE, kk))

def bigface(d, cx, cy, r, k, cheeks=0.0, tongue=False, t=0.0):
    w = r * (1 + 0.28 * cheeks)
    d.ellipse([cx - r - 7, cy - r - 7, cx + r + 7, cy + r + 7], fill=A(INK, k))
    if cheeks > 0:
        for s in (-1, 1): d.ellipse([cx + s * r * 0.62 - r * 0.5 * cheeks - 7, cy + r * 0.1 - 7, cx + s * r * 0.62 + r * 0.5 * cheeks + 7, cy + r * (0.1 + 0.86 * cheeks) + 7], fill=A(INK, k))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A(SKIN, k))
    if cheeks > 0:
        for s in (-1, 1): d.ellipse([cx + s * r * 0.62 - r * 0.5 * cheeks, cy + r * 0.1, cx + s * r * 0.62 + r * 0.5 * cheeks, cy + r * (0.1 + 0.86 * cheeks)], fill=A(lerpc(SKIN, (250, 120, 110), 0.55 * cheeks), k))
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 190, 350, fill=A(HAIR, k))
    for s in (-1, 1):
        x = cx + s * r * 0.36; y = cy - r * 0.02; e = r * 0.2
        d.ellipse([x - e, y - e, x + e, y + e], fill=A(WHITE, k)); p = e * 0.48; d.ellipse([x - p, y - p, x + p, y + p], fill=A(INK, k))
    if cheeks > 0: d.ellipse([cx - r * 0.1, cy + r * 0.48, cx + r * 0.1, cy + r * 0.62], fill=A((150, 50, 60), k))
    elif tongue:
        d.ellipse([cx - r * 0.42, cy + r * 0.24, cx + r * 0.42, cy + r * 0.86], fill=A((110, 25, 40), k))
        d.rounded_rectangle([cx - r * 0.26, cy + r * 0.5, cx + r * 0.26, cy + r * 1.12], r * 0.26, fill=A(TONGUE, k), outline=A(INK, k), width=5)
        d.line([cx, cy + r * 0.56, cx, cy + r * 0.95], fill=A((205, 80, 100), k), width=5)

def vignette(im, k, cx=540, cy=850, r0=1300):
    """black tunnel closing in: k 0..1"""
    if k <= 0: return
    r = lerp(r0, 0, k); yy, xx = np.mgrid[0:H // 8, 0:W // 8]
    q = np.sqrt((xx * 8 - cx) ** 2 + (yy * 8 - cy) ** 2); a = np.clip((q - r) / 260 + 0.0, 0, 1) * 238
    m = Image.fromarray(a.astype(np.uint8)).resize((W, H), Image.BILINEAR); im.paste((2, 2, 8), (0, 0), m)

# ---------------------------------------------------------------- scenes
def hook(V, im, d, t, sc):
    tz = V.wt("hook", 1, "wird"); tq = V.lt("hook", 2)
    paste_c(im, earthp(250, 0.3 + t * 0.012), 840, 1060, 1)
    x, y, rot = 500 + 8 * math.sin(t * 1.3), 850 + 10 * math.sin(t * 1.9), 12 * math.sin(t * 0.9) - 4
    tb = V.lt("hook", 1) - 0.12; kf = 1 - clamp((t - tb) / 0.18); kb = 1 - kf
    if kf > 0:                                                          # close-up first: the boiling spit
        fr = 225 * (0.8 + 0.2 * back(clamp((t + 0.1) / 0.35))); bigface(d, 540, 800, fr, kf, tongue=True)
        bubbles(d, 540, 800 + fr * 0.8, t + 1, kf, 190, 34, 24)
    if kb > 0:
        put(im, person(1.0), x, y, 1.65 * (0.75 + 0.25 * back(clamp((t - tb) / 0.35))), rot, kb)
        mx, my = at_rot(x, y, MOUTH, 1.65, rot); bubbles(d, mx, my, t, kb, 150, 24, 17)
    vignette(im, 0.62 * eio((t - tz) / 1.1), x, y - 20)
    d = ImageDraw.Draw(im, "RGBA"); kq = clamp((t - tq) / 0.3)
    if t < tq: head(im, d, clamp((t + 0.12) / 0.25), "SPUCKE KOCHT", "Ohne Raumanzug im All", subk=clamp((t - 0.25) / 0.3))
    else: head(im, d, kq, "ÜBERLEBST DU?", "ohne Raumanzug im All")
    k10 = clamp((t - V.wt("hook", 1, "10")) / 0.25)
    if k10 > 0 and t < tq: pill_k(d, 830, 640, "10 s", F("black", 84), A(RED, k10), (255, 255, 255, int(255 * k10)))

def lung(d, cx, cy, s, k, col, tear=0.0, t=0.0):
    d.rounded_rectangle([cx - 13 * s, cy - 190 * s, cx + 13 * s, cy - 60 * s], 12, fill=A((225, 170, 170), k), outline=A(INK, k), width=4)
    for sg in (-1, 1):
        d.line([(cx, cy - 75 * s), (cx + sg * 52 * s, cy - 30 * s)], fill=A((225, 170, 170), k), width=int(20 * s))
        pts = []
        for a in np.linspace(0, 2 * math.pi, 48, endpoint=False):
            rx, ry = 72 * s, 135 * s; px, py = rx * math.cos(a), ry * math.sin(a)
            if py > 0: px += sg * 16 * s * (py / ry)                          # wider at the bottom
            if px * sg < 0: px *= 0.66
            pts.append((cx + sg * 92 * s + px, cy + 18 * s + py))
        d.polygon(pts, fill=A(col, k)); d.line(pts + pts[:2], fill=A(INK, k), width=7, joint="curve")
        for (ax, ay, bx, by) in ((52, -30, 95, 30), (80, 8, 118, 20), (95, 30, 92, 90), (95, 30, 126, 72)):
            d.line([(cx + sg * ax * s, cy + ay * s), (cx + sg * bx * s, cy + by * s)], fill=A(lerpc(col, INK, 0.3), k), width=int(7 * s))
    if tear > 0:
        z = [(112, -62), (128, -30), (110, -4), (132, 28), (116, 58)]; n = max(2, int(math.ceil(tear * len(z)))); p = [(cx + a * s, cy + b * s) for a, b in z[:n]]
        d.line(p, fill=A(INK, k), width=22, joint="curve"); d.line(p, fill=A(RED, k), width=11, joint="curve")

def luft(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t2 = V.lt("luft", 2); t3 = V.lt("luft", 3)
    if t < t2 - 0.1:
        ch = eio((t - V.wt("luft", 0, "Luft")) / 0.8); wob = 0.03 * math.sin(t * 22) * ch
        bigface(d, 470, 860, 205, k, cheeks=max(0.02, ch + wob))
        kk = clamp((t - V.wt("luft", 0, "anhalten")) / 0.25)
        if kk > 0: stamp(im, "FEHLER!", RED, 640, 1080, kk, rot=-8, size=92)
        head(im, d, kl(V, t, "luft"), "LUFT ANHALTEN?", "der schlimmste Fehler", subcol=RED)
    else:
        kk = eo((t - t2 + 0.1) / 0.3); g = eio((t - V.wt("luft", 2, "dehnt")) / 1.3); tr = clamp((t - V.wt("luft", 3, "zerreissen")) / 0.4)
        s = lerp(0.92, 1.5, g) + 0.015 * math.sin(t * 16) * g
        kp = kw(V, t, "luft", 2, "Druck")
        soft_glow(d, 440, 850, 150 * s, RED, 0.35 * g)
        lung(d, 440, 850, s, kk, lerpc((235, 140, 150), (255, 90, 90), g), tr, t)
        if g > 0.05:
            for a in (-28, 0, 28, 152, 180, 208):
                c, sn = math.cos(math.radians(a)), math.sin(math.radians(a)); r0 = 190 * s + 14 + 8 * math.sin(t * 8)
                arrow(d, 440 + r0 * c, 860 + r0 * sn, 440 + (r0 + 48) * c, 860 + (r0 + 48) * sn, A(GOLD, g), 10, 34)
        if tr > 0:
            rng = random.Random(1)
            for j in range(12):
                u = ((t - t3) * 0.9 + rng.random()) % 1; a = rng.uniform(-0.7, 0.5); x = 440 + 130 * s + 180 * u * math.cos(a); y = 850 + 180 * u * math.sin(a); r = 8 + 14 * u
                d.ellipse([x - r, y - r, x + r, y + r], fill=A(WATER, tr * 0.6 * (1 - u)))
        if t < t3 - 0.05: head(im, d, kk, "LUFT DEHNT SICH", "aussen: kein Druck", subk=kp)
        else: head(im, d, clamp((t - t3 + 0.05) / 0.3), "LUNGE IN GEFAHR", "Also: ausatmen!", subk=tr, subcol=LIME)

def mountain(d, k, cx=720, top=780):
    d.polygon([(cx - 330, 1150), (cx - 60, top + 20), (cx, top), (cx + 70, top + 25), (cx + 360, 1150)], fill=A((62, 74, 104), k))
    d.polygon([(cx, top), (cx + 70, top + 25), (cx + 360, 1150), (cx + 60, 1150), (cx + 20, top + 150)], fill=A((44, 54, 82), k))
    d.polygon([(cx - 130, top + 112), (cx - 60, top + 20), (cx, top), (cx + 70, top + 25), (cx + 130, top + 150), (cx + 70, top + 118), (cx + 30, top + 165), (cx - 20, top + 110), (cx - 70, top + 150)], fill=A((240, 246, 252), k))
    d.polygon([(0, 1150), (1080, 1150), (1080, 1920), (0, 1920)], fill=A((36, 46, 72), k))

def pot(d, x, y, k, t):
    for j in range(4):
        u = (t * 0.9 + j / 4) % 1; d.arc([x - 60 + j * 32, y - 110 - 60 * u, x - 30 + j * 32, y - 60 - 60 * u], 90, 270, fill=A(WHITE, k * (1 - u) * 0.8), width=6)
    d.rounded_rectangle([x - 78, y - 46, x + 78, y + 40], 16, fill=A((205, 60, 60), k), outline=A(INK, k), width=6)
    d.line([x - 108, y - 20, x - 78, y - 20], fill=A(INK, k), width=14); d.line([x + 78, y - 20, x + 108, y - 20], fill=A(INK, k), width=14)
    d.ellipse([x - 78, y - 62, x + 78, y - 30], fill=A((140, 200, 240), k), outline=A(INK, k), width=6)
    for j in range(5):
        u = (t * 1.7 + j * 0.23) % 1; r = 5 + 8 * u; xx = x - 48 + j * 24; d.ellipse([xx - r, y - 48 - r, xx + r, y - 48 + r], outline=A(WHITE, k * (1 - u)), width=4)

def spucke(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t2 = V.lt("spucke", 2); ev = kw(V, t, "spucke", 1, "Everest", 0.5) * (1 - clamp((t - t2 + 0.15) / 0.25))
    f1 = eio((t - V.wt("spucke", 1, "Everest")) / 1.3); f2 = eio((t - V.wt("spucke", 2, "All")) / 1.0)
    boil = lerp(lerp(100, 70, f1), 12, f2)
    if ev > 0: mountain(d, ev); pot(d, 715, 735, ev, t)
    kf = k * (1 - ev)
    if t < V.lt("spucke", 1) + 0.6 or t > t2 - 0.15:
        q = kf if t > t2 - 0.2 else k * (1 - kw(V, t, "spucke", 1, "Everest", 0.4))
        bigface(d, 720, 830, 165, q, tongue=True)
        if q > 0.3: bubbles(d, 720, 985, t, q * (0.5 + 0.5 * f2), 120, 18, 16)
    # thermometer scale 0..100 degrees
    x, y0, y1 = 150, 600, 1120; Y = lambda T_: y1 - (y1 - y0) * T_ / 100
    d.rounded_rectangle([x - 32, y0 - 30, x + 32, y1 + 30], 32, fill=A((14, 14, 34), k * 0.85), outline=A(WHITE, k), width=6)
    d.rounded_rectangle([x - 16, Y(37), x + 16, y1 + 14], 14, fill=A(RED, k))
    for T_ in range(0, 101, 10): d.line([x + 34, Y(T_), x + (58 if T_ % 50 == 0 else 46), Y(T_)], fill=A(WHITE, k * 0.8), width=4)
    def tag(T_, s, col, kk):
        w = d.textlength(s, font=F("black", 40)) + 44; y = Y(T_)
        d.polygon([(x + 60, y), (x + 86, y - 18), (x + 86, y + 18)], fill=A(col, kk)); d.rounded_rectangle([x + 84, y - 34, x + 84 + w, y + 34], 20, fill=A(col, kk))
        txt(d, (x + 106, y), s, font=F("black", 40), fill=A((20, 12, 24), kk), anchor="lm")
    tag(37, "Körper 37°", (255, 150, 140), k)
    d.line([x - 60, Y(boil), x + 60, Y(boil)], fill=A(CYAN, k), width=9)
    tag(boil, f"kocht ab {int(round(boil))}°" if f2 < 0.5 else "kocht!", CYAN, k)
    if t < V.lt("spucke", 1) - 0.05: head(im, d, k, "UND DIE SPUCKE?")
    elif t < t2 - 0.1: head(im, d, kl(V, t, "spucke", 1), "70 GRAD", "Siedepunkt auf dem Everest", subk=kw(V, t, "spucke", 1, "Everest"), subcol=CYAN)
    else: head(im, d, kl(V, t, "spucke", 2), "37 GRAD REICHEN", "kocht, ohne heiss zu werden", subk=kw(V, t, "spucke", 2, "Körperwärme"), subcol=CYAN)

def dick(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); g = eio((t - V.wt("dick", 0, "schwillt")) / 1.6); fat = lerp(1.0, 1.42, g) + 0.012 * math.sin(t * 9) * g
    x, y = 430, 850 + 8 * math.sin(t * 1.8)
    soft_glow(d, x, y, 170, (120, 160, 255), 0.4 * k)
    put(im, person(fat), x, y, 1.75, 5 * math.sin(t * 1.1), k)
    # volume meter
    bx = 880; d.rounded_rectangle([bx - 46, 610, bx + 46, 900], 24, fill=A((14, 14, 34), k * 0.9), outline=A(WHITE, k), width=6)
    h = lerp(0.5, 1.0, g) * 268; d.rounded_rectangle([bx - 34, 889 - h, bx + 34, 889], 16, fill=A(lerpc(CYAN, ORANGE, g), k))
    txt(d, (bx, 575), f"×{1 + g:.1f}".replace(".", ","), font=F("black", 56), fill=A(GOLD, k), anchor="mm")
    kp = clamp((t - V.wt("dick", 1, "platzt")) / 0.25)
    if kp > 0: stamp(im, "PLATZT NICHT", LIME, 415, 1085, kp, rot=-5, size=88)
    if t < V.lt("dick", 1) - 0.05: head(im, d, k, "DU SCHWILLST AN", "vielleicht doppeltes Volumen", subk=kw(V, t, "dick", 0, "vielleicht"), subcol=GOLD)
    else: head(im, d, kl(V, t, "dick", 1), "DIE HAUT HÄLT", "sie ist dehnbar und dicht", subk=kw(V, t, "dick", 1, "Haut"), subcol=LIME)

def flake(d, x, y, r, a, col, k):
    for j in range(6):
        b = a + j * math.pi / 3; ex, ey = x + r * math.cos(b), y + r * math.sin(b); d.line([x, y, ex, ey], fill=A(col, k), width=5)
        for s in (-0.5, 0.5): d.line([x + 0.6 * r * math.cos(b), y + 0.6 * r * math.sin(b), x + 0.9 * r * math.cos(b + s * 0.6), y + 0.9 * r * math.sin(b + s * 0.6)], fill=A(col, k), width=4)

def thermos(d, x, y, k, t):
    T0, B0 = y - 190, y + 250
    d.rounded_rectangle([x - 62, T0 - 92, x + 62, T0 + 4], 18, fill=A((200, 70, 60), k), outline=A(INK, k), width=6)
    d.rounded_rectangle([x - 142, T0, x + 142, B0], 46, fill=A((150, 158, 176), k), outline=A(INK, k), width=6)
    d.rounded_rectangle([x - 122, T0 + 22, x + 122, B0 - 20], 36, fill=A((8, 8, 24), k))
    d.rounded_rectangle([x - 72, T0 + 22, x + 72, B0 - 70], 28, fill=A((190, 196, 210), k))
    d.rounded_rectangle([x - 58, T0 + 60, x + 58, B0 - 84], 22, fill=A((225, 120, 50), k))
    for j in range(3):
        yy = T0 + 110 + j * 90
        for s in (-1, 1):                                            # heat bounces off the vacuum gap
            u = (t * 1.1 + j * 0.3) % 1; q = 1 - abs(2 * u - 1); d.line([x + s * 14, yy, x + s * (18 + 34 * q), yy], fill=A(GOLD, k), width=9)

def kalt(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("kalt", 1); kv = eo((t - V.lt("kalt", 2) + 0.1) / 0.4)
    rng = random.Random(6); fk = 1 - clamp((t - t1) / 0.6)
    if fk > 0:
        for j in range(16): flake(d, rng.uniform(60, 1020), 560 + (rng.uniform(0, 600) + t * rng.uniform(30, 70)) % 600, rng.uniform(16, 34), t * 0.6 + j, (200, 230, 255), 0.75 * k * fk)
    px = lerp(540, 760, kv); s = lerp(1.7, 1.35, kv); y = 860 + 8 * math.sin(t * 1.8)
    soft_glow(d, px, y, 150, ORANGE, 0.75 * clamp((t - t1) / 0.5))
    put(im, person(1.2), px + (5 * math.sin(t * 45) if t < t1 else 0), y, s, 4 * math.sin(t), k)
    if t < t1: 
        head(im, d, k, "SOFORT ERFRIERT?")
        return
    if kv > 0:
        thermos(d, 300, 830, kv, t)
        kk = kw(V, t, "kalt", 2, "isoliert")
        for x in (300, 760): pill_k(d, x, 1120, "Vakuum isoliert" if x == 300 else "Du kühlst langsam", F("black", 40), A(CYAN, kk), (10, 14, 34, int(255 * kk)))
    head(im, d, clamp((t - t1) / 0.3), "NICHT SOFORT" if kv <= 0.02 else "THERMOS-EFFEKT", "Vakuum leitet kaum Wärme ab", subk=kw(V, t, "kalt", 2, "Vakuum"), subcol=CYAN)

def aus(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t0 = V.lt("aus", 0) + 0.6; ta = V.wt("aus", 1, "10"); tb = V.wt("aus", 1, "bewusstlos")
    sec = 10 * clamp((t - t0) / (ta - t0)) if t < ta else 10 + 5 * clamp((t - ta) / (tb - ta))
    x, y = 430, 840 + 9 * math.sin(t * 1.6); out = t > tb
    put(im, person(1.3, "shut" if out else "open"), x, y, 1.55, (10 * math.sin(t * 0.9)) - 25 * eio((t - tb) / 1.2), k)
    vignette(im, 0.72 * eio((t - ta) / max(0.3, tb - ta)), x, y - 60, 1200); d = ImageDraw.Draw(im, "RGBA")
    ox = clamp(1 - sec / 15)
    d.rounded_rectangle([120, 1080, 960, 1150], 30, fill=A((12, 12, 30), k), outline=A(WHITE, k), width=6)
    if ox > 0.02: d.rounded_rectangle([132, 1092, 132 + max(44, 816 * ox), 1138], 22, fill=A(lerpc(RED, CYAN, ox), k))
    txt(d, (540, 1115), "Sauerstoff im Gehirn", font=F("black", 38), fill=A(WHITE, k), anchor="mm")
    cx, cy, r = 830, 700, 112; col = RED if sec >= 10 else GOLD
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((12, 12, 30), k), outline=A((80, 80, 110), k), width=14)
    d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * sec / 15, fill=A(col, k), width=14)
    txt(d, (cx, cy - 2), f"{int(sec)} s", font=F("black", 78), fill=A(col, k), anchor="mm")
    if t < V.lt("aus", 1) - 0.05: head(im, d, k, "KEIN SAUERSTOFF", "dein grösstes Problem", subcol=RED)
    else: head(im, d, kl(V, t, "aus", 1), "BEWUSSTLOS", "nach 10 bis 15 Sekunden", subk=kw(V, t, "aus", 1, "10"))

def hose(d, p0, p1, p2, k, w=20):
    pts = [((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1]) for u in np.linspace(0, 1, 24)]
    d.line(pts, fill=A(INK, k), width=w + 10, joint="curve"); d.line(pts, fill=A((230, 150, 60), k), width=w, joint="curve")
    x, y = pts[-1]; d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=A((180, 186, 200), k), outline=A(INK, k), width=5)

def chamber(d, k, air=0.0, t=0.0):
    d.rounded_rectangle([60, 560, 1020, 1170], 120, fill=A((120, 128, 146), k), outline=A(INK, k), width=8)
    for j in range(13):
        for yy in (583, 1147): d.ellipse([170 + j * 60, yy - 9, 188 + j * 60, yy + 9], fill=A((80, 86, 102), k))
    d.rounded_rectangle([104, 604, 976, 1126], 88, fill=A(lerpc((12, 14, 26), (64, 110, 160), air), k))
    d.rectangle([150, 1096, 930, 1112], fill=A((90, 96, 112), k))
    if air > 0:
        rng = random.Random(12)
        for j in range(34):
            u = (t * rng.uniform(0.5, 0.9) + rng.random()) % 1; x = 130 + 820 * ((rng.random() + 0.25 * u) % 1); y = 620 + 460 * u; L = 34
            d.line([x, y, x + 8, y + L], fill=A(WATER, k * air * 0.55 * math.sin(math.pi * u)), width=6)
    cx, cy, r = 835, 725, 78                                           # pressure gauge
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((245, 242, 232), k), outline=A(INK, k), width=7)
    d.arc([cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14], 135, 205, fill=A(RED, k), width=12); d.arc([cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14], 335, 405, fill=A((60, 170, 90), k), width=12)
    a = math.radians(lerp(145, 385, air) + 3 * math.sin(t * 11)); d.line([cx, cy, cx + 52 * math.cos(a), cy + 52 * math.sin(a)], fill=A(INK, k), width=9); d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=A(INK, k))
    txt(d, (cx, cy + 102), "Luftdruck", font=F("black", 34), fill=A(WHITE, k), anchor="mm")

JX, JFLOOR, JS = 480, 1104, 1.12
def jim_pose(im, f, air, face, k=1.0, wob=0.0):
    """f 0 = standing, 1 = lying on his back; feet stay on the floor"""
    h = 380 * JS; rot = 90 * f; a = math.radians(rot)
    cx = JX - math.sin(a) * h * 0.42; cy = JFLOOR - math.cos(a) * h * 0.485 - math.sin(a) * 62
    put(im, suit(air, face), cx + wob, cy, JS, rot, k)

def jim(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); tl = V.wt("jim", 1, "löst"); tz = V.lt("jim", 2); tf = V.lt("jim", 3) - 0.1
    chamber(d, k, 0.0, t)
    off = clamp((t - tl) / 0.35); air = 1 - eio((t - tl) / 0.9); f = eio((t - tf) / 0.8) ** 1.4
    jim_pose(im, f, air, "shut" if t > tf + 0.1 else "open", k, 4 * math.sin(t * 40) * clamp((t - tl) / 0.2) * (1 - clamp((t - tl - 0.8) / 0.3)))
    d = ImageDraw.Draw(im, "RGBA")
    port = (JX + 50, 905); sw = 70 * math.sin((t - tl) * 9) * math.exp(-max(0, t - tl) * 0.7) if off > 0 else 0
    end_ = (lerp(port[0], 640 + sw, eo(off)), lerp(port[1], 930, eo(off)))
    hose(d, (640, 608), (690, 800), end_, k)
    if off > 0 and t < tz:
        rng = random.Random(4)
        for j in range(16):
            u = ((t - tl) * 2.2 + rng.random()) % 1; a = rng.uniform(0.9, 2.3); x = end_[0] + 110 * u * math.cos(a); y = end_[1] + 110 * u * math.sin(a); r = 5 + 12 * u
            d.ellipse([x - r, y - r, x + r, y + r], fill=A(WATER, 0.7 * (1 - u)))
    kz = eo((t - tz) / 0.35) * (1 - clamp((t - tf) / 0.25))
    if kz > 0:                                                          # close-up of the tongue
        x, y, r = 266, 790, 158 * kz
        d.line([(x + r * 0.8, y - 20), (JX - 6, 776)], fill=A(GOLD, kz), width=7)
        d.ellipse([x - r, y - r, x + r, y + r], fill=A((110, 25, 40), kz), outline=A(GOLD, kz), width=10)
        d.rounded_rectangle([x - r * 0.45, y - r * 0.25, x + r * 0.45, y + r * 0.84], r * 0.42, fill=A(TONGUE, kz), outline=A(INK, kz), width=5); d.line([x, y - r * 0.1, x, y + r * 0.55], fill=A((205, 80, 100), kz), width=6)
        bubbles(d, x, y + r * 0.1, t, kz, r * 0.75, 20, 17)
    if t < V.lt("jim", 1) - 0.05: head(im, d, kl(V, t, "jim"), "1966", "NASA-Test, fast luftleere Kammer", subk=kw(V, t, "jim", 0, "ein"), subcol=CYAN)
    elif t < tz - 0.05: head(im, d, kl(V, t, "jim", 1), "SCHLAUCH LOS!", "Jim LeBlanc", subk=kl(V, t, "jim", 1), subcol=GOLD)
    elif t < tf: head(im, d, kl(V, t, "jim", 2), "SPUCKE BLUBBERT", "das Letzte, was er spürt", subk=kl(V, t, "jim", 2))
    else: head(im, d, clamp((t - tf) / 0.3), "ER KIPPT UM", "Jim LeBlanc, 1966", subcol=GOLD)

def luftda(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.3); air = eio((t - V.wt("luftda", 0, "strömt") + 0.2) / 1.6); tw = V.wt("luftda", 0, "wacht"); up = eio((t - tw) / 1.0)
    chamber(d, 1, air, t)
    jim_pose(im, 1 - up, 0.35 + 0.65 * air, "open" if t > tw - 0.05 else "shut", 1); d = ImageDraw.Draw(im, "RGBA")
    hose(d, (640, 608), (690, 800), (640, 930), 1)
    ke = kw(V, t, "luftda", 1, "Ohrenschmerzen", 0.25)
    if ke > 0:
        for s in (-1, 1):
            for j in (-1, 0, 1):
                x0 = JX + s * (72 + 5 * math.sin(t * 14)); y0 = 764 + j * 34; pts = [(x0, y0), (x0 + s * 18, y0 - 12 + j * 5), (x0 + s * 34, y0 + 8 + j * 8), (x0 + s * 54, y0 - 6 + j * 14)]
                d.line(pts, fill=A(RED, ke), width=9, joint="curve")
    if t < V.lt("luftda", 1) - 0.05: head(im, d, kl(V, t, "luftda"), "LUFT ZURÜCK", "Jim wacht auf", subk=kw(V, t, "luftda", 0, "Jim"), subcol=LIME)
    else: head(im, d, kl(V, t, "luftda", 1), "ER LEBT!", "nur Ohrenschmerzen", subk=ke, subcol=LIME)

def end(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); tn = V.wt("end", 1, "90"); tr = V.wt("end", 1, "reinholt")
    # space station wall with an open hatch on the right; Oxi pulls the rope (see post)
    d.rectangle([700, 730, 1080, 1200], fill=A((150, 158, 176), k)); d.line([700, 730, 700, 1200], fill=A(INK, k), width=8)
    for yy in (760, 1170): 
        for xx in range(740, 1080, 60): d.ellipse([xx - 8, yy - 8, xx + 8, yy + 8], fill=A((100, 106, 122), k))
    d.ellipse([735, 775, 1065, 1155], fill=A((90, 96, 114), k), outline=A(INK, k), width=8); d.ellipse([768, 808, 1032, 1122], fill=A((255, 214, 130), k))
    pull = eio((t - V.lt("end", 1)) / max(0.5, tr + 0.6 - V.lt("end", 1))); x, y = lerp(170, 470, pull), 960 + 9 * math.sin(t * 1.7)
    d.line([(x + 60, y - 5), ((x + 900) / 2, y + 40 * (1 - pull)), (850, 985)], fill=A((240, 240, 245), k), width=8, joint="curve")
    put(im, person(1.2, "shut"), x, y, 1.05, -18 + 5 * math.sin(t), k)
    # rescue window
    x0, x1, y0 = 90, 990, 664; w = x1 - x0; X = lambda s_: x0 + w * s_ / 120
    d.rounded_rectangle([x0 - 8, y0 - 30, x1 + 8, y0 + 30], 26, fill=A((12, 12, 30), k), outline=A(WHITE, k), width=5)
    g = clamp((t - V.lt("end", 0)) / max(0.5, tn - V.lt("end", 0))); s_ = 90 * g
    d.rounded_rectangle([x0, y0 - 22, max(x0 + 44, X(s_)), y0 + 22], 20, fill=A(LIME, k))
    kk = clamp((t - tn) / 0.3)
    if kk > 0: d.rounded_rectangle([X(90) + 4, y0 - 22, x1, y0 + 22], 20, fill=A(RED, kk)); d.line([X(90), y0 - 46, X(90), y0 + 46], fill=A(WHITE, kk), width=8)
    txt(d, (X(45), y0 - 1), "Rettung möglich", font=F("black", 36), fill=A((14, 30, 10), k * clamp((g - 0.6) / 0.2)), anchor="mm")
    txt(d, (X(90), y0 - 66), f"rund {int(s_)} s", font=F("black", 48), fill=A(GOLD, k), anchor="mm")
    end_cta(V, im, d, t, "WER HOLT DICH REIN?", "Schreib den Namen!", "in die Kommentare", head_word="kannst")

DRAW = dict(hook=hook, luft=luft, spucke=spucke, dick=dick, kalt=kalt, aus=aus, jim=jim, luftda=luftda, end=end)

def sfx(V, fx):
    story_sfx(V, fx)
    def blub(t0, t1, g=0.1, dt=0.13):
        u, j = t0, 0
        while u < t1: fx.pop(u, 420 + 130 * ((j * 7) % 5), g); u += dt * (0.7 + 0.15 * ((j * 3) % 5)); j += 1
    blub(0.1, 1.9, 0.11); fx.drone(V.wt("hook", 1, "wird"), 2.2, 45, 0.12)
    fx.buzzer(V.wt("luft", 0, "anhalten"), 0.07); fx.rise(V.wt("luft", 2, "dehnt"), 1.3, 200, 700, 0.06); fx.crack(V.wt("luft", 3, "zerreissen"), 0.3)
    fx.rise(V.wt("spucke", 1, "Everest"), 1.2, 700, 350, 0.04); blub(V.wt("spucke", 1, "kocht"), V.lt("spucke", 1, True), 0.06); blub(V.wt("spucke", 2, "reicht"), V.S("spucke")["end"], 0.08)
    fx.rise(V.wt("dick", 0, "schwillt"), 1.5, 120, 320, 0.08); fx.impact(V.wt("dick", 1, "platzt"), 0.45); fx.boing(V.wt("dick", 1, "Haut"), 0.12)
    for j in range(5): fx.tick(V.lt("kalt") + 0.2 + j * 0.4, 0.07)
    fx.ding(V.wt("kalt", 2, "Thermosflasche"), 1568, 0.13)
    for j in range(5): fx.heartbeat(V.lt("aus") + 0.4 + j * 0.95, 0.45 * (1 - j * 0.15))
    fx.drone(V.wt("aus", 1, "bist"), 1.8, 45, 0.12)
    tl = V.wt("jim", 1, "löst"); fx.crack(tl, 0.35); fx.sizzle(tl, 1.3, 0.06); blub(V.lt("jim", 2) + 0.2, V.lt("jim", 2, True), 0.07); fx.impact(V.lt("jim", 3) + 0.65, 0.5)
    fx.whoosh(V.wt("luftda", 0, "strömt"), 1.6, 0.25); fx.ding(V.wt("luftda", 0, "wacht"), 1760, 0.14); fx.beep(V.wt("luftda", 1, "Ohrenschmerzen"), 2400, 0.25, 0.03)
    for j in range(6): fx.tick(V.lt("end", 0) + j * 0.4, 0.06)
    fx.ding(V.wt("end", 1, "90"), 1319, 0.14); fx.boing(V.wt("end", 1, "reinholt"), 0.1)

# Oxi: (x, y, size, flip) per scene; glides between spots
SPOT = dict(hook=(150, 1085, 0.55, False), luft=(900, 880, 0.66, True), spucke=(940, 1045, 0.46, True), dick=(890, 1060, 0.56, True), kalt=(540, 655, 0.5, False),
            aus=(850, 950, 0.5, True), jim=(845, 975, 0.56, True), luftda=(845, 975, 0.56, True), end=(900, 985, 0.56, True))
def post(V, im, t, i):
    sc = V.at(t); n = V.scenes.index(sc); x, y, s, fl = SPOT[sc["key"]]; lt = t - sc["start"]
    if n and lt < 0.35:
        a, b, c, _ = SPOT[V.scenes[n - 1]["key"]]; q = eio(lt / 0.35); x, y, s = lerp(a, x, q), lerp(b, y, q), lerp(c, s, q)
    if n == 0: x -= 300 * (1 - eo(t / 0.4))
    if sc["key"] == "kalt":                                             # next to the freezing man, then between bottle and man
        q = eo((t - V.lt("kalt", 2) + 0.1) / 0.4); x, y, s = lerp(lerp(x, 190, min(1, lt / 0.35)), 530, q), lerp(lerp(y, 900, min(1, lt / 0.35)), 690, q), lerp(0.66, 0.44, q)
    pose, face = _auto(V, t)
    if sc["key"] == "jim" and V.wt("jim", 1, "löst") < t < V.lt("jim", 2) + 0.6: pose, face = "shock", "wow"
    return draw_on(im, x, y, s, pose, face, t, fl)
