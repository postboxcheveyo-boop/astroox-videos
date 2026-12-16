from kit import *

THEMES = {"space": ((6, 8, 20), (20, 35, 70)), "cabin": ((40, 45, 55), (80, 85, 95))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=55, bpm=100, seed=151, minor=False)
def theme_for(V, t): return "cabin" if V.at(t)["key"] in ("water", "sleep", "bones", "tears") else "space"
def backdrop_wanted(V, t): return V.at(t)["key"] in ("speed", "sunrise", "taller")
def backdrop(im, t, cy): paste_c(im, earthp(560, t * 0.05), 540, cy)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "ASTRONAUT", lambda im, d, t, x, y, k: astronaut(im, x, y - 20 + 12 * math.sin(t * 1.5), 1.2, k, rot=10 * math.sin(t * 0.8)))

def speed(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    wind_lines(d, t, kin * 0.6, 450, 1000, 30, 1300)
    iss(im, 540, 720 + 8 * math.sin(t * 2), 1.2, kin, rot=-5)
    g = eio((t - V.wt("speed", 0, "28'000") + 0.8) / 1.2)
    pop_text(im, f"{de_num(28000 * g)} km/h", F("black", 120), CREAM, 540, 360, clamp((t - V.wt("speed", 0, "umkreist")) / 0.35))
    d.text((540, 480), "eine Erdumrundung in ~90 Minuten", font=F("bold", 44), fill=A(WHITE, g), anchor="mm")

def sunrise(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ts = V.wt("sunrise", 0, "16") - 0.6
    n = int(16 * clamp((t - ts) / 1.8))
    for i in range(16):
        x = 150 + (i % 8) * 110; y = 640 + (i // 8) * 150
        k = 1.0 if i < n else 0.15
        glow_disc(d, x, y, 22, (255, 190, 80), k * kin, rings=((1.8, 50), (1.3, 110)))
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=A((255, 220, 120), k * kin))
        d.rectangle([x - 50, y, x + 50, y + 40], fill=A((20, 35, 70), kin))
    pop_text(im, f"{n} SONNENAUFGÄNGE", F("black", 76), CREAM, 540, 360, clamp((t - ts) / 0.35))
    d.text((540, 470), "jeden Tag", font=F("black", 56), fill=A(ORANGE, clamp((t - ts) / 0.4)), anchor="mm")

def taller(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("taller", 0, "grösser") + 0.4) / 1.0)
    astronaut(im, 400, 760 - 10 * g, 1.3 * (1 + 0.04 * g), kin)
    d.rectangle([640, 400, 700, 1100], fill=A((240, 240, 240), kin))
    for k in range(15): d.line([640, 420 + k * 45, 670 if k % 2 else 690, 420 + k * 45], fill=A((40, 40, 50), kin), width=4)
    top = 760 - 210 * 1.3 * (1 + 0.04 * g) - 10 * g
    d.line([300, top, 700, top], fill=A(ORANGE, kin), width=6)
    pop_text(im, "+ bis 5 cm", F("black", 110), CREAM, 540, 360, clamp((t - V.wt("taller", 0, "Zentimeter")) / 0.35))
    d.text((880, 760), "Wirbelsäule\ndehnt sich", font=F("bold", 42), fill=A(WHITE, g), anchor="mm", align="center")

def water(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kt = eo((t - V.wt("water", 0, "Trinkwasser")) / 0.5)
    d.rounded_rectangle([150, 560, 380, 900], 30, fill=A((240, 210, 80), kin)); d.text((265, 730), "Urin", font=F("black", 52), fill=A((60, 50, 10), kin), anchor="mm")
    for k in range(6):
        ph = (t * 1.2 + k / 6) % 1
        x = lerp(380, 700, ph); d.ellipse([x - 10, 720 - 10, x + 10, 720 + 10], fill=A(CYAN, kin * (ph if ph < 0.5 else 1 - ph) * 2))
    d.rounded_rectangle([420, 600, 660, 860], 20, fill=A((150, 160, 175), kin)); d.text((540, 730), "Filter", font=F("black", 46), fill=A((30, 30, 40), kin), anchor="mm")
    d.rounded_rectangle([700, 560, 930, 900], 30, fill=A((120, 200, 255), kt)); d.text((815, 730), "Wasser", font=F("black", 48), fill=A((10, 40, 70), kt), anchor="mm")
    pop_text(im, "98 % RECYCELT", F("black", 100), CREAM, 540, 360, clamp((t - V.wt("water", 0, "recycelt")) / 0.35))

def sleep(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.rectangle([140, 440, 940, 1120], fill=A((200, 205, 215), kin))
    for x in (380, 700):
        d.rounded_rectangle([x - 110, 470, x + 110, 1020], 100, fill=A((60, 90, 160), kin))
        d.ellipse([x - 55, 490, x + 55, 600], fill=A((240, 200, 170), kin))
        for y in (640, 900): d.line([x - 130, y, x + 130, y], fill=A((40, 40, 45), kin), width=10)
    for k in range(3):
        y = 560 - ((t * 60 + k * 50) % 110)
        d.text((480 + k * 30, y), "z", font=F("black", 50 + k * 10), fill=A(WHITE, kin * 0.8), anchor="mm")
    pop_text(im, "FESTGEBUNDEN", F("black", 100), CREAM, 540, 300, clamp((t - V.wt("sleep", 0, "festgebunden")) / 0.35))

def bones(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.rectangle([100, 1000, 980, 1030], fill=A((70, 70, 80), kin))
    d.rounded_rectangle([330, 760, 750, 1000], 30, fill=A((40, 40, 50), kin))
    ph = (t * 1.5) % 1; up = math.sin(ph * math.pi)
    astronaut(im, 540, 640 - 40 * up, 0.9, kin)
    d.line([380, 560 - 40 * up, 700, 560 - 40 * up], fill=A((180, 180, 190), kin), width=14)
    for x in (370, 710): d.ellipse([x - 40, 520 - 40 * up, x + 40, 600 - 40 * up], fill=A((60, 60, 70), kin))
    pop_text(im, "2 STUNDEN SPORT", F("black", 90), CREAM, 540, 330, clamp((t - V.wt("bones", 0, "Training")) / 0.35))
    d.text((540, 440), "jeden Tag", font=F("black", 56), fill=A(ORANGE, clamp((t - V.wt("bones", 0, "Training")) / 0.4)), anchor="mm")

def tears(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 740
    d.ellipse([cx - 300, cy - 360, cx + 300, cy + 360], fill=A((240, 205, 175), kin))
    for ex in (cx - 120, cx + 120):
        d.ellipse([ex - 70, cy - 120, ex + 70, cy - 40], fill=A(WHITE, kin)); d.ellipse([ex - 30, cy - 110, ex + 30, cy - 50], fill=A((70, 120, 60), kin))
    d.arc([cx - 100, cy + 100, cx + 100, cy + 200], 200, 340, fill=A((150, 70, 70), kin), width=12)
    g = eio((t - V.wt("tears", 0, "Tränen")) / 2.5)
    r = 10 + 45 * g
    for ex in (cx - 120, cx + 120):
        d.ellipse([ex + 40 - r, cy - 40 - r, ex + 40 + r, cy - 40 + r], fill=(150, 210, 255, 210))
        d.ellipse([ex + 40 - r * 0.5, cy - 40 - r * 0.7, ex + 40 - r * 0.1, cy - 40 - r * 0.3], fill=(240, 250, 255, 220))
    pop_text(im, "KEINE SCHWERKRAFT", F("black", 80), CREAM, 540, 300, clamp((t - V.wt("tears", 0, "nicht")) / 0.35))
    d.text((540, 1160 - 40), "", font=F("bold", 40), fill=A(WHITE, 0), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: astronaut(im, x, y + 12 * math.sin(t * 1.5), 1.0, k, rot=10 * math.sin(t * 0.8)))

DRAW = dict(hook=hook, speed=speed, sunrise=sunrise, taller=taller, water=water, sleep=sleep, bones=bones, tears=tears, outro=outro)

def sfx(V, fx):
    fx.whoosh(V.lt("speed"), 1.5, 0.35); fx.rise(V.wt("speed", 0, "28'000") - 0.8, 1.2, 300, 900, 0.05)
    ts = V.wt("sunrise", 0, "16") - 0.6
    for k in range(16): fx.ding(ts + k * 0.11, 1200 + k * 60, 0.04, 0.5)
    fx.rise(V.wt("taller", 0, "grösser") - 0.4, 1.0, 400, 900, 0.05); fx.ding(V.wt("taller", 0, "Zentimeter"), 1760, 0.15)
    for k in range(6): fx.pop(V.lt("water") + 0.5 + k * 0.4, 600 + k * 30, 0.05)
    fx.ding(V.wt("water", 0, "Trinkwasser"), 1568, 0.15)
    fx.chime(V.lt("sleep") + 0.2, (523, 659, 784), 0.3, 0.05)
    for k in range(5): fx.tick(V.lt("bones") + k * 0.67, 0.08)
    fx.chime(V.wt("tears", 0, "Tränen"), (1319, 1568, 2093), 0.15, 0.06)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "astronaut")
