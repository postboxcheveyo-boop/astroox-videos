"""Story short that teases the long video: the fall into a black hole, with the ray-traced hole in portrait."""
import sys
sys.path.insert(0, "/home/claude/fx/long"); sys.path.insert(0, "/home/claude/fx/long/bh")
from kit6 import *
import numpy as np, cv2, cairocffi as cairo
import engine
engine.W, engine.H = 1080, 1920          # cairo canvas in portrait
from bhrender import BHView
from art import astronaut, spaceship

THEMES = {"space": ((0, 0, 0), (0, 0, 0))}
STAR_WEIGHT = {"space": 0.0}
MUSIC = dict(root=50, bpm=84, seed=914, minor=True)
def theme_for(V, t): return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

_v = {}
CAMS = {"far": (40, 6, 40, 0, 0, 0), "near": (14, 4, 74, 0, 0, 0)}
def view(n):
    if n not in _v: _v[n] = BHView("p_" + n, 1080, 1920, *CAMS[n])
    return _v[n]

def bg(n, t, zoom=1.0, exposure=1.3, cy=0.5):
    img = view(n).render(t, exposure=exposure)
    if zoom != 1.0:
        M = cv2.getRotationMatrix2D((540, 1920 * cy), 0, zoom)
        img = cv2.warpAffine(img, M, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return cv2.cvtColor(img, cv2.COLOR_RGB2BGRA)

def finish(im, arr, top=0.65):
    cv = engine.Canvas(arr)
    g = cairo.LinearGradient(0, 0, 0, 720); g.add_color_stop_rgba(0, 0, 0, 0, top); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    cv.c.set_source(g); cv.c.rectangle(0, 0, 1080, 720); cv.c.fill(); cv.done()
    im.paste(Image.fromarray(cv2.cvtColor(arr, cv2.COLOR_BGRA2RGB)))

def hook(V, im, d, t, sc):
    lt = t - sc["start"]
    arr = bg("far", t, zoom=lerp(1.0, 1.18, eio(lt / (sc["end"] - sc["start"])))); cv = engine.Canvas(arr)
    astronaut(cv, lerp(300, 380, lt / 5), 1020 + 10 * math.sin(t), 0.55, rot=-0.45 + 0.1 * math.sin(t * 0.5), a=eo(lt / 0.5))
    cv.done(); finish(im, arr)
    head(im, d, clamp(lt / 0.3), "DU FÄLLST HINEIN", "Was passiert jetzt mit dir?", subk=kw(V, t, "hook", 0, "Was"))

def klein(V, im, d, t, sc):
    lt = t - sc["start"]; dur = sc["end"] - sc["start"]
    arr = bg("far", t, zoom=1.25, exposure=1.2); cv = engine.Canvas(arr)
    st = eio(lt / (dur - 0.5))
    cv.glow(540, 960, 300 * (1 + st), engine.RED, 0.45 * st)
    astronaut(cv, 540, 960, 0.5, sx=lerp(1, 0.45, st), sy=lerp(1, 2.6, st), wave=0.1)
    cv.done(); finish(im, arr)
    head(im, d, kl(V, t, "klein"), "KLEINES LOCH", "du wirst zur Nudel", subk=kw(V, t, "klein", 1, "Nudel"), subcol=ORANGE)

def riese(V, im, d, t, sc):
    lt = t - sc["start"]; dur = sc["end"] - sc["start"]
    tn = V.wt("riese", 0, "nichts")
    arr = bg("near", t, zoom=lerp(1.0, 1.9, eio(lt / (tn - sc["start"] + 0.5)))); cv = engine.Canvas(arr)
    p = eio((t - V.wt("riese", 0, "hindurch") + 0.4) / 1.6)
    if 0 < p < 1:
        cv.c.save(); cv.c.translate(540, lerp(1900, 500, p)); cv.c.scale(1, 0.2)
        cv.circle(0, 0, 900, stroke=engine.GOLD, lw=40, a=0.8 * (1 - abs(p - 0.5) * 1.6)); cv.c.restore()
    astronaut(cv, 560, 990 + 12 * math.sin(t * 0.8), 0.55, rot=0.3, wave=0.4 + 0.4 * math.sin(t * 2))
    cv.done(); finish(im, arr)
    head(im, d, kl(V, t, "riese"), "RIESIGES LOCH", "du merkst: nichts", subk=kw(V, t, "riese", 0, "nichts"), subcol=GOLD)

def freunde(V, im, d, t, sc):
    lt = t - sc["start"]
    arr = bg("near", t, zoom=1.9); cv = engine.Canvas(arr)
    spaceship(cv, 250, 780, 0.5, t=t)
    red = eio(lt / 2.5); fade = eio((t - V.wt("freunde", 1, "verblasst") + 0.3) / 1.5)
    ph = 2.2 * (1 - math.exp(-lt / 1.4))
    astronaut(cv, 640, 1000, 0.5, rot=0.4, wave=0.5 + 0.5 * math.sin(ph * 3), a=1 - fade * 0.95, tint=(0.9, 0.15, 0.08), tint_k=clamp(red * 0.85))
    cv.line([(340, 790), (620, 970)], engine.CYAN, 3, 0.5, dash=[14, 12])
    cv.done(); finish(im, arr)
    head(im, d, kl(V, t, "freunde"), "EINGEFROREN", "für deine Freunde", subk=kw(V, t, "freunde", 1, "frierst"), subcol=CYAN)

def end(V, im, d, t, sc):
    lt = t - sc["start"]
    arr = bg("far", t, zoom=1.1, exposure=1.1); cv = engine.Canvas(arr)
    astronaut(cv, 380, 1030, 0.45, rot=-0.4 + 0.1 * math.sin(t * 0.5))
    cv.done(); finish(im, arr, 0.75)
    end_cta(V, im, d, t, "DIE GANZE REISE", "Ganzes Video auf YouTube", pill_text="YouTube: astroox", head_word="Reise")

DRAW = dict(hook=hook, klein=klein, riese=riese, freunde=freunde, end=end)
def sfx(V, fx):
    story_sfx(V, fx); fx.drone(0.3, 4.0, 41, 0.09)
    fx.rumble(V.lt("klein"), 3.0, 0.3)
    fx.whoosh(V.wt("riese", 0, "hindurch") - 0.2, 1.2, 0.5)
    for k in range(6): fx.tick(V.lt("freunde") + k * 0.5 * (1.3 ** k), 0.05)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "sl-reise")
