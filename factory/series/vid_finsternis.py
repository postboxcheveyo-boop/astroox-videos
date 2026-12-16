from kit4 import *

THEMES = {"space": ((6, 6, 18), (30, 25, 50)), "day": ((70, 120, 190), (150, 190, 230)), "dusk": ((10, 15, 40), (40, 40, 80)), "red": ((20, 5, 10), (70, 20, 20))}
STAR_WEIGHT = {"space": 1.0, "dusk": 0.8, "red": 0.8}
MUSIC = dict(root=48, bpm=86, seed=321)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"cold": "dusk", "animals": "dusk", "red": "red", "eyes": "day"}.get(k, "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def eclipse(im, d, cx, cy, r, k, cover=1.0, t=0.0):
    paste_c(im, sun(r, t * 0.02, glow=int(r * 0.9)), cx, cy, k)
    if cover >= 0.97:
        soft_glow(d, cx, cy, r * 1.05, (240, 240, 255), k * 0.9, spread=2.2)
    off = (1 - cover) * r * 2.2
    d.ellipse([cx - r * 1.01 + off, cy - r * 1.01, cx + r * 1.01 + off, cy + r * 1.01], fill=A((8, 8, 14), k))

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "FINSTERNIS", lambda im, d, t, x, y, k: eclipse(im, d, x, y, 150, k, 1.0, t))

def ratio(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sun(150, t * 0.02), 880, 760, kin)
    paste_c(im, moon(24, 0.1), 420, 760, kin)
    paste_c(im, earthp(30, t * 0.05), 120, 760, kin)
    km = clamp((t - V.wt("ratio", 0, "weiter") + 0.3) / 0.6)
    if km:
        d.polygon([(130, 760), (880, 610), (880, 910)], fill=A((255, 240, 180), km * 0.1))
        d.line([130, 760, 880, 610], fill=A(GOLD, km * 0.6), width=3); d.line([130, 760, 880, 910], fill=A(GOLD, km * 0.6), width=3)
    pop_text(im, "400× GRÖSSER", F("black", 110), CREAM, 540, 345, clamp((t - V.wt("ratio", 0, "400")) / 0.35))
    txt(d, (540, 455), "und 400× weiter weg", font=F("black", 56), fill=A(ORANGE, km), anchor="mm")

def dur(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    eclipse(im, d, 540, 760, 180, kin, 1.0, t)
    g = eio((t - V.wt("dur", 0, "75") + 0.5) / 1.2)
    pop_text(im, "MAX. 7,5 MINUTEN", F("black", 96), CREAM, 540, 345, clamp((t - V.wt("dur", 0, "höchstens")) / 0.35))
    m = 7.5 * g
    txt(d, (540, 1060), f"{int(m)}:{int((m % 1) * 60):02d}", font=F("black", 90), fill=A(GOLD, g), anchor="mm")

def cold(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    eclipse(im, d, 800, 660, 90, kin, 0.95 + 0.05 * clamp(lt / 2), t)
    thermometer(d, 220, 520, 1000, lerp(0.75, 0.45, eio((t - V.wt("cold", 0, "kälter") + 0.5) / 1.0)), CYAN, kin)
    mountains(d, kin)
    pop_text(im, "MEHRERE GRAD", F("black", 104), CREAM, 600, 345, clamp((t - V.wt("cold", 0, "Grad")) / 0.35))
    txt(d, (600, 455), "kälter", font=F("black", 60), fill=A(CYAN, clamp((t - V.wt("cold", 0, "kälter")) / 0.4)), anchor="mm")

def animals(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    eclipse(im, d, 780, 520, 80, kin, 1.0, t)
    ground_line(d, kin, 1000, col=(15, 25, 20))
    # sleepy cow-ish shape and birds going home
    d.ellipse([200, 860, 420, 960], fill=A((60, 55, 50), kin)); d.ellipse([390, 840, 470, 900], fill=A((60, 55, 50), kin))
    for x in (230, 270, 360, 390): d.rectangle([x, 940, x + 14, 1000], fill=A((60, 55, 50), kin))
    kz = clamp((t - V.wt("animals", 0, "Nacht") + 0.2) / 0.4)
    for j in range(3):
        u = (t * 0.6 + j * 0.33) % 1
        txt(d, (470 + 40 * u + j * 10, 820 - 120 * u), "z", font=F("black", 40 + j * 10), fill=A(WHITE, kz * (1 - u)), anchor="mm")
    for j in range(4): bird(d, 600 + j * 80 + 30 * math.sin(t + j), 700 + j * 30, 0.6, kin, t + j, col=(20, 20, 30))
    pop_text(im, "ALS WÄRE ES NACHT", F("black", 90), CREAM, 540, 345, kz)

def red(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kr = eio((t - V.wt("red", 0, "blutrot") + 0.6) / 1.0)
    paste_c(im, moon(200, 0.1), 540, 740, kin)
    if kr > 0:
        d.ellipse([340, 540, 740, 940], fill=A((170, 40, 20), kr * 0.65))
        soft_glow(d, 540, 740, 200, (200, 60, 30), kr * 0.4, spread=1.6)
    pop_text(im, "BLUTMOND", F("black", 140), (255, 120, 100), 540, 345, clamp((t - V.wt("red", 0, "blutrot")) / 0.35))

def eyes(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sun(110, t * 0.02), 800, 540, kin)
    kg = clamp((t - V.wt("eyes", 0, "Schutzbrille") + 0.2) / 0.4)
    glasses(d, 420, 780, 2.4, kg)
    stamp(im, "NIE OHNE BRILLE!", RED, 540, 1000, clamp((t - V.wt("eyes", 0, "nie")) / 0.35), rot=-5, size=76)
    pop_text(im, "AUGEN SCHÜTZEN", F("black", 104), CREAM, 540, 345, clamp((t - V.wt("eyes", 0, "Schau")) / 0.35))

def future(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("future", 0, "Zukunft") + 0.5) / 2.0)
    paste_c(im, sun(170, t * 0.02), 540, 760, kin)
    r = int(lerp(175, 120, g))
    d.ellipse([540 - r, 760 - r, 540 + r, 760 + r], fill=A((8, 8, 14), kin))
    pop_text(im, "KEINE TOTALE MEHR", F("black", 90), CREAM, 540, 345, clamp((t - V.wt("future", 0, "keine")) / 0.35))
    txt(d, (540, 455), "der Mond entfernt sich", font=F("black", 50), fill=A(ORANGE, kin), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: eclipse(im, d, x, y, 120, k, 1.0, t))

DRAW = dict(hook=hook, ratio=ratio, dur=dur, cold=cold, animals=animals, red=red, eyes=eyes, future=future, outro=outro)

def sfx(V, fx):
    fx.ding(V.wt("ratio", 0, "400"), 1568, 0.1); fx.chime(V.wt("ratio", 0, "weiter"), (1319, 1760, 2093), 0.07, 0.07)
    for k in range(10): fx.tick(V.wt("dur", 0, "75") - 0.5 + k * 0.12, 0.04)
    fx.whistle_down(V.wt("cold", 0, "kälter") - 0.4, 1.0, 0.05)
    fx.drone(V.lt("animals"), 2.5, 80, 0.04)
    fx.impact(V.wt("red", 0, "blutrot"), 0.35)
    fx.buzzer(V.wt("eyes", 0, "nie"), 0.06)
    fx.whoosh(V.wt("future", 0, "Zukunft") - 0.3, 2.0, 0.15)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "finsternis")
