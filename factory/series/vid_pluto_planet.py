from kit6 import *

THEMES = {"space": ((5, 5, 20), (25, 25, 60))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=55, bpm=96, seed=76, minor=False)
def theme_for(V, t): return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.35)
    paste_c(im, pluto(220, 0.03 * math.sin(t * 0.4)), 540, 800, kin)
    late = t > V.wt("hook", 0, "Dann")
    stamp(im, "AUS!", RED, 540, 800, clamp((t - V.wt("hook", 0, "Dann")) / 0.4))
    head(im, d, clamp((lt - 0.05) / 0.3), "76 JAHRE PLANET", "1930 – 2006")

def found(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cols = [(170, 160, 150), (230, 200, 140), (60, 130, 220), (220, 100, 60), (230, 190, 150), (220, 200, 150), (150, 220, 230), (70, 110, 230), (200, 160, 130)]
    sizes = [14, 24, 25, 18, 70, 60, 40, 39, 10]
    x = 70
    for i, (c, s) in enumerate(zip(cols, sizes)):
        ki = kin * clamp((lt - i * 0.12) / 0.3); r = s * 0.9
        d.ellipse([x, 820 - r, x + 2 * r, 820 + r], fill=A(c, ki)); x += 2 * r + 22
    if before(V, t, "found", 1): head(im, d, kw(V, t, "found", 0, "1930"), "1930", "Pluto wird entdeckt")
    else:
        txt(d, (x - 30, 900), "Nr. 9", font=F("black", 46), fill=A(GOLD, kl(V, t, "found", 1)), anchor="mm")
        head(im, d, kl(V, t, "found", 1), "PLANET NR. 9")

def small(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, moon(220, 0.1), 340, 800, kin); paste_c(im, pluto(150, 0.0), 800, 820, kin)
    txt(d, (340, 1070), "Mond 3'474 km", font=F("black", 40), fill=A(WHITE, kin), anchor="mm"); txt(d, (800, 1070), "Pluto 2'377 km", font=F("black", 40), fill=A(WHITE, kin), anchor="mm")
    head(im, d, kw(V, t, "small", 0, "kleiner"), "KLEINER ALS DER MOND")

def rule(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    items = [("kreist um die Sonne", True), ("ist rund", True), ("Bahn freigeräumt", False)]
    for i, (lab, ok) in enumerate(items):
        ki = kin * clamp((lt - 0.4 - i * 0.5) / 0.3) if ok else kl(V, t, "rule", 1, 0.3, 0.6)
        check_row(d, 150, 680 + i * 150, lab, ok, ki)
    if before(V, t, "rule", 1): head(im, d, kw(V, t, "rule", 0, "2006"), "2006: 3 REGELN")
    else: head(im, d, kl(V, t, "rule", 1), "NUR 2 VON 3", "Pluto teilt seine Bahn")

def nh(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, pluto(int(160 + 60 * eio(lt / 3)), 0.0), 540, 800, kin)
    if before(V, t, "nh", 1): head(im, d, kl(V, t, "nh"), "ZWERGPLANET")
    else: head(im, d, kw(V, t, "nh", 1, "2015"), "2015: EIN HERZ!", "entdeckt von einer Raumsonde")

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    paste_c(im, pluto(220, 0.03 * math.sin(t * 0.4)), 540, 800, kin)
    end_cta(V, im, d, t, "PLANET ODER NICHT?", "Was meinst du?", "Planet oder nicht? Kommentiere!", head_word="Pluto")

DRAW = dict(hook=hook, found=found, small=small, rule=rule, nh=nh, end=end)
def sfx(V, fx): story_sfx(V, fx); fx.buzzer(V.wt("hook", 0, "Dann") + 0.1, 0.06); fx.buzzer(V.lt("rule", 1) + 0.6, 0.05)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "pluto-planet")
