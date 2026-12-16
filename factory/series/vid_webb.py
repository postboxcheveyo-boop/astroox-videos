from kit4 import *

THEMES = {"space": ((5, 5, 18), (25, 20, 55)), "court": ((30, 90, 60), (60, 140, 90)), "cold": ((5, 20, 40), (20, 60, 100))}
STAR_WEIGHT = {"space": 1.0, "cold": 0.6}
MUSIC = dict(root=52, bpm=92, seed=331, minor=False)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"shield": "court", "cold": "cold"}.get(k, "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def jwst(d, cx, cy, s, k, t=0.0):
    sunshield(d, cx, cy + 110 * s, s, k)
    d.line([cx, cy + 100 * s, cx, cy + 20 * s], fill=A((90, 90, 100), k), width=max(2, int(8 * s)))
    hexmirror(d, cx, cy - 60 * s, 150 * s, k, t)
    d.line([cx - 90 * s, cy + 40 * s, cx, cy - 190 * s], fill=A((120, 120, 130), k), width=max(2, int(4 * s)))
    d.line([cx + 90 * s, cy + 40 * s, cx, cy - 190 * s], fill=A((120, 120, 130), k), width=max(2, int(4 * s)))
    d.ellipse([cx - 10 * s, cy - 200 * s, cx + 10 * s, cy - 180 * s], fill=A((200, 200, 210), k))

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "JAMES WEBB", lambda im, d, t, x, y, k: jwst(d, x, y + 40, 1.3, k, t))

def mirror(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    lit = clamp((t - V.wt("mirror", 0, "18") + 0.3) / 1.4)
    hexmirror(d, 540, 800, 250, kin * 0.25, t)
    hexmirror(d, 540, 800, 250, kin, t, lit=lit if lit > 0 else 0.001)
    stick(d, 930, 1060, 0, CREAM, kin, scale=1.6)
    txt(d, (930, 1110), "1,8 m", font=F("bold", 34), fill=A(WHITE, kin), anchor="mm")
    pop_text(im, "6,5 METER", F("black", 130), CREAM, 540, 345, clamp((t - V.wt("mirror", 0, "65")) / 0.35))
    txt(d, (540, 455), f"{min(18, int(18 * lit))} Teile", font=F("black", 56), fill=A(GOLD, clamp(lit * 3)), anchor="mm")

def gold(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    hexmirror(d, 540, 800, 250, kin, t * 3)
    kg = clamp((t - V.wt("gold", 0, "Gold") + 0.2) / 0.4)
    for i in range(8): twinkle_star(d, 540 + 240 * math.cos(i * 0.8 + t), 800 + 220 * math.sin(i * 1.3 + t), 22 * (0.6 + 0.4 * math.sin(t * 4 + i)), WHITE, kg)
    pop_text(im, "ECHTES GOLD", F("black", 130), GOLD, 540, 345, kg)
    txt(d, (540, 455), "hauchdünn: zusammen nur ~48 g", font=F("black", 46), fill=A(WHITE, clamp((t - V.wt("gold", 0, "hauchdünnen")) / 0.4)), anchor="mm")

def far(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(90, t * 0.05), 170, 800, kin)
    paste_c(im, moon(26, 0.1), 360, 690, kin)
    g = eio((t - V.wt("far", 0, "15") + 0.4) / 1.6)
    jwst(d, lerp(200, 860, g), 780, 0.45, kin, t)
    d.line([170, 900, lerp(170, 860, g), 900], fill=A(GOLD, kin), width=5)
    pop_text(im, "1,5 MIO. KM", F("black", 120), CREAM, 540, 345, clamp((t - V.wt("far", 0, "15")) / 0.35))
    txt(d, (540, 455), "4× weiter als der Mond", font=F("black", 52), fill=A(ORANGE, clamp((t - V.wt("far", 0, "Erde")) / 0.4)), anchor="mm")

def shield(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.rectangle([140, 600, 940, 1000], outline=A(WHITE, kin), width=6)
    d.line([540, 600, 540, 1000], fill=A(WHITE, kin), width=6); d.line([140, 800, 940, 800], fill=A(WHITE, kin * 0.6), width=4)
    ks = clamp((t - V.wt("shield", 0, "Tennisplatz") + 0.3) / 0.6)
    sunshield(d, 540, 760, 1.5 * ks + 0.01, ks)
    pop_text(im, "TENNISPLATZ-GROSS", F("black", 92), CREAM, 540, 345, ks)
    txt(d, (540, 455), "der Sonnenschild", font=F("black", 52), fill=A(ORANGE, kin), anchor="mm")

def cold(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sun(90, t * 0.02), 120, 760, kin)
    jwst(d, 640, 760, 0.9, kin, t)
    thermometer(d, 920, 560, 1000, 0.08, CYAN, kin)
    rng = np.random.default_rng(3)
    for i in range(20):
        x, y = 700 + rng.random() * 160, 560 + rng.random() * 400
        twinkle_star(d, x, y, 8 + 4 * math.sin(t * 3 + i), (200, 230, 255), kin * 0.6)
    pop_text(im, "UNTER −200 °C", F("black", 120), CYAN, 540, 345, clamp((t - V.wt("cold", 0, "200")) / 0.35))

def ir(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kv = eio((t - V.wt("ir", 0, "Infrarotlicht") + 0.3) / 1.2)
    rng = np.random.default_rng(6)
    # hidden stars appear as the dust fades
    for i in range(30):
        x, y = 160 + rng.random() * 760, 560 + rng.random() * 500
        c = (255, 200, 150)
        soft_glow(d, x, y, 6, c, kv, spread=3, steps=6); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=A(c, kv))
    for i in range(16):
        x, y = 160 + rng.random() * 760, 560 + rng.random() * 500; r = 120 + rng.random() * 120
        d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=A((110, 70, 60), kin * 0.18 * (1 - 0.8 * kv)))
    pop_text(im, "INFRAROT", F("black", 140), (255, 130, 90), 540, 345, clamp((t - V.wt("ir", 0, "Infrarotlicht")) / 0.35))
    txt(d, (540, 455), "blickt durch Staubwolken", font=F("black", 52), fill=A(WHITE, clamp((t - V.wt("ir", 0, "Staubwolken")) / 0.4)), anchor="mm")

def old(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    rng = np.random.default_rng(8)
    for i in range(26):
        x, y = 100 + rng.random() * 880, 540 + rng.random() * 600
        galaxy(d, x, y, 10 + rng.random() * 30, t, kin, n=40, seed=i)
    kc = clamp((t - V.wt("old", 0, "13") + 0.2) / 0.5)
    d.ellipse([480, 760, 540, 790], outline=A(GOLD, kc), width=5)
    pop_text(im, "13+ MRD. JAHRE", F("black", 110), CREAM, 540, 345, kc)
    txt(d, (540, 455), "alte Lichtreise", font=F("black", 52), fill=A(ORANGE, kc), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: jwst(d, x, y + 30, 1.1, k, t))

DRAW = dict(hook=hook, mirror=mirror, gold=gold, far=far, shield=shield, cold=cold, ir=ir, old=old, outro=outro)

def sfx(V, fx):
    for i in range(18): fx.pop(V.wt("mirror", 0, "18") - 0.3 + i * 0.08, 900 + 40 * i, 0.06)
    fx.chime(V.wt("gold", 0, "Gold"), (2093, 2637, 3136, 4186), 0.06, 0.09)
    fx.whoosh(V.wt("far", 0, "15") - 0.4, 1.6, 0.15)
    fx.ding(V.wt("shield", 0, "Tennisplatz"), 1568, 0.1)
    fx.whistle_down(V.wt("cold", 0, "200") - 0.4, 0.8, 0.05)
    fx.rise(V.wt("ir", 0, "Infrarotlicht") - 0.3, 1.2, 300, 900, 0.04)
    fx.chime(V.wt("old", 0, "13"), (1319, 1568, 2093, 2637), 0.07, 0.08)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "webb")
