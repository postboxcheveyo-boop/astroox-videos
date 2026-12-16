from kit6 import *

THEMES = {"space": ((5, 5, 20), (25, 25, 60)), "dark": ((0, 0, 0), (5, 5, 12)), "ice": ((20, 40, 70), (5, 15, 35))}
STAR_WEIGHT = {"space": 1.0, "dark": 1.0, "ice": 0.2}
MUSIC = dict(root=48, bpm=86, seed=820, minor=True)
def theme_for(V, t):
    k = V.at(t)["key"]
    return "dark" if k in ("orbit", "cold") else ("ice" if k == "ocean" else "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def beam(d, x0, y0, x1, y1, k, w=8, col=(255, 240, 180)):
    d.line([x0, y0, x1, y1], fill=A(col, k * 0.35), width=w * 3); d.line([x0, y0, x1, y1], fill=A(WHITE, k), width=w)

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.35)
    off = eio((lt - 1.3) / 0.8)
    paste_c(im, sun(200, t * 0.01), 540, 800, kin * (1 - off))
    d.ellipse([540 - 200, 600, 740, 1000], fill=A((30, 25, 30), kin * off))
    head(im, d, clamp((lt - 0.05) / 0.3), "DIE SONNE GEHT AUS", "und du merkst es 8 Minuten nicht", subk=kw(V, t, "hook", 0, "merkst"))

def light(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.ellipse([60, 690, 260, 890], fill=A((30, 25, 30), kin)); paste_c(im, earthp(60, t * 0.05), 940, 790, kin)
    ph = clamp(lt / 6.0); x0 = lerp(160, 880, ph)
    beam(d, x0, 790, min(880, x0 + 380), 790, kin * (ph < 1))
    rem = max(0, 500 - 500 * ph)
    head(im, d, kl(V, t, "light"), f"{int(rem // 60)}:{int(rem % 60):02d}", "das letzte Licht ist unterwegs")

def orbit(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.ellipse([540 - 90, 790 - 90, 630, 880], fill=A((35, 30, 35), kin))
    d.ellipse([540 - 330, 790 - 160, 870, 950], outline=A(WHITE, kin * 0.3), width=3)
    a = lt * 0.8; paste_c(im, earthp(40, t * 0.05), 540 + 330 * math.cos(a), 790 + 160 * math.sin(a), kin * 0.7)
    if before(V, t, "orbit", 1): head(im, d, kl(V, t, "orbit"), "DUNKEL")
    else: head(im, d, kw(V, t, "orbit", 1, "kreist"), "DIE ERDE KREIST WEITER", "die Schwerkraft bleibt", subk=kw(V, t, "orbit", 1, "Schwerkraft"))

def cold(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio(lt / 4)
    thermometer(d, 540, 640, 1000, 0.75 - 0.6 * g, lerpc(RED, CYAN, g), kin)
    if before(V, t, "cold", 1): head(im, d, kl(V, t, "cold"), "ES WIRD KALT")
    else: head(im, d, kw(V, t, "cold", 1, "Woche"), "NACH 1 WOCHE: FROST", "laut Modellrechnungen")

def ocean(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.rectangle([0, 640, 1080, 700], fill=A((210, 230, 245), kin))
    for j in range(12):
        x = (j * 97 + t * 10) % 1080; d.line([x, 650, x + 60, 690], fill=A(WHITE, kin * 0.5), width=3)
    d.polygon([(380, 1160), (540, 1000), (700, 1160)], fill=A((50, 45, 50), kin))
    if not before(V, t, "ocean", 1):
        k2 = kl(V, t, "ocean", 1)
        soft_glow(d, 540, 990, 90, (255, 150, 60), k2)
        for j in range(14):
            ph = (t * 0.5 + j / 14) % 1; d.ellipse([530 + 30 * math.sin(j + t), 980 - 280 * ph - 6, 542 + 30 * math.sin(j + t), 980 - 280 * ph + 6], fill=A(WHITE, k2 * (1 - ph)))
        head(im, d, k2, "LEBEN IN DER TIEFE", "an heissen Quellen")
    else: head(im, d, kl(V, t, "ocean"), "EIS OBEN", "darunter flüssiges Wasser")

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    paste_c(im, sun(200, t * 0.01), 540, 800, kin)
    end_cta(V, im, d, t, "NOCH MILLIARDEN JAHRE", "Würdest du es merken?", head_word="Milliarden")

DRAW = dict(hook=hook, light=light, orbit=orbit, cold=cold, ocean=ocean, end=end)
def sfx(V, fx):
    story_sfx(V, fx); fx.drone(0.6, 1.5, 55, 0.08)
    for k in range(8): fx.tick(V.lt("light") + k * 0.5, 0.05)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "sonne-aus")
