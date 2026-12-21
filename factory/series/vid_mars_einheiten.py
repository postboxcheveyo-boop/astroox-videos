"""Die 125-Millionen-Dollar-Panne mit Pfund und Newton (Fabrik-Short 13, Helmut + Oxi, Look 2.0):
Mars Climate Orbiter 1999 – Pfund-Sekunden statt Newton-Sekunden, Faktor 4,45, 57-60 statt 150 km."""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((4, 8, 24), (18, 30, 70)), "deep": ((2, 4, 14), (12, 18, 44)),
          "mars": ((26, 8, 6), (80, 30, 18)), "kitchen": ((40, 24, 14), (110, 70, 40)),
          "lab": ((6, 16, 30), (24, 60, 90))}
STAR_WEIGHT = {"space": 1.0, "deep": 1.0, "mars": 0.5, "kitchen": 0.0, "lab": 0.3}
MUSIC = {"mood": "mysterious"}

def theme_for(V, t):
    k = V.at(t)["key"]
    if k in ("ankunft", "verglueht"): return "mars"
    if k == "rezept": return "kitchen"
    if k in ("teams", "einheit", "wort"): return "lab"
    if k == "drift": return "deep"
    return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

INK, SKY, FOIL, PANEL = (14, 16, 30), (150, 210, 255), (225, 175, 70), (50, 90, 190)
USC, MET = (235, 85, 70), (90, 200, 140)          # American units = red, metric = green

# ---------------------------------------------------------------- own drawings (no AI)
def mco(d, cx, cy, s, k, ang=0.0, glow=0.0):
    """Mars Climate Orbiter: gold-foil box, ONE solar wing (left), dish on top, engine below"""
    if k <= 0.01: return
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (cx + (px * ca - py * sa) * s, cy + (px * sa + py * ca) * s)
    def poly(pts, col, a=1.0, outline=None): d.polygon([R(*p) for p in pts], fill=A(col, k * a), outline=A(outline, k) if outline else None)
    if glow > 0: soft_glow(d, cx, cy, 120 * s, (255, 150, 60), alpha=k * glow)
    # solar wing (only on one side: the reason for the many thruster firings)
    poly([(-60, -6), (-90, -6), (-90, 6), (-60, 6)], (170, 170, 180))
    for j in range(3):
        x0 = -95 - j * 95
        poly([(x0, -45), (x0 - 88, -45), (x0 - 88, 45), (x0, 45)], PANEL, outline=(160, 190, 240))
        for q in (-15, 15): d.line([R(x0, q), R(x0 - 88, q)], fill=A((120, 160, 230), k), width=max(1, int(2 * s)))
    # body
    poly([(-60, -70), (60, -70), (60, 70), (-60, 70)], FOIL)
    for q in (-40, -5, 30): d.line([R(-60, q), R(60, q + 12)], fill=A((250, 215, 120), k), width=max(1, int(3 * s)))
    poly([(-60, -70), (60, -70), (60, -55), (-60, -55)], (245, 210, 110))
    # engine nozzle
    poly([(-22, 70), (22, 70), (34, 108), (-34, 108)], (110, 110, 120))
    # high-gain dish on top
    d.line([R(0, -70), R(0, -100)], fill=A((200, 200, 210), k), width=max(2, int(5 * s)))
    poly([(-55, -100), (55, -100), (40, -122), (-40, -122)], (240, 240, 245), outline=(180, 180, 190))
    # small thrusters (corners)
    for sx in (-1, 1): poly([(sx * 60, 58), (sx * 72, 62), (sx * 72, 70), (sx * 60, 70)], (90, 90, 100))

def puff(d, x, y, ang, k, s=1.0):
    """thruster puff (white cone)"""
    if k <= 0.01: return
    for j in range(4):
        r = (10 + 9 * j) * s; dx, dy = math.cos(ang) * (14 + 22 * j) * s, math.sin(ang) * (14 + 22 * j) * s
        d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=A((235, 245, 255), k * (0.75 - 0.15 * j)))

def stars_path(d, pts, k, col=(255, 255, 255), dash=18, width=5):
    """dashed polyline"""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(L / dash))
        for i in range(0, n, 2):
            a, b = i / n, min(1, (i + 1) / n)
            d.line([x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b], fill=A(col, k), width=width)

def doc(d, cx, cy, s, k, lines=("2,7", "1,9", "3,4"), unit=None, unit_col=USC, rot_lab=None):
    """data file with numbers; optional unit label"""
    w, h = 210 * s, 270 * s
    d.polygon([(cx - w / 2, cy - h / 2), (cx + w / 2 - 50 * s, cy - h / 2), (cx + w / 2, cy - h / 2 + 50 * s), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)], fill=A((248, 248, 252), k))
    d.polygon([(cx + w / 2 - 50 * s, cy - h / 2), (cx + w / 2 - 50 * s, cy - h / 2 + 50 * s), (cx + w / 2, cy - h / 2 + 50 * s)], fill=A((200, 205, 220), k))
    for j, v in enumerate(lines):
        y = cy - h / 2 + 80 * s + j * 55 * s
        txt(d, (cx - w / 2 + 24 * s, y), v, font=F("black", int(42 * s)), fill=A(INK, k), anchor="lm")
        if unit: txt(d, (cx + w / 2 - 20 * s, y), unit, font=F("black", int(30 * s)), fill=A(unit_col, k), anchor="rm")

def building(d, cx, base, s, k, label, col):
    w, h = 300 * s, 230 * s
    d.rectangle([cx - w / 2, base - h, cx + w / 2, base], fill=A((60, 70, 92), k))
    for i in range(5):
        for j in range(3):
            x = cx - w / 2 + 22 * s + i * 54 * s; y = base - h + 22 * s + j * 62 * s
            d.rectangle([x, y, x + 34 * s, y + 38 * s], fill=A((255, 225, 140) if (i + j) % 3 else (120, 140, 170), k))
    pill_k(d, cx, base + 50 * s, label, F("black", int(44 * s)), A(INK, k), A(col, k))

def monitor_room(d, cx, base, s, k, t):
    """NASA navigation: two screens with a trajectory"""
    for j, x in enumerate((cx - 85 * s, cx + 85 * s)):
        d.rounded_rectangle([x - 75 * s, base - 200 * s, x + 75 * s, base - 90 * s], 10, fill=A((20, 30, 50), k), outline=A((150, 170, 200), k), width=4)
        pts = [(x - 60 * s + i * 12 * s, base - 120 * s - (i * 6 * s) - 10 * s * math.sin(i * 0.7 + t * 2 + j)) for i in range(11)]
        d.line(pts, fill=A(MET, k), width=4)
    d.rectangle([cx - 180 * s, base - 80 * s, cx + 180 * s, base - 50 * s], fill=A((90, 100, 120), k))
    for x in (cx - 100 * s, cx + 100 * s):     # two people from behind
        d.ellipse([x - 22 * s, base - 140 * s, x + 22 * s, base - 96 * s], fill=A((40, 40, 55), k))
        d.rounded_rectangle([x - 34 * s, base - 100 * s, x + 34 * s, base - 30 * s], 14, fill=A((40, 40, 55), k))
    pill_k(d, cx, base + 50 * s, "NASA / JPL", F("black", int(44 * s)), A(INK, k), A(SKY, k))

def scale_balance(d, cx, cy, s, k, tilt):
    """balance: left pan «g», right pan «Pfund»"""
    d.polygon([(cx - 40 * s, cy + 190 * s), (cx + 40 * s, cy + 190 * s), (cx, cy)], fill=A((200, 200, 210), k))
    a = tilt * 0.35; L = 230 * s
    x0, y0 = cx - L * math.cos(a), cy - L * math.sin(a); x1, y1 = cx + L * math.cos(a), cy + L * math.sin(a)
    d.line([x0, y0, x1, y1], fill=A((220, 220, 230), k), width=int(10 * s) + 1)
    for (x, y), lab, col in (((x0, y0), "Gramm", MET), ((x1, y1), "Pfund", USC)):
        d.line([x, y, x - 50 * s, y + 90 * s], fill=A((200, 200, 210), k), width=3); d.line([x, y, x + 50 * s, y + 90 * s], fill=A((200, 200, 210), k), width=3)
        d.chord([x - 80 * s, y + 50 * s, x + 80 * s, y + 130 * s], 0, 180, fill=A((210, 210, 220), k))
        pill_k(d, x, y + 160 * s, lab, F("black", int(38 * s)), A(INK, k), A(col, k))

def calculator(d, cx, cy, s, k, shown, blink=0.0):
    w, h = 300 * s, 420 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(30 * s), fill=A((50, 55, 70), k))
    d.rounded_rectangle([cx - w / 2 + 24 * s, cy - h / 2 + 24 * s, cx + w / 2 - 24 * s, cy - h / 2 + 120 * s], 12, fill=A((180, 220, 170), k))
    txt(d, (cx + w / 2 - 40 * s, cy - h / 2 + 72 * s), shown, font=F("black", int(58 * s)), fill=A((20, 40, 20), k), anchor="rm")
    for i in range(4):
        for j in range(4):
            x = cx - w / 2 + 40 * s + i * 62 * s; y = cy - h / 2 + 150 * s + j * 62 * s
            hl = blink if (i == 3 and j == 1) else 0.0
            d.rounded_rectangle([x, y, x + 46 * s, y + 46 * s], 10, fill=A(lerpc((120, 125, 145), GOLD, hl), k))
    txt(d, (cx - w / 2 + 40 * s + 3 * 62 * s + 23 * s, cy - h / 2 + 150 * s + 62 * s + 23 * s), "×", font=F("black", int(36 * s)), fill=A(INK, k), anchor="mm")

def loop_pic(im, t, k=1.0):
    """hook and end: the orbiter on its way to Mars (seamless loop)"""
    paste_c(im, mars(150, t * 0.05), 860, 1010, k)
    d = ImageDraw.Draw(im, "RGBA")
    stars_path(d, [(80, 700), (300, 760), (520, 840), (700, 930)], k * 0.6, col=(200, 220, 255))
    mco(d, 470, 800, 0.85, k, ang=0.25 + 0.03 * math.sin(t * 1.1))
    return d

# ---------------------------------------------------------------- scenes
def hook(V, im, d, t, sc):
    t1 = V.lt("hook", 1) - 0.1
    d = loop_pic(im, t)
    if t < t1:
        k = clamp((t + 0.15) / 0.25)
        g = eio((t - 0.1) / max(0.6, V.wt("hook", 0, "Millionen") - 0.1))
        pill_k(d, 300, 1090, f"{de_num(int(669 * g))} Mio. km", F("black", 54), A(INK, k), A(GOLD, k))
        ku = kw(V, t, "hook", 0, "Umrechnung")
        if ku > 0:
            sz = 1 + 0.5 * (1 - ku)
            txt(d, (470, 600), "?", font=F("black", int(150 * sz)), fill=A(USC, ku), anchor="mm")
        head(im, d, k, "669 MIO. KM", "… und dann eine Umrechnung", subk=ku, subcol=USC)
    else:
        kk = eo((t - t1) / 0.3)
        k1 = kw(V, t, "hook", 1, "125")
        stamp(im, "125 MIO. $", USC, 540, 640, k1, rot=-8, size=110)
        d = ImageDraw.Draw(im, "RGBA")
        head(im, d, kk, "PREIS DES FEHLERS", "rund 125 Millionen Dollar", subk=k1, subcol=GOLD)

def start(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    tl = V.wt("start", 0, "Orbiter")
    up = eio((t - tl) / 2.2)
    calendar(d, 230, 760, 0.85, k, 1998, rot=6)
    d = ImageDraw.Draw(im, "RGBA")
    rocket(d, 760, 1080 - 240 * up, 1.0, k, flame=clamp(up * 4), t=t)
    if up > 0: smoke(d, 760, 1090, t, k * (1 - up), 1.0)
    km = kw(V, t, "start", 0, "Monate")
    if km > 0:
        paste_c(im, earthp(46, t * 0.2), 150, 1050, km); paste_c(im, mars(40, t * 0.1), 940, 1050, km)
        d = ImageDraw.Draw(im, "RGBA")
        q = eio((t - V.wt("start", 0, "Monate")) / 1.2)
        d.arc([150, 900, 940, 1200], 180, 180 + 180 * q, fill=A(GOLD, km), width=6)
        pill_k(d, 545, 1100, "9,5 Monate", F("black", 50), A(INK, km), A(GOLD, km))
    head(im, d, k, "DEZEMBER 1998", "Start zum Mars", subcol=SKY)

def duesen(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    ks = kw(V, t, "duesen", 0, "Solarpanel")
    mco(d, 600, 800, 1.25, k, ang=0.0)
    if ks > 0:   # highlight: only ONE side has a panel
        d.rounded_rectangle([600 - 380 * 1.25 - 20, 800 - 70, 600 - 90 * 1.25 + 10, 800 + 70], 20, outline=A(GOLD, ks), width=6)
        txt(d, (760, 680), "nur links!", font=F("black", 44), fill=A(GOLD, ks), anchor="mm")
    kd = kw(V, t, "duesen", 0, "Düsen")
    if kd > 0:
        ph = ((t - V.wt("duesen", 0, "Düsen")) * 1.5) % 1.0
        puff(d, 600 + 72 * 1.25, 800 + 66 * 1.25, 0.8, kd * (1 - ph), 1.0)
        puff(d, 600 - 72 * 1.25, 800 + 66 * 1.25, 2.3, kd * clamp(1 - abs(ph - 0.5) * 3), 1.0)
        days = 1 + int((t - V.wt("duesen", 0, "Düsen")) * 9)
        pill_k(d, 600, 1070, f"Tag {days}: pfff!", F("black", 48), A(INK, kd), A(SKY, kd))
    head(im, d, k, "FAST JEDEN TAG", "kleine Düsenstösse", subk=kd, subcol=SKY)

def teams(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("teams", 1) - 0.1
    kl_ = max(0.35 * k, kw(V, t, "teams", 0, "Lockheed")); kn = max(0.35 * k, kw(V, t, "teams", 0, "NASA"))
    building(d, 260, 980, 1.0, kl_, "Lockheed Martin", GOLD)
    monitor_room(d, 800, 980, 1.0, kn, t)
    if kn > 0:
        q = ((t - V.wt("teams", 0, "NASA")) * 0.6) % 1.0
        doc(d, 330 + 400 * eio(q), 650 - 60 * math.sin(math.pi * q), 0.45, kn * clamp(4 * (1 - q)))
    if t < t1:
        head(im, d, k, "ZWEI TEAMS", "eine Sonde", subcol=SKY)
    else:
        kk = eo((t - t1) / 0.3)
        d.line([260, 600, 800, 600], fill=A(MET, kk), width=8)
        head(im, d, 1.0, "TEAMWORK!", None)

def einheit(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    kp = kw(V, t, "einheit", 0, "Pfund"); kn = kw(V, t, "einheit", 0, "Newton")
    doc(d, 300, 820, 1.0, k, unit="lbf·s" if kp > 0 else None, unit_col=USC)
    pill_k(d, 300, 1020, "Pfund-Einheiten", F("black", 44), A(INK, kp), A(USC, kp))
    if kn > 0:
        arrow(d, 450, 820, 610, 820, A(WHITE, kn), 10, 30)
        doc(d, 780, 820, 1.0, kn, unit="N·s", unit_col=MET)
        pill_k(d, 780, 1020, "gelesen: Newton", F("black", 44), A(INK, kn), A(MET, kn))
        ke = clamp((t - V.wt("einheit", 0, "Newton") - 0.6) / 0.3)
        if ke > 0: stamp(im, "FALSCH!", USC, 540, 640, ke, rot=-6, size=90); d = ImageDraw.Draw(im, "RGBA")
    head(im, d, k, "PFUND ≠ NEWTON", "gleiche Zahl, andere Einheit", subk=kn, subcol=GOLD)

def rezept(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    # recipe card
    d.rounded_rectangle([110, 600, 520, 900], 18, fill=A((250, 244, 225), k))
    txt(d, (140, 650), "Kuchen", font=F("black", 46), fill=A((120, 60, 30), k), anchor="lm")
    for j, line in enumerate(("3 Eier", "200 Zucker", "1 Prise Salz")):
        hl = kw(V, t, "rezept", 0, "200") if j == 1 else 0.0
        if hl > 0: d.rounded_rectangle([130, 700 + j * 60, 480, 750 + j * 60], 10, fill=A(GOLD, hl * 0.7))
        txt(d, (150, 725 + j * 60), line, font=F("black", 40), fill=A(INK, k), anchor="lm")
    kg = kw(V, t, "rezept", 0, "Gramm")
    tilt = math.sin((t - V.wt("rezept", 0, "Gramm")) * 3.0) * (1 if kg > 0 else 0)
    scale_balance(d, 780, 700, 0.8, k, tilt)
    kk = kw(V, t, "rezept", 0, "Keiner")
    if kk > 0: txt(d, (780, 1080), "?", font=F("black", 120), fill=A(USC, kk), anchor="mm")
    head(im, d, k, "«200 ZUCKER»", "Gramm oder Pfund?", subk=kg, subcol=GOLD)

def faktor(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    ks = kw(V, t, "faktor", 0, "stärker")
    mco(d, 250, 830, 0.6, k)
    g = eio((t - V.wt("faktor", 0, "stärker")) / 0.9)
    y1, y2 = 760, 930
    txt(d, (330, y1 - 55), "gedacht", font=F("black", 38), fill=A(MET, k), anchor="lm")
    arrow(d, 340, y1, 340 + 150, y1, A(MET, k), 22, 50)
    txt(d, (330, y2 - 55), "echt", font=F("black", 38), fill=A(USC, ks), anchor="lm")
    if ks > 0: arrow(d, 340, y2, 340 + 150 + (668 - 150) * g, y2, A(USC, ks), 22, 50)
    pill_k(d, 620, 1070, "× 4,45", F("black", 64), A(INK, ks), A(GOLD, ks))
    head(im, d, k, "4,5 × STÄRKER", "als die Navigation glaubte", subk=ks, subcol=USC)

def drift(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("drift", 1) - 0.1
    paste_c(im, earthp(50, t * 0.2), 130, 760, k); paste_c(im, mars(60, t * 0.1), 940, 940, k)
    d = ImageDraw.Draw(im, "RGBA")
    soll = [(180, 760), (450, 780), (700, 850), (880, 930)]
    stars_path(d, soll, k, col=MET)
    q = eio((t - sc["start"] - 0.2) / max(1.0, t1 - sc["start"]))
    pts = [(180 + 700 * u, 760 + 40 * u + 260 * u * u * u) for u in np.linspace(0, q, 30)] if q > 0 else []
    if len(pts) > 1: d.line(pts, fill=A(USC, k), width=6)
    if pts: mco(d, pts[-1][0], pts[-1][1], 0.32, k, ang=0.3)
    kh = kw(V, t, "drift", 0, "Hinweise")
    if kh > 0:
        bl = 0.5 + 0.5 * math.sin(t * 9)
        d.ellipse([480, 640, 540, 700], fill=A((255, 200, 60), kh * bl)); txt(d, (510, 670), "!", font=F("black", 44), fill=A(INK, kh), anchor="mm")
    if t < t1:
        head(im, d, k, "MONATELANG", "driftet sie vom Kurs ab", subcol=USC)
    else:
        head(im, d, 1.0, "SCHLIMM?", None)

def ankunft(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    # Mars limb at the bottom: surface + atmosphere bands (not to scale: heights exaggerated)
    cy, R = 2150, 1150
    d.ellipse([540 - R - 260, cy - R - 260, 540 + R + 260, cy + R + 260], fill=A((255, 150, 110), k * 0.08))
    d.ellipse([540 - R - 120, cy - R - 120, 540 + R + 120, cy + R + 120], fill=A((255, 150, 110), k * 0.14))
    d.ellipse([540 - R, cy - R, 540 + R, cy + R], fill=A((190, 85, 50), k))
    def alt_y(km): return cy - R - km * 2.6
    k150 = kw(V, t, "ankunft", 0, "150"); k60 = kw(V, t, "ankunft", 0, "60")
    for km, col, kk, lab in ((150, MET, k150, "geplant: 150 km"), (60, USC, k60, "echt: ~60 km")):
        if kk <= 0: continue
        y = alt_y(km)
        stars_path(d, [(60, y), (1020, y)], kk, col=col, dash=22, width=5)
        pill_k(d, 680, y - 42, lab, F("black", 42), A(INK, kk), A(col, kk))
    q = eio((t - V.wt("ankunft", 0, "Tatsächlich")) / 1.2)
    xs = 900 - 500 * q; ys = alt_y(150) + (alt_y(60) - alt_y(150)) * q
    mco(d, xs, ys - 40, 0.3, k, ang=-0.2)
    date_card(d, 190, 650, k, "SEPT.", "23", 0.6)
    head(im, d, k, "23.9.1999", "Ankunft am Mars", subcol=GOLD)

def verglueht(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("verglueht", 1) - 0.1
    kv = kw(V, t, "verglueht", 0, "verschwindet")
    q = eio((t - V.wt("verglueht", 0, "verschwindet") + 0.3) / 1.6)
    mco(d, 150 + 450 * q, 760 + 90 * q, 0.28, k, ang=0.3, glow=0.9 * kv)   # flies behind the planet
    paste_c(im, mars(260, t * 0.05), 600, 870, k)
    d = ImageDraw.Draw(im, "RGBA")
    k85 = kw(V, t, "verglueht", 0, "85")
    if k85 > 0:
        d.ellipse([600 - 300, 870 - 300, 600 + 300, 870 + 300], outline=A(USC, k85), width=6)
        pill_k(d, 600, 530 + 20, "Grenze: 85 km", F("black", 44), A(INK, k85), A(USC, k85))
    kn = kw(V, t, "verglueht", 0, "nie")
    for j in range(3):   # radio waves that stop
        r = 40 + 40 * j
        d.arc([150 - r, 1000 - r, 150 + r, 1000 + r], 300, 60, fill=A(SKY, (1 - kn) * k * (0.9 - 0.25 * j)), width=6)
    if kn > 0:
        d.line([110, 960, 190, 1040], fill=A(USC, kn), width=10); d.line([190, 960, 110, 1040], fill=A(USC, kn), width=10)
    if t < t1:
        head(im, d, k, "FUNKSTILLE", "die Sonde meldet sich nie wieder", subk=kn, subcol=USC)
    else:
        head(im, d, 1.0, "WEGEN PFUND?!", None)

def wort(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    km = kw(V, t, "wort", 0, "mal")
    doc(d, 270, 820, 1.0, k, unit="lbf·s", unit_col=USC)
    calculator(d, 720, 830, 0.9, k, "× 4,45" if km > 0 else "0", blink=km * (0.5 + 0.5 * math.sin(t * 10)))
    if km > 0:
        stamp(im, "GERETTET", MET, 540, 1060, clamp((t - V.wt("wort", 0, "mal") - 0.4) / 0.3), rot=-5, size=80)
        d = ImageDraw.Draw(im, "RGBA")
    head(im, d, k, "× 4,45", "eine Umrechnung hätte gereicht", subk=kw(V, t, "wort", 0, "Umrechnung"), subcol=MET)

def end(V, im, d, t, sc):
    d = loop_pic(im, t)   # same picture as the hook (seamless loop)
    end_cta(V, im, d, t, "METRISCH?", "Metrisch oder amerikanisch?", "Was ist logischer?")

DRAW = dict(hook=hook, start=start, duesen=duesen, teams=teams, einheit=einheit, rezept=rezept, faktor=faktor,
            drift=drift, ankunft=ankunft, verglueht=verglueht, wort=wort, end=end)

def sfx(V, fx):
    story_sfx(V, fx); W_ = V.wt
    fx.lib("space_ambience_loop", 0.0, 0.05); fx.whoosh(0.1, 1.0, 0.12)
    fx.lib("glitch", W_("hook", 0, "Umrechnung"), 0.06)
    fx.impact(W_("hook", 1, "125"), 0.2)
    fx.lib("rocket", W_("start", 0, "Orbiter"), 0.06)
    fx.pop(W_("duesen", 0, "Düsen"), 0.12)
    fx.lib("oxi_blip", V.lt("teams", 1), 0.12)
    fx.lib("wrong", W_("einheit", 0, "Newton") + 0.6, 0.07)
    fx.lib("drumroll", W_("faktor", 0, "stärker") - 0.2, 0.04)
    fx.lib("radio", W_("drift", 0, "Hinweise"), 0.04)
    fx.lib("riser", V.lt("ankunft"), 0.05); fx.impact(W_("ankunft", 0, "60"), 0.18)
    fx.lib("explosion", W_("verglueht", 0, "verschwindet") + 0.6, 0.05)
    fx.lib("oxi_jump", V.lt("verglueht", 1), 0.12)
    fx.lib("correct", W_("wort", 0, "mal") + 0.4, 0.07)

# Oxi: (x, y, size, flip); always beside the graphics (x >= 930 or <= 140)
def spot(V, t):
    k = V.at(t)["key"]
    if k in ("hook", "end"): return (960, 640 + 15 * math.sin(t * 1.3), 0.34, True)
    if k == "start": return (130, 1000, 0.3, False)
    if k == "duesen": return (980, 1040, 0.3, True)
    if k == "teams":
        if t < V.lt("teams", 1) - 0.1: return (520, 880, 0.3, False)
        return (520, 840, 0.45, False)
    if k == "einheit": return (530, 960, 0.3, False)
    if k == "rezept": return (130, 1040, 0.3, False)
    if k == "faktor": return (980, 700, 0.3, True)
    if k == "drift":
        if t < V.lt("drift", 1) - 0.1: return (980, 680, 0.3, True)
        return (840, 700, 0.5, True)
    if k == "ankunft": return (985, 700, 0.3, True)
    if k == "verglueht":
        if t < V.lt("verglueht", 1) - 0.1: return (980, 1060, 0.3, True)
        return (930, 680, 0.5, True)
    if k == "wort": return (130, 1080, 0.28, False)
    return (960, 1000, 0.34, True)

def post(V, im, t, i):
    x = y = s = 0.0; n = 8
    for j in range(n):
        a, b, c, _ = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n
    fl = spot(V, t)[3]
    pose, face = _auto(V, t); mode = im.mode
    im = draw_on(im, x, y, s, pose, face, t, fl)
    return im if im.mode == mode else im.convert(mode)
