from common import *

# ---------------- texture: rusty red with dark regions and polar caps
n1 = fbm((4, 8), 5, 100); n2 = fbm((3, 6), 4, 120)
v = np.clip(n1 * 0.55 + n2 * 0.45, 0, 1)
TEX = palette_map(v * 1.1 - 0.05, [[90, 35, 20], [150, 60, 30], [196, 92, 48], [222, 130, 75], [235, 160, 110]])
dark = (fbm((5, 10), 3, 140) > 0.98) & (np.abs(LAT) < 0.6)
TEX[dark] *= 0.6
cap = np.clip((np.abs(LAT) - 0.86) / 0.06, 0, 1)[..., None] * np.ones((1, TW, 1))
TEX = TEX * (1 - cap) + np.array([245, 240, 235]) * cap
def mars(r, rot, glow=150): return planet(TEX, r, rot, glow_col=(255, 120, 70), rim_col=(255, 170, 120), rim_amt=0.3, glow_amt=glow)

THEMES = {"space": ((14, 6, 20), (75, 25, 20)), "dust": ((110, 50, 25), (190, 100, 50)),
          "dusk": ((20, 30, 60), (150, 120, 110)), "earthsky": ((40, 110, 200), (150, 200, 240))}
STAR_WEIGHT = {"space": 1.0, "dusk": 0.5}
MUSIC = dict(root=55, bpm=94, seed=11)

def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "sunset": return "dusk"
    if k == "storm": return "dust"
    return "space"
def backdrop_wanted(V, t): return V.at(t)["key"] in ("rust", "sol", "gravity")
def backdrop(im, t, cy): paste_c(im, mars(560, t * 0.03), 540, cy)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "MARS", lambda im, d, t, x, y, k: paste_c(im, mars(260, t * 0.04), x, y, k))

def rust(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, mars(170, t * 0.05), 300, 620, kin)
    tr = V.wt("rust", 0, "Rost")
    km = eo((t - V.wt("rust", 0, "Staub") + 0.2) / 0.5)
    if km > 0:
        cx, cy, r = 720, 760, 230 * km
        d.line([400, 680, cx - r * 0.7, cy - r * 0.5], fill=A(WHITE, 0.6 * km), width=5)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 50, 25, int(255 * km)), outline=A(WHITE, km), width=14)
        rng = np.random.default_rng(3)
        for k in range(70):
            a = rng.random() * 6.28; rr = math.sqrt(rng.random()) * (r - 30)
            gx, gy = cx + rr * math.cos(a) + 4 * math.sin(t * 2 + k), cy + rr * math.sin(a)
            s = 8 + rng.random() * 18
            col = [(200, 90, 40), (170, 70, 35), (230, 130, 70), (140, 55, 30)][k % 4]
            d.ellipse([gx - s, gy - s * 0.8, gx + s, gy + s * 0.8], fill=A(col, km))
        d.line([cx + r * 0.7, cy + r * 0.7, cx + r * 1.1, cy + r * 1.1], fill=A(WHITE, km), width=26)
    pop_text(im, "ROST!", F("black", 130), ORANGE, 720, 400, clamp((t - tr) / 0.35))
    pop_text(im, "Eisenoxid", F("bold", 52), CREAM, 720, 500, clamp((t - tr - 0.3) / 0.35))

def volcano(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    base = 1060
    d.rectangle([0, base, W, base + 80], fill=A((90, 40, 25), kin))
    g = eio((t - V.wt("volcano", 0, "Vulkan")) / 1.6)
    # Everest (8.8 km) vs Olympus Mons (~22 km); 1 km = 30 px
    hE, hO = 8.8 * 30 * g, 22 * 30 * g
    d.polygon([(110, base), (230, base - hE), (350, base)], fill=A((150, 160, 175), kin))
    d.polygon([(190, base - hE * 0.8), (230, base - hE), (270, base - hE * 0.8)], fill=A(WHITE, kin * (g > 0.3)))
    d.polygon([(380, base), (560, base - hO * 0.95), (700, base - hO), (840, base - hO * 0.95), (1040, base)], fill=A((200, 90, 50), kin))
    d.polygon([(660, base - hO), (700, base - hO + 25), (740, base - hO)], fill=A((120, 45, 25), kin * (g > 0.2)))
    if g > 0.05:
        d.text((230, base - hE - 40), f"{de_num(8.8 * g, 1)} km", font=F("black", 44), fill=A(WHITE, kin), anchor="mm")
        d.text((710, base - hO - 50), f"{de_num(22 * g, 0)} km", font=F("black", 60), fill=A(GOLD, kin), anchor="mm")
        d.text((230, base + 40), "Everest", font=F("bold", 36), fill=A(WHITE, kin * 0.8), anchor="mm")
        d.text((710, base + 40), "Olympus Mons", font=F("bold", 36), fill=A(WHITE, kin * 0.8), anchor="mm")
    stamp(im, "×2,5", RED, 300, 560, clamp((t - V.wt("volcano", 1, "doppelt")) / 0.35), rot=-10, size=110)

def sunset(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.6)
    sy = 760 + 160 * eio(lt / 5)
    for rr, a in [(330, 0.12), (240, 0.22), (170, 0.35), (120, 0.5)]:
        d.ellipse([540 - rr, sy - rr, 540 + rr, sy + rr], fill=(110, 170, 255, int(255 * a * kin)))
    d.ellipse([540 - 55, sy - 55, 540 + 55, sy + 55], fill=(235, 245, 255, int(255 * kin)))
    pts = [(0, 960)] + [(x_, 950 + 30 * math.sin(x_ / 120) + 12 * math.sin(x_ / 37)) for x_ in range(0, W + 1, 30)] + [(W, 1180), (0, 1180)]
    d.polygon(pts, fill=A((60, 30, 25), kin))
    d.rectangle([0, 1100, W, 1180], fill=A((60, 30, 25), kin))
    pop_text(im, "BLAU!", F("black", 150), (150, 200, 255), 540, 430, clamp((t - V.wt("sunset", 0, "blau")) / 0.35))

def jumper(d, x, ground, h, col, k):
    y = ground - h
    d.ellipse([x - 26, y - 160, x + 26, y - 108], fill=A(col, k))
    d.line([x, y - 108, x, y - 40], fill=A(col, k), width=14)
    d.line([x, y - 90, x - 40, y - 130], fill=A(col, k), width=12); d.line([x, y - 90, x + 40, y - 130], fill=A(col, k), width=12)
    d.line([x, y - 40, x - 26, y], fill=A(col, k), width=12); d.line([x, y - 40, x + 26, y], fill=A(col, k), width=12)

def gravity(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ground = 1050
    for x0, lab, col in ((270, "Erde", (120, 190, 255)), (810, "Mars", ORANGE)):
        d.line([x0 - 170, ground, x0 + 170, ground], fill=A(col, kin), width=8)
        d.text((x0, ground + 45), lab, font=F("black", 50), fill=A(col, kin), anchor="mm")
    tj = V.lt("gravity", 1) - 0.2
    ph = ((t - tj) % 1.6) / 1.6 if t > tj else 0
    hop = math.sin(math.pi * ph) if t > tj else 0
    jumper(d, 270, ground, 160 * hop, (120, 190, 255), kin)
    jumper(d, 810, ground, 470 * hop, ORANGE, kin)
    if t > tj:
        d.line([980, ground, 980, ground - 470], fill=A(WHITE, 0.5), width=4)
        d.line([440, ground, 440, ground - 160], fill=A(WHITE, 0.5), width=4)
    pop_text(im, "38 % Schwerkraft", F("black", 76), CREAM, 540, 360, clamp((t - V.wt("gravity", 0, "schwächer")) / 0.35))
    pop_text(im, "3× HÖHER", F("black", 92), ORANGE, 700, 470, clamp((t - V.wt("gravity", 1, "dreimal")) / 0.35))

def storm(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("storm", 0, "bedecken") + 0.8) / 1.5)
    paste_c(im, mars(250, t * 0.04), 540, 720, kin)
    for rr, a in [(330, 0.35), (290, 0.5), (260, 0.6)]:
        d.ellipse([540 - rr, 720 - rr, 540 + rr, 720 + rr], fill=(210, 140, 80, int(255 * a * g)))
    rng = np.random.default_rng(9)
    for k in range(90):
        y0 = rng.random() * H * 0.62 + 280; sp = 200 + rng.random() * 300
        x0 = (rng.random() * W + t * sp) % (W + 200) - 100
        L = 30 + rng.random() * 60
        d.line([x0, y0, x0 - L, y0 + 6], fill=(240, 180, 120, int(140 * kin)), width=4)
    pop_text(im, "MONATELANG", F("black", 110), CREAM, 540, 370, clamp((t - V.wt("storm", 0, "monatelang")) / 0.35))

def clock_digital(d, cx, cy, txt, col, k, label):
    d.rounded_rectangle([cx - 230, cy - 90, cx + 230, cy + 90], 30, fill=(20, 10, 15, int(220 * k)), outline=A(col, k), width=6)
    d.text((cx, cy), txt, font=F("black", 96), fill=A(col, k), anchor="mm")
    d.text((cx, cy - 130), label, font=F("black", 50), fill=A(WHITE, k), anchor="mm")

def sol(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("sol", 0, "Tag")) / 2.0)
    mins = int(24 * 60 * g)
    clock_digital(d, 540, 500, f"{mins // 60:02d}:{mins % 60:02d}", (120, 190, 255), kin, "Erde")
    mm = int((24 * 60 + 39) * g)
    clock_digital(d, 540, 860, f"{mm // 60:02d}:{mm % 60:02d}", ORANGE, kin, "Mars")
    stamp(im, "+40 MIN", RED, 800, 1020, clamp((t - V.wt("sol", 0, "40")) / 0.35), rot=-8, size=80)

def phobos(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 740
    paste_c(im, mars(190, t * 0.05), cx, cy, kin)
    tb = V.wt("phobos", 1, "zerbrechen")
    shrink = eio((t - V.wt("phobos", 0, "näher") + 0.6) / 4.0)
    r = lerp(390, 225, shrink)
    for k in range(60):
        if k % 2: continue
        d.arc([cx - r, cy - r * 0.42, cx + r, cy + r * 0.42], k * 6, k * 6 + 3, fill=A(WHITE, 0.35 * kin), width=4)
    ang = t * 2.2
    mx, my = cx + r * math.cos(ang), cy + r * 0.42 * math.sin(ang)
    front = math.sin(ang) > 0
    broken = clamp((t - tb) / 0.6)
    if broken <= 0:
        if front or r > 260:
            d.ellipse([mx - 34, my - 24, mx + 34, my + 24], fill=A((150, 130, 115), kin)); d.ellipse([mx - 10, my - 8, mx + 4, my + 4], fill=A((110, 95, 85), kin))
    else:
        for k in range(10):
            a2 = ang - k * 0.09
            px, py = cx + r * math.cos(a2), cy + r * 0.42 * math.sin(a2)
            s = 12 - k * 0.6
            d.ellipse([px - s, py - s, px + s, py + s], fill=A((150, 130, 115), kin * (1 - k / 12)))
    yrs = int(50 * eio((t - V.wt("phobos", 1, "etwa")) / 1.2))
    if t > V.lt("phobos", 1) - 0.1:
        pop_text(im, f"{yrs} Mio. Jahre", F("black", 100), CREAM, 540, 380, clamp((t - V.lt("phobos", 1) + 0.1) / 0.35))
    stamp(im, "ZERBRICHT", RED, 540, 1050, broken, rot=-6, size=84)
    if broken <= 0:
        d.text((mx, my - 50), "Phobos", font=F("bold", 34), fill=A(WHITE, kin * 0.9), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, mars(230, t * 0.04), x, y, k))

DRAW = dict(hook=hook, rust=rust, volcano=volcano, sunset=sunset, gravity=gravity, storm=storm, sol=sol, phobos=phobos, outro=outro)

def sfx(V, fx):
    fx.rise(V.wt("rust", 0, "Staub") - 0.2, 0.6, 500, 900, 0.05); fx.ding(V.wt("rust", 0, "Rost"), 1760, 0.15)
    fx.rumble(V.lt("volcano", 0, end=True) - 0.1, 1.6, 0.35); fx.impact(V.wt("volcano", 1, "doppelt"), 0.6)
    fx.chime(V.lt("sunset") - 0.5, (523, 659, 784, 1047), 0.12, 0.08)
    tj = V.lt("gravity", 1) - 0.2
    for k in range(3): fx.boing(tj + k * 1.6, 0.13)
    fx.rumble(V.lt("storm") - 0.3, 3.5, 0.25)
    for k in range(24): fx.tick(V.wt("sol", 0, "Tag") + k * 0.09, 0.04)
    fx.ding(V.wt("sol", 0, "40"), 1568, 0.15)
    fx.whistle_down(V.wt("phobos", 0, "näher") - 0.2, 1.2, 0.06); fx.crack(V.wt("phobos", 1, "zerbrechen"), 0.45)
