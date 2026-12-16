"""Teaser 3 for long video 3: without the Sun the Earth flies away in a straight line."""
from kit6 import *
import sunkit as K

THEMES = {"space": ((3, 3, 12), (14, 10, 30))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=50, bpm=84, seed=2041, minor=True)
def theme_for(V, t): return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def hook(V, im, d, t, sc):
    lt = t - sc["start"]
    arr, cv = K.begin(im, t)
    cv.circle(540, 860, 60, stroke=K.DIM, lw=3, a=0.6, dash=[8, 8])
    K.orbit_release(cv, 540, 860, 250, lt, 2.2, sp=0.9, slow=0.45)
    K.commit(im, arr, cv)
    head(im, d, clamp(lt / 0.3), "ERDE FLIEGT WEG", "über 100'000 km/h", subk=kw(V, t, "hook", 0, "100"), subcol=GOLD)

def hammer(V, im, d, t, sc):
    lt = t - sc["start"]
    arr, cv = K.begin(im, t)
    hx, hy = 540, 860
    k = 1.0
    cv.circle(hx, hy - 150, 40, fill=K.CREAM)
    cv.line([(hx, hy - 110), (hx, hy + 70)], K.CREAM, 20, 1); cv.line([(hx, hy + 70), (hx - 50, hy + 240)], K.CREAM, 18, 1); cv.line([(hx, hy + 70), (hx + 50, hy + 240)], K.CREAM, 18, 1)
    t_rel = V.wt("hammer", 0, "los") + 0.1
    ang = (min(t, t_rel) - sc["start"]) * 5.0
    x0, y0 = hx + 300 * math.cos(ang), hy - 40 + 110 * math.sin(ang)
    if t < t_rel:
        bx, by = x0, y0; cv.line([(hx, hy - 50), (bx, by)], K.WHITE, 4, 1)
    else:
        dt = t - t_rel; vx, vy = -300 * math.sin(ang) * 5.0, 110 * math.cos(ang) * 5.0
        bx, by = x0 + vx * dt * 0.4, y0 + vy * dt * 0.4
        cv.line([(x0, y0), (bx, by)], K.GOLD, 5, 0.7, dash=[14, 10])
    cv.circle(bx, by, 30, fill=(0.6, 0.6, 0.65))
    K.commit(im, arr, cv)
    head(im, d, kl(V, t, "hammer"), "WIE BEIM HAMMERWURF", "loslassen = geradeaus", subk=kw(V, t, "hammer", 0, "geradeaus"))

def mond(V, im, d, t, sc):
    lt = t - sc["start"]
    arr, cv = K.begin(im, t)
    y = 1000 - lt * 30
    cv.line([(540, 1200), (540, y + 60)], K.CYAN, 4, 0.5, dash=[14, 10])
    K.SS.earth(cv, 540, y, 110)
    ma = t * 1.6
    cv.circle(540, y, 230, stroke=K.WHITE, lw=2, a=0.25, dash=[10, 10])
    cv.image(K.SS.moon_s(), 540 + 230 * math.cos(ma), y + 230 * math.sin(ma), 32 / (250 / 1.04))
    K.commit(im, arr, cv)
    head(im, d, kl(V, t, "mond"), "DER MOND BLEIBT", "er fliegt einfach mit", subcol=CYAN)

def proxima(V, im, d, t, sc):
    lt = t - sc["start"]
    arr, cv = K.begin(im, t)
    sx, sy = 640, 700
    cv.glow(sx, sy, 110, (1, 0.6, 0.4), 1); cv.circle(sx, sy, 26, fill=(1, 0.75, 0.6))
    cv.text("PROXIMA CENTAURI", sx, sy - 80, 34, "black", K.WHITE, 1)
    second = not before(V, t, "proxima", 1)
    ph = K.clamp((t - V.lt("proxima", 1)) / 3.5) if second else 0.0
    ex, ey = K.lerp(440, 380, ph), K.lerp(1100, 300, ph)
    cv.line([(440, 1100), (ex, ey)], K.CYAN, 4, 0.6, dash=[14, 10])
    K.SS.earth(cv, ex, ey, 40, dark=0.5)
    if not second: K.SS.counter_box(cv, 540, 1600, "REISEZEIT", "≈ 40'000 JAHRE", wbox=560)
    K.commit(im, arr, cv)
    if not second: head(im, d, kl(V, t, "proxima"), "40'000 JAHRE", "bis zum nächsten Stern", subcol=GOLD)
    else: head(im, d, kl(V, t, "proxima", 1), "EINFACH VORBEI", "kein neuer Stern für uns")

def rogue(V, im, d, t, sc):
    lt = t - sc["start"]
    arr, cv = K.begin(im, t)
    rng = K.np.random.default_rng(12)
    for p in rng.random((12, 4)):
        x = (p[0] * 1080 + lt * (25 + 40 * p[2])) % 1280 - 100
        y = 620 + p[1] * 520; r = 18 + 55 * p[3] ** 2
        cv.circle(x, y, r, fill=(0.12 + 0.1 * p[2], 0.14, 0.2 + 0.1 * p[3]), stroke=(0.5, 0.6, 0.8, 0.5), lw=2)
    K.SS.earth(cv, 540, 880, 80, dark=0.6)
    K.commit(im, arr, cv)
    head(im, d, kl(V, t, "rogue"), "EINZELGÄNGER", "vielleicht Milliarden davon", subk=kw(V, t, "rogue", 0, "Milliarden"), subcol=GOLD)

def end(V, im, d, t, sc):
    arr, cv = K.begin(im, t)
    K.SS.earth(cv, 540, 860, 220, dark=0.6)
    K.commit(im, arr, cv)
    end_cta(V, im, d, t, "UND AUF DER ERDE?", "Ganzes Video auf YouTube", pill_text="YouTube: astroox", head_word="Erde")

DRAW = dict(hook=hook, hammer=hammer, mond=mond, proxima=proxima, rogue=rogue, end=end)
def sfx(V, fx):
    story_sfx(V, fx); fx.drone(0.3, 5.0, 43, 0.08)
    fx.whoosh(1.5, 1.2, 0.2); fx.whoosh(V.wt("hammer", 0, "los"), 1.0, 0.2)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "sonne-flug")
