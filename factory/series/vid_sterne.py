from kit3 import *

THEMES = {"space": ((6, 6, 20), (30, 20, 55)), "beach": ((40, 90, 150), (210, 180, 120)), "night": ((3, 5, 20), (20, 25, 55))}
STAR_WEIGHT = {"space": 1.0, "night": 1.0}
MUSIC = dict(root=52, bpm=92, seed=221, minor=False)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"sand": "beach", "past": "night"}.get(k, "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def hook(V, im, d, t, sc):
    def sp(im, d, t, x, y, k):
        paste_c(im, star(110), x, y, k)
        for i, (dx, dy, s) in enumerate([(-260, -120, 40), (250, -60, 30), (-200, 160, 26), (230, 170, 36)]):
            twinkle_star(d, x + dx, y + dy, s * (0.8 + 0.2 * math.sin(t * 3 + i)), CREAM, k)
    draw_hook_common(V, im, d, t, sc, "STERNE", sp)

def sand(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.polygon([(0, 880), (W, 820), (W, 1250), (0, 1250)], fill=A((230, 200, 140), kin))
    for k in range(4): d.arc([-200 + k * 300, 780 + k * 8, 300 + k * 300, 900], 200, 340, fill=A(WHITE, kin * 0.6), width=5)
    rng = np.random.default_rng(2)
    for i in range(400):
        x, y = rng.random() * W, 900 + rng.random() * 340
        d.point([x, y], fill=A((180, 150, 100), kin))
    ks = clamp((t - V.wt("sand", 0, "Sterne")) / 0.5)
    for i in range(140):
        x, y = rng.random() * W, 250 + rng.random() * 520
        s = 1.5 + rng.random() * 3
        d.ellipse([x - s, y - s, x + s, y + s], fill=A(WHITE, ks * (0.5 + 0.5 * math.sin(t * 3 + i))))
    pop_text(im, "STERNE > SAND", F("black", 110), CREAM, 540, 360, clamp((t - V.wt("sand", 0, "Sandkörner")) / 0.35))
    txt(d, (540, 1080), "an allen Stränden der Erde", font=F("black", 50), fill=A((90, 60, 30), clamp((t - V.wt("sand", 0, "Stränden")) / 0.4)), anchor="mm")

def past(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    mountains(d, kin)
    stick(d, 300, 1050, 0, (10, 10, 20), kin, arms_up=False)
    sx, sy = 800, 600
    gone = clamp((t - V.wt("past", 0, "gar")) / 0.6)
    paste_c(im, star(34, (255, 220, 170)), sx, sy, kin * (1 - 0.3 * gone))
    # light travelling down to the viewer
    for j in range(6):
        u = ((t * 0.4 + j / 6) % 1)
        x, y = lerp(sx, 320, u), lerp(sy, 880, u)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=A(GOLD, kin * 0.8))
    if gone > 0:
        d.ellipse([sx - 50, sy - 50, sx + 50, sy + 50], outline=A(RED, gone), width=8)
        d.line([sx - 36, sy + 36, sx + 36, sy - 36], fill=A(RED, gone), width=8)
    pop_text(im, "SCHON WEG?", F("black", 120), CREAM, 540, 340, clamp((t - V.wt("past", 0, "gar")) / 0.35))
    txt(d, (540, 460), "Ihr Licht ist oft Tausende Jahre unterwegs", font=F("bold", 40), fill=A(WHITE, kin * 0.85), anchor="mm")

def colors(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kb = clamp((t - V.wt("colors", 0, "Blaue") + 0.2) / 0.5); kr = clamp((t - V.wt("colors", 0, "rote") + 0.2) / 0.5)
    paste_c(im, star(120, (120, 170, 255), (235, 245, 255)), 300, 700, kb)
    paste_c(im, star(100, (255, 90, 50), (255, 190, 150)), 790, 720, kr)
    t2 = V.lt("colors", 1)
    k2 = clamp((t - V.wt("colors", 1, "20") + 0.1) / 0.4) if t > t2 else 0
    k3 = clamp((t - V.wt("colors", 1, "3000") + 0.1) / 0.4) if t > t2 else 0
    if k2: pop_text(im, "20'000 °C", F("black", 76), CYAN, 300, 1010, k2)
    if k3: pop_text(im, "3000 °C", F("black", 76), (255, 130, 90), 790, 1010, k3)
    pop_text(im, "BLAU = HEISSER", F("black", 100), CREAM, 540, 340, clamp((t - V.wt("colors", 0, "heisser")) / 0.35))

def sun_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sun(170, t * 0.02), 540, 720, kin)
    rng = np.random.default_rng(6)
    kc = clamp((t - V.wt("sun", 0, "durchschnittlicher") + 0.3) / 0.6)
    for i in range(10):
        a = i * 0.628 + t * 0.1; r = 400
        paste_c(im, star(18 + int(rng.random() * 26), [(255, 200, 120), (255, 120, 80), (150, 190, 255)][i % 3]), 540 + r * math.cos(a), 720 + r * 0.9 * math.sin(a), kc)
    pop_text(im, "AUCH EIN STERN", F("black", 100), CREAM, 540, 340, clamp((t - V.wt("sun", 0, "Stern")) / 0.35))
    pill_k(d, 540, 1080, "ganz durchschnittlich", F("black", 50), A(ORANGE, kc), (30, 10, 10, int(255 * kc)))

def giant(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("giant", 0, "1000") + 0.3) / 1.6)
    R = lerp(60, 2600, g)
    cx, cy = 540 + R * 0.75, 720
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=A((255, 90, 50), kin))
    soft_glow(d, 200, 720, 6, (255, 230, 120), kin, rings=((3, 80), (2, 140)))
    d.ellipse([194, 714, 206, 726], fill=A((255, 240, 150), kin))
    txt(d, (200, 780), "Sonne", font=F("black", 44), fill=A(WHITE, kin), anchor="mm")
    pop_text(im, "1000× BREITER", F("black", 110), CREAM, 540, 340, clamp((t - V.wt("giant", 0, "1000")) / 0.35))

def near(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sun(60, 0), 160, 760, kin)
    paste_c(im, star(40, (255, 110, 70), (255, 200, 160)), 920, 760, kin)
    txt(d, (920, 860), "Proxima Centauri", font=F("bold", 38), fill=A(WHITE, kin), anchor="mm")
    g = eio((t - V.wt("near", 0, "vier") + 0.3) / 1.6)
    x = lerp(220, 870, g)
    d.line([220, 760, x, 760], fill=A(GOLD, kin), width=6)
    soft_glow(d, x, 760, 10, GOLD, kin * (g > 0.01), rings=((2, 80), (1.4, 160)))
    pop_text(im, "4,2 Lichtjahre", F("black", 110), CREAM, 540, 360, clamp((t - V.wt("near", 0, "vier")) / 0.35))
    txt(d, (540, 480), "≈ 40'000'000'000'000 km", font=F("bold", 48), fill=A(ORANGE, clamp((t - V.wt("near", 0, "Lichtjahre")) / 0.4)), anchor="mm")

def dust(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    t2 = V.wt("dust", 0, "Sternenstaub")
    g = eio((t - V.wt("dust", 0, "Sternen") + 0.4) / 2.0)
    rng = np.random.default_rng(8)
    # particles fly from the star into a person shape
    paste_c(im, star(70, (255, 200, 120)), 540, 520, kin * (1 - g * 0.5))
    for i in range(160):
        tx = 540 + (rng.random() - 0.5) * 120; ty = 780 + rng.random() * 300
        if rng.random() < 0.25: tx, ty = 540 + (rng.random() - 0.5) * 70, 720 + rng.random() * 60
        sx, sy = 540 + (rng.random() - 0.5) * 120, 520 + (rng.random() - 0.5) * 120
        u = clamp(g * 1.4 - rng.random() * 0.4)
        x, y = lerp(sx, tx, u), lerp(sy, ty, u)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=A(lerpc(GOLD, CYAN, u), kin))
    kp = clamp((g - 0.7) / 0.3)
    stick(d, 540, 1080, 0, CREAM, kp * 0.5, arms_up=True, scale=2.0)
    pop_text(im, "STERNENSTAUB", F("black", 110), CREAM, 540, 340, clamp((t - t2) / 0.35))

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, star(100), x, y, k))

DRAW = dict(hook=hook, sand=sand, past=past, colors=colors, sun=sun_, giant=giant, near=near, dust=dust, outro=outro)

def sfx(V, fx):
    fx.chime(V.wt("sand", 0, "Sterne"), (2093, 2637, 3136, 4186), 0.08, 0.07); fx.impact(V.wt("sand", 0, "Sandkörner"), 0.3)
    fx.whistle_down(V.wt("past", 0, "gar"), 0.8, 0.06)
    fx.pop(V.wt("colors", 0, "Blaue"), 900, 0.2); fx.pop(V.wt("colors", 0, "rote"), 600, 0.2)
    fx.ding(V.wt("colors", 1, "20"), 1760, 0.12); fx.ding(V.wt("colors", 1, "3000"), 880, 0.12)
    fx.chime(V.wt("sun", 0, "durchschnittlicher"), (1319, 1568, 2093), 0.07, 0.07)
    fx.rise(V.wt("giant", 0, "1000") - 0.3, 1.6, 150, 600, 0.06); fx.impact(V.wt("giant", 0, "1000") + 1.3, 0.4)
    fx.whoosh(V.wt("near", 0, "vier") - 0.3, 1.6, 0.15); fx.ding(V.wt("near", 0, "vier") + 1.3, 1568, 0.12)
    fx.rise(V.wt("dust", 0, "Sternen") - 0.4, 2.0, 400, 1200, 0.04); fx.chime(V.wt("dust", 0, "Sternenstaub"), (1568, 2093, 2637, 3136), 0.07, 0.09)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "sterne")
