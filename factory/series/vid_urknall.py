from kit3 import *

THEMES = {"space": ((6, 4, 18), (35, 15, 45)), "fire": ((90, 30, 0), (200, 90, 20)), "white": ((60, 50, 70), (140, 110, 120)), "room": ((40, 30, 30), (70, 55, 50))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=48, bpm=90, seed=211)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"hot": "fire", "tv": "room"}.get(k, "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def bang(d, cx, cy, R, t, k, n=160, seed=4):
    rng = np.random.default_rng(seed)
    soft_glow(d, cx, cy, R * 0.25, (255, 230, 170), k, rings=((3.0, 25), (2.0, 50), (1.4, 110)))
    d.ellipse([cx - R * 0.25, cy - R * 0.25, cx + R * 0.25, cy + R * 0.25], fill=A((255, 250, 235), k))
    for i in range(n):
        a = rng.random() * 6.283; sp = 0.3 + rng.random() * 0.7
        r = R * sp * (0.4 + 0.6 * ((t * 0.25 + rng.random()) % 1))
        x, y = cx + r * math.cos(a), cy + r * math.sin(a); s = 2 + rng.random() * 4
        c = lerpc((255, 240, 200), (150, 120, 255), r / R)
        d.ellipse([x - s, y - s, x + s, y + s], fill=A(c, k * (1 - r / R * 0.6)))

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "URKNALL", lambda im, d, t, x, y, k: bang(d, x, y, 330, t, k))

def age(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    bang(d, 540, 720, 360, t, kin)
    g = eio((t - V.wt("age", 0, "13") + 0.5) / 1.4)
    pop_text(im, f"{de_num(13.8 * g, 1)} Mrd.", F("black", 130), CREAM, 540, 360, clamp((t - V.wt("age", 0, "Universum")) / 0.35))
    txt(d, (540, 480), "Jahre alt", font=F("black", 60), fill=A(ORANGE, clamp((t - V.wt("age", 0, "13")) / 0.4)), anchor="mm")

def nobang(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    t2 = V.lt("nobang", 1)
    if t < t2 - 0.2:
        k = kin * (1 - eio((t - t2 + 0.6) / 0.4))
        bang(d, 540, 720, 300, t, k, 80)
        kx = clamp((t - V.wt("nobang", 0, "keine")) / 0.3)
        if kx > 0:
            d.line([300, 480, 780, 960], fill=A(RED, kx), width=30); d.line([780, 480, 300, 960], fill=A(RED, kx), width=30)
    else:
        g = eio((t - t2) / 2.2); sp = lerp(60, 100, g)
        k = clamp((t - t2 + 0.2) / 0.4)
        for i in range(-4, 5):
            d.line([540 + i * sp, 720 - 4.5 * sp, 540 + i * sp, 720 + 4.5 * sp], fill=A(CYAN, k * 0.6), width=3)
            d.line([540 - 4.5 * sp, 720 + i * sp, 540 + 4.5 * sp, 720 + i * sp], fill=A(CYAN, k * 0.6), width=3)
        for (i, j) in [(-2, -1), (1, 2), (3, -2), (-3, 2), (0, 0)]:
            soft_glow(d, 540 + i * sp, 720 + j * sp, 14, GOLD, k, rings=((2, 60), (1.4, 120)))
            d.ellipse([540 + i * sp - 12, 720 + j * sp - 12, 540 + i * sp + 12, 720 + j * sp + 12], fill=A(CREAM, k))
        for a in range(4):
            ang = a * math.pi / 2 + math.pi / 4
            arrow(d, 540 + math.cos(ang) * 200, 720 + math.sin(ang) * 200, 540 + math.cos(ang) * (200 + 160 * g), 720 + math.sin(ang) * (200 + 160 * g), A(ORANGE, k), 8, 30)
    pop_text(im, "KEINE EXPLOSION", F("black", 96), CREAM, 540, 340, clamp((t - V.wt("nobang", 0, "keine")) / 0.35))
    if t > t2: pop_text(im, "Der Raum dehnt sich", F("bold", 60), ORANGE, 540, 450, clamp((t - V.wt("nobang", 1, "Raum")) / 0.35))

def hot(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    thermometer(d, 300, 400, 1000, eio((t - V.wt("hot", 0, "Billionen") + 0.5) / 1.0), (255, 90, 30), kin)
    rng = np.random.default_rng(5)
    for i in range(50):
        x = 520 + rng.random() * 480; y = (1100 - (t * 200 * (0.5 + rng.random()) + rng.random() * 800) % 800)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=A((255, 220, 120), kin * 0.6))
    pop_text(im, "1'000'000'000'000 °C", F("black", 54), CREAM, 700, 600, clamp((t - V.wt("hot", 0, "Billionen")) / 0.35))
    txt(d, (680, 700), "Billionen Grad", font=F("black", 60), fill=A(ORANGE, clamp((t - V.wt("hot", 0, "Billionen") - 0.2) / 0.4)), anchor="mm")
    stamp(im, "HEISS!", RED, 680, 880, clamp((t - V.wt("hot", 0, "heiss")) / 0.35), rot=-6, size=110)

def atom(d, cx, cy, s, t, k):
    d.ellipse([cx - 22 * s, cy - 22 * s, cx + 22 * s, cy + 22 * s], fill=A((255, 120, 80), k))
    for j in range(3):
        rot = j * math.pi / 3
        pts = [(cx + 120 * s * math.cos(u) * math.cos(rot) - 45 * s * math.sin(u) * math.sin(rot), cy + 120 * s * math.cos(u) * math.sin(rot) + 45 * s * math.sin(u) * math.cos(rot)) for u in np.linspace(0, 6.3, 50)]
        d.line(pts, fill=A(CYAN, k * 0.8), width=max(2, int(4 * s)))
        u = t * 3 + j * 2
        ex, ey = cx + 120 * s * math.cos(u) * math.cos(rot) - 45 * s * math.sin(u) * math.sin(rot), cy + 120 * s * math.cos(u) * math.sin(rot) + 45 * s * math.sin(u) * math.cos(rot)
        d.ellipse([ex - 10 * s, ey - 10 * s, ex + 10 * s, ey + 10 * s], fill=A(WHITE, k))

def atoms(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ka = eo((t - V.wt("atoms", 0, "Atome") + 0.2) / 0.5)
    atom(d, 540, 720, 2.0, t, ka)
    g = eio((t - V.wt("atoms", 0, "380") + 0.6) / 1.2)
    pop_text(im, f"{de_num(380000 * g)} Jahre", F("black", 110), CREAM, 540, 360, clamp((t - V.wt("atoms", 0, "erst")) / 0.35))
    txt(d, (540, 1020), "erst dann gab es die ersten Atome", font=F("bold", 44), fill=A(WHITE, ka * 0.85), anchor="mm")

def tv_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tv(d, 540, 720, 640, 480, kin, t)
    pop_text(im, "~1 % vom Urknall", F("black", 96), CREAM, 540, 340, clamp((t - V.wt("tv", 0, "Urknall")) / 0.35))
    txt(d, (540, 1080), "Fernsehrauschen", font=F("black", 54), fill=A(ORANGE, clamp((t - V.wt("tv", 0, "Rauschen")) / 0.4)), anchor="mm")

def expand(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tf = V.wt("expand", 0, "immer")
    z = 1 + 0.08 * lt + 0.25 * max(0, t - tf) ** 1.6
    rng = np.random.default_rng(12)
    for i in range(14):
        a = rng.random() * 6.283; r0 = 60 + rng.random() * 300
        r = r0 * z; x, y = 540 + r * math.cos(a), 720 + r * math.sin(a) * 1.2
        if 0 < x < W and 200 < y < 1250:
            galaxy(d, x, y, 40 + rng.random() * 30, t, kin, n=110, seed=i)
    pop_text(im, "IMMER SCHNELLER", F("black", 100), CREAM, 540, 340, clamp((t - tf) / 0.35))

def center(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kq = clamp((t - V.wt("center", 0, "Zentrum")) / 0.3)
    txt(d, (540, 720), "?", font=F("black", 400), fill=A(GOLD, kq * (1 - clamp((t - V.wt("center", 0, "überall")) / 0.4))), anchor="mm")
    ko = clamp((t - V.wt("center", 0, "überall")) / 0.4)
    if ko > 0:
        rng = np.random.default_rng(3)
        for i in range(24):
            x, y = 120 + rng.random() * 840, 420 + rng.random() * 680
            ph = (t * 0.6 + rng.random()) % 1
            d.ellipse([x - 70 * ph, y - 70 * ph, x + 70 * ph, y + 70 * ph], outline=A(CYAN, ko * (1 - ph)), width=4)
            d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=A(CREAM, ko))
    pop_text(im, "KEIN ZENTRUM", F("black", 110), CREAM, 540, 340, kq)
    stamp(im, "ÜBERALL", RED, 540, 1080, clamp((t - V.wt("center", 0, "gleichzeitig")) / 0.35), rot=-6, size=90)

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: bang(d, x, y, 280, t, k))

DRAW = dict(hook=hook, age=age, nobang=nobang, hot=hot, atoms=atoms, tv=tv_, expand=expand, center=center, outro=outro)

def sfx(V, fx):
    fx.impact(V.wt("age", 0, "13") - 0.4, 0.4); fx.rise(V.wt("age", 0, "13") - 0.5, 1.4, 200, 900, 0.05)
    fx.buzzer(V.wt("nobang", 0, "keine"), 0.08); fx.whoosh(V.lt("nobang", 1, end=True), 1.0, 0.2)
    fx.sizzle(V.wt("hot", 0, "Billionen") - 0.4, 1.6, 0.06); fx.impact(V.wt("hot", 0, "heiss"), 0.35)
    fx.chime(V.wt("atoms", 0, "Atome"), (1568, 2093, 2637), 0.07, 0.08)
    for k in range(12): fx.tick(V.wt("atoms", 0, "380") - 0.6 + k * 0.1, 0.04)
    fx.drone(V.lt("tv"), 2.0, 110, 0.03)
    fx.whoosh(V.wt("expand", 0, "immer"), 1.4, 0.25)
    fx.ding(V.wt("center", 0, "Zentrum"), 1320, 0.12); fx.chime(V.wt("center", 0, "überall"), (2093, 2637, 3136, 4186), 0.06, 0.07)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "urknall")
