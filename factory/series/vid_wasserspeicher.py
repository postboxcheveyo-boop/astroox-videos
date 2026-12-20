"""Der grösste Wasserspeicher im Universum (Fabrik-Short 12, Helmut + Oxi): Quasar APM 08279+5255, Wasserdampf für 140 Billionen Ozeane"""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((4, 8, 24), (18, 30, 70)), "deep": ((2, 4, 14), (12, 18, 44)),
          "ice": ((6, 20, 48), (40, 90, 140)), "blue": ((4, 14, 40), (20, 60, 120))}
STAR_WEIGHT = {"space": 1.0, "deep": 1.0, "ice": 0.6, "blue": 0.8}
MUSIC = {"mood": "epic"}

def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "schluck": return "ice"
    if k == "tropfen": return "blue"
    if k in ("ort", "quasar"): return "deep"
    return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

INK, SKY, WATER, VAPOR = (14, 16, 30), (150, 210, 255), (60, 150, 240), (110, 185, 255)
Q = 2
_c = {}

def put(im, spr, x, y, s=1.0, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    spr = spr.resize((max(2, int(spr.width * s / Q)), max(2, int(spr.height * s / Q))), Image.LANCZOS)
    paste_c(im, spr, x, y, a)

# ---------------------------------------------------------------- sprites (own drawings, no AI)
def cloud():
    """blue water-vapour cloud, soft and lumpy, 800 x 600 (at s=1)"""
    if "cloud" in _c: return _c["cloud"]
    Sx, Sy = 800 * Q, 600 * Q
    y, x = np.mgrid[0:Sy, 0:Sx].astype(np.float32)
    u, v = (x - Sx / 2) / (Sx / 2), (y - Sy / 2) / (Sy / 2)
    rng = np.random.RandomState(8); noise = np.zeros((Sy, Sx), np.float32)
    for f, a in ((5, 0.5), (12, 0.3), (28, 0.2)):
        g = rng.rand(f + 1, f + 1).astype(np.float32)
        noise += a * np.array(Image.fromarray((g * 255).astype(np.uint8)).resize((Sx, Sy), Image.BICUBIC), np.float32) / 255
    r = np.sqrt(u * u + v * v)
    dens = np.clip(1.15 - r * (0.75 + 0.6 * noise), 0, 1) ** 1.4
    core = np.exp(-(r / 0.18) ** 2)
    col = np.zeros((Sy, Sx, 4), np.float32)
    for i, (c0, c1) in enumerate(zip(VAPOR, (235, 248, 255))):
        col[..., i] = c0 + (c1 - c0) * np.clip(core + 0.25 * noise * dens, 0, 1)
    edge = np.clip((1 - np.maximum(np.abs(u), np.abs(v))) / 0.18, 0, 1) ** 2   # fade to 0 at the sprite border
    col[..., 3] = np.clip(dens * 200 + core * 55, 0, 235) * edge
    _c["cloud"] = Image.fromarray(col.astype(np.uint8), "RGBA"); return _c["cloud"]

def quasar(im, x, y, k, t, s=1.0, bright=0.0):
    """black hole with hot disk + bright glow (brighter = feeding)"""
    if k <= 0.01: return
    d = ImageDraw.Draw(im, "RGBA")
    soft_glow(d, x, y, 60 * s * (1 + 0.35 * bright), (200, 230, 255), alpha=k * min(1.0, 0.6 + 0.4 * bright))
    paste_c(im, blackhole(int(70 * s), t, k), x, y, 1.0)

def loop_pic(im, t, k=1.0):
    """hook and end: the cloud around the quasar, Earth small in front (seamless loop)"""
    put(im, cloud(), 600, 820, 1.0 + 0.02 * math.sin(t * 0.8), k)
    quasar(im, 600, 820, k, t, 0.9)
    paste_c(im, earthp(70, t * 0.25), 210, 1040, k)
    d = ImageDraw.Draw(im, "RGBA")
    txt(d, (210, 1140), "alle Ozeane", font=F("black", 36), fill=A(SKY, k), anchor="mm")
    return d

def drop(d, cx, cy, r, col, k, outline=None):
    """water drop: round bottom, pointed top"""
    pts = [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.linspace(-0.25 * math.pi, 1.25 * math.pi, 30)]
    pts = [(cx, cy - r * 2.1)] + pts
    d.polygon(pts, fill=A(col, k), outline=A(outline, k) if outline else None)
    d.ellipse([cx - r * 0.45, cy - r * 0.2, cx - r * 0.15, cy + r * 0.25], fill=A(WHITE, k * 0.5))

def glass(d, cx, cy, s, k, fill=0.7, cross=0.0):
    w0, w1, h = 110 * s, 80 * s, 240 * s
    top, bot = cy - h / 2, cy + h / 2
    lvl = bot - (h - 16 * s) * fill
    wl = w1 + (w0 - w1) * (bot - lvl) / h
    if fill > 0: d.polygon([(cx - wl, lvl), (cx + wl, lvl), (cx + w1, bot), (cx - w1, bot)], fill=A(WATER, k * 0.85))
    d.line([(cx - w0, top), (cx - w1, bot), (cx + w1, bot), (cx + w0, top)], fill=A(WHITE, k), width=int(8 * s) + 1)
    if cross > 0:
        r = 150 * s
        d.line([cx - r, cy - r, cx + r, cy + r], fill=A(RED, cross), width=int(22 * s))
        d.line([cx + r, cy - r, cx - r, cy + r], fill=A(RED, cross), width=int(22 * s))

def sun_dot(d, x, y, r, k):
    d.ellipse([x - r * 1.8, y - r * 1.8, x + r * 1.8, y + r * 1.8], fill=A((255, 200, 80), k * 0.25))
    d.ellipse([x - r, y - r, x + r, y + r], fill=A(GOLD, k))

# ---------------------------------------------------------------- scenes
def hook(V, im, d, t, sc):
    t1 = V.lt("hook", 1) - 0.1
    if t < t1:
        d = loop_pic(im, t)
        k = clamp((t + 0.15) / 0.25); kb = kw(V, t, "hook", 0, "Billionen")
        pill_k(d, 600, 1090, "× 140 Billionen", F("black", 56), A(INK, kb), A(GOLD, kb))
        head(im, d, k, "140 BILLIONEN ×", "so viel Wasser wie alle Ozeane", subk=kw(V, t, "hook", 0, "Ozeane"), subcol=SKY)
    else:
        k = eo((t - t1) / 0.3)
        put(im, cloud(), 600, 820, 1.0, 1 - 0.6 * k); quasar(im, 600, 820, 1 - 0.6 * k, t, 0.9)
        d = ImageDraw.Draw(im, "RGBA")
        glass(d, 540, 830, 1.0, k, 0.75, cross=kw(V, t, "hook", 1, "Schluck"))
        head(im, d, k, "ABER …", "kein einziger Schluck!", subk=kw(V, t, "hook", 1, "Schluck"), subcol=GOLD)

def ort(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("ort", 1) - 0.1
    if t < t1:
        quasar(im, 540, 840, k, t, 1.3)
        d = ImageDraw.Draw(im, "RGBA")
        ks = kw(V, t, "ort", 0, "Sonne")
        sun_dot(d, 900, 640, 14, ks)
        txt(d, (900, 690), "Sonne", font=F("black", 36), fill=A(GOLD, ks), anchor="mm")
        k20 = kw(V, t, "ort", 0, "20")
        pill_k(d, 540, 1100, "20 Milliarden Sonnen", F("black", 52), A(INK, k20), A(GOLD, k20))
        head(im, d, k, "SCHWARZES LOCH", "mitten in der Wolke", subcol=SKY)
    else:
        kk = eo((t - t1) / 0.3)
        quasar(im, 540, 900, kk * 0.35, t, 1.0)
        d = ImageDraw.Draw(im, "RGBA")
        name = "APM 08279+5255"
        tt = t - V.lt("ort", 1) - 1.9
        n = int(clamp(tt / 2.4) * len(name)) if tt > 0 else 0
        d.rounded_rectangle([110, 760, 970, 880], 24, fill=A((245, 248, 255), kk), outline=A(SKY, kk), width=6)
        shown = name[:n] + ("|" if (t * 2) % 1 < 0.5 else " ")
        txt(d, (150, 820), shown, font=F("black", 64), fill=A(INK, kk), anchor="lm")
        txt(d, (130, 720), "Passwort:", font=F("black", 40), fill=A(SKY, kk), anchor="lm")
        # lock icon
        d.rounded_rectangle([860, 640, 960, 720], 12, fill=A(GOLD, kk)); d.arc([870, 590, 950, 670], 180, 360, fill=A(GOLD, kk), width=12)
        ok = clamp((tt - 2.5) / 0.3)
        pill_k(d, 540, 960, "Quasar", F("black", 50), A(INK, ok), A(SKY, ok))
        head(im, d, kk, "SEIN NAME", "klingt wie ein Passwort", subcol=GOLD)

def quasar_sc(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("quasar", 1) - 0.1
    kt = kw(V, t, "quasar", 0, "tausend")
    br = 0.4 + 1.2 * kt
    d = ImageDraw.Draw(im, "RGBA")
    # gas spiralling in
    for j in range(70):
        ph = (j * 0.618 + (t - sc["start"]) * 0.35) % 1.0
        rr = 330 * (1 - ph) + 70; a = j * 2.4 + ph * 9
        x, y = 540 + rr * math.cos(a), 840 + rr * math.sin(a) * 0.45
        c = lerpc((255, 150, 60), (255, 240, 200), ph)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=A(c, k * 0.8 * min(1, ph * 4)))
    quasar(im, 540, 840, k, t, 1.1, bright=br)
    d = ImageDraw.Draw(im, "RGBA")
    if kt > 0:   # grid of suns (each dot stands for many)
        for i in range(12):
            for j in range(4):
                x = 140 + i * 73; y = 1035 + j * 30
                if (i * 4 + j) / 48 < kt * 1.3: sun_dot(d, x, y, 7, kt)
    if t < t1:
        head(im, d, k, "1000 BILLIONEN SONNEN", "so viel Energie strahlt es ab", subk=kt, subcol=GOLD)
    else:
        kk = eo((t - t1) / 0.3)
        glasses(d, 540, 640, 1.3, kk)
        head(im, d, 1.0, "SONNENBRILLE!", None)

def wolke(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    g = eio((t - sc["start"]) / 1.6)
    put(im, cloud(), 540, 830, 0.35 + 0.85 * g, k)
    quasar(im, 540, 830, k, t, 0.6)
    d = ImageDraw.Draw(im, "RGBA")
    kl_ = kw(V, t, "wolke", 0, "Lichtjahre")
    w = 440 * eio(kl_)
    if kl_ > 0:
        arrow(d, 540, 1110, 540 - w, 1110, A(GOLD, kl_), 8, 26); arrow(d, 540, 1110, 540 + w, 1110, A(GOLD, kl_), 8, 26)
        pill_k(d, 540, 1110, "Hunderte Lichtjahre", F("black", 44), A(INK, kl_), A(GOLD, kl_))
    head(im, d, k, "WASSERDAMPF", "über Hunderte Lichtjahre", subk=kl_, subcol=SKY)

def tropfen(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("tropfen", 1) - 0.1
    if t < t1:
        q = eio((t - V.wt("tropfen", 0, "Tropfen") + 0.6) / 1.0)
        if q < 1: paste_c(im, earthp(int(150 * (1 - 0.7 * q)), t * 0.25), 540, 830, k * (1 - q))
        d = ImageDraw.Draw(im, "RGBA")
        if q > 0: drop(d, 540, 880, 30 + 40 * q, WATER, q, outline=WHITE)
        head(im, d, k, "ALLE OZEANE", "= 1 einziger Tropfen", subk=q, subcol=SKY)
    else:
        kk = eo((t - t1) / 0.3)
        drop(d, 170, 700, 30, WATER, kk, outline=WHITE)
        txt(d, (170, 770), "1 Tropfen =", font=F("black", 34), fill=A(SKY, kk), anchor="mm")
        # 2800 pools: 56 x 50 grid filling up
        k28 = kw(V, t, "tropfen", 1, "2800")
        g = eio((t - V.wt("tropfen", 1, "Wolke")) / 2.2)
        n = int(2800 * g)
        x0, y0, cw, ch = 300, 640, 12, 8.4
        for idx in range(2800):
            i, j = idx % 56, idx // 56
            if idx >= n: break
            x, y = x0 + i * cw, y0 + j * ch
            d.rectangle([x, y, x + cw - 3, y + ch - 2], fill=A(WATER if (i + j) % 7 else SKY, kk))
        d.rectangle([x0 - 6, y0 - 6, x0 + 56 * cw + 3, y0 + 50 * ch + 4], outline=A(WHITE, kk * 0.6), width=3)
        pill_k(d, 630, 1110, f"{de_num(n)} Schwimmbecken", F("black", 50), A(INK, kk), A(GOLD, kk))
        head(im, d, kk, "2800 BECKEN", "Olympia-Schwimmbecken voll", subk=k28, subcol=GOLD)

def milch(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    galaxy(d, 300, 700, 170, t, k, n=900)
    d = ImageDraw.Draw(im, "RGBA")
    txt(d, (300, 820), "Milchstrasse", font=F("black", 38), fill=A(CREAM, k), anchor="mm")
    put(im, cloud(), 800, 720, 0.38, k); d = ImageDraw.Draw(im, "RGBA")
    txt(d, (800, 840), "Quasar-Wolke", font=F("black", 38), fill=A(SKY, k), anchor="mm")
    k4 = kw(V, t, "milch", 0, "4000")
    g = eio((t - V.wt("milch", 0, "4000")) / 1.2)
    # bars of water vapour: Milky Way = 1, cloud = 4000 (Milky Way bar is a sliver)
    d.rectangle([120, 920, 126, 980], fill=A(CREAM, k))
    txt(d, (140, 950), "1", font=F("black", 40), fill=A(CREAM, k), anchor="lm")
    d.rounded_rectangle([120, 1010, 120 + max(10, 840 * g), 1070], 12, fill=A(VAPOR, k4))
    txt(d, (130, 1110), "4000 ×", font=F("black", 44), fill=A(SKY, k4), anchor="lm")
    head(im, d, k, "4000 × MEHR", "Wasserdampf als die Milchstrasse", subk=k4, subcol=SKY)

def schluck(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("schluck", 1) - 0.1; t2 = V.lt("schluck", 2) - 0.1
    if t < t1:
        g = eio((t - V.wt("schluck", 0, "53")) / 0.8)
        thermometer(d, 330, 620, 960, 0.85 - 0.6 * g, (90, 170, 255), k)
        for j in range(7):   # ice crystals
            x, y = 640 + (j % 3) * 120, 680 + (j // 3) * 150; s = 34 + 8 * (j % 2)
            for a in range(3):
                an = a * math.pi / 3 + t * 0.3
                d.line([x - s * math.cos(an), y - s * math.sin(an), x + s * math.cos(an), y + s * math.sin(an)], fill=A(WHITE, k * (0.4 + 0.6 * g)), width=5)
        pill_k(d, 330, 1130, "−53 °C", F("black", 56), A(INK, g), A(SKY, g))
        head(im, d, k, "MINUS 53 GRAD", "eiskalter Dampf", subk=g, subcol=SKY)
    elif t < t2:
        kk = eo((t - t1) / 0.3)
        rng = np.random.RandomState(4)
        for bx, lab, n, col in ((300, "Luft auf der Erde", 260, CREAM), (780, "Wolke", 1, SKY)):
            d.rounded_rectangle([bx - 200, 640, bx + 200, 1040], 20, outline=A(col, kk), width=6)
            txt(d, (bx, 1085), lab, font=F("black", 38), fill=A(col, kk), anchor="mm")
            for i in range(n):
                x = bx + (rng.rand() - 0.5) * 360 if n > 1 else bx + 40 * math.sin(t)
                y = 840 + (rng.rand() - 0.5) * 360 if n > 1 else 840 + 30 * math.cos(t * 1.3)
                x += 4 * math.sin(t * 3 + i); y += 4 * math.cos(t * 2.6 + i)
                d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=A(col, kk))
        k3 = kw(V, t, "schluck", 1, "300")
        head(im, d, kk, "300 BILLIONEN ×", "dünner als unsere Luft", subk=k3, subcol=GOLD)
    else:
        kk = eo((t - t2) / 0.3)
        glass(d, 540, 840, 1.0, kk, 0.0)
        head(im, d, 1.0, "DURST!", None)

def zeit(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("zeit", 1) - 0.1; t2 = V.lt("zeit", 2) - 0.1; t3 = V.lt("zeit", 3) - 0.1
    if t < t1:
        put(im, cloud(), 200, 680, 0.3, k); quasar(im, 200, 680, k, t, 0.3)
        paste_c(im, earthp(60, t * 0.25), 900, 1060, k)
        d = ImageDraw.Draw(im, "RGBA")
        q = eio((t - sc["start"] - 0.3) / max(0.8, t1 - sc["start"] - 0.5))
        x0, y0, x1, y1 = 240, 710, 860, 1030
        xe, ye = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q
        d.line([x0, y0, xe, ye], fill=A((255, 245, 200), k * 0.8), width=6)
        soft_glow(d, xe, ye, 10, (255, 245, 200), alpha=k)
        yrs = 12 * q
        pill_k(d, 560, 820, f"{yrs:.0f} Mrd. Jahre", F("black", 50), A(INK, k), A(GOLD, k))
        head(im, d, k, "12 MILLIARDEN JAHRE", "war ihr Licht unterwegs", subcol=GOLD)
    elif t < t3:
        kk = eo((t - t1) / 0.3)
        x0, x1, y = 120, 960, 900
        d.rounded_rectangle([x0, y - 14, x1, y + 14], 14, fill=A((60, 70, 110), kk))
        soft_glow(d, x0, y, 18, (255, 240, 200), alpha=kk)
        txt(d, (x0, y + 60), "Urknall", font=F("black", 38), fill=A(CREAM, kk), anchor="lm")
        txt(d, (x1, y + 60), "heute", font=F("black", 38), fill=A(CREAM, kk), anchor="rm")
        txt(d, (x1, y + 105), "13,8 Mrd.", font=F("black", 34), fill=A(SKY, kk), anchor="rm")
        km = kw(V, t, "zeit", 1, "Universum")
        xm = x0 + (x1 - x0) * 1.6 / 13.8
        d.rounded_rectangle([x0, y - 14, x0 + (xm - x0) * eio(km), y + 14], 14, fill=A(GOLD, km))
        d.line([xm, y - 90, xm, y - 20], fill=A(GOLD, km), width=6)
        pill_k(d, xm + 90, y - 130, "1,6 Mrd.", F("black", 48), A(INK, km), A(GOLD, km))
        if t < t2:
            head(im, d, kk, "1,6 MRD. JAHRE", "so jung war das Universum", subk=km, subcol=GOLD)
        else:
            ku = eo((t - t2) / 0.3)
            drop(d, xm, y - 230, 34, WATER, ku, outline=WHITE)
            head(im, d, 1.0, "SCHON DAMALS", "Wasser kurz nach dem Urknall", subk=kw(V, t, "zeit", 2, "Urknall"), subcol=SKY)
    else:
        kk = eo((t - t3) / 0.3)
        glass(d, 400, 860, 0.8, kk, 0.7)
        # expiry stamp
        st = clamp((t - t3 - 0.6) / 0.25); sz = 1 + 0.6 * (1 - st)
        if st > 0:
            w_, h_ = 200 * sz, 80 * sz
            d.rounded_rectangle([760 - w_, 860 - h_, 760 + w_, 860 + h_], 18, outline=A(RED, st), width=10)
            txt(d, (760, 842), "ABGELAUFEN", font=F("black", int(46 * sz)), fill=A(RED, st), anchor="mm")
            txt(d, (760, 896), "vor 12 Mrd. Jahren", font=F("black", int(28 * sz)), fill=A(RED, st), anchor="mm")
        head(im, d, 1.0, "URALT!", None)

def end(V, im, d, t, sc):
    d = loop_pic(im, t)   # same picture as the hook (seamless loop)
    end_cta(V, im, d, t, "TRINKEN?", "Würdest du es trinken?", "JA oder NEIN? Kommentiere!")

DRAW = dict(hook=hook, ort=ort, quasar=quasar_sc, wolke=wolke, tropfen=tropfen, milch=milch, schluck=schluck, zeit=zeit, end=end)

def sfx(V, fx):
    story_sfx(V, fx); W_ = V.wt
    fx.lib("space_ambience_loop", 0.0, 0.05); fx.whoosh(0.1, 1.0, 0.12)
    fx.impact(W_("hook", 0, "140"), 0.2)
    fx.lib("wrong", W_("hook", 1, "Schluck"), 0.07)
    fx.lib("riser", V.lt("ort"), 0.05); fx.impact(W_("ort", 0, "20"), 0.2)
    fx.lib("tick_loop", W_("ort", 1, "Passwort") + 0.2, 0.04)
    fx.lib("explosion", W_("quasar", 0, "tausend"), 0.05)
    fx.lib("oxi_blip", V.lt("quasar", 1), 0.12)
    fx.whoosh(V.lt("wolke"), 1.2, 0.1)
    fx.pop(W_("tropfen", 0, "Tropfen"), 0.14); fx.lib("sparkle", W_("tropfen", 1, "Wolke"), 0.06)
    fx.chime(W_("milch", 0, "4000"))
    fx.lib("crack", W_("schluck", 0, "53"), 0.06)
    fx.lib("oxi_jump", V.lt("schluck", 2), 0.12)
    fx.whoosh(V.lt("zeit"), 1.4, 0.1); fx.ding(W_("zeit", 1, "Universum"))
    fx.lib("sting", V.lt("zeit", 3) + 0.6, 0.07)

# Oxi: (x, y, size, flip); glides between spots, always beside the graphics (x >= 930 or <= 140)
def spot(V, t):
    k = V.at(t)["key"]
    if k in ("hook", "end"): return (960, 640 + 15 * math.sin(t * 1.3), 0.34, True)
    if k == "ort": return (960, 1010, 0.32, True)
    if k == "quasar":
        if t < V.lt("quasar", 1) - 0.1: return (960, 1000, 0.3, True)
        return (900, 860, 0.55, True)
    if k == "wolke": return (120, 1000, 0.32, False)
    if k == "tropfen":
        if t < V.lt("tropfen", 1) - 0.1: return (960, 1000, 0.34, True)
        return (130, 940, 0.3, False)
    if k == "milch": return (980, 980, 0.3, True)
    if k == "schluck":
        if t < V.lt("schluck", 2) - 0.1: return (980, 1060, 0.28, True)
        return (840, 860, 0.55, True)
    if k == "zeit":
        if t < V.lt("zeit", 1) - 0.1: return (980, 760, 0.3, True)
        if t < V.lt("zeit", 3) - 0.1: return (980, 1060, 0.3, True)
        return (180, 760, 0.5, False)
    return (960, 1000, 0.34, True)

def post(V, im, t, i):
    x = y = s = 0.0; n = 8
    for j in range(n):
        a, b, c, _ = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n
    fl = spot(V, t)[3]
    pose, face = _auto(V, t); mode = im.mode
    im = draw_on(im, x, y, s, pose, face, t, fl)
    return im if im.mode == mode else im.convert(mode)
