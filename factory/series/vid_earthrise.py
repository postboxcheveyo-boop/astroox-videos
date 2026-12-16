from kit6 import *

THEMES = {"space": ((3, 3, 10), (15, 15, 35))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=52, bpm=84, seed=1968, minor=False)
def theme_for(V, t): return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def rise_scene(im, d, t, k, g):
    paste_c(im, earthp(110, 0.3 + t * 0.01), 620, lerp(1150, 900, g), k)
    moon_horizon(d, k, 1080)

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.35)
    rise_scene(im, d, t, kin, eio(lt / 4))
    head(im, d, clamp((lt - 0.05) / 0.3), "HEILIGABEND", "24. Dezember 1968", subk=kw(V, t, "hook", 0, "1968"))

def apollo(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    y = 1150 - 230 * eio((lt - 0.8) / 3)
    smoke(d, 540, 1060, t, kin, 1.2); rocket(d, 540, y, 1.6, kin, flame=1.0, t=t)
    head(im, d, kl(V, t, "apollo"), "APOLLO 8", "3 Astronauten, erste Menschen zum Mond", subk=kw(V, t, "apollo", 0, "erste"))

def orbit(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, moon(200, t * 0.04), 540, 800, kin)
    a = lt * 1.3
    x, y = 540 + 290 * math.cos(a), 800 + 90 * math.sin(a)
    if math.sin(a) > -0.2 or True:
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=A(WHITE, kin)); soft_glow(d, x, y, 30, (255, 255, 255), kin * 0.6)
    if before(V, t, "orbit", 1): head(im, d, kl(V, t, "orbit"), "UM DEN MOND", "an Heiligabend 1968")
    else: head(im, d, kw(V, t, "orbit", 1, "Rückseite"), "DIE RÜCKSEITE", "zum ersten Mal mit eigenen Augen")

def rise(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    rise_scene(im, d, t, kin, eio(lt / 3.5))
    if before(V, t, "rise", 1): head(im, d, kw(V, t, "rise", 0, "Erde"), "EARTHRISE", "Erdaufgang über dem Mond")
    else:
        kc = kl(V, t, "rise", 1)
        for (x, y, sx, sy) in ((330, 700, 1, 1), (910, 700, -1, 1), (330, 1110, 1, -1), (910, 1110, -1, -1)):
            d.line([x, y, x + 70 * sx, y], fill=A(WHITE, kc), width=8); d.line([x, y, x, y + 70 * sy], fill=A(WHITE, kc), width=8)
        fl = clamp((t - V.wt("rise", 1, "Kamera") - 0.2) / 0.25)
        if 0 < fl < 1: d.rectangle([0, 0, 1080, 1920], fill=(255, 255, 255, int(200 * (1 - fl))))
        head(im, d, kc, "KLICK!", "Foto: Astronaut Bill Anders")

def blue(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.6)
    paste_c(im, earthp(int(150 + 40 * eio(lt / 3)), t * 0.02), 540, 800, kin)
    head(im, d, kw(V, t, "blue", 0, "Planeten"), "UNSER PLANET", "eine kleine blaue Kugel im All", subk=kw(V, t, "blue", 0, "Kugel"))

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    rise_scene(im, d, t, kin, 1.0)
    end_cta(V, im, d, t, "EARTHRISE", "Frohe Weihnachten!", "von astroox – folge für mehr", head_word="berühmtesten")

DRAW = dict(hook=hook, apollo=apollo, orbit=orbit, rise=rise, blue=blue, end=end)
def sfx(V, fx):
    story_sfx(V, fx); fx.rumble(V.lt("apollo") + 0.2, 2.5, 0.3)
    fx.shutter(V.wt("rise", 1, "Kamera") + 0.2, 0.3); fx.chime(V.lt("blue") + 0.3, (1568, 2093, 2637), 0.08, 0.06)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "earthrise")
