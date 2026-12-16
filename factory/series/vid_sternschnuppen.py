from kit3 import *

THEMES = {"space": ((6, 6, 22), (25, 25, 60)), "night": ((3, 6, 25), (25, 25, 60)), "fire": ((40, 10, 0), (130, 50, 10)), "mars": ((60, 25, 15), (150, 70, 35))}
STAR_WEIGHT = {"space": 1.0, "night": 1.0, "fire": 0.3}
MUSIC = dict(root=55, bpm=98, seed=271)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"speed": "fire", "height": "night", "perseids": "night", "meteorite": "night", "hook": "night", "outro": "night"}.get(k, "space")
def backdrop_wanted(V, t): return V.at(t)["key"] in ("dust",)
def backdrop(im, t, cy): paste_c(im, earthp(560, t * 0.03), 540, cy)

def shower(d, t, k, n=6, seed=3, x0=100, x1=1000, y0=260, y1=760, period=1.4):
    rng = np.random.default_rng(seed)
    for i in range(n):
        off = rng.random() * period; ph = ((t + off) % period) / period * 1.6
        if ph > 1: continue
        sx, sy = x0 + rng.random() * (x1 - x0), y0 + rng.random() * (y1 - y0) * 0.5
        x, y = sx + 380 * ph, sy + 230 * ph
        streak(d, x, y, math.atan2(230, 380), 240 * min(1, ph * 3), k * (1 - ph) ** 0.5)

def hook_sprite(im, d, t, x, y, k):
    shower(d, t, k, 5, x0=x - 400, x1=x + 200, y0=y - 380, y1=y + 120)
    ground_line(d, k, y + 230)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "STERNSCHNUPPEN", hook_sprite)

def sand(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    streak(d, 700, 700, math.atan2(230, 380), 520, kin, width=8)
    ks = clamp((t - V.wt("sand", 0, "Sandkorn") + 0.2) / 0.5)
    if ks:
        magnifier(d, 360, 980, 120, ks)
        d.ellipse([352, 972, 368, 988], fill=A((220, 190, 140), ks))
        txt(d, (360, 1140), "Sandkorn", font=F("black", 44), fill=A(WHITE, ks), anchor="mm")
    pop_text(im, "WINZIG!", F("black", 150), CREAM, 540, 340, clamp((t - V.wt("sand", 0, "grösser")) / 0.35))

def speed(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    wind_lines(d, t, kin, 500, 1000, 50, 2200, (255, 210, 150))
    x = 540 + 20 * math.sin(t * 9)
    streak(d, x + 120, 760, 0.25, 600, kin, width=14)
    g = eio((t - V.wt("speed", 0, "260") + 0.7) / 1.3)
    pop_text(im, f"{de_num(260000 * g)} km/h", F("black", 110), CREAM, 540, 340, clamp((t - V.wt("speed", 0, "rasen")) / 0.35))
    txt(d, (540, 460), "≈ 72 km pro Sekunde", font=F("black", 50), fill=A(ORANGE, g), anchor="mm")

def height(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    def y_of(km): return 1100 - km / 120 * 640
    for i in range(6):
        y = y_of(i * 20)
        d.line([140, y, 180, y], fill=A(WHITE, kin), width=4)
        if i % 2 == 0: txt(d, (200, y), f"{i * 20} km", font=F("black", 36), fill=A(WHITE, kin), anchor="lm")
    d.line([160, y_of(0), 160, y_of(110)], fill=A(WHITE, kin), width=4)
    mountains(d, kin, y=1110)
    rng = np.random.default_rng(4)
    for i in range(4):
        ph = ((t * 0.7 + i * 0.27) % 1)
        x = 420 + i * 150 + 160 * ph; y = y_of(120 - 25 * ph)
        streak(d, x, y, math.atan2(25, 160), 200, kin * (1 - ph))
    d.line([300, y_of(100), 1040, y_of(100)], fill=A(ORANGE, kin * 0.8), width=4)
    txt(d, (1030, y_of(100) + 30), "100 km", font=F("black", 40), fill=A(ORANGE, kin), anchor="rm")
    pop_text(im, "~100 km HOCH", F("black", 110), CREAM, 540, 340, clamp((t - V.wt("height", 0, "100")) / 0.35))

def perseids(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    shower(d, t, kin, 12, seed=7, period=1.1)
    ground_line(d, kin)
    # calendar
    kc = clamp((t - V.wt("perseids", 0, "August") + 0.2) / 0.4)
    d.rounded_rectangle([700, 830, 960, 1030], 20, fill=A(WHITE, kc)); d.rectangle([700, 830, 960, 890], fill=A(RED, kc))
    txt(d, (830, 860), "AUGUST", font=F("black", 40), fill=A(WHITE, kc), anchor="mm"); txt(d, (830, 960), "12.", font=F("black", 80), fill=A((30, 30, 40), kc), anchor="mm")
    g = eio((t - V.wt("perseids", 0, "100") + 0.5) / 1.0)
    pop_text(im, "PERSEIDEN", F("black", 130), CREAM, 540, 340, clamp((t - V.wt("perseids", 0, "Perseiden")) / 0.35))
    txt(d, (540, 460), f"bis zu {int(100 * g)} pro Stunde", font=F("black", 54), fill=A(ORANGE, clamp((t - V.wt("perseids", 0, "100") + 0.5) / 0.4)), anchor="mm")

def dust(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    rng = np.random.default_rng(5)
    for i in range(160):
        x = rng.random() * W; y = (rng.random() * 1400 + t * 120 * (0.5 + rng.random())) % 1400 + 200
        if y < 1350: d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=A((255, 235, 200), kin))
    kt = clamp((t - V.wt("dust", 0, "Tonnen") + 0.2) / 0.4)
    pop_text(im, "TONNEN STAUB", F("black", 120), CREAM, 540, 340, kt)
    txt(d, (540, 460), "jeden Tag", font=F("black", 60), fill=A(ORANGE, clamp((t - V.wt("dust", 0, "Tag")) / 0.4)), anchor="mm")

def meteorite(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tb = V.wt("meteorite", 0, "Boden")
    ph = clamp((t - sc["start"] - 0.2) / max(0.6, tb - sc["start"] - 0.2))
    ground_line(d, kin, 1060, col=(40, 32, 30))
    if ph < 1:
        x, y = lerp(200, 600, ph), lerp(300, 1010, ph)
        streak(d, x, y, math.atan2(710, 400), 300, kin, width=12)
    else:
        kk = eo((t - tb) / 0.5)
        d.ellipse([480, 1000, 720, 1060], fill=A((25, 20, 20), kin))
        asteroid(d, 600, 1010, 38, 3, kin, col=(90, 80, 75))
        for j in range(10):
            a = math.pi + j * math.pi / 9; r = 60 + 120 * kk
            d.ellipse([600 + r * math.cos(a) - 6, 1010 + r * 0.5 * math.sin(a) - 6, 600 + r * math.cos(a) + 6, 1010 + r * 0.5 * math.sin(a) + 6], fill=A((150, 130, 110), kin * (1 - kk)))
    pop_text(im, "METEORIT", F("black", 140), CREAM, 540, 340, clamp((t - V.wt("meteorite", 0, "Meteorit")) / 0.35))

def mars_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, mars(130, t * 0.03), 260, 620, kin)
    paste_c(im, earthp(120, t * 0.03), 820, 860, kin)
    km = clamp((t - V.wt("mars", 0, "Mars") + 0.2) / 1.6)
    for j in range(3):
        u = clamp(km * 1.3 - j * 0.15)
        if u > 0:
            x, y = lerp(330, 760, u), lerp(660, 820, u) - 120 * math.sin(u * math.pi)
            asteroid(d, x, y, 16, j, kin, col=(170, 90, 60))
    pop_text(im, "VOM MARS!", F("black", 140), CREAM, 540, 340, clamp((t - V.wt("mars", 0, "Mars")) / 0.35))
    txt(d, (540, 1080), "über 300 bekannte Mars-Meteoriten", font=F("bold", 44), fill=A(WHITE, km), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, hook_sprite)

DRAW = dict(hook=hook, sand=sand, speed=speed, height=height, perseids=perseids, dust=dust, meteorite=meteorite, mars=mars_, outro=outro)

def sfx(V, fx):
    fx.whoosh(V.lt("sand") - 0.1, 0.8, 0.25); fx.pop(V.wt("sand", 0, "Sandkorn"), 1100, 0.15)
    fx.whoosh(V.lt("speed", 0, end=True), 1.0, 0.3); fx.rise(V.wt("speed", 0, "260") - 0.7, 1.3, 300, 1400, 0.05)
    fx.sizzle(V.wt("height", 0, "verglühen"), 1.2, 0.05)
    for k in range(6): fx.whoosh(V.wt("perseids", 0, "Perseiden") + k * 0.5, 0.4, 0.08)
    fx.chime(V.wt("dust", 0, "Tonnen"), (1568, 2093, 2637), 0.07, 0.06)
    fx.whoosh(V.lt("meteorite") - 0.3, 0.6, 0.15); fx.impact(V.wt("meteorite", 0, "Boden"), 0.4)
    fx.whoosh(V.wt("mars", 0, "Mars"), 1.4, 0.2); fx.ding(V.wt("mars", 0, "Mars") + 1.5, 1568, 0.12)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "sternschnuppen")
