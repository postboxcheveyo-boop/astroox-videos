from kit4 import *

THEMES = {"space": ((6, 6, 20), (30, 25, 60)), "sky": ((40, 80, 150), (120, 170, 220)), "pad": ((20, 25, 45), (60, 70, 100))}
STAR_WEIGHT = {"space": 1.0, "pad": 0.4}
MUSIC = dict(root=50, bpm=100, seed=341)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"saturn": "sky", "starship": "sky", "reuse": "pad", "loud": "pad"}.get(k, "space")
def backdrop_wanted(V, t): return V.at(t)["key"] in ("speed",)
def backdrop(im, t, cy): paste_c(im, earthp(560, t * 0.03), 540, cy)

def hook(V, im, d, t, sc):
    def sp(im, d, t, x, y, k):
        rocket(d, x, y + 230, 1.5, k, flame=1.0, t=t)
    draw_hook_common(V, im, d, t, sc, "RAKETEN", sp)

def speed(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    a = t * 0.8
    x, y = 540 + 420 * math.cos(a), 1150 + 420 * math.sin(a) * 0.9 - 380
    d.arc([120, 470, 960, 1220], 200, 340, fill=A(CYAN, kin * 0.4), width=3)
    ang = math.pi * (1.15 + 0.7 * ((t * 0.12) % 1))
    satellite(d, 540 + 420 * math.cos(ang), 725 + 375 * math.sin(ang) + 120, 1.6, kin, ang + math.pi / 2)
    g = eio((t - V.wt("speed", 0, "28") + 0.6) / 1.2)
    pop_text(im, f"{de_num(28000 * g)} km/h", F("black", 110), CREAM, 540, 345, clamp((t - V.wt("speed", 0, "umkreisen")) / 0.35))

def fuel(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    rocket(d, 540, 1120, 2.2, kin * 0.4)
    kf = eio((t - V.wt("fuel", 0, "90") + 0.5) / 1.0)
    h = 660 * 0.82 * 0.9 * kf
    d.rectangle([540 - 101, 1120 - h, 540 + 101, 1120], fill=A((255, 150, 40), kin * 0.85))
    txt(d, (540, 1120 - h / 2), "90 %", font=F("black", 80), fill=A(WHITE, kf), anchor="mm")
    pop_text(im, "FAST NUR TREIBSTOFF", F("black", 90), CREAM, 540, 345, clamp((t - V.wt("fuel", 0, "Treibstoff")) / 0.35))

def saturn5(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ground_line(d, kin, 1120, col=(50, 70, 50))
    rocket(d, 380, 1120, 2.4, kin, col=(240, 240, 240))
    stick(d, 700, 1120, 0, (30, 30, 40), kin, scale=0.5)
    txt(d, (700, 1150), "Mensch", font=F("bold", 30), fill=A((30, 30, 40), kin), anchor="mm")
    pop_text(im, "110 METER", F("black", 130), CREAM, 600, 345, clamp((t - V.wt("saturn", 0, "110")) / 0.35))
    txt(d, (600, 455), "Saturn V – die Mondrakete", font=F("black", 50), fill=A((30, 30, 50), kin), anchor="mm")

def starship(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ground_line(d, kin, 1120, col=(50, 70, 50))
    rocket(d, 300, 1120, 2.4, kin * 0.5, col=(240, 240, 240))
    ks = clamp((t - V.wt("starship", 0, "120") + 0.3) / 0.6)
    rocket(d, 700, 1120, 2.62 * eo(ks) + 0.01, ks, col=(200, 205, 215))
    txt(d, (300, 1160), "110 m", font=F("black", 38), fill=A((20, 20, 30), kin), anchor="mm")
    txt(d, (700, 1160), "120 m", font=F("black", 38), fill=A((20, 20, 30), ks), anchor="mm")
    pop_text(im, "NOCH GRÖSSER", F("black", 110), CREAM, 540, 345, clamp((t - V.wt("starship", 0, "grösser")) / 0.35))

def reuse(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ground_line(d, kin, 1100, col=(40, 40, 60))
    d.rectangle([380, 1090, 700, 1110], fill=A((200, 200, 80), kin))
    g = eio(clamp((t - sc["start"]) / max(1.0, V.wt("reuse", 0, "senkrecht") - sc["start"] + 0.5)))
    y = lerp(500, 1090, g)
    rocket(d, 540, y, 1.4, kin, flame=1 - g * 0.9, t=t)
    if g > 0.98: stamp(im, "GELANDET!", LIME, 540, 1180, clamp((t - V.wt("reuse", 0, "erneut")) / 0.35), rot=-5, size=70)
    pop_text(im, "WIEDERVERWENDBAR", F("black", 92), CREAM, 540, 345, clamp((t - V.wt("reuse", 0, "landen")) / 0.35))

def loud(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ground_line(d, kin, 1120, col=(40, 40, 60))
    up = eo((t - sc["start"]) / 4)
    rocket(d, 540, 1100 - 120 * up, 1.4, kin, flame=1.0, t=t)
    smoke(d, 540, 1100, t, kin, 1.4)
    for j in range(4):
        r = ((t * 1.5 + j * 0.25) % 1) * 500
        d.ellipse([540 - r, 1000 - r * 0.5, 540 + r, 1000 + r * 0.5], outline=A(WHITE, kin * 0.5 * (1 - r / 500)), width=5)
    pop_text(im, "EXTREM LAUT", F("black", 130), CREAM, 540, 345, clamp((t - V.wt("loud", 0, "lautesten")) / 0.35))

def sputnik(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(230, t * 0.03), 540, 900, kin)
    a = t * 0.9
    x, y = 540 + 380 * math.cos(a), 840 + 160 * math.sin(a)
    if math.sin(a) > -0.2 or True:
        d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=A((210, 210, 215), kin))
        for j in range(4):
            aa = math.pi * 0.6 + j * 0.15
            d.line([x, y, x + 110 * math.cos(aa), y + 110 * math.sin(aa)], fill=A((200, 200, 205), kin), width=3)
    pop_text(im, "1957: SPUTNIK", F("black", 110), CREAM, 540, 345, clamp((t - V.wt("sputnik", 0, "1957")) / 0.35))
    txt(d, (540, 455), "der erste Satellit", font=F("black", 52), fill=A(ORANGE, clamp((t - V.wt("sputnik", 0, "Satelliten")) / 0.4)), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: rocket(d, x, y + 140, 0.9, k, flame=1.0, t=t))

DRAW = dict(hook=hook, speed=speed, fuel=fuel, saturn=saturn5, starship=starship, reuse=reuse, loud=loud, sputnik=sputnik, outro=outro)

def sfx(V, fx):
    fx.rise(V.wt("speed", 0, "28") - 0.6, 1.2, 300, 1400, 0.05)
    fx.rise(V.wt("fuel", 0, "90") - 0.5, 1.0, 200, 700, 0.05)
    fx.impact(V.wt("saturn", 0, "110"), 0.35)
    fx.impact(V.wt("starship", 0, "120"), 0.45)
    fx.rumble(V.lt("reuse"), 1.6, 0.15); fx.ding(V.wt("reuse", 0, "erneut"), 1568, 0.1)
    fx.rumble(V.lt("loud") - 0.2, 2.5, 0.35)
    for k in range(4): fx.beep(V.wt("sputnik", 0, "1957") + 0.3 + k * 0.6, 1300, 0.08, 0.05)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "raketen")
