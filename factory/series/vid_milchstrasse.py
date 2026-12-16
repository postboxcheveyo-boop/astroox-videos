from kit import *
from vid_schwarze_loecher import blackhole

THEMES = {"space": ((6, 4, 18), (30, 15, 50)), "night": ((3, 6, 20), (20, 25, 50)), "dino": ((20, 30, 10), (60, 80, 30))}
STAR_WEIGHT = {"space": 1.0, "night": 1.0}
MUSIC = dict(root=50, bpm=86, seed=131)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"band": "night", "dinos": "dino"}.get(k, "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass
GAL = lambda d, t, x, y, k, R=380, zoom=1.0: galaxy(d, x, y, R, t, k, zoom=zoom)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "MILCHSTRASSE", lambda im, d, t, x, y, k: GAL(d, t, x, y, k, 380))

def stars(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    GAL(d, t, 540, 740, kin, 420)
    g = eio((t - V.wt("stars", 0, "100") + 0.3) / 1.6)
    pop_text(im, f"{int(lerp(100, 400, g))} Mrd.", F("black", 130), CREAM, 540, 330, clamp((t - V.wt("stars", 0, "100")) / 0.35))
    d.text((540, 450), "Sterne", font=F("black", 64), fill=A(GOLD, clamp((t - V.wt("stars", 0, "Sterne")) / 0.4)), anchor="mm")

def size(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    galaxy(d, 540, 720, 440, t, kin, flat=0.18, n=1400)
    g = clamp((t - V.wt("size", 0, "Licht")) / 3.0)
    x = lerp(100, 980, g)
    if 0 < g < 1:
        for k in range(8): d.ellipse([x - 16 + k * 2 - k * 20, 720 - 16 + k * 2, x + 16 - k * 2 - k * 20, 720 + 16 - k * 2], fill=(255, 250, 200, int(255 * (1 - k / 8))))
    pop_text(im, f"{de_num(100000 * eio(g))} Jahre", F("black", 110), CREAM, 540, 360, clamp((t - V.wt("size", 0, "Licht")) / 0.35))
    d.text((540, 1000), "Lichtgeschwindigkeit: 300'000 km/s", font=F("bold", 44), fill=A(WHITE, kin * 0.85), anchor="mm")

def lap(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 740
    galaxy(d, cx, cy, 420, t, kin * 0.7, rot=0.03)
    g = eio((t - V.wt("lap", 0, "Runde") + 0.6) / 2.4)
    a = math.pi * 0.25 + 2 * math.pi * g
    sx, sy = cx + 260 * math.cos(a), cy + 260 * 0.45 * math.sin(a)
    d.arc([cx - 260, cy - 117, cx + 260, cy + 117], 45, 45 + 360 * g, fill=A(ORANGE, 0.9), width=6)
    glow_disc(d, sx, sy, 14, (255, 220, 120), kin); d.ellipse([sx - 12, sy - 12, sx + 12, sy + 12], fill=A((255, 240, 160), kin))
    d.text((sx, sy - 40), "Sonne", font=F("bold", 34), fill=A(WHITE, kin), anchor="mm")
    pop_text(im, f"{int(230 * eio((t - V.wt('lap', 0, '230') + 0.6) / 1.2))} Mio. Jahre", F("black", 100), CREAM, 540, 340, clamp((t - V.wt("lap", 0, "230")) / 0.35))
    d.text((540, 1050), "= 1 galaktisches Jahr", font=F("bold", 48), fill=A(GOLD, g), anchor="mm")

def dino(d, x, y, s, k, col=(90, 160, 80)):
    d.ellipse([x - 120 * s, y - 70 * s, x + 80 * s, y + 40 * s], fill=A(col, k))
    d.polygon([(x + 50 * s, y - 40 * s), (x + 130 * s, y - 180 * s), (x + 160 * s, y - 170 * s), (x + 90 * s, y - 10 * s)], fill=A(col, k))
    d.ellipse([x + 120 * s, y - 210 * s, x + 200 * s, y - 160 * s], fill=A(col, k))
    d.polygon([(x - 110 * s, y - 20 * s), (x - 260 * s, y + 10 * s), (x - 110 * s, y + 20 * s)], fill=A(col, k))
    for lx in (-80, 30): d.rectangle([x + lx * s, y + 20 * s, x + (lx + 30) * s, y + 100 * s], fill=A(col, k))
    d.ellipse([x + 170 * s, y - 198 * s, x + 182 * s, y - 186 * s], fill=A((20, 20, 20), k))

def dinos(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    pts = [(0, 1000)] + [(x_, 990 + 20 * math.sin(x_ / 90)) for x_ in range(0, W + 1, 30)] + [(W, 1180), (0, 1180)]
    d.polygon(pts, fill=A((60, 90, 40), kin))
    k = eo((t - V.wt("dinos", 0, "Dinosaurier") + 0.3) / 0.5)
    dino(d, 520 + 10 * math.sin(t * 2), 900, 1.4, k)
    for i, x in enumerate((120, 940)):
        d.rectangle([x - 12, 760, x + 12, 1000], fill=A((100, 70, 40), kin))
        for j in range(5):
            a = j * 72 + 20 * math.sin(t + i)
            d.line([x, 760, x + 110 * math.cos(math.radians(a - 90)), 760 + 50 * math.sin(math.radians(a - 90)) - 10], fill=A((60, 130, 60), kin), width=14)
    pop_text(im, "vor 230 Mio. Jahren", F("black", 84), CREAM, 540, 360, clamp((t - V.wt("dinos", 0, "letzte")) / 0.35))

def andromeda(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("andromeda", 0, "stösst") + 0.6) / 2.4)
    galaxy(d, lerp(250, 450, g), lerp(560, 680, g), 220, t, kin, flat=0.5, n=600, seed=2)
    galaxy(d, lerp(830, 630, g), lerp(880, 760, g), 260, -t, kin, flat=0.35, n=700, seed=5)
    d.text((250, 400), "Milchstrasse", font=F("bold", 40), fill=A(WHITE, kin * (1 - g)), anchor="mm")
    d.text((830, 1080), "Andromeda", font=F("bold", 40), fill=A(WHITE, kin * (1 - g)), anchor="mm")
    if g > 0.8: glow_disc(d, 540, 720, 120 * (g - 0.8) * 5, (255, 230, 180), (g - 0.8) * 4)
    pop_text(im, "in 4–5 Mrd. Jahren", F("black", 88), CREAM, 540, 300, clamp((t - V.wt("andromeda", 0, "vier")) / 0.35))

def band(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    rng = np.random.default_rng(14)
    for k in range(700):
        u = rng.random(); x = u * W
        y = 560 - u * 260 + rng.normal(0, 70)
        s = 1 + rng.random() * 2.5
        d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 240, 220, int(200 * kin * rng.random())))
    for k in range(4):
        d.line([(0, 560 + k * 12 - 30), (W, 300 + k * 12 - 30)], fill=(220, 200, 255, int(18 * kin)), width=60)
    pts = [(0, 1000)] + [(x_, 960 - 60 * math.exp(-((x_ - 700) / 150) ** 2) + 12 * math.sin(x_ / 60)) for x_ in range(0, W + 1, 30)] + [(W, 1180), (0, 1180)]
    d.polygon(pts, fill=A((10, 12, 20), kin))
    stick(d, 330, 1000, 0, (40, 45, 60), kin, arms_up=True)
    pop_text(im, "VON INNEN", F("black", 120), CREAM, 540, 360, clamp((t - V.wt("band", 0, "innen")) / 0.35)) if False else None
    d.text((540, 1080), "Wir sehen die Scheibe von der Seite", font=F("bold", 42), fill=A(WHITE, clamp((t - V.wt("band", 0, "innen")) / 0.5)), anchor="mm")

def center(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    z = 1 + 2.5 * eio((t - V.wt("center", 0, "Zentrum")) / 1.6)
    galaxy(d, 540, 720, 420, t, kin, zoom=z)
    kb = eo((t - V.wt("center", 0, "Schwarzes") + 0.2) / 0.5)
    if kb > 0: paste_c(im, blackhole(70, t, kb), 540, 720)
    pop_text(im, "Sagittarius A*", F("black", 96), CREAM, 540, 340, clamp((t - V.wt("center", 0, "gigantisches")) / 0.35))
    d.text((540, 1050), "4 Millionen Sonnenmassen", font=F("bold", 48), fill=A(ORANGE, kb), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: GAL(d, t, x, y, k, 300))

DRAW = dict(hook=hook, stars=stars, size=size, lap=lap, dinos=dinos, andromeda=andromeda, band=band, center=center, outro=outro)

def sfx(V, fx):
    fx.chime(V.wt("stars", 0, "100"), (1047, 1319, 1568, 2093, 2637), 0.12, 0.07)
    fx.whoosh(V.wt("size", 0, "Licht"), 3.0, 0.18); fx.ding(V.wt("size", 0, "Licht") + 3.0, 1760, 0.15)
    fx.whoosh(V.wt("lap", 0, "Runde") - 0.6, 2.4, 0.2)
    fx.impact(V.wt("dinos", 0, "Dinosaurier"), 0.4); fx.rumble(V.wt("dinos", 0, "Dinosaurier") + 0.1, 1.0, 0.3)
    fx.drone(V.wt("andromeda", 0, "stösst") - 0.6, 3.0, 50, 0.07); fx.impact(V.wt("andromeda", 0, "stösst") + 1.6, 0.6)
    fx.chime(V.lt("band"), (523, 659, 784, 1047), 0.25, 0.06)
    fx.whoosh(V.wt("center", 0, "Zentrum"), 1.6, 0.3); fx.drone(V.wt("center", 0, "Schwarzes"), 3.0, 40, 0.08)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "milchstrasse")
