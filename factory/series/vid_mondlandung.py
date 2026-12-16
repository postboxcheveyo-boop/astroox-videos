from kit3 import *

THEMES = {"space": ((6, 6, 16), (30, 30, 45)), "surface": ((4, 4, 10), (25, 25, 35)), "room": ((45, 35, 30), (80, 65, 55))}
STAR_WEIGHT = {"space": 1.0, "surface": 1.0}
MUSIC = dict(root=52, bpm=92, seed=281, minor=False)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"tv": "room", "computer": "room"}.get(k, "surface" if k in ("date", "first", "flag", "mirror", "fuel") else "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def surface(d, k, y=1060):
    pts = [(0, y)] + [(x_, y - 14 * math.sin(x_ / 90) - 8 * math.sin(x_ / 23)) for x_ in range(0, W + 1, 20)] + [(W, 1250), (0, 1250)]
    d.polygon(pts, fill=A((150, 150, 155), k))
    for (cx, cy, r) in [(180, 1120, 50), (640, 1150, 70), (930, 1100, 34)]:
        d.ellipse([cx - r, cy - r * 0.3, cx + r, cy + r * 0.3], fill=A((115, 115, 120), k))

def hook(V, im, d, t, sc):
    def sp(im, d, t, x, y, k):
        paste_c(im, moon(170, 0.1), x, y - 40, k)
        lander(d, x + 120, y - 120, 0.6, k)
    draw_hook_common(V, im, d, t, sc, "MONDLANDUNG", sp)

def date(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(70, t * 0.05), 820, 520, kin)
    surface(d, kin)
    tl = V.wt("date", 0, "landeten")
    y = lerp(560, 960, eio((t - sc["start"]) / max(0.5, tl - sc["start"] + 0.3)))
    if y < 955:
        d.polygon([(470, y + 10), (610, y + 10), (560, y + 90), (520, y + 90)], fill=A((255, 180, 80), kin * 0.6))
    lander(d, 540, y, 1.0, kin)
    pop_text(im, "20. JULI 1969", F("black", 110), CREAM, 540, 340, clamp((t - V.wt("date", 0, "20")) / 0.35))

def first(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    surface(d, kin)
    lander(d, 760, 960, 0.9, kin)
    astronaut(im, 380, 900 - 8 * abs(math.sin(t * 2.5)), 1.0, kin)
    for j in range(3): d.ellipse([440 + j * 60, 1065, 470 + j * 60, 1078], fill=A((100, 100, 105), kin))
    pop_text(im, "NEIL ARMSTRONG", F("black", 96), CREAM, 540, 340, clamp((t - V.wt("first", 0, "Neil")) / 0.35))
    txt(d, (540, 450), "der erste Mensch auf dem Mond", font=F("black", 46), fill=A(ORANGE, clamp((t - V.wt("first", 0, "erste")) / 0.4)), anchor="mm")

def computer(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kc = clamp((t - V.wt("computer", 0, "Bordcomputer") + 0.2) / 0.4)
    d.rounded_rectangle([110, 600, 500, 900], 20, fill=A((150, 150, 140), kc))
    d.rectangle([150, 640, 460, 720], fill=A((30, 40, 30), kc))
    txt(d, (305, 680), "VERB 16", font=F("black", 40), fill=A(LIME, kc), anchor="mm")
    for i in range(3):
        for j in range(5):
            d.rounded_rectangle([150 + j * 62, 740 + i * 50, 196 + j * 62, 780 + i * 50], 6, fill=A((220, 220, 210), kc))
    txt(d, (305, 950), "1969", font=F("black", 50), fill=A(WHITE, kc), anchor="mm")
    kp = clamp((t - V.wt("computer", 0, "Handy") + 0.2) / 0.4)
    phone(d, 780, 750, 1.0, kp)
    txt(d, (780, 970), "heute", font=F("black", 50), fill=A(WHITE, kp), anchor="mm")
    txt(d, (540, 750), "<", font=F("black", 120), fill=A(GOLD, kp), anchor="mm")
    pop_text(im, "SCHWÄCHER ALS", F("black", 104), CREAM, 540, 340, clamp((t - V.wt("computer", 0, "schwächer")) / 0.35))
    txt(d, (540, 450), "jedes heutige Handy", font=F("black", 56), fill=A(ORANGE, kp), anchor="mm")

def fuel(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    surface(d, kin)
    lander(d, 300, 1000 - 30 * math.sin(clamp(lt / 4) * math.pi) * 0, 0.8, kin)
    g = clamp((t - V.wt("fuel", 0, "Treibstoff") + 0.2) / 2.0)
    x0, y0 = 520, 620
    d.rounded_rectangle([x0, y0, x0 + 400, y0 + 70], 20, outline=A(WHITE, kin), width=6)
    lvl = lerp(0.4, 0.04, eio(g))
    d.rounded_rectangle([x0 + 10, y0 + 10, x0 + 10 + 380 * lvl, y0 + 60], 14, fill=A(RED, kin * (0.6 + 0.4 * (math.sin(t * 10) > 0))))
    txt(d, (x0 + 200, y0 + 120), "Treibstoff", font=F("black", 44), fill=A(WHITE, kin), anchor="mm")
    sec = int(lerp(60, 25, eio(g)))
    pop_text(im, f"< 30 SEKUNDEN", F("black", 104), CREAM, 540, 340, clamp((t - V.wt("fuel", 0, "30")) / 0.35))
    txt(d, (720, 900), f"0:{sec:02d}", font=F("black", 110), fill=A(RED, kin), anchor="mm")

def tv_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tv(d, 540, 720, 560, 420, kin, t, noise=False)
    # grey moon picture on the screen
    d.rectangle([270, 520, 810, 920], fill=A((70, 70, 70), kin))
    d.polygon([(270, 820), (810, 800), (810, 920), (270, 920)], fill=A((130, 130, 130), kin))
    astronaut(im, 500, 760, 0.55, kin)
    rng = np.random.default_rng(int(t * 15))
    for _ in range(80):
        x, y = 270 + rng.random() * 540, 520 + rng.random() * 400
        d.rectangle([x, y, x + 5, y + 2], fill=(200, 200, 200, int(120 * kin)))
    g = eio((t - V.wt("tv", 0, "600") + 0.6) / 1.2)
    pop_text(im, f"{int(600 * g)} MIO.", F("black", 130), CREAM, 540, 345, clamp((t - V.wt("tv", 0, "Rund")) / 0.35))
    txt(d, (540, 1080), "schauten live zu", font=F("black", 54), fill=A(ORANGE, clamp((t - V.wt("tv", 0, "live")) / 0.4)), anchor="mm")

def flag_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    surface(d, kin)
    tr = V.wt("flag", 0, "Rückstart")
    up = eo((t - tr) / 1.2)
    lander(d, 700, 980 - 900 * up ** 2, 0.9, kin * (1 - clamp((up - 0.6) / 0.3)))
    if 0 < up < 1:
        d.polygon([(660, 990 - 900 * up ** 2), (740, 990 - 900 * up ** 2), (760, 1060), (640, 1060)], fill=A((255, 190, 90), 0.5 * kin))
    tilt = eio((t - V.wt("flag", 0, "um") + 0.3) / 0.6) * 1.35
    flag(d, 330, 1060, 1.0, kin, wave=0.0, tilt=-tilt)
    pop_text(im, "UMGEFALLEN!", F("black", 130), CREAM, 540, 340, clamp((t - V.wt("flag", 0, "um")) / 0.35))

def mirror(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(110, t * 0.05), 220, 960, kin)
    paste_c(im, moon(90, 0.1), 860, 520, kin)
    km = clamp((t - V.wt("mirror", 0, "Spiegel") + 0.2) / 0.4)
    if km:
        d.rectangle([830, 600, 890, 640], fill=A((200, 220, 255), km), outline=A(WHITE, km), width=3)
    kl = clamp((t - V.wt("mirror", 0, "Lasern") + 0.1) / 0.3)
    if kl:
        ph = (t * 1.2) % 1
        x0, y0, x1, y1 = 280, 900, 850, 610
        if ph < 0.5: u = ph * 2; d.line([x0, y0, lerp(x0, x1, u), lerp(y0, y1, u)], fill=A(RED, kl), width=6)
        else: u = (ph - 0.5) * 2; d.line([x1, y1, lerp(x1, x0, u), lerp(y1, y0, u)], fill=A(RED, kl), width=6)
    pop_text(im, "SPIEGEL AUF DEM MOND", F("black", 78), CREAM, 540, 345, km)
    txt(d, (540, 455), "Abstand auf Zentimeter genau", font=F("black", 46), fill=A(ORANGE, clamp((t - V.wt("mirror", 0, "Abstand")) / 0.4)), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: (paste_c(im, moon(150, 0.1), x, y, k), lander(d, x + 110, y - 100, 0.5, k)))

DRAW = dict(hook=hook, date=date, first=first, computer=computer, fuel=fuel, tv=tv_, flag=flag_, mirror=mirror, outro=outro)

def sfx(V, fx):
    fx.rumble(V.lt("date"), 2.0, 0.2); fx.impact(V.wt("date", 0, "landeten") + 0.3, 0.4)
    fx.chime(V.wt("first", 0, "erste"), (1319, 1568, 2093), 0.08, 0.07)
    fx.pop(V.wt("computer", 0, "Bordcomputer"), 700, 0.2); fx.pop(V.wt("computer", 0, "Handy"), 1000, 0.2)
    for k in range(6): fx.beep(V.wt("fuel", 0, "Treibstoff") + k * 0.35, 1200, 0.08, 0.05)
    fx.ding(V.wt("tv", 0, "600") + 0.6, 1568, 0.12)
    fx.rumble(V.wt("flag", 0, "Rückstart"), 1.2, 0.3); fx.whoosh(V.wt("flag", 0, "um") - 0.2, 0.6, 0.2)
    fx.ding(V.wt("mirror", 0, "Spiegel"), 2093, 0.1)
    for k in range(4): fx.beep(V.wt("mirror", 0, "Lasern") + k * 0.84, 2400, 0.05, 0.03)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "mondlandung")
