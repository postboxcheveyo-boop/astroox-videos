"""Was wäre, wenn du auf Titan fliegen könntest? (Fabrik-Short 10, Helmut + Oxi): dichte Luft + 1/7 Schwerkraft = abheben mit Flügeln"""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((4, 8, 24), (18, 30, 70)), "deep": ((2, 4, 14), (12, 18, 44)),
          "titan": ((120, 70, 25), (215, 140, 60)), "haze": ((70, 40, 18), (150, 92, 40)),
          "cold": ((14, 30, 54), (60, 100, 140)), "earth": ((40, 90, 160), (150, 200, 240))}
STAR_WEIGHT = {"space": 1.0, "deep": 1.0}
MUSIC = {"mood": "playful"}

def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "luft": return "haze"
    if k == "schwer" and t < V.lt("schwer", 1) - 0.1: return "deep"
    if k == "haken" and t < V.lt("haken", 1) - 0.1: return "cold"
    return dict(hook="titan", titan="space", schwer="haze", flug="titan", haken="titan", drohne="titan", end="titan")[k]
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

INK, AMBER, ICE, GREEN, DUNE = (14, 16, 30), (255, 170, 70), (180, 225, 255), (120, 220, 120), (70, 40, 22)
WING = (255, 230, 170)

def put(im, spr, x, y, s=1.0, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    if s != 1.0: spr = spr.resize((max(2, int(spr.width * s)), max(2, int(spr.height * s))), Image.LANCZOS)
    paste_c(im, spr, x, y, a)

# ---------------------------------------------------------------- Titan landscape (own drawing, no AI)
def haze(d, k, y0=560, y1=1160):
    for j in range(8):
        y = lerp(y0, y1, j / 8)
        d.rectangle([0, y, W, y + (y1 - y0) / 8 + 2], fill=A((240, 170, 90), k * 0.05 * j / 8))

def lake(d, cx, cy, rx, ry, k, t=0.0, label=None):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=A((25, 18, 22), k))
    d.ellipse([cx - rx * 0.92, cy - ry * 0.8, cx + rx * 0.92, cy + ry * 0.8], fill=A((40, 30, 34), k))
    for j in range(5):   # slow ripples / reflection of the orange sky
        ph = (t * 0.25 + j / 5) % 1
        w = rx * (0.3 + 0.6 * ph)
        d.arc([cx - w, cy - ry * 0.5 * (0.3 + 0.6 * ph), cx + w, cy + ry * 0.5 * (0.3 + 0.6 * ph)], 200, 340, fill=A((230, 150, 70), k * 0.45 * (1 - ph)), width=3)

def landscape(im, t, k=1.0, ground=1060, lake_on=True):
    d = ImageDraw.Draw(im, "RGBA")
    haze(d, k, ground - 500, ground + 100)
    # far dunes, near dunes (Titan has long linear dunes)
    pts = [(0, 1920), (0, ground - 60)]
    for x in range(0, 1100, 30): pts.append((x, ground - 60 - 22 * math.sin(x / 90 + 0.4) - 10 * math.sin(x / 33)))
    pts += [(1080, 1920)]; d.polygon(pts, fill=A((110, 64, 30), k))
    if lake_on: lake(d, 700, ground + 10, 300, 46, k, t)
    pts = [(0, 1920), (0, ground + 40)]
    for x in range(0, 1100, 30): pts.append((x, ground + 40 - 34 * math.sin(x / 150 + 2) - 12 * math.sin(x / 47)))
    pts += [(1080, 1920)]; d.polygon(pts, fill=A(DUNE, k))
    return d

def wings(d, x, y, s, t, k=1.0, spread=1.0, flip=False):
    """membrane wings on Oxi's arms; flap a little, spread = 0..1"""
    if k <= 0.01 or spread <= 0.01: return
    fl = 0.25 * math.sin(t * 7)
    for sx in (-1, 1):
        ax, ay = x + sx * 70 * s, y + 10 * s
        L = 260 * s * spread
        tip = (ax + sx * L, ay - (90 + 80 * fl) * s * spread)
        mid = (ax + sx * L * 0.7, ay + (40 - 40 * fl) * s * spread)
        low = (ax + sx * L * 0.35, ay + 90 * s * spread)
        d.polygon([(ax, ay - 30 * s), tip, mid, low, (ax, ay + 60 * s)], fill=A(WING, k * 0.82), outline=A((200, 120, 50), k), width=max(2, int(5 * s)))
        for f in (0.45, 0.75):
            d.line([(ax, ay), (lerp(ax, tip[0], f), lerp(ay, tip[1], f) + 20 * s * (1 - f))], fill=A((200, 120, 50), k * 0.8), width=max(2, int(4 * s)))

def runner(d, x, ground, s, k, t, col=(245, 235, 220), wing=0.0, phase=0.0):
    """running stick figure, optional wing area (0 = none, 1 = suit, 3 = big)"""
    y = ground; ph = t * 12 + phase
    hip = (x, y - 120 * s); sh = (x + 14 * s, y - 210 * s)
    if wing > 0:
        L = 90 * s * math.sqrt(wing)
        d.polygon([sh, (sh[0] - 40 * s - L, sh[1] + 10 * s - L * 0.3), (hip[0] - 20 * s - L * 0.6, hip[1] + 10 * s)], fill=A(WING, k * 0.85), outline=A((200, 120, 50), k), width=4)
    d.ellipse([sh[0] - 22 * s + 6 * s, sh[1] - 66 * s, sh[0] + 22 * s + 6 * s, sh[1] - 22 * s], fill=A(col, k))
    d.line([hip, sh], fill=A(col, k), width=int(14 * s))
    for sgn in (1, -1):
        a = 0.8 * math.sin(ph) * sgn
        knee = (hip[0] + 50 * s * math.sin(a), hip[1] + 55 * s * math.cos(a))
        foot = (knee[0] + 50 * s * math.sin(a - 0.6), knee[1] + 55 * s)
        d.line([hip, knee, foot], fill=A(col, k), width=int(12 * s), joint="curve")
        arm = (sh[0] - 55 * s * math.sin(a), sh[1] + 60 * s)
        d.line([sh, arm], fill=A(col, k), width=int(10 * s))

def particles(d, x0, y0, w, h, n, k, t, seed, col):
    rng = random.Random(seed)
    for _ in range(n):
        px, py = rng.uniform(0, 1), rng.uniform(0, 1); vx, vy = rng.uniform(-1, 1), rng.uniform(-1, 1)
        x = x0 + ((px + vx * t * 0.05) % 1) * w; y = y0 + ((py + vy * t * 0.05) % 1) * h
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=A(col, k))

def bucket(d, cx, cy, s, k):
    d.polygon([(cx - 80 * s, cy - 90 * s), (cx + 80 * s, cy - 90 * s), (cx + 60 * s, cy + 90 * s), (cx - 60 * s, cy + 90 * s)], fill=A((60, 150, 220), k))
    d.ellipse([cx - 80 * s, cy - 110 * s, cx + 80 * s, cy - 70 * s], fill=A((90, 180, 240), k))
    d.ellipse([cx - 70 * s, cy - 104 * s, cx + 70 * s, cy - 76 * s], fill=A((170, 220, 255), k))
    d.arc([cx - 90 * s, cy - 200 * s, cx + 90 * s, cy - 20 * s], 200, 340, fill=A((200, 200, 210), k), width=max(2, int(8 * s)))

def drone(d, cx, cy, s, k, t):
    """Dragonfly: car-sized lander with eight rotors (4 pairs)"""
    d.rounded_rectangle([cx - 110 * s, cy - 40 * s, cx + 110 * s, cy + 40 * s], 30 * s, fill=A((235, 235, 240), k), outline=A((120, 120, 130), k), width=4)
    d.rectangle([cx - 30 * s, cy - 24 * s, cx + 30 * s, cy + 4 * s], fill=A((40, 60, 90), k))
    for sx in (-1, 1):
        for j, off in enumerate((0, 1)):
            ax = cx + sx * (150 + 70 * off) * s; ay = cy - (30 + 18 * off) * s
            d.line([cx + sx * 100 * s, cy - 10 * s, ax, ay], fill=A((160, 160, 170), k), width=max(2, int(8 * s)))
            L = 70 * s * abs(math.cos(t * 30 + j + sx))
            d.line([ax - L, ay - 14 * s, ax + L, ay - 14 * s], fill=A((60, 60, 70), k), width=max(2, int(6 * s)))
            d.ellipse([ax - 30 * s, ay - 22 * s, ax + 30 * s, ay - 6 * s], outline=A((200, 200, 210), k * 0.5), width=2)
        d.line([cx + sx * 70 * s, cy + 40 * s, cx + sx * 100 * s, cy + 80 * s], fill=A((160, 160, 170), k), width=max(2, int(6 * s)))
    d.rectangle([cx - 100 * s, cy + 78 * s, cx + 100 * s, cy + 86 * s], fill=A((160, 160, 170), k))

# ---------------------------------------------------------------- scenes
FLY = lambda t: (540 + 300 * math.sin(t * 0.7), 760 + 40 * math.sin(t * 1.9))

def hook(V, im, d, t, sc):
    d = landscape(im, t); t1 = V.lt("hook", 1) - 0.1
    if t < t1:
        head(im, d, clamp((t + 0.15) / 0.25), "FLIEGEN!", "mit Flügeln an den Armen", subk=kw(V, t, "hook", 0, "Flügeln"), subcol=AMBER)
    else:
        k = eo((t - t1) / 0.3)
        km = kw(V, t, "hook", 1, "Motor")
        if km > 0:   # engine crossed out
            cx, cy = 230, 700
            d.ellipse([cx - 90, cy - 90, cx + 90, cy + 90], fill=A((20, 14, 20), km * 0.8))
            for j in range(3):
                a = t * 9 + j * 2.09
                d.line([cx, cy, cx + 70 * math.cos(a), cy + 70 * math.sin(a)], fill=A((200, 200, 210), km), width=14)
            d.line([cx - 70, cy - 70, cx + 70, cy + 70], fill=A(RED, km), width=16); d.line([cx + 70, cy - 70, cx - 70, cy + 70], fill=A(RED, km), width=16)
        kt = kw(V, t, "hook", 1, "Zwei")
        pill_k(d, 540, 1100, "2 TRICKS", F("black", 64), A(INK, kt), A(GOLD, kt))
        head(im, d, k, "KEIN MOTOR", "nur Anlauf", subk=kw(V, t, "hook", 1, "Anlauf"), subcol=AMBER)

def titan_sc(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    q = eio((t - V.wt("titan", 0, "Grösser") + 0.1) / 0.6) if True else 0
    # 1) Saturn with Titan on its orbit, 2) Titan next to Mercury
    ks = k * (1 - q)
    if ks > 0.01:
        put(im, saturn(120, t * 0.02), 360, 840, 1.0, ks)
        a = -0.6 + 0.15 * (t - sc["start"])
        tx, ty = 360 + 420 * math.cos(a), 840 + 120 * math.sin(a)
        d = ImageDraw.Draw(im, "RGBA"); d.ellipse([360 - 420, 840 - 120, 360 + 420, 840 + 120], outline=A(WHITE, ks * 0.35), width=3)
        put(im, titan(60, t * 0.05), tx, ty, 1.0, ks)
        d = ImageDraw.Draw(im, "RGBA"); pill_k(d, tx, ty + 100, "Titan", F("black", 42), A(INK, ks), A(AMBER, ks))
    if q > 0.01:
        put(im, titan(210, t * 0.05), 330, 860, 1.0, q); put(im, mercury(199, 0.2), 790, 870, 1.0, q)
        d = ImageDraw.Draw(im, "RGBA")
        pill_k(d, 330, 620, "Titan 5150 km", F("black", 40), A(INK, q), A(AMBER, q))
        pill_k(d, 790, 620, "Merkur 4880 km", F("black", 40), A(INK, q), A(CREAM, q))
    d = ImageDraw.Draw(im, "RGBA")
    head(im, d, k, "TITAN", "grösser als Merkur" if q > 0.5 else "der grösste Saturnmond", subcol=AMBER)

def luft(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    kt = kw(V, t, "luft", 0, "viermal")
    for (x0, lab, n, col, kk) in ((90, "Erde", 9, (150, 200, 255), k), (590, "Titan", 36, AMBER, k)):
        d.rounded_rectangle([x0, 620, x0 + 400, 1020], 30, fill=A((10, 8, 14), kk * 0.55), outline=A(WHITE, kk), width=5)
        particles(d, x0 + 20, 640, 360, 360, n if lab == "Erde" else int(9 + 27 * kt), kk, t, 3 if lab == "Erde" else 7, col)
        txt(d, (x0 + 200, 1060), lab, font=F("black", 46), fill=A(WHITE, kk), anchor="mm")
    pill_k(d, 790, 590, "4× dichter", F("black", 48), A(INK, kt), A(GOLD, kt))
    ks = kw(V, t, "luft", 0, "Stickstoff")
    pill_k(d, 290, 590, "Stickstoff N₂", F("black", 40), A(INK, ks), A(CREAM, ks))
    head(im, d, k, "TRICK 1: DICKE LUFT", "viermal dichter als bei uns", subk=kt, subcol=AMBER)

def schwer(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1, t2 = V.lt("schwer", 1) - 0.1, V.lt("schwer", 2) - 0.1
    if t < t1:
        put(im, earthp(120, t * 0.05), 280, 760, 1.0, k); put(im, titan(80, t * 0.05), 790, 760, 1.0, k); d = ImageDraw.Draw(im, "RGBA")
        kq = kw(V, t, "schwer", 0, "Siebtel")
        arrow(d, 280, 900, 280, 1120, A(RED, k), 18, 46)
        arrow(d, 790, 860, 790, 860 + 30 + 30 * kq, A(RED, kq), 14, 26)   # 1/7 of the Earth arrow (210 px)
        txt(d, (280, 640 - 30), "1 g", font=F("black", 52), fill=A(WHITE, k), anchor="mm")
        txt(d, (790, 650), "1/7 g", font=F("black", 52), fill=A(GOLD, kq), anchor="mm")
        head(im, d, k, "TRICK 2: LEICHT", "nur ein Siebtel Schwerkraft", subk=kq, subcol=AMBER)
    else:
        kk = eo((t - t1) / 0.3)
        k70, k10 = kw(V, t, "schwer", 1, "70"), kw(V, t, "schwer", 1, "10")
        big_scale(d, 300, 1000, kk, "70 kg" if k10 < 0.5 else "10 kg")
        txt(d, (300, 900), "Erde" if k10 < 0.5 else "Titan", font=F("black", 46), fill=A(WHITE, kk), anchor="mm")
        kb = kw(V, t, "schwer", 1, "Putzeimer")
        bucket(d, 770, 920, 1.1, kb); pill_k(d, 770, 1090, "≈ 10 kg", F("black", 46), A(INK, kb), A(GOLD, kb))
        if t < t2: head(im, d, kk, "70 → 10 KILO", "so schwer wie ein Putzeimer", subk=kb, subcol=AMBER)
        else: head(im, d, kk, "FAST NICHTS!", None)

def flug(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1, t2 = V.lt("flug", 1) - 0.1, V.lt("flug", 2) - 0.1
    d = landscape(im, t, lake_on=False)
    if t < t1:
        kv = kw(V, t, "flug", 0, "40")
        speedometer(d, 800, 760, 170, 40 * eio((t - V.wt("flug", 0, "40")) / 0.8), 60, k)
        runner(d, 300, 1080, 1.4, k, t, wing=1.0)
        kl_ = kw(V, t, "flug", 0, "Leicester")
        pill_k(d, 300, 610, "Uni Leicester", F("black", 42), A(INK, kl_), A(CREAM, kl_))
        pill_k(d, 800, 990, "40 km/h Anlauf", F("black", 44), A(INK, kv), A(GOLD, kv))
        head(im, d, k, "NACHGERECHNET", "mit Flügelanzug: 40 km/h", subk=kv, subcol=AMBER)
    elif t < t2:
        kk = eo((t - t1) / 0.3); tb = V.wt("flug", 1, "Flügeln") - 0.1; tl = V.wt("flug", 1, "hebst") - 0.1
        if t < tb:
            runner(d, 330, 1080, 1.4, kk, t * 1.2, col=(255, 220, 90))
            speedometer(d, 800, 760, 170, 44, 60, kk)
            pill_k(d, 330, 610, "Usain Bolt: 44 km/h", F("black", 42), A(INK, kk), A(GOLD, kk))
            head(im, d, kk, "SPRINTER-TEMPO", "so schnell wie Usain Bolt", subcol=AMBER)
        else:
            kb = eo((t - tb) / 0.3); lift = eio((t - tl) / 1.4) if t > tl else 0.0
            speedometer(d, 800, 760, 170, 21, 60, kb)
            gx = 320 + 200 * lift; gy = 1080 - 170 * lift
            runner(d, gx, gy, 1.4, kb, t if lift < 0.2 else 0.0, wing=3.0)
            pill_k(d, 800, 990, "3× Flügel: 20 km/h", F("black", 42), A(INK, kb), A(GOLD, kb))
            head(im, d, kb, "ABHEBEN!" if lift > 0.1 else "3× GRÖSSERE FLÜGEL", "und dann gleiten" if lift > 0.1 else "reichen gut 20 km/h", subcol=AMBER)
    else:
        head(im, d, 1.0, "ABHEBEN!", None)

def haken(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); L = [V.lt("haken", i) - 0.1 for i in range(1, 4)]
    if t < L[0]:
        g = eio((t - V.wt("haken", 0, "179")) / 1.0)
        thermometer(d, 800, 650, 960, 0.9 - 0.8 * g, ICE, k)
        for j in range(26):   # frost crystals
            rng = random.Random(j); x, y = rng.uniform(60, 640), rng.uniform(600, 1100); r = rng.uniform(8, 22)
            for a in range(3):
                aa = a * math.pi / 3
                d.line([x - r * math.cos(aa), y - r * math.sin(aa), x + r * math.cos(aa), y + r * math.sin(aa)], fill=A(ICE, k * 0.6 * g), width=3)
        pill_k(d, 380, 860, "−179 °C", F("black", 96), A(INK, g), A(ICE, g))
        head(im, d, k, "ABER: EISKALT", "minus 179 Grad", subk=g, subcol=ICE)
    elif t < L[1]:
        kk = eo((t - L[0]) / 0.3)
        astronaut(im, 260, 870, 1.1, kk); d = ImageDraw.Draw(im, "RGBA")
        rows = [("Druckanzug", False, "Druckanzug"), ("Heizung", True, "beheizten"), ("Helm", True, "Helm"), ("Sauerstoff", True, "Sauerstoff")]
        for i, (lab, ok, wd) in enumerate(rows):
            check_row(d, 470, 680 + i * 120, lab, ok, kw(V, t, "haken", 1, wd))
        head(im, d, kk, "KEIN DRUCKANZUG", "aber Heizung, Helm, Sauerstoff", subcol=ICE)
    else:
        kk = eo((t - L[1]) / 0.3)
        d = landscape(im, t, ground=1120, lake_on=False)
        lake(d, 540, 860, 420, 170, kk, t)
        kw_ = kw(V, t, "haken", 2, "Wasser"); km = kw(V, t, "haken", 2, "Methan")
        pill_k(d, 300, 700, "kein Wasser", F("black", 42), A(WHITE, kw_), A(RED, kw_))
        pill_k(d, 540, 860, "Methan + Ethan", F("black", 54), A(INK, km), A(GOLD, km))
        if t < L[2]: head(im, d, kk, "SEEN AUS METHAN", "nicht aus Wasser", subk=km, subcol=AMBER)
        else: head(im, d, kk, "NICHT REINFALLEN!", None)

def drohne(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    d = landscape(im, t)
    drone(d, 520 + 60 * math.sin(t * 0.8), 760 + 20 * math.sin(t * 2.1), 1.05, k, t)
    k8, k4 = kw(V, t, "drohne", 0, "2028"), kw(V, t, "drohne", 0, "2034")
    if k8 > 0: date_card(d, 230, 1010, k8, "START", "2028", 0.42)
    if k4 > 0: date_card(d, 540, 1010, k4, "ANKUNFT", "2034", 0.42)
    kn = kw(V, t, "drohne", 0, "NASA")
    pill_k(d, 540, 600, "NASA Dragonfly", F("black", 48), A(WHITE, kn), (20, 60, 160, int(230 * kn)))
    head(im, d, k, "DRAGONFLY", "eine Flugdrohne für Titan", subk=kn, subcol=AMBER)

def end(V, im, d, t, sc):
    # same picture as the hook: Titan dunes + lake, Oxi flying with wings (seamless loop)
    d = landscape(im, t)
    end_cta(V, im, d, t, "FLIEGEN?", "Würdest du fliegen?", "JA oder NEIN? Kommentiere!")

DRAW = dict(hook=hook, titan=titan_sc, luft=luft, schwer=schwer, flug=flug, haken=haken, drohne=drohne, end=end)

def sfx(V, fx):
    story_sfx(V, fx); W_ = V.wt
    fx.lib("space_ambience_loop", 0.0, 0.05); fx.whoosh(0.1, 1.0, 0.12)
    fx.lib("glitch", W_("hook", 1, "Motor"), 0.08); fx.ding(W_("hook", 1, "Zwei"), 1319, 0.1)
    fx.whoosh(V.lt("titan") + 0.05, 1.2, 0.12); fx.lib("sparkle", W_("titan", 0, "Grösser"), 0.08)
    fx.lib("riser", V.lt("luft"), 0.07); fx.impact(W_("luft", 0, "viermal"), 0.25)
    fx.impact(W_("schwer", 0, "Siebtel"), 0.25); fx.lib("correct", W_("schwer", 1, "10"), 0.08)
    fx.lib("oxi_jump", V.lt("schwer", 2), 0.12)
    fx.whoosh(V.lt("flug"), 1.0, 0.1); fx.lib("drumroll", W_("flug", 1, "Flügeln"), 0.06); fx.whoosh(W_("flug", 1, "hebst"), 1.2, 0.14)
    fx.lib("oxi_blip", V.lt("flug", 2), 0.12)
    fx.lib("sting", V.lt("haken"), 0.1); fx.chime(W_("haken", 1, "Helm"))
    fx.lib("wrong", W_("haken", 2, "Wasser"), 0.07)
    fx.lib("rocket", V.lt("drohne"), 0.06); fx.ding(W_("drohne", 0, "2034"), 1568, 0.1)

# Oxi: (x, y, size, flip, wings); glides between spots
def spot(V, t):
    k = V.at(t)["key"]
    if k in ("hook", "end"): x, y = FLY(t); return (x, y, 0.62, math.cos(t * 0.7) < 0, 1.0)
    if k == "titan": return (960, 1010, 0.34, True, 0.0)
    if k == "luft": return (970, 1010, 0.3, True, 0.0)
    if k == "schwer":
        if t < V.lt("schwer", 1) - 0.1: return (960, 1010, 0.36, True, 0.0)
        if t < V.lt("schwer", 2) - 0.1: return (540, 1000, 0.34, False, 0.0)
        return (540, 700 + 30 * math.sin(t * 3), 0.6, False, 0.0)   # floats up: weighs almost nothing
    if k == "flug":
        if t < V.lt("flug", 2) - 0.1: return (110, 990, 0.3, False, 0.0)
        q = eio((t - V.lt("flug", 2)) / 1.4); return (lerp(300, 620, q), lerp(1000, 720, q), 0.6, False, 1.0)
    if k == "haken":
        if t < V.lt("haken", 1) - 0.1: return (150, 1000, 0.34, False, 0.0)
        if t < V.lt("haken", 2) - 0.1: return (980, 1000, 0.28, True, 0.0)
        if t < V.lt("haken", 3) - 0.1: return (960, 1010, 0.34, True, 0.0)
        return (820, 640, 0.56, True, 1.0)   # flies above the lake
    if k == "drohne": return (950, 1000, 0.34, True, 0.0)
    return (900, 1110, 0.4, True, 0.0)

def post(V, im, t, i):
    x = y = s = wg = 0.0; n = 8
    for j in range(n):
        a, b, c, fl, w = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n; wg += w / n
    fl = spot(V, t)[3]
    pose, face = _auto(V, t); mode = im.mode
    if wg > 0.02:
        if im.mode != "RGBA": im = im.convert("RGBA")
        wings(ImageDraw.Draw(im, "RGBA"), x, y, s * 1.6, t, 1.0, wg, fl)
        if pose in ("idle", "float", "point"): pose = "wave"
    im = draw_on(im, x, y, s, pose, face, t, fl)
    return im if im.mode == mode else im.convert(mode)
