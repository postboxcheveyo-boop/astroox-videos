"""Shared helpers for the story shorts of the 14-day plan."""
from kit5 import *
from vid_jupiter import jup
from vid_mars import mars

TEX_VENUS = band_tex([[200, 160, 90], [220, 185, 115], [235, 205, 140], [245, 225, 170], [225, 195, 130]], 777, freq=7, turb=2.2, fine=0.35)
def venus(r, rot, glow=140): return planet(TEX_VENUS, r, rot, glow_col=(255, 220, 150), rim_col=(255, 235, 190), glow_amt=glow)

def kw(V, t, key, line, word, d=0.35): return clamp((t - V.wt(key, line, word)) / d)
def kl(V, t, key, line=0, d=0.35, off=0.0): return clamp((t - V.lt(key, line) - off) / d)
def before(V, t, key, line, off=0.1): return t < V.lt(key, line) - off

def head(im, d, k, text, sub=None, subk=None, subcol=ORANGE, size=None):
    if size is None:
        n = len(text); size = 190 if n <= 7 else 150 if n <= 10 else 118 if n <= 14 else 96 if n <= 19 else 80
    _m = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    while size > 50 and _m.textlength(text, font=F("black", size)) > 960: size -= 4
    pop_text(im, text, F("black", size), CREAM, 540, 360, k)
    if sub:
        sk = k if subk is None else subk
        txt(d, (540, 495), sub, font=F("black", 54 if len(sub) < 30 else 46), fill=A(subcol, sk), anchor="mm")

def end_cta(V, im, d, t, head_text, cta, pill_text="JA oder NEIN? Kommentiere!", head_word=0):
    sc = V.S("end"); tsp = sc["lines"][-1]["t1"]
    k1 = 1 - eio((t - tsp - 0.3) / 0.3)
    if k1 > 0: head(im, d, kw(V, t, "end", 0, head_word, 0.3) * k1, head_text)
    kc = clamp((t - tsp - 0.4) / 0.4)
    if kc > 0:
        cs = 92
        while cs > 50 and ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(cta, font=F("black", cs)) > 960: cs -= 4
        pop_text(im, cta, F("black", cs), CREAM, 540, 360, kc)
        pill_k(d, 540, 500, pill_text, F("black", 50), A(ORANGE, kc), (30, 10, 10, int(255 * kc)))

def story_sfx(V, fx, extra=None):
    fx.impact(0.05, 0.55)
    for s in V.scenes[1:]:
        if s["key"] == "end": continue
        for L in s["lines"]: fx.pop(L["t0"] + 0.15, 900, 0.06)
    tsp = V.S("end")["lines"][-1]["t1"]
    fx.ding(tsp + 0.4, 1319, 0.18, 0.8); fx.ding(tsp + 0.52, 1760, 0.18, 0.8)

def dunes(d, k, y=1080, col=(25, 18, 30)):
    pts = [(0, 1920), (0, y)]
    for x in range(0, 1100, 40): pts.append((x, y - 50 * math.sin(x / 170) - 25 * math.sin(x / 61 + 1)))
    pts += [(1080, y), (1080, 1920)]
    d.polygon(pts, fill=A(col, k))

def snow_ground(d, k, y=1050):
    pts = [(0, 1920), (0, y)]
    for x in range(0, 1100, 40): pts.append((x, y - 30 * math.sin(x / 210) - 12 * math.sin(x / 70)))
    pts += [(1080, y), (1080, 1920)]
    d.polygon(pts, fill=A((235, 242, 250), k))
    for x0 in (120, 820):                               # snowy fir trees
        for j in range(3):
            w = 110 - j * 30; yy = y - 40 - j * 70
            d.polygon([(x0 - w, yy), (x0 + w, yy), (x0, yy - 120)], fill=A((30, 70, 55), k))
            d.polygon([(x0 - w * 0.6, yy - 50), (x0 + w * 0.6, yy - 50), (x0, yy - 120)], fill=A((240, 245, 250), k * 0.9))

def bright_point(d, x, y, r, k, col=(255, 245, 220), twinkle=0.0, t=0.0):
    rr = r * (1 + twinkle * 0.6 * math.sin(t * 23) * math.sin(t * 7.3))
    soft_glow(d, x, y, rr * 3, col, k * 0.7)
    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=A(WHITE, k))
    if twinkle:
        L = rr * (4 + 2 * math.sin(t * 17))
        d.line([x - L, y, x + L, y], fill=A(col, k * 0.8), width=3); d.line([x, y - L, x, y + L], fill=A(col, k * 0.8), width=3)

def big_scale(d, cx, cy, k, value):
    d.rounded_rectangle([cx - 230, cy - 60, cx + 230, cy + 60], 40, fill=A((235, 235, 240), k), outline=A((150, 150, 160), k), width=5)
    d.rounded_rectangle([cx - 130, cy - 42, cx + 130, cy + 30], 14, fill=A((30, 50, 40), k))
    txt(d, (cx, cy - 6), value, font=F("black", 54), fill=A(LIME, k), anchor="mm")

def moon_horizon(d, k, y=1150):
    d.ellipse([-700, y, 1780, y + 1600], fill=A((120, 118, 115), k))
    rng = random.Random(5)
    for _ in range(26):
        x = rng.uniform(0, 1080); yy = y + rng.uniform(40, 420); r = rng.uniform(10, 40)
        if (x - 540) ** 2 / 1240 ** 2 + (yy - y - 800) ** 2 / 800 ** 2 < 1:
            d.ellipse([x - r, yy - r * 0.4, x + r, yy + r * 0.4], fill=A((95, 93, 90), k))

def check_row(d, x, y, label, ok, k):
    d.rounded_rectangle([x, y - 45, x + 90, y + 45], 18, fill=A(LIME if ok else RED, k))
    if ok: d.line([x + 22, y, x + 40, y + 20, x + 70, y - 22], fill=A(WHITE, k), width=10)
    else:
        d.line([x + 25, y - 22, x + 65, y + 22], fill=A(WHITE, k), width=10); d.line([x + 25, y + 22, x + 65, y - 22], fill=A(WHITE, k), width=10)
    txt(d, (x + 120, y), label, font=F("black", 50), fill=A(WHITE, k), anchor="lm")

def date_card(d, cx, cy, k, top, big, s=1.0):
    d.rounded_rectangle([cx - 230 * s, cy - 200 * s, cx + 230 * s, cy + 200 * s], 36 * s, fill=A((250, 248, 240), k))
    d.rounded_rectangle([cx - 230 * s, cy - 200 * s, cx + 230 * s, cy - 90 * s], 36 * s, fill=A((230, 70, 60), k))
    d.rectangle([cx - 230 * s, cy - 130 * s, cx + 230 * s, cy - 90 * s], fill=A((230, 70, 60), k))
    txt(d, (cx, cy - 145 * s), top, font=F("black", int(52 * s)), fill=A(WHITE, k), anchor="mm")
    txt(d, (cx, cy + 50 * s), big, font=F("black", int(170 * s)), fill=A((40, 30, 40), k), anchor="mm")

def eclipse_sun(im, d, cx, cy, r, cover, k, t, corona=False):
    """sun with the moon disc covering `cover` (0..1, 1 = total) from the right"""
    if corona:
        for j in range(16):
            a = j * math.pi / 8 + t * 0.1; L = r * (1.6 + 0.3 * math.sin(j * 2.3))
            d.line([cx, cy, cx + L * math.cos(a), cy + L * math.sin(a)], fill=A((230, 240, 255), k * 0.25), width=10)
        soft_glow(d, cx, cy, r * 1.5, (220, 230, 255), k)
    paste_c(im, sun(int(r), t * 0.01, glow=120), cx, cy, k)
    mx = cx + 2 * r * (1 - cover)
    d.ellipse([mx - r * 1.02, cy - r * 1.02, mx + r * 1.02, cy + r * 1.02], fill=A((12, 12, 22), k))
