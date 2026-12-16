from kit6 import *

THEMES = {"space": ((5, 5, 20), (25, 25, 60)), "night": ((8, 10, 35), (60, 40, 80))}
STAR_WEIGHT = {"space": 1.0, "night": 1.0}
MUSIC = dict(root=53, bpm=84, seed=1224, minor=False)
def theme_for(V, t): return "night" if V.at(t)["key"] in ("hook", "meet", "end") else "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def bstar(im, d, x, y, k, t, s=1.0):
    soft_glow(d, x, y, 160 * s, (255, 230, 170), k)
    for j in range(4):
        a = j * math.pi / 4; L = (230 if j % 2 == 0 else 120) * s * (1 + 0.05 * math.sin(t * 3 + j))
        d.polygon([(x - L * math.cos(a), y - L * math.sin(a)), (x + 8 * s * math.sin(a), y - 8 * s * math.cos(a)),
                   (x + L * math.cos(a), y + L * math.sin(a)), (x - 8 * s * math.sin(a), y + 8 * s * math.cos(a))], fill=A((255, 245, 215), k))
    paste_c(im, star(int(46 * s), (255, 235, 180)), x, y, k)

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.35)
    bstar(im, d, 540, 720, kin, t); dunes(d, kin, 1100)
    head(im, d, clamp((lt - 0.05) / 0.3), "STERN VON BETHLEHEM", "Was war er wirklich?", subk=kw(V, t, "hook", 0, "Jahrhunderten"))

def kepler(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.lt("kepler", 1)) / 3.0)
    paste_c(im, jup(110, t * 0.05), lerp(260, 470, g), 780, kin)
    paste_c(im, saturn(70, t * 0.05), lerp(820, 630, g), 790, kin)
    if before(V, t, "kepler", 1): head(im, d, kl(V, t, "kepler"), "KEPLERS IDEE", "Johannes Kepler, 1571–1630")
    else: head(im, d, kw(V, t, "kepler", 1, "Jupiter"), "JUPITER + SATURN", "um 7 v. Chr. – mehrmals dicht beieinander", subk=kw(V, t, "kepler", 1, "mehrmals"))

def meet(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio(lt / 3.5)
    bright_point(d, 540 - 140 * (1 - g), 700, 18, kin, (255, 230, 170)); bright_point(d, 540 + 140 * (1 - g), 712, 13, kin, (255, 220, 160))
    dunes(d, kin, 1100)
    if before(V, t, "meet", 1): head(im, d, kl(V, t, "meet"), "SELTENE BEGEGNUNG", "zwei helle Planeten")
    else: head(im, d, kl(V, t, "meet", 1), "EIN ZEICHEN?", "für Sterndeuter damals besonders")

def other(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    if before(V, t, "other", 1):
        comet(d, 640 - 40 * lt, 720 + 10 * lt, 22, -2.6, 420, kin)
        head(im, d, kl(V, t, "other"), "THEORIE 2: KOMET")
    else:
        lt2 = t - V.lt("other", 1); f = eo(clamp((t - V.wt("other", 1, "aufleuchtete")) / 0.6))
        bright_point(d, 540, 760, 6 + 40 * f, 1, (200, 220, 255))
        if f > 0: soft_glow(d, 540, 760, 240 * f, (200, 220, 255), f)
        head(im, d, kw(V, t, "other", 1, "Nova"), "THEORIE 3: NOVA", "ein Stern leuchtet plötzlich auf")

def y2020(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio(lt / 3)
    paste_c(im, jup(70, t * 0.05), 540 - 120 * (1 - g) - 40, 780, kin)
    paste_c(im, saturn(45, t * 0.05), 540 + 120 * (1 - g) + 50, 760, kin)
    if before(V, t, "y2020", 1): head(im, d, kw(V, t, "y2020", 0, "2020"), "DEZEMBER 2020", "der «Weihnachtsstern»", subk=kw(V, t, "y2020", 0, "nah"))
    else: head(im, d, kw(V, t, "y2020", 1, "400"), "ENGSTE SEIT 1623", "fast 400 Jahre")

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    bstar(im, d, 540, 720, kin, t); dunes(d, kin, 1100)
    end_cta(V, im, d, t, "BIS HEUTE OFFEN", "Welche Theorie glaubst du?", "Planeten, Komet oder Nova?", head_word="offen")

DRAW = dict(hook=hook, kepler=kepler, meet=meet, other=other, y2020=y2020, end=end)
def sfx(V, fx):
    story_sfx(V, fx); fx.chime(0.3, (1568, 2093, 2637), 0.08, 0.06)
    fx.ding(V.wt("other", 1, "aufleuchtete"), 2093, 0.1); fx.whoosh(V.lt("other") + 0.1, 1.0, 0.25)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "bethlehem")
