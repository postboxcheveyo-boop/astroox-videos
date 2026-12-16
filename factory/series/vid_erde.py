from kit import *

THEMES = {"space": ((6, 10, 24), (20, 40, 80)), "core": ((50, 10, 0), (150, 60, 10)), "ocean": ((10, 60, 120), (5, 20, 60)), "forest": ((10, 40, 30), (20, 80, 50))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=55, bpm=96, seed=81, minor=False)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"core": "core", "water": "ocean", "trees": "forest"}.get(k, "space")
def backdrop_wanted(V, t): return V.at(t)["key"] in ("days",)
def backdrop(im, t, cy): paste_c(im, earthp(560, t * 0.03), 540, cy)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "ERDE", lambda im, d, t, x, y, k: paste_c(im, earthp(250, t * 0.03), x, y, k))

def spin(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(240, t * 0.18), 540, 720, kin)
    arrow_arc(d, 540, 720, 320, 200, 340, A(CYAN, kin), 14, 50)
    g = eio((t - V.wt("spin", 0, "1600") + 0.8) / 1.2)
    pop_text(im, f"{de_num(1670 * g)} km/h", F("black", 120), CREAM, 540, 330, clamp((t - V.wt("spin", 0, "dreht")) / 0.35))
    d.text((540, 1090), "am Äquator", font=F("bold", 48), fill=A(WHITE, kin * 0.85), anchor="mm")

def orbit(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 740
    glow_disc(d, cx, cy, 90, (255, 190, 60), kin)
    d.ellipse([cx - 90, cy - 90, cx + 90, cy + 90], fill=A((255, 220, 110), kin))
    d.ellipse([cx - 400, cy - 260, cx + 400, cy + 260], outline=A(WHITE, 0.35 * kin), width=3)
    a = t * 1.4
    ex, ey = cx + 400 * math.cos(a), cy + 260 * math.sin(a)
    for k in range(10):
        a2 = a - k * 0.05; px, py = cx + 400 * math.cos(a2), cy + 260 * math.sin(a2)
        d.ellipse([px - 20 + k * 2, py - 20 + k * 2, px + 20 - k * 2, py + 20 - k * 2], fill=A(CYAN, (1 - k / 10) * 0.4 * kin))
    paste_c(im, earth(36), ex, ey, kin)
    g = eio((t - V.wt("orbit", 0, "100'000") + 0.8) / 1.2)
    pop_text(im, f"{de_num(107000 * g)} km/h", F("black", 112), CREAM, 540, 330, clamp((t - V.wt("orbit", 0, "rast")) / 0.35))

def core(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 360, 760
    for r, col in [(330, (60, 120, 200)), (310, (150, 90, 50)), (230, (230, 120, 40)), (130, (255, 200, 80))]:
        d.pieslice([cx - r, cy - r, cx + r, cy + r], 0, 360, fill=A(col, kin))
    d.text((cx, cy), "Kern", font=F("black", 46), fill=A((80, 30, 0), kin), anchor="mm")
    ks = eo((t - V.wt("core", 0, "Oberfläche") + 0.2) / 0.5)
    if ks > 0:
        glow_disc(d, 860, 760, 120, (255, 200, 60), ks)
        d.ellipse([740, 640, 980, 880], fill=A((255, 225, 120), ks))
        d.text((860, 930), "Sonnen-", font=F("bold", 40), fill=A(WHITE, ks), anchor="mm")
        d.text((860, 975), "oberfläche", font=F("bold", 40), fill=A(WHITE, ks), anchor="mm")
        d.text((600, 760), "≈", font=F("black", 120), fill=A(WHITE, ks), anchor="mm")
    pop_text(im, "~5'400 °C", F("black", 120), CREAM, 540, 360, clamp((t - V.wt("core", 0, "heiss")) / 0.35))

def shape(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("shape", 0, "dicker") + 0.6) / 1.0)
    e = earthp(230, t * 0.05)
    e = e.resize((int(e.width * (1 + 0.12 * g)), int(e.height * (1 - 0.06 * g))), Image.BILINEAR)
    paste_c(im, e, 540, 720, kin)
    d.ellipse([540 - 230, 720 - 230, 540 + 230, 720 + 230], outline=A(WHITE, 0.6 * g), width=4)
    arrow(d, 300, 720, 210, 720, A(ORANGE, g), 10, 34); arrow(d, 780, 720, 870, 720, A(ORANGE, g), 10, 34)
    pop_text(im, "NICHT GANZ RUND", F("black", 90), CREAM, 540, 350, clamp((t - V.wt("shape", 0, "nicht")) / 0.35))
    d.text((540, 1080), "(stark übertrieben)", font=F("bold", 40), fill=A(WHITE, g * 0.7), anchor="mm")

def water(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy, r = 540, 700, 280
    g = eio((t - V.wt("water", 0, "70") + 0.6) / 1.2)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((110, 160, 90), kin))
    if g > 0: d.pieslice([cx - r, cy - r, cx + r, cy + r], -90, -90 + 252 * g, fill=A((40, 120, 220), 1))
    for k in range(5):
        y = cy - r + 40 + k * 110 + 8 * math.sin(t * 2 + k)
        d.arc([cx - 200, y - 20, cx + 200, y + 20], 20, 160, fill=A(WHITE, 0.25 * kin), width=4)
    pop_text(im, f"{int(70 * g)} %", F("black", 140), CREAM, cx, cy, clamp((t - V.wt("water", 0, "70") + 0.6) / 0.3))
    pop_text(im, "WASSER", F("black", 104), CYAN, 540, 330, clamp((t - V.wt("water", 0, "Wasser")) / 0.35))

def tree(d, x, y, s, k):
    d.rectangle([x - 8 * s, y - 40 * s, x + 8 * s, y], fill=A((110, 70, 40), k))
    d.polygon([(x - 45 * s, y - 30 * s), (x, y - 130 * s), (x + 45 * s, y - 30 * s)], fill=A((40, 140, 70), k))

def trees(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tb = V.wt("trees", 0, "Bäume"); ts = V.wt("trees", 0, "Sterne")
    kt = eo((t - tb + 0.2) / 0.5); kst = eo((t - ts + 0.2) / 0.5)
    rng = np.random.default_rng(4)
    for i in range(36):
        x = 90 + (i % 9) * 112 + rng.random() * 20; y = 1050 - (i // 9) * 70
        tree(d, x, y, 0.7, kt)
    for i in range(60):
        x, y = 100 + rng.random() * 880, 330 + rng.random() * 340
        s = 2 + rng.random() * 4
        d.ellipse([x - s, y - s, x + s, y + s], fill=A((255, 250, 220), kst * (0.6 + 0.4 * math.sin(t * 3 + i))))
    d.text((540, 300), "~ 400 Mrd. Sterne", font=F("black", 56), fill=A(CREAM, kst), anchor="mm")
    d.text((540, 760), "~ 3 Billionen Bäume", font=F("black", 64), fill=A(LIME, kt), anchor="mm")
    stamp(im, "BÄUME GEWINNEN", RED, 540, 560, clamp((t - V.wt("trees", 0, "Milchstrasse")) / 0.35), rot=-6, size=70)

def days(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, moon(60, 0), 860, 420, kin)
    arrow(d, 800, 450, 640, 560, A(WHITE, kin * 0.7), 8, 30)
    d.text((540, 640), "Mond bremst", font=F("black", 60), fill=A(CREAM, kin), anchor="mm")
    g = eio((t - V.wt("days", 0, "länger")) / 1.0)
    pop_text(im, "+2 ms", F("black", 140), ORANGE, 540, 820, clamp((t - V.wt("days", 0, "länger")) / 0.35))
    d.text((540, 940), "pro Jahrhundert", font=F("bold", 50), fill=A(WHITE, g), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, earthp(210, t * 0.03), x, y, k))

DRAW = dict(hook=hook, spin=spin, orbit=orbit, core=core, shape=shape, water=water, trees=trees, days=days, outro=outro)

def sfx(V, fx):
    fx.whoosh(V.lt("spin", 0, end=True), 1.0, 0.25); fx.rise(V.wt("spin", 0, "1600") - 0.8, 1.2, 300, 900, 0.05)
    fx.whoosh(V.lt("orbit", 0, end=True), 1.0, 0.3); fx.rise(V.wt("orbit", 0, "100'000") - 0.8, 1.2, 300, 1000, 0.05)
    fx.sizzle(V.lt("core"), 2.5, 0.05); fx.ding(V.wt("core", 0, "Oberfläche"), 1568, 0.15)
    fx.boing(V.wt("shape", 0, "dicker") - 0.5, 0.12)
    fx.whoosh(V.wt("water", 0, "70") - 0.6, 1.2, 0.07); fx.ding(V.wt("water", 0, "Wasser"), 1319, 0.15)
    for k in range(8): fx.pop(V.wt("trees", 0, "Bäume") + k * 0.06, 700 + k * 50, 0.06)
    fx.chime(V.wt("trees", 0, "Sterne"), (1568, 2093, 2637), 0.07, 0.07); fx.impact(V.wt("trees", 0, "Milchstrasse"), 0.4)
    fx.whistle_down(V.wt("days", 0, "langsam"), 1.0, 0.05); fx.ding(V.wt("days", 0, "länger"), 1760, 0.15)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "erde")
