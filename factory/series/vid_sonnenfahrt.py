from kit5 import *

THEMES = {"space": ((5, 5, 20), (25, 25, 60)), "road": ((30, 20, 70), (255, 130, 70)), "hot": ((40, 10, 5), (120, 40, 10))}
STAR_WEIGHT = {"space": 1.0, "road": 0.35, "hot": 0.2}
MUSIC = dict(root=55, bpm=100, seed=917, minor=False)
def theme_for(V, t):
    k = V.at(t)["key"]
    return "road" if k in ("hook", "end") else ("hot" if k == "probe" else "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def beam(d, x0, y0, x1, y1, k, w=8, col=(255, 240, 180)):
    d.line([x0, y0, x1, y1], fill=A(col, k * 0.35), width=w * 3)
    d.line([x0, y0, x1, y1], fill=A(WHITE, k), width=w)

def road_scene(im, d, t, kin, sun_r=230):
    soft_glow(d, 540, 800, sun_r * 1.3, (255, 170, 80), kin * 0.6)
    paste_c(im, sun(sun_r, t * 0.01), 540, 810, kin)
    road(d, kin, 820, t)
    car(d, 540, 1110, 1.15, kin, t)

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.35)
    road_scene(im, d, t, kin)
    pop_text(im, "170 JAHRE", F("black", 170), CREAM, 540, 360, clamp((lt - 0.05) / 0.3))
    txt(d, (540, 500), "mit dem Auto zur Sonne", font=F("black", 60), fill=A(ORANGE, clamp((t - V.wt("hook", 0, "So")) / 0.4)), anchor="mm")

def dist(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    t2 = V.lt("dist", 1)
    k1 = kin * (1 - eio((t - t2 + 0.3) / 0.4))
    if k1 > 0.01:
        paste_c(im, earthp(70, t * 0.05), 150, 800, k1)
        paste_c(im, sun(150, t * 0.01), 900, 800, k1)
        g = eio((t - V.wt("dist", 0, "150") + 0.2) / 1.2)
        for x in range(240, int(240 + 500 * g), 36): d.line([x, 800, x + 18, 800], fill=A(GOLD, k1), width=6)
        pop_text(im, "150'000'000 km", F("black", 116), CREAM, 540, 360, clamp((t - V.wt("dist", 0, "150")) / 0.35) * (k1 > 0.5 or t < t2))
    k2 = eo((t - t2 + 0.1) / 0.4)
    if k2 > 0.01:
        v = 100 * eio((t - t2) / 1.0)
        speedometer(d, 540, 830, 230, v, 200, k2)
        pop_text(im, "100 km/h", F("black", 150), CREAM, 540, 360, clamp((t - t2) / 0.35))
        txt(d, (540, 490), "ohne einen einzigen Halt", font=F("black", 56), fill=A(ORANGE, clamp((t - V.wt("dist", 1, "Ohne")) / 0.4)), anchor="mm")

def breaks(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    t2 = V.lt("breaks", 1)
    k1 = kin * (1 - eio((t - t2 + 0.2) / 0.4))
    if k1 > 0.01:
        g = eio((t - V.wt("breaks", 0, "Pausen")) / (V.wt("breaks", 0, "500") - V.wt("breaks", 0, "Pausen") + 0.4))
        yr = int(170 + 330 * g)
        for j in range(5):                                     # pages flying off
            ph = ((t * 1.4 + j / 5) % 1)
            calendar(d, 540 + 420 * ph * (1 if j % 2 else -1), 800 - 250 * ph, 0.8, k1 * (1 - ph) * (g < 0.99), 2026 + int(yr * ph), rot=200 * ph * (1 if j % 2 else -1))
        calendar(d, 540, 820, 1.35, k1, 2026 + yr)
        pop_text(im, f"~{yr} JAHRE", F("black", 150), CREAM, 540, 360, clamp((t - V.wt("breaks", 0, "Pausen")) / 0.35))
        txt(d, (540, 490), "mit Schlaf- und Tankpausen", font=F("black", 54), fill=A(ORANGE, k1), anchor="mm")
    k2 = eo((t - t2 + 0.1) / 0.4)
    if k2 > 0.01:
        n = int(1 + 19 * eio((t - t2) / 1.6))
        for i in range(n):
            r, c = divmod(i, 5)
            stick(d, 210 + c * 165, 700 + r * 150, 0, lerpc(CREAM, ORANGE, i / 19), k2, scale=0.62)
        pop_text(im, "20 GENERATIONEN", F("black", 110), CREAM, 540, 360, clamp((t - V.wt("breaks", 1, "20")) / 0.35))
        txt(d, (540, 490), "bis zur Ankunft", font=F("black", 56), fill=A(ORANGE, k2), anchor="mm")

def probe_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sun(330, t * 0.01), -40, 820, kin)
    wind_lines(d, t, kin * 0.7, 560, 1100, 26, 2400, (255, 220, 170))
    probe(d, 640 + 30 * math.sin(t * 2), 820, 1.4, kin)
    t2 = V.lt("probe", 1)
    k1 = 1 - eio((t - t2 + 0.2) / 0.3)
    g = eio((t - V.wt("probe", 0, "schnellste") + 0.2) / 1.0)
    pop_text(im, f"{de_num(692000 * g)} km/h", F("black", 112), CREAM, 540, 360, clamp((t - V.wt("probe", 0, "schnellste")) / 0.35) * k1)
    txt(d, (540, 490), "Rekord: Raumsonde Parker", font=F("black", 54), fill=A(ORANGE, kin * k1), anchor="mm")
    k2 = clamp((t - V.wt("probe", 1, "9")) / 0.35)
    pop_text(im, "9 TAGE", F("black", 190), CREAM, 540, 360, k2)
    txt(d, (540, 500), "bis zur Sonne", font=F("black", 56), fill=A(ORANGE, k2), anchor="mm")

def light(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sun(140, t * 0.01), 150, 800, kin)
    paste_c(im, earthp(60, t * 0.05), 940, 800, kin)
    ph = clamp(lt / 3.0)
    beam(d, 290, 800, lerp(290, 880, ph), 800, kin)
    clock(d, 540, 1010, 80, kin, t * 4)
    pop_text(im, "8 MIN 20 S", F("black", 150), CREAM, 540, 360, clamp((t - V.wt("light", 0, "8")) / 0.35))
    k2 = clamp((t - V.wt("light", 1, "8")) / 0.4)
    txt(d, (540, 500), "dein Sonnenlicht ist 8 Minuten alt", font=F("black", 50), fill=A(ORANGE, k2), anchor="mm")

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    road_scene(im, d, t, kin)
    tsp = V.lt("end", 0, end=True)
    k1 = 1 - eio((t - tsp - 0.3) / 0.3)
    pop_text(im, "170 JAHRE", F("black", 170), CREAM, 540, 360, clamp((t - V.wt("end", 0, "170")) / 0.3) * k1)
    kc = clamp((t - tsp - 0.4) / 0.4)
    if kc > 0:
        pop_text(im, "Würdest du losfahren?", F("black", 92), CREAM, 540, 360, kc)
        pill_k(d, 540, 500, "JA oder NEIN? Kommentiere!", F("black", 52), A(ORANGE, kc), (30, 10, 10, int(255 * kc)))

DRAW = dict(hook=hook, dist=dist, breaks=breaks, probe=probe_, light=light, end=end)

def sfx(V, fx):
    fx.impact(0.05, 0.6)
    fx.rise(V.wt("dist", 0, "150") - 0.3, 1.2, 300, 900, 0.04)
    fx.rise(V.lt("dist", 1), 1.0, 200, 700, 0.05)
    for k in range(6): fx.tick(V.wt("breaks", 0, "Pausen") + k * 0.25, 0.05)
    for k in range(5): fx.pop(V.lt("breaks", 1) + k * 0.3, 800 + 90 * k, 0.06)
    fx.whoosh(V.wt("probe", 0, "schnellste") - 0.3, 0.8, 0.3)
    fx.ding(V.wt("probe", 1, "9") + 0.05, 1568, 0.12)
    fx.ding(V.wt("light", 0, "8") + 0.05, 2093, 0.1)
    tsp = V.lt("end", 0, end=True)
    fx.ding(tsp + 0.4, 1319, 0.18, 0.8); fx.ding(tsp + 0.52, 1760, 0.18, 0.8)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "sonnenfahrt")
