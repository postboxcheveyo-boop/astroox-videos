"""Was wäre, wenn du durch einen Tunnel durch die Erde springst? (Fabrik-Short 11, Helmut + Oxi): 38 Minuten bis Neuseeland, am Rand festhalten"""
from kit6 import *
from oxi import draw_on, _auto
from vid_skylab_strafzettel import plane
from vid_sandwich_schmuggel import pizza

THEMES = {"space": ((4, 8, 24), (18, 30, 70)), "deep": ((2, 4, 14), (12, 18, 44)),
          "hot": ((40, 8, 6), (120, 40, 14)), "sky": ((30, 70, 140), (120, 180, 230))}
STAR_WEIGHT = {"space": 1.0, "deep": 1.0}
MUSIC = {"mood": "suspense"}

def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "rand": return "sky"
    if k == "real" and t > V.wt("real", 0, "Erdkern") - 0.1: return "hot"
    if k in ("fall", "pendel"): return "deep"
    return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

INK, SKY = (14, 16, 30), (150, 210, 255)
CRUST, MANTLE, OUTER, INNER = (110, 80, 55), (200, 80, 40), (245, 150, 50), (255, 230, 140)
GRASS, SEA = (70, 150, 70), (40, 110, 200)
CX, CY, R = 540, 850, 270

# ---------------------------------------------------------------- Earth cross-section (own drawing, no AI)
def xsec(im, k, t, cx=CX, cy=CY, r=R, tunnel=1.0, glow=0.0):
    d = ImageDraw.Draw(im, "RGBA")
    for j in range(6):   # soft blue atmosphere
        rr = r + 26 - j * 4; d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=A((90, 150, 255), k * 0.05))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A(SEA, k))
    # continents on the rim (just a hint of land at top = Spain, bottom = New Zealand)
    for a0, a1 in ((235, 305), (60, 80), (100, 125), (150, 185), (340, 15)):
        d.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=A(GRASS, k), width=16)
    for rr, col in ((r - 14, CRUST), (r - 40, MANTLE), (r * 0.55, OUTER), (r * 0.19, INNER)):
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=A(col, k))
    # mantle swirls
    for j in range(10):
        a = j * 0.63 + t * 0.08; rr = r * (0.62 + 0.12 * (j % 3) / 2)
        d.arc([cx - rr, cy - rr, cx + rr, cy + rr], math.degrees(a), math.degrees(a) + 30, fill=A((230, 110, 50), k * 0.5), width=6)
    if glow > 0:
        for j in range(8):
            rr = r * 0.19 * (1 + j * 0.25); d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=A((255, 240, 180), k * glow * 0.1))
    if tunnel > 0:
        h = r * tunnel
        d.rectangle([cx - 13, cy - r - 4, cx + 13, cy - r + 2 * h + 4], fill=A((12, 10, 20), k))
        d.line([cx - 14, cy - r, cx - 14, cy - r + 2 * h], fill=A((200, 200, 220), k * 0.7), width=3)
        d.line([cx + 14, cy - r, cx + 14, cy - r + 2 * h], fill=A((200, 200, 220), k * 0.7), width=3)
    return d

def faller(im, y, k, x=CX, s=0.2, rot=180, spd=0.0):
    """little astronaut in the tunnel; speed lines when fast"""
    d = ImageDraw.Draw(im, "RGBA")
    if spd > 0.05:
        for j in range(5):
            dx = (j - 2) * 6; L = 30 + 110 * spd
            d.line([x + dx, y - 40 - L, x + dx, y - 40], fill=A(WHITE, k * 0.6 * spd), width=3)
    astronaut(im, x, y, s, k, rot)

def pin(d, x, y, label, col, k, below=False, fg=INK):
    """labels sit beside the pin (top: left, bottom: right) so they never touch the headline or the captions"""
    if k <= 0.01: return
    d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=A(col, k), outline=A(WHITE, k), width=3)
    tw = d.textlength(label, font=F("black", 44)); off = tw / 2 + 60
    lx = x + off if below else x - off
    d.line([x, y, lx, y], fill=A(col, k * 0.8), width=3)
    pill_k(d, lx, y, label, F("black", 44), A(fg, k), A(col, k))

def pend(t, period=6.0):
    """position along the tunnel -1 (top) .. +1 (bottom) and speed 0..1, simple harmonic motion"""
    ph = 2 * math.pi * t / period
    return -math.cos(ph), abs(math.sin(ph))

def sunscreen(d, x, y, s, k):
    d.rounded_rectangle([x - 40 * s, y - 90 * s, x + 40 * s, y + 90 * s], 22 * s, fill=A((255, 210, 60), k), outline=A(INK, k), width=4)
    d.rectangle([x - 22 * s, y - 120 * s, x + 22 * s, y - 88 * s], fill=A((240, 90, 60), k))
    txt(d, (x, y), "50", font=F("black", int(46 * s)), fill=A(INK, k), anchor="mm")

def sun_icon(d, x, y, r, k, t):
    for j in range(12):
        a = j * math.pi / 6 + t * 0.6
        d.line([x + r * 1.2 * math.cos(a), y + r * 1.2 * math.sin(a), x + r * 1.6 * math.cos(a), y + r * 1.6 * math.sin(a)], fill=A(GOLD, k), width=8)
    d.ellipse([x - r, y - r, x + r, y + r], fill=A(GOLD, k))

# ---------------------------------------------------------------- scenes
def loop_pic(im, t, k=1.0):
    d = xsec(im, k, t)
    p, v = pend(t); faller(im, CY + R * 0.96 * p, k, spd=v)
    d = ImageDraw.Draw(im, "RGBA")
    pin(d, CX, CY - R, "Spanien", CREAM, k * 0.9); pin(d, CX, CY + R, "Neuseeland", GOLD, k * 0.9, below=True)
    return d

def hook(V, im, d, t, sc):
    d = loop_pic(im, t); t1 = V.lt("hook", 1) - 0.1
    if t < t1:
        head(im, d, clamp((t + 0.15) / 0.25), "38 MINUTEN", "bis nach Neuseeland", subk=kw(V, t, "hook", 0, "Neuseeland"), subcol=GOLD)
    else:
        k = eo((t - t1) / 0.3)
        q = kw(V, t, "hook", 1, "eines")
        pill_k(d, 820, 640, "?", F("black", 110), A(INK, q), A(GOLD, q))
        head(im, d, k, "ABER …", "vergiss eines nicht!", subk=q, subcol=GOLD)

def tunnel(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    g = eio((t - sc["start"] - 0.2) / 1.2)
    d = xsec(im, k, t, tunnel=g)
    kl_ = kw(V, t, "tunnel", 0, "luftleer")
    pill_k(d, CX - 190, CY - R + 10, "luftleer", F("black", 40), A(INK, kl_), A(SKY, kl_))
    kd = kw(V, t, "tunnel", 0, "12")
    if kd > 0:   # length arrow
        x = 880; h = R * eio(kd)
        arrow(d, x, CY, x, CY - h, A(GOLD, kd), 10, 30); arrow(d, x, CY, x, CY + h, A(GOLD, kd), 10, 30)
        txt(d, (x + 4, CY), "12'700", font=F("black", 46), fill=A(GOLD, kd), anchor="mm")
        txt(d, (x + 4, CY + 52), "km", font=F("black", 40), fill=A(GOLD, kd), anchor="mm")
    kc = kw(V, t, "tunnel", 0, "Erdkern")
    if kc > 0:
        d.ellipse([CX - R * 0.19 - 8, CY - R * 0.19 - 8, CX + R * 0.19 + 8, CY + R * 0.19 + 8], outline=A(WHITE, kc), width=5)
        pill_k(d, 300, CY, "Erdkern", F("black", 42), A(INK, kc), A(INNER, kc))
        d.line([360, CY, CX - R * 0.19 - 10, CY], fill=A(WHITE, kc), width=4)
    head(im, d, k, "QUER DURCH", "mitten durch den Erdkern" if kc > 0.5 else "durch die ganze Erde", subcol=GOLD)

ZY, ZR = 815, 240
def ziel(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("ziel", 1) - 0.1
    sp = kw(V, t, "ziel", 0, "Spanien"); nz = kw(V, t, "ziel", 0, "Neuseeland")
    d = xsec(im, k, t, cy=ZY, r=ZR)
    d = ImageDraw.Draw(im, "RGBA")
    kch = k * (1 - sp)
    if kch > 0.01:
        pin(d, CX, ZY - ZR, "Schweiz", (230, 40, 40), kch, fg=WHITE)
        kp = kw(V, t, "ziel", 0, "Pazifiks")
        # waves + red cross at the bottom exit
        for j in range(4):
            yy = ZY + ZR + 20 + j * 14; ph = t * 3 + j
            d.line([(x, yy + 6 * math.sin(x / 26 + ph)) for x in range(CX - 120, CX + 121, 10)], fill=A(SKY, kp * kch), width=5)
        pill_k(d, CX - 250, ZY + ZR - 110, "Pazifik!", F("black", 40), A(WHITE, kp * kch), A(SEA, kp * kch))
        d.line([CX - 40, ZY + ZR - 110, CX + 40, ZY + ZR - 30], fill=A(RED, kp * kch), width=12); d.line([CX + 40, ZY + ZR - 110, CX - 40, ZY + ZR - 30], fill=A(RED, kp * kch), width=12)
    if sp > 0.01:
        pin(d, CX, ZY - ZR, "Spanien", CREAM, sp)
        pin(d, CX, ZY + ZR, "Neuseeland", GOLD, nz, below=True)
    if t < t1:
        head(im, d, k, "GENAU GEGENÜBER" if sp > 0.5 else "NICHT AB DER SCHWEIZ", "Spanien → Neuseeland" if sp > 0.5 else "sonst landest du im Meer", subk=nz if sp > 0.5 else None, subcol=GOLD)
    else:
        kk = eo((t - t1) / 0.3)
        sun_icon(d, 200, 640, 50, kk, t)
        head(im, d, 1.0, "AB NACH NEUSEELAND!", None)

def fall(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("fall", 1) - 0.1; t2 = V.lt("fall", 2) - 0.1
    if t < t1:
        tc = V.wt("fall", 0, "Erdmittelpunkt")
        q = eio((t - sc["start"]) / max(0.5, tc - sc["start"]))   # fall from top to centre
        d = xsec(im, k, t)
        y = CY - R * 0.96 * math.cos(q * math.pi / 2)
        faller(im, y, k, spd=math.sin(q * math.pi / 2))
        d = ImageDraw.Draw(im, "RGBA")
        kv = kw(V, t, "fall", 0, "28")
        v = int(28000 * eio((t - V.wt("fall", 0, "28")) / 0.8)) if kv > 0 else 0
        pill_k(d, CX, 1120, f"{de_num(v)} km/h", F("black", 56), A(INK, kv), A(GOLD, kv))
        head(im, d, k, "IMMER SCHNELLER", "über 28'000 km/h im Erdkern", subk=kv, subcol=GOLD)
    elif t < t2:
        kk = eo((t - t1) / 0.3); kp = kw(V, t, "fall", 1, "Passagierflugzeug")
        # bars: plane 900 km/h vs you 28'000 km/h (31x)
        x0, w = 140, 800
        plane(d, x0 + 70, 700, 0.8, kk)
        d.rounded_rectangle([x0, 770, x0 + max(14, w * 900 / 28400), 820], 10, fill=A(SKY, kk))
        txt(d, (x0 + 60, 860), "Flugzeug 900 km/h", font=F("black", 40), fill=A(SKY, kk), anchor="lm")
        astronaut(im, x0 + 60, 960, 0.28, kk, 90); d = ImageDraw.Draw(im, "RGBA")
        g = eio((t - V.wt("fall", 1, "dreissigmal")) / 0.9)
        d.rounded_rectangle([x0 + 120, 935, x0 + 120 + (w - 120) * g, 985], 10, fill=A(GOLD, kk))
        txt(d, (x0 + 120, 1030), "du: 28'000 km/h", font=F("black", 40), fill=A(GOLD, kk * g), anchor="lm")
        head(im, d, kk, "31× SCHNELLER", "als ein Passagierflugzeug", subk=kp, subcol=GOLD)
    else:
        d = xsec(im, 1.0, t); faller(im, CY + 20 * math.sin(t * 20), 1.0, spd=1.0, rot=180 + 25 * math.sin(t * 9))
        head(im, ImageDraw.Draw(im, "RGBA"), 1.0, "MIR WIRD SCHLECHT!", None)

def brems(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("brems", 1) - 0.1
    if t < t1:
        d = xsec(im, k, t)
        q = eio((t - sc["start"]) / max(0.5, t1 - sc["start"]))
        y = CY + R * 0.9 * math.sin(q * math.pi / 2)
        faller(im, y, k, spd=math.cos(q * math.pi / 2))
        d = ImageDraw.Draw(im, "RGBA")
        kz = kw(V, t, "brems", 0, "zieht")
        for j in range(3):   # pull back towards the centre
            yy = y + 40 + j * 0; arrow(d, CX + 70 + j * 40, y + 30, CX + 70 + j * 40, y - 50, A(RED, kz * (1 - 0.25 * j)), 8, 22)
        kn = kw(V, t, "brems", 0, "null")
        v = int(28000 * (1 - q))
        pill_k(d, CX, 1120 if y < 1000 else 640, f"{de_num(v)} km/h", F("black", 56), A(INK, k), A(GOLD if kn < 0.5 else GREEN_OK, k))
        head(im, d, k, "BREMSEN", "bis auf null", subk=kn, subcol=GOLD)
    else:
        kk = eo((t - t1) / 0.3)
        clock_analog(d, 290, 840, 170, 38 / 60, GOLD, kk, "38 Min.")
        kp = kw(V, t, "brems", 1, "Pizzalieferung")
        if kp > 0:
            d.rounded_rectangle([560, 700, 880, 1010], 16, fill=A((215, 170, 110), kp), outline=A(INK, kp), width=5)
            pizza(d, 720, 850, 120, kp)
            txt(d, (720, 1060), "Pizza-Lieferung", font=F("black", 40), fill=A(CREAM, kp), anchor="mm")
        head(im, d, kk, "38 MINUTEN", "so lange wie eine Pizzalieferung", subk=kp, subcol=GOLD)

GREEN_OK = (120, 220, 120)

def rand(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    gy = 960
    # ground of New Zealand with the tunnel mouth
    d.rectangle([0, gy, W, 1180], fill=A(GRASS, k)); d.rectangle([0, gy + 40, W, 1180], fill=A((95, 70, 45), k))
    d.rectangle([CX - 70, gy - 2, CX + 70, 1180], fill=A((12, 10, 20), k))
    for x in (CX - 74, CX + 74): d.line([x, gy, x, 1180], fill=A((200, 200, 220), k), width=6)
    # hills
    d.polygon([(0, gy), (0, gy - 120)] + [(x, gy - 120 - 60 * math.sin(x / 160)) for x in range(0, 1081, 40)] + [(1080, gy)], fill=A((60, 130, 70), k * 0.6))
    d.rectangle([0, gy, W, gy + 6], fill=A((40, 100, 50), k))
    rise = eo((t - sc["start"] - 0.1) / 1.0)
    hold = kw(V, t, "rand", 0, "Halt")
    y = 1150 - 230 * rise + 6 * math.sin(t * 2.5) * (1 - hold)
    astronaut(im, CX, y, 0.55, k, 0); d = ImageDraw.Draw(im, "RGBA")
    if hold > 0:   # arms grab the edge
        for sx in (-1, 1):
            d.line([CX + sx * 46, y - 20, CX + sx * 95, gy - 6], fill=A((228, 228, 234), hold), width=24)
            d.ellipse([CX + sx * 95 - 16, gy - 22, CX + sx * 95 + 16, gy + 10], fill=A((228, 228, 234), hold))
    k0 = kw(V, t, "rand", 0, "still")
    pill_k(d, 800, 620, "0 km/h", F("black", 56), A(INK, k0), A(GREEN_OK, k0))
    pill_k(d, 260, 620, "Neuseeland", F("black", 42), A(INK, k), A(GOLD, k))
    head(im, d, k, "HALT DICH FEST!" if hold > 0.5 else "KURZ STILLSTAND", "sonst geht's zurück" if hold > 0.5 else "am Rand: 0 km/h", subcol=GOLD)

def pendel(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("pendel", 1) - 0.1
    d = xsec(im, k, t)
    tt = t - sc["start"]
    p, v = pend(tt + 1.5, 2.4)   # starts at the bottom, swings fast
    for j in range(8):   # trail
        pj, _ = pend(tt + 1.5 - j * 0.05, 2.4)
        d.ellipse([CX - 7, CY + R * 0.96 * pj - 7, CX + 7, CY + R * 0.96 * pj + 7], fill=A(GOLD, k * (1 - j / 8) * 0.6))
    faller(im, CY + R * 0.96 * p, k, spd=v); d = ImageDraw.Draw(im, "RGBA")
    arrow(d, 860, CY + 60, 860, CY - 160, A(WHITE, k), 10, 30); arrow(d, 920, CY - 60, 920, CY + 160, A(WHITE, k), 10, 30)
    kf = kw(V, t, "pendel", 0, "immer")
    pill_k(d, 890, CY + 230, "∞", F("black", 80), A(INK, kf), A(GOLD, kf))
    if t < t1: head(im, d, k, "WIE EIN PENDEL", "hin und her, für immer", subk=kf, subcol=GOLD)
    else: head(im, d, 1.0, "AUSSTEIGEN!", None)

def real(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); tk = V.wt("real", 0, "Erdkern") - 0.1
    if t < tk:
        # depth column: surface -> centre 6371 km, deepest hole 12 km = 1 px of 540
        x0, y0, h = 300, 600, 380
        d.rectangle([x0 - 60, y0, x0 + 60, y0 + h * 0.35], fill=A(CRUST, k)); d.rectangle([x0 - 60, y0 + h * 0.35, x0 + 60, y0 + h * 0.75], fill=A(OUTER, k))
        d.rectangle([x0 - 60, y0 + h * 0.75, x0 + 60, y0 + h], fill=A(INNER, k))
        d.rectangle([x0 - 60, y0 - 8, x0 + 60, y0], fill=A(GRASS, k))
        txt(d, (x0, y0 + h + 36), "6371 km bis zur Mitte", font=F("black", 38), fill=A(CREAM, k), anchor="mm")
        kh = kw(V, t, "real", 0, "tiefste")
        if kh > 0:   # tiny drill hole + magnifier
            d.line([x0, y0, x0, y0 + 2], fill=A(RED, kh), width=6)
            d.line([x0 + 20, y0 + 6, 640, 760], fill=A(WHITE, kh * 0.7), width=3)
            d.ellipse([640, 640, 900, 900], fill=A((25, 20, 30), kh), outline=A(WHITE, kh), width=8)
            d.rectangle([650, 700, 890, 890], fill=A(CRUST, kh)); d.rectangle([650, 690, 890, 702], fill=A(GRASS, kh))
            dd = eio((t - V.wt("real", 0, "12")) / 0.7)
            d.rectangle([764, 700, 776, 700 + 150 * dd], fill=A((12, 10, 20), kh))
            d.line([900, 850, 960, 930], fill=A(WHITE, kh), width=14)
            pill_k(d, 770, 1000, "12 km", F("black", 56), A(INK, kh), A(GOLD, kh))
        head(im, d, k, "NICHT BOHRBAR", "tiefstes Loch: nur 12 km", subk=kh, subcol=GOLD)
    else:
        kk = eo((t - tk) / 0.3)
        d = xsec(im, kk, t, cx=430, cy=800, r=230, tunnel=0.0, glow=1.0)
        d = ImageDraw.Draw(im, "RGBA")
        g = eio((t - V.wt("real", 0, "5000")) / 0.8)
        thermometer(d, 800, 600, 940, 0.9 - 0.85 * g, RED, kk)
        pill_k(d, 430, 800, "über 5000 °C", F("black", 48), A(INK, g), A(INNER, g))
        head(im, d, kk, "ÜBER 5000 GRAD", "im Erdkern", subk=g, subcol=GOLD)

def end(V, im, d, t, sc):
    d = loop_pic(im, t)   # same picture as the hook (seamless loop)
    end_cta(V, im, d, t, "SPRINGEN?", "Würdest du springen?", "JA oder NEIN? Kommentiere!")

DRAW = dict(hook=hook, tunnel=tunnel, ziel=ziel, fall=fall, brems=brems, rand=rand, pendel=pendel, real=real, end=end)

def sfx(V, fx):
    story_sfx(V, fx); W_ = V.wt
    fx.lib("space_ambience_loop", 0.0, 0.05); fx.whoosh(0.1, 1.0, 0.12)
    fx.lib("sting", W_("hook", 1, "eines"), 0.08)
    fx.lib("riser", V.lt("tunnel"), 0.06); fx.impact(W_("tunnel", 0, "Erdkern"), 0.22)
    fx.lib("wrong", W_("ziel", 0, "Pazifiks"), 0.07); fx.lib("correct", W_("ziel", 0, "Neuseeland"), 0.08)
    fx.lib("oxi_jump", V.lt("ziel", 1), 0.12)
    fx.whoosh(V.lt("fall"), 1.4, 0.14); fx.impact(W_("fall", 0, "28"), 0.25)
    fx.lib("oxi_blip", V.lt("fall", 2), 0.12)
    fx.whoosh(V.lt("brems"), 1.0, 0.1); fx.chime(W_("brems", 1, "38"))
    fx.lib("drumroll", V.lt("rand"), 0.05); fx.impact(W_("rand", 0, "Halt"), 0.22)
    fx.whoosh(V.lt("pendel"), 0.8, 0.1); fx.whoosh(V.lt("pendel") + 1.2, 0.8, 0.08)
    fx.lib("crack", V.lt("real"), 0.07); fx.lib("explosion", W_("real", 0, "Erdkern"), 0.05)

# Oxi: (x, y, size, flip); glides between spots, always beside the graphics (x >= 930 or <= 140)
def spot(V, t):
    k = V.at(t)["key"]
    if k in ("hook", "end"): return (960, 1020 + 15 * math.sin(t * 1.3), 0.36, True)
    if k == "tunnel": return (120, 1010, 0.34, False)
    if k == "ziel":
        if t < V.lt("ziel", 1) - 0.1: return (960, 1010, 0.34, True)
        return (900, 820, 0.6, True)
    if k == "fall":
        if t < V.lt("fall", 1) - 0.1: return (960, 1000, 0.34, True)
        if t < V.lt("fall", 2) - 0.1: return (980, 640, 0.3, True)
        return (900, 800, 0.55, True)
    if k == "brems":
        if t < V.lt("brems", 1) - 0.1: return (960, 700, 0.34, True)
        return (990, 1000, 0.28, True)
    if k == "rand": return (960, 900, 0.34, True)
    if k == "pendel":
        if t < V.lt("pendel", 1) - 0.1: return (130, 1000, 0.34, False)
        return (180, 760, 0.55, False)
    if k == "real":
        if t < V.wt("real", 0, "Erdkern") - 0.1: return (120, 760, 0.28, False)
        return (990, 960, 0.28, True)
    return (960, 1020, 0.36, True)

def post(V, im, t, i):
    x = y = s = 0.0; n = 8
    for j in range(n):
        a, b, c, _ = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n
    fl = spot(V, t)[3]
    pose, face = _auto(V, t); mode = im.mode
    if V.at(t)["key"] == "ziel" and t > V.lt("ziel", 1) - 0.1:
        if im.mode != "RGBA": im = im.convert("RGBA")
        sunscreen(ImageDraw.Draw(im, "RGBA"), x - 150 * s / 0.6, y + 40, 0.9, 1.0)
    im = draw_on(im, x, y, s, pose, face, t, fl)
    return im if im.mode == mode else im.convert(mode)
