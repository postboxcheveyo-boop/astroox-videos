from kit3 import *

THEMES = {"space": ((6, 6, 22), (25, 25, 70)), "hot": ((40, 15, 30), (120, 50, 40))}
STAR_WEIGHT = {"space": 1.0, "hot": 0.5}
MUSIC = dict(root=53, bpm=94, seed=251)
def theme_for(V, t): return "hot" if V.at(t)["key"] == "glass" else "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def hook(V, im, d, t, sc):
    def sp(im, d, t, x, y, k):
        paste_c(im, exo("green", 170, t * 0.03), x, y, k)
        paste_c(im, exo("lava", 60, t * 0.05), x + 240, y - 150, k)
        paste_c(im, exo("blue", 50, t * 0.05), x - 250, y + 130, k)
    draw_hook_common(V, im, d, t, sc, "EXOPLANETEN", sp)

def count(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("count", 0, "6000") + 0.7) / 1.4)
    rng = np.random.default_rng(9); n = int(600 * g)
    for i in range(600):
        if i >= n: break
        x, y = 80 + rng.random() * 920, 560 + rng.random() * 560
        s = 3 + rng.random() * 6
        c = [(120, 180, 255), (255, 160, 90), (150, 230, 160), (230, 200, 160)][i % 4]
        d.ellipse([x - s, y - s, x + s, y + s], fill=A(c, kin))
    pop_text(im, f"{de_num(6000 * g)}+", F("black", 150), CREAM, 540, 340, clamp((t - V.wt("count", 0, "über")) / 0.35))
    txt(d, (540, 470), "Planeten bei anderen Sternen", font=F("black", 48), fill=A(ORANGE, clamp((t - V.wt("count", 0, "Planeten")) / 0.4)), anchor="mm")

def first(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, star(80, (255, 220, 150)), 540, 720, kin)
    a = t * 1.6
    d.ellipse([540 - 260, 720 - 90, 540 + 260, 720 + 90], outline=A(WHITE, kin * 0.3), width=3)
    paste_c(im, exo("lava", 34, t * 0.1), 540 + 260 * math.cos(a), 720 + 90 * math.sin(a), kin)
    pop_text(im, "1995", F("black", 170), CREAM, 540, 340, clamp((t - V.wt("first", 0, "1995")) / 0.35))
    txt(d, (540, 1000), "51 Pegasi b", font=F("black", 56), fill=A(GOLD, clamp((t - V.wt("first", 0, "1995")) / 0.4)), anchor="mm")

def glass(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, exo("blue", 220, t * 0.08), 540, 720, kin)
    kg = clamp((t - V.wt("glass", 0, "Glas") + 0.2) / 0.4); ks = clamp((t - V.wt("glass", 0, "seitwärts")) / 0.4)
    rng = np.random.default_rng(1)
    for i in range(70):
        y = 380 + rng.random() * 760; ph = (t * (1.2 + rng.random()) + rng.random()) % 1
        ang = lerp(1.35, 0.15, ks)
        x = -100 + ph * 1300
        yy = y + (ph - 0.5) * 300 * math.sin(ang)
        L = 40
        d.polygon([(x, yy), (x - L * math.cos(ang), yy - L * math.sin(ang) - 6), (x - L * math.cos(ang) + 6, yy - L * math.sin(ang) + 6)], fill=A((220, 245, 255), kg * 0.9))
    pop_text(im, "GLASREGEN", F("black", 120), CYAN, 540, 340, kg)
    stamp(im, "SEITWÄRTS!", RED, 540, 1080, ks, rot=-6, size=84)
    txt(d, (540, 450), "~8'700 km/h Wind", font=F("bold", 48), fill=A(WHITE, ks * 0.9), anchor="mm")

def diamond(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, exo("diamond", 200, t * 0.04), 540, 720, kin)
    kd = clamp((t - V.wt("diamond", 0, "Diamant") + 0.2) / 0.4)
    cx, cy, s = 820, 980, 1.0
    d.polygon([(cx - 90, cy - 40), (cx - 50, cy - 80), (cx + 50, cy - 80), (cx + 90, cy - 40), (cx, cy + 80)], fill=A((200, 235, 255), kd))
    d.line([(cx - 90, cy - 40), (cx + 90, cy - 40)], fill=A(WHITE, kd), width=4)
    for x_ in (-50, 0, 50): d.line([(cx + x_ * 0.6, cy - 80), (cx, cy + 80)], fill=A(WHITE, kd * 0.7), width=3)
    for i in range(6): twinkle_star(d, 540 + 230 * math.cos(i + t), 720 + 230 * math.sin(i * 1.7 + t), 22 * (0.6 + 0.4 * math.sin(t * 4 + i)), WHITE, kd)
    pop_text(im, "DIAMANTPLANET?", F("black", 96), CREAM, 540, 340, kd)

def trappist(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, star(50, (255, 90, 50), (255, 190, 150)), 140, 720, kin)
    kinds = ["red", "lava", "blue", "green", "diamond", "blue", "dark"]
    tz = V.wt("trappist", 0, "sieben")
    for i in range(7):
        k = eo((t - tz + 0.3 - i * 0.12) / 0.3)
        x = 290 + i * 110; y = 720 + 14 * math.sin(t * 2 + i)
        paste_c(im, exo(kinds[i], 38, t * 0.05 + i), x, y, k)
        txt(d, (x, y + 80), "bcdefgh"[i], font=F("black", 36), fill=A(WHITE, k), anchor="mm")
    pop_text(im, "7 ERDGROSSE", F("black", 120), CREAM, 540, 340, clamp((t - tz) / 0.35))
    txt(d, (540, 460), "um Trappist-1", font=F("black", 56), fill=A(ORANGE, clamp((t - V.wt("trappist", 0, "Trappist")) / 0.4)), anchor="mm")

def dark(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, exo("dark", 180, t * 0.03, glow=40), 380, 720, kin)
    kc = clamp((t - V.wt("dark", 0, "Kohle") + 0.2) / 0.4)
    rng = np.random.default_rng(5)
    for i in range(7):
        x, y = 820 + (rng.random() - 0.5) * 160, 760 + (rng.random() - 0.5) * 120
        asteroid(d, x, y, 40 + rng.random() * 20, i, kc, col=(40, 38, 40))
    txt(d, (820, 900), "Kohle", font=F("black", 50), fill=A(WHITE, kc), anchor="mm")
    pop_text(im, "DUNKLER ALS KOHLE", F("black", 86), CREAM, 540, 340, kc)
    txt(d, (540, 450), "TrES-2b wirft unter 1 % Licht zurück", font=F("bold", 44), fill=A(ORANGE, kin * 0.9), anchor="mm")

def every(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    rng = np.random.default_rng(11)
    kp = clamp((t - V.wt("every", 0, "Planeten") + 0.4) / 0.6)
    for i in range(9):
        x, y = 220 + (i % 3) * 320, 600 + (i // 3) * 230
        paste_c(im, star(22, [(255, 220, 160), (255, 120, 80), (160, 200, 255)][i % 3]), x, y, kin)
        a = t * (1 + rng.random()) + i
        d.ellipse([x - 80, y - 30, x + 80, y + 30], outline=A(WHITE, kp * 0.3), width=2)
        d.ellipse([x + 80 * math.cos(a) - 10, y + 30 * math.sin(a) - 10, x + 80 * math.cos(a) + 10, y + 30 * math.sin(a) + 10], fill=A(CYAN, kp))
    pop_text(im, "FAST JEDER STERN", F("black", 96), CREAM, 540, 340, clamp((t - V.wt("every", 0, "jeder")) / 0.35))
    txt(d, (540, 450), "hat Planeten", font=F("black", 60), fill=A(ORANGE, kp), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, exo("green", 150, t * 0.03), x, y, k))

DRAW = dict(hook=hook, count=count, first=first, glass=glass, diamond=diamond, trappist=trappist, dark=dark, every=every, outro=outro)

def sfx(V, fx):
    for k in range(14): fx.pop(V.wt("count", 0, "6000") - 0.7 + k * 0.1, 900 + k * 50, 0.05)
    fx.ding(V.wt("first", 0, "1995"), 1568, 0.14)
    for k in range(8): fx.ding(V.wt("glass", 0, "Glas") + k * 0.18, 2600 + 300 * (k % 3), 0.04, 0.3)
    fx.whoosh(V.wt("glass", 0, "seitwärts"), 1.0, 0.25)
    fx.chime(V.wt("diamond", 0, "Diamant"), (2093, 2637, 3136, 4186), 0.06, 0.09)
    for i in range(7): fx.pop(V.wt("trappist", 0, "sieben") - 0.3 + i * 0.12, 700 + i * 90, 0.12)
    fx.whistle_down(V.wt("dark", 0, "Kohle"), 0.8, 0.05)
    fx.chime(V.wt("every", 0, "Planeten"), (1319, 1568, 2093, 2637), 0.07, 0.08)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "exoplaneten")
