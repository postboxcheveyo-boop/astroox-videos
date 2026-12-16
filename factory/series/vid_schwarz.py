from kit6 import *

THEMES = {"space": ((2, 2, 8), (12, 12, 30)), "forest": ((10, 25, 20), (25, 50, 35)), "white": ((230, 225, 200), (255, 250, 230))}
STAR_WEIGHT = {"space": 1.0, "forest": 0.0}
MUSIC = dict(root=50, bpm=88, seed=1388, minor=True)
def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "forest": return "forest"
    if k == "bright" and t > V.lt("bright", 1) - 0.2: return "white"
    return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def manystars(d, k, n, seed=2, y0=560, y1=1120):
    rng = random.Random(seed)
    for i in range(n):
        x, y, r = rng.uniform(40, 1040), rng.uniform(y0, y1), rng.uniform(1.5, 4)
        d.ellipse([x - r, y - r, x + r, y + r], fill=A((255, 245, 225), k))

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.35)
    manystars(d, kin, 400)
    head(im, d, kw(V, t, "hook", 0, "Warum"), "WARUM SCHWARZ?", "trotz Milliarden Sternen")
    if t < V.wt("hook", 0, "Warum"): head(im, d, clamp((lt - 0.05) / 0.3), "MILLIARDEN STERNE")

def forest(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    rng = random.Random(7); n = int(10 + 50 * eio(lt / 4))
    for i in range(n):
        depth = rng.uniform(0.25, 1.0); x = rng.uniform(0, 1080); w = 18 + 50 * depth
        col = lerpc((60, 80, 60), (90, 60, 35), depth)
        d.rectangle([x - w / 2, 560, x + w / 2, 1150], fill=A(col, kin))
        d.ellipse([x - w * 2.2, 470 - 60 * depth, x + w * 2.2, 640], fill=A(lerpc((20, 50, 30), (40, 90, 50), depth), kin))
    head(im, d, kl(V, t, "forest"), "ÜBERALL BÄUME", "egal wohin du schaust", subk=kl(V, t, "forest", 1))

def bright(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    manystars(d, kin, int(300 + 4000 * eio(lt / 3.5)), 9)
    if before(V, t, "bright", 1, 0.2): head(im, d, kl(V, t, "bright"), "UNENDLICH + EWIG?")
    else: pop_text(im, "HELL WIE DIE SONNE", F("black", 96), (60, 40, 20), 540, 360, kl(V, t, "bright", 1))

def age(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(40, t * 0.05), 540, 830, kin)
    r = 100 + 260 * eio(lt / 5)
    d.ellipse([540 - r, 830 - r, 540 + r, 830 + r], outline=A(GOLD, kin), width=6)
    manystars(d, kin * 0.6, 200, 3)
    if before(V, t, "age", 1): head(im, d, kw(V, t, "age", 0, "138"), "13,8 MRD. JAHRE", "so alt ist das Weltall")
    else: head(im, d, kl(V, t, "age", 1), "LICHT UNTERWEGS", "es hat uns noch nicht erreicht")

def stretch(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.lt("stretch", 1)) / 2.5)
    lam = lerp(60, 260, g); col = lerpc((90, 160, 255), (220, 40, 40), g)
    pts = [(x, 820 + 110 * math.sin((x - t * 200) / lam * 2 * math.pi)) for x in range(60, 1021, 6)]
    d.line(pts, fill=A(col, kin * (1 - 0.6 * clamp(g - 0.6) / 0.4)), width=10)
    if before(V, t, "stretch", 1): head(im, d, kl(V, t, "stretch"), "DAS WELTALL WÄCHST")
    else: head(im, d, kl(V, t, "stretch", 1), "LICHT WIRD GEDEHNT", "bis wir es nicht mehr sehen")

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    manystars(d, kin, 400)
    end_cta(V, im, d, t, "ES GAB EINEN ANFANG", "Hättest du das gedacht?", head_word="Anfang")

DRAW = dict(hook=hook, forest=forest, bright=bright, age=age, stretch=stretch, end=end)
def sfx(V, fx): story_sfx(V, fx); fx.rise(V.lt("bright") + 0.2, 3.0, 200, 1200, 0.05)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "schwarz")
