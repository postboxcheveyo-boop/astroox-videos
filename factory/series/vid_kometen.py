from kit import *

THEMES = {"space": ((6, 8, 20), (25, 30, 60)), "night": ((3, 6, 25), (30, 25, 60)), "fire": ((40, 10, 0), (130, 50, 10))}
STAR_WEIGHT = {"space": 1.0, "night": 1.0, "fire": 0.3}
MUSIC = dict(root=51, bpm=98, seed=141)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"meteor": "night", "dino": "fire"}.get(k, "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def hook_sprite(im, d, t, x, y, k):
    comet(d, x - 40 * math.sin(t), y - 60, 32, math.radians(200), 500, k)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "KOMETEN", hook_sprite)

def snow(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 720
    rng = np.random.default_rng(3)
    pts = [(cx + 230 * (0.8 + 0.25 * rng.random()) * math.cos(a), cy + 200 * (0.8 + 0.25 * rng.random()) * math.sin(a)) for a in np.linspace(0, 6.28, 15)[:-1]]
    d.polygon(pts, fill=A((90, 85, 80), kin))
    for k in range(30):
        x, y = cx + (rng.random() - 0.5) * 360, cy + (rng.random() - 0.5) * 300
        s = 8 + rng.random() * 18
        col = [(235, 240, 250), (150, 140, 130), (110, 100, 95)][k % 3]
        d.ellipse([x - s, y - s, x + s, y + s], fill=A(col, kin))
    for i, (lab, col, word) in enumerate([("EIS", (200, 230, 255), "Eis"), ("STAUB", (200, 180, 150), "Staub"), ("GESTEIN", (170, 150, 130), "Gestein")]):
        k = eo((t - V.wt("snow", 0, word)) / 0.35)
        if k > 0: pill(d, 200 + i * 340, 1030, lab, F("black", 50), A(col, k), (20, 15, 25, int(255 * k)))
    pop_text(im, "SCHMUTZIGER SCHNEEBALL", F("black", 70), CREAM, 540, 340, clamp((t - V.wt("snow", 0, "Schneebälle")) / 0.35))

def tail(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 720
    glow_disc(d, cx, cy, 70, (255, 200, 80), kin); d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=A((255, 225, 120), kin))
    for i in range(3):
        a = t * 0.8 + i * 2.1
        x, y = cx + 340 * math.cos(a), cy + 240 * math.sin(a)
        ang = math.atan2(y - cy, x - cx)
        comet(d, x, y, 16, ang, 220, kin)
    pop_text(im, "WEG VON DER SONNE", F("black", 78), CREAM, 540, 340, clamp((t - V.wt("tail", 0, "weg")) / 0.35))

def meteor(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    rng = np.random.default_rng(8)
    for k in range(7):
        t0 = sc["start"] + 0.3 + rng.random() * (sc["end"] - sc["start"] - 1.0)
        ph = (t - t0) / 0.8
        if 0 < ph < 1:
            x0, y0 = 150 + rng.random() * 700, 300 + rng.random() * 300
            x, y = x0 + 360 * ph, y0 + 220 * ph
            d.line([x0 + 360 * max(0, ph - 0.35), y0 + 220 * max(0, ph - 0.35), x, y], fill=(255, 250, 220, int(255 * (1 - ph))), width=5)
    pts = [(0, 1060)] + [(x_, 1040 - 50 * math.exp(-((x_ - 300) / 200) ** 2) + 10 * math.sin(x_ / 50)) for x_ in range(0, W + 1, 30)] + [(W, 1180), (0, 1180)]
    d.polygon(pts, fill=A((10, 10, 20), kin))
    stick(d, 760, 1060, 0, (30, 30, 45), kin, arms_up=True)
    kd = eo((t - V.wt("meteor", 0, "Staubkörner") + 0.2) / 0.5)
    if kd > 0:
        d.ellipse([440, 660, 640, 860], outline=A(WHITE, kd), width=6)
        d.ellipse([532, 752, 548, 768], fill=A((200, 180, 150), kd))
        d.text((540, 900), "~1 mm", font=F("black", 50), fill=A(WHITE, kd), anchor="mm")
    pop_text(im, "STERNSCHNUPPEN", F("black", 96), CREAM, 540, 340, clamp((t - V.wt("meteor", 0, "Sternschnuppen")) / 0.35))

def halley(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 300, 720
    glow_disc(d, cx, cy, 40, (255, 200, 80), kin); d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=A((255, 225, 120), kin))
    d.ellipse([cx - 120, cy - 170, cx + 720, cy + 170], outline=A(WHITE, 0.3 * kin), width=3)
    g = (t - sc["start"]) / 4.0
    a = math.pi + 2 * math.pi * g * 0.5
    x, y = cx + 300 + 420 * math.cos(a), cy + 170 * math.sin(a)
    comet(d, x, y, 14, math.atan2(y - cy, x - cx), 160, kin)
    pop_text(im, "alle 76 Jahre", F("black", 100), CREAM, 540, 340, clamp((t - V.wt("halley", 0, "76")) / 0.35))
    if t > V.wt("halley", 0, "2061") - 0.1: stamp(im, "2061", RED, 540, 1040, clamp((t - V.wt("halley", 0, "2061")) / 0.35), rot=-6, size=110)

def dino_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    from vid_milchstrasse import dino
    ti = V.wt("dino", 0, "Asteroid") + 0.4
    pts = [(0, 1000)] + [(x_, 990 + 20 * math.sin(x_ / 90)) for x_ in range(0, W + 1, 30)] + [(W, 1180), (0, 1180)]
    d.polygon(pts, fill=A((60, 70, 40), kin))
    dino(d, 380, 900, 1.2, kin)
    g = clamp((t - (ti - 1.4)) / 1.4)
    if g < 1:
        x, y = lerp(1100, 760, g), lerp(220, 960, g)
        for k in range(12): d.ellipse([x - 40 + k * 14, y - 40 - k * 30, x + 40 + k * 14, y + 40 - k * 30], fill=(255, 150, 60, int(120 * (1 - k / 12))))
        asteroid(d, x, y, 45, 3, 1.0)
    else:
        e = clamp((t - ti) / 1.0)
        glow_disc(d, 760, 960, 200 + 600 * e, (255, 200, 120), 1 - e)
    pop_text(im, "vor 66 Mio. Jahren", F("black", 86), CREAM, 540, 340, clamp((t - V.wt("dino", 0, "66")) / 0.35))

def belt(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    rng = np.random.default_rng(10)
    for k in range(40):
        x = (rng.random() * W + t * 20) % W; y = 320 + rng.random() * 800
        asteroid(d, x, y, 4 + rng.random() * 10, k, kin * 0.9)
    g = clamp((t - V.wt("belt", 0, "Raumsonden")) / 2.5)
    from vid_pluto import probe
    probe(im, lerp(-100, 1180, g), lerp(900, 500, g), 0.4, kin, rot=15)
    pop_text(im, "FAST LEER", F("black", 120), CREAM, 540, 340, clamp((t - V.wt("belt", 0, "leer")) / 0.35))
    d.text((540, 460), "oft über 1 Mio. km Abstand", font=F("bold", 46), fill=A(WHITE, clamp((t - V.wt("belt", 0, "leer")) / 0.5)), anchor="mm")

def dart(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ti = V.wt("dart", 0, "rammte") + 0.3
    asteroid(d, 640, 720, 150, 5, kin)
    r = 300; a = t * 0.9
    mx, my = 640 + r * math.cos(a), 720 + r * 0.35 * math.sin(a)
    d.ellipse([640 - r, 720 - r * 0.35, 640 + r, 720 + r * 0.35], outline=A(WHITE, 0.3 * kin), width=3)
    if t < ti:
        g = clamp((t - (ti - 1.2)) / 1.2)
        sx, sy = lerp(-50, mx, g), lerp(300, my, g)
        d.rectangle([sx - 20, sy - 12, sx + 20, sy + 12], fill=A(WHITE, kin)); d.line([sx - 50, sy, sx + 50, sy], fill=A(CYAN, kin), width=4)
        asteroid(d, mx, my, 40, 9, kin)
    else:
        e = clamp((t - ti) / 1.2)
        asteroid(d, mx, my, 40, 9, kin)
        for k in range(40):
            ang = k * 0.4; rr = 220 * e
            d.ellipse([mx + rr * math.cos(ang) - 5, my + rr * math.sin(ang) * 0.6 - 5, mx + rr * math.cos(ang) + 5, my + rr * math.sin(ang) * 0.6 + 5], fill=A((220, 200, 170), 1 - e))
    pop_text(im, "BAHN GEÄNDERT", F("black", 100), CREAM, 540, 340, clamp((t - V.wt("dart", 0, "Bahn")) / 0.35))
    d.text((540, 1050), "Mission DART: −33 Minuten Umlaufzeit", font=F("bold", 42), fill=A(WHITE, clamp((t - V.wt("dart", 0, "veränderte")) / 0.5)), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, hook_sprite)

DRAW = dict(hook=hook, snow=snow, tail=tail, meteor=meteor, halley=halley, dino=dino_, belt=belt, dart=dart, outro=outro)

def sfx(V, fx):
    for w in ("Eis", "Staub", "Gestein"): fx.pop(V.wt("snow", 0, w), 900, 0.15)
    fx.whoosh(V.lt("tail"), 2.0, 0.2); fx.ding(V.wt("tail", 0, "weg"), 1760, 0.15)
    for k in range(5): fx.whistle_down(V.lt("meteor") + 0.3 + k * 0.7, 0.6, 0.04)
    fx.whoosh(V.lt("halley"), 1.5, 0.25); fx.impact(V.wt("halley", 0, "2061"), 0.35)
    ti = V.wt("dino", 0, "Asteroid") + 0.4
    fx.whistle_down(ti - 1.4, 1.4, 0.08); fx.impact(ti, 1.0); fx.rumble(ti, 2.0, 0.4)
    fx.whoosh(V.wt("belt", 0, "Raumsonden"), 2.5, 0.2)
    ti = V.wt("dart", 0, "rammte") + 0.3
    fx.whoosh(ti - 1.2, 1.2, 0.3); fx.impact(ti, 0.7); fx.ding(V.wt("dart", 0, "Bahn"), 1568, 0.15)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "kometen")
