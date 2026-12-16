from kit4 import *

THEMES = {"space": ((6, 6, 20), (25, 30, 60)), "water": ((10, 50, 100), (20, 100, 150)), "micro": ((20, 40, 30), (60, 90, 60))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=49, bpm=88, seed=371)
def theme_for(V, t): return {"water": "water", "tardi": "micro"}.get(V.at(t)["key"], "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def alien_sig(d, cx, cy, s, k, t):
    for j in range(4):
        r = (((t * 0.8) + j * 0.25) % 1) * 160 * s
        d.arc([cx - r, cy - r, cx + r, cy + r], 200, 340, fill=A(LIME, k * (1 - r / (160 * s))), width=5)
    d.line([cx, cy, cx, cy + 160 * s], fill=A((200, 200, 210), k), width=6)
    d.pieslice([cx - 90 * s, cy - 40 * s, cx + 90 * s, cy + 90 * s], 0, 180, fill=A((220, 220, 230), k))

def hook(V, im, d, t, sc):
    def sp(im, d, t, x, y, k):
        paste_c(im, exo("green", 140, t * 0.03), x, y, k)
        txt(d, (x, y), "?", font=F("black", 160), fill=A(WHITE, k * 0.8), anchor="mm")
    draw_hook_common(V, im, d, t, sc, "LEBEN IM ALL?", sp, pill_col=LIME)

def water(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    for j in range(6):
        y = 700 + j * 60 + 10 * math.sin(t * 2 + j)
        d.arc([60, y - 30, 1020, y + 30], 200, 340, fill=A((150, 210, 255), kin * 0.5), width=5)
    kd = clamp((t - V.wt("water", 0, "Wasser") + 0.2) / 0.4)
    d.polygon([(540, 600), (460, 760), (540, 820), (620, 760)], fill=A((120, 190, 255), kd)); d.ellipse([460, 700, 620, 840], fill=A((120, 190, 255), kd))
    pop_text(im, "FLÜSSIGES WASSER", F("black", 96), CREAM, 540, 345, kd)

def zone(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 780
    kz = clamp((t - V.wt("zone", 0, "lebensfreundliche") + 0.3) / 0.6)
    for r, c in ((420, (90, 140, 255)), (330, (90, 220, 120)), (240, (255, 120, 80))):
        d.ellipse([cx - r, cy - r * 0.45, cx + r, cy + r * 0.45], fill=A(c, kin * 0.25 + (0.25 if c[1] == 220 else 0) * kz))
    paste_c(im, star(50), cx, cy, kin)
    a = t * 0.6
    paste_c(im, earthp(30, t * 0.05), cx + 290 * math.cos(a), cy + 130 * math.sin(a), kin)
    txt(d, (cx - 380, cy), "zu kalt", font=F("bold", 34), fill=A(CYAN, kin), anchor="mm")
    txt(d, (cx, cy + 140), "zu heiss", font=F("bold", 30), fill=A((255, 140, 100), kin), anchor="mm")
    pop_text(im, "GENAU RICHTIG", F("black", 110), LIME, 540, 345, kz)
    txt(d, (540, 455), "die lebensfreundliche Zone", font=F("black", 50), fill=A(WHITE, kz), anchor="mm")

def tardi(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kt = clamp((t - V.wt("tardi", 0, "Bärtierchen") + 0.2) / 0.5)
    magnifier(d, 520, 830, 260, kt * 0.6)
    tardigrade(d, 500, 830, 1.0, kt, t)
    pop_text(im, "BÄRTIERCHEN", F("black", 120), CREAM, 540, 345, kt)
    txt(d, (540, 455), "überleben sogar im Weltall", font=F("black", 50), fill=A(LIME, clamp((t - V.wt("tardi", 0, "Weltall")) / 0.4)), anchor="mm")
    txt(d, (540, 1150), "nur etwa 0,5 mm gross", font=F("bold", 40), fill=A(WHITE, kt), anchor="mm")

def wow(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    alien_sig(d, 540, 820, 1.4, kin, t)
    kw = clamp((t - V.wt("wow", 0, "Wow") + 0.2) / 0.4)
    d.rectangle([700, 560, 980, 760], fill=A((245, 240, 225), kw))
    for j, ch in enumerate("6EQUJ5"):
        txt(d, (840, 590 + j * 28), ch, font=F("black", 26), fill=A((30, 30, 40), kw), anchor="mm")
    d.ellipse([800, 570, 880, 750], outline=A(RED, kw), width=4)
    txt(d, (920, 680), "Wow!", font=F("black", 30), fill=A(RED, kw), anchor="mm")
    pop_text(im, "1977: WOW!", F("black", 120), CREAM, 540, 345, clamp((t - V.wt("wow", 0, "1977")) / 0.35))
    txt(d, (540, 455), "ein rätselhaftes Funksignal", font=F("black", 50), fill=A(LIME, clamp((t - V.wt("wow", 0, "Funksignal")) / 0.4)), anchor="mm")

def record_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kr = clamp((t - V.wt("record", 0, "Schallplatte") + 0.3) / 0.6)
    record(d, 540, 780, 260, kr, t)
    pop_text(im, "GOLDENE PLATTE", F("black", 110), GOLD, 540, 345, kr)
    txt(d, (540, 455), "Grüsse von der Erde", font=F("black", 52), fill=A(WHITE, clamp((t - V.wt("record", 0, "Grüssen")) / 0.4)), anchor="mm")

def none(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    magnifier(d, 500, 760, 200, kin)
    txt(d, (500, 760), "?", font=F("black", 200), fill=A(WHITE, kin * 0.8), anchor="mm")
    pop_text(im, "NOCH KEIN BEWEIS", F("black", 100), CREAM, 540, 345, clamp((t - V.wt("none", 0, "keinen")) / 0.35))

def billions(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    galaxy(d, 540, 760, 380, t * 0.3, kin, n=1200)
    rng = np.random.default_rng(3)
    kb = clamp((t - V.wt("billions", 0, "Milliarden") + 0.3) / 0.8)
    for i in range(60):
        a = rng.random() * 6.283; r = rng.random() * 360
        x, y = 540 + r * math.cos(a + t * 0.3), 760 + r * 0.5 * math.sin(a + t * 0.3)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=A(LIME, kb * (0.5 + 0.5 * math.sin(t * 3 + i))))
    pop_text(im, "MILLIARDEN", F("black", 130), CREAM, 540, 345, kb)
    txt(d, (540, 455), "erdähnliche Planeten", font=F("black", 52), fill=A(LIME, kb), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: alien_sig(d, x, y, 1.2, k, t))

DRAW = dict(hook=hook, water=water, zone=zone, tardi=tardi, wow=wow, record=record_, none=none, billions=billions, outro=outro)

def sfx(V, fx):
    fx.pop(V.wt("water", 0, "Wasser"), 700, 0.2)
    fx.chime(V.wt("zone", 0, "lebensfreundliche"), (1319, 1568, 2093), 0.07, 0.07)
    fx.pop(V.wt("tardi", 0, "Bärtierchen"), 1100, 0.2)
    for k in range(3): fx.beep(V.wt("wow", 0, "Funksignal") + k * 0.25, 1800 + 200 * k, 0.07, 0.05)
    fx.chime(V.wt("record", 0, "Schallplatte"), (1047, 1319, 1568), 0.1, 0.08)
    fx.drone(V.lt("none"), 2.5, 60, 0.04)
    fx.chime(V.wt("billions", 0, "Milliarden"), (1568, 2093, 2637, 3136), 0.07, 0.08)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "leben-im-all")
