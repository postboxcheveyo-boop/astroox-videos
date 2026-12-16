from kit4 import *

THEMES = {"space": ((6, 4, 20), (35, 20, 60)), "night": ((3, 6, 22), (20, 25, 55))}
STAR_WEIGHT = {"space": 1.0, "night": 1.0}
MUSIC = dict(root=50, bpm=90, seed=311, minor=False)
def theme_for(V, t): return "night" if V.at(t)["key"] in ("eye", "wide") else "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def andro(d, cx, cy, R, t, k, n=900):
    galaxy(d, cx, cy, R, t * 0.3, k, n=n, seed=7)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "ANDROMEDA", lambda im, d, t, x, y, k: andro(d, x, y, 300, t, k))

def count(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("count", 0, "100") + 0.6) / 1.4)
    rng = np.random.default_rng(4); n = int(70 * g) + 3
    for i in range(n):
        x, y = 90 + rng.random() * 900, 560 + rng.random() * 560
        galaxy(d, x, y, 18 + rng.random() * 26, t, kin, n=40, seed=i)
    pop_text(im, "100+ MILLIARDEN", F("black", 96), CREAM, 540, 345, clamp((t - V.wt("count", 0, "100")) / 0.35))
    txt(d, (540, 455), "Galaxien", font=F("black", 60), fill=A(ORANGE, clamp((t - V.wt("count", 0, "Galaxien")) / 0.4)), anchor="mm")

def eye(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    mountains(d, kin)
    ka = clamp((t - V.wt("eye", 0, "Andromeda") + 0.3) / 0.8)
    soft_glow(d, 760, 560, 26, (220, 210, 255), ka * 0.8, spread=3.0)
    d.ellipse([730, 548, 790, 572], fill=A((230, 225, 255), ka * 0.8))
    stick(d, 300, 1050, 0, (10, 10, 20), kin, arms_up=True)
    pop_text(im, "OHNE FERNROHR", F("black", 104), CREAM, 540, 345, clamp((t - V.wt("eye", 0, "ohne")) / 0.35))
    txt(d, (540, 455), "in dunklen Nächten sichtbar", font=F("black", 50), fill=A(ORANGE, clamp((t - V.wt("eye", 0, "dunklen")) / 0.4)), anchor="mm")

def light(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    andro(d, 860, 640, 130, t, kin, n=400)
    paste_c(im, earthp(70, t * 0.05), 180, 980, kin)
    g = clamp((t - V.wt("light", 0, "25") + 0.3) / 2.2)
    for j in range(5):
        u = clamp(g * 1.2 - j * 0.05)
        x, y = lerp(780, 230, u), lerp(690, 940, u)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=A(GOLD, kin * (u > 0)))
    pop_text(im, "2,5 MIO. JAHRE", F("black", 104), CREAM, 540, 345, clamp((t - V.wt("light", 0, "25")) / 0.35))
    txt(d, (540, 455), "ist ihr Licht unterwegs", font=F("black", 52), fill=A(ORANGE, clamp((t - V.wt("light", 0, "unterwegs")) / 0.4)), anchor="mm")

def crash(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("crash", 0, "stösst") + 0.8) / 2.2)
    galaxy(d, lerp(250, 470, g), 760, 190, t, kin, n=500, seed=2)
    andro(d, lerp(830, 610, g), 760, 210, -t, kin, n=500)
    pop_text(im, "IN 5 MRD. JAHREN", F("black", 96), CREAM, 540, 345, clamp((t - V.wt("crash", 0, "fünf")) / 0.35))
    stamp(im, "CRASH!", RED, 540, 1080, clamp((t - V.wt("crash", 0, "zusammen")) / 0.35), rot=-6, size=100)

def miss(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    for i in range(8):
        y = 520 + i * 75
        x1 = (t * 120 + i * 140) % 1300 - 100; x2 = W - ((t * 110 + i * 190) % 1300 - 100)
        for x, c in ((x1, (255, 220, 160)), (x2, (190, 200, 255))):
            soft_glow(d, x, y, 5, c, kin * 0.8, spread=3, steps=6); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=A(c, kin))
    pop_text(im, "KAUM KOLLISIONEN", F("black", 96), CREAM, 540, 345, clamp((t - V.wt("miss", 0, "kaum")) / 0.35))
    txt(d, (540, 455), "riesige Abstände zwischen den Sternen", font=F("bold", 44), fill=A(ORANGE, clamp((t - V.wt("miss", 0, "Abstände")) / 0.4)), anchor="mm")

def wide(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    mountains(d, kin)
    ka = clamp((t - V.wt("wide", 0, "sechsmal") + 0.3) / 0.8)
    andro(d, 540, 700, 330, t * 0.2, ka * 0.55, n=900)
    paste_c(im, moon(55, 0.1), 900, 520, kin)
    pop_text(im, "6× VOLLMOND", F("black", 120), CREAM, 540, 345, clamp((t - V.wt("wide", 0, "Vollmond")) / 0.35))
    txt(d, (540, 455), "nur sehr schwach", font=F("black", 52), fill=A(ORANGE, clamp((t - V.wt("wide", 0, "schwach")) / 0.4)), anchor="mm")

def name(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    galaxy(d, 540, 760, 360, t * 0.5, kin, n=1200, seed=9)
    galaxy(d, 540, 760, 260, -t * 0.4, kin * 0.7, n=700, seed=10)
    pop_text(im, "MILKOMEDA", F("black", 140), CREAM, 540, 345, clamp((t - V.wt("name", 0, "Milkomeda")) / 0.35))
    txt(d, (540, 455), "Milchstrasse + Andromeda", font=F("black", 52), fill=A(ORANGE, clamp((t - V.wt("name", 0, "Riesengalaxie")) / 0.4)), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: andro(d, x, y, 240, t, k))

DRAW = dict(hook=hook, count=count, eye=eye, light=light, crash=crash, miss=miss, wide=wide, name=name, outro=outro)

def sfx(V, fx):
    for k in range(12): fx.pop(V.wt("count", 0, "100") - 0.6 + k * 0.11, 800 + 60 * k, 0.05)
    fx.chime(V.wt("eye", 0, "Andromeda"), (1568, 2093, 2637), 0.07, 0.07)
    fx.whoosh(V.wt("light", 0, "25") - 0.3, 2.0, 0.12)
    fx.rumble(V.wt("crash", 0, "zusammen") - 0.3, 1.6, 0.3); fx.impact(V.wt("crash", 0, "zusammen"), 0.5)
    fx.ding(V.wt("miss", 0, "kaum"), 1568, 0.1)
    fx.chime(V.wt("wide", 0, "Vollmond"), (1319, 1760, 2093), 0.07, 0.07)
    fx.chime(V.wt("name", 0, "Milkomeda"), (1568, 2093, 2637, 3136), 0.07, 0.09)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "andromeda")
