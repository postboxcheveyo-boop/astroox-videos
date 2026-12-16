from kit import *

THEMES = {"space": ((10, 8, 20), (60, 45, 35)), "water": ((20, 70, 130), (5, 25, 60)), "storm": ((20, 25, 50), (70, 60, 90))}
STAR_WEIGHT = {"space": 1.0, "storm": 0.6}
MUSIC = dict(root=53, bpm=92, seed=61)
def theme_for(V, t):
    k = V.at(t)["key"]
    return "water" if k == "float" else ("storm" if k in ("hexagon", "wind") else "space")
def backdrop_wanted(V, t): return V.at(t)["key"] in ("day",)
def backdrop(im, t, cy): paste_c(im, saturn(330, t * 0.05, 0.22), 540, cy - 80)
SAT = lambda r, t: saturn(r, t * 0.05)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "SATURN", lambda im, d, t, x, y, k: paste_c(im, saturn(200, t * 0.05), x, y, k))

def float_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tb = V.lt("float", 1)
    wl = 820
    bob = 14 * math.sin(t * 2.2)
    if t > tb - 0.3:
        kt = eo((t - tb + 0.3) / 0.5)
        d.rounded_rectangle([90, wl - 120, 990, 1150], 70, fill=A((240, 240, 248), kt))
        d.rectangle([120, wl, 960, 1120], fill=A((80, 160, 230), kt))
        for k in range(4): d.ellipse([140 + k * 230, 1120, 200 + k * 230, 1180], fill=A((200, 200, 210), kt))
    paste_c(im, saturn(190, t * 0.05), 540, wl - 40 + bob, kin)
    if t > tb - 0.3:
        for k in range(10):
            x = 140 + k * 85 + 10 * math.sin(t * 3 + k)
            d.arc([x - 40, wl - 12, x + 40, wl + 12], 0, 180, fill=A(WHITE, 0.6), width=4)
    pop_text(im, "SCHWIMMT!", F("black", 120), CREAM, 540, 360, clamp((t - V.wt("float", 1, "schwimmen")) / 0.35))
    pop_text(im, "0,7 g/cm³", F("bold", 56), CYAN, 540, 470, clamp((t - V.wt("float", 0, "leichter")) / 0.35))

def rings(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tz = V.wt("rings", 0, "aber")
    z = eio((t - tz) / 1.4)
    if z < 0.99: paste_c(im, saturn(int(lerp(170, 120, z)), t * 0.05, lerp(0.28, 0.02, z)), 540, 680, kin * (1 - z * 0.3))
    if z > 0:
        d.rectangle([60, 690 - 6, 1020, 690 + 6], fill=A((230, 210, 170), z))
        d.text((540, 620), "282'000 km breit", font=F("black", 60), fill=A(CREAM, z), anchor="mm")
        arrow(d, 300, 690, 70, 690, A(WHITE, z), 6, 26); arrow(d, 780, 690, 1010, 690, A(WHITE, z), 6, 26)
    pop_text(im, "nur ~10 m dick!", F("black", 96), ORANGE, 540, 820, clamp((t - V.wt("rings", 0, "10")) / 0.35))

def moons(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 720
    g = eio((t - V.wt("moons", 0, "fast") + 0.2) / 1.6); n = int(293 * g)
    rng = np.random.default_rng(7)
    back_ = []; front = []
    for k in range(293):
        r = 260 + rng.random() * 200; sp = (0.2 + rng.random()) * (1 if rng.random() > 0.4 else -1)
        a = rng.random() * 6.28 + t * sp * 0.5
        if k >= n: continue
        x, y = cx + r * math.cos(a), cy + r * 0.45 * math.sin(a)
        (front if math.sin(a) > 0 else back_).append((x, y, 2.5 + rng.random() * 3))
    for x, y, s in back_: d.ellipse([x - s, y - s, x + s, y + s], fill=(220, 215, 205, 255))
    paste_c(im, saturn(150, t * 0.05), cx, cy, kin)
    for x, y, s in front: d.ellipse([x - s, y - s, x + s, y + s], fill=(235, 230, 220, 255))
    pop_text(im, f"{n} MONDE", F("black", 120), CREAM, 540, 360, clamp((t - V.wt("moons", 0, "fast")) / 0.35))
    stamp(im, "REKORD", RED, 540, 1060, clamp((t - V.wt("moons", 0, "mehr")) / 0.35), rot=-6, size=84)

def hexagon(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy, R = 540, 700, 330
    d.ellipse([cx - R - 40, cy - R - 40, cx + R + 40, cy + R + 40], fill=A((90, 110, 150), kin))
    for i in range(6):
        rr = R * (1 - i * 0.15); a0 = t * 0.4
        pts = [(cx + rr * math.cos(a0 + j * math.pi / 3), cy + rr * math.sin(a0 + j * math.pi / 3)) for j in range(6)]
        col = lerpc((60, 140, 160), (200, 230, 230), i / 5)
        d.polygon(pts, fill=A(col, kin))
    for k in range(4):
        a = (t * 90 + k * 90) % 360
        d.arc([cx - 90 + k * 8, cy - 90 + k * 8, cx + 90 - k * 8, cy + 90 - k * 8], a, a + 120, fill=A(WHITE, kin * 0.8), width=5)
    pop_text(im, "SECHSECK!", F("black", 120), CREAM, 540, 300, clamp((t - V.wt("hexagon", 0, "Sechsecks")) / 0.35))
    d.text((540, 1100), "Nordpol von Saturn", font=F("bold", 46), fill=A(WHITE, kin * 0.8), anchor="mm")

def day(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = clamp((t - V.wt("day", 0, "Tag")) / 2.4)
    hrs = 10.7 * eio(g)
    clock_analog(d, 540, 620, 250, hrs, GOLD, kin)
    hh = int(hrs); mm = int((hrs - hh) * 60)
    pop_text(im, f"{hh} h {mm:02d} min", F("black", 100), CREAM, 540, 980, clamp((t - V.wt("day", 0, "Tag")) / 0.35))

def wind(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    wind_lines(d, t, kin, 300, 1150, 90, 1400, (240, 230, 200))
    paste_c(im, saturn(180, t * 0.2), 540, 720, kin)
    g = eio((t - V.wt("wind", 0, "1800") + 0.8) / 1.2)
    pop_text(im, f"{de_num(1800 * g)} km/h", F("black", 120), CREAM, 540, 360, clamp((t - V.wt("wind", 0, "Winde")) / 0.35))
    d.text((540, 470), "stärkster Orkan auf der Erde: ~400 km/h", font=F("bold", 40), fill=A(WHITE, clamp((t - V.wt("wind", 0, "1800")) / 0.5) * 0.85), anchor="mm")

def rain(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    fade = eio((t - V.wt("rain", 1, "verschwinden")) / 1.5)
    paste_c(im, saturn(210, t * 0.05, 0.28, 1 - fade * 0.9), 540, 720, kin)
    rng = np.random.default_rng(3)
    for k in range(60):
        a = rng.random() * 6.28; r0 = 330 + rng.random() * 120
        ph = (t * 0.7 + rng.random()) % 1
        r = lerp(r0, 220, ph)
        x, y = 540 + r * math.cos(a), 720 + r * 0.28 * math.sin(a) + ph * 60
        d.line([x, y, x, y + 16], fill=A((200, 230, 255), kin * (1 - ph)), width=4)
    pop_text(im, "RINGREGEN", F("black", 110), CYAN, 540, 340, clamp((t - V.wt("rain", 0, "regnen")) / 0.35))
    stamp(im, "BALD WEG?", RED, 540, 1060, clamp((t - V.wt("rain", 1, "verschwinden")) / 0.35), rot=-6, size=84)

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, saturn(160, t * 0.05), x, y, k))

DRAW = dict(hook=hook, float=float_, rings=rings, moons=moons, hexagon=hexagon, day=day, wind=wind, rain=rain, outro=outro)

def sfx(V, fx):
    fx.boing(V.lt("float", 1) - 0.3, 0.12, up=False); fx.whoosh(V.lt("float", 1) + 0.2, 0.8, 0.25)
    fx.whoosh(V.wt("rings", 0, "aber"), 1.2, 0.25); fx.ding(V.wt("rings", 0, "10"), 1760, 0.15)
    for k in range(18): fx.pop(V.wt("moons", 0, "fast") - 0.2 + k * 0.09, 1000 + k * 40, 0.05)
    fx.impact(V.wt("moons", 0, "mehr"), 0.4)
    fx.rumble(V.lt("hexagon", 0, end=True), 1.2, 0.25); fx.ding(V.wt("hexagon", 0, "Sechsecks"), 1568, 0.15)
    for k in range(24): fx.tick(V.wt("day", 0, "Tag") + k * 0.1, 0.02)
    fx.rumble(V.lt("wind", 0, end=True), 1.2, 0.3)
    for k in range(10): fx.ding(V.wt("rain", 0, "regnen") + k * 0.25, 2000 + 200 * (k % 3), 0.04, 0.4)
    fx.whistle_down(V.wt("rain", 1, "verschwinden"), 1.2, 0.06)


# Umstellung Helmut + Oxi (16.12.2026)
from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "saturn")
