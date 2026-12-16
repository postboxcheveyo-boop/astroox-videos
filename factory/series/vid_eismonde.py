from kit3 import *

THEMES = {"space": ((6, 8, 22), (20, 35, 70)), "ice": ((15, 40, 70), (60, 110, 150)), "ocean": ((10, 50, 100), (3, 15, 45)), "titan": ((60, 40, 15), (150, 100, 40))}
STAR_WEIGHT = {"space": 1.0, "ice": 0.5}
MUSIC = dict(root=50, bpm=88, seed=291, riser_gain=0.3)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"europa": "ice", "water": "ocean", "lakes": "titan", "air": "titan", "life": "ocean"}.get(k, "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def hook(V, im, d, t, sc):
    def sp(im, d, t, x, y, k):
        paste_c(im, europa(140, t * 0.03), x - 150, y, k)
        paste_c(im, enceladus(80, t * 0.04), x + 200, y - 120, k)
        paste_c(im, titan(90, t * 0.03), x + 180, y + 150, k)
    draw_hook_common(V, im, d, t, sc, "EISMONDE", sp, pill_col=CYAN)

def europa_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    # cross-section: ice shell over a dark ocean
    cut = eio((t - V.wt("europa", 0, "Ozean") + 0.4) / 0.8)
    paste_c(im, europa(260, t * 0.02), 540, 760, kin)
    if cut > 0:
        d.pieslice([540 - 260, 760 - 260, 540 + 260, 760 + 260], -90, -90 + 90 * cut, fill=A((20, 70, 150), kin))
        d.pieslice([540 - 210, 760 - 210, 540 + 210, 760 + 210], -90, -90 + 90 * cut, fill=A((60, 50, 45), kin))
        d.pieslice([540 - 262, 760 - 262, 540 + 262, 760 + 262], -90, -90 + 90 * cut, outline=A(WHITE, kin), width=0)
        d.arc([540 - 260, 760 - 260, 540 + 260, 760 + 260], -90, -90 + 90 * cut, fill=A((235, 240, 250), kin), width=14)
    txt(d, (540, 1080), "Europa", font=F("black", 54), fill=A(WHITE, kin), anchor="mm")
    pop_text(im, "OZEAN UNTER EIS", F("black", 96), CREAM, 540, 340, clamp((t - V.wt("europa", 0, "Ozean")) / 0.35))

def water(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ke = clamp((t - V.wt("water", 0, "Meere") + 0.2) / 0.4)
    kw = max(kin, clamp((t - V.wt("water", 0, "mehr") + 0.2) / 0.4))
    d.ellipse([200, 650, 380, 830], fill=A((40, 110, 220), ke)); txt(d, (290, 880), "alle Meere", font=F("black", 40), fill=A(WHITE, ke), anchor="mm"); txt(d, (290, 930), "der Erde", font=F("black", 40), fill=A(WHITE, ke), anchor="mm")
    d.ellipse([560, 580, 860, 880], fill=A((40, 110, 220), kw)); txt(d, (710, 940), "Europa", font=F("black", 44), fill=A(WHITE, kw), anchor="mm")
    for j in range(5):
        y = 640 + j * 50 + 8 * math.sin(t * 2 + j)
        d.arc([600, y - 20, 820, y + 20], 200, 340, fill=A((150, 200, 255), kw * 0.6), width=4)
    pop_text(im, "2–3× MEHR WASSER", F("black", 90), CREAM, 540, 340, clamp((t - V.wt("water", 0, "mehr")) / 0.35))

def geyser(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, enceladus(170, t * 0.02), 540, 860, kin)
    kg = clamp((t - V.wt("geyser", 0, "Wasserfontänen") + 0.3) / 0.6)
    rng = np.random.default_rng(6)
    for i in range(160):
        ph = (t * 0.6 + rng.random()) % 1; spread = (rng.random() - 0.5) * 0.9
        h = 520 * ph * kg
        x = 540 + (rng.random() - 0.5) * 140 + spread * h; y = 860 - 160 - h
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=A((220, 240, 255), kg * (1 - ph)))
    txt(d, (540, 1090), "Enceladus", font=F("black", 54), fill=A(WHITE, kin), anchor="mm")
    pop_text(im, "WASSERFONTÄNEN", F("black", 96), CYAN, 540, 345, kg)

def lakes(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.polygon([(0, 820), (W, 780), (W, 1250), (0, 1250)], fill=A((110, 70, 30), kin))
    d.ellipse([220, 900, 860, 1060], fill=A((40, 30, 25), kin))
    for j in range(4): d.arc([280 + j * 30, 940 + j * 18, 800 - j * 30, 1020 - j * 6], 200, 340, fill=A((120, 100, 80), kin * 0.6), width=3)
    d.ellipse([700, 840, 1000, 900], fill=A((40, 30, 25), kin))
    km = clamp((t - V.wt("lakes", 0, "Methan") + 0.2) / 0.4)
    if km:
        txt(d, (540, 650), "CH₄", font=F("black", 150), fill=A(GOLD, km), anchor="mm")
    pop_text(im, "SEEN AUS METHAN", F("black", 96), CREAM, 540, 340, clamp((t - V.wt("lakes", 0, "Seen")) / 0.35))
    txt(d, (540, 450), "−180 °C kalt", font=F("black", 52), fill=A(CYAN, km), anchor="mm")

def air(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, titan(170, t * 0.02, glow=230), 300, 740, kin)
    ke = clamp((t - V.wt("air", 0, "Erde") + 0.2) / 0.4)
    paste_c(im, earthp(110, t * 0.03, glow=100), 800, 760, ke)
    pop_text(im, "DICKE LUFT", F("black", 130), CREAM, 540, 340, clamp((t - V.wt("air", 0, "dicke")) / 0.35))
    txt(d, (540, 460), "1,5× mehr Luftdruck als bei uns", font=F("black", 52), fill=A(ORANGE, clamp((t - V.wt("air", 0, "dichter")) / 0.4)), anchor="mm")
    txt(d, (300, 1000), "Titan", font=F("black", 48), fill=A(WHITE, kin), anchor="mm"); txt(d, (800, 1000), "Erde", font=F("black", 48), fill=A(WHITE, ke), anchor="mm")

def ganymede_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    km = clamp((t - V.wt("ganymede", 0, "Magnetfeld") + 0.3) / 0.6)
    for j in range(1, 6):
        r = 180 + j * 50
        d.arc([540 - r * 0.75, 740 - r, 540 + r * 0.75, 740 + r], 200, 340, fill=A(CYAN, km * 0.6), width=4)
        d.arc([540 - r * 0.75, 740 - r, 540 + r * 0.75, 740 + r], 20, 160, fill=A(CYAN, km * 0.6), width=4)
    paste_c(im, ganymede(190, t * 0.02), 540, 740, kin)
    stamp(im, "GRÖSSTER MOND", RED, 540, 1060, clamp((t - V.wt("ganymede", 0, "grösste")) / 0.35), rot=-5, size=76)
    pop_text(im, "GANYMED", F("black", 140), CREAM, 540, 345, clamp((t - V.wt("ganymede", 0, "Ganymed")) / 0.35))
    txt(d, (540, 455), "mit eigenem Magnetfeld", font=F("black", 50), fill=A(CYAN, km), anchor="mm")

def life(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    rng = np.random.default_rng(2)
    for i in range(40):
        x = rng.random() * W; y = 1200 - ((t * 60 * (0.5 + rng.random()) + rng.random() * 900) % 900)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], outline=A((180, 220, 255), kin * 0.5), width=2)
    kl = clamp((t - V.wt("life", 0, "Leben") + 0.2) / 0.4)
    magnifier(d, 470, 660, 130, kl)
    if kl:
        for j in range(5):
            x, y = 470 + 55 * math.cos(t + j * 1.3), 660 + 55 * math.sin(t * 1.3 + j)
            d.ellipse([x - 14, y - 8, x + 14, y + 8], fill=A(LIME, kl * 0.8))
    txt(d, (470, 660), "?", font=F("black", 110), fill=A(WHITE, kl * 0.8), anchor="mm")
    ks = clamp((t - V.wt("life", 0, "Raumsonden") + 0.2) / 0.5)
    for j, name in enumerate(["JUICE", "Europa Clipper"]):
        x = lerp(-200, 300 + j * 420, eo(ks)); y = 960
        d.rectangle([x - 30, y - 22, x + 30, y + 22], fill=A((210, 200, 150), ks))
        d.rectangle([x - 130, y - 12, x - 32, y + 12], fill=A((40, 70, 150), ks)); d.rectangle([x + 32, y - 12, x + 130, y + 12], fill=A((40, 70, 150), ks))
        txt(d, (x, y + 60), name, font=F("black", 36), fill=A(WHITE, ks), anchor="mm")
    pop_text(im, "LEBEN?", F("black", 160), CREAM, 540, 350, kl)

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, europa(150, t * 0.03), x, y, k))

DRAW = dict(hook=hook, europa=europa_, water=water, geyser=geyser, lakes=lakes, air=air, ganymede=ganymede_, life=life, outro=outro)

def sfx(V, fx):
    fx.crack(V.lt("europa", 0, end=True) + 0.05, 0.25)
    fx.pop(V.wt("water", 0, "mehr"), 700, 0.2); fx.ding(V.wt("water", 0, "Meere"), 1568, 0.1)
    fx.whoosh(V.lt("geyser", 0, end=True), 1.0, 0.2)
    fx.drone(V.lt("lakes"), 2.5, 70, 0.04); fx.ding(V.wt("lakes", 0, "Methan"), 1320, 0.1)
    fx.pop(V.wt("air", 0, "Erde"), 800, 0.2)
    fx.rise(V.wt("ganymede", 0, "Magnetfeld") - 0.3, 0.8, 300, 900, 0.05); fx.impact(V.wt("ganymede", 0, "grösste"), 0.35)
    fx.chime(V.wt("life", 0, "Leben"), (1568, 2093, 2637), 0.07, 0.08); fx.whoosh(V.wt("life", 0, "Raumsonden"), 1.0, 0.2)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "eismonde")
