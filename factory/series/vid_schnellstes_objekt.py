"""Das schnellste Ding, das Menschen je gebaut haben (Fabrik-Short 8, Helmut + Oxi): Parker Solar Probe, 692'000 km/h, Tempo durch Fallen"""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((4, 8, 24), (18, 30, 70)), "deep": ((2, 4, 14), (12, 18, 44)), "map": ((6, 14, 40), (20, 40, 90)),
          "hot": ((30, 8, 6), (90, 30, 14)), "room": ((40, 24, 30), (110, 70, 60)), "swiss": ((10, 30, 50), (40, 90, 120))}
STAR_WEIGHT = {"space": 1.0, "deep": 1.0, "map": 0.5, "hot": 0.3}
MUSIC = {"mood": "upbeat"}

def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "vergleich" and t < V.lt("vergleich", 1) - 0.1: return "swiss"
    if k == "hitze" and V.lt("hitze", 2) - 0.1 <= t < V.lt("hitze", 3) - 0.1: return "room"
    return dict(hook="map", sonde="space", rekord="deep", vergleich="space", hitze="hot", fall="deep", end="map")[k]
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

INK, HOT, ICE, GREEN = (14, 16, 30), (255, 120, 40), (180, 225, 255), (120, 220, 120)
_c = {}

# ---------------------------------------------------------------- map (Natural Earth texture from the mond-weg project, read only)
LON0, LON1, LAT0, LAT1 = -85.0, 20.0, 68.0, 22.0
MX, MY, MW = 40, 600, 1000
MH = int(MW * (LAT0 - LAT1) / (LON1 - LON0))
def atlantic():
    if "map" not in _c:
        src = Image.open("/home/claude/fx/long/mond-weg/erde_2048.jpg").convert("RGB"); w, h = src.size
        box = (int((LON0 + 180) / 360 * w), int((90 - LAT0) / 180 * h), int((LON1 + 180) / 360 * w), int((90 - LAT1) / 180 * h))
        m = src.crop(box).resize((MW, MH), Image.LANCZOS).convert("RGBA")
        mask = Image.new("L", (MW, MH), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, MW - 1, MH - 1], 30, fill=255)
        m.putalpha(mask); _c["map"] = m
    return _c["map"]
def geo(lon, lat): return (MX + (lon - LON0) / (LON1 - LON0) * MW, MY + (LAT0 - lat) / (LAT0 - LAT1) * MH)
ZH, NY = geo(8.54, 47.37), geo(-74.0, 40.71)
def route(u):
    """bent route from Zürich to New York (looks like a great circle on this map)"""
    x = lerp(ZH[0], NY[0], u); y = lerp(ZH[1], NY[1], u) - math.sin(math.pi * u) * 120
    return x, y

def city_dot(d, p, name, k, right=True):
    x, y = p
    d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=A(WHITE, k), outline=A(INK, k), width=4)
    pill_k(d, x + (95 if right else -95), y + 46, name, F("black", 36), A(INK, k), A(GOLD, k))

def stopwatch(d, cx, cy, r, val, k, label):
    d.rectangle([cx - 16, cy - r - 34, cx + 16, cy - r + 4], fill=A((200, 200, 210), k))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((245, 240, 230), k), outline=A((60, 60, 70), k), width=8)
    a = -math.pi / 2 + 2 * math.pi * (val % 60) / 60
    d.line([cx, cy, cx + r * 0.78 * math.cos(a), cy + r * 0.78 * math.sin(a)], fill=A(RED, k), width=7)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=A(RED, k))
    txt(d, (cx, cy + r * 0.45), label, font=F("black", int(r * 0.36)), fill=A((40, 30, 40), k), anchor="mm")

def zoom_streak(d, x0, y0, x1, y1, k, col=(255, 230, 160)):
    """motion trail behind a fast object (x1, y1 = head)"""
    for j in range(10):
        q0, q1 = j / 10, (j + 1) / 10
        d.line([lerp(x0, x1, q0), lerp(y0, y1, q0), lerp(x0, x1, q1), lerp(y0, y1, q1)], fill=A(col, k * q1 * 0.8), width=int(2 + 10 * q1))

def sun_big(im, x, y, r, k=1.0):
    paste_c(im, star(r, (255, 170, 60), (255, 250, 220)), x, y, k)

def put(im, spr, x, y, s=1.0, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    if s != 1.0: spr = spr.resize((max(2, int(spr.width * s)), max(2, int(spr.height * s))), Image.LANCZOS)
    paste_c(im, spr, x, y, a)

def hook_map(im, t, k=1.0):
    paste_c(im, atlantic(), MX + MW / 2, MY + MH / 2, k); d = ImageDraw.Draw(im, "RGBA")
    for j in range(41):
        if j % 2: continue
        a, b = route(j / 40), route((j + 1) / 40)
        d.line([a, b], fill=A(WHITE, k * 0.7), width=5)
    city_dot(d, ZH, "Zürich", k, right=False); city_dot(d, NY, "New York", k)
    return d

def hook_probe(d, t, k, period=2.2):
    u = eio((t % period) / (period * 0.8))
    x, y = route(u); xb, yb = route(max(0, u - 0.18))
    zoom_streak(d, xb, yb, x, y, k * (1 - 0.6 * (u >= 1)))
    probe(d, x, y, 0.32, k, ang=math.atan2(y - yb, x - xb) + math.pi)

# ---------------------------------------------------------------- scenes
def hook(V, im, d, t, sc):
    t1 = V.lt("hook", 1) - 0.1
    d = hook_map(im, t); hook_probe(d, t, 1.0)
    if t < t1:
        sec = min(33, 33 * clamp(t / max(0.5, V.wt("hook", 0, "Sekunden") - 0.1)))
        pill_k(d, 540, MY + MH + 60, f"{int(sec)} Sekunden", F("black", 60), A(INK, 1), A(GOLD, 1))
        head(im, d, clamp((t + 0.15) / 0.25), "33 SEKUNDEN", "Zürich bis New York", subk=1.0, subcol=GOLD)
    else:
        k = eo((t - t1) / 0.3)
        pill_k(d, 540, MY + MH + 60, "33 Sekunden", F("black", 60), A(INK, 1), A(GOLD, 1))
        km = kw(V, t, "hook", 1, "Motor")
        if km > 0:   # rocket engine with a red cross: the speed does not come from the engine
            d.ellipse([440, 720, 640, 920], fill=A((10, 14, 30), km * 0.85))
            rocket(d, 540, 850, 0.45, km, flame=1.0, t=t)
            d.line([460, 740, 620, 900], fill=A(RED, km), width=16); d.line([620, 740, 460, 900], fill=A(RED, km), width=16)
        head(im, d, k, "VON MENSCHEN GEBAUT", "und nicht dank Motor", subk=km, subcol=GOLD)

def sonde(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("sonde", 1) - 0.1
    if t < t1:
        glow_disc(d, 540, 850, 160, (120, 150, 255), k * 0.35)
        probe(d, 480, 850 + 6 * math.sin(t * 2), 1.5, k, ang=0.05 * math.sin(t))
        kn = kw(V, t, "sonde", 0, "NASA")
        pill_k(d, 540, 1100, "NASA", F("black", 50), A(WHITE, kn), (20, 60, 160, int(230 * kn)))
        kp = kw(V, t, "sonde", 0, "Parker")
        pill_k(d, 220, 640, "Hitzeschild", F("black", 38), A(INK, kp), A(CREAM, kp))
        head(im, d, k, "PARKER SOLAR PROBE", "eine Sonde der NASA", subk=kn, subcol=GOLD)
    else:
        kk = eo((t - t1) / 0.3)
        # seesaw: the small car is heavier than the probe
        tilt = 0.16 * eio((t - V.wt("sonde", 1, "weniger")) / 0.8)
        cx, cy, L = 540, 1000, 400
        d.polygon([(cx - 50, cy + 110), (cx + 50, cy + 110), (cx, cy)], fill=A((150, 150, 170), kk))
        lx, ly = cx - L * math.cos(tilt), cy + L * math.sin(tilt)
        rx, ry = cx + L * math.cos(tilt), cy - L * math.sin(tilt)
        d.line([lx, ly, rx, ry], fill=A((220, 220, 230), kk), width=16)
        car(d, lx + 30, ly - 8, 0.62, kk, 0.0)
        probe(d, rx - 40, ry - 85, 0.55, kk)
        pill_k(d, lx + 30, ly + 70, "Kleinwagen", F("black", 38), A(INK, kk), A(CREAM, kk))
        pill_k(d, rx - 30, ry + 60, "Sonde ~685 kg", F("black", 38), A(INK, kk), A(GOLD, kk))
        head(im, d, kk, "LEICHTER ALS EIN AUTO", "weniger als ein Kleinwagen", subk=kw(V, t, "sonde", 1, "Kleinwagen"), subcol=GOLD)

def rekord(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("rekord", 1) - 0.1
    if t < t1:
        sun_big(im, 260, 860, 120, k); d = ImageDraw.Draw(im, "RGBA")
        date_card(d, 820, 760, kw(V, t, "rekord", 0, "Dezember"), "DEZ. 2024", "24", 0.55)
        q = eio((t - V.wt("rekord", 0, "raste")) / 1.0)
        if q > 0:
            a = lerp(-1.3, 1.6, q)   # passes close by the sun
            x, y = 260 + 230 * math.cos(a) * (1.4 - 0.4 * math.cos(a)), 860 + 230 * math.sin(a)
            ab = a - 0.5
            xb, yb = 260 + 230 * math.cos(ab) * (1.4 - 0.4 * math.cos(ab)), 860 + 230 * math.sin(ab)
            zoom_streak(d, xb, yb, x, y, 1.0)
            probe(d, x, y, 0.3, 1.0, ang=math.atan2(y - 860, x - 260) + math.pi)
        head(im, d, k, "24. DEZEMBER 2024", "vorbei an der Sonne", subk=kw(V, t, "rekord", 0, "Sonne"), subcol=GOLD)
    else:
        kk = eo((t - t1) / 0.3)
        q = eio((t - V.wt("rekord", 1, "692'000")) / 1.6)
        v = int(692000 * q / 1000) * 1000
        cx, cy, r = 540, 850, 230
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((20, 20, 30), kk), outline=A((200, 200, 210), kk), width=8)
        for i in range(11):
            a = math.radians(150 + 24 * i); hot = i / 10 <= q
            d.line([cx + r * 0.76 * math.cos(a), cy + r * 0.76 * math.sin(a), cx + r * 0.92 * math.cos(a), cy + r * 0.92 * math.sin(a)], fill=A(HOT if hot else WHITE, kk), width=7)
        a = math.radians(150 + 240 * q)
        d.line([cx, cy, cx + 170 * math.cos(a), cy + 170 * math.sin(a)], fill=A(RED, kk), width=12)
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=A(RED, kk))
        txt(d, (cx, cy + 110), "km/h", font=F("black", 48), fill=A(WHITE, kk), anchor="mm")
        pill_k(d, 540, 1120, f"{v:,} km/h".replace(",", "'"), F("black", 66), A(INK, kk), A(GOLD, kk))
        head(im, d, kk, "692'000 KM/H", "Weltrekord", subk=kw(V, t, "rekord", 1, "Stunde"), subcol=GOLD)

def vergleich(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    t1, t2, t3 = (V.lt("vergleich", i) - 0.1 for i in (1, 2, 3))
    if t < t1:
        zh, be = (760, 740), (330, 960)
        # stylised Swiss outline
        pts = [(110, 900), (220, 760), (420, 720), (560, 640), (820, 640), (960, 700), (990, 820), (900, 960), (720, 1010), (560, 1080), (380, 1100), (200, 1040)]
        d.polygon(pts, fill=A((200, 60, 60), k * 0.9), outline=A(WHITE, k), width=5)
        d.rectangle([520, 830, 600, 870], fill=A(WHITE, k)); d.rectangle([540, 810, 580, 890], fill=A(WHITE, k))
        city_dot(d, zh, "Zürich", k); city_dot(d, be, "Bern", k, right=False)
        q = eio((t - V.wt("vergleich", 0, "halben") + 0.2) / 0.5)
        if q > 0:
            x, y = lerp(zh[0], be[0], q), lerp(zh[1], be[1], q)
            zoom_streak(d, zh[0], zh[1], x, y, 1 - 0.5 * (q >= 1)); probe(d, x, y, 0.28, 1.0, ang=math.atan2(be[1] - zh[1], be[0] - zh[0]) + math.pi)
        pill_k(d, 540, 1130, "95 km in 0,5 s", F("black", 54), A(INK, kw(V, t, "vergleich", 0, "Sekunde")), A(GOLD, kw(V, t, "vergleich", 0, "Sekunde")))
        head(im, d, k, "ZÜRICH → BERN", "in einer halben Sekunde", subk=kw(V, t, "vergleich", 0, "halben"), subcol=GOLD)
    elif t < t2:
        kk = eo((t - t1) / 0.3)
        put(im, earthp(150, t * 0.05), 540, 860, 1.0, kk); d = ImageDraw.Draw(im, "RGBA")
        a = (t - t1) * 2.6
        for j in range(16):
            aj = a - j * 0.08
            d.ellipse([540 + 220 * math.cos(aj) - 6, 860 + 90 * math.sin(aj) - 6, 540 + 220 * math.cos(aj) + 6, 860 + 90 * math.sin(aj) + 6], fill=A(GOLD, kk * (1 - j / 16)))
        probe(d, 540 + 220 * math.cos(a), 860 + 90 * math.sin(a), 0.25, kk, ang=a + math.pi / 2)
        km = kw(V, t, "vergleich", 1, "Minuten")
        pill_k(d, 540, 1110, "3,5 Minuten", F("black", 58), A(INK, km), A(GOLD, km))
        head(im, d, kk, "EINMAL UM DIE ERDE", "in 3,5 Minuten", subk=km, subcol=GOLD)
    else:
        kk = eo((t - t2) / 0.3)
        x0, x1, y = 160, 930, 860
        put(im, earthp(70, t * 0.05), x0, y, 1.0, kk); put(im, moon(34, 0.2), x1, y, 1.0, kk); d = ImageDraw.Draw(im, "RGBA")
        txt(d, (x0, y + 110), "Erde", font=F("black", 40), fill=A(WHITE, kk), anchor="mm"); txt(d, (x1, y + 110), "Mond", font=F("black", 40), fill=A(WHITE, kk), anchor="mm")
        q = eio((t - V.wt("vergleich", 2, "Mond")) / 1.2)
        xe = lerp(x0 + 80, x1 - 50, q)
        zoom_streak(d, x0 + 80, y, xe, y, kk); probe(d, xe, y, 0.28, kk, ang=math.pi)
        clock(d, 540, 700, 80, kk, t=(t - t2) * 3, rate=1.0)
        km = kw(V, t, "vergleich", 2, "halben")
        pill_k(d, 760, 1080, "33 Minuten", F("black", 58), A(INK, km), A(GOLD, km))
        if t < t3: head(im, d, kk, "BIS ZUM MOND", "in gut einer halben Stunde", subk=km, subcol=GOLD)
        else: head(im, d, kk, "BIS ZUM MOND", "in gut einer halben Stunde", subk=1.0, subcol=GOLD)

def hitze(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1, t2, t3 = (V.lt("hitze", i) - 0.1 for i in (1, 2, 3))
    if t < t2:
        sun_big(im, -60, 860, 260, k); d = ImageDraw.Draw(im, "RGBA")
        g = eio((t - V.wt("hitze", 1, "Hitzeschild")) / 1.2) if t > t1 else 0.0
        px = 700
        probe(d, px, 860 + 5 * math.sin(t * 2), 1.0, k)
        if g > 0:   # glowing front of the heat shield
            glow_disc(d, px - 15, 860, 70, (255, 110, 40), g * 0.8)
            d.rounded_rectangle([px - 30, 860 - 120, px, 860 + 120], 10, fill=A(lerpc((245, 245, 250), (255, 120, 40), g), k))
        if t < t1:
            kd = kw(V, t, "hitze", 0, "Millionen")
            d.line([210, 1080, px - 30, 1080], fill=A(WHITE, kd), width=5)
            for x in (210, px - 30): d.line([x, 1055, x, 1105], fill=A(WHITE, kd), width=5)
            pill_k(d, 455, 1130, "6,1 Mio. km", F("black", 52), A(INK, kd), A(GOLD, kd))
            head(im, d, k, "NÄHER ALS JE ZUVOR", "näher als jede Sonde", subk=kw(V, t, "hitze", 0, "jede"), subcol=GOLD)
        else:
            thermometer(d, 940, 680, 960, 0.15 + 0.8 * g, HOT, clamp((t - t1) / 0.3))
            pill_k(d, 700, 1110, "fast 1000 °C", F("black", 56), A(INK, kw(V, t, "hitze", 1, "1000")), A(HOT, kw(V, t, "hitze", 1, "1000")))
            head(im, d, clamp((t - t1) / 0.3), "FAST 1000 GRAD", "vorne am Hitzeschild", subk=kw(V, t, "hitze", 1, "1000"), subcol=HOT)
    elif t < t3:
        kk = eo((t - t2) / 0.3)
        # living room behind the shield: sofa, lamp, thermometer at room temperature
        d.rectangle([0, 1080, W, 1160], fill=A((70, 46, 40), kk))
        d.rounded_rectangle([140, 900, 640, 1060], 40, fill=A((90, 120, 170), kk)); d.rounded_rectangle([110, 860, 200, 1080], 30, fill=A((80, 105, 150), kk))
        d.rounded_rectangle([580, 860, 670, 1080], 30, fill=A((80, 105, 150), kk)); d.rounded_rectangle([170, 800, 610, 930], 40, fill=A((100, 135, 190), kk))
        d.line([760, 1080, 760, 760], fill=A((200, 190, 170), kk), width=8); d.polygon([(700, 760), (820, 760), (790, 680), (730, 680)], fill=A((255, 220, 150), kk))
        glow_disc(d, 760, 720, 50, (255, 220, 150), kk * 0.4)
        thermometer(d, 940, 700, 960, 0.4, GREEN, kk)
        pill_k(d, 420, 700, "Zimmertemperatur", F("black", 46), A(INK, kw(V, t, "hitze", 2, "Wohnzimmer")), A(GREEN, kw(V, t, "hitze", 2, "Wohnzimmer")))
        head(im, d, kk, "DAHINTER: GEMÜTLICH", "wie im Wohnzimmer", subk=kw(V, t, "hitze", 2, "Wohnzimmer"), subcol=GREEN)
    else:
        kk = eo((t - t3) / 0.3)
        sun_big(im, 540, 820, 170 + 10 * math.sin(t * 3), kk); d = ImageDraw.Draw(im, "RGBA")
        txt(d, (540, 1110), "1000 °C", font=F("black", 70), fill=A(HOT, kk), anchor="mm")
        head(im, d, kk, "DOCH NICHT!", None)

# Kepler orbit for the "falling" scene: sun at the focus, probe fast near the sun
OC = (330, 860); OA, OE = 300, 0.8
def orbit_pt(E):
    b = OA * math.sqrt(1 - OE * OE)
    return OC[0] + OA * (math.cos(E) - OE) * -1 + 0, OC[1] + b * math.sin(E) * 0.75
def kepler_E(M):
    E = M
    for _ in range(8): E = E - (E - OE * math.sin(E) - M) / (1 - OE * math.cos(E))
    return E

def fall(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); L = [V.lt("fall", i) - 0.1 for i in range(1, 6)]
    sunx, suny = OC
    sun_big(im, sunx, suny, 46, k); d = ImageDraw.Draw(im, "RGBA")
    if t < L[0]:
        q = eio((t - sc["start"]) / 1.2)
        for j in range(5):
            r = 120 + j * 70
            d.arc([sunx - r, suny - r, sunx + r, suny + r], 0, 360, fill=A(GOLD, k * q * 0.25), width=3)
        txt(d, (sunx, 1110), "?", font=F("black", 110), fill=A(GOLD, kw(V, t, "fall", 0, "Tempo")), anchor="mm")
        head(im, d, k, "WOHER DAS TEMPO?", "von der Sonne selbst", subk=kw(V, t, "fall", 0, "Sonne"), subcol=GOLD)
        return
    # full orbit drawn, probe moving with Kepler timing (one revolution every ~4 s)
    ko = clamp((t - L[0]) / 0.4)
    pts = [orbit_pt(2 * math.pi * j / 120) for j in range(121)]
    d.line(pts, fill=A(WHITE, ko * 0.45), width=4)
    peri = orbit_pt(0)
    M = 2 * math.pi * ((t - L[0]) / 4.0 + 0.5)
    E = kepler_E(M % (2 * math.pi)); x, y = orbit_pt(E); xb, yb = orbit_pt(kepler_E((M - 0.12) % (2 * math.pi)))
    sp = math.hypot(x - xb, y - yb)
    zoom_streak(d, xb, yb, x, y, ko)
    probe(d, x, y, 0.3, ko, ang=math.atan2(y - suny, x - sunx))
    if t < L[2]:   # well inset: a stone falls and speeds up
        kb = clamp((t - L[0]) / 0.3) * (1 - clamp((t - L[2] + 0.3) / 0.3))
        bx, by = 860, 640
        d.rectangle([bx - 60, by, bx + 60, by + 200], fill=A((60, 50, 45), kb)); d.rectangle([bx - 42, by, bx + 42, by + 200], fill=A((10, 8, 12), kb))
        ph = ((t - L[0]) % 1.4) / 1.4
        sy = by + 18 + 165 * ph * ph
        d.ellipse([bx - 16, sy - 16, bx + 16, sy + 16], fill=A((170, 160, 150), kb))
        pill_k(d, bx - 10, by - 36, "wie ein Stein", F("black", 34), A(INK, kb), A(CREAM, kb))
    if L[1] <= t:   # speed arrow grows near the sun
        ka = clamp((t - L[1]) / 0.3)
        ux, uy = (x - xb) / max(1e-3, sp), (y - yb) / max(1e-3, sp)
        ln = min(150, 40 + 6 * sp)
        arrow(d, x, y, x + ux * ln, y + uy * ln, A(RED, ka), 8, 26)
    if L[1] <= t < L[2]:
        head(im, d, 1.0, "IMMER SCHNELLER", "je näher, desto stärker der Zug", subk=kw(V, t, "fall", 2, "stärker"), subcol=GOLD)
    elif L[2] <= t < L[3]:
        kp = kw(V, t, "fall", 3, "schnellsten")
        pill_k(d, peri[0] + 10, peri[1] + 120, "am schnellsten", F("black", 40), A(INK, kp), A(GOLD, kp))
        head(im, d, 1.0, "GANZ UNTEN", "am schnellsten, dann hinaus", subk=kp, subcol=GOLD)
    elif L[3] <= t < L[4]:
        head(im, d, 1.0, "SIE FÄLLT?!", None)
    elif t >= L[4]:
        kv = kw(V, t, "fall", 5, "verfehlt")
        pill_k(d, 540, 1120, "verfehlt die Sonne jedes Mal", F("black", 44), A(INK, kv), A(GOLD, kv))
        head(im, d, 1.0, "FALLEN UND VERFEHLEN", "seit 2018, immer wieder", subk=kv, subcol=GOLD)
    else:
        head(im, d, ko, "SIE FÄLLT", "wie ein Stein in einen Brunnen", subk=kw(V, t, "fall", 1, "Stein"), subcol=GOLD)

def end(V, im, d, t, sc):
    # same picture as the hook: map with the probe racing Zürich -> New York (seamless loop)
    d = hook_map(im, t); hook_probe(d, t, 1.0)
    pill_k(d, 540, MY + MH + 60, "33 Sekunden", F("black", 60), A(INK, 1), A(GOLD, 1))
    end_cta(V, im, d, t, "EINSTEIGEN?", "Würdest du einsteigen?", "JA oder NEIN? Kommentiere!")

DRAW = dict(hook=hook, sonde=sonde, rekord=rekord, vergleich=vergleich, hitze=hitze, fall=fall, end=end)

def sfx(V, fx):
    story_sfx(V, fx); W_ = V.wt
    fx.lib("space_ambience_loop", 0.0, 0.05); fx.whoosh(0.1, 1.0, 0.12); fx.lib("tick_loop", 0.2, 0.05)
    fx.lib("glitch", W_("hook", 1, "Motor"), 0.08)
    fx.whoosh(V.lt("sonde") + 0.05, 1.2, 0.12); fx.ding(W_("sonde", 0, "NASA"), 1319, 0.1)
    fx.impact(W_("sonde", 1, "Kleinwagen"), 0.25)
    fx.lib("rocket", W_("rekord", 0, "raste"), 0.1); fx.lib("riser", V.lt("rekord", 1), 0.08); fx.impact(W_("rekord", 1, "Kilometern"), 0.35)
    fx.whoosh(W_("vergleich", 0, "halben") - 0.2, 0.6, 0.12); fx.whoosh(V.lt("vergleich", 1), 1.0, 0.1); fx.whoosh(W_("vergleich", 2, "Mond"), 1.0, 0.1)
    fx.lib("oxi_jump", V.lt("vergleich", 3), 0.12)
    fx.rumble(V.lt("hitze"), 1.4, 0.14); fx.lib("sting", W_("hitze", 1, "1000"), 0.1); fx.chime(W_("hitze", 2, "Wohnzimmer"))
    fx.lib("wrong", V.lt("hitze", 3), 0.08)
    fx.lib("sting", V.lt("fall"), 0.1); fx.whoosh(V.lt("fall", 1), 1.2, 0.1); fx.lib("oxi_blip", V.lt("fall", 4), 0.12)
    fx.lib("correct", W_("fall", 5, "verfehlt"), 0.1)

# Oxi: (x, y, size, flip); glides between spots
def spot(V, t):
    k = V.at(t)["key"]
    if k == "hook": return (900, 1110, 0.4, True)
    if k == "sonde": return (900, 1090, 0.44, True) if t < V.lt("sonde", 1) - 0.1 else (930, 1130, 0.36, True)
    if k == "rekord": return (920, 1090, 0.42, True) if t < V.lt("rekord", 1) - 0.1 else (920, 1080, 0.42, True)
    if k == "vergleich":
        if t < V.lt("vergleich", 1) - 0.1: return (960, 1110, 0.36, True)
        if t < V.lt("vergleich", 3) - 0.1: return (930, 1110, 0.38, True)
        return (400, 1020, 0.55, False)
    if k == "hitze":
        if t < V.lt("hitze", 2) - 0.1: return (930, 1130, 0.36, True) if t > V.lt("hitze", 1) - 0.1 else (920, 1090, 0.42, True)
        if t < V.lt("hitze", 3) - 0.1: return (400, 960, 0.5, False)
        return (860, 1000, 0.56, True)
    if k == "fall":
        if V.lt("fall", 4) - 0.1 <= t < V.lt("fall", 5) - 0.1: return (880, 980, 0.56, True)
        return (950, 1120, 0.36, True)
    return (900, 1110, 0.4, True)
def post(V, im, t, i):
    x = y = s = 0.0; n = 8
    for j in range(n): a, b, c, fl = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n
    fl = spot(V, t)[3]
    if t < 0.4: x += 300 * (1 - eo(t / 0.4))
    pose, face = _auto(V, t)
    if V.lt("hitze", 3) - 0.1 < t < V.lt("fall"): pose, face = "shock", "wow"
    return draw_on(im, x, y, s, pose, face, t, fl)
