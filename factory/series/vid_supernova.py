from kit3 import *

THEMES = {"space": ((8, 4, 18), (45, 12, 40)), "flash": ((90, 50, 80), (200, 120, 90)), "night": ((5, 8, 25), (30, 30, 60)), "dark": ((2, 2, 8), (15, 8, 20))}
STAR_WEIGHT = {"space": 1.0, "night": 1.0, "dark": 0.6}
MUSIC = dict(root=46, bpm=88, seed=231)
def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "bright" and t > V.wt("bright", 0, "heller"): return "flash"
    return {"collapse": "dark", "day": "night"}.get(k, "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def nova(im, d, cx, cy, R, t, k, seed=1):
    """expanding shell of glowing filaments"""
    rng = np.random.default_rng(seed)
    for i in range(220):
        a = rng.random() * 6.283; r = R * (0.55 + 0.45 * rng.random()) * (0.97 + 0.03 * math.sin(t * 2 + i))
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        L = 10 + rng.random() * 30
        c = [(255, 120, 80), (255, 200, 120), (120, 200, 255), (200, 120, 255)][i % 4]
        d.line([x, y, x + L * math.cos(a), y + L * math.sin(a)], fill=A(c, k * 0.8), width=4)
    paste_c(im, star(max(6, int(R * 0.13)), (255, 190, 150), (255, 255, 250)), cx, cy, k)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "SUPERNOVA", lambda im, d, t, x, y, k: nova(im, d, x, y, 300, t, k))

def bright(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    galaxy(d, 540, 760, 360, t, kin, n=900)
    th = V.wt("bright", 0, "heller")
    g = eo((t - th + 0.3) / 0.7)
    if g > 0:
        x, y = 700, 700
        paste_c(im, star(max(4, int(45 * g)), (255, 220, 200), (255, 255, 255)), x, y, g)
    pop_text(im, "HELLER ALS", F("black", 110), CREAM, 540, 345, clamp((t - th) / 0.35))
    pop_text(im, "EINE GANZE GALAXIE", F("black", 76), ORANGE, 540, 455, clamp((t - V.wt("bright", 0, "Galaxie")) / 0.35))

def energy(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kw = max(kin, clamp((t - V.wt("energy", 0, "Wochen") + 0.2) / 0.5)); ks = clamp((t - V.wt("energy", 0, "Sonne") + 0.2) / 0.5)
    nova(im, d, 290, 720, 170, t, kw)
    txt(d, (290, 960), "wenige Wochen", font=F("black", 50), fill=A(CREAM, kw), anchor="mm")
    txt(d, (540, 720), "=", font=F("black", 140), fill=A(WHITE, min(kw, ks)), anchor="mm")
    paste_c(im, sun(110, t * 0.02), 790, 720, ks)
    txt(d, (790, 960), "10 Mrd. Jahre", font=F("black", 50), fill=A(CREAM, ks), anchor="mm")
    pop_text(im, "SO VIEL LICHT", F("black", 110), CREAM, 540, 340, clamp((t - V.wt("energy", 0, "Licht")) / 0.35))
    txt(d, (540, 1040), "wie die Sonne in ihrem ganzen Leben", font=F("bold", 42), fill=A(WHITE, clamp((t - V.wt("energy", 0, "Leben")) / 0.4)), anchor="mm")

def fuel(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    pulse = 1 + 0.03 * math.sin(t * 6)
    paste_c(im, star(int(200 * pulse), (255, 110, 60), (255, 200, 150)), 540, 680, kin)
    g = clamp((t - V.wt("fuel", 0, "Brennstoff") + 0.3) / 1.8)
    x0, y0 = 240, 1000
    d.rounded_rectangle([x0, y0, x0 + 560, y0 + 70], 20, outline=A(WHITE, kin), width=6)
    lvl = lerp(1.0, 0.04, eio(g))
    col = lerpc(LIME, RED, eio(g))
    d.rounded_rectangle([x0 + 10, y0 + 10, x0 + 10 + 540 * lvl, y0 + 60], 14, fill=A(col, kin))
    txt(d, (x0 + 280, y0 + 120), "Brennstoff", font=F("black", 44), fill=A(WHITE, kin), anchor="mm")
    pop_text(im, "RIESENSTERNE", F("black", 110), CREAM, 540, 340, clamp((t - V.wt("fuel", 0, "Riesige")) / 0.35))
    stamp(im, "LEER!", RED, 540, 900, clamp((t - V.wt("fuel", 0, "ausgeht")) / 0.35), rot=-6, size=90)

def collapse(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tc = V.wt("collapse", 0, "weniger")
    g = eio((t - tc) / 0.6)
    r = int(lerp(230, 20, g))
    paste_c(im, star(max(8, r), (255, 120, 60), (255, 220, 180)), 540, 720, kin)
    if g < 0.99:
        for a in range(8):
            ang = a * math.pi / 4
            arrow(d, 540 + math.cos(ang) * (r + 140), 720 + math.sin(ang) * (r + 140), 540 + math.cos(ang) * (r + 20), 720 + math.sin(ang) * (r + 20), A(CYAN, kin), 8, 30)
    kb = eo((t - tc - 0.7) / 0.6)
    if kb > 0: nova(im, d, 540, 720, 120 + 380 * kb, t, kb * (1 - 0.3 * kb))
    pop_text(im, "< 1 SEKUNDE", F("black", 120), CREAM, 540, 340, clamp((t - V.wt("collapse", 0, "Sekunde")) / 0.35))

def day(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    sky = lerp(0, 1, eio((t - V.wt("day", 0, "Tag")) / 0.8))
    d.rectangle([0, 0, W, H], fill=A((120, 170, 230), sky * 0.7 * kin))
    mountains(d, kin, col=lerpc((15, 15, 30), (60, 70, 60), sky))
    # pagoda-ish roof
    d.polygon([(640, 960), (900, 960), (860, 920), (680, 920)], fill=A((60, 25, 20), kin))
    d.rectangle([700, 960, 840, 1060], fill=A((120, 40, 30), kin))
    d.polygon([(660, 880), (880, 880), (840, 840), (700, 840)], fill=A((60, 25, 20), kin))
    d.rectangle([720, 880, 820, 920], fill=A((120, 40, 30), kin))
    soft_glow(d, 380, 520, 18, (255, 250, 230), kin, rings=((3.5, 40), (2.2, 90), (1.5, 160)))
    d.ellipse([368, 508, 392, 532], fill=A(WHITE, kin))
    pop_text(im, "JAHR 1054", F("black", 120), CREAM, 540, 345, clamp((t - V.wt("day", 0, "1054")) / 0.35))
    txt(d, (540, 460), "23 Tage lang am Taghimmel", font=F("black", 46), fill=A(GOLD, clamp((t - V.wt("day", 0, "Tag")) / 0.4)), anchor="mm")

def rate(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    galaxy(d, 540, 700, 360, t, kin, n=900)
    tz = V.wt("rate", 0, "zweimal")
    for j, (x, y) in enumerate([(420, 640), (690, 760)]):
        k = eo((t - tz - j * 0.5) / 0.4)
        if k > 0:
            soft_glow(d, x, y, 18, (255, 240, 220), k, rings=((3, 40), (2, 90), (1.4, 160)))
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=A(WHITE, k))
    pop_text(im, "2× PRO", F("black", 120), CREAM, 540, 345, clamp((t - tz) / 0.35))
    pop_text(im, "JAHRHUNDERT", F("black", 90), ORANGE, 540, 460, clamp((t - V.wt("rate", 0, "Jahrhundert")) / 0.35))

def betel(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    # Orion: shoulders, belt, feet
    pts = {"b": (360, 420), "s": (720, 450), "belt1": (480, 720), "belt2": (540, 735), "belt3": (600, 750), "f1": (380, 1040), "r": (720, 1020)}
    for a, b in [("b", "belt1"), ("s", "belt3"), ("belt1", "f1"), ("belt3", "r"), ("b", "s")]:
        d.line([pts[a], pts[b]], fill=A(WHITE, kin * 0.25), width=3)
    for k_, (x, y) in pts.items():
        if k_ != "b":
            soft_glow(d, x, y, 8, (200, 220, 255), kin, rings=((2.5, 60), (1.6, 140))); d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=A(WHITE, kin))
    te = V.wt("betel", 0, "explodieren")
    g = eo((t - te) / 0.8)
    x, y = pts["b"]
    paste_c(im, star(int(16 + 40 * g), (255, 130, 70), (255, 230, 200)), x, y, kin)
    if g > 0: soft_glow(d, x, y, 30 + 40 * g, (255, 220, 190), g, rings=((4.0, 25), (2.5, 50)))
    txt(d, (x, y + 80 + 40 * g), "Beteigeuze", font=F("black", 46), fill=A(ORANGE, kin), anchor="mm")
    pop_text(im, "BALD BOOM?", F("black", 120), CREAM, 540, 345, clamp((t - te) / 0.35))
    stamp(im, "AM TAG SICHTBAR", RED, 540, 1160, clamp((t - V.wt("betel", 0, "Tag")) / 0.35), rot=-5, size=72)

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: nova(im, d, x, y, 250, t, k))

DRAW = dict(hook=hook, bright=bright, energy=energy, fuel=fuel, collapse=collapse, day=day, rate=rate, betel=betel, outro=outro)

def sfx(V, fx):
    fx.impact(V.wt("bright", 0, "heller"), 0.6); fx.chime(V.wt("bright", 0, "Galaxie"), (1568, 2093, 2637), 0.07, 0.07)
    fx.pop(V.wt("energy", 0, "Wochen"), 800, 0.2); fx.pop(V.wt("energy", 0, "Sonne"), 650, 0.2)
    fx.whistle_down(V.wt("fuel", 0, "Brennstoff"), 1.6, 0.05); fx.buzzer(V.wt("fuel", 0, "ausgeht"), 0.08)
    fx.rise(V.wt("collapse", 0, "weniger") - 0.4, 0.9, 900, 200, 0.06); fx.impact(V.wt("collapse", 0, "weniger") + 0.7, 0.8); fx.rumble(V.wt("collapse", 0, "weniger") + 0.7, 1.5, 0.35)
    fx.chime(V.wt("day", 0, "Tag"), (1319, 1760, 2093), 0.08, 0.07)
    fx.pop(V.wt("rate", 0, "zweimal"), 900, 0.2); fx.pop(V.wt("rate", 0, "zweimal") + 0.5, 1100, 0.2)
    fx.impact(V.wt("betel", 0, "explodieren"), 0.5); fx.ding(V.wt("betel", 0, "Tag"), 1568, 0.12)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "supernova")
