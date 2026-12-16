"""Teaser 2 for long video 3: the planets vanish from the sky one after another."""
from kit6 import *
import sunkit as K

THEMES = {"space": ((3, 3, 12), (14, 10, 30)), "night": ((2, 4, 14), (10, 14, 30))}
STAR_WEIGHT = {"space": 1.0, "night": 1.0}
MUSIC = dict(root=48, bpm=80, seed=2032, minor=True)
def theme_for(V, t): return "night"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

POS = [("Venus", 230, 700, 42), ("Mars", 420, 950, 36), ("Jupiter", 690, 680, 64), ("Saturn", 870, 930, 50), ("Neptun", 560, 1090, 34)]
def gone_at(V):
    return {"Venus": V.wt("venus", 0, "weg"), "Mars": V.wt("venus", 0, "weg") + 0.4, "Jupiter": V.lt("jupiter", 0) + 2.2,
            "Saturn": V.lt("saturn", 0) + 2.2, "Neptun": V.lt("neptun", 0) + 2.6}

def sky(V, im, t, show_counter=None, big=None):
    arr, cv = K.begin(im, t)
    K.SS.night_sky(cv, 0.7, seed=7, n=500, ymax=1500)
    g = gone_at(V)
    for nm, x, y, r in POS:
        a = 1 - K.clamp((t - g[nm]) / 0.8)
        if big == nm: r *= 1.8
        K.planet(cv, nm, x, y, r, a)
        cv.text(nm.upper(), x, y + r + 40, 32, "black", K.WHITE, 0.3 + 0.7 * a)
    if show_counter: K.SS.counter_box(cv, 540, 1600, "NACH DEM DUNKELWERDEN", show_counter, wbox=560)
    K.commit(im, arr, cv)

def hook(V, im, d, t, sc):
    sky(V, im, t)
    head(im, d, clamp((t - sc["start"]) / 0.3), "PLANETEN WEG", "einer nach dem anderen", subk=kw(V, t, "hook", 0, "einer"))

def warum(V, im, d, t, sc):
    lt = t - sc["start"]
    arr, cv = K.begin(im, t)
    K.SS.sun(cv, 260, 700, 140)
    for j in range(6):
        ph = (t * 0.6 + j / 6) % 1
        cv.circle(K.lerp(420, 740, ph), K.lerp(740, 960, ph), 5, fill=(1, 0.95, 0.7), a=0.8)
    K.planet(cv, "Jupiter", 810, 1000, 85)
    K.commit(im, arr, cv)
    head(im, d, kl(V, t, "warum"), "SIE SPIEGELN NUR", "das Licht der Sonne", subk=kw(V, t, "warum", 0, "spiegeln"))

def mk(key, title, sub, counter, big):
    def f(V, im, d, t, sc):
        sky(V, im, t, counter, big)
        head(im, d, kl(V, t, key), title, sub, subcol=GOLD)
    return f

def sterne(V, im, d, t, sc):
    arr, cv = K.begin(im, t)
    K.SS.night_sky(cv, 1.0, seed=7, n=900, ymax=1600)
    K.commit(im, arr, cv)
    head(im, d, kl(V, t, "sterne"), "NUR NOCH STERNE", "die leuchten selbst", subcol=CYAN)

def end(V, im, d, t, sc):
    arr, cv = K.begin(im, t)
    K.SS.night_sky(cv, 1.0, seed=7, n=900, ymax=1600)
    K.commit(im, arr, cv)
    end_cta(V, im, d, t, "DIE GANZE GESCHICHTE", "Ganzes Video auf YouTube", pill_text="YouTube: astroox", head_word="Geschichte")

DRAW = dict(hook=hook, warum=warum, venus=mk("venus", "VENUS + MARS", "nach wenigen Minuten", "≈ 10 Min.", "Venus"),
            jupiter=mk("jupiter", "JUPITER", "über 1 Stunde", "> 1 Std.", "Jupiter"),
            saturn=mk("saturn", "SATURN", "etwa 2,5 Stunden", "≈ 2,5 Std.", "Saturn"),
            neptun=mk("neptun", "NEPTUN", "rund 8 Stunden", "≈ 8 Std.", "Neptun"), sterne=sterne, end=end)
def sfx(V, fx):
    story_sfx(V, fx); fx.drone(0.3, 5.0, 38, 0.08)
    for k, w in gone_at(V).items(): fx.ding(w, 880, 0.08, 0.6)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "sonne-planeten")
