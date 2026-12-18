"""Der Strafzettel für die NASA (Fabrik-Short 5, Helmut + Oxi): Skylab-Absturz 1979, Busse von Esperance"""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"nacht": ((14, 10, 34), (120, 52, 40)), "space": ((5, 8, 26), (26, 22, 60)), "orbit": ((6, 18, 48), (22, 56, 104)),
          "outback": ((40, 96, 170), (226, 150, 92)), "stadt": ((52, 120, 190), (180, 210, 220)), "meer": ((20, 60, 120), (60, 140, 190)),
          "radio": ((36, 24, 60), (112, 60, 96)), "amt": ((44, 34, 30), (110, 82, 58))}
STAR_WEIGHT = {"nacht": 0.7, "space": 1.0, "orbit": 0.8}
MUSIC = {"mood": "playful"}
def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "absturz": return "nacht" if t < V.lt("absturz", 1) - 0.1 else "outback"
    if k == "zahlt": return "amt" if t < V.lt("zahlt", 1) - 0.1 else "radio" if t < V.lt("zahlt", 2) - 0.1 else "amt"
    return dict(hook="nacht", station="orbit", sinkt="space", chance="space", busse="outback", teen="meer", end="nacht")[k]
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass
INK, STEEL, PALE, GOLDF, PAPER = (20, 16, 30), (150, 160, 176), (236, 238, 244), (214, 170, 70), (252, 246, 222)
GREEN = (70, 170, 80)
Q = 3
_c = {}
def put(im, spr, x, y, s=1.0, rot=0.0, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    spr = spr.resize((max(2, int(spr.width * s / Q)), max(2, int(spr.height * s / Q))), Image.LANCZOS)
    if rot: spr = spr.rotate(rot, expand=True, resample=Image.BICUBIC)
    paste_c(im, spr, x, y, a)

# ---------------------------------------------------------------- sprites (drawn 3x, cached)
def skylab():
    """Skylab side view: workshop cylinder, one solar wing, gold sun shade, telescope mount with 4 windmill panels; 640 x 360"""
    if "sky" in _c: return _c["sky"]
    im = Image.new("RGBA", (640 * Q, 360 * Q), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = lambda x0, y0, x1, y1, c, w=5, r=0: d.rounded_rectangle([x0 * Q, y0 * Q, x1 * Q, y1 * Q], r * Q, fill=c, outline=INK, width=w * Q)
    # solar wing (the one that survived the launch), below the workshop
    d.rectangle([250 * Q, 214 * Q, 262 * Q, 262 * Q], fill=STEEL)
    R(120, 258, 400, 318, (44, 70, 150), 5, 6)
    for x in range(150, 400, 36): d.line([x * Q, 260 * Q, x * Q, 316 * Q], fill=(110, 140, 210), width=3 * Q)
    d.line([122 * Q, 288 * Q, 398 * Q, 288 * Q], fill=(110, 140, 210), width=3 * Q)
    R(80, 120, 420, 220, (232, 232, 236), 6, 30)                                        # orbital workshop
    R(150, 112, 360, 140, GOLDF, 4, 10)                                                 # gold parasol (sun shade)
    for x in range(170, 360, 30): d.line([x * Q, 114 * Q, (x + 14) * Q, 138 * Q], fill=(170, 130, 40), width=3 * Q)
    for x in (130, 380): d.line([x * Q, 124 * Q, x * Q, 216 * Q], fill=(190, 192, 200), width=4 * Q)
    R(420, 144, 500, 196, (210, 212, 220), 5, 10)                                       # airlock / docking adapter
    R(500, 150, 560, 190, (190, 194, 204), 5, 8)
    # telescope mount on top with four windmill panels
    d.line([470 * Q, 144 * Q, 470 * Q, 92 * Q], fill=STEEL, width=8 * Q)
    R(440, 56, 500, 100, (226, 226, 232), 5, 12)
    for a in (40, 140, 220, 320):
        r = math.radians(a); cx, cy = 470 + 105 * math.cos(r), 78 + 62 * math.sin(r)
        pts = [(cx + 60 * math.cos(r + p) * (1 if j % 2 == 0 else 0.9), cy + 30 * math.sin(r + p)) for j, p in enumerate((0.7, 2.4, 3.9, 5.6))]
        d.line([470 * Q, 78 * Q, cx * Q, cy * Q], fill=STEEL, width=4 * Q)
        d.polygon([(x * Q, y * Q) for x, y in pts], fill=(44, 70, 150), outline=INK)
    R(40, 150, 80, 190, (200, 202, 210), 4, 8)                                          # engine end
    _c["sky"] = im; return im

def ticket(paid=False, filled=1.0):
    """Esperance littering ticket, 360 x 480"""
    key = ("tk", paid, round(filled, 2))
    if key in _c: return _c[key]
    im = Image.new("RGBA", (360 * Q, 480 * Q), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8 * Q, 8 * Q, 352 * Q, 472 * Q], 14 * Q, fill=PAPER if not paid else (246, 236, 196), outline=INK, width=6 * Q)
    d.rectangle([14 * Q, 14 * Q, 346 * Q, 96 * Q], fill=(220, 60, 52))
    d.text((180 * Q, 56 * Q), "STRAFZETTEL", font=F("black", 46 * Q), fill=WHITE, anchor="mm")
    d.text((180 * Q, 126 * Q), "Esperance, Australien", font=F("black", 26 * Q), fill=(90, 80, 80), anchor="mm")
    rows = [("An:", "NASA"), ("Grund:", "Littering"), ("Betrag:", "400 $")]
    for j, (a, b) in enumerate(rows):
        y = 190 + j * 82
        d.text((36 * Q, y * Q), a, font=F("black", 30 * Q), fill=(110, 100, 100), anchor="lm")
        d.line([150 * Q, (y + 22) * Q, 330 * Q, (y + 22) * Q], fill=(190, 180, 170), width=3 * Q)
        if filled > j / 3 + 0.05: d.text((156 * Q, y * Q), b, font=F("black", (40 if j == 2 else 34) * Q), fill=(20, 40, 140) if j < 2 else (200, 40, 40), anchor="lm")
    for j in range(3): d.line([36 * Q, (440 - j * 0) * Q, 324 * Q, 440 * Q], fill=(200, 190, 180), width=2 * Q)
    d.text((180 * Q, 420 * Q), "Shire of Esperance", font=F("black", 22 * Q), fill=(120, 110, 110), anchor="mm")
    _c[key] = im; return im

AUS = [(113.5, -22), (114, -26), (115, -34), (117.5, -35), (123.5, -34), (129, -31.6), (131, -31.6), (135, -34.8), (137.5, -35.6), (138.5, -34.6), (140, -38),
       (144, -38.4), (146.5, -39.1), (150, -37.5), (153.6, -28), (153, -25), (149, -20.6), (146, -18), (145.4, -15), (143.6, -14), (142.5, -10.7), (141.6, -13),
       (141.5, -16.6), (140, -17.6), (137, -16), (135.5, -14.6), (136.8, -12.2), (132, -11.3), (130, -13), (129, -14.9), (127, -14), (125, -15), (122.2, -17.3),
       (121, -19.5), (117, -20.7), (114, -21.8)]
TAS = [(144.7, -40.7), (148.3, -40.9), (148, -43.2), (146, -43.6)]
def aus_xy(cx, cy, s): return lambda lon, lat: (cx + (lon - 133.5) * s, cy + (-lat - 26.5) * s * 1.12)
def australia(d, cx, cy, s, k, col=(214, 132, 70)):
    P = aus_xy(cx, cy, s)
    for poly in (AUS, TAS):
        pts = [P(*p) for p in poly]; d.polygon(pts, fill=A(col, k)); d.line(pts + pts[:1], fill=A(INK, k), width=6, joint="curve")
    return P

def bill(d, x, y, a, k, s=1.0):
    pts = [(x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))) for u, v in ((-62, -30), (62, -30), (62, 30), (-62, 30))]
    d.polygon(pts, fill=A((120, 190, 110), k), outline=A((30, 80, 40), k)); txt(d, (x, y), "$", font=F("black", int(40 * s)), fill=A((30, 80, 40), k), anchor="mm")

def plane(d, x, y, s, k, ang=0.0):
    R = lambda pts: [(x + s * (u * math.cos(ang) - v * math.sin(ang)), y + s * (u * math.sin(ang) + v * math.cos(ang))) for u, v in pts]
    d.polygon(R([(-90, -12), (70, -12), (96, 0), (70, 12), (-90, 12)]), fill=A(PALE, k), outline=A(INK, k))
    d.polygon(R([(-10, 0), (20, 0), (-20, 70), (-40, 70)]), fill=A((200, 206, 220), k), outline=A(INK, k))
    d.polygon(R([(-10, 0), (20, 0), (-20, -70), (-40, -70)]), fill=A((200, 206, 220), k), outline=A(INK, k))
    d.polygon(R([(-80, 0), (-66, 0), (-86, 30), (-96, 30)]), fill=A((200, 206, 220), k), outline=A(INK, k))

def person(d, x, y, r, col, k):
    d.ellipse([x - r * 0.42, y - r, x + r * 0.42, y - r * 0.16], fill=A(col, k)); d.pieslice([x - r * 0.7, y - r * 0.1, x + r * 0.7, y + r * 1.3], 180, 360, fill=A(col, k))

def falling(im, d, t, k, x, y, s=1.0):
    """burning Skylab streaking down to the right, with flame trail"""
    for j in range(16):
        q = j / 16; tx, ty = x - 330 * q * s, y - 230 * q * s; r = (70 - 40 * q) * s * (0.9 + 0.1 * math.sin(t * 30 + j))
        d.ellipse([tx - r, ty - r, tx + r, ty + r], fill=A(lerpc((255, 240, 170), (255, 90, 30), q), k * (0.55 - 0.3 * q)))
    put(im, skylab(), x, y, 0.62 * s, -32 + 2 * math.sin(t * 6), k)
    return ImageDraw.Draw(im, "RGBA")

# ---------------------------------------------------------------- scenes
def hook(V, im, d, t, sc):
    t1 = V.lt("hook", 1) - 0.1
    sweep = (t * 0.06) % 1
    d = falling(im, d, t, 1, 420 + 30 * sweep, 760 + 20 * sweep, 1.0)
    kt = clamp((t + 0.25) / 0.3)
    if kt > 0: put(im, ticket(), 700, 900, 1.05 * back(kt), 8 * math.sin(t * 2.2), kt); d = ImageDraw.Draw(im, "RGBA")
    if t < t1:
        head(im, d, clamp((t + 0.15) / 0.25), "STRAFZETTEL", "für eine Raumstation", subk=kw(V, t, "hook", 0, "Strafzettel"))
    else:
        kq = clamp((t - t1) / 0.3)
        txt(d, (700, 1150), "?", font=F("black", 160), fill=A(GOLD, kq), anchor="mm")
        head(im, d, kq, "WER HAT BEZAHLT?", "30 Jahre später …", subk=kw(V, t, "hook", 1, "30"), subcol=GOLD)

def station(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("station", 1) - 0.1
    if t < t1:
        paste_c(im, earthp(360, 0.3 + t * 0.012), 520, 1580, k); d = ImageDraw.Draw(im, "RGBA")
        put(im, skylab(), 470 + 30 * math.sin(t * 0.4), 820 + 8 * math.sin(t * 1.1), 1.2, 3 * math.sin(t * 0.5), k); d = ImageDraw.Draw(im, "RGBA")
        kd = kw(V, t, "station", 0, "1973")
        if kd > 0: pill_k(d, 470, 1080, "Start: 1973", F("black", 46), A(WHITE, kd), (20, 20, 40, int(230 * kd)))
        head(im, d, k, "SKYLAB", "erste Raumstation der USA", subk=kw(V, t, "station", 0, "erste"), subcol=CYAN)
    else:
        kk = eo((t - t1) / 0.35); tilt = 4 * eio((t - V.wt("station", 1, "50")) / 1.0) - 4 * clamp((t - t1) / 0.5) + 4
        cx, cy = 450, 880; ang = math.radians(tilt - 4 + 4)
        d.polygon([(cx - 40, 1150), (cx + 40, 1150), (cx, cy)], fill=A(STEEL, kk), outline=A(INK, kk))
        ex, ey = 330 * math.cos(ang), 330 * math.sin(ang)
        d.line([cx - ex, cy - ey, cx + ex, cy + ey], fill=A(STEEL, kk), width=16)
        lx, ly, rx, ry = cx - ex, cy - ey, cx + ex, cy + ey
        for x, y in ((lx, ly), (rx, ry)):
            d.line([x, y, x - 110, y + 120], fill=A(INK, kk), width=4); d.line([x, y, x + 110, y + 120], fill=A(INK, kk), width=4)
            d.chord([x - 150, y + 60, x + 150, y + 180], 0, 180, fill=A((120, 128, 146), kk), outline=A(INK, kk), width=5)
        put(im, skylab(), lx, ly + 60, 0.42, 0, kk); d = ImageDraw.Draw(im, "RGBA")
        n = int(50 * clamp((t - V.wt("station", 1, "So") + 0.2) / 1.0))
        for j in range(n):
            c, r = j % 10, j // 10; car(d, rx - 117 + c * 26, ry + 112 - r * 30, 0.075, kk, 0, ((220, 60, 60), (60, 120, 220), (240, 190, 60), (90, 180, 90))[j % 4])
        if n > 0: pill_k(d, rx, ry + 230, f"{n} Autos", F("black", 44), A(WHITE, kk), (20, 20, 40, int(230 * kk)))
        pill_k(d, lx, ly + 230, "Skylab", F("black", 44), A(WHITE, kk), (20, 20, 40, int(230 * kk)))
        head(im, d, kk, "77 TONNEN", "so schwer wie rund 50 Autos", subk=kw(V, t, "station", 1, "So"), subcol=GOLD)

def sinkt(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("sinkt", 1) - 0.1; u = t - sc["start"]
    sx, sy = 180, 760                                                                 # sun upper left
    for j in range(5): d.ellipse([sx - 110 - j * 22, sy - 110 - j * 22, sx + 110 + j * 22, sy + 110 + j * 22], fill=A((255, 200, 90), k * 0.08))
    for j in range(12):
        a = j * math.pi / 6 + t * 0.4; d.line([sx + 120 * math.cos(a), sy + 120 * math.sin(a), sx + (150 + 18 * math.sin(t * 5 + j)) * math.cos(a), sy + (150 + 18 * math.sin(t * 5 + j)) * math.sin(a)], fill=A(GOLD, k), width=8)
    d.ellipse([sx - 100, sy - 100, sx + 100, sy + 100], fill=A((255, 214, 100), k), outline=A((255, 150, 40), k), width=8)
    ex, ey, er = 560, 1320, 330
    grow = eio((t - V.wt("sinkt", 0, "bläht")) / 1.4)
    for j in range(8):
        r = er + 20 + j * (8 + 10 * grow); d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=A((120, 180, 255), k * (0.10 - 0.01 * j) * (0.6 + 0.6 * grow)))
    paste_c(im, earthp(er, 0.5 + t * 0.012), ex, ey, k); d = ImageDraw.Draw(im, "RGBA")
    # orbit: circle that spirals in after "gebremst"
    dr = eio((t - V.wt("sinkt", 1, "gebremst")) / 1.8) if t > t1 else 0
    pts = []
    for j in range(90):
        a = math.pi * (1.05 + j / 90 * 0.9); r = er + 230 - dr * 140 * (j / 90)
        pts.append((ex + r * math.cos(a), ey + r * 0.9 * math.sin(a)))
    for j in range(0, 89, 3): d.line([pts[j], pts[j + 1]], fill=A(WHITE, k * 0.7), width=5)
    p = (u * 0.18) % 1 if t < t1 else min(0.98, 0.55 + (t - t1) * 0.12)
    x, y = pts[int(p * 89)]
    put(im, skylab(), x, y, 0.34, 0, k); d = ImageDraw.Draw(im, "RGBA")
    if t > t1:
        for j in range(6): d.line([x + 40 + j * 14, y - 30 + j * 12, x + 90 + j * 14, y - 30 + j * 12], fill=A(CYAN, 0.5 * clamp((t - t1) / 0.4)), width=4)
        head(im, d, clamp((t - t1) / 0.3), "SKYLAB SINKT", "gebremst von der Luft", subk=kw(V, t, "sinkt", 1, "gebremst"), subcol=RED)
    else:
        head(im, d, k, "DIE SONNE HEIZT EIN", "Die Lufthülle bläht sich auf", subk=kw(V, t, "sinkt", 0, "bläht"), subcol=GOLD)

def chance(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("chance", 1) - 0.1
    if t < t1:
        paste_c(im, earthp(300, 1.2 + t * 0.05), 450, 870, k); d = ImageDraw.Draw(im, "RGBA")
        rng = random.Random(4)
        for j in range(7):
            a, q = rng.uniform(0, 6.28), rng.uniform(0.2, 0.85); x, y = 450 + 300 * q * math.cos(a), 870 + 300 * q * math.sin(a)
            kk = clamp((t - sc["start"] - 0.2 - j * 0.22) / 0.25) * (0.6 + 0.4 * math.sin(t * 6 + j))
            d.ellipse([x - 26, y - 26, x + 26, y + 26], outline=A(RED, kk), width=7); txt(d, (x, y - 54), "?", font=F("black", 52), fill=A(RED, kk), anchor="mm")
        head(im, d, k, "WO KOMMT SIE RUNTER?", "niemand weiss es genau")
    else:
        kk = eo((t - t1) / 0.3); n = int(152 * clamp((t - t1 - 0.1) / 1.6))
        for j in range(152):
            c, r = j % 12, j // 12; x, y = 120 + c * 56, 640 + r * 40
            if j < n: person(d, x, y, 16, RED if j == 76 else (200, 206, 220), kk)
        kr = kw(V, t, "chance", 1, "152")
        if kr > 0: pill_k(d, 430, 1190, "1 : 152", F("black", 64), A(WHITE, kr), (200, 40, 40, int(240 * kr)))
        head(im, d, kk, "1 ZU 152", "Chance, dass ein Mensch getroffen wird", subk=kw(V, t, "chance", 1, "Chance"), subcol=GOLD)

def absturz(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("absturz", 1) - 0.1; t2 = V.lt("absturz", 2) - 0.1
    if t < t1:
        tb = V.wt("absturz", 0, "zerbricht"); u = max(0, t - tb)
        if u <= 0:
            d = falling(im, d, t, k, 520, 860, 0.95)
            date_card(d, 260, 1010, kw(V, t, "absturz", 0, "11"), "11. JULI", "1979", 0.55)
        else:
            rng = random.Random(7)
            for j in range(9):
                a = rng.uniform(-0.4, 1.2); sp = rng.uniform(80, 220); x, y = 520 + sp * u * math.cos(a), 860 + sp * u * math.sin(a) * 0.6 + 60 * u * u
                for q in range(6): r = (22 - q * 3) * rng.uniform(0.7, 1.3); d.ellipse([x - q * 18 - r, y - q * 12 - r, x - q * 18 + r, y - q * 12 + r], fill=A(lerpc((255, 240, 170), (255, 80, 30), q / 6), 0.8 - q * 0.12))
                s = rng.uniform(14, 34); d.polygon([(x - s, y), (x, y - s * 0.6), (x + s * 0.8, y + s * 0.5)], fill=A((200, 200, 210), 1), outline=A(INK, 1))
        head(im, d, k, "11. JULI 1979", "Skylab zerbricht", subk=kw(V, t, "absturz", 0, "zerbricht"), subcol=RED)
    else:
        kk = eo((t - t1) / 0.35); P = australia(d, 470, 860, 21, kk)
        x0, y0 = P(121.9, -33.9); x1, y1 = P(126.5, -30.6)
        u = t - t1
        for j in range(26):
            q = j / 25; ts = 0.15 + q * 1.4; v = clamp((u - ts) / 0.4)
            if v <= 0: continue
            x, y = lerp(x0 - 60, x1, q) + 10 * math.sin(j * 3), lerp(y0 + 10, y1, q) + 8 * math.cos(j * 5)
            yy = y - 160 * (1 - v)
            d.ellipse([x - 9, yy - 9, x + 9, yy + 9], fill=A((255, 120, 40) if v < 1 else (255, 220, 120), kk))
            if v < 1: d.line([x - 40 * (1 - v), yy - 60 * (1 - v), x, yy], fill=A((255, 200, 90), kk * 0.8), width=5)
        d.ellipse([x0 - 10, y0 - 10, x0 + 10, y0 + 10], fill=A(WHITE, kk), outline=A(INK, kk), width=4)
        pill_k(d, x0 - 30, y0 + 70, "Esperance", F("black", 38), A(WHITE, kk), (20, 20, 40, int(220 * kk)))
        if t < t2:
            head(im, d, kk, "TRÜMMERREGEN", "über Westaustralien", subk=kw(V, t, "absturz", 1, "Westaustralien"), subcol=GOLD)
        else:
            kc = clamp((t - t2) / 0.35); cx, cy = 760, 700
            d.ellipse([cx - 90 * back(kc), cy - 90 * back(kc), cx + 90 * back(kc), cy + 90 * back(kc)], fill=A(GREEN, kc), outline=A(WHITE, kc), width=8)
            d.line([(cx - 42, cy + 2), (cx - 10, cy + 36), (cx + 46, cy - 34)], fill=A(WHITE, kc), width=20, joint="curve")
            head(im, d, kc, "NIEMAND VERLETZT", "zum Glück", subk=kw(V, t, "absturz", 2, "Glück"), subcol=LIME)

def sign(d, x, y, k, text):
    d.rectangle([x - 10, y + 60, x + 10, 1150], fill=A(STEEL, k), outline=A(INK, k), width=4)
    d.rounded_rectangle([x - 230, y - 70, x + 230, y + 70], 18, fill=A((30, 110, 70), k), outline=A(WHITE, k), width=8)
    txt(d, (x, y - 6), text, font=F("black", 64), fill=A(WHITE, k), anchor="mm"); txt(d, (x, y + 44), "Westaustralien", font=F("black", 28), fill=A((200, 230, 210), k), anchor="mm")

def busse(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("busse", 1) - 0.1
    d.rectangle([0, 1100, W, 1160], fill=A((196, 120, 64), k))
    if t < t1:
        sign(d, 300, 720, k, "ESPERANCE")
        ka = kw(V, t, "busse", 0, "Abfall")
        for j, (x, s, r) in enumerate(((620, 46, 20), (760, 70, -14), (860, 36, 40))):
            d.polygon([(x - s, 1100), (x - s * 0.3, 1100 - s * 1.2), (x + s, 1100 - s * 0.6), (x + s * 0.8, 1100)], fill=A((180, 184, 196), k), outline=A(INK, k))
        if ka > 0:
            for j, x in enumerate((620, 760, 860)):
                y = 1000 - 40 * math.sin(t * 3 + j); d.line([x, y + 30, x, 1060], fill=A(RED, ka), width=5)
                d.polygon([(x - 20, y), (x + 20, y), (x, y + 30)], fill=A(RED, ka))
        head(im, d, k, "DAS IST ABFALL!", "sagt die Kleinstadt Esperance", subk=kw(V, t, "busse", 0, "Kleinstadt"), subcol=GOLD)
    else:
        kk = eo((t - t1) / 0.35); f = clamp((t - V.wt("busse", 1, "Busse")) / 1.6)
        put(im, ticket(False, round(f * 12) / 12), 420, 860 + 8 * math.sin(t * 1.5), 1.15, -3, kk); d = ImageDraw.Draw(im, "RGBA")
        ks = kw(V, t, "busse", 1, "Littering", 0.3)
        if ks > 0: stamp(im, "LITTERING", RED, 440, 1060, ks, rot=-10, size=72)
        head(im, d, kk, "400 DOLLAR BUSSE", "wegen Littering", subk=kw(V, t, "busse", 1, "Littering"), subcol=RED)

def teen(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("teen", 1) - 0.1
    if t < t1:
        P = australia(d, 300, 1000, 12, k)
        ax, ay = P(121.9, -33.9); bx, by = 860, 640
        d.polygon([(800, 560), (1080, 560), (1080, 760), (930, 720), (880, 660)], fill=A((120, 170, 90), k), outline=A(INK, k))
        d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=A(RED, k), outline=A(WHITE, k), width=4)
        pill_k(d, 900, 800, "San Francisco", F("black", 38), A(WHITE, k), (20, 20, 40, int(220 * k)))
        q = eio((t - V.wt("teen", 0, "fliegt")) / 2.2); pts = []
        for j in range(41):
            s = j / 40; pts.append((lerp(ax, bx, s), lerp(ay, by, s) - 260 * math.sin(math.pi * s)))
        for j in range(0, int(q * 40), 2): d.line([pts[j], pts[j + 1]], fill=A(WHITE, k), width=5)
        i = min(39, int(q * 40)); x, y = pts[i]; ang = math.atan2(pts[i + 1][1] - y, pts[i + 1][0] - x)
        plane(d, x, y, 0.8, k, ang)
        head(im, d, k, "AB NACH AMERIKA", "17 Jahre alt, mit Trümmern im Gepäck", subk=kw(V, t, "teen", 0, "17"), subcol=CYAN)
    else:
        kk = eo((t - t1) / 0.35); y = lerp(1300, 860, kk)
        d.rectangle([180, y - 260, 720, y + 260], fill=A((240, 236, 224), kk), outline=A(INK, kk), width=6)
        txt(d, (450, y - 210), "DIE ZEITUNG", font=F("black", 54), fill=A(INK, kk), anchor="mm"); d.line([200, y - 170, 700, y - 170], fill=A(INK, kk), width=5)
        txt(d, (450, y - 110), "10'000 $", font=F("black", 96), fill=A((200, 40, 40), kk), anchor="mm")
        txt(d, (450, y - 30), "für das erste Skylab-Stück", font=F("black", 32), fill=A(INK, kk), anchor="mm")
        for j in range(6): d.line([220, y + 30 + j * 34, 680 - (j % 3) * 60, y + 30 + j * 34], fill=A((170, 166, 156), kk), width=10)
        km = kw(V, t, "teen", 1, "10")
        if km > 0:
            rng = random.Random(3)
            for j in range(18):
                x = rng.choice((rng.uniform(70, 160), rng.uniform(760, 1010))); yy = 560 + ((rng.random() * 600 + (t - t1) * rng.uniform(160, 300)) % 620)
                bill(d, x, yy, math.sin(t * 2 + j), km, 0.9)
        head(im, d, kk, "10'000 DOLLAR!", "Belohnung für die Trümmer", subk=km, subcol=LIME)

def micro(d, x, y, k, t):
    d.rounded_rectangle([x - 50, y - 130, x + 50, y + 20], 50, fill=A((60, 62, 74), k), outline=A(INK, k), width=6)
    for j in range(5): d.line([x - 40, y - 100 + j * 22, x + 40, y - 100 + j * 22], fill=A((120, 124, 140), k), width=4)
    d.arc([x - 80, y - 60, x + 80, y + 70], 0, 180, fill=A(STEEL, k), width=10); d.rectangle([x - 8, y + 70, x + 8, y + 170], fill=A(STEEL, k))
    d.rounded_rectangle([x - 80, y + 160, x + 80, y + 190], 12, fill=A((60, 62, 74), k))
    for j in range(3):
        r = 110 + j * 50 + 20 * ((t * 1.5) % 1)
        for g in (-1, 1): d.arc([x - r, y - 60 - r, x + r, y - 60 + r], -35 if g > 0 else 145, 35 if g > 0 else 215, fill=A(CYAN, k * (0.8 - j * 0.2)), width=8)

def zahlt(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("zahlt", 1) - 0.1; t2 = V.lt("zahlt", 2) - 0.1
    if t < t1:
        put(im, ticket(), 330, 870, 0.95, -4, k); d = ImageDraw.Draw(im, "RGBA")
        y = 1979 + int(30 * clamp((t - V.wt("zahlt", 0, "NASA")) / 1.4))
        calendar(d, 720, 860, 1.0, k, y, 6 * math.sin(t * 3))
        head(im, d, k, "NASA ZAHLT NIE", "Jahr um Jahr", subk=kw(V, t, "zahlt", 0, "NASA"), subcol=RED)
    elif t < t2:
        kk = eo((t - t1) / 0.35); micro(d, 300, 820, kk, t)
        jx, jy = 740, 960
        d.rounded_rectangle([jx - 130, jy - 150, jx + 130, jy + 150], 40, fill=A((200, 230, 255), kk * 0.5), outline=A(WHITE, kk), width=7)
        fill = clamp((t - t1 - 0.5) / 2.4)
        d.rounded_rectangle([jx - 118, jy + 138 - 270 * fill, jx + 118, jy + 138], 30, fill=A(GOLD, kk))
        rng = random.Random(5)
        for j in range(14):
            ts = t1 + 0.4 + j * 0.2; u = clamp((t - ts) / 0.6)
            if 0 < u < 1: x = lerp(rng.uniform(420, 1040), jx, u); yy = lerp(560, jy - 100, u) - 120 * math.sin(math.pi * u); d.ellipse([x - 22, yy - 22, x + 22, yy + 22], fill=A(GOLD, kk), outline=A((160, 110, 20), kk), width=5)
        txt(d, (jx, jy - 200), "400 $", font=F("black", 60), fill=A(WHITE, kk), anchor="mm")
        head(im, d, kk, "2009: SPENDEN", "Radiomoderator aus Kalifornien", subk=kw(V, t, "zahlt", 1, "Radiomoderator"), subcol=CYAN)
    else:
        kk = eo((t - t2) / 0.35); put(im, ticket(True), 430, 860 + 6 * math.sin(t * 1.5), 1.1, -3, kk); d = ImageDraw.Draw(im, "RGBA")
        ks = kw(V, t, "zahlt", 2, "Fall", 0.3)
        if ks > 0: stamp(im, "BEZAHLT", GREEN, 450, 900, ks, rot=-12, size=96)
        if t > V.lt("zahlt", 3) - 0.1:
            rng = random.Random(21); u = t - V.lt("zahlt", 3) + 0.1
            for j in range(40):
                px = rng.uniform(40, 1040); py = 560 + ((rng.random() * 600 + u * rng.uniform(120, 260)) % 600); w = 10 + 8 * abs(math.sin(t * 6 + j)); d.rectangle([px - w / 2, py - 9, px + w / 2, py + 9], fill=A((ORANGE, GOLD, CYAN, LIME, PINK)[j % 5], clamp(u * 4)))
        head(im, d, kk, "FALL ERLEDIGT!", "nach 30 Jahren", subk=ks, subcol=LIME)

def end(V, im, d, t, sc):
    # same picture as the first frame of the hook: burning Skylab and the ticket (seamless loop)
    sweep = (t * 0.06) % 1
    d = falling(im, d, t, 1, 420 + 30 * sweep, 760 + 20 * sweep, 1.0)
    put(im, ticket(), 700, 900, 1.05, 8 * math.sin(t * 2.2), 1); d = ImageDraw.Draw(im, "RGBA")
    end_cta(V, im, d, t, "HÄTTE DIE NASA ZAHLEN MÜSSEN?", "JA oder NEIN?", "Schreib es in die Kommentare")

DRAW = dict(hook=hook, station=station, sinkt=sinkt, chance=chance, absturz=absturz, busse=busse, teen=teen, zahlt=zahlt, end=end)

def sfx(V, fx):
    story_sfx(V, fx); W_ = V.wt
    fx.rumble(0.0, 2.0, 0.25); fx.impact(W_("hook", 0, "Strafzettel"), 0.5); fx.lib("drumroll", V.lt("hook", 1), 0.12)
    fx.ding(W_("station", 0, "1973"), 1568, 0.12); fx.impact(V.lt("station", 1), 0.4)
    for j in range(8): fx.tick(W_("station", 1, "So") + j * 0.17, 0.05)
    fx.rise(V.lt("sinkt"), 1.6, 300, 800, 0.05); fx.lib("wrong", W_("sinkt", 1, "gebremst"), 0.12)
    fx.lib("tick_loop", V.lt("chance") + 0.1, 0.06); fx.impact(W_("chance", 1, "152"), 0.5); fx.lib("oxi_jump", V.lt("chance", 2), 0.12)
    tb = W_("absturz", 0, "zerbricht"); fx.lib("explosion", tb - 0.05, 0.25); fx.crackles(tb, tb + 1.2, 30, 0.08)
    for j in range(5): fx.pop(V.lt("absturz", 1) + 0.3 + j * 0.28, 500, 0.12)
    fx.lib("correct", V.lt("absturz", 2), 0.14)
    fx.impact(W_("busse", 0, "Abfall"), 0.45); fx.lib("sting", W_("busse", 1, "Littering"), 0.16); fx.boing(V.lt("busse", 2), 0.12)
    fx.whoosh(W_("teen", 0, "fliegt"), 1.2, 0.18); fx.lib("correct", W_("teen", 1, "10"), 0.14)
    for j in range(6): fx.tick(V.lt("zahlt") + 0.4 + j * 0.24, 0.06)
    fx.lib("radio", V.lt("zahlt", 1), 0.08)
    for j in range(6): fx.pop(V.lt("zahlt", 1) + 0.5 + j * 0.3, 900, 0.08)
    fx.impact(W_("zahlt", 2, "Fall"), 0.5); fx.chime(V.lt("zahlt", 3) - 0.1)

# Oxi: (x, y, size, flip); glides between spots
def spot(V, t):
    k = V.at(t)["key"]
    if k == "station": return (930, 1050, 0.5, True) if t < V.lt("station", 1) - 0.1 else (960, 1110, 0.4, True)
    if k == "chance": return (880, 1020, 0.58, True) if t < V.lt("chance", 1) - 0.1 else (930, 1110, 0.42, True) if t < V.lt("chance", 2) - 0.1 else (880, 1000, 0.66, True)
    if k == "absturz": return (900, 1050, 0.52, True) if t < V.lt("absturz", 1) - 0.1 else (940, 1080, 0.46, True)
    if k == "busse": return (930, 830, 0.5, True) if t < V.lt("busse", 1) - 0.1 else (860, 980, 0.62, True)
    if k == "teen": return (920, 1060, 0.46, True) if t < V.lt("teen", 1) - 0.1 else (900, 1040, 0.56, True)
    if k == "zahlt": return (920, 1080, 0.44, True) if t < V.lt("zahlt", 2) - 0.1 else (860, 1000, 0.62, True)
    return dict(hook=(930, 1080, 0.48, True), sinkt=(940, 960, 0.46, True), end=(930, 1080, 0.48, True))[k]
def post(V, im, t, i):
    x = y = s = 0.0; n = 8
    for j in range(n): a, b, c, fl = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n
    fl = spot(V, t)[3]
    if t < 0.4: x += 300 * (1 - eo(t / 0.4))
    pose, face = _auto(V, t)
    if V.wt("absturz", 0, "zerbricht") < t < V.lt("absturz", 1): pose, face = "shock", "wow"
    return draw_on(im, x, y, s, pose, face, t, fl)
