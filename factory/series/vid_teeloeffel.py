from kit5 import *

THEMES = {"space": ((5, 5, 20), (25, 25, 60)), "lab": ((20, 22, 35), (60, 65, 85)), "boom": ((40, 10, 30), (90, 30, 60))}
STAR_WEIGHT = {"space": 1.0, "lab": 0.0, "boom": 0.6}
MUSIC = dict(root=50, bpm=96, seed=4242, minor=True)
def theme_for(V, t):
    k = V.at(t)["key"]
    if k in ("hook", "end", "dense"): return "lab"
    if k == "what" and t < V.lt("what", 1): return "boom"
    return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def nstar(im, d, x, y, r, k, t, beams=True):
    soft_glow(d, x, y, r * 1.2, (140, 200, 255), k)
    if beams:
        a = t * 9
        for sgn in (1, -1):
            ex, ey = x + sgn * 900 * math.cos(a), y + sgn * 900 * math.sin(a)
            d.polygon([(x, y), (ex + 60 * math.sin(a), ey - 60 * math.cos(a)), (ex - 60 * math.sin(a), ey + 60 * math.cos(a))], fill=A((170, 220, 255), k * 0.35))
    paste_c(im, star(int(r), (170, 215, 255), (240, 250, 255)), x, y, k)

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.35)
    teaspoon(d, 470, 830, 1.5 + 0.03 * math.sin(t * 2), kin, glow=0.9, t=t)
    pop_text(im, "SCHWERER ALS", F("black", 120), CREAM, 540, 340, clamp((lt - 0.05) / 0.3))
    txt(d, (540, 470), "ALLE MENSCHEN", font=F("black", 96), fill=A(ORANGE, clamp((t - V.wt("hook", 0, "alle")) / 0.3)), anchor="mm")

def what(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    t2 = V.lt("what", 1)
    if t < t2 - 0.1:                                  # spoon -> neutron star stuff
        teaspoon(d, 470, 830, 1.2, kin, glow=1.0, t=t)
        pop_text(im, "NEUTRONENSTERN", F("black", 104), CREAM, 540, 360, clamp((t - V.wt("what", 0, "Neutronenstern")) / 0.35))
        txt(d, (540, 480), "Material", font=F("black", 56), fill=A(ORANGE, kin), anchor="mm")
    else:                                             # big star explodes, leaves a tiny ball
        lt2 = t - t2; e = eo(lt2 / 1.2)
        if lt2 < 0.9: paste_c(im, star(int(160 + 40 * lt2), (255, 150, 80)), 540, 800, 1 - lt2 / 0.9)
        rr = 90 + 520 * e
        d.ellipse([540 - rr, 800 - rr, 540 + rr, 800 + rr], outline=A((255, 170, 90), 1 - e), width=int(26 * (1 - e) + 2))
        nstar(im, d, 540, 800, 40, clamp((lt2 - 0.5) / 0.5), t, beams=False)
        pop_text(im, "SUPERNOVA", F("black", 140), CREAM, 540, 360, clamp((t - V.wt("what", 1, "Explosion")) / 0.35))
        txt(d, (540, 490), "übrig bleibt ein Neutronenstern", font=F("black", 52), fill=A(ORANGE, clamp((lt2 - 0.6) / 0.4)), anchor="mm")

def size(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    t2 = V.lt("size", 1)
    kc = eo((t - V.wt("size", 1, "Stadt") + 0.2) / 0.5)
    city(d, 540, 820, 520, 520, kc * (1 - eio((t - V.wt("size", 1, "Aber")) / 0.4)))
    nstar(im, d, 540, 820, 120, kin, t, beams=False)
    if t < t2:
        pop_text(im, "20 KM", F("black", 190), CREAM, 540, 360, clamp((t - V.wt("size", 0, "20")) / 0.35))
        txt(d, (540, 500), "Durchmesser", font=F("black", 56), fill=A(ORANGE, kin), anchor="mm")
    else:
        kb = clamp((t - V.wt("size", 1, "Aber")) / 0.35)
        if kb <= 0:
            pop_text(im, "SO GROSS WIE EINE STADT", F("black", 80), CREAM, 540, 360, clamp((t - t2) / 0.35))
        else:
            paste_c(im, sun(70, t * 0.01), 880, 1080, kb)
            pop_text(im, "> 1 SONNE", F("black", 170), CREAM, 540, 360, kb)
            txt(d, (540, 500), "schwerer als unsere Sonne", font=F("black", 54), fill=A(ORANGE, kb), anchor="mm")

def dense(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    t2 = V.lt("dense", 1)
    if t < t2:
        teaspoon(d, 480, 760, 0.9, kin, glow=0.9, t=t)
        g = eio((t - V.wt("dense", 0, "Milliarden") + 0.3) / 1.0)
        d.rounded_rectangle([170, 880, 910, 1000], 30, fill=A((20, 40, 30), kin))
        txt(d, (540, 940), f"{de_num(2000000000 * g)} t", font=F("black", 80), fill=A(LIME, kin), anchor="mm")
        pop_text(im, "MILLIARDEN TONNEN", F("black", 104), CREAM, 540, 360, clamp((t - V.wt("dense", 0, "Milliarden")) / 0.35))
        txt(d, (540, 490), "in einem Teelöffel", font=F("black", 56), fill=A(ORANGE, kin), anchor="mm")
    else:
        k2 = eo((t - t2) / 0.4)
        for i in range(30):
            r, c = divmod(i, 6)
            stick(d, 200 + c * 136, 650 + r * 125, 0, lerpc(CREAM, CYAN, (i % 7) / 6), k2 * clamp((t - t2) * 8 - i * 0.25), scale=0.5)
        pop_text(im, "< 1 MILLIARDE t", F("black", 120), CREAM, 540, 360, clamp((t - V.wt("dense", 1, "Milliarde")) / 0.35))
        txt(d, (540, 490), "alle 8 Milliarden Menschen", font=F("black", 54), fill=A(ORANGE, k2), anchor="mm")

def spin(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    t2 = V.lt("spin", 1)
    nstar(im, d, 540 if t < t2 else 380, 820, 90, kin, t)
    g = eio((t - V.wt("spin", 0, "700") + 0.4) / 0.8)
    pop_text(im, f"{int(716 * g)}× PRO SEKUNDE", F("black", 100), CREAM, 540, 360, clamp((t - V.wt("spin", 0, "700")) / 0.35))
    if t >= t2:
        km = clamp((t - V.wt("spin", 1, "Mixer")) / 0.35)
        mixer(d, 820, 820, 1.4, km, t * 0.3)
        txt(d, (820, 1060), "Mixer: ~300×/s", font=F("black", 40), fill=A(WHITE, km), anchor="mm")
        txt(d, (540, 490), "schneller als jeder Mixer", font=F("black", 56), fill=A(ORANGE, km), anchor="mm")

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    hx, hy = crane(d, 240, 1200, 1.0, kin, lift=0.3 + 0.15 * math.sin(t * 6))
    teaspoon(d, 700, 1120, 0.7, kin, glow=0.8, t=t)
    d.line([hx, hy, 616, 1110], fill=A((200, 200, 210), kin), width=5)
    tsp = V.lt("end", 0, end=True)
    k1 = 1 - eio((t - tsp - 0.3) / 0.3)
    pop_text(im, "KEIN KRAN DER WELT", F("black", 96), CREAM, 540, 360, clamp((t - V.wt("end", 0, "Kran")) / 0.3) * k1)
    kc = clamp((t - tsp - 0.4) / 0.4)
    if kc > 0:
        pop_text(im, "Hättest du das gedacht?", F("black", 88), CREAM, 540, 360, kc)
        pill_k(d, 540, 500, "JA oder NEIN? Kommentiere!", F("black", 52), A(ORANGE, kc), (30, 10, 10, int(255 * kc)))

DRAW = dict(hook=hook, what=what, size=size, dense=dense, spin=spin, end=end)

def sfx(V, fx):
    fx.impact(0.05, 0.6); fx.chime(0.3, (2093, 2637, 3136), 0.07, 0.06)
    t2 = V.lt("what", 1); fx.rumble(t2 + 0.1, 1.5, 0.25)
    fx.ding(V.wt("size", 0, "20") + 0.05, 1568, 0.1)
    fx.boing(V.wt("size", 1, "Aber"), 0.1)
    fx.rise(V.wt("dense", 0, "Milliarden") - 0.3, 1.0, 300, 1200, 0.05)
    for k in range(6): fx.pop(V.lt("dense", 1) + k * 0.12, 700 + 60 * k, 0.05)
    fx.whoosh(V.wt("spin", 0, "700") - 0.4, 0.7, 0.25)
    tsp = V.lt("end", 0, end=True)
    fx.ding(tsp + 0.4, 1319, 0.18, 0.8); fx.ding(tsp + 0.52, 1760, 0.18, 0.8)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "teeloeffel")
