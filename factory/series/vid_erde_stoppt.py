"""Was wäre, wenn die Erde plötzlich stehen bleibt? (Fabrik-Short, Oxi + Helmut)"""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((4, 6, 22), (22, 18, 52)), "tag": ((34, 60, 120), (96, 130, 170)), "sturm": ((18, 22, 34), (66, 70, 84)),
          "eis": ((30, 66, 112), (110, 160, 196))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=52, bpm=104, seed=1612, minor=True)
def theme_for(V, t): return {"tempo": "tag", "sturm": "sturm", "meer": "sturm", "pingu": "eis"}.get(V.at(t)["key"], "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass
KMH = 1136                      # Zürich 47.4° N: 315,6 m/s

# ---------------------------------------------------------------- sprites (drawn 3x, scaled down)
def _spr(w, h, fn):
    im = Image.new("RGBA", (w * 3, h * 3), (0, 0, 0, 0)); fn(ImageDraw.Draw(im), 3)
    return im.resize((w, h), Image.LANCZOS)
INK = (20, 16, 30)
def _person(d, q):
    def L(p, w, c):
        p = [(x * q, y * q) for x, y in p]
        for ww, cc in ((w + 8, INK), (w, c)):
            d.line(p, fill=cc, width=int(ww * q), joint="curve")
            for x, y in (p[0], p[-1]): d.ellipse([x - ww * q / 2, y - ww * q / 2, x + ww * q / 2, y + ww * q / 2], fill=cc)
    def E(x, y, r, c, o=True):
        if o: d.ellipse([(x - r - 4) * q, (y - r - 4) * q, (x + r + 4) * q, (y + r + 4) * q], fill=INK)
        d.ellipse([(x - r) * q, (y - r) * q, (x + r) * q, (y + r) * q], fill=c)
    skin, shirt, jeans = (255, 205, 165), (255, 205, 60), (70, 110, 200)
    L([(105, 165), (70, 205), (80, 250)], 24, jeans); L([(135, 165), (172, 200), (205, 190)], 24, jeans)
    L([(95, 110), (45, 85), (25, 45)], 18, skin); L([(145, 110), (195, 90), (222, 55)], 18, skin)
    L([(120, 108), (120, 160)], 54, shirt)
    E(120, 58, 36, skin)
    d.pieslice([84 * q, 18 * q, 156 * q, 90 * q], 180, 360, fill=(110, 60, 35))
    for x in (107, 134): E(x, 58, 7, (255, 255, 255), False); E(x + 1, 58, 3.5, INK, False)
    d.ellipse([111 * q, 70 * q, 129 * q, 88 * q], fill=(120, 30, 40))
PERSON = _spr(250, 280, _person)
def _pingu(d, q):
    def E(b, c): d.ellipse([v * q for v in b], fill=c)
    E((36, 226, 84, 250), (255, 160, 50)); E((86, 226, 134, 250), (255, 160, 50))
    d.polygon([(30 * q, 110 * q), (2 * q, 180 * q), (40 * q, 170 * q)], fill=(28, 30, 48)); d.polygon([(140 * q, 110 * q), (168 * q, 180 * q), (130 * q, 170 * q)], fill=(28, 30, 48))
    E((22, 70, 148, 240), (34, 38, 60)); E((40, 10, 130, 110), (34, 38, 60)); E((44, 105, 126, 232), (245, 247, 250))
    E((50, 36, 88, 84), (245, 247, 250)); E((82, 36, 120, 84), (245, 247, 250))
    E((66, 48, 80, 66), INK); E((90, 48, 104, 66), INK)
    d.polygon([(70 * q, 72 * q), (100 * q, 72 * q), (85 * q, 94 * q)], fill=(255, 160, 50))
PINGU = _spr(170, 254, _pingu)

def put(im, spr, x, y, s=1.0, rot=0.0, a=1.0):
    if a <= 0.01: return
    if rot: spr = spr.rotate(rot, expand=True, resample=Image.BICUBIC)
    spr = spr.resize((max(2, int(spr.width * s)), max(2, int(spr.height * s))), Image.LANCZOS)
    paste_c(im, spr, x, y, a)

def speed_lines(d, x, y, k, t, n=6, h=120, length=200, col=WHITE):
    for j in range(n):
        yy = y - h / 2 + h * j / (n - 1); L = length * (0.55 + 0.45 * math.sin(t * 17 + j * 2.1))
        d.line([x - L, yy, x, yy], fill=A(col, k * 0.65), width=6)

def globe(im, t, r, cx, cy, rot, k=1.0): paste_c(im, earthp(r, rot % 1.0), cx, cy, k)

# ---------------------------------------------------------------- scenes
CX, CY, R = 540, 895, 215
def hook(V, im, d, t, sc):
    ts = V.wt("hook", 0, "stoppt") + 0.15; tf = V.wt("hook", 0, "fliegst"); tz = V.wt("hook", 0, "Ausser")
    rot = -0.42 * min(t, ts) + (0.012 * math.sin((t - ts) * 40) * math.exp(-(t - ts) * 7) if t > ts else 0)
    globe(im, t, R, CX, CY, rot)
    spin = 1 - clamp((t - ts) / 0.12)
    if spin > 0:
        for j in range(5):
            y = CY - 160 + j * 80; w = math.sqrt(R * R - (y - CY) ** 2)
            x = CX - w + ((t * 900 + j * 170) % (2 * w))
            d.line([max(CX - w, x - 120), y, x, y], fill=A(WHITE, 0.5 * spin), width=6)
    f = eio((t - tf) / 1.5); a = math.radians(-112 + 100 * f)          # flat along the surface, never into space
    hgt = R + 62 + 34 * abs(math.sin(f * 9)) * (f > 0)
    px, py = CX + hgt * math.cos(a), CY + hgt * math.sin(a)
    if 0 < f < 1:
        for j in range(1, 7):
            b = a - 0.05 * j - 0.04
            d.line([CX + (hgt - 25 + j * 8) * math.cos(b), CY + (hgt - 25 + j * 8) * math.sin(b), CX + (hgt - 25 + j * 8) * math.cos(b - 0.22), CY + (hgt - 25 + j * 8) * math.sin(b - 0.22)], fill=A(GOLD, 0.7), width=6)
    put(im, PERSON, px, py, 0.5, rot=22 - 100 * f - (460 * f if f < 1 else 460))
    ks = clamp((t - ts) / 0.22) * (1 - clamp((tz - t) / -0.25))
    if ks > 0: stamp(im, "STOPP!", RED, CX, CY, ks, rot=-8, size=120)
    kz = clamp((t - tz) / 0.3)
    if kz > 0:
        for x in (CX - 95, CX + 95):
            d.ellipse([x - 78, CY - 78, x + 78, CY + 78], fill=A((20, 14, 40), kz * 0.85), outline=A(GOLD, kz), width=8)
            txt(d, (x, CY - 4), "?", font=F("black", 120), fill=A(GOLD, kz), anchor="mm")
    head(im, d, clamp(t / 0.25), "ERDE STOPPT", "Und du fliegst los!", subk=kw(V, t, "hook", 0, "fliegst"))

def _polar(im, d, k, cx, cy, r):
    soft_glow(d, cx, cy, r, (90, 160, 255), k * 0.5, spread=1.35)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((32, 96, 180), k))
    rng = random.Random(4)                                              # land around the Arctic Ocean, seen from above
    for a0, a1, r0 in ((20, 150, 0.46), (165, 178, 0.6), (195, 290, 0.5), (305, 335, 0.42)):
        out, inn = [], []
        for a in np.linspace(a0, a1, 22):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            inn.append((cx + r * (r0 + rng.uniform(-0.04, 0.05)) * c, cy + r * (r0 + rng.uniform(-0.04, 0.05)) * s))
            ro = min(0.985, 0.8 + rng.uniform(-0.04, 0.2)); out.append((cx + r * ro * c, cy + r * ro * s))
        d.polygon(out + inn[::-1], fill=A((86, 160, 84), k))
    d.ellipse([cx - r * 0.27, cy - r * 0.25, cx + r * 0.27, cy + r * 0.25], fill=A((238, 246, 255), k))
    for q in (0.5, 0.78): d.ellipse([cx - r * q, cy - r * q, cx + r * q, cy + r * q], outline=A(WHITE, k * 0.25), width=2)
    txt(d, (cx, cy), "N", font=F("black", 56), fill=A((30, 60, 110), k), anchor="mm")

def osten(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.4); cx, cy, r = 470, 850, 225
    _polar(im, d, k, cx, cy, r)
    k1 = kl(V, t, "osten", 1)
    if k1 <= 0:
        for j, (x, y) in enumerate(((cx - 100, cy - 40), (cx + 105, cy + 60))):
            y += 8 * math.sin(t * 6 + j * 2)
            d.ellipse([x - 62, y - 62, x + 62, y + 62], fill=A((20, 14, 40), k * 0.85), outline=A(GOLD, k), width=7); txt(d, (x, y - 3), "?", font=F("black", 92), fill=A(GOLD, k), anchor="mm")
        head(im, d, k, "WELCHE ZWEI?"); return
    arrow_arc(d, cx, cy, r + 36, 170, 170 - 80 * k1 + 0.1, A(GOLD, k1), 12, 40)     # seen from the north: counter-clockwise
    f = eio((t - V.wt("osten", 1, "reisst")) / 1.0)
    x0, y0 = cx + 20, cy + r + 45
    x1 = x0 + 360 * f
    if f > 0.02: arrow(d, x0 + 10, y0, x1 + 78, y0, A(CYAN, 0.9), 12, 44)
    put(im, PERSON, x1, y0 - 4, 0.5, rot=-90 * f)
    head(im, d, k1, "NACH OSTEN", "dein Schwung reisst dich mit", subk=kw(V, t, "osten", 1, "Schwung"))

def skyline(d, off, base, k, col, seed=3, hmax=230):
    rng = random.Random(seed); x = -(off % 1500) - 60; i = 0
    items = [(rng.randint(70, 120), rng.randint(90, hmax), rng.random()) for _ in range(16)]; tot = sum(w for w, _, _ in items)
    x = -(off % tot)
    while x < 1100:
        w, h, r = items[i % 16]; i += 1
        if x + w > 0:
            if i % 16 == 5:                                             # twin church towers
                for dx in (0, w * 0.55):
                    d.rectangle([x + dx, base - hmax - 30, x + dx + w * 0.4, base], fill=A(col, k)); d.ellipse([x + dx, base - hmax - 62, x + dx + w * 0.4, base - hmax + 4], fill=A(col, k))
                    d.line([x + dx + w * 0.2, base - hmax - 95, x + dx + w * 0.2, base - hmax - 50], fill=A(col, k), width=5)
            else:
                d.rectangle([x, base - h, x + w - 6, base], fill=A(col, k))
                if r > 0.5: d.polygon([(x - 6, base - h), (x + w, base - h), (x + w / 2 - 3, base - h - 45)], fill=A(col, k))
                for yy in range(int(base - h + 22), int(base - 25), 44):
                    for xx in range(int(x + 14), int(x + w - 28), 32):
                        if (xx - int(x) + yy * 7 + i) % 3: d.rectangle([xx, yy, xx + 14, yy + 20], fill=A((255, 222, 130), k * 0.75))
        x += w

def pitch(d, x, y, w, h, k):
    d.rectangle([x, y, x + w, y + h], fill=A((58, 150, 72), k))
    for j in range(0, 6, 2): d.rectangle([x + w * j / 6, y, x + w * (j + 1) / 6, y + h], fill=A((72, 168, 86), k))
    c = A(WHITE, k)
    d.rectangle([x + 8, y + 8, x + w - 8, y + h - 8], outline=c, width=5); d.line([x + w / 2, y + 8, x + w / 2, y + h - 8], fill=c, width=5)
    d.ellipse([x + w / 2 - 34, y + h / 2 - 34, x + w / 2 + 34, y + h / 2 + 34], outline=c, width=5)
    for x0, x1 in ((x + 8, x + 50), (x + w - 50, x + w - 8)): d.rectangle([x0, y + h / 2 - 52, x1, y + h / 2 + 52], outline=c, width=5)

def tempo(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.4); lt = t - sc["start"]; tf = V.wt("tempo", 1, "3") - 0.15
    if t < tf:
        skyline(d, lt * 1500 + 300, 1150, k, (40, 52, 92))
        d.rectangle([0, 1150, 1080, 1920], fill=A((34, 70, 60), k))
        for j in range(9):
            x = 1200 - ((lt * 2600 + j * 150) % 1400); d.rectangle([x, 1195, x + 90, 1207], fill=A(WHITE, k * 0.5))
        wind_lines(d, -t, k * 0.8, 620, 1130, 22, 1900)
        y = 800 + 14 * math.sin(t * 9)
        speed_lines(d, 330, y, k, t, length=240)
        put(im, PERSON, 470, y, 0.95, rot=-78 + 6 * math.sin(t * 8), a=k)
        v = KMH * eo((t - V.lt("tempo")) / 1.6)
        head(im, d, k, f"{int(v)} KM/H", "in Zürich", subcol=CYAN, size=136)
    else:
        kk = eo((t - tf) / 0.3); n = 3; w = 300
        d.rounded_rectangle([60, 690, 1020, 950], 30, fill=A((24, 60, 44), kk))
        for j in range(n): pitch(d, 90 + j * 302, 715, 296, 210, kk)
        ph = ((t - tf) % 1.5); f = clamp(ph / 1.0)                        # real time: 1 s for three pitches
        x = 90 + 904 * f
        speed_lines(d, x - 40, 820, 1 if f < 1 else 0, t, 5, 70, min(170, x - 60), GOLD)
        put(im, PERSON, x, 820, 0.5, rot=-80)
        box_w = 330
        d.rounded_rectangle([540 - box_w / 2, 575, 540 + box_w / 2, 672], 28, fill=A((15, 12, 30), kk), outline=A(CYAN, kk), width=5)
        txt(d, (540, 622), f"{f:.2f} s".replace(".", ","), font=F("black", 62), fill=A(CYAN, kk), anchor="mm")
        head(im, d, clamp((t - tf) / 0.3), "3 FUSSBALLFELDER", "in 1 Sekunde")

def bars(d, k, k2, y=590):
    W_ = 820
    for j, (lab, v, col, kk) in enumerate((("Stärkster Tornado", 517, (165, 175, 200), k), ("Sturm in Zürich", KMH, RED, k2))):
        yy = y + j * 128
        if kk <= 0: continue
        txt(d, (90, yy), lab, font=F("black", 42), fill=A(WHITE, kk), anchor="lm")
        txt(d, (990, yy), f"{int(round(v * eo(kk)))} km/h", font=F("black", 46), fill=A(col if j else WHITE, kk), anchor="rm")
        d.rounded_rectangle([90, yy + 30, 990, yy + 74], 22, fill=A((10, 10, 20), kk * 0.6)); d.rounded_rectangle([90, yy + 30, 90 + max(44, 900 * v / KMH * eo(kk)), yy + 74], 22, fill=A(col, kk))

def flying_stuff(d, t, k, y0=850, y1=1120, n=13):
    rng = random.Random(8)
    for j in range(n):
        sp = rng.uniform(1100, 1900); y = rng.uniform(y0, y1); x = (rng.uniform(0, 1500) + t * sp) % 1500 - 200; a = t * rng.uniform(5, 11) + j; s = rng.uniform(16, 34)
        P = lambda u, v: (x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a)))
        if j % 3 == 0: d.polygon([P(-1.4, .5), P(1.4, .5), P(0, -1)], fill=A((190, 80, 60), k))        # roof
        elif j % 3 == 1: d.polygon([P(-1.2, -.15), P(1.2, -.15), P(1.2, .15), P(-1.2, .15)], fill=A((160, 120, 80), k))   # plank
        else: d.line([P(0, 1.3), P(0, 0)], fill=A((110, 80, 50), k), width=8); d.ellipse([P(0, -.5)[0] - s * .8, P(0, -.5)[1] - s * .8, P(0, -.5)[0] + s * .8, P(0, -.5)[1] + s * .8], fill=A((70, 130, 70), k))

def sturm(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.4)
    skyline(d, 420, 1170, k, (30, 34, 50), 6, 170)
    d.rectangle([0, 1170, 1080, 1920], fill=A((24, 28, 36), k))
    wind_lines(d, t, k, 850, 1200, 50, 2100, (210, 220, 235), 4)
    wind_lines(d, t, k * 0.5, 1460, 1900, 26, 1800, (170, 180, 200), 5)
    flying_stuff(d, t, k)
    k2 = clamp((t - V.wt("sturm", 1, "doppelt")) / 0.8); k1 = clamp((t - V.lt("sturm") - 0.5) / 0.5)
    bars(d, k1, k2)
    head(im, d, kl(V, t, "sturm"), "DIE LUFT RAST", "doppelt so schnell", subk=kw(V, t, "sturm", 1, "doppelt"))

def wave_y(x, front, t):
    """height of the water surface at x for a wave whose front edge is at `front`"""
    u = (front - x) / 420
    crest = 330 * math.exp(-((u - 0.28) / 0.34) ** 2) if u > 0 else 0
    return 1120 - crest * clamp(u / 0.2) - (90 * clamp(u / 1.2)) - 10 * math.sin(x / 45 + t * 5) * clamp(u * 2)

def meer(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.4); lt = t - sc["start"]; dur = sc["end"] - sc["start"]
    wind_lines(d, t, k * 0.5, 570, 900, 22, 1500)
    for j, (x, s) in enumerate(((560, 1.0), (700, 0.8), (830, 1.1), (970, 0.9))):
        g = 1120 - (x - 300) * 0.058 + 6; w = 46 * s
        d.rectangle([x - w, g - 85 * s, x + w, g], fill=A((225, 215, 200), k)); d.polygon([(x - w - 12, g - 85 * s), (x + w + 12, g - 85 * s), (x, g - 150 * s)], fill=A((190, 80, 60), k))
        d.rectangle([x - 14 * s, g - 60 * s, x + 14 * s, g - 28 * s], fill=A((255, 220, 120), k))
    front = lerp(240, 930, eio(lt / max(1.0, dur - 0.5)))
    pts = [(x, wave_y(x, front, t)) for x in range(0, int(front) + 1, 12)]
    d.polygon([(0, 1920)] + pts + [(front, 1125), (front + 30, 1240), (front + 30, 1920)], fill=A((28, 92, 150), k))
    d.polygon([(0, 1920)] + [(x, y + 70) for x, y in pts if y + 70 < 1200 or x < front - 60] + [(front - 60, 1920)], fill=A((20, 70, 124), k))
    d.line(pts, fill=A((225, 242, 255), k), width=16, joint="curve")
    d.polygon([(130, 1920), (200, 1230), (300, 1132), (1080, 1081), (1080, 1920)], fill=A((58, 92, 62), k))      # land in front: the water runs over it
    d.line([(200, 1230), (300, 1132), (1080, 1081)], fill=A((96, 140, 84), k), width=12)
    rng = random.Random(2)
    for j in range(46):                                                  # foam and spray around the crest
        x = front - rng.uniform(0, 230); y = wave_y(min(x, front), front, t) + rng.uniform(-34, 22) - 14 * abs(math.sin(t * 6 + j)); r = rng.uniform(6, 20)
        d.ellipse([x - r, y - r, x + r, y + r], fill=A((240, 248, 255), k * 0.85))
    head(im, d, kl(V, t, "meer"), "DAS MEER AUCH", "es rollt weit ins Land", subcol=CYAN, subk=kw(V, t, "meer", 0, "rollt"))

def pole(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.4); cy, r = 862, 190
    globe(im, t, r, CX, cy, 0.22, k)
    for j, lat in enumerate((-50, -25, 0, 25, 50)):                      # arrow length = real speed at this latitude
        y = cy - r * math.sin(math.radians(lat)); L = 265 * math.cos(math.radians(lat)) * eo((t - sc["start"] - 0.2 - j * 0.06) / 0.5)
        arrow(d, CX - 110, y, CX - 110 + max(8, L), y, A(CYAN, k * 0.95), 9, 30)
    for word, y, lab, dy in (("Nordpol", cy - r, "NORDPOL", -50), ("Südpol", cy + r, "SÜDPOL", 52)):
        kk = kw(V, t, "pole", 0, word, 0.3)
        if kk <= 0: continue
        p = 1 + 0.15 * math.sin(t * 7); soft_glow(d, CX, y, 26 * p, GOLD, kk); d.ellipse([CX - 20, y - 20, CX + 20, y + 20], fill=A(GOLD, kk), outline=A(WHITE, kk), width=5)
        pill_k(d, CX, y + dy * 1.15, f"{lab}: 0 km/h", F("black", 46), A(GOLD, kk), (30, 16, 10, int(255 * kk)))
    head(im, d, kl(V, t, "pole"), "NUR 2 ORTE", "hier drehst du dich nur im Kreis", subk=kw(V, t, "pole", 0, "Nordpol"))

def pingu(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.4)
    d.polygon([(0, 1080), (820, 1080), (860, 1110), (850, 1180), (900, 1250), (900, 1920), (0, 1920)], fill=A((232, 242, 250), k))
    d.polygon([(820, 1080), (860, 1110), (850, 1180), (900, 1250), (900, 1920), (820, 1920)], fill=A((160, 200, 226), k))
    d.polygon([(850, 1190), (1080, 1190), (1080, 1920), (900, 1920), (900, 1250)], fill=A((24, 84, 140), k))
    for j in range(5): d.line([900 + j * 36, 1215 + 14 * math.sin(t * 3 + j), 940 + j * 36, 1215 + 14 * math.sin(t * 3 + j + 1)], fill=A(WHITE, k * 0.6), width=5)
    tf = V.wt("pingu", 1, "fliegen") - 0.25 if False else V.S("pingu")["lines"][1]["t0"] + _second(V, "Die", 2) - 0.1
    for j, (x, s) in enumerate(((430, 0.85), (560, 0.72), (680, 0.92))):
        f = max(0.0, t - tf - j * 0.14); y = 1085 - 127 * s + 4
        if f <= 0: put(im, PINGU, x, y - abs(6 * math.sin(t * 5 + j)), s, 4 * math.sin(t * 4 + j), k)
        else:
            lap = (f * 620 + x + 150) % 1400 - 150 if f * 620 + x > 1250 else f * 620 + x
            yy = y - 190 * eo(f / 0.5) + 60 * j - 60 + 12 * math.sin(t * 8 + j)
            speed_lines(d, lap - 70, yy, 1, t + j, 4, 80, 130); put(im, PINGU, lap, yy, s, -85)
    if t < tf: head(im, d, k, "AB ZUM SÜDPOL?" if t < V.lt("pingu", 1) - 0.1 else "FALSCHER ORT", "Pinguine leben an der Küste" if t > V.lt("pingu", 1) - 0.1 else None, subk=kw(V, t, "pingu", 1, "wohnen"), subcol=GOLD)
    else: head(im, d, clamp((t - tf) / 0.3), "FLUG-PINGUINE!", "Pinguine leben an der Küste", subcol=GOLD)

def _second(V, word, n):
    ws = [w for w in V.S("pingu")["lines"][1]["words"] if w[0].startswith(word)]; return ws[n - 1][1]

def bremse(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.4)
    globe(im, t, 150, CX, 770, -0.05 * t, k)
    arrow_arc(d, CX, 770, 190, 215, 325, A(CYAN, k), 9, 32)
    tm = V.wt("bremse", 1, "2"); kk = clamp((t - tm) / 0.5); on = t > tm
    for j, (lab, val, col, a) in enumerate((("Tag heute", "24:00:00,000", WHITE, kl(V, t, "bremse", 0, off=1.2)), ("in 100 Jahren", "24:00:00,002", GOLD, kw(V, t, "bremse", 1, "100")))):
        y = 1022 + j * 108
        if a <= 0: continue
        if j and not on: val = "24:00:00,00?"
        d.rounded_rectangle([120, y - 48, 960, y + 48], 26, fill=A((14, 12, 30), a * 0.9), outline=A(col, a * 0.8), width=4)
        txt(d, (150, y), lab, font=F("black", 40), fill=A(col, a), anchor="lm"); txt(d, (930, y), val, font=F("black", 58), fill=A(col, a), anchor="rm")
    if not on: head(im, d, kl(V, t, "bremse"), "KEINE PANIK", "die Erde bremst nur ganz sanft")
    else: head(im, d, kk, "+2 MILLISEKUNDEN", "pro Tag, nach 100 Jahren")

def end(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.4); x0, x1, y0 = 80, 1000, 590
    d.rounded_rectangle([x0, y0, x1, y0 + 560], 34, fill=A((16, 16, 26), k), outline=A((90, 92, 110), k), width=8)
    d.rounded_rectangle([x0 + 8, y0 + 8, x1 - 8, y0 + 104], 28, fill=A(GOLD, k))
    txt(d, (x0 + 46, y0 + 57), "ABFLUG  NACH OSTEN", font=F("black", 48), fill=A((30, 22, 10), k), anchor="lm")
    rows = (("ZÜRICH", "1136"), ("WIEN", "1118"), ("BERLIN", "1021"), ("DEINE STADT", "????"))
    for j, (c, v) in enumerate(rows):
        a = clamp((t - sc["start"] - 0.25 - j * 0.2) / 0.2); y = y0 + 165 + j * 108
        if a <= 0: continue
        last = j == 3; col = ORANGE if last else (255, 236, 170)
        if last: a *= 0.85 + 0.15 * math.sin(t * 6)
        d.rounded_rectangle([x0 + 28, y - 44, x1 - 28, y + 44], 14, fill=A((36, 36, 52), k))
        if last: d.rounded_rectangle([x0 + 28, y - 44, x1 - 28, y + 44], 14, outline=A(ORANGE, a), width=6)
        txt(d, (x0 + 56, y), c, font=F("black", 54), fill=A(col, a), anchor="lm"); txt(d, (x1 - 56, y), v + " km/h", font=F("black", 54), fill=A(col, a), anchor="rm")
    end_cta(V, im, d, t, "WO STARTEST DU?", "Schreib deine Stadt!", "in die Kommentare", head_word="fliegst")

DRAW = dict(hook=hook, osten=osten, tempo=tempo, sturm=sturm, meer=meer, pole=pole, pingu=pingu, bremse=bremse, end=end)

def sfx(V, fx):
    story_sfx(V, fx)
    ts = V.wt("hook", 0, "stoppt") + 0.15
    fx.rumble(0.1, ts, 0.25); fx.impact(ts, 0.9); fx.crack(ts, 0.25); fx.whoosh(V.wt("hook", 0, "fliegst"), 0.9, 0.5); fx.boing(V.wt("hook", 0, "Ausser"), 0.1)
    fx.whoosh(V.wt("osten", 1, "reisst"), 0.8, 0.45)
    fx.rise(V.lt("tempo"), 1.6, 200, 900, 0.05); tf = V.wt("tempo", 1, "3") - 0.15
    for j in range(2): fx.whoosh(tf + 1.5 * j, 1.0, 0.35)
    fx.rumble(V.S("sturm")["start"], 4.0, 0.3); fx.whoosh(V.wt("sturm", 1, "doppelt"), 0.8, 0.4)
    fx.rumble(V.S("meer")["start"], 3.0, 0.45)
    fx.ding(V.wt("pole", 0, "Nordpol"), 1568, 0.14); fx.ding(V.wt("pole", 0, "Südpol"), 1319, 0.14)
    tp = V.S("pingu")["lines"][1]["t0"] + _second(V, "Die", 2)
    for j in range(3): fx.whoosh(tp + j * 0.14, 0.6, 0.25); fx.boing(tp + j * 0.14, 0.08)
    for j in range(6): fx.tick(V.lt("bremse") + 0.5 + j * 0.5, 0.06)
    fx.ding(V.wt("bremse", 1, "2"), 2093, 0.12)
    for j in range(4): fx.pop(V.S("end")["start"] + 0.25 + j * 0.2, 1000, 0.1)

# Oxi: (x, y, size, flip) per scene; glides between spots
SPOT = dict(hook=(170, 1070, 0.55, False), osten=(880, 700, 0.62, True), tempo=(165, 1075, 0.5, False), sturm=(900, 1010, 0.55, True), meer=(900, 690, 0.6, True),
            pole=(190, 900, 0.62, False), pingu=(185, 920, 0.72, False), bremse=(190, 780, 0.6, False), end=(540, 1640, 0.95, False))
def post(V, im, t, i):
    sc = V.at(t); n = V.scenes.index(sc); x, y, s, fl = SPOT[sc["key"]]; lt = t - sc["start"]
    if n and lt < 0.35:
        a, b, c, _ = SPOT[V.scenes[n - 1]["key"]]; q = eio(lt / 0.35); x, y, s = lerp(a, x, q), lerp(b, y, q), lerp(c, s, q)
    if n == 0: x -= 300 * (1 - eo(t / 0.4))
    pose, face = _auto(V, t)
    if sc["key"] in ("sturm", "meer") and lt < 1.6: pose, face = "shock", "wow"
    return draw_on(im, x, y, s, pose, face, t, fl)
