from kit6 import *

THEMES = {"space": ((5, 5, 20), (25, 25, 60))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=55, bpm=104, seed=177, minor=False)
def theme_for(V, t): return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def person_on_scale(d, k, val, t, jump=0.0, squish=0.0, extra=False):
    big_scale(d, 540, 1120, k, val)
    y = 1060 - jump
    stick(d, 540, y, 0, CREAM, k, scale=1.1 * (1 - 0.25 * squish))
    if extra: stick(d, 540, y - 150 * 1.1 * (1 - 0.25 * squish), 0, ORANGE, k, scale=0.8)

def scene(V, im, d, t, sc, sprite, val0, val1, word, title, sub=None, jump=False, squish=0.0, extra=False, line=0):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sprite, 540, 760, kin)
    g = eio((t - V.wt(sc["key"], line, word) + 0.3) / 0.8)
    person_on_scale(d, kin, f"{int(round(lerp(val0, val1, g)))} kg", t, jump=(160 * abs(math.sin(t * 2.5)) if jump else 0), squish=squish, extra=extra)
    head(im, d, kw(V, t, sc["key"], line, word), title, sub)

def hook(V, im, d, t, sc):
    lt = t - sc["start"]
    scene(V, im, d, t, sc, jup(200, t * 0.05), 0, 177, "177", "177 KG", "auf welchem Planeten?", squish=1)
    if t < V.wt("hook", 0, "177"): head(im, d, clamp((lt - 0.05) / 0.3), "DEINE WAAGE ZEIGT …")

def earth(V, im, d, t, sc):
    if before(V, t, "earth", 1): scene(V, im, d, t, sc, earthp(170, t * 0.05), 0, 70, "70", "ERDE: 70 KG")
    else: scene(V, im, d, t, sc, earthp(170, t * 0.05), 70, 70, "Anziehungskraft", "GLEICHER KÖRPER", "andere Anziehungskraft", line=1)
def moon_(V, im, d, t, sc):
    scene(V, im, d, t, sc, moon(150, t * 0.05), 70, 12, "12", "MOND: 12 KG", "meterhoch springen" if t > V.lt("moon", 1) else None, jump=t > V.lt("moon", 1))
def mars_(V, im, d, t, sc): scene(V, im, d, t, sc, mars(160, t * 0.05), 12, 27, "27", "MARS: 27 KG")
def jupiter(V, im, d, t, sc):
    late = not before(V, t, "jupiter", 1)
    scene(V, im, d, t, sc, jup(220, t * 0.05), 27, 177, "177", "JUPITER: 177 KG", "mehr als ein Mensch auf dem Rücken" if late else "oben in den Wolken", squish=1, extra=late)

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    for i, (sp, v) in enumerate(((moon(60, 0.1), "12"), (mars(60, 0.1), "27"), (earthp(60, 0.1), "70"), (jup(80, 0.1), "177"))):
        x = 175 + i * 243; paste_c(im, sp, x, 780, kin); txt(d, (x, 920), v + " kg", font=F("black", 52), fill=A(WHITE, kin), anchor="mm")
    end_cta(V, im, d, t, "NUR DER PLANET ZIEHT", "Wo wärst du am liebsten?", "Schreib es in die Kommentare", head_word="Planet")

DRAW = dict(hook=hook, earth=earth, moon=moon_, mars=mars_, jupiter=jupiter, end=end)
def sfx(V, fx):
    story_sfx(V, fx)
    for key, w in (("hook", "177"), ("earth", "70"), ("moon", "12"), ("mars", "27"), ("jupiter", "177")): fx.ding(V.wt(key, 0, w) + 0.3, 1568, 0.09)
    fx.boing(V.lt("moon", 1), 0.12)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "gewicht")
