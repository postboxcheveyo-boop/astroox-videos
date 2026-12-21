"""Der Astronaut, der auf dem Mond Golf spielte (Fabrik-Short 14, Helmut + Oxi, Look 2.0):
Alan Shepard, Apollo 14, 6.2.1971 – «miles and miles», 2021 nachgemessen: rund 22 und 37 Meter (USGA / Andy Saunders)."""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((4, 8, 24), (18, 30, 70)), "deep": ((2, 4, 14), (12, 18, 44)),
          "moon": ((6, 8, 18), (30, 32, 46)), "pool": ((6, 22, 40), (20, 70, 110)),
          "museum": ((30, 20, 14), (86, 60, 38)), "lab": ((6, 16, 30), (24, 60, 90))}
STAR_WEIGHT = {"space": 1.0, "deep": 1.0, "moon": 0.8, "pool": 0.1, "museum": 0.0, "lab": 0.3}
MUSIC = {"mood": "playful"}

def theme_for(V, t):
    k = V.at(t)["key"]
    if k in ("hook", "end", "anzug", "schlag", "meilen", "ergebnis"): return "moon"
    if k == "becken": return "pool"
    if k == "museum": return "museum"
    if k in ("messung", "schlaeger"): return "lab"
    if k == "socke": return "deep"
    return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

INK, SKY, SUIT, GREY = (14, 16, 30), (150, 210, 255), (238, 238, 242), (150, 148, 145)
TURF, POOL = (90, 200, 120), (60, 170, 230)

# ---------------------------------------------------------------- own drawings (no AI)
def ground(d, k, y=1080, seed=7, col=(128, 126, 122)):
    """grey lunar surface with a few flat craters (seeded: same picture every call)"""
    pts = [(0, 1920), (0, y)]
    for x in range(0, 1101, 30): pts.append((x, y - 14 * math.sin(x / 150 + seed) - 6 * math.sin(x / 47)))
    pts += [(1080, y), (1080, 1920)]
    d.polygon(pts, fill=A(col, k))
    rng = random.Random(seed)
    for _ in range(9):
        cx = rng.uniform(40, 1040); cy = y + rng.uniform(40, 170); r = rng.uniform(22, 60)
        d.ellipse([cx - r, cy - r * 0.28, cx + r, cy + r * 0.28], fill=A((100, 98, 95), k))
        d.arc([cx - r, cy - r * 0.28, cx + r, cy + r * 0.28], 180, 360, fill=A((165, 163, 158), k), width=3)

def crater(d, cx, cy, r, k):
    d.ellipse([cx - r, cy - r * 0.3, cx + r, cy + r * 0.3], fill=A((92, 90, 88), k))
    d.arc([cx - r, cy - r * 0.3, cx + r, cy + r * 0.3], 180, 360, fill=A((175, 172, 168), k), width=5)

def ball(d, x, y, r, k, glow=0.0):
    if k <= 0.01: return
    if glow > 0: soft_glow(d, x, y, r * 4, (255, 255, 230), alpha=k * glow)
    d.ellipse([x - r, y - r, x + r, y + r], fill=A((252, 252, 250), k), outline=A((190, 190, 195), k), width=max(1, int(r / 6)))
    for a in (0.6, 2.2, 3.8, 5.0):
        px, py = x + r * 0.45 * math.cos(a), y + r * 0.45 * math.sin(a)
        d.ellipse([px - r * 0.12, py - r * 0.12, px + r * 0.12, py + r * 0.12], fill=A((210, 210, 215), k))

def club(d, x0, y0, ang, L, k, s=1.0, head_col=(200, 205, 215)):
    """golf club from grip (x0, y0), angle in radians (0 = straight down), length L"""
    x1, y1 = x0 + L * math.sin(ang), y0 + L * math.cos(ang)
    d.line([x0, y0, x1, y1], fill=A((185, 185, 195), k), width=max(3, int(8 * s)))
    ca, sa = math.cos(ang), math.sin(ang)
    hp = [(0, 0), (46, -6), (52, 16), (4, 22)]
    d.polygon([(x1 + (px * ca + py * sa) * s, y1 + (-px * sa + py * ca) * s) for px, py in hp], fill=A(head_col, k))
    return x1, y1

def golfer(d, cx, base, s, k, swing=0.0, t=0.0):
    """Shepard in his stiff suit, swinging ONE-handed. swing: -1 = backswing, 0 = address, 1 = follow-through"""
    if k <= 0.01: return
    # backpack (PLSS)
    d.rounded_rectangle([cx - 70 * s, base - 300 * s, cx + 10 * s, base - 150 * s], int(16 * s), fill=A((205, 205, 210), k))
    # legs and boots
    for sx in (-1, 1):
        d.rounded_rectangle([cx + sx * 22 * s - 24 * s, base - 130 * s, cx + sx * 22 * s + 24 * s, base - 10 * s], int(18 * s), fill=A(SUIT, k))
        d.rounded_rectangle([cx + sx * 22 * s - 32 * s, base - 26 * s, cx + sx * 22 * s + 30 * s, base], int(10 * s), fill=A((90, 90, 100), k))
    # torso
    d.rounded_rectangle([cx - 55 * s, base - 270 * s, cx + 55 * s, base - 115 * s], int(40 * s), fill=A(SUIT, k))
    d.rectangle([cx - 30 * s, base - 225 * s, cx + 30 * s, base - 195 * s], fill=A((90, 120, 200), k))
    d.rectangle([cx - 30 * s, base - 225 * s, cx - 10 * s, base - 210 * s], fill=A(RED, k))
    # commander stripes on the arm (Shepard's suit had red stripes)
    # helmet with gold visor
    d.ellipse([cx - 50 * s, base - 360 * s, cx + 50 * s, base - 260 * s], fill=A(SUIT, k))
    d.ellipse([cx - 34 * s, base - 345 * s, cx + 38 * s, base - 285 * s], fill=A((215, 165, 60), k))
    d.ellipse([cx - 20 * s, base - 338 * s, cx - 2 * s, base - 322 * s], fill=A((255, 235, 170), k * 0.8))
    # left arm hangs (stiff), right arm holds the club
    d.rounded_rectangle([cx - 78 * s, base - 255 * s, cx - 46 * s, base - 150 * s], int(14 * s), fill=A((228, 228, 234), k))
    ang = -0.15 + 1.35 * swing                 # club angle (0 = down)
    sx, sy = cx + 48 * s, base - 240 * s       # shoulder
    hx, hy = sx + 70 * s * math.sin(ang * 0.6 + 0.2), sy + 70 * s * math.cos(ang * 0.6 + 0.2)
    d.line([sx, sy, hx, hy], fill=A((228, 228, 234), k), width=int(30 * s))
    d.ellipse([hx - 18 * s, hy - 18 * s, hx + 18 * s, hy + 18 * s], fill=A((200, 200, 205), k))
    for st in (0.35, 0.55):                    # red commander stripes
        px, py = sx + (hx - sx) * st, sy + (hy - sy) * st
        d.ellipse([px - 15 * s, py - 6 * s, px + 15 * s, py + 6 * s], fill=A(RED, k))
    return club(d, hx, hy, ang, 175 * s, k, s)

def sock(d, cx, cy, s, k, t=0.0):
    """white tube sock with two golf balls peeking out"""
    d.rounded_rectangle([cx - 70 * s, cy - 220 * s, cx + 70 * s, cy + 120 * s], int(60 * s), fill=A((245, 245, 240), k))
    d.rounded_rectangle([cx - 70 * s, cy + 40 * s, cx + 170 * s, cy + 160 * s], int(60 * s), fill=A((245, 245, 240), k))
    for j, col in enumerate(((200, 60, 60), (60, 90, 200))):
        d.rectangle([cx - 70 * s, cy - 190 * s + j * 30 * s, cx + 70 * s, cy - 176 * s + j * 30 * s], fill=A(col, k))
    bob = 6 * math.sin(t * 3)
    ball(d, cx - 26 * s, cy - 222 * s + bob, 40 * s, k); ball(d, cx + 28 * s, cy - 212 * s - bob, 40 * s, k)

def scoop_tool(d, x0, y, L, k, s=1.0, head=0.0):
    """contingency sample collector: aluminium rod in 5 segments, either with the scoop or the iron head"""
    seg = L / 5
    for j in range(5):
        d.rounded_rectangle([x0 + j * seg + 3, y - 10 * s, x0 + (j + 1) * seg - 3, y + 10 * s], int(8 * s), fill=A((190, 192, 200) if j % 2 else (170, 172, 182), k))
    xe = x0 + L
    if head < 1:   # the original scoop (bag ring)
        d.ellipse([xe - 10, y - 50 * s, xe + 60 * s, y + 50 * s], outline=A((170, 172, 182), k * (1 - head)), width=int(8 * s))
    if head > 0:   # the 6-iron head
        d.polygon([(xe, y - 14 * s), (xe + 30 * s, y - 20 * s), (xe + 50 * s, y + 90 * s), (xe - 30 * s, y + 104 * s), (xe - 34 * s, y + 70 * s)], fill=A((210, 214, 224), k * head))
        txt(d, (xe + 6 * s, y + 66 * s), "6", font=F("black", int(36 * s)), fill=A(INK, k * head), anchor="mm")

def tvframe(d, cx, cy, w, h, k):
    d.rounded_rectangle([cx - w / 2 - 26, cy - h / 2 - 26, cx + w / 2 + 26, cy + h / 2 + 26], 36, fill=A((70, 52, 40), k))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 24, outline=A((30, 30, 30), k), width=8)

def lro(d, cx, cy, s, k):
    """Lunar Reconnaissance Orbiter (simplified): box, one solar wing, camera"""
    d.rectangle([cx - 40 * s, cy - 40 * s, cx + 40 * s, cy + 40 * s], fill=A((215, 175, 70), k))
    d.rectangle([cx + 40 * s, cy - 6 * s, cx + 70 * s, cy + 6 * s], fill=A((170, 170, 180), k))
    d.rectangle([cx + 70 * s, cy - 50 * s, cx + 200 * s, cy + 50 * s], fill=A((50, 90, 190), k), outline=A((160, 190, 240), k), width=3)
    d.ellipse([cx - 22 * s, cy + 30 * s, cx + 22 * s, cy + 60 * s], fill=A((40, 40, 50), k))

def film_strip(d, x, y, w, k, t, n=4):
    h = 170
    d.rectangle([x, y, x + w, y + h], fill=A((25, 22, 20), k))
    for i in range(int(w / 40) + 1):
        xx = x + ((i * 40 + t * 60) % w)
        d.rectangle([xx, y + 8, xx + 18, y + 22], fill=A((200, 200, 190), k)); d.rectangle([xx, y + h - 22, xx + 18, y + h - 8], fill=A((200, 200, 190), k))
    fw = w / n
    for i in range(n):
        fx = x + i * fw + 10
        d.rectangle([fx, y + 32, fx + fw - 20, y + h - 32], fill=A((70, 70, 72), k))
        d.ellipse([fx + 14 + i * 12, y + 70, fx + 28 + i * 12, y + 84], fill=A((240, 240, 235), k))   # the ball, frame by frame

# ---------------------------------------------------------------- the loop picture (hook + end)
def loop_pic(im, t, k=1.0, swing=None):
    paste_c(im, earthp(70, t * 0.05), 900, 640, k * 0.95)
    d = ImageDraw.Draw(im, "RGBA")
    ground(d, k, 1090)
    lander(d, 190, 1060, 0.9, k * 0.85)
    flag(d, 330, 1080, 0.6, k * 0.85)
    sw = 0.0 if swing is None else swing
    golfer(d, 560, 1110, 1.0, k, swing=sw, t=t)
    return d

# ---------------------------------------------------------------- scenes
def hook(V, im, d, t, sc):
    t1 = V.lt("hook", 1) - 0.1
    if t < t1:
        km = kw(V, t, "hook", 0, "meilenweit")
        sw = -0.9 * eio(t / 0.9) if km <= 0 else -0.9 + 2.0 * eo(km * 1.6)
        d = loop_pic(im, t, swing=sw)
        q = eio((t - V.wt("hook", 0, "meilenweit")) / 1.4)
        if q <= 0: ball(d, 640, 1105, 13, 1.0)
        else:
            bx, by = 640 + 440 * q, 1105 - 520 * math.sin(math.pi * 0.5 * q)
            ball(d, bx, by, 13 * (1 - 0.5 * q), 1.0, glow=0.6)
        head(im, d, clamp((t + 0.2) / 0.3), "GOLF AUF DEM MOND", "angeblich meilenweit", subk=km, subcol=GOLD)
    else:
        d = loop_pic(im, t, swing=1.1)
        kk = eo((t - t1) / 0.3); kn = kw(V, t, "hook", 1, "nachgemessen")
        # measuring tape unrolls from the tee
        L = 900 * eio((t - V.wt("hook", 1, "nachgemessen")) / 1.0)
        if L > 0:
            d.rectangle([80, 1150, 80 + L, 1190], fill=A((250, 210, 60), kn))
            for x in range(80, int(80 + L), 45): d.line([x, 1150, x, 1166], fill=A(INK, kn), width=3)
        stamp(im, "?", GOLD, 900, 860, kn, rot=8, size=150); d = ImageDraw.Draw(im, "RGBA")
        head(im, d, kk, "50 JAHRE SPÄTER", "hat jemand nachgemessen", subk=kn, subcol=GOLD)

def socke(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    paste_c(im, moon(150, t * 0.03), 830, 760, k)
    d = ImageDraw.Draw(im, "RGBA")
    pill_k(d, 830, 960, "Apollo 14", F("black", 46), A(INK, k), A(SKY, k))
    ks = kw(V, t, "socke", 0, "Golfbälle")
    yy = 830 + 260 * (1 - eo(ks))
    if ks > 0: sock(d, 360, yy, 1.0, ks, t)
    kso = kw(V, t, "socke", 0, "Socke")
    if kso > 0: pill_k(d, 400, 1080, "2 Bälle, 1 Socke", F("black", 48), A(INK, kso), A(GOLD, kso))
    head(im, d, k, "ALAN SHEPARD", "Kommandant von Apollo 14", subcol=SKY)

def schlaeger(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("schlaeger", 1) - 0.1
    kst = kw(V, t, "schlaeger", 0, "Stiel"); kk = kw(V, t, "schlaeger", 0, "Kopf")
    scoop_tool(d, 120, 760, 720, max(0.4 * k, kst), 1.0, head=eio(kk * 1.2))
    if kst > 0: pill_k(d, 400, 850, "Werkzeug für Mondgestein", F("black", 42), A(INK, kst), A(SKY, kst))
    if kk > 0:
        arrow(d, 640, 1010, 820, 900, A(GOLD, kk), 8, 28)
        pill_k(d, 520, 1040, "Kopf: Eisen 6", F("black", 46), A(INK, kk), A(GOLD, kk))
    if t < t1:
        head(im, d, k, "DER SCHLÄGER", "selbst gebaut", subcol=SKY)
    else:
        kq = eo((t - t1) / 0.3)
        stamp(im, "GOLF?!", ORANGE, 520, 640, kq, rot=-6, size=90); d = ImageDraw.Draw(im, "RGBA")
        head(im, d, 1.0, "WERKZEUG?!", None)

def anzug(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    ground(d, k, 1100, seed=3)
    kh = kw(V, t, "anzug", 0, "Hand")
    sw = -0.5 + 0.5 * math.sin((t - sc["start"]) * 2.2) if kh > 0 else 0.0
    golfer(d, 480, 1120, 1.35, k, swing=sw, t=t)
    if kh > 0:
        pill_k(d, 760, 640, "1 Hand", F("black", 60), A(INK, kh), A(GOLD, kh))
        d.ellipse([540, 760, 680, 900], outline=A(GOLD, kh), width=6)
    kf = kw(V, t, "anzug", 0, "Füsse")
    if kf > 0:
        txt(d, (600, 1030), "?", font=F("black", 110), fill=A(ORANGE, kf), anchor="mm")
        pill_k(d, 780, 900, "Füsse? kaum sichtbar", F("black", 40), A(INK, kf), A(ORANGE, kf))
    head(im, d, k, "STEIFER ANZUG", "nur einhändig", subk=kh, subcol=GOLD)

def schwerkraft(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    kg = kw(V, t, "schwerkraft", 0, "Schwerkraft"); kl_ = kw(V, t, "schwerkraft", 0, "Luft")
    # two scales: Earth vs Moon pull (arrow lengths 6:1)
    paste_c(im, earthp(80, t * 0.1), 230, 720, k); paste_c(im, moon(80, t * 0.05), 230, 960, k)
    d = ImageDraw.Draw(im, "RGBA")
    arrow(d, 350, 720, 350 + 540 * eio(kg + 0.001), 720, A(SKY, max(0.3 * k, kg)), 18, 44)
    arrow(d, 350, 960, 350 + 90 * eio(kg + 0.001), 960, A(GOLD, max(0.3 * k, kg)), 18, 44)
    if kg > 0:
        txt(d, (360, 660), "Erde: 1 g", font=F("black", 42), fill=A(SKY, kg), anchor="lm")
        txt(d, (360, 900), "Mond: 1/6 g", font=F("black", 42), fill=A(GOLD, kg), anchor="lm")
    if kl_ > 0:     # "no air": wind lines crossed out
        for j in range(3): d.line([560, 1060 + j * 26, 760, 1060 + j * 26], fill=A(WHITE, kl_ * 0.8), width=6)
        d.line([540, 1040, 780, 1140], fill=A(RED, kl_), width=12)
        pill_k(d, 660, 1180, "keine Luft", F("black", 42), A(INK, kl_), A(WHITE, kl_))
    head(im, d, k, "6× WENIGER", "Schwerkraft, und keine Luft", subk=kg, subcol=GOLD)

def schlag(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("schlag", 1) - 0.1
    ground(d, k, 1000, seed=11, col=(120, 118, 115))
    crater(d, 800, 1090, 130, k)
    tvframe(d, 540, 860, 960, 420, k * 0.9)
    txt(d, (110, 690), "LIVE", font=F("black", 42), fill=A(RED, k * (0.6 + 0.4 * math.sin(t * 6))), anchor="lm")
    kb = kw(V, t, "schlag", 0, "erste")
    tb = V.wt("schlag", 0, "erste")
    sw = -0.9 * eio((t - tb + 0.6) / 0.6) if t < tb else -0.9 + 1.8 * eo((t - tb) / 0.25)
    golfer(d, 300, 1050, 0.95, k, swing=sw, t=t)
    q = eio((t - tb - 0.1) / 1.2)
    if q <= 0: ball(d, 390, 1045, 12, k)
    else: ball(d, 390 + 410 * q, 1045 - 90 * math.sin(math.pi * q) + 40 * q, 12, k)
    if q >= 1:
        for j in range(6):   # dust puff in the crater
            a = j * 1.05; r = 18 + 10 * math.sin(t * 3 + j)
            d.ellipse([800 + 40 * math.cos(a) - r, 1080 + 12 * math.sin(a) - r, 800 + 40 * math.cos(a) + r, 1080 + 12 * math.sin(a) + r], fill=A((200, 198, 192), 0.5 * k))
    date_card(d, 800, 730, k, "FEB.", "6", 0.42)
    if t < t1:
        head(im, d, k, "6. FEBRUAR 1971", "live im Fernsehen", subcol=SKY)
    else:
        head(im, d, 1.0, "KRATER!", "voll daneben", subcol=ORANGE)

def meilen(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    ground(d, k, 1100, seed=5)
    tz = V.wt("meilen", 0, "zweiten")
    sw = -0.9 if t < tz + 0.2 else -0.9 + 2.0 * eo((t - tz - 0.2) / 0.25)
    golfer(d, 220, 1120, 1.0, k, swing=sw, t=t)
    q = eio((t - tz - 0.3) / 2.6)
    if q <= 0: ball(d, 310, 1115, 13, k)
    else:
        bx, by = 310 + 900 * q, 1115 - 560 * math.sin(math.pi * 0.55 * q)
        pts = [(310 + 900 * u, 1115 - 560 * math.sin(math.pi * 0.55 * u)) for u in np.linspace(0, q, 24)]
        d.line(pts, fill=A(GOLD, k * 0.6), width=4)
        ball(d, bx, by, 13, k, glow=0.6)
    km = kw(V, t, "meilen", 0, "meilen")
    if km > 0:
        mi = 1 + int(eio((t - V.wt("meilen", 0, "meilen")) / 1.5) * 8)
        pill_k(d, 720, 680, f"«{mi} Meilen …»", F("black", 54), A(INK, km), A(GOLD, km))
    head(im, d, k, "BALL ZWEI", "«meilen- und meilenweit»", subk=km, subcol=GOLD)

def messung(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    ka = kw(V, t, "messung", 0, "Andy"); kf = kw(V, t, "messung", 0, "Film"); ko = kw(V, t, "messung", 0, "Fotos")
    if kf > 0: film_strip(d, 60, 620, 700, kf, t)
    if ko > 0:
        paste_c(im, moon(170, 0.2), 840, 1010, ko); d = ImageDraw.Draw(im, "RGBA")
        lro(d, 640, 860, 0.55, ko)
        for j in range(4):   # camera scan cone
            d.line([640, 885, 760 + j * 50, 960], fill=A(SKY, ko * 0.4), width=3)
        pill_k(d, 400, 1080, "Fotos aus der Umlaufbahn", F("black", 40), A(INK, ko), A(SKY, ko))
    if ka > 0: pill_k(d, 300, 860, "Bildexperte Andy Saunders", F("black", 40), A(INK, ka), A(GOLD, ka))
    head(im, d, k, "2021", "die Nachmessung", subcol=SKY)

def ergebnis(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("ergebnis", 1) - 0.1
    ground(d, k, 1000, seed=9)
    # tee at the left, tape to the right; 1 m = 22 px (37 m = 814 px)
    x0, y = 120, 1110
    d.rectangle([x0, y, x0 + 860, y + 40], fill=A((250, 210, 60), k))
    for m in range(0, 40, 5):
        x = x0 + m * 22; d.line([x, y, x, y + 18], fill=A(INK, k), width=3)
        if m % 10 == 0: txt(d, (x, y + 28), str(m), font=F("black", 22), fill=A(INK, k), anchor="mm")
    d.polygon([(x0 - 10, y - 4), (x0 + 10, y - 4), (x0, y - 30)], fill=A(WHITE, k))
    k1 = kw(V, t, "ergebnis", 0, "22"); k2 = kw(V, t, "ergebnis", 0, "37")
    for kk, m, lab, yy in ((k1, 22, "Ball 1: ~22 m", 1030), (k2, 37, "Ball 2: ~37 m", 900)):
        if kk <= 0: continue
        x = x0 + m * 22 * eio(kk * 1.3)
        d.line([x, y, x, yy + 30], fill=A(GOLD, kk), width=4)
        ball(d, x, y - 14, 14, kk)
        pill_k(d, min(x, 840), yy, lab, F("black", 46), A(INK, kk), A(GOLD, kk))
    if t < t1:
        head(im, d, k, "ERGEBNIS", "nicht meilenweit", subk=k1, subcol=GOLD)
    else:
        stamp(im, "MEILEN?!", ORANGE, 540, 690, eo((t - t1) / 0.3), rot=-6, size=96); d = ImageDraw.Draw(im, "RGBA")
        head(im, d, 1.0, "ECHT JETZT?!", None)

def becken(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    # Olympic pool, 50 m long (18 px per m = 900 px)
    x0, y0, ph = 90, 610, 210
    d.rounded_rectangle([x0 - 16, y0 - 16, x0 + 900 + 16, y0 + ph + 16], 20, fill=A((230, 230, 225), k))
    d.rectangle([x0, y0, x0 + 900, y0 + ph], fill=A(POOL, k))
    for j in range(1, 4): d.line([x0, y0 + j * ph / 4, x0 + 900, y0 + j * ph / 4], fill=A((255, 255, 255), k * 0.6), width=3)
    txt(d, (x0 + 900, y0 + ph + 40), "50 m", font=F("black", 40), fill=A(WHITE, k), anchor="rm")
    q = eio((t - sc["start"] - 0.3) / 1.2)
    xb = x0 + 37 * 18 * q
    d.line([x0, y0 + ph / 2, xb, y0 + ph / 2], fill=A(GOLD, k), width=8)
    ball(d, xb, y0 + ph / 2, 16, k)
    pill_k(d, x0 + 37 * 18, y0 - 50, "37 m", F("black", 48), A(INK, k), A(GOLD, k))
    ke = kw(V, t, "becken", 0, "Eisen")
    if ke > 0:   # Earth, hobby golfer with a 6-iron: well over 100 m (bar runs off the screen)
        L = 1100 * eio((t - V.wt("becken", 0, "Eisen")) / 1.6)
        y1 = 950
        txt(d, (x0, y1 - 48), "Erde, Eisen 6: über 100 m", font=F("black", 40), fill=A(TURF, ke), anchor="lm")
        d.rounded_rectangle([x0, y1 - 20, x0 + L, y1 + 20], 20, fill=A(TURF, ke))
        d.rounded_rectangle([x0, y1 + 40, x0 + 333, y1 + 70], 15, fill=A(GOLD, ke))
        txt(d, (x0 + 355, y1 + 55), "Mond: 37 m", font=F("black", 34), fill=A(GOLD, ke), anchor="lm")
    head(im, d, k, "KÜRZER ALS", "ein Olympia-Schwimmbecken", subcol=SKY)

def museum(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    kb = kw(V, t, "museum", 0, "Bälle")
    # display case with the club
    d.rectangle([120, 620, 560, 1120], fill=A((200, 230, 240), k * 0.18), outline=A((220, 240, 250), k), width=5)
    d.rectangle([100, 1120, 580, 1170], fill=A((70, 50, 35), k))
    club(d, 420, 690, -0.35, 360, k, 1.6)
    pill_k(d, 340, 1210, "Golfmuseum, USA", F("black", 40), A(INK, k), A(GOLD, k))
    if kb > 0:
        paste_c(im, moon(170, t * 0.03), 830, 860, kb); d = ImageDraw.Draw(im, "RGBA")
        tw = 0.5 + 0.5 * math.sin(t * 5)
        ball(d, 800, 830, 9, kb, glow=0.6 * tw); ball(d, 860, 890, 9, kb, glow=0.6 * (1 - tw))
        pill_k(d, 830, 1080, "noch dort", F("black", 46), A(INK, kb), A(WHITE, kb))
    head(im, d, k, "HEUTE", "Schläger im Museum, Bälle auf dem Mond", subk=None, subcol=GOLD)

def end(V, im, d, t, sc):
    d = loop_pic(im, t)   # same picture as the hook (seamless loop)
    ball(d, 640, 1105, 13, 1.0)
    end_cta(V, im, d, t, "37 METER?", "Weiter als 37 Meter?", "JA oder NEIN?")

DRAW = dict(hook=hook, socke=socke, schlaeger=schlaeger, anzug=anzug, schwerkraft=schwerkraft, schlag=schlag,
            meilen=meilen, messung=messung, ergebnis=ergebnis, becken=becken, museum=museum, end=end)

def sfx(V, fx):
    story_sfx(V, fx); W_ = V.wt
    fx.lib("space_ambience_loop", 0.0, 0.05); fx.whoosh(0.1, 1.0, 0.12)
    fx.lib("sparkle", W_("hook", 0, "meilenweit"), 0.06)
    fx.lib("tick_loop", W_("hook", 1, "nachgemessen"), 0.04)
    fx.pop(W_("socke", 0, "Socke"), 0.12)
    fx.lib("oxi_blip", V.lt("schlaeger", 1), 0.12)
    fx.lib("drumroll", W_("schlag", 0, "erste") - 0.5, 0.04)
    fx.impact(W_("schlag", 0, "Krater"), 0.15)
    fx.lib("wrong", V.lt("schlag", 1), 0.06)
    fx.whoosh(W_("meilen", 0, "zweiten") + 0.3, 1.0, 0.1)
    fx.lib("radio", W_("messung", 0, "Fotos"), 0.04)
    fx.lib("sting", W_("ergebnis", 0, "37"), 0.06)
    fx.lib("oxi_jump", V.lt("ergebnis", 1), 0.12)
    fx.lib("correct", W_("museum", 0, "Bälle"), 0.06)

# Oxi: (x, y, size, flip); always beside the graphics (x >= 930 or <= 140)
def spot(V, t):
    k = V.at(t)["key"]
    if k in ("hook", "end"): return (980, 900 + 15 * math.sin(t * 1.3), 0.32, True)
    if k == "socke": return (130, 640, 0.3, False)
    if k == "schlaeger":
        if t < V.lt("schlaeger", 1) - 0.1: return (980, 1060, 0.3, True)
        return (900, 1000, 0.45, True)
    if k == "anzug": return (130, 700, 0.3, False)
    if k == "schwerkraft": return (980, 1080, 0.3, True)
    if k == "schlag":
        if t < V.lt("schlag", 1) - 0.1: return (990, 1000, 0.3, True)
        return (960, 980, 0.45, True)
    if k == "meilen": return (130, 700, 0.3, False)
    if k == "messung": return (980, 640, 0.3, True)
    if k == "ergebnis":
        if t < V.lt("ergebnis", 1) - 0.1: return (980, 680, 0.3, True)
        return (930, 680, 0.45, True)
    if k == "becken": return (985, 1060, 0.28, True)
    if k == "museum": return (985, 640, 0.3, True)
    return (960, 1000, 0.34, True)

def post(V, im, t, i):
    x = y = s = 0.0; n = 8
    for j in range(n):
        a, b, c, _ = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n
    fl = spot(V, t)[3]
    pose, face = _auto(V, t); mode = im.mode
    im = draw_on(im, x, y, s, pose, face, t, fl)
    return im if im.mode == mode else im.convert(mode)
