from kit import *

THEMES = {"space": ((8, 8, 16), (40, 40, 60)), "surface": ((5, 5, 10), (30, 30, 40))}
STAR_WEIGHT = {"space": 1.0, "surface": 1.0}
MUSIC = dict(root=50, bpm=88, seed=71)
def theme_for(V, t): return "surface" if V.at(t)["key"] in ("walk", "steps", "weight") else "space"
def backdrop_wanted(V, t): return V.at(t)["key"] in ("side",)
def backdrop(im, t, cy): paste_c(im, earthp(560, t * 0.03), 540, cy)

def ground(d, k, y=1060):
    pts = [(0, y)] + [(x_, y - 15 * math.sin(x_ / 140) - 8 * math.sin(x_ / 47)) for x_ in range(0, W + 1, 30)] + [(W, 1180), (0, 1180)]
    d.polygon(pts, fill=A((150, 150, 155), k))
    for i in range(7):
        cx = 80 + i * 150; cy = y + 50 + (i % 3) * 18
        d.ellipse([cx - 40, cy - 10, cx + 40, cy + 10], fill=A((115, 115, 120), k))

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "MOND", lambda im, d, t, x, y, k: paste_c(im, moon(250, t * 0.02), x, y, k))

def away(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("away", 0, "entfernt")) / 3.0)
    paste_c(im, earthp(120, t * 0.05), 230, 700, kin)
    mx = lerp(700, 900, g)
    paste_c(im, moon(60, 0), mx, 700, kin)
    d.line([360, 700, mx - 70, 700], fill=A(WHITE, 0.3 * kin), width=4)
    pop_text(im, "+3,8 cm", F("black", 130), CREAM, 540, 380, clamp((t - V.wt("away", 0, "4")) / 0.35))
    d.text((540, 500), "pro Jahr", font=F("bold", 56), fill=A(ORANGE, clamp((t - V.wt("away", 0, "4")) / 0.5)), anchor="mm")
    d.text((540, 960), "so schnell wie Fingernägel wachsen", font=F("bold", 44), fill=A(WHITE, clamp((t - V.wt("away", 0, "von")) / 0.5) * 0.85), anchor="mm")

def side(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 680
    paste_c(im, earthp(110, t * 0.15), cx, cy, kin)
    a = t * 0.8
    mx, my = cx + 330 * math.cos(a), cy + 330 * math.sin(a) * 0.6
    d.ellipse([cx - 330, cy - 198, cx + 330, cy + 198], outline=A(WHITE, 0.3 * kin), width=3)
    mn = moon(60, -a / (2 * math.pi))
    paste_c(im, mn, mx, my, kin)
    # a fixed marker on the moon always facing Earth
    fx_, fy_ = mx - 50 * math.cos(a), my - 50 * math.sin(a) * 0.6
    d.ellipse([fx_ - 10, fy_ - 10, fx_ + 10, fy_ + 10], fill=A(ORANGE, kin))
    pop_text(im, "IMMER DIESELBE SEITE", F("black", 74), CREAM, 540, 330, clamp((t - V.wt("side", 0, "dieselbe")) / 0.35))

def gap(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(70, t * 0.05), 90, 700, kin)
    paste_c(im, moon(20, 0), 1010, 700, kin)
    # planet diameters (km): Jupiter 139820, Saturn 116460, Uranus 50724, Neptune 49244, Mars 6779, Venus 12104, Mercury 4879; total ~380000 vs 384400
    sizes = [("Merkur", 4879, (160, 150, 140)), ("Venus", 12104, (230, 190, 120)), ("Mars", 6779, (210, 100, 60)), ("Jupiter", 139820, (210, 170, 120)),
             ("Saturn", 116460, (230, 210, 160)), ("Uranus", 50724, (150, 220, 230)), ("Neptun", 49244, (80, 120, 230))]
    scale = (995 - 165) / 384400
    x = 165
    g = clamp((t - V.wt("gap", 0, "alle")) / 1.8)
    for i, (nm, dia, col) in enumerate(sizes):
        w = dia * scale
        ki = eo((g * len(sizes) - i) / 1.0)
        if ki > 0:
            r = w / 2
            d.ellipse([x, 700 - r, x + w, 700 + r], fill=A(col, ki))
            if w > 60: d.text((x + w / 2, 700 + r + 30), nm, font=F("bold", 30), fill=A(WHITE, ki), anchor="mm")
        x += w
    d.text((540, 960), "384'400 km", font=F("black", 64), fill=A(CREAM, kin), anchor="mm")
    pop_text(im, "ALLE PASSEN!", F("black", 104), ORANGE, 540, 380, clamp((t - V.wt("gap", 0, "passen")) / 0.35))

def walk(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ground(d, kin)
    paste_c(im, earthp(60, t * 0.05), 930, 560, kin)
    n = int(12 * eio((t - V.wt("walk", 0, "12") + 0.4) / 1.0))
    for i in range(n):
        x = 110 + (i % 6) * 172; y = 820 + (i // 6) * 150
        astronaut(im, x, y, 0.42, 1.0)
    d.line([300, 700, 300, 560], fill=A(WHITE, kin), width=6); d.rectangle([300, 560, 400, 620], fill=A((220, 60, 60), kin))
    pop_text(im, f"{n} MENSCHEN", F("black", 104), CREAM, 540, 330, clamp((t - V.wt("walk", 0, "12")) / 0.35))

def steps(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ground(d, kin, 1000)
    d.rectangle([0, 600, W, 1000], fill=A((160, 160, 165), kin))
    for i in range(6):
        k = eo((lt - 0.3 - i * 0.25) / 0.3)
        x, y = 200 + i * 130, 900 - i * 50 + (40 if i % 2 else 0)
        sp = Image.new("RGBA", (90, 170), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
        ds.rounded_rectangle([5, 5, 85, 165], 40, fill=(110, 110, 115))
        for j in range(6): ds.line([10, 20 + j * 25, 80, 20 + j * 25], fill=(90, 90, 95), width=8)
        sp = sp.rotate(-30, expand=True)
        paste_c(im, sp, x, y, k)
    pop_text(im, "MILLIONEN JAHRE", F("black", 90), CREAM, 540, 360, clamp((t - V.wt("steps", 0, "Millionen")) / 0.35))
    if t > V.wt("steps", 0, "Wind"): stamp(im, "KEIN WIND", RED, 540, 540, clamp((t - V.wt("steps", 0, "Wind")) / 0.35), rot=-6, size=74)

def birth(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    th = V.wt("birth", 0, "rammte")
    g = clamp((t - (th - 1.6)) / 1.6)
    paste_c(im, planet(TEX_MERCURY * 0.6 + np.array([120, 40, 20]) * 0.4, 170, t * 0.05, glow_col=(255, 120, 60), rim_col=(255, 150, 80), glow_amt=150), 620, 720, kin)
    if g < 1:
        x, y = lerp(140, 470, eio(g)), lerp(330, 600, eio(g))
        paste_c(im, mercury(70, 0.3), x, y, kin)
    else:
        e = clamp((t - th) / 1.8)
        glow_disc(d, 480, 620, 60 + 80 * e, (255, 200, 120), 1 - e)
        rng = np.random.default_rng(5)
        for k in range(80):
            a = rng.random() * 6.28; sp = 100 + rng.random() * 400
            x, y = 480 + math.cos(a) * sp * e, 620 + math.sin(a) * sp * e
            s = 4 + rng.random() * 8
            d.ellipse([x - s, y - s, x + s, y + s], fill=A((255, 170 - int(60 * e), 90), 1 - e * 0.6))
    pop_text(im, "BOOM!", F("black", 150), ORANGE, 540, 330, clamp((t - th) / 0.3))

def weight(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    for cx, lab, kg, col, t_on in ((300, "Erde", 60, (120, 190, 255), V.wt("weight", 0, "wiegst")), (780, "Mond", 10, (200, 200, 205), V.wt("weight", 0, "Sechstel"))):
        k = eo((t - t_on + 0.3) / 0.5)
        d.rounded_rectangle([cx - 170, 860, cx + 170, 960], 30, fill=A((60, 60, 70), k))
        d.rounded_rectangle([cx - 120, 760, cx + 120, 860], 20, fill=A((230, 230, 235), k))
        val = int(kg * eio((t - t_on) / 0.8)) if t > t_on else 0
        d.text((cx, 810), f"{val} kg", font=F("black", 64), fill=A((30, 30, 40), k), anchor="mm")
        d.text((cx, 1010), lab, font=F("black", 52), fill=A(col, k), anchor="mm")
        stick(d, cx, 760, 0, col, k, arms_up=(lab == "Mond"))
    pop_text(im, "NUR 1/6", F("black", 130), CREAM, 540, 360, clamp((t - V.wt("weight", 0, "Sechstel")) / 0.35))

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, moon(210, t * 0.02), x, y, k))

DRAW = dict(hook=hook, away=away, side=side, gap=gap, walk=walk, steps=steps, birth=birth, weight=weight, outro=outro)

def sfx(V, fx):
    fx.whoosh(V.wt("away", 0, "entfernt"), 2.5, 0.2); fx.ding(V.wt("away", 0, "4"), 1760, 0.15)
    fx.chime(V.wt("side", 0, "dieselbe"), (1047, 1319, 1568), 0.1, 0.08)
    for k in range(7): fx.pop(V.wt("gap", 0, "alle") + k * 0.26, 600 + k * 120, 0.12)
    fx.ding(V.wt("gap", 0, "passen"), 2093, 0.15)
    for k in range(12): fx.pop(V.wt("walk", 0, "12") - 0.4 + k * 0.085, 900 + k * 50, 0.07)
    for k in range(6): fx.tick(V.S("steps")["start"] + 0.3 + k * 0.25, 0.12)
    fx.whistle_down(V.wt("birth", 0, "rammte") - 1.6, 1.6, 0.07); fx.impact(V.wt("birth", 0, "rammte"), 0.9)
    fx.boing(V.wt("weight", 0, "Sechstel"), 0.14)


# Umstellung Helmut + Oxi (16.12.2026)
from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "mond")
