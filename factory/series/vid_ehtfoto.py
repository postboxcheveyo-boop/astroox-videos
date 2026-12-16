import os, sys
"""Story short A for the long video: the first photo of a black hole (EHT, M87*)."""
from kit6 import *

THEMES = {"space": ((5, 5, 20), (25, 20, 50)), "dark": ((0, 0, 0), (8, 5, 14)), "sky": ((40, 70, 120), (110, 150, 200))}
STAR_WEIGHT = {"space": 1.0, "dark": 0.7, "sky": 0.0}
MUSIC = dict(root=50, bpm=88, seed=1219, minor=True)
def theme_for(V, t):
    k = V.at(t)["key"]
    return "sky" if k == "daten" else ("dark" if k in ("hook", "bild", "end") else "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

if not os.path.exists("/home/claude/fx/long/cache/ring_m87.png"):     # cache is not in the repo: build it
    sys.path.insert(0, "/home/claude/fx/long"); import art; art.m87_s()
_ring = Image.open("/home/claude/fx/long/cache/ring_m87.png").convert("RGBA")
def ring(r):
    return _ring.resize((int(2 * r * 520 / 300), int(2 * r * 520 / 300)), Image.BICUBIC)
_rc = {}
def ringc(r):
    if r not in _rc: _rc[r] = ring(r)
    return _rc[r]

def label(d, k):
    txt(d, (540, 1185), "Illustration nach dem EHT-Bild", font=F("bold", 30), fill=A((200, 200, 215), k * 0.8), anchor="mm")

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; k = eo(lt / 0.5)
    paste_c(im, ringc(300), 540, 880, k)
    label(d, k)
    head(im, d, clamp(lt / 0.3), "DAS ERSTE FOTO", "eines Schwarzen Lochs", subk=clamp(lt / 0.3))
    if not before(V, t, "hook", 0, -1.6):
        pill_k(d, 540, 1100, "FAST UNMÖGLICH", F("black", 48), A(RED, kw(V, t, "hook", 0, "unmöglich")), (255, 255, 255, int(255 * kw(V, t, "hook", 0, "unmöglich"))))

def ziel(V, im, d, t, sc):
    lt = t - sc["start"]; k = eo(lt / 0.5)
    paste_c(im, ringc(190), 540, 880, k)
    if before(V, t, "ziel", 1): head(im, d, kl(V, t, "ziel"), "55 MIO. LICHTJAHRE", "entfernt, in der Galaxie M87")
    else: head(im, d, kl(V, t, "ziel", 1), "6,5 MRD. SONNEN", "so schwer ist es", subcol=GOLD)

def erde(V, im, d, t, sc):
    lt = t - sc["start"]; k = eo(lt / 0.5)
    paste_c(im, earthp(300, t * 0.03), 540, 880, k)
    pts = [(-0.55, -0.35), (-0.2, -0.6), (0.3, -0.45), (0.6, -0.1), (0.45, 0.4), (-0.1, 0.5), (-0.6, 0.2), (0.05, 0.85)]
    n = int(clamp((t - V.wt("erde", 0, "8")) / 1.2) * 8 + 0.999) if t > V.wt("erde", 0, "8") - 0.1 else 0
    P = [(540 + 300 * x, 880 + 300 * y) for x, y in pts]
    kn = kl(V, t, "erde", 1)
    for i in range(n):
        for j in range(i):
            d.line([P[i], P[j]], fill=A(CYAN, 0.35 * kn), width=3)
    for i in range(n):
        x, y = P[i]; d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=A(GOLD, 1)); d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=A(WHITE, 1))
    if before(V, t, "erde", 1): head(im, d, kw(V, t, "erde", 0, "8"), "8 TELESKOPE", "auf der ganzen Welt")
    else: head(im, d, kn, "SO GROSS WIE DIE ERDE", "ein riesiges Teleskop", subcol=CYAN)

def daten(V, im, d, t, sc):
    lt = t - sc["start"]; k = eo(lt / 0.5)
    for i in range(6):   # stack of hard drives
        y = 1000 - i * 62
        d.rounded_rectangle([330, y, 750, y + 52], 12, fill=A((60, 64, 78), k), outline=A((150, 155, 170), k), width=3)
        d.ellipse([690, y + 18, 706, y + 34], fill=A(LIME, k))
    ph = clamp((lt - 0.8) / 2.8); x = lerp(-200, 1280, ph); y = lerp(760, 600, ph)
    pl = [(x + 150, y), (x + 120, y - 18), (x - 120, y - 18), (x - 150, y - 50), (x - 170, y - 50), (x - 150, y), (x - 170, y + 6), (x + 120, y + 18)]
    d.polygon(pl, fill=A(WHITE, k)); d.polygon([(x + 10, y - 5), (x - 60, y + 70), (x - 30, y + 70), (x + 40, y)], fill=A((215, 220, 230), k))
    head(im, d, kl(V, t, "daten"), "PER FLUGZEUG", "Festplatten statt Internet", subk=kw(V, t, "daten", 0, "Festplatten"))

def bild(V, im, d, t, sc):
    lt = t - sc["start"]; k = eo(lt / 0.5)
    date_card(d, 540, 700, k * (1 - kw(V, t, "bild", 0, "Bild")), "APRIL", "2019", 0.9)
    kb = kw(V, t, "bild", 0, "Bild", 0.6)
    if kb > 0:
        soft_glow(d, 540, 880, 330, (255, 140, 40), kb * 0.5); paste_c(im, ringc(280), 540, 880, kb); label(d, kb)
    head(im, d, kl(V, t, "bild"), "2 JAHRE SPÄTER", "10. April 2019")

def end(V, im, d, t, sc):
    lt = t - sc["start"]; k = eo(lt / 0.4)
    paste_c(im, ringc(230), 540, 880, k)
    end_cta(V, im, d, t, "SONNTAG, 17 UHR", "Was passiert, wenn du hineinfällst?", pill_text="Erstes langes Video · YouTube", head_word="Sonntag")

DRAW = dict(hook=hook, ziel=ziel, erde=erde, daten=daten, bild=bild, end=end)
def sfx(V, fx):
    story_sfx(V, fx); fx.shutter(0.15, 0.3)
    for i in range(8): fx.pop(V.wt("erde", 0, "8") + i * 0.15, 1200, 0.05)
    fx.whoosh(V.lt("daten") + 0.8, 2.6, 0.35)
    fx.shutter(V.wt("bild", 0, "Bild"), 0.3); fx.chime(V.wt("bild", 0, "Bild") + 0.1)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "ehtfoto")
