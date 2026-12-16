from kit4 import *

THEMES = {"space": ((6, 6, 18), (28, 24, 50)), "alarm": ((40, 8, 12), (90, 20, 25))}
STAR_WEIGHT = {"space": 1.0, "alarm": 0.5}
MUSIC = dict(root=47, bpm=94, seed=351)
def theme_for(V, t): return "alarm" if V.at(t)["key"] == "chain" and t > V.wt("chain", 0, "Kettenreaktion") else "space"
def backdrop_wanted(V, t): return V.at(t)["key"] in ("count", "tiny", "chain", "hook", "outro")
def backdrop(im, t, cy): paste_c(im, earthp(270, t * 0.03), 540, 800)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "WELTRAUMSCHROTT", lambda im, d, t, x, y, k: debris(d, t, k, 70, cx=x, cy=y, rx=420, ry=170))

def count(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("count", 0, "Zehntausende") + 0.3) / 1.2)
    debris(d, t, kin, int(20 + 120 * g), rx=480, ry=200)
    pop_text(im, "ZEHNTAUSENDE", F("black", 120), CREAM, 540, 345, clamp((t - V.wt("count", 0, "Zehntausende")) / 0.35))
    txt(d, (540, 455), "grössere Schrottteile", font=F("black", 52), fill=A(ORANGE, g), anchor="mm")

def tiny(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    debris(d, t, kin, 140, rx=480, ry=200)
    rng = np.random.default_rng(9); kt = clamp((t - V.wt("tiny", 0, "100") + 0.2) / 0.6)
    for i in range(600):
        a = rng.random() * 6.283 + t * 0.5; r = 0.6 + rng.random() * 0.5
        x, y = 540 + 500 * r * math.cos(a), 760 + 220 * r * math.sin(a) + (rng.random() - 0.5) * 80
        d.point([x, y], fill=A(WHITE, kt))
    pop_text(im, "100+ MILLIONEN", F("black", 104), CREAM, 540, 345, kt)
    txt(d, (540, 455), "winzige Splitter", font=F("black", 52), fill=A(ORANGE, kt), anchor="mm")

def speed(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    wind_lines(d, t, kin, 500, 1050, 40, 2400, (200, 200, 220))
    x = (t * 900) % 1400 - 200
    satellite(d, x, 760, 1.2, kin, t * 2)
    g = eio((t - V.wt("speed", 0, "28") + 0.6) / 1.2)
    pop_text(im, f"{de_num(28000 * g)} km/h", F("black", 110), CREAM, 540, 345, clamp((t - V.wt("speed", 0, "rasen")) / 0.35))

def hit(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    th = V.wt("hit", 0, "zerstören")
    satellite(d, 640, 760, 2.0, kin * (1 - clamp((t - th) / 0.3)), 0.2)
    u = clamp((t - sc["start"]) / max(0.5, th - sc["start"]))
    if u < 1:
        x = lerp(80, 620, u); y = lerp(560, 750, u)
        streak(d, x, y, math.atan2(190, 540), 160, kin, width=6)
    kb = eo((t - th) / 0.6)
    if kb > 0:
        rng = np.random.default_rng(2)
        for i in range(40):
            a = rng.random() * 6.283; r = 300 * kb * (0.3 + rng.random())
            d.rectangle([640 + r * math.cos(a) - 6, 760 + r * math.sin(a) - 4, 640 + r * math.cos(a) + 6, 760 + r * math.sin(a) + 4], fill=A([(210, 190, 120), (50, 80, 160)][i % 2], 1 - kb * 0.5))
        soft_glow(d, 640, 760, 60, (255, 220, 160), 1 - kb, spread=3)
    pop_text(im, "1 CM REICHT", F("black", 120), CREAM, 540, 345, clamp((t - V.wt("hit", 0, "Zentimeter")) / 0.35))

def iss_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tw = V.wt("iss", 0, "ausweichen")
    dy = -140 * eio((t - tw + 0.2) / 1.0)
    iss(im, 540, 760 + dy, 0.8, kin)
    u = (t - sc["start"]) / 4
    x = lerp(-100, 1200, u)
    d.polygon([(x - 18, 760), (x, 742), (x + 16, 768)], fill=A((190, 190, 200), kin))
    pop_text(im, "AUSWEICHEN!", F("black", 130), CREAM, 540, 345, clamp((t - tw) / 0.35))

def glove(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(300, t * 0.03), 540, 1180, kin)
    a = t * 0.8
    x, y = 540 + 200 * math.cos(a * 0.5), 640 + 40 * math.sin(a)
    # simple floating glove
    d.rounded_rectangle([x - 50, y - 30, x + 40, y + 60], 20, fill=A(WHITE, kin))
    for j in range(4): d.rounded_rectangle([x - 46 + j * 22, y - 80, x - 30 + j * 22, y - 20], 8, fill=A(WHITE, kin))
    d.rounded_rectangle([x + 30, y - 10, x + 70, y + 20], 10, fill=A(WHITE, kin))
    d.rectangle([x - 52, y + 50, x + 42, y + 80], fill=A((180, 180, 190), kin))
    pop_text(im, "1965", F("black", 150), CREAM, 540, 345, clamp((t - V.wt("glove", 0, "1965")) / 0.35))
    txt(d, (540, 455), "ein verlorener Handschuh", font=F("black", 52), fill=A(ORANGE, clamp((t - V.wt("glove", 0, "Handschuh")) / 0.4)), anchor="mm")

def chain(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tc = V.wt("chain", 0, "Kettenreaktion")
    g = eio((t - tc) / 2.5)
    debris(d, t, kin, int(80 + 300 * g), rx=480, ry=210, sp=0.4 + g)
    pop_text(im, "KETTENREAKTION", F("black", 104), CREAM, 540, 345, clamp((t - tc) / 0.35))
    stamp(im, "GEFAHR", RED, 540, 470, clamp((t - V.wt("chain", 0, "unbrauchbar")) / 0.35), rot=-6, size=90)

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: debris(d, t, k, 60, cx=x, cy=y, rx=380, ry=150))

DRAW = dict(hook=hook, count=count, tiny=tiny, speed=speed, hit=hit, iss=iss_, glove=glove, chain=chain, outro=outro)

def sfx(V, fx):
    fx.rise(V.wt("count", 0, "Zehntausende") - 0.3, 1.2, 300, 800, 0.04)
    fx.sizzle(V.wt("tiny", 0, "100"), 1.0, 0.04)
    fx.whoosh(V.lt("speed") - 0.4, 0.8, 0.25)
    fx.impact(V.wt("hit", 0, "zerstören"), 0.6)
    fx.buzzer(V.wt("iss", 0, "ausweichen"), 0.06)
    fx.chime(V.wt("glove", 0, "Handschuh"), (1319, 1568, 2093), 0.07, 0.07)
    fx.rumble(V.lt("chain", 0, end=True), 1.5, 0.3)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "weltraumschrott")
