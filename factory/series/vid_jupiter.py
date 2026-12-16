from common import *

# ---------------- texture: cream / brown bands with turbulence and the Great Red Spot
n1 = fbm((3, 12), 5, 200); n2 = fbm((6, 12), 3, 220)
bands = np.sin(LAT * 22 + n1 * 2.2) * 0.5 + 0.5
fine = np.sin(LAT * 60 + n2 * 4) * 0.5 + 0.5
v = np.clip(bands * 0.75 + fine * 0.25, 0, 1)
TEX = palette_map(v, [[120, 75, 50], [175, 120, 80], [215, 175, 130], [240, 220, 190], [250, 240, 225]])
yy, xx = np.mgrid[0:TH, 0:TW]
sx, sy = TW * 0.35, TH * 0.66
dd = ((xx - sx) / 70) ** 2 + ((yy - sy) / 34) ** 2
swirl = np.sin(np.sqrt(dd) * 6 - np.arctan2(yy - sy, (xx - sx) / 2) * 2) * 0.5 + 0.5
spot = np.clip(1.2 - dd, 0, 1)[..., None]
TEX = TEX * (1 - spot) + (np.array([200, 80, 50]) * (0.8 + 0.2 * swirl[..., None])) * spot
def jup(r, rot, glow=140): return planet(TEX, r, rot, glow_col=(240, 200, 160), rim_col=(250, 225, 190), rim_amt=0.25, glow_amt=glow)

THEMES = {"space": ((8, 8, 22), (45, 30, 40)), "deep": ((60, 40, 30), (15, 10, 10)), "storm": ((60, 15, 10), (120, 50, 30))}
STAR_WEIGHT = {"space": 1.0, "storm": 0.3}
MUSIC = dict(root=50, bpm=90, seed=21)

def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "gas": return "deep"
    if k == "spot": return "storm"
    return "space"
def backdrop_wanted(V, t): return V.at(t)["key"] in ("day",)
def backdrop(im, t, cy): paste_c(im, jup(560, t * 0.06), 540, cy)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "JUPITER", lambda im, d, t, x, y, k: paste_c(im, jup(270, t * 0.05), x, y, k))

def size(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy, R = 540, 740, 330
    paste_c(im, jup(R, t * 0.04), cx, cy, kin * 0.55)
    g = eio((t - V.wt("size", 0, "würden")) / 2.2)
    n = int(1300 * g)
    pts = []
    s = 18
    for yy_ in range(int(cy - R), int(cy + R), s):
        for xx_ in range(int(cx - R), int(cx + R), s):
            if (xx_ - cx) ** 2 + (yy_ - cy) ** 2 < (R - 10) ** 2: pts.append((xx_ + (s / 2 if (yy_ // s) % 2 else 0), yy_))
    order = sorted(range(len(pts)), key=lambda i: (pts[i][0] - cx) ** 2 + (pts[i][1] - cy) ** 2)
    shown = int(len(pts) * g)
    for i in order[:shown]:
        x, y = pts[i]; d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(60, 140, 230, 255))
    pop_text(im, f"{de_num(n)} Erden", F("black", 110), CREAM, 540, 350, clamp((t - V.wt("size", 0, "würden")) / 0.35))

def gas(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 1150
    layers = [(560, (220, 180, 140), "Gas"), (420, (160, 120, 110), "flüssiger Wasserstoff"), (230, (110, 90, 110), "Kern?")]
    for i, (r, col, lab) in enumerate(layers):
        k = eo((lt - 0.2 - i * 0.25) / 0.5)
        d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=A(col, k))
    for i, (r, col, lab) in enumerate(layers):
        k = eo((lt - 0.4 - i * 0.25) / 0.5)
        d.text((cx, cy - r + (70 if i < 2 else 110)), lab, font=F("black", 46 if i else 54), fill=A((40, 20, 20), k), anchor="mm")
    tb = V.wt("gas", 0, "Boden")
    pf = clamp((t - tb + 0.6) / 2.2)
    if pf > 0:
        py = lerp(330, 560, eio(pf))
        d.rounded_rectangle([500, py - 40, 580, py + 40], 20, fill=A(WHITE, 1)); d.ellipse([510, py - 75, 570, py - 30], fill=A(CYAN, 1))
        for k in range(3): d.line([515 + k * 25, py + 45, 515 + k * 25, py + 80 + 20 * math.sin(t * 20 + k)], fill=A(ORANGE, 0.8), width=6)
    stamp(im, "KEIN BODEN", RED, 540, 1020, clamp((t - tb) / 0.35), rot=-6, size=84)

def spot(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 560, 700
    for i in range(7):
        rx, ry = 360 - i * 48, 210 - i * 28
        col = lerpc((160, 60, 40), (240, 140, 100), i / 6)
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=A(col, kin))
    for k in range(5):
        a0 = (t * 70 + k * 72) % 360
        d.arc([cx - 300 + k * 30, cy - 175 + k * 18, cx + 300 - k * 30, cy + 175 - k * 18], a0, a0 + 100, fill=A((255, 220, 190), kin * 0.7), width=6)
    ke = eo((t - V.wt("spot", 0, "breiter")) / 0.5)
    if ke > 0:
        paste_c(im, earth(130), 230, 420, ke)
        d.text((230, 580), "Erde", font=F("bold", 44), fill=A(WHITE, ke), anchor="mm")
        arrow(d, 330, 470, 430, 560, A(WHITE, ke), 8, 30)
    if t > V.lt("spot", 1) - 0.2:
        g = eio((t - V.wt("spot", 1, "fast")) / 1.3)
        yr = int(lerp(2026, 1831, g))
        pop_text(im, f"seit {yr}", F("black", 110), CREAM, 540, 1050, clamp((t - V.lt("spot", 1) + 0.2) / 0.35))

def day(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy, r = 540, 650, 250
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(20, 12, 20, int(220 * kin)), outline=A(WHITE, kin), width=12)
    for k in range(12):
        a = math.radians(k * 30 - 90)
        d.line([cx + (r - 20) * math.cos(a), cy + (r - 20) * math.sin(a), cx + (r - 55) * math.cos(a), cy + (r - 55) * math.sin(a)], fill=A(WHITE, kin), width=8)
    g = clamp((t - V.wt("day", 0, "Tag")) / 2.5)
    hours = 9.93 * eio(g)
    ah = math.radians(hours / 12 * 360 - 90); am = math.radians(hours * 360 - 90)
    d.line([cx, cy, cx + 120 * math.cos(ah), cy + 120 * math.sin(ah)], fill=A(ORANGE, kin), width=18)
    d.line([cx, cy, cx + 190 * math.cos(am), cy + 190 * math.sin(am)], fill=A(WHITE, kin), width=10)
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=A(ORANGE, kin))
    hh = int(hours); mm = int((hours - hh) * 60)
    pop_text(im, f"{hh} h {mm:02d} min", F("black", 100), CREAM, 540, 1010, clamp((t - V.wt("day", 0, "Tag")) / 0.35))

def moons(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 720
    paste_c(im, jup(150, t * 0.05), cx, cy, kin)
    g = eio((t - V.wt("moons", 0, "100") + 0.3) / 1.6)
    n = int(101 * g)
    rng = np.random.default_rng(4)
    for k in range(101):
        r = 200 + rng.random() * 230; sp = (0.3 + rng.random()) * (1 if rng.random() > 0.3 else -1)
        a = rng.random() * 6.28 + t * sp * 0.6
        if k >= n: continue
        x, y = cx + r * math.cos(a), cy + r * 0.55 * math.sin(a)
        s = 4 + (rng.random() * 9 if k < 4 else rng.random() * 4)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(220, 215, 205, 255))
    pop_text(im, f"{n} MONDE", F("black", 120), CREAM, 540, 360, clamp((t - V.wt("moons", 0, "100")) / 0.35))

def ganymede(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tg, tm = V.wt("ganymede", 0, "Ganymed"), V.wt("ganymede", 0, "Merkur")
    # diameters: Ganymede 5268 km, Mercury 4879 km -> radii 263 vs 244 px
    k1 = eo((t - tg + 0.2) / 0.5)
    if k1 > 0:
        d.ellipse([290 - 263 * k1 * 0.85, 700 - 263 * k1 * 0.85, 290 + 263 * k1 * 0.85, 700 + 263 * k1 * 0.85], fill=(165, 155, 145, 255))
        for (ox, oy, rr) in [(-60, -40, 40), (50, 60, 55), (70, -90, 30)]:
            d.ellipse([290 + ox - rr, 700 + oy - rr, 290 + ox + rr, 700 + oy + rr], fill=(130, 120, 115, 255))
        d.text((290, 980), "Ganymed", font=F("black", 52), fill=A(WHITE, k1), anchor="mm")
        d.text((290, 1040), "5'268 km", font=F("bold", 40), fill=A(WHITE, k1 * 0.8), anchor="mm")
    k2 = eo((t - tm + 0.2) / 0.5)
    if k2 > 0:
        rr = 244 * k2 * 0.85
        d.ellipse([800 - rr, 716 - rr, 800 + rr, 716 + rr], fill=(120, 110, 105, 255))
        d.text((800, 980), "Merkur", font=F("black", 52), fill=A(WHITE, k2), anchor="mm")
        d.text((800, 1040), "4'879 km", font=F("bold", 40), fill=A(WHITE, k2 * 0.8), anchor="mm")
    pop_text(im, "MOND > PLANET", F("black", 96), ORANGE, 540, 360, clamp((t - tm - 0.3) / 0.35))

def rings(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 740
    kr = eo((t - V.wt("rings", 0, "Ringe") + 0.2) / 0.8)
    def ring(front):
        for i, (rx, a) in enumerate([(470, 0.35), (440, 0.5), (410, 0.3)]):
            col = (230, 210, 190, int(255 * a * kr * (0.35 if t > V.lt("rings", 0) + 2.0 else 1.0)))
            bbox = [cx - rx, cy - rx * 0.18, cx + rx, cy + rx * 0.18]
            if front: d.arc(bbox, 0, 180, fill=col, width=10)
            else: d.arc(bbox, 180, 360, fill=col, width=10)
    ring(False)
    paste_c(im, jup(280, t * 0.05), cx, cy, kin)
    ring(True)
    pop_text(im, "RINGE!", F("black", 130), CREAM, 540, 380, clamp((t - V.wt("rings", 0, "Ringe")) / 0.35))
    pop_text(im, "...nur ganz schwach", F("bold", 60), ORANGE, 540, 1080, clamp((t - V.wt("rings", 0, "schwach")) / 0.35))

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, jup(230, t * 0.05), x, y, k))

DRAW = dict(hook=hook, size=size, gas=gas, spot=spot, day=day, moons=moons, ganymede=ganymede, rings=rings, outro=outro)

def sfx(V, fx):
    t0 = V.wt("size", 0, "würden")
    for k in range(22): fx.pop(t0 + k * 0.1, 900 + k * 25, 0.06)
    fx.ding(t0 + 2.3, 1760, 0.15)
    fx.whistle_down(V.wt("gas", 0, "Boden") - 0.6, 2.0, 0.06); fx.buzzer(V.wt("gas", 0, "Boden") + 0.1, 0.06)
    fx.rumble(V.lt("spot") - 0.2, 4.0, 0.3)
    for k in range(12): fx.tick(V.wt("spot", 1, "fast") + k * 0.1, 0.04)
    for k in range(25): fx.tick(V.wt("day", 0, "Tag") + k * 0.1, 0.05)
    fx.ding(V.wt("day", 0, "Tag") + 2.6, 1568, 0.15)
    for k in range(16): fx.pop(V.wt("moons", 0, "100") - 0.3 + k * 0.1, 1200 + k * 40, 0.05)
    fx.impact(V.wt("ganymede", 0, "Merkur") + 0.3, 0.45)
    fx.chime(V.wt("rings", 0, "Ringe") - 0.1, (1047, 1319, 1568, 2093), 0.08, 0.08)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "jupiter")
