from common import *

# ---------------- texture: glowing granulated surface
n1 = fbm((16, 32), 4, 300); n2 = fbm((4, 8), 3, 320)
v = np.clip(n1 * 0.6 + n2 * 0.4, 0, 1)
TEX = palette_map(v, [[230, 90, 10], [250, 140, 20], [255, 190, 60], [255, 225, 120], [255, 245, 190]])
def sun(r, rot, glow=230, red=0.0):
    tex = TEX if red <= 0 else TEX * (1 - red) + TEX * np.array([1.0, 0.45, 0.3]) * red
    return planet(tex, r, rot, glow_col=lerpc((255, 170, 40), (255, 80, 40), red), rim_col=(255, 120, 30), rim_amt=0.4, lit=False, glow_amt=glow)

THEMES = {"space": ((14, 6, 10), (80, 28, 10)), "fire": ((60, 10, 0), (170, 60, 0)), "dark": ((5, 5, 12), (20, 15, 30))}
STAR_WEIGHT = {"space": 1.0, "dark": 1.0}
MUSIC = dict(root=52, bpm=96, seed=31, minor=False)

def theme_for(V, t):
    k = V.at(t)["key"]
    if k in ("core", "photon"): return "fire"
    if k in ("light",): return "dark"
    return "space"
def backdrop_wanted(V, t): return V.at(t)["key"] in ("mass", "loss")
def backdrop(im, t, cy): paste_c(im, sun(560, t * 0.02), 540, cy)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "SONNE", lambda im, d, t, x, y, k: paste_c(im, sun(260, t * 0.03), x, y, k))

def size(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sun(520, t * 0.02), 640, 980, kin)
    ke = eo((t - V.wt("size", 0, "Million") + 0.2) / 0.5)
    if ke > 0:
        d.ellipse([140 - 7, 420 - 7, 140 + 7, 420 + 7], fill=(60, 140, 230, 255))
        arrow(d, 210, 420, 160, 420, A(WHITE, ke), 6, 26)
        d.text((230, 420), "Erde (Massstab)", font=F("bold", 40), fill=A(WHITE, ke), anchor="lm")
    pop_text(im, "1,3 Mio. Erden", F("black", 110), CREAM, 540, 350, clamp((t - V.wt("size", 0, "Million")) / 0.35))

def mass(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy, r = 540, 690, 300
    g = eio((t - V.wt("mass", 0, "gesamte") + 0.2) / 1.4)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(60, 40, 40, int(200 * kin)))
    if g > 0: d.pieslice([cx - r, cy - r, cx + r, cy + r], -90, -90 + 359.3 * g, fill=(255, 180, 40, 255))
    if g >= 0.99:
        d.pieslice([cx - r - 30, cy - r - 30, cx + r + 30, cy + r + 30], -90 - 0.7, -90, fill=(90, 160, 255, 255))
        d.text((cx + 70, cy - r - 60), "alle Planeten: 0,2 %", font=F("bold", 40), fill=(150, 200, 255, 255), anchor="lm")
    pct = 99.8 * eio((t - V.lt("mass", 1)) / 1.1) if t > V.lt("mass", 1) else 0
    if t > V.lt("mass", 1) - 0.2:
        pop_text(im, f"{de_num(pct, 1)} %", F("black", 130), (40, 15, 5), cx, cy, clamp((t - V.lt("mass", 1) + 0.2) / 0.3), shadow=False)

def light(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sun(170, t * 0.03), 200, 700, kin)
    paste_c(im, earth(55), 920, 700, kin)
    t0 = V.wt("light", 0, "braucht")
    g = clamp((t - t0) / 2.6)
    x = lerp(370, 860, g)
    if 0 < g < 1:
        for k in range(8):
            xx = x - k * 22; d.ellipse([xx - 14 + k, 700 - 14 + k, xx + 14 - k, 700 + 14 - k], fill=(255, 240, 160, int(255 * (1 - k / 8))))
    d.line([370, 700, 860, 700], fill=A(WHITE, 0.25 * kin), width=4)
    secs = int(500 * g);
    pop_text(im, f"{secs // 60}:{secs % 60:02d} min", F("black", 120), CREAM, 540, 400, clamp((t - t0) / 0.35))
    if t > V.lt("light", 1):
        pop_text(im, "ein Blick in die", F("bold", 56), WHITE, 540, 930, clamp((t - V.wt("light", 1, "immer")) / 0.35))
        pop_text(im, "VERGANGENHEIT", F("black", 96), ORANGE, 540, 1020, clamp((t - V.wt("light", 1, "immer") - 0.2) / 0.35))

def core(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 760
    for r, col in [(380, (255, 170, 40)), (300, (255, 130, 30)), (200, (255, 90, 20))]:
        d.pieslice([cx - r, cy - r, cx + r, cy + r], 0, 360, fill=A(col, kin))
    kc = 0.5 + 0.5 * math.sin(t * 6)
    glow_disc(d, cx, cy, 90, (255, 255, 220), kin, rings=((1.6, 60 + 40 * kc), (1.25, 120), (1.0, 255)))
    d.text((cx, cy + 160), "Kern", font=F("black", 50), fill=A((60, 20, 0), kin), anchor="mm")
    g = eio((t - V.wt("core", 0, "15") + 0.8) / 1.4)
    pop_text(im, f"{de_num(15_000_000 * g)} °C", F("black", 104), CREAM, 540, 350, clamp((t - V.wt("core", 0, "Kern")) / 0.35))

def photon(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 1120
    for r, col in [(560, (255, 180, 50)), (390, (255, 140, 30)), (150, (255, 230, 160))]:
        d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=A(col, kin))
    rng = np.random.default_rng(8)
    pts = [(cx, cy - 60)]; x, y = cx, cy - 60
    while (x - cx) ** 2 + (y - cy) ** 2 < 540 ** 2 and len(pts) < 400:
        a = rng.random() * math.pi * 2; x += 38 * math.cos(a); y += 38 * math.sin(a) - 9
        y = min(y, cy - 60); x = min(max(x, cx - 500), cx + 500); pts.append((x, y))
    g = eio((t - V.wt("photon", 0, "Energie")) / 4.5)
    n = max(2, int(len(pts) * g))
    d.line(pts[:n], fill=(255, 255, 255, 230), width=5)
    hx, hy = pts[n - 1]; d.ellipse([hx - 14, hy - 14, hx + 14, hy + 14], fill=(255, 255, 255, 255))
    yrs = int(1_000_000 * eio((t - V.wt("photon", 0, "Million") + 0.6) / 1.2))
    pop_text(im, f"{de_num(yrs)} Jahre", F("black", 104), CREAM, 540, 380, clamp((t - V.wt("photon", 0, "bis")) / 0.35))

def loss(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 720
    rng = np.random.default_rng(5)
    for k in range(140):
        a = rng.random() * 6.28; sp = 0.4 + rng.random()
        rr = 250 + ((t * 160 * sp + rng.random() * 400) % 420)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 210, 120, int(200 * kin * (1 - (rr - 250) / 420))))
    paste_c(im, sun(240, t * 0.03), cx, cy, kin)
    ts = V.wt("loss", 0, "Sekunde")
    if t > ts:
        tons = int((t - ts) * 4_000_000)
        pop_text(im, f"−{de_num(tons)} t", F("black", 100), CREAM, 540, 360, clamp((t - ts) / 0.35))
        d.text((540, 460), "jede Sekunde: 4 Mio. Tonnen", font=F("bold", 44), fill=A(ORANGE, clamp((t - ts) / 0.4)), anchor="mm")

def giant(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 760
    g = eio((t - V.wt("giant", 0, "Roten")) / 1.6)
    for r in (160, 230, 300, 380):
        d.ellipse([cx - r, cy - r * 0.42, cx + r, cy + r * 0.42], outline=A(WHITE, 0.35 * kin), width=3)
    for r, ph, col, s in [(160, 0.3, (170, 160, 150), 9), (230, 2.0, (230, 190, 120), 13), (300, 4.0, (60, 140, 230), 14), (380, 1.0, (210, 90, 60), 11)]:
        a = t * (300 / r) * 0.6 + ph; x, y = cx + r * math.cos(a), cy + r * 0.42 * math.sin(a)
        if (r > 40 + 330 * g) or math.sin(a) > 0: d.ellipse([x - s, y - s, x + s, y + s], fill=A(col, kin))
    R = int(70 + 260 * g)
    paste_c(im, sun(R, t * 0.03, glow=200, red=g), cx, cy, kin)
    pop_text(im, "in 5 Mrd. Jahren", F("black", 96), CREAM, 540, 330, clamp((t - V.wt("giant", 0, "5")) / 0.35))
    stamp(im, "ROTER RIESE", RED, 540, 1110, clamp((t - V.wt("giant", 0, "Riesen")) / 0.35), rot=-6, size=84)

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, sun(220, t * 0.03), x, y, k))

DRAW = dict(hook=hook, size=size, mass=mass, light=light, core=core, photon=photon, loss=loss, giant=giant, outro=outro)

def sfx(V, fx):
    fx.impact(V.wt("size", 0, "Million"), 0.5)
    fx.rise(V.wt("mass", 0, "gesamte") - 0.2, 1.4, 300, 900, 0.05); fx.ding(V.lt("mass", 1) + 1.1, 1760, 0.18)
    fx.whoosh(V.wt("light", 0, "braucht"), 2.6, 0.25); fx.ding(V.wt("light", 0, "braucht") + 2.6, 2093, 0.15)
    fx.sizzle(V.lt("core") - 0.2, 3.0, 0.06); fx.crackles(V.S("core")["start"], V.S("photon")["end"], 40, 0.05)
    t0 = V.wt("photon", 0, "Energie")
    for k in range(30): fx.tick(t0 + k * 0.15, 0.04)
    fx.ding(t0 + 4.6, 1568, 0.15)
    ts = V.wt("loss", 0, "Sekunde")
    for k in range(4): fx.beep(ts + k * 1.0, 1400, 0.05, 0.04)
    fx.rumble(V.wt("giant", 0, "Roten") - 0.3, 2.2, 0.4); fx.impact(V.wt("giant", 0, "Riesen"), 0.5)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "sonne")
