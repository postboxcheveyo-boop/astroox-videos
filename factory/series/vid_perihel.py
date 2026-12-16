from kit6 import *

THEMES = {"space": ((5, 5, 20), (25, 25, 60)), "winter": ((90, 140, 200), (210, 225, 240))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=57, bpm=92, seed=303, minor=False)
def theme_for(V, t): return "winter" if V.at(t)["key"] in ("hook", "end") else "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def winter(im, d, t, k):
    paste_c(im, sun(110, t * 0.01), 540, 930, k)
    snow_ground(d, k, 1000)
    rng = random.Random(4)
    for i in range(60):
        x = (rng.uniform(0, 1080) + 30 * math.sin(t + i)) % 1080; y = (rng.uniform(0, 1920) + t * 90 * rng.uniform(0.5, 1.2)) % 1100 + 560
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=A(WHITE, k * 0.8))

ECX, ECY, EA, EB, SF = 540, 820, 380, 300, 120     # orbit ellipse (exaggerated) and sun offset
def orbit_pos(f): a = math.pi * f; return ECX + EA * math.cos(a), ECY + EB * math.sin(a)

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.35)
    winter(im, d, t, kin)
    if before(V, t, "hook", 1): head(im, d, clamp((lt - 0.05) / 0.3), "SONNE AM NÄCHSTEN", "heute Nacht, 3. Januar", subcol=(25, 45, 95))
    else: head(im, d, kl(V, t, "hook", 1), "TROTZDEM WINTER?")

def orbit_diag(im, d, t, k, f):
    pts = [orbit_pos(i / 60 * 2) for i in range(61)]
    d.line(pts, fill=A((255, 255, 255), k * 0.5), width=4)
    paste_c(im, sun(70, t * 0.01), ECX - SF, ECY, k)
    x, y = orbit_pos(f); paste_c(im, earthp(34, t * 0.05), x, y, k)
    return x, y

def orbit(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    x, y = orbit_diag(im, d, t, kin, 1.0)
    if t >= V.lt("orbit", 1): d.line([ECX - SF, ECY, x, y], fill=A(GOLD, kl(V, t, "orbit", 1)), width=6)
    if before(V, t, "orbit", 1): head(im, d, kl(V, t, "orbit"), "KEIN KREIS", "die Erdbahn ist eine Ellipse")
    elif before(V, t, "orbit", 2): head(im, d, kw(V, t, "orbit", 1, "3"), "3:33 UHR", "3. Januar 2027")
    else: head(im, d, kw(V, t, "orbit", 2, "147"), "147 MIO. KM", "kürzester Abstand")

def july(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    f = 1.0 + eio(lt / 2.2)
    x, y = orbit_diag(im, d, t, kin, f)
    d.line([ECX - SF, ECY, x, y], fill=A(ORANGE, kin), width=6)
    if before(V, t, "july", 1): head(im, d, kw(V, t, "july", 0, "152"), "JULI: 152 MIO. KM")
    else: head(im, d, kl(V, t, "july", 1), "5 MIO. KM", "Unterschied")
    txt(d, (540, 1150), "Ellipse übertrieben gezeichnet", font=F("bold", 34), fill=A(WHITE, kin * 0.6), anchor="mm")

def axis(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(170, t * 0.05), 700, 820, kin)
    a = math.radians(23.4)
    d.line([700 - 260 * math.sin(a), 820 - 260 * math.cos(a), 700 + 260 * math.sin(a), 820 + 260 * math.cos(a)], fill=A(WHITE, kin), width=6)
    for j in range(5):
        y = 640 + j * 90; d.line([60, y, 480, y], fill=A(GOLD, kin * 0.8), width=5)
        arrow(d, 400, y, 500, y, A(GOLD, kin * 0.8), 5, 24)
    if before(V, t, "axis", 1): head(im, d, kw(V, t, "axis", 0, "schiefen"), "SCHIEFE ACHSE", "23,4 Grad geneigt")
    else: head(im, d, kl(V, t, "axis", 1), "FLACHES LICHT", "unsere Hälfte ist weggeneigt")

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    winter(im, d, t, kin)
    end_cta(V, im, d, t, "TROTZDEM WINTER", "Heute 17 Uhr: langes Video", pill_text="Schwarzes Loch · auf YouTube", head_word="trotzdem")

DRAW = dict(hook=hook, orbit=orbit, july=july, axis=axis, end=end)
def sfx(V, fx):
    story_sfx(V, fx); fx.ding(V.wt("orbit", 2, "147") + 0.05, 1568, 0.1); fx.whoosh(V.lt("july") + 0.2, 1.2, 0.25)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "perihel")
