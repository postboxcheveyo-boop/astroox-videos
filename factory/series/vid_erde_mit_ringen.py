"""Was wäre, wenn die Erde Ringe wie Saturn hätte? (Fabrik-Short 7, Helmut + Oxi): Ring am Himmel, Ringschatten, Ring vor 466 Mio. Jahren"""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((4, 8, 24), (18, 30, 70)), "deep": ((2, 4, 14), (12, 18, 44)), "dusk": ((20, 30, 80), (230, 130, 90)),
          "day": ((70, 130, 210), (170, 210, 240)), "night": ((6, 10, 30), (24, 34, 80)), "tropic": ((60, 120, 200), (250, 190, 120)),
          "ice": ((10, 24, 56), (60, 110, 160)), "old": ((24, 12, 10), (70, 34, 24))}
STAR_WEIGHT = {"space": 1.0, "deep": 1.0, "night": 0.9, "ice": 0.5, "old": 0.6, "dusk": 0.2}
MUSIC = {"mood": "epic"}

def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "hook": return "space" if t < V.lt("hook", 1) - 0.1 else "dusk"
    if k == "bogen":
        if t < V.lt("bogen", 1) - 0.1: return "day"
        return "night" if (t - V.lt("bogen", 1)) % 2.4 > 1.2 else "day"
    return dict(saturn="deep", aequator="tropic", schatten="space", krater="old", eiszeit="ice", end="space")[k]
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

ROCK = [(150, 140, 128), (196, 184, 164), (120, 112, 104), (176, 166, 150)]
INK, ICE, SAND = (14, 16, 30), (180, 225, 255), (232, 200, 150)
_c = {}

# ---------------------------------------------------------------- sprites
def ringed_earth(r, tilt=0.3, rot=0.0, icy=0.0, ring_a=1.0):
    """Earth with a rocky ring (back half behind, front half in front). Ring 1.45–2.25 Earth radii (inside the Roche limit)."""
    key = (r, round(tilt, 2), round(rot % 1.0, 2), round(icy, 2), round(ring_a, 2))
    if key in _c: return _c[key]
    body = earthp(r, rot)
    if icy > 0:   # polar ice caps grow towards the equator (pixel mask on the planet disc)
        arr = np.array(body).astype(np.float32); inside = arr[..., 3] >= 254
        ys = np.where(inside.any(axis=1))[0]; cy_, R = (ys[0] + ys[-1]) / 2, (ys[-1] - ys[0]) / 2
        yy = np.abs(np.arange(arr.shape[0])[:, None] - cy_) / R
        m = inside & (yy > 1 - (0.25 + 0.4 * icy)) 
        w = 0.88 * min(1, icy * 2)
        arr[m, :3] = arr[m, :3] * (1 - w) + np.array([240, 246, 252]) * w
        body = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGBA")
    S = int(r * 4.8); im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = S / 2
    bands = [(2.25, 2.0, ROCK[0]), (1.95, 1.72, ROCK[1]), (1.66, 1.45, ROCK[3])]
    def draw_rings(front):
        for ro, ri, col in bands:
            for k in range(12):
                rr = ri + (ro - ri) * k / 11
                bb = [c - rr * r, c - rr * r * tilt, c + rr * r, c + rr * r * tilt]
                a0, a1 = (0, 180) if front else (180, 360)
                d.arc(bb, a0, a1, fill=col + (int(215 * ring_a * (0.8 + 0.2 * math.sin(k * 1.7))),), width=max(2, int(r * 0.03)))
    draw_rings(False)
    im.paste(body, (int(c - body.width / 2), int(c - body.height / 2)), body)
    d = ImageDraw.Draw(im); draw_rings(True)
    _c[key] = im; return im

def house(d, cx, ground, s, k, lit=0.0):
    """small house silhouette, (cx, ground) = middle of the base"""
    w, h = 130 * s, 90 * s
    d.rectangle([cx - w / 2, ground - h, cx + w / 2, ground], fill=A((60, 46, 56), k))
    d.polygon([(cx - w / 2 - 14 * s, ground - h), (cx, ground - h - 70 * s), (cx + w / 2 + 14 * s, ground - h)], fill=A((110, 50, 50), k))
    d.rectangle([cx - 18 * s, ground - 50 * s, cx + 18 * s, ground], fill=A((30, 22, 28), k))
    for wx in (-42, 42):
        d.rectangle([cx + wx * s - 16 * s, ground - 74 * s, cx + wx * s + 16 * s, ground - 46 * s], fill=A(lerpc((120, 130, 150), (255, 210, 120), lit), k))

def sky_arch(d, k, cx=540, base=1080, rx=620, ry=470, t=0.0, thin=1.0):
    """the ring seen from mid latitudes: a wide banded arch from horizon to horizon"""
    for j, (dr, col) in enumerate(((0, ROCK[0]), (26, ROCK[1]), (48, ROCK[3]), (66, ROCK[1]), (86, ROCK[2]))):
        for q in range(5):
            rr = dr + q * 4
            bb = [cx - rx + rr, base - ry + rr * 0.8, cx + rx - rr, base + ry - rr * 0.8]
            d.arc(bb, 180, 360, fill=A(col, k * (0.55 + 0.25 * math.sin(j * 2.1 + q))), width=max(2, int(5 * thin)))

def ground(d, k, y=1080, col=(22, 30, 26)):
    d.rectangle([0, y, W, 1160], fill=A(col, k))

def palm(d, x, y, s, k, t=0.0):
    d.line([x, y, x + 20 * s, y - 220 * s], fill=A((70, 50, 40), k), width=int(18 * s))
    tx, ty = x + 20 * s, y - 220 * s
    for a in (-160, -120, -60, -20, 200):
        aa = math.radians(a + 4 * math.sin(t * 1.5))
        d.line([tx, ty, tx + 120 * s * math.cos(aa), ty + 60 * s * math.sin(aa) + 40 * s], fill=A((40, 110, 60), k), width=int(16 * s))

def sun(d, x, y, r, k):
    glow_disc(d, x, y, r, (255, 210, 120), k)
    d.ellipse([x - r, y - r, x + r, y + r], fill=A((255, 230, 150), k))

def snowfall(d, t, k, seed=4, n=36):
    rng = random.Random(seed)
    for j in range(n):
        x = (rng.uniform(0, 1080) + 30 * math.sin(t * 1.3 + j)) % 1080; y = 560 + ((rng.uniform(0, 600) + t * rng.uniform(40, 90)) % 600); r = rng.uniform(3, 8)
        d.ellipse([x - r, y - r, x + r, y + r], fill=A((235, 245, 255), k * 0.8))

def hook_globe(im, t):
    put(im, ringed_earth(170, 0.3, t * 0.02), 520, 850, 1.0)

def put(im, spr, x, y, s=1.0, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    if s != 1.0: spr = spr.resize((max(2, int(spr.width * s)), max(2, int(spr.height * s))), Image.LANCZOS)
    paste_c(im, spr, x, y, a)

# ---------------------------------------------------------------- scenes
def hook(V, im, d, t, sc):
    t1 = V.lt("hook", 1) - 0.1
    if t < t1:
        hook_globe(im, t); d = ImageDraw.Draw(im, "RGBA")
        head(im, d, clamp((t + 0.15) / 0.25), "DIE ERDE MIT RING", "vielleicht schon einmal!", subk=kw(V, t, "hook", 0, "vielleicht"), subcol=GOLD)
    else:
        k = eo((t - t1) / 0.35)
        sky_arch(d, k * eio((t - t1) / 1.2), t=t)
        ground(d, k); house(d, 330, 1080, 1.3, k, lit=0.6)
        txt(d, (860, 760), "?", font=F("black", 140), fill=A(GOLD, kw(V, t, "hook", 1, "Haus")), anchor="mm")
        head(im, d, k, "ÜBER DEINEM HAUS?", "wie sähe das heute aus", subk=kw(V, t, "hook", 1, "heute"), subcol=GOLD)

def saturn_scene(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("saturn", 1) - 0.1; t2 = V.lt("saturn", 2) - 0.1
    if t < t1:
        put(im, saturn(150, t * 0.02, 0.3), 540, 840, 1.0, k); d = ImageDraw.Draw(im, "RGBA")
        kn = kw(V, t, "saturn", 0, "Kante")
        if kn > 0:
            x0, x1 = 540 - 2.25 * 150, 540 + 2.25 * 150
            d.line([x0, 1040, x1, 1040], fill=A(GOLD, kn), width=6)
            for x in (x0, x1): d.line([x, 1010, x, 1070], fill=A(GOLD, kn), width=6)
            kz = kw(V, t, "saturn", 0, "282")
            if kz > 0: pill_k(d, 540, 1100, "282'000 km", F("black", 56), A(INK, kz), A(GOLD, kz))
        head(im, d, k, "SATURNS RINGE", "von Kante zu Kante", subk=kn, subcol=GOLD)
    elif t < t2:
        kk = eo((t - t1) / 0.35)
        x0, x1, y = 140, 940, 840
        put(im, earthp(56, t * 0.03), x0, y, 1.0, kk); put(im, moon(26, 0.2), x1, y, 1.0, kk); d = ImageDraw.Draw(im, "RGBA")
        txt(d, (x0, y + 100), "Erde", font=F("black", 40), fill=A(WHITE, kk), anchor="mm"); txt(d, (x1, y + 100), "Mond", font=F("black", 40), fill=A(WHITE, kk), anchor="mm")
        d.line([x0, y - 120, x1, y - 120], fill=A((200, 210, 230), kk * 0.6), width=4)
        pill_k(d, 540, y - 170, "384'400 km", F("black", 42), A(WHITE, kk), (20, 30, 70, int(220 * kk)))
        q = eio((t - V.wt("saturn", 1, "drei")) / 1.2)
        xe = lerp(x0, x0 + 0.73 * (x1 - x0), q)
        d.rounded_rectangle([x0, y - 40 + 70, max(x0 + 4, xe), y + 20 + 50], 14, fill=A(SAND, kk))
        if q > 0.6: pill_k(d, xe, y + 170, "fast 3/4", F("black", 50), A(INK, kk), A(GOLD, kk))
        head(im, d, kk, "FAST BIS ZUM MOND", "so breit wie 3/4 des Wegs", subk=kw(V, t, "saturn", 1, "drei"), subcol=GOLD)
    else:
        kk = eo((t - t2) / 0.35)
        # ring seen exactly edge-on: a hair-thin line; zoom bubble shows a house next to its thickness
        d.line([60, 760, 1020, 760], fill=A(SAND, kk), width=3)
        glow_disc(d, 540, 760, 60, (240, 210, 160), kk * 0.5)
        zk = eo((t - V.wt("saturn", 2, "dick")) / 0.4)
        if zk > 0:
            d.line([540, 760, 540, 830], fill=A(WHITE, zk), width=4)
            d.ellipse([290, 830, 790, 1130], fill=A((10, 14, 30), zk), outline=A(WHITE, zk), width=6)
            d.rectangle([310, 935, 560, 1030], fill=A(SAND, zk))
            hk = kw(V, t, "saturn", 2, "Haus")
            house(d, 680, 1030, 0.6, hk)
            pill_k(d, 540, 1080 + 40, "nur ~10 m dick", F("black", 44), A(INK, zk), A(GOLD, zk))
        head(im, d, kk, "HAUCHDÜNN", "oft nur 10 Meter dick", subk=kw(V, t, "saturn", 2, "10"), subcol=GOLD)

def bogen(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("bogen", 1) - 0.1
    night = theme_for(V, t) == "night"
    sky_arch(d, k, t=t)
    if t > t1 and night:
        rng = random.Random(3)
        for j in range(40):
            x, y = rng.uniform(20, 1060), rng.uniform(580, 1040); r = rng.uniform(1.5, 3.5)
            d.ellipse([x - r, y - r, x + r, y + r], fill=A(WHITE, k * 0.8))
    if t > t1 and not night: sun(d, 900, 700, 44, k)
    if t > t1 and night: d.ellipse([140, 640, 200, 700], fill=A((235, 235, 230), k))
    ground(d, k, col=(22, 30, 26) if night else (60, 110, 60)); house(d, 420, 1080, 1.2, k, lit=1.0 if night else 0.0)
    if t > t1:
        pill_k(d, 540, 1120, "Tag und Nacht am selben Fleck", F("black", 40), A(INK, k), A(GOLD, kw(V, t, "bogen", 1, "Tag")))
        head(im, d, k, "WIE EIN REGENBOGEN", "der nie verblasst", subk=kw(V, t, "bogen", 1, "Regenbogen"), subcol=GOLD)
    else:
        kb = kw(V, t, "bogen", 0, "kleiner")
        head(im, d, k, "RIESIGER BOGEN", "so sähe es bei uns aus", subk=kb, subcol=GOLD)

def aequator(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    kl_ = eio((t - V.wt("aequator", 0, "Linie")) / 0.8)
    if kl_ > 0:
        y1 = lerp(1080, 560, kl_)
        d.line([600, 1080, 600, y1], fill=A(SAND, k), width=5)
        glow_disc(d, 600, y1, 14, (240, 210, 160), k * 0.6)
    ground(d, k, col=(200, 170, 110)); d.rectangle([0, 1080, W, 1100], fill=A((60, 140, 190), k))
    palm(d, 250, 1085, 1.1, k, t); palm(d, 860, 1085, 0.9, k, t + 1)
    pill_k(d, 300, 640, "Äquator", F("black", 46), A(INK, k), A(SAND, k))
    head(im, d, k, "AM ÄQUATOR", "nur ein dünner Strich", subk=kw(V, t, "aequator", 0, "Linie"), subcol=GOLD)

def schatten(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("schatten", 1) - 0.1; t2 = V.lt("schatten", 2) - 0.1
    cx, cy, r = 600, 860, 130
    if t < t2:
        sun(d, 110, 860, 60, k)
        for j in range(5):
            yy = 760 + j * 50; d.line([190, yy, 400, yy], fill=A((255, 220, 140), k * 0.5), width=4)
        put(im, ringed_earth(r, 0.34, t * 0.02), cx, cy, 1.0, k); d = ImageDraw.Draw(im, "RGBA")
        ks = kw(V, t, "schatten", 0, "Schatten")
        if ks > 0:   # ring shadow band falls on the lower (winter) half
            d.chord([cx - r, cy - r, cx + r, cy + r], 15, 165, fill=(0, 0, 12, int(190 * ks)))
            d.arc([cx - r, cy - r, cx + r, cy + r], 15, 165, fill=A((120, 150, 255), ks * 0.8), width=4)
            d.line([cx - r * math.cos(math.radians(15)), cy + r * math.sin(math.radians(15)), cx + r * math.cos(math.radians(15)), cy + r * math.sin(math.radians(15))], fill=A((120, 150, 255), ks), width=4)
        if t > t1:
            kw_ = kw(V, t, "schatten", 1, "Erdhälfte")
            pill_k(d, cx, cy + r + 70, "Winter", F("black", 48), A(INK, kw_), A(ICE, kw_))
            pill_k(d, cx, cy - r - 70, "Sommer", F("black", 48), A(INK, kw_), A(GOLD, kw_))
            head(im, d, clamp((t - t1) / 0.3), "AUF DEN WINTER", "die Erdhälfte, wo Winter ist", subk=kw(V, t, "schatten", 1, "Erdhälfte"), subcol=ICE)
        else:
            head(im, d, k, "DER RING WIRFT SCHATTEN", None)
    else:
        kk = eo((t - t2) / 0.35)
        snowfall(d, t, kk)
        thermometer(d, 300, 680, 960, 0.7 - 0.5 * eio((t - t2) / 1.5), ICE, kk)
        ground(d, kk, 1090, (230, 240, 250)); house(d, 840, 1090, 1.2, kk, lit=0.8)
        d.polygon([(840 - 92, 1090 - 108 * 1.2 + 8), (840, 1090 - 160 * 1.2 - 6), (840 + 92, 1090 - 108 * 1.2 + 8)], fill=A((245, 250, 255), kk * 0.9))
        head(im, d, kk, "KÄLTERE WINTER", "vielleicht", subk=kw(V, t, "schatten", 2, "könnten"), subcol=ICE)

def krater(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("krater", 1) - 0.1; t2 = V.lt("krater", 2) - 0.1; t3 = V.lt("krater", 3) - 0.1
    if t < t1:
        q = eio((t - sc["start"]) / 1.4)
        n = int(466 * q)
        txt(d, (540, 820), f"vor {n} Mio.", font=F("black", 110), fill=A(SAND, k), anchor="mm")
        txt(d, (540, 940), "Jahren", font=F("black", 70), fill=A(WHITE, k), anchor="mm")
        head(im, d, k, "ZURÜCK IN DIE ZEIT", "zum Ring von damals", subcol=GOLD)
    elif t < t2:
        kk = eo((t - t1) / 0.35); u = clamp((t - t1) / max(0.5, t2 - t1))
        put(im, earthp(120, t * 0.02), 540, 880, 1.0, kk); d = ImageDraw.Draw(im, "RGBA")
        tb = V.wt("krater", 1, "zerbrach")
        if t < tb:
            q = eio((t - t1) / max(0.3, tb - t1))
            asteroid(d, lerp(980, 760, q), lerp(600, 740, q), 46, 3, kk)
        else:
            q = clamp((t - tb) / 2.0); rng = random.Random(8)
            for j in range(70):   # fragments spreading along the orbit into a ring
                a0 = rng.uniform(-0.4, 0.4); a = a0 * (1 - q) + (a0 * 8 + j * 0.09) * q - 0.9
                rr = lerp(270, 230 + rng.uniform(-14, 14), q)
                x, y = 540 + rr * math.cos(a + t * 0.4 * q), 880 + rr * 0.32 * math.sin(a + t * 0.4 * q)
                s = rng.uniform(3, 7); d.ellipse([x - s, y - s, x + s, y + s], fill=A(ROCK[j % 4], kk))
        pill_k(d, 540, 1110, "vor rund 466 Mio. Jahren", F("black", 44), A(INK, kk), A(SAND, kk))
        head(im, d, kk, "EIN ASTEROID ZERBRICHT", "wohl nahe der Erde", subk=kw(V, t, "krater", 1, "zerbrach"), subcol=GOLD)
    else:
        kk = eo((t - t2) / 0.35)
        x0, y0, x1, y1 = 90, 640, 990, 1080; ym = (y0 + y1) / 2
        d.rounded_rectangle([x0, y0, x1, y1], 24, fill=A((30, 70, 130), kk), outline=A(WHITE, kk), width=5)
        rng = random.Random(21)
        for j in range(9):        # ancient continents (schematic)
            cx_, cy_ = rng.uniform(x0 + 80, x1 - 80), rng.uniform(y0 + 60, y1 - 60); rw, rh = rng.uniform(60, 140), rng.uniform(40, 90)
            d.ellipse([cx_ - rw, cy_ - rh, cx_ + rw, cy_ + rh], fill=A((120, 110, 80), kk))
        band = (y1 - y0) / 6       # +-30 deg on an equirectangular map = 1/3 of the height
        kb = kw(V, t, "krater", 2, "Äquator")
        d.rectangle([x0, ym - band, x1, ym + band], fill=A(GOLD, kb * 0.25))
        d.line([x0, ym, x1, ym], fill=A(GOLD, max(kb, 0.3 * kk)), width=4)
        tk = V.wt("krater", 2, "Krater")
        for j in range(21):
            if t < tk + j * 0.08: break
            x, y = rng.uniform(x0 + 40, x1 - 40), ym + rng.uniform(-band + 12, band - 12)
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=A((40, 20, 10), kk), outline=A((255, 150, 80), kk), width=4)
        nshow = min(21, max(0, int((t - tk) / 0.08) + 1)) if t > tk else 0
        if nshow: pill_k(d, 260, y0 - 40, f"{nshow} Krater", F("black", 46), A(INK, kk), A((255, 150, 80), kk))
        pill_k(d, 780, y0 - 40, "damaliger Äquator", F("black", 38), A(INK, kb), A(GOLD, kb))
        if t > t3:
            kf = clamp((t - t3) / 0.3); rng2 = random.Random(5)
            for j in range(14):     # debris falling into the band
                x = rng2.uniform(x0 + 40, x1 - 40); ph = ((t - t3) * 0.8 + rng2.random()) % 1.0
                y = lerp(y0 + 20, ym + rng2.uniform(-band, band), ph)
                d.line([x - 10, y - 30, x, y], fill=A((255, 200, 120), kf * (1 - ph * 0.5)), width=5)
            head(im, d, kf, "TRÜMMER VOM RING?", "genau dort fielen sie", subk=kw(V, t, "krater", 3, "Ringtrümmer"), subcol=GOLD)
        else:
            head(im, d, kk, "21 KRATER", "alle nahe am Äquator von damals", subk=kb, subcol=GOLD)

def eiszeit(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("eiszeit", 1) - 0.1; t2 = V.lt("eiszeit", 2) - 0.1
    if t < t1:
        ic = eio((t - sc["start"]) / 2.5)
        put(im, ringed_earth(150, 0.3, t * 0.02, icy=round(ic * 10) / 10), 540, 860, 1.0, k); d = ImageDraw.Draw(im, "RGBA")
        head(im, d, k, "EINE EISZEIT?", "vielleicht wegen des Ringschattens", subk=kw(V, t, "eiszeit", 0, "Eiszeit"), subcol=ICE)
    elif t < t2:
        kk = eo((t - t1) / 0.3)
        put(im, ringed_earth(110, 0.3, t * 0.02, icy=1.0), 330, 800, 1.0, kk * 0.8); d = ImageDraw.Draw(im, "RGBA")
        dino(d, 520, 1110, 0.9, kk, (90, 150, 80))
        txt(d, (300, 1040), "?", font=F("black", 120), fill=A(GOLD, kk), anchor="mm")
        head(im, d, kk, "DINOS MIT RING?", None)
    else:
        kk = eo((t - t2) / 0.35)
        x0, x1, y = 120, 960, 900
        P = lambda mio: lerp(x0, x1, (500 - mio) / 500)
        d.line([x0, y, x1, y], fill=A(WHITE, kk), width=8)
        for mio in (500, 400, 300, 200, 100, 0):
            d.line([P(mio), y - 16, P(mio), y + 16], fill=A(WHITE, kk), width=4)
            txt(d, (P(mio), y + 50), str(mio), font=F("black", 32), fill=A((200, 210, 230), kk), anchor="mm")
        txt(d, (x1, y + 92), "Mio. Jahre", font=F("black", 30), fill=A((200, 210, 230), kk), anchor="rm")
        d.ellipse([P(466) - 18, y - 18, P(466) + 18, y + 18], fill=A(SAND, kk))
        pill_k(d, P(466) + 60, y - 260, "Ring", F("black", 42), A(INK, kk), A(SAND, kk))
        d.line([P(466), y - 225, P(466), y - 20], fill=A(SAND, kk), width=4)
        kd = kw(V, t, "eiszeit", 2, "später")
        q = eio((t - V.wt("eiszeit", 2, "kamen")) / 1.3)
        if q > 0:
            xe = lerp(P(466), P(230), q)
            arrow(d, P(466) + 20, y - 60, xe, y - 60, A(GOLD, kk), 8, 28)
            pill_k(d, (P(466) + xe) / 2, y + 150, "über 200 Mio. Jahre", F("black", 40), A(INK, q), A(GOLD, q))
        if kd > 0: dino(d, P(230), y - 20, 0.42, kd, (90, 150, 80))
        head(im, d, kk, "NEIN, OXI!", "Dinos kamen viel später", subk=kd, subcol=GOLD)

def end(V, im, d, t, sc):
    # same picture as the first frame of the hook: Earth with its ring (seamless loop)
    hook_globe(im, t); d = ImageDraw.Draw(im, "RGBA")
    end_cta(V, im, d, t, "LEBEN UNTER EINEM RING?", "Würdest du?", "Schreib es in die Kommentare")

DRAW = dict(hook=hook, saturn=saturn_scene, bogen=bogen, aequator=aequator, schatten=schatten, krater=krater, eiszeit=eiszeit, end=end)

def sfx(V, fx):
    story_sfx(V, fx); W_ = V.wt
    fx.lib("space_ambience_loop", 0.0, 0.05); fx.lib("sparkle", W_("hook", 0, "Ring"), 0.12); fx.lib("riser", V.lt("hook", 1), 0.08)
    fx.whoosh(V.lt("saturn") + 0.05, 1.4, 0.12); fx.impact(W_("saturn", 0, "282'000"), 0.35)
    fx.lib("correct", W_("saturn", 1, "Mond"), 0.1); fx.ding(W_("saturn", 2, "Haus"), 1319, 0.1)
    fx.chime(W_("bogen", 0, "Bogen")); fx.lib("oxi_jump", V.lt("bogen", 2), 0.12)
    fx.lib("sparkle", W_("aequator", 0, "Linie"), 0.1)
    fx.rumble(W_("schatten", 0, "Schatten"), 1.2, 0.14); fx.lib("crack", V.lt("schatten", 2), 0.1); fx.lib("oxi_blip", V.lt("schatten", 3), 0.12)
    fx.whoosh(V.lt("krater"), 1.4, 0.12); fx.lib("explosion", W_("krater", 1, "zerbrach"), 0.12)
    for j in range(5): fx.tick(W_("krater", 2, "Krater") + j * 0.34, 0.06)
    fx.lib("sting", W_("eiszeit", 0, "Eiszeit"), 0.12); fx.lib("wrong", W_("eiszeit", 2, "Nein"), 0.1)

# Oxi: (x, y, size, flip); glides between spots
def spot(V, t):
    k = V.at(t)["key"]
    if k == "hook": return (900, 1110, 0.4, True) if t < V.lt("hook", 1) - 0.1 else (720, 1000, 0.46, True)
    if k == "saturn": return (930, 1090, 0.42, True) if t < V.lt("saturn", 2) - 0.1 else (900, 1060, 0.42, True)
    if k == "bogen": return (850, 960, 0.5, True) if t < V.lt("bogen", 2) - 0.1 else (700, 900, 0.62, True)
    if k == "aequator": return (720, 1000, 0.46, False)
    if k == "schatten": return (930, 1080, 0.42, True) if t < V.lt("schatten", 2) - 0.1 else (500, 980, 0.56, False) if t > V.lt("schatten", 3) - 0.1 else (480, 1010, 0.46, False)
    if k == "krater": return (920, 1080, 0.42, True) if t < V.lt("krater", 2) - 0.1 else (990, 1150, 0.34, True)
    if k == "eiszeit": return (900, 1070, 0.42, True) if t < V.lt("eiszeit", 1) - 0.1 else (860, 980, 0.58, True) if t < V.lt("eiszeit", 2) - 0.1 else (960, 1090, 0.4, True)
    return (900, 1110, 0.4, True)
def post(V, im, t, i):
    x = y = s = 0.0; n = 8
    for j in range(n): a, b, c, fl = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n
    fl = spot(V, t)[3]
    if t < 0.4: x += 300 * (1 - eo(t / 0.4))
    pose, face = _auto(V, t)
    if V.lt("schatten", 3) - 0.1 < t < V.lt("krater"): pose, face = "shock", "wow"
    return draw_on(im, x, y, s, pose, face, t, fl)
