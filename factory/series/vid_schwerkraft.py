from kit4 import *

THEMES = {"space": ((6, 6, 20), (28, 24, 58)), "sea": ((30, 80, 140), (80, 150, 200)), "alp": ((60, 110, 180), (160, 200, 235)), "desk": ((50, 40, 35), (90, 75, 65))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=51, bpm=92, seed=391, minor=False)
def theme_for(V, t): return {"tides": "sea", "mountain": "alp", "time": "alp", "weak": "desk"}.get(V.at(t)["key"], "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def apple(d, x, y, r, k):
    d.ellipse([x - r, y - r, x + r, y + r], fill=A((220, 40, 40), k))
    d.line([x, y - r, x + 4, y - r - 16], fill=A((90, 60, 30), k), width=5)
    d.ellipse([x + 4, y - r - 16, x + 26, y - r - 4], fill=A((80, 170, 60), k))

def hook(V, im, d, t, sc):
    def sp(im, d, t, x, y, k):
        paste_c(im, earthp(150, t * 0.05), x, y + 60, k)
        ph = (t * 0.6) % 1
        apple(d, x, y - 260 + 120 * ph ** 2, 30, k)
    draw_hook_common(V, im, d, t, sc, "SCHWERKRAFT", sp)

def moon_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, moon(160, 0.1), 270, 760, kin)
    paste_c(im, earthp(160, t * 0.05), 810, 760, kin)
    km = clamp((t - V.wt("moon", 0, "Sechstel") + 0.2) / 0.5)
    scale_bathroom(d, 270, 1010, 1.2, kin, "10 kg" if km > 0.5 else "")
    scale_bathroom(d, 810, 1010, 1.2, kin, "60 kg")
    pop_text(im, "NUR 1/6", F("black", 150), CREAM, 540, 345, km)
    txt(d, (540, 455), "deines Gewichts auf dem Mond", font=F("black", 48), fill=A(ORANGE, km), anchor="mm")

def jupiter(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, jup(220, t * 0.05), 540, 720, kin)
    kj = clamp((t - V.wt("jupiter", 0, "25") + 0.2) / 0.5)
    scale_bathroom(d, 540, 1040, 1.4, kin, "150 kg" if kj > 0.5 else "60 kg")
    pop_text(im, "2,5× SO SCHWER", F("black", 110), CREAM, 540, 345, kj)

def iss_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(230, t * 0.03), 540, 820, kin)
    a = t * 0.7
    x, y = 540 + 330 * math.cos(a), 820 + 330 * math.sin(a)
    d.ellipse([210, 490, 870, 1150], outline=A(WHITE, kin * 0.25), width=3)
    iss(im, x, y, 0.3, kin)
    pop_text(im, "~90 % SCHWERKRAFT", F("black", 96), CREAM, 540, 345, clamp((t - V.wt("iss", 0, "fast")) / 0.35))
    txt(d, (540, 455), "sie fallen ständig um die Erde", font=F("black", 48), fill=A(ORANGE, clamp((t - V.wt("iss", 0, "fallen")) / 0.4)), anchor="mm")

def tides(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    h = 60 * math.sin(t * 1.2)
    d.polygon([(0, 900 + h)] + [(x, 900 + h + 14 * math.sin(x / 50 + t * 3)) for x in range(0, W + 1, 30)] + [(W, 1250), (0, 1250)], fill=A((30, 90, 160), kin))
    d.polygon([(0, 960), (400, 900), (700, 1250), (0, 1250)], fill=A((220, 200, 150), kin))
    paste_c(im, moon(60, 0.1), 860, 560, kin)
    pop_text(im, "EBBE & FLUT", F("black", 130), CREAM, 540, 345, clamp((t - V.wt("tides", 0, "Ebbe")) / 0.35))
    txt(d, (540, 455), "dank der Schwerkraft des Mondes", font=F("black", 46), fill=A(WHITE, kin), anchor="mm")

def mountain(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.polygon([(100, 1000), (520, 560), (940, 1000)], fill=A((110, 120, 140), kin))
    d.polygon([(450, 650), (520, 560), (590, 650), (550, 640), (520, 670), (490, 640)], fill=A(WHITE, kin))
    stick(d, 520, 580, 0, (20, 20, 30), kin, scale=0.4)
    stick(d, 180, 1000, 0, (20, 20, 30), kin, scale=0.4)
    kb = clamp((t - V.wt("mountain", 0, "winziges") + 0.2) / 0.5)
    txt(d, (520, 520), "60,0 kg" if kb < 0.5 else "59,8 kg", font=F("black", 40), fill=A(LIME, kin), anchor="mm")
    txt(d, (200, 1045), "60,0 kg", font=F("black", 40), fill=A(LIME, kin), anchor="mm")
    pop_text(im, "EIN BISSCHEN LEICHTER", F("black", 84), CREAM, 540, 345, kb)

def time_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.polygon([(500, 1000), (820, 560), (1080, 1000)], fill=A((110, 120, 140), kin))
    clock(d, 830, 660, 70, kin, t, 1.0)
    clock(d, 230, 880, 70, kin, t, 0.6 + 0.4 * (1 - clamp((t - V.wt("time", 0, "langsamer")) / 0.5)))
    pop_text(im, "ZEIT VERLANGSAMT", F("black", 96), CREAM, 540, 345, clamp((t - V.wt("time", 0, "verlangsamt")) / 0.35))
    txt(d, (230, 990), "langsamer", font=F("black", 40), fill=A(ORANGE, clamp((t - V.wt("time", 0, "langsamer")) / 0.4)), anchor="mm")

def weak(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    km = clamp((t - V.wt("weak", 0, "Magnet") + 0.2) / 0.5)
    magnet(d, 540, 600, 1.8, km)
    up = eio((t - V.wt("weak", 0, "hebt") + 0.1) / 0.6)
    paperclip(d, 540, lerp(980, 840, up), 1.4, kin)
    d.rectangle([140, 1060, 940, 1090], fill=A((120, 90, 60), kin))
    pop_text(im, "DIE SCHWÄCHSTE KRAFT", F("black", 86), CREAM, 540, 345, clamp((t - V.wt("weak", 0, "schwächste")) / 0.35))

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: (paste_c(im, earthp(130, t * 0.05), x, y + 40, k), apple(d, x, y - 200 + 100 * ((t * 0.6) % 1) ** 2, 26, k)))

DRAW = dict(hook=hook, moon=moon_, jupiter=jupiter, iss=iss_, tides=tides, mountain=mountain, time=time_, weak=weak, outro=outro)

def sfx(V, fx):
    fx.whistle_down(V.wt("moon", 0, "Sechstel") - 0.3, 0.8, 0.05)
    fx.impact(V.wt("jupiter", 0, "25"), 0.4)
    fx.whoosh(V.lt("iss") + 0.2, 1.4, 0.12)
    fx.drone(V.lt("tides"), 2.5, 70, 0.04)
    fx.ding(V.wt("mountain", 0, "winziges"), 1760, 0.1)
    for k in range(6): fx.tick(V.lt("time") + 0.3 + k * 0.5, 0.04)
    fx.pop(V.wt("weak", 0, "hebt"), 1200, 0.2)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "schwerkraft")
