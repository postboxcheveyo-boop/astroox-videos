from kit3 import *

THEMES = {"space": ((5, 6, 20), (20, 25, 60)), "city": ((15, 20, 40), (50, 60, 90)), "gold": ((40, 25, 5), (110, 75, 20))}
STAR_WEIGHT = {"space": 1.0, "city": 0.5}
MUSIC = dict(root=49, bpm=96, seed=241)
def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "gold" and t > V.wt("gold", 0, "Gold") - 0.3: return "gold"
    return {"size": "city"}.get(k, "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

NS_COL = ((150, 200, 255), (240, 248, 255))
def ns(im, d, x, y, r, t, k, beams=True):
    if beams:
        a = t * 2.2
        for s in (1, -1):
            bx, by = x + s * 700 * math.cos(a), y + s * 700 * math.sin(a) * 0.35 - s * 300
            for w_ in (60, 30):
                d.polygon([(x, y), (bx - w_ * math.sin(a), by + w_ * math.cos(a)), (bx + w_ * math.sin(a), by - w_ * math.cos(a))], fill=A((150, 200, 255), k * 0.18))
    paste_c(im, star(r, *NS_COL), x, y, k)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "NEUTRONENSTERN", lambda im, d, t, x, y, k: ns(im, d, x, y, 90, t, k), title_col=CREAM)

def city(d, k, y=1080):
    rng = np.random.default_rng(3); x = 60
    while x < W - 60:
        w_ = 50 + rng.random() * 70; h = 120 + rng.random() * 300
        d.rectangle([x, y - h, x + w_, y], fill=A((25, 30, 50), k))
        for wy in range(int(y - h + 20), int(y - 20), 34):
            for wx in range(int(x + 10), int(x + w_ - 14), 22):
                if rng.random() > 0.45: d.rectangle([wx, wy, wx + 10, wy + 14], fill=A((255, 220, 140), k * 0.8))
        x += w_ + 8

def size(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kc = clamp((t - V.wt("size", 0, "Stadt") + 0.3) / 0.5)
    city(d, kc)
    ns(im, d, 540, 640, 200, t, kin, beams=False)
    d.line([340, 900, 740, 900], fill=A(WHITE, kin), width=5)
    d.line([340, 880, 340, 920], fill=A(WHITE, kin), width=5); d.line([740, 880, 740, 920], fill=A(WHITE, kin), width=5)
    pop_text(im, "~20 km", F("black", 140), CREAM, 540, 365, clamp((t - V.wt("size", 0, "20")) / 0.35))

def mass(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tilt = eio((t - V.wt("mass", 0, "schwerer") + 0.3) / 0.8) * 0.22
    cx, cy = 540, 760
    d.polygon([(cx - 40, cy + 300), (cx + 40, cy + 300), (cx, cy + 40)], fill=A((200, 200, 210), kin))
    lx, ly = cx - 360 * math.cos(tilt), cy + 40 - 360 * math.sin(tilt) * -1
    rx, ry = cx + 360 * math.cos(tilt), cy + 40 - 360 * math.sin(tilt)
    lx, ly, rx, ry = cx - 360 * math.cos(tilt), cy + 40 + 360 * math.sin(tilt), cx + 360 * math.cos(tilt), cy + 40 - 360 * math.sin(tilt)
    d.line([lx, ly, rx, ry], fill=A((220, 220, 230), kin), width=14)
    ns(im, d, lx, ly - 60, 40, t, kin, beams=False)
    paste_c(im, sun(70, t * 0.02, glow=120), rx, ry - 90, kin)
    txt(d, (lx, ly + 60), "Neutronenstern", font=F("black", 40), fill=A(WHITE, kin), anchor="mm")
    txt(d, (rx, ry + 60), "Sonne", font=F("black", 40), fill=A(WHITE, kin), anchor="mm")
    pop_text(im, "SCHWERER!", F("black", 130), CREAM, 540, 340, clamp((t - V.wt("mass", 0, "schwerer")) / 0.35))

def spoon(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ks = clamp((t - V.wt("spoon", 0, "Teelöffel") + 0.2) / 0.5)
    d.ellipse([300, 650, 560, 780], fill=A((210, 210, 220), ks)); d.ellipse([320, 665, 540, 765], fill=A((150, 200, 255), ks))
    d.line([555, 710, 860, 640], fill=A((210, 210, 220), ks), width=26)
    kw = clamp((t - V.wt("spoon", 0, "Milliarden") + 0.1) / 0.4)
    pop_text(im, "MILLIARDEN TONNEN", F("black", 86), CREAM, 540, 360, kw)
    if kw > 0:
        for i in range(3):
            x = 260 + i * 280; y = 980
            d.polygon([(x - 90, y + 80), (x + 90, y + 80), (x + 60, y - 50), (x - 60, y - 50)], fill=A((80, 80, 90), kw))
            txt(d, (x, y + 15), "1 Mrd t", font=F("black", 36), fill=A(WHITE, kw), anchor="mm")

def spin(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ang = t * 40
    for j in range(16):
        a = ang + j * 0.39
        d.arc([540 - 260, 720 - 260, 540 + 260, 720 + 260], math.degrees(a), math.degrees(a) + 12, fill=A(CYAN, kin * (1 - j / 16)), width=10)
    ns(im, d, 540, 720, 130, t * 5, kin)
    g = eio((t - V.wt("spin", 0, "700") + 0.6) / 1.2)
    pop_text(im, f"{int(716 * g)}×", F("black", 160), CREAM, 540, 365, clamp((t - V.wt("spin", 0, "drehen")) / 0.35))
    txt(d, (540, 1060), "pro Sekunde", font=F("black", 60), fill=A(ORANGE, g), anchor="mm")

def pulsar(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ns(im, d, 540, 640, 70, t * 1.5, kin)
    # lighthouse at the bottom
    d.polygon([(860, 1100), (960, 1100), (940, 860), (880, 860)], fill=A((230, 230, 235), kin))
    for y in (940, 1020): d.rectangle([872, y, 948, y + 30], fill=A(RED, kin))
    d.rectangle([870, 820, 950, 860], fill=A((255, 230, 120), kin))
    blink = (math.sin(t * 6.6) > 0.6)
    if blink: soft_glow(d, 540, 640, 60, (200, 230, 255), kin, rings=((3, 50), (2, 90)))
    pop_text(im, "PULSARE", F("black", 110), CREAM, 540, 345, clamp((t - V.wt("pulsar", 0, "blinken")) / 0.35))
    pill_k(d, 540, 1150, "Leuchtturm im All", F("black", 48), A(ORANGE, clamp((t - V.wt("pulsar", 0, "Leuchtturm")) / 0.4)), (30, 10, 10, int(255 * clamp((t - V.wt("pulsar", 0, "Leuchtturm")) / 0.4))))

def mountain(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("mountain", 0, "Berge") + 0.2) / 1.0)
    h = lerp(500, 12, g)
    d.rectangle([0, 1000, W, 1250], fill=A((120, 150, 190), kin))
    d.polygon([(250, 1000), (830, 1000), (540, 1000 - h)], fill=A((180, 190, 210), kin))
    if h > 120: d.polygon([(540 - h * 0.18, 1000 - h * 0.65), (540 + h * 0.18, 1000 - h * 0.65), (540, 1000 - h)], fill=A(WHITE, kin))
    for i in range(5): arrow(d, 200 + i * 170, 520, 200 + i * 170, 760, A(CYAN, kin * 0.8), 8, 30)
    pop_text(im, "NUR MILLIMETER", F("black", 100), CREAM, 540, 340, clamp((t - V.wt("mountain", 0, "Millimeter")) / 0.35))
    txt(d, (540, 450), "extreme Schwerkraft", font=F("bold", 50), fill=A(ORANGE, clamp((t - V.wt("mountain", 0, "Schwerkraft")) / 0.4)), anchor="mm")

def gold(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tc = V.wt("gold", 0, "zusammenstossen")
    g = clamp((t - sc["start"]) / max(0.5, tc - sc["start"]))
    r = lerp(300, 30, eio(g)); a = t * (2 + 10 * g)
    if g < 1:
        for s in (1, -1): paste_c(im, star(50, *NS_COL), 540 + s * r * math.cos(a), 700 + s * r * math.sin(a) * 0.6, kin)
    kb = eo((t - tc) / 0.6)
    if kb > 0:
        soft_glow(d, 540, 700, 60 + 100 * kb, (255, 220, 120), kb * (1 - 0.4 * kb), rings=((3, 40), (2, 80), (1.4, 140)))
        rng = np.random.default_rng(4)
        for i in range(40):
            aa = rng.random() * 6.283; rr = 80 + 380 * kb * (0.5 + rng.random() * 0.5)
            x, y = 540 + rr * math.cos(aa), 700 + rr * math.sin(aa)
            d.rounded_rectangle([x - 18, y - 8, x + 18, y + 8], 4, fill=A(GOLD, kb))
    pop_text(im, "GOLD!", F("black", 170), GOLD, 540, 345, clamp((t - V.wt("gold", 0, "Gold")) / 0.35))

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: ns(im, d, x, y, 80, t, k))

DRAW = dict(hook=hook, size=size, mass=mass, spoon=spoon, spin=spin, pulsar=pulsar, mountain=mountain, gold=gold, outro=outro)

def sfx(V, fx):
    fx.ding(V.wt("size", 0, "20"), 1568, 0.12); fx.pop(V.wt("size", 0, "Stadt"), 700, 0.2)
    fx.impact(V.wt("mass", 0, "schwerer"), 0.5)
    fx.pop(V.wt("spoon", 0, "Teelöffel"), 900, 0.2); fx.impact(V.wt("spoon", 0, "Milliarden"), 0.6)
    fx.whoosh(V.lt("spin"), 2.0, 0.2); fx.rise(V.wt("spin", 0, "700") - 0.6, 1.2, 300, 1500, 0.05)
    for k in range(5): fx.beep(V.wt("pulsar", 0, "blinken") + k * 0.95, 1400, 0.05, 0.04)
    fx.whistle_down(V.wt("mountain", 0, "Berge"), 1.0, 0.06); fx.ding(V.wt("mountain", 0, "Millimeter"), 1760, 0.12)
    fx.rise(V.lt("gold") - 0.1, max(0.5, V.wt("gold", 0, "zusammenstossen") - V.lt("gold") + 0.1), 200, 1200, 0.05)
    fx.impact(V.wt("gold", 0, "zusammenstossen"), 0.8); fx.chime(V.wt("gold", 0, "Gold"), (1568, 2093, 2637, 3136, 4186), 0.06, 0.09)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "neutronensterne")
