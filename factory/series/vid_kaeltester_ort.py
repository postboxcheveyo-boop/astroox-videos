"""Der kälteste bekannte Ort im Universum (Fabrik-Short 6, Helmut + Oxi): Bumerangnebel, rund 1 Kelvin"""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((4, 8, 24), (18, 30, 70)), "ice": ((6, 20, 48), (40, 90, 140)), "deep": ((2, 4, 14), (12, 18, 44)),
          "red": ((18, 6, 20), (80, 26, 40)), "kitchen": ((40, 60, 90), (150, 190, 220)), "lab": ((24, 28, 40), (70, 84, 110))}
STAR_WEIGHT = {"space": 1.0, "ice": 0.6, "deep": 1.0, "red": 0.8}
MUSIC = {"mood": "mysterious"}
def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "kuehl": return "ice" if t < V.lt("kuehl", 2) - 0.1 else "kitchen"
    if k == "labor": return "deep" if t < V.lt("labor", 1) - 0.1 else "lab"
    return dict(hook="space", leer="deep", nebel="space", kalt="ice", stern="red", end="space")[k]
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

ICE, FROST, NAVY, INK = (150, 220, 255), (220, 244, 255), (16, 30, 70), (14, 16, 30)
Q = 2
_c = {}
def put(im, spr, x, y, s=1.0, rot=0.0, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    spr = spr.resize((max(2, int(spr.width * s / Q)), max(2, int(spr.height * s / Q))), Image.LANCZOS)
    if rot: spr = spr.rotate(rot, expand=True, resample=Image.BICUBIC)
    paste_c(im, spr, x, y, a)

# ---------------------------------------------------------------- sprites
def nebula(ghost=False):
    """Boomerang nebula: two hourglass lobes of pale blue gas around a bright star, faint round halo; 700 x 700.
    ghost=True adds two dark eye holes (the 'ghostly shape' from the ALMA image)."""
    key = ("neb", ghost)
    if key in _c: return _c[key]
    S = 700 * Q; y, x = np.mgrid[0:S, 0:S].astype(np.float32); c = S / 2
    u, v = (x - c) / (S / 2), (y - c) / (S / 2)
    rng = np.random.RandomState(5)
    noise = np.zeros((S, S), np.float32)
    for f, a in ((6, 0.5), (14, 0.3), (30, 0.2)):
        g = rng.rand(f + 1, f + 1).astype(np.float32)
        gi = np.array(Image.fromarray((g * 255).astype(np.uint8)).resize((S, S), Image.BICUBIC), np.float32) / 255
        noise += a * gi
    r = np.sqrt(u * u + v * v)
    halo = np.exp(-(r / 0.62) ** 2) * 0.35                                         # round outer cold cloud
    ang = np.arctan2(v, u)
    lobe = np.exp(-((np.abs(np.sin(ang)) - 0.92) / 0.22) ** 2) * np.exp(-((r - 0.45) / 0.28) ** 2)   # hourglass up/down
    lobe *= 1.0 + 0.25 * np.sin(u * 7)                                              # slight bend (the "boomerang")
    waist = np.exp(-(v / 0.06) ** 2) * np.exp(-(u / 0.35) ** 2) * 0.9               # dusty dark lane
    core = np.exp(-(r / 0.05) ** 2)
    dens = np.clip(halo + 0.85 * lobe * (0.6 + 0.6 * noise) - 0.55 * waist, 0, 1)
    if ghost:
        for ex in (-0.13, 0.13):
            dens *= 1 - 0.85 * np.exp(-(((u - ex) / 0.07) ** 2 + ((v + 0.38) / 0.09) ** 2))
        dens *= 1 - 0.7 * np.exp(-((u / 0.09) ** 2 + ((v + 0.18) / 0.05) ** 2))
    col = np.zeros((S, S, 4), np.float32)
    for i, (a, b) in enumerate(((150, 255), (190, 255), (230, 255))):
        col[..., i] = a + (b - a) * dens
    col[..., :3] = col[..., :3] * (1 - core[..., None]) + 255 * core[..., None]
    col[..., 3] = np.clip(dens * 255 * 1.1 + core * 255, 0, 255)
    im = Image.fromarray(col.astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(2 * Q))
    _c[key] = im; return im

def blurry_boomerang():
    """the old, unsharp ground-based view: a lopsided banana shape, 500 x 500"""
    if "boom" in _c: return _c["boom"]
    S = 500 * Q; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc([60 * Q, 120 * Q, 440 * Q, 520 * Q], 200, 340, fill=(200, 220, 255, 255), width=70 * Q)
    d.ellipse([220 * Q, 190 * Q, 280 * Q, 250 * Q], fill=(255, 255, 255, 255))
    im = im.filter(ImageFilter.GaussianBlur(22 * Q)); _c["boom"] = im; return im

def cmb_map():
    """oval sky map of the afterglow of the Big Bang (blue / orange speckles), 900 x 450"""
    if "cmb" in _c: return _c["cmb"]
    W_, H_ = 900, 450; rng = np.random.RandomState(11); n = np.zeros((H_, W_), np.float32)
    for f, a in ((8, 0.4), (20, 0.35), (50, 0.25)):
        g = rng.rand(f // 2 + 1, f + 1).astype(np.float32)
        n += a * np.array(Image.fromarray((g * 255).astype(np.uint8)).resize((W_, H_), Image.BICUBIC), np.float32) / 255
    n = (n - n.min()) / (n.max() - n.min())
    col = palette_map(n, [[30, 40, 160], [60, 150, 230], [230, 230, 120], [240, 140, 40], [200, 60, 30]])
    y, x = np.mgrid[0:H_, 0:W_]; m = (((x - W_ / 2) / (W_ / 2)) ** 2 + ((y - H_ / 2) / (H_ / 2)) ** 2) <= 1
    arr = np.dstack([col, m * 255]).astype(np.uint8)
    im = Image.fromarray(arr, "RGBA"); _c["cmb"] = im; return im

def therm(d, x, y0, y1, level, k, col=ICE, label=None):
    """thin thermometer, level 0..1"""
    d.rounded_rectangle([x - 26, y0 - 26, x + 26, y1], 26, fill=A((255, 255, 255), k * 0.18), outline=A(WHITE, k), width=6)
    d.ellipse([x - 52, y1 - 26, x + 52, y1 + 78], fill=A(WHITE, k)); d.ellipse([x - 42, y1 - 16, x + 42, y1 + 68], fill=A(col, k))
    lv = lerp(y1 - 10, y0, clamp(level)); d.rounded_rectangle([x - 15, lv, x + 15, y1 + 10], 15, fill=A(col, k))
    if label: pill_k(d, x, y0 - 70, label, F("black", 44), A(INK, k), A(col, k))

def snow(d, t, k, seed=4, n=40):
    rng = random.Random(seed)
    for j in range(n):
        x = (rng.uniform(0, 1080) + 30 * math.sin(t * 1.3 + j)) % 1080; y = 560 + ((rng.uniform(0, 600) + t * rng.uniform(40, 90)) % 620); r = rng.uniform(3, 8)
        d.ellipse([x - r, y - r, x + r, y + r], fill=A(FROST, k * 0.8))

def scale_bar(d, k, rows, y0=640, y1=1120, x=170, hi=-265.0, lo=-273.15, mark=None):
    """vertical temperature scale from hi (top) to lo (bottom), rows = [(temp, text, col, alpha)]"""
    P = lambda T: lerp(y0, y1, (hi - T) / (hi - lo))
    d.rounded_rectangle([x - 16, y0 - 20, x + 16, y1 + 20], 16, fill=A((255, 255, 255), k * 0.15), outline=A(WHITE, k), width=5)
    for T in range(-266, -273, -1):
        d.line([x + 16, P(T), x + 40, P(T)], fill=A(WHITE, k * 0.6), width=4)
        txt(d, (x - 34, P(T)), str(T), font=F("black", 30), fill=A((200, 210, 230), k * 0.8), anchor="rm")
    d.line([x - 60, y1, x + 820, y1], fill=A(RED, k), width=5)
    txt(d, (x + 820, y1 + 34), "absoluter Nullpunkt -273,15 °C", font=F("black", 32), fill=A(RED, k), anchor="rm")
    for T, s, col, a in rows:
        if a <= 0: continue
        yy = P(T); d.line([x + 20, yy, x + 120, yy], fill=A(col, a), width=8)
        pill_k(d, x + 360, yy, s, F("black", 44), A(INK, a), A(col, a))
    return P

# ---------------------------------------------------------------- scenes
def hook(V, im, d, t, sc):
    t1 = V.lt("hook", 1) - 0.1
    put(im, nebula(), 420, 860, 1.25 + 0.02 * math.sin(t * 0.7), 4 * math.sin(t * 0.3), 1); d = ImageDraw.Draw(im, "RGBA")
    kt = clamp((t + 0.25) / 0.3)
    therm(d, 900, 640, 900, 0.04, kt, ICE, "-272 °C")
    if t < t1:
        head(im, d, clamp((t + 0.15) / 0.25), "KÄLTER ALS DAS ALL", "dieser Nebel", subk=kw(V, t, "hook", 0, "Nebel"), subcol=CYAN)
    else:
        kq = clamp((t - t1) / 0.3)
        txt(d, (900, 1150), "?", font=F("black", 120), fill=A(GOLD, kq), anchor="mm")
        head(im, d, kq, "KÄLTER ALS NICHTS?", "Wie geht das?", subk=kw(V, t, "hook", 1, "nichts"), subcol=GOLD)

def leer(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("leer", 1) - 0.1
    if t < t1:
        rng = random.Random(2)
        for j in range(26):                                    # faint warm waves coming from everywhere
            x, y = rng.uniform(80, 1000), rng.uniform(620, 1120); r = 30 + ((t * 40 + j * 23) % 90)
            d.ellipse([x - r, y - r, x + r, y + r], outline=A((255, 170, 90), k * 0.25 * (1 - (r - 30) / 90)), width=3)
        therm(d, 540, 640, 1020, 0.12, k, (255, 150, 70))
        head(im, d, k, "DAS LEERE ALL", "hat noch einen Rest Wärme", subk=kw(V, t, "leer", 0, "Rest"), subcol=ORANGE)
    else:
        kk = eo((t - t1) / 0.35)
        put(im, cmb_map(), 540, 820, Q * (0.9 + 0.1 * kk), 0, kk); d = ImageDraw.Draw(im, "RGBA")
        kn = kw(V, t, "leer", 1, "270")
        if kn > 0: pill_k(d, 540, 1100, "rund -270 °C", F("black", 64), A(INK, kn), A(ICE, kn))
        head(im, d, kk, "NACHGLÜHEN DES URKNALLS", "so warm ist das leere All", subk=kw(V, t, "leer", 1, "wärmt"), subcol=ORANGE)

def nebel(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("nebel", 1) - 0.1
    if t < t1:
        z = eio((t - sc["start"]) / 2.2)
        put(im, nebula(), 540, 840, lerp(0.15, 1.1, z), 0, k); d = ImageDraw.Draw(im, "RGBA")
        kd = kw(V, t, "nebel", 0, "5")
        if kd > 0: pill_k(d, 540, 1150, "5'000 Lichtjahre", F("black", 56), A(WHITE, kd), (20, 30, 70, int(230 * kd)))
        head(im, d, k, "BUMERANGNEBEL", "Sternbild Zentaur", subk=kw(V, t, "nebel", 0, "Bumerangnebel"), subcol=CYAN)
    else:
        kk = eo((t - t1) / 0.35); kg = kw(V, t, "nebel", 1, "Heute")
        put(im, blurry_boomerang(), 290, 820, 0.95, 0, kk * (1 - 0.5 * kg)); d = ImageDraw.Draw(im, "RGBA")
        pill_k(d, 290, 1110, "früher", F("black", 46), A(WHITE, kk), (20, 30, 70, int(220 * kk)))
        if kg > 0:
            put(im, nebula(True), 800, 830 + 10 * math.sin(t * 2), 0.78 * back(kg), 3 * math.sin(t * 1.4), kg); d = ImageDraw.Draw(im, "RGBA")
            pill_k(d, 800, 1110, "heute", F("black", 46), A(INK, kg), A(ICE, kg))
        head(im, d, kk, "BUMERANG?", "eher ein Gespenst aus Gas", subk=kg, subcol=CYAN)

def kalt(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("kalt", 1) - 0.1
    rows = [(-270.4, "leeres All -270 °C", (255, 160, 80), k),
            (-272.15, "Bumerangnebel -272 °C", ICE, kw(V, t, "kalt", 0, "272"))]
    scale_bar(d, k, rows)
    if t > t1:
        snow(d, t, clamp((t - t1) / 0.5))
        head(im, d, clamp((t - t1) / 0.3), "FAST NULLPUNKT", "nur ein Hauch darüber", subk=kw(V, t, "kalt", 1, "Hauch"), subcol=CYAN)
    else:
        head(im, d, k, "-272 GRAD", "im Bumerangnebel", subk=kw(V, t, "kalt", 0, "misst"), subcol=CYAN)

def stern(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("stern", 1) - 0.1; t2 = V.lt("stern", 2) - 0.1
    if t < t2:
        cx, cy = 540, 860; u = t - sc["start"]
        for j in range(7):                                    # gas shells flying outwards
            r = 120 + ((u * 120 + j * 60) % 420); a = k * 0.5 * (1 - (r - 120) / 420)
            d.ellipse([cx - r, cy - r * 0.8, cx + r, cy + r * 0.8], outline=A(ICE if r > 300 else (255, 170, 120), a), width=10)
        glow_disc(d, cx, cy, 110, (255, 90, 60), k)
        d.ellipse([cx - 100, cy - 100, cx + 100, cy + 100], fill=A((235, 80, 50), k), outline=A((255, 170, 110), k), width=8)
        if t > t1:
            kk = clamp((t - t1) / 0.3)
            for j in range(8):
                a = j * math.pi / 4 + 0.3; arrow(d, cx + 150 * math.cos(a), cy + 120 * math.sin(a), cx + 330 * math.cos(a), cy + 264 * math.sin(a), A(WHITE, kk), 8, 28)
            ks = kw(V, t, "stern", 1, "160")
            if ks > 0: pill_k(d, 540, 1160, "160 km pro Sekunde", F("black", 56), A(INK, ks), A(GOLD, ks))
            head(im, d, kk, "160 KM/S", "bläst seine Gashülle ins All", subk=kw(V, t, "stern", 1, "bläst"), subcol=GOLD)
        else:
            head(im, d, k, "EIN STERN STIRBT", "alter Riesenstern in der Mitte", subk=kw(V, t, "stern", 0, "Riesenstern"), subcol=ORANGE)
    else:
        kk = eo((t - t2) / 0.35)
        zx, zy, bx, by = 380, 1080, 640, 660                    # Zürich lower left, Berlin upper right (roughly to scale)
        d.polygon([(200, 1150), (300, 600), (820, 560), (900, 700), (860, 1150)], fill=A((60, 90, 70), kk * 0.6), outline=A((140, 180, 150), kk), width=4)
        for (x, y, s) in ((zx, zy, "Zürich"), (bx, by, "Berlin")):
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=A(WHITE, kk), outline=A(INK, kk), width=4)
            pill_k(d, x + (0 if s == "Berlin" else 0), y + (60 if s == "Zürich" else -60), s, F("black", 42), A(WHITE, kk), (20, 20, 40, int(220 * kk)))
        pill_k(d, 300, 820, "rund 670 km", F("black", 40), A(INK, kk), A(GOLD, kk))
        tg = V.wt("stern", 2, "4"); q = clamp((t - tg) / 4.0)
        x, y = lerp(zx, bx, q), lerp(zy, by, q)
        d.line([zx, zy, x, y], fill=A(GOLD, kk), width=10)
        d.ellipse([x - 24, y - 24, x + 24, y + 24], fill=A(ICE, kk), outline=A(WHITE, kk), width=5)
        sec = 4.0 * q
        pill_k(d, 880, 1050, f"{sec:.1f} s".replace(".", ","), F("black", 64), A(INK, kk), A(GOLD, kk))
        head(im, d, kk, "4 SEKUNDEN", "von Zürich bis Berlin", subk=kw(V, t, "stern", 2, "Zürich"), subcol=GOLD)

def fridge(d, x, y, k, t, open_=0.0):
    d.rounded_rectangle([x - 190, y - 300, x + 190, y + 300], 34, fill=A((236, 240, 246), k), outline=A(INK, k), width=8)
    d.line([x - 190, y - 80, x + 190, y - 80], fill=A(INK, k), width=6)
    d.rounded_rectangle([x + 140, y - 230, x + 160, y - 130], 8, fill=A((150, 160, 176), k)); d.rounded_rectangle([x + 140, y - 40, x + 160, y + 120], 8, fill=A((150, 160, 176), k))
    for j in range(5):
        yy = y + 20 + j * 50 + 10 * math.sin(t * 3 + j); d.line([x - 150, yy, x + 110, yy], fill=A(ICE, k * 0.6), width=6)

def kuehl(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t2 = V.lt("kuehl", 2) - 0.1; t3 = V.lt("kuehl", 3) - 0.1
    if t < t2:
        t1 = V.lt("kuehl", 1) - 0.1
        cx, cy = 540, 860; ex = eio((t - V.wt("kuehl", 1, "ausdehnt")) / 1.6) if t > t1 else 0.0
        rng = random.Random(9)
        for j in range(60):                                   # gas particles: packed and warm -> spread and icy
            a = rng.uniform(0, 6.28); r0 = rng.uniform(10, 120); r = r0 + ex * rng.uniform(200, 380)
            x, y = cx + r * math.cos(a + 0.2 * math.sin(t + j)), cy + r * 0.8 * math.sin(a + 0.2 * math.sin(t + j))
            col = lerpc((255, 120, 60), ICE, ex); rr = 12
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=A(col, k))
        if t > t1:
            therm(d, 960, 680, 1040, 0.8 - 0.7 * ex, clamp((t - t1) / 0.3), lerpc((255, 120, 60), ICE, ex))
            head(im, d, clamp((t - t1) / 0.3), "AUSDEHNEN = KÜHLEN", "Gas breitet sich aus und kühlt ab", subk=kw(V, t, "kuehl", 1, "kühlt"), subcol=CYAN)
        else:
            put(im, nebula(), cx, cy, 0.5, 0, k * 0.5); d = ImageDraw.Draw(im, "RGBA")
            head(im, d, k, "DARUM SO KALT", "das Geheimnis", subk=kw(V, t, "kuehl", 0, "kalt"), subcol=CYAN)
    else:
        kk = eo((t - t2) / 0.35); fridge(d, 420, 860, kk, t)
        if t > t3:
            ko = clamp((t - t3) / 0.4)
            put(im, nebula(), 420, 1000, 0.42 * back(ko), 0, ko); d = ImageDraw.Draw(im, "RGBA")
            head(im, d, ko, "KOSMISCHER KÜHLSCHRANK", "so nennen ihn Forscher", subcol=CYAN)
        else:
            snow(d, t, kk * 0.6, 7, 20)
            head(im, d, kk, "WIE DEIN KÜHLSCHRANK", "gleiches Prinzip", subk=kw(V, t, "kuehl", 2, "Kühlschrank"), subcol=CYAN)

def tower(d, x, k, drop):
    d.rectangle([x - 46, 600, x + 46, 1140], fill=A((210, 214, 224), k), outline=A(INK, k), width=6)
    d.polygon([(x - 46, 600), (x, 560), (x + 46, 600)], fill=A((180, 186, 200), k), outline=A(INK, k))
    for j in range(8): d.line([x - 46, 640 + j * 62, x + 46, 640 + j * 62], fill=A((150, 156, 170), k), width=3)
    d.rectangle([x - 110, 1080, x + 110, 1150], fill=A((150, 156, 170), k), outline=A(INK, k), width=5)
    cy = lerp(640, 1040, drop); d.rounded_rectangle([x - 26, cy - 40, x + 26, cy + 40], 12, fill=A(GOLD, k), outline=A(INK, k), width=4)
    return cy

def labor(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("labor", 1) - 0.1; t2 = V.lt("labor", 2) - 0.1
    if t < t1:
        put(im, nebula(), 540, 840, 1.0, 0, k); d = ImageDraw.Draw(im, "RGBA")
        kq = kw(V, t, "labor", 0, "Nicht")
        if kq > 0: txt(d, (850, 1100), "?", font=F("black", 150), fill=A(GOLD, kq), anchor="mm")
        head(im, d, k, "DER KÄLTESTE ORT?", "nicht ganz!", subk=kq, subcol=GOLD)
    else:
        kk = eo((t - t1) / 0.35); u = t - t1
        cy = tower(d, 300, kk, ((u * 0.5) % 1.0))
        for j in range(10):                                   # atom cloud in the capsule, almost frozen
            a = j * 0.63; d.ellipse([300 + 14 * math.cos(a) - 4, cy + 14 * math.sin(a) - 4, 300 + 14 * math.cos(a) + 4, cy + 14 * math.sin(a) + 4], fill=A(ICE, kk))
        pill_k(d, 300, 1180, "Fallturm Bremen", F("black", 40), A(WHITE, kk), (20, 20, 40, int(220 * kk)))
        if t > t2:
            kn = clamp((t - t2) / 0.35)
            txt(d, (760, 720), "0,000 000 000 038", font=F("black", 46), fill=A(ICE, kn), anchor="mm")
            txt(d, (760, 790), "Grad über dem Nullpunkt", font=F("black", 36), fill=A(WHITE, kn), anchor="mm")
            snow(d, t, kn * 0.5, 3, 14)
            head(im, d, kn, "38 BILLIONSTEL GRAD", "Rekord aus dem Labor (2021)", subk=kw(V, t, "labor", 2, "Billionstel"), subcol=CYAN)
        else:
            head(im, d, kk, "NOCH KÄLTER", "Atome im freien Fall", subk=kw(V, t, "labor", 1, "Atome"), subcol=CYAN)

def end(V, im, d, t, sc):
    # same picture as the first frame of the hook: nebula and thermometer (seamless loop)
    put(im, nebula(), 420, 860, 1.25 + 0.02 * math.sin(t * 0.7), 4 * math.sin(t * 0.3), 1); d = ImageDraw.Draw(im, "RGBA")
    therm(d, 900, 640, 900, 0.04, 1, ICE, "-272 °C")
    end_cta(V, im, d, t, "NEBEL ODER FALLTURM?", "Wo hältst du es länger aus?", "Schreib es in die Kommentare")

DRAW = dict(hook=hook, leer=leer, nebel=nebel, kalt=kalt, stern=stern, kuehl=kuehl, labor=labor, end=end)

def sfx(V, fx):
    story_sfx(V, fx); W_ = V.wt
    fx.lib("space_ambience_loop", 0.0, 0.05); fx.lib("crack", W_("hook", 0, "kälter"), 0.14); fx.lib("riser", V.lt("hook", 1), 0.08)
    fx.chime(W_("leer", 1, "Urknalls"))
    fx.whoosh(V.lt("nebel") + 0.1, 1.6, 0.14); fx.lib("sparkle", W_("nebel", 1, "Gespenst"), 0.12)
    fx.impact(W_("kalt", 0, "272"), 0.4); fx.lib("crack", V.lt("kalt", 1), 0.12); fx.lib("oxi_blip", V.lt("kalt", 2), 0.12)
    fx.rumble(V.lt("stern"), 1.6, 0.18); fx.whoosh(W_("stern", 1, "160"), 1.0, 0.16)
    for j in range(4): fx.tick(W_("stern", 2, "4") + j, 0.07)
    fx.lib("correct", W_("stern", 2, "Berlin"), 0.12)
    fx.lib("sparkle", W_("kuehl", 1, "kühlt"), 0.12); fx.ding(W_("kuehl", 2, "Kühlschrank"), 1319, 0.12); fx.lib("oxi_jump", V.lt("kuehl", 3), 0.12)
    fx.lib("drumroll", V.lt("labor"), 0.08); fx.impact(W_("labor", 0, "Nicht"), 0.4)
    fx.whoosh(W_("labor", 1, "Fallturm"), 1.0, 0.12); fx.lib("sting", W_("labor", 2, "Billionstel"), 0.14)

# Oxi: (x, y, size, flip); glides between spots
def spot(V, t):
    k = V.at(t)["key"]
    if k == "leer": return (900, 1080, 0.46, True) if t < V.lt("leer", 1) - 0.1 else (960, 640, 0.38, True)
    if k == "nebel": return (920, 1060, 0.46, True) if t < V.lt("nebel", 1) - 0.1 else (560, 1100, 0.4, False)
    if k == "kalt": return (940, 1040, 0.44, True) if t < V.lt("kalt", 2) - 0.1 else (900, 1000, 0.56, True)
    if k == "stern": return (920, 1080, 0.44, True) if t < V.lt("stern", 2) - 0.1 else (930, 820, 0.44, True)
    if k == "kuehl": return (930, 1080, 0.44, True) if t < V.lt("kuehl", 2) - 0.1 else (800, 960, 0.62, True)
    if k == "labor": return (920, 1080, 0.44, True) if t < V.lt("labor", 1) - 0.1 else (860, 1000, 0.56, True) if t > V.lt("labor", 3) - 0.1 else (920, 1060, 0.44, True)
    return dict(hook=(910, 1140, 0.4, True), end=(910, 1140, 0.4, True))[k]
def post(V, im, t, i):
    x = y = s = 0.0; n = 8
    for j in range(n): a, b, c, fl = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n
    fl = spot(V, t)[3]
    if t < 0.4: x += 300 * (1 - eo(t / 0.4))
    pose, face = _auto(V, t)
    if V.lt("kalt", 2) - 0.1 < t < V.lt("stern"): pose, face = "shock", "wow"
    return draw_on(im, x, y, s, pose, face, t, fl)
