"""Factory test: sonne-820 with Oxi."""
from kit6 import *
import sunkit as K

THEMES = {"space": ((3, 3, 12), (14, 10, 30)), "dark": ((0, 0, 0), (6, 4, 12))}
STAR_WEIGHT = {"space": 1.0, "dark": 0.9}
MUSIC = dict(root=50, bpm=84, seed=2031, minor=True)
def theme_for(V, t): return "dark" if V.at(t)["key"] in ("dunkel", "end") else "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def hook(V, im, d, t, sc):
    lt = t - sc["start"]
    arr, cv = K.begin(im, t)
    tg = V.wt("hook", 0, "verschwindet") + 0.2
    if t < tg:
        K.SS.sun(cv, 540, 860, 250, eo(lt / 0.4))
    else:
        f = K.clamp((t - tg) / 0.7)
        cv.circle(540, 860, 250 + 300 * f, stroke=(1, 0.9, 0.7), lw=12 * (1 - f) + 1, a=1 - f)
        cv.glow(540, 860, 300, (1, 0.8, 0.5), 0.7 * (1 - f))
        cv.circle(540, 860, 250, stroke=K.DIM, lw=4, a=0.6 * K.clamp((t - tg - 0.5) / 0.5), dash=[14, 12])
    K.commit(im, arr, cv)
    head(im, d, clamp(lt / 0.3), "SONNE WEG", "und 8 Minuten lang: nichts", subk=kw(V, t, "hook", 0, "nichts"))

def licht(V, im, d, t, sc):
    lt = t - sc["start"]; dur = sc["end"] - sc["start"]
    arr, cv = K.begin(im, t)
    cv.circle(540, 650, 90, stroke=K.DIM, lw=4, a=0.6, dash=[12, 10])
    K.SS.earth(cv, 540, 1080, 75)
    for j in range(24):   # last light still streaming towards Earth
        ph = (t * 0.35 + j / 24) % 1
        y = K.lerp(760, 1000, ph)
        if y < 760 + lt * 30: continue
        cv.circle(540 + 18 * math.sin(j * 1.9), y, 4, fill=(1, 0.95, 0.7), a=0.8)
    K.SS.counter_box(cv, 540, 1600, "LETZTES LICHT UNTERWEGS", K.mmss(min(500, lt / dur * 500)), wbox=560)
    K.commit(im, arr, cv)
    head(im, d, kl(V, t, "licht"), "8:20", "so lange reist das Licht")

def schwer(V, im, d, t, sc):
    lt = t - sc["start"]
    arr, cv = K.begin(im, t)
    K.SS.earth(cv, 540, 1090, 65)
    ph = (lt / 3.2) % 1
    y = K.lerp(640, 1020, ph)
    for j in range(5):
        rr = (ph * 450 - j * 45)
        if rr > 0:
            c = cv.c; c.save(); c.translate(540, 640); c.scale(1, 0.85)
            cv.circle(0, 0, rr, stroke=(0.5, 0.75, 1), lw=5, a=0.6 * (1 - j / 5) * (1 - ph)); c.restore()
    cv.glow(540, y, 40, (1, 1, 0.8), 1); cv.circle(540, y, 8, fill=K.WHITE)
    cv.text("LICHT", 640, y, 34, "black", K.GOLD, 1, anchor="l")
    cv.text("SCHWERKRAFT", 540, 600, 34, "black", K.CYAN, 1)
    K.commit(im, arr, cv)
    if before(V, t, "schwer", 1): head(im, d, kl(V, t, "schwer"), "GLEICH SCHNELL", "Schwerkraft = Lichtgeschwindigkeit", subcol=CYAN)
    else: head(im, d, kl(V, t, "schwer", 1), "2017 GEMESSEN", "Einstein hatte recht", subcol=GOLD)

def kreis(V, im, d, t, sc):
    lt = t - sc["start"]
    arr, cv = K.begin(im, t)
    cv.circle(540, 860, 250, stroke=K.WHITE, lw=3, a=0.35, dash=[14, 12])
    cv.circle(540, 860, 70, stroke=K.DIM, lw=3, a=0.6, dash=[8, 8])
    cv.text("?", 540, 860, 90, "black", K.DIM, 1)
    a = t * 0.55
    K.SS.earth(cv, 540 + 250 * math.cos(a), 860 + 250 * math.sin(a), 50)
    K.commit(im, arr, cv)
    head(im, d, kl(V, t, "kreis"), "KREISEN UM NICHTS", "8 Minuten lang", subk=kw(V, t, "kreis", 0, "Punkt"))

def dunkel(V, im, d, t, sc):
    lt = t - sc["start"]
    arr, cv = K.begin(im, t)
    k = eio((t - V.wt("dunkel", 0, "Licht") - 0.1) / 0.5)
    cv.image(K.SS.art.earth_s(), 540, 860, 260 / K.SS.EARTH_R)
    cv.glow(420, 780, 240, (1, 0.9, 0.6), 0.25 * (1 - k))
    cv.circle(540, 860, 264, fill=(0, 0, 0.02), a=0.9 * k)
    K.commit(im, arr, cv)
    head(im, d, kw(V, t, "dunkel", 0, "Licht"), "LICHT AUS", "auf einen Schlag", subcol=RED)

def end(V, im, d, t, sc):
    arr, cv = K.begin(im, t)
    cv.image(K.SS.art.earth_s(), 540, 860, 250 / K.SS.EARTH_R)
    cv.circle(540, 860, 254, fill=(0, 0, 0.02), a=0.8)
    K.commit(im, arr, cv)
    end_cta(V, im, d, t, "WAS DANACH PASSIERT", "Ganzes Video auf YouTube", pill_text="YouTube: astroox", head_word="danach")

DRAW = dict(hook=hook, licht=licht, schwer=schwer, kreis=kreis, dunkel=dunkel, end=end)
def sfx(V, fx):
    story_sfx(V, fx); fx.drone(0.3, 5.0, 41, 0.09)
    for k in range(10): fx.tick(V.lt("licht") + k * 0.5, 0.05)
    fx.impact(V.wt("dunkel", 0, "Licht"), 0.7)

from oxi import oxi
def post(V, im, t, i):
    return oxi(im, V, t, x=860, y=1020, s=0.55)  # factory example; planned videos use oxi_scene()
