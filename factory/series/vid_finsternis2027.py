from kit6 import *

THEMES = {"space": ((5, 5, 20), (25, 25, 60)), "sky": ((40, 110, 200), (150, 200, 240)), "dim": ((15, 25, 60), (60, 80, 120))}
STAR_WEIGHT = {"space": 1.0, "dim": 0.3}
MUSIC = dict(root=55, bpm=100, seed=2027, minor=False)
def theme_for(V, t):
    k = V.at(t)["key"]
    return "sky" if k in ("hook", "what", "end") else ("dim" if k == "time" else "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def swiss(d, cx, cy, s, k):
    d.rectangle([cx - 50 * s, cy - 50 * s, cx + 50 * s, cy + 50 * s], fill=A((220, 30, 40), k))
    d.rectangle([cx - 12 * s, cy - 32 * s, cx + 12 * s, cy + 32 * s], fill=A(WHITE, k)); d.rectangle([cx - 32 * s, cy - 12 * s, cx + 32 * s, cy + 12 * s], fill=A(WHITE, k))

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.35)
    date_card(d, 540, 820, kin, "MONTAG", "2. AUG", 1.15)
    head(im, d, clamp((lt - 0.05) / 0.3), "2. AUGUST 2027", "trag ihn dir ein!", subcol=(25, 45, 95), subk=kw(V, t, "hook", 0, "Montag"))

def what(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    eclipse_sun(im, d, 540, 800, 170, 0.55 * eio(lt / 3), kin, t)
    if before(V, t, "what", 1): head(im, d, kw(V, t, "what", 0, "Mond"), "SONNENFINSTERNIS", "am Vormittag", subcol=(25, 45, 95))
    else:
        swiss(d, 860, 1020, 1.0, kl(V, t, "what", 1))
        head(im, d, kl(V, t, "what", 1), "AUCH BEI UNS", "sichtbar in der Schweiz", subcol=(25, 45, 95))

def time_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    t2 = V.lt("time", 1)
    cov = 0.1 if t < t2 else 0.1 + 0.45 * eio((t - t2) / 2)
    eclipse_sun(im, d, 540, 800, 170, cov, kin, t)
    if t < t2: head(im, d, kw(V, t, "time", 0, "10"), "AB 10:04 UHR", "Beginn in Zürich")
    else: head(im, d, kw(V, t, "time", 1, "Hälfte"), "55 % BEDECKT", "Höhepunkt in Zürich: 11:08 Uhr", subk=kw(V, t, "time", 1, "11"))

def total(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    eclipse_sun(im, d, 540, 800, 170, 1.0, kin, t, corona=True)
    if before(V, t, "total", 1): head(im, d, kw(V, t, "total", 0, "dunkel"), "TOTAL!", "Spanien · Nordafrika")
    else: head(im, d, kw(V, t, "total", 1, "6"), "6 MIN 23 S", "Totalität in Ägypten")

def record(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    eclipse_sun(im, d, 540, 820, 150, 1.0, kin, t, corona=True)
    head(im, d, kl(V, t, "record"), "REKORD", "längste Totalität des Jahrhunderts über Land")

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    eclipse_sun(im, d, 540, 760, 140, 0.55, kin, t)
    glasses(d, 540, 1040, 2.2, kin)
    end_cta(V, im, d, t, "NUR MIT SOFI-BRILLE", "Wo schaust du zu?", "Schreib deinen Ort in die Kommentare", head_word="Sonnenfinsternis")

DRAW = dict(hook=hook, what=what, time=time_, total=total, record=record, end=end)
def sfx(V, fx):
    story_sfx(V, fx)
    for k in range(4): fx.tick(V.lt("time") + 0.2 + k * 0.4, 0.05)
    fx.impact(V.wt("total", 0, "dunkel"), 0.4); fx.chime(V.lt("record") + 0.3, (1568, 2093, 2637, 3136), 0.07, 0.07)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "finsternis2027")
