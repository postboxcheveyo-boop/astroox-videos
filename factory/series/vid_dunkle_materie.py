from kit3 import *

THEMES = {"space": ((4, 4, 14), (25, 12, 45)), "void": ((0, 0, 4), (10, 5, 20))}
STAR_WEIGHT = {"space": 1.0, "void": 0.5}
MUSIC = dict(root=45, bpm=84, seed=301)
def theme_for(V, t): return "void" if V.at(t)["key"] in ("invisible", "energy") else "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def halo(d, cx, cy, R, t, k, col=(150, 90, 255)):
    for j in range(10, 0, -1):
        r = R * j / 10 * (1 + 0.02 * math.sin(t * 1.5 + j))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A(col, k * 0.05))

def hook(V, im, d, t, sc):
    def sp(im, d, t, x, y, k):
        halo(d, x, y, 300, t, k); galaxy(d, x, y, 180, t, k, n=600)
        txt(d, (x, y), "?", font=F("black", 160), fill=A(WHITE, k * 0.7), anchor="mm")
    draw_hook_common(V, im, d, t, sc, "DUNKLE MATERIE", sp, pill_col=PINK)

def invisible(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    rng = np.random.default_rng(1)
    for i in range(40):
        x, y = 100 + rng.random() * 880, 450 + rng.random() * 650
        r = 20 + rng.random() * 30
        d.ellipse([x - r, y - r, x + r, y + r], outline=A((255, 255, 255), kin * 0.12), width=3)
    kx = clamp((t - V.wt("invisible", 0, "Licht") + 0.2) / 0.4)
    d.ellipse([420, 680, 660, 800], outline=A(WHITE, kin), width=8); d.ellipse([505, 705, 575, 775], fill=A(WHITE, kin))
    if kx: d.line([400, 840, 680, 640], fill=A(RED, kx), width=16)
    pop_text(im, "UNSICHTBAR", F("black", 130), CREAM, 540, 340, clamp((t - V.wt("invisible", 0, "sehen")) / 0.35))
    txt(d, (540, 460), "kein Licht", font=F("black", 60), fill=A(PINK, kx), anchor="mm")

def five(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kd = clamp((t - V.wt("five", 0, "fünfmal") + 0.2) / 0.6)
    kn = clamp((t - V.wt("five", 0, "normale") + 0.2) / 0.4)
    for i in range(5):
        k = eo((kd * 5 - i) )
        x = 160 + i * 130
        d.rounded_rectangle([x - 50, 880 - 360, x + 50, 880], 16, fill=A((140, 80, 230), k))
    d.rounded_rectangle([880 - 50, 880 - 360, 880 + 50, 880], 16, fill=A((255, 200, 120), kn))
    txt(d, (420, 950), "Dunkle Materie", font=F("black", 44), fill=A(PINK, kd), anchor="mm")
    txt(d, (880, 950), "normal", font=F("black", 44), fill=A(GOLD, kn), anchor="mm")
    pop_text(im, "5× MEHR", F("black", 150), CREAM, 540, 340, clamp((t - V.wt("five", 0, "fünfmal")) / 0.35))

def percent(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("percent", 0, "5") + 0.4) / 1.0)
    cx, cy, R = 540, 760, 280
    parts = [(0.05, (255, 200, 120), "5 % sichtbar"), (0.27, (140, 80, 230), "27 % Dunkle Materie"), (0.68, (50, 40, 90), "68 % Dunkle Energie")]
    a0 = -90
    for frac, col, _ in parts:
        a1 = a0 + 360 * frac * (g if frac == 0.05 else 1)
        d.pieslice([cx - R, cy - R, cx + R, cy + R], a0, a1, fill=A(col, kin))
        a0 = a1
    if g > 0.5:
        txt(d, (cx + 250, cy - R + 10), "5 %", font=F("black", 64), fill=A(GOLD, clamp(g * 2 - 1)), anchor="lm")
    txt(d, (cx + 150, cy + 10), "27 %", font=F("black", 56), fill=A(WHITE, kin), anchor="mm")
    txt(d, (cx - 120, cy + 80), "68 %", font=F("black", 56), fill=A((190, 180, 230), kin), anchor="mm")
    pop_text(im, "NUR 5 %", F("black", 150), CREAM, 540, 345, clamp((t - V.wt("percent", 0, "5")) / 0.35))
    txt(d, (540, 455), "können wir sehen", font=F("black", 56), fill=A(ORANGE, clamp((t - V.wt("percent", 0, "sehen")) / 0.4)), anchor="mm")

def galaxy_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tw = V.wt("galaxy", 0, "auseinanderfliegen")
    fly = eio((t - tw + 0.2) / 1.2)
    rng = np.random.default_rng(2)
    for i in range(700):
        arm = i % 2; rr = rng.random() ** 0.7 * 340
        a = arm * math.pi + rr / 74 + rng.normal(0, 0.28) + t * 0.6
        r = rr * (1 + 1.6 * fly * (rr / 340))
        x, y = 540 + r * math.cos(a), 760 + r * math.sin(a) * 0.5
        if 0 < x < W:
            col = (220, 210, 255) if rr > 120 else (255, 225, 170)
            d.ellipse([x - 2.5, y - 2.5, x + 2.5, y + 2.5], fill=A(col, kin * (1 - fly * 0.5)))
    soft_glow(d, 540, 760, 30, (255, 225, 170), kin)
    pop_text(im, "OHNE SIE:", F("black", 120), CREAM, 540, 345, clamp((t - V.wt("galaxy", 0, "Ohne")) / 0.35))
    stamp(im, "AUSEINANDER!", RED, 540, 460, clamp((t - tw) / 0.35), rot=-5, size=80)

def body(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    stick(d, 540, 1080, 0, CREAM, kin, scale=2.4)
    rng = np.random.default_rng(3)
    for i in range(60):
        y = 380 + rng.random() * 760; x = (rng.random() * W + t * 300 * (0.5 + rng.random())) % (W + 100) - 50
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=A((180, 120, 255), kin * 0.7))
    pop_text(im, "DURCH DICH!", F("black", 130), CREAM, 540, 345, clamp((t - V.wt("body", 0, "Körper")) / 0.35))
    txt(d, (540, 455), "und du merkst nichts", font=F("black", 54), fill=A(PINK, clamp((t - V.wt("body", 0, "merkst")) / 0.4)), anchor="mm")

def lens(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    halo(d, 540, 760, 240, t, kin)
    galaxy(d, 540, 760, 90, t, kin, n=300)
    kl = clamp((t - V.wt("lens", 0, "verbiegt") + 0.2) / 0.6)
    # arcs of a lensed background galaxy
    for j in range(4):
        a0 = j * 90 + 20 + t * 2
        d.arc([540 - 280, 760 - 280, 540 + 280, 760 + 280], a0, a0 + 45, fill=A((120, 190, 255), kl), width=12)
    for s in (-1, 1):
        pts = [(540 + s * 300 * math.sin(u) if False else 80 + u * 920, 760 + s * (60 + 200 * math.exp(-((u - 0.5) / 0.18) ** 2))) for u in np.linspace(0, 1, 40)]
        d.line(pts, fill=A(GOLD, kl * 0.7), width=4)
    magnifier(d, 840, 1040, 60, clamp((t - V.wt("lens", 0, "Lupe") + 0.2) / 0.4))
    pop_text(im, "LICHT WIRD GEBOGEN", F("black", 84), CREAM, 540, 340, kl)

def energy(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    te = V.wt("energy", 0, "auseinander")
    z = 1 + 0.6 * eio((t - te + 0.5) / 2.0)
    rng = np.random.default_rng(12)
    for i in range(12):
        a = rng.random() * 6.283; r0 = 80 + rng.random() * 280; r = r0 * z
        x, y = 540 + r * math.cos(a), 760 + r * math.sin(a) * 1.2
        if 0 < x < W and 330 < y < 1200: galaxy(d, x, y, 34, t, kin, n=80, seed=i)
    for a in range(6):
        ang = a * math.pi / 3
        arrow(d, 540 + math.cos(ang) * 120, 760 + math.sin(ang) * 120, 540 + math.cos(ang) * (120 + 200 * (z - 1) * 2), 760 + math.sin(ang) * (120 + 200 * (z - 1) * 2), A(PINK, kin), 8, 30)
    pop_text(im, "DUNKLE ENERGIE", F("black", 104), CREAM, 540, 345, clamp((t - V.wt("energy", 0, "Dunkle")) / 0.35))
    txt(d, (540, 455), "noch rätselhafter", font=F("black", 54), fill=A(PINK, kin), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: (halo(d, x, y, 240, t, k), galaxy(d, x, y, 150, t, k, n=500)))

DRAW = dict(hook=hook, invisible=invisible, five=five, percent=percent, galaxy=galaxy_, body=body, lens=lens, energy=energy, outro=outro)

def sfx(V, fx):
    fx.drone(V.lt("invisible"), 3.0, 55, 0.03); fx.buzzer(V.wt("invisible", 0, "Licht"), 0.06)
    for i in range(5): fx.pop(V.wt("five", 0, "fünfmal") - 0.2 + i * 0.12, 600 + i * 80, 0.15)
    fx.ding(V.wt("percent", 0, "5"), 1568, 0.12)
    fx.whoosh(V.wt("galaxy", 0, "auseinanderfliegen") - 0.2, 1.2, 0.3)
    fx.whoosh(V.lt("body") + 0.3, 1.5, 0.12)
    fx.rise(V.wt("lens", 0, "verbiegt") - 0.2, 0.8, 400, 900, 0.04); fx.ding(V.wt("lens", 0, "Lupe"), 2093, 0.1)
    fx.rumble(V.lt("energy", 0, end=True), 1.5, 0.25)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "dunkle-materie")
