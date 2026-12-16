from kit import *

THEMES = {"space": ((10, 8, 14), (60, 40, 30)), "hot": ((60, 15, 0), (170, 70, 10)), "cold": ((5, 15, 40), (20, 50, 90))}
STAR_WEIGHT = {"space": 1.0, "cold": 0.8}
MUSIC = dict(root=52, bpm=100, seed=91)
def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "temp": return "hot" if t < V.wt("temp", 0, "nachts") else "cold"
    if k == "ice": return "cold"
    return "space"
def backdrop_wanted(V, t): return V.at(t)["key"] in ("year", "shrink")
def backdrop(im, t, cy): paste_c(im, mercury(560, t * 0.02), 540, cy)

def sun_disc(d, x, y, r, k):
    glow_disc(d, x, y, r, (255, 190, 60), k); d.ellipse([x - r, y - r, x + r, y + r], fill=A((255, 225, 120), k))

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "MERKUR", lambda im, d, t, x, y, k: paste_c(im, mercury(240, t * 0.02), x, y, k))

def small(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    # diameters: Mercury 4879, Moon 3475, Earth 12742 -> scale 0.06 px/km
    k1 = eo((t - V.wt("small", 0, "Merkur") + 0.2) / 0.5); k2 = eo((t - V.wt("small", 0, "Mond") + 0.2) / 0.5)
    paste_c(im, mercury(146, 0.1), 330, 720, k1); d.text((330, 940), "Merkur", font=F("black", 50), fill=A(WHITE, k1), anchor="mm")
    paste_c(im, moon(104, 0.1), 800, 740, k2); d.text((800, 940), "Mond", font=F("black", 50), fill=A(WHITE, k2), anchor="mm")
    pop_text(im, "KLEINSTER PLANET", F("black", 88), CREAM, 540, 340, clamp((t - V.wt("small", 0, "etwas")) / 0.35))

def year(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 680
    sun_disc(d, cx, cy, 80, kin)
    d.ellipse([cx - 260, cy - 160, cx + 260, cy + 160], outline=A(WHITE, 0.35 * kin), width=3)
    g = clamp((t - V.wt("year", 0, "Jahr")) / 2.4)
    a = -math.pi / 2 + 2 * math.pi * eio(g)
    paste_c(im, mercury(36, 0), cx + 260 * math.cos(a), cy + 160 * math.sin(a), kin)
    pop_text(im, f"{int(88 * eio(g))} Tage", F("black", 120), CREAM, 540, 340, clamp((t - V.wt("year", 0, "Jahr")) / 0.35))
    d.text((540, 920), "= 1 Merkurjahr", font=F("bold", 52), fill=A(GOLD, clamp((t - V.wt("year", 0, "88")) / 0.5)), anchor="mm")

def day(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("day", 0, "176") + 0.6) / 1.2)
    box(d, 540, 560, f"{int(176 * g)} Tage", ORANGE, kin, label="Sonnenaufgang → Sonnenaufgang")
    box(d, 540, 860, "88 Tage", CYAN, kin, label="1 Jahr")
    stamp(im, "TAG = 2 JAHRE", RED, 540, 1060, clamp((t - V.wt("day", 1, "zwei")) / 0.35), rot=-6, size=80)

def temp(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tn = V.wt("temp", 0, "nachts")
    hot = eio((t - V.wt("temp", 0, "430") + 0.8) / 1.0)
    cold = eio((t - tn) / 1.2)
    val = 430 * hot - 610 * cold
    col = lerpc((255, 90, 40), (90, 180, 255), cold)
    thermometer(d, 280, 380, 1000, 0.15 + 0.8 * hot * (1 - cold) + 0.05 * (1 - cold), col, kin)
    pop_text(im, f"{int(val):+d} °C".replace("+", "+"), F("black", 140), lerpc((255, 230, 200), (210, 235, 255), cold), 690, 600, kin)
    d.text((690, 740), "Nacht" if t > tn else "Tag", font=F("black", 60), fill=A(col, kin), anchor="mm")

def ice(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    sun_disc(d, 150, 330, 70, kin)
    pts = [(0, 700)] + [(x, 700 + 10 * math.sin(x / 50)) for x in range(0, W + 1, 30)] + [(W, 1150), (0, 1150)]
    d.polygon(pts, fill=A((120, 108, 100), kin))
    d.ellipse([340, 700, 900, 960], fill=A((60, 52, 48), kin))
    d.polygon([(340, 830), (900, 830), (900, 700), (580, 700)], fill=A((120, 108, 100), kin))
    for k in range(6): d.line([150, 330, 300 + k * 80, 700], fill=A((255, 220, 150), 0.25 * kin), width=5)
    ki = eo((t - V.wt("ice", 0, "Eis") + 0.2) / 0.6)
    if ki > 0:
        d.ellipse([420, 850, 820, 940], fill=A((200, 235, 255), ki))
        for k in range(8):
            x = 450 + k * 45; d.polygon([(x, 880), (x + 15, 845 - (k % 3) * 15), (x + 30, 880)], fill=A((235, 250, 255), ki))
    pop_text(im, "EIS!", F("black", 140), CYAN, 700, 460, clamp((t - V.wt("ice", 0, "Eis")) / 0.35))
    d.text((620, 1060), "ewiger Schatten", font=F("bold", 46), fill=A(WHITE, clamp((t - V.wt("ice", 0, "nie")) / 0.5)), anchor="mm")

def speed(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    wind_lines(d, t, kin, 500, 950, 40, 1600, (255, 220, 170))
    x = 540 + 30 * math.sin(t * 8)
    for k in range(8): d.ellipse([x - 120 - k * 40, 700 - 70 + k * 6, x + 20 - k * 40, 700 + 70 - k * 6], fill=A((200, 180, 160), kin * 0.12 * (1 - k / 8)))
    paste_c(im, mercury(110, t * 0.3), x, 700, kin)
    g = eio((t - V.wt("speed", 0, "50") + 0.6) / 1.0)
    pop_text(im, f"{int(47 * g)} km/s", F("black", 130), CREAM, 540, 360, clamp((t - V.wt("speed", 0, "schnellste")) / 0.35))
    d.text((540, 1000), f"= {de_num(170000 * g)} km/h", font=F("black", 56), fill=A(ORANGE, g), anchor="mm")

def shrink(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("shrink", 0, "schrumpft")) / 2.0)
    r = int(lerp(230, 205, g))
    paste_c(im, mercury(r, t * 0.02), 540, 700, kin)
    d.ellipse([540 - 230, 700 - 230, 540 + 230, 700 + 230], outline=A(WHITE, 0.5 * g), width=4)
    for k in range(8):
        a = k * 45 + 22
        x0, y0 = 540 + 260 * math.cos(math.radians(a)), 700 + 260 * math.sin(math.radians(a))
        arrow(d, x0, y0, 540 + 225 * math.cos(math.radians(a)), 700 + 225 * math.sin(math.radians(a)), A(ORANGE, g), 6, 22)
    pop_text(im, "ER SCHRUMPFT", F("black", 100), CREAM, 540, 340, clamp((t - V.wt("shrink", 0, "schrumpft")) / 0.35))
    d.text((540, 1020), "Faltenrisse wie bei einem Apfel", font=F("bold", 44), fill=A(WHITE, clamp((t - V.wt("shrink", 0, "abkühlt")) / 0.5)), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, mercury(210, t * 0.02), x, y, k))

DRAW = dict(hook=hook, small=small, year=year, day=day, temp=temp, ice=ice, speed=speed, shrink=shrink, outro=outro)

def sfx(V, fx):
    fx.pop(V.wt("small", 0, "Merkur"), 700, 0.2); fx.pop(V.wt("small", 0, "Mond"), 900, 0.2)
    fx.whoosh(V.wt("year", 0, "Jahr"), 2.4, 0.05); fx.ding(V.wt("year", 0, "Jahr") + 2.4, 1760, 0.15)
    for k in range(12): fx.tick(V.wt("day", 0, "176") - 0.6 + k * 0.1, 0.05)
    fx.impact(V.wt("day", 1, "zwei"), 0.45)
    fx.sizzle(V.wt("temp", 0, "430") - 0.8, 1.5, 0.06); fx.whistle_down(V.wt("temp", 0, "nachts"), 1.2, 0.07)
    fx.chime(V.wt("ice", 0, "Eis"), (2093, 2637, 3136), 0.08, 0.08)
    fx.whoosh(V.lt("speed") - 0.2, 0.8, 0.4); fx.whoosh(V.lt("speed", 0, end=True), 0.8, 0.35)
    fx.crack(V.wt("shrink", 0, "schrumpft") + 0.5, 0.3); fx.crack(V.wt("shrink", 0, "schrumpft") + 1.3, 0.25)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "merkur")
