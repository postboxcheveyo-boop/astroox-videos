from kit import *

THEMES = {"space": ((4, 8, 26), (15, 30, 80)), "storm": ((10, 20, 60), (30, 60, 130)), "deep": ((2, 4, 15), (10, 15, 40))}
STAR_WEIGHT = {"space": 1.0, "deep": 1.0}
MUSIC = dict(root=47, bpm=90, seed=111)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"wind": "storm", "diamonds": "deep"}.get(k, "space")
def backdrop_wanted(V, t): return V.at(t)["key"] in ("year",)
def backdrop(im, t, cy): paste_c(im, neptune(560, t * 0.03), 540, cy)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "NEPTUN", lambda im, d, t, x, y, k: paste_c(im, neptune(240, t * 0.03), x, y, k))

def math_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.rounded_rectangle([80, 380, 1000, 900], 30, fill=A((20, 40, 30), kin), outline=A((120, 90, 60), kin), width=16)
    eqs = ["F = G·m₁·m₂ / r²", "Δr = 0,03 AE", "a ≈ 30,1 AE"]
    for i, e in enumerate(eqs):
        k = eo((t - V.wt("math", 0, "berechnet") + 0.4 - i * 0.35) / 0.4)
        d.text((540, 480 + i * 110), e, font=F("bold", 64), fill=A((235, 240, 230), k), anchor="mm")
    kp = eo((t - V.wt("math", 0, "Teleskop")) / 0.5)
    if kp > 0:
        paste_c(im, neptune(80, t * 0.05), 800, 800, kp)
        d.ellipse([700, 700, 900, 900], outline=A(RED, kp), width=8)
    pop_text(im, "BERECHNET!", F("black", 100), CREAM, 540, 315, clamp((t - V.wt("math", 0, "berechnet")) / 0.35))
    d.text((540, 990), "1846", font=F("black", 80), fill=A(GOLD, kp), anchor="mm")

def wind(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    wind_lines(d, t, kin, 300, 1150, 110, 2200, (200, 220, 255))
    paste_c(im, neptune(180, t * 0.3), 540, 720, kin)
    g = eio((t - V.wt("wind", 0, "2000") + 0.8) / 1.2)
    pop_text(im, f"{de_num(2100 * g)} km/h", F("black", 120), CREAM, 540, 340, clamp((t - V.wt("wind", 0, "schnellsten")) / 0.35))
    stamp(im, "REKORD", RED, 540, 1040, clamp((t - V.wt("wind", 0, "Sonnensystem")) / 0.35), rot=-6, size=84)

def year(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("year", 0, "165") + 0.8) / 1.2)
    pop_text(im, f"{int(165 * g)}", F("black", 220), CREAM, 540, 520, clamp((t - V.wt("year", 0, "Jahr")) / 0.35))
    d.text((540, 690), "Erdjahre", font=F("black", 80), fill=A(CYAN, kin), anchor="mm")
    d.text((540, 790), "= 1 Neptunjahr", font=F("bold", 52), fill=A(WHITE, g), anchor="mm")

def lap(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 700
    glow_disc(d, cx, cy, 50, (255, 200, 80), kin); d.ellipse([cx - 50, cy - 50, cx + 50, cy + 50], fill=A((255, 225, 120), kin))
    d.ellipse([cx - 400, cy - 250, cx + 400, cy + 250], outline=A(WHITE, 0.3 * kin), width=3)
    g = eio((t - V.wt("lap", 0, "einmal") + 0.6) / 2.4)
    a = -math.pi / 2 + 2 * math.pi * g
    if g > 0: d.arc([cx - 400, cy - 250, cx + 400, cy + 250], -90, -90 + 360 * g, fill=A(CYAN, 0.9), width=8)
    paste_c(im, neptune(40, 0), cx + 400 * math.cos(a), cy + 250 * math.sin(a), kin)
    yr = int(lerp(1846, 2011, g))
    pop_text(im, f"{yr}", F("black", 150), CREAM, 540, 320, clamp((t - V.wt("lap", 0, "Entdeckung")) / 0.35))
    if t > V.wt("lap", 0, "2011"): stamp(im, "1 RUNDE", RED, 540, 1050, clamp((t - V.wt("lap", 0, "2011")) / 0.35), rot=-6, size=84)

def eye(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    sp = Image.new("RGBA", (560, 300), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
    ds.ellipse([10, 40, 550, 260], fill=(245, 245, 250)); ds.ellipse([190, 60, 370, 240], fill=(70, 130, 200)); ds.ellipse([245, 115, 315, 185], fill=(10, 10, 15))
    paste_c(im, sp, 540, 620, kin)
    kx = eo((t - V.wt("eye", 0, "nicht") + 0.1) / 0.35)
    if kx > 0:
        L = 300 * kx
        d.line([540 - L, 620 - L * 0.55, 540 + L, 620 + L * 0.55], fill=A(RED, 0.95), width=30)
        d.line([540 + L, 620 - L * 0.55, 540 - L, 620 + L * 0.55], fill=A(RED, 0.95), width=30)
    pop_text(im, "UNSICHTBAR", F("black", 110), CREAM, 540, 330, clamp((t - V.wt("eye", 0, "Auge")) / 0.35))
    d.text((540, 920), "nur mit Teleskop", font=F("bold", 52), fill=A(CYAN, clamp((t - V.wt("eye", 0, "Auge")) / 0.5)), anchor="mm")

def triton(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 720
    paste_c(im, neptune(170, t * 0.15), cx, cy, kin)
    arrow_arc(d, cx, cy, 220, 200, 320, A(CYAN, kin), 10, 40)
    d.ellipse([cx - 380, cy - 180, cx + 380, cy + 180], outline=A(WHITE, 0.3 * kin), width=3)
    a = -t * 1.0
    tx, ty = cx + 380 * math.cos(a), cy + 180 * math.sin(a)
    d.ellipse([tx - 28, ty - 28, tx + 28, ty + 28], fill=A((215, 200, 195), kin))
    d.text((tx, ty - 55), "Triton", font=F("bold", 36), fill=A(WHITE, kin), anchor="mm")
    kr = eo((t - V.wt("triton", 0, "falsche")) / 0.4)
    if kr > 0: arrow_arc(d, cx, cy, 430, 160, 40, A(ORANGE, kr), 14, 50)
    pop_text(im, "FALSCHE RICHTUNG", F("black", 86), ORANGE, 540, 340, kr)

def diamonds(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 1200
    for r, col in [(620, (40, 80, 190)), (460, (30, 55, 150)), (280, (20, 35, 100))]:
        d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=A(col, kin))
    kd = eo((t - V.wt("diamonds", 0, "Diamanten") + 0.4) / 0.5)
    rng = np.random.default_rng(12)
    for k in range(26):
        x = 200 + rng.random() * 680; sp = 120 + rng.random() * 100
        y = 650 + ((t * sp + rng.random() * 500) % 500)
        s = 14 + rng.random() * 10
        pts = [(x, y - s), (x + s * 0.8, y - s * 0.2), (x, y + s * 1.2), (x - s * 0.8, y - s * 0.2)]
        d.polygon(pts, fill=A((220, 245, 255), kd * 0.95)); d.line([pts[0], pts[2]], fill=A((150, 210, 255), kd), width=2)
    pop_text(im, "DIAMANTREGEN?", F("black", 100), CREAM, 540, 340, clamp((t - V.wt("diamonds", 0, "Diamanten")) / 0.35))
    d.text((540, 460), "(Vermutung der Forschung)", font=F("bold", 40), fill=A(WHITE, kd * 0.8), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, neptune(210, t * 0.03), x, y, k))

DRAW = dict(hook=hook, math=math_, wind=wind, year=year, lap=lap, eye=eye, triton=triton, diamonds=diamonds, outro=outro)

def sfx(V, fx):
    for k in range(3): fx.tick(V.wt("math", 0, "berechnet") - 0.4 + k * 0.35, 0.12)
    fx.ding(V.wt("math", 0, "Teleskop"), 1760, 0.18)
    fx.rumble(V.lt("wind", 0, end=True), 1.2, 0.35); fx.impact(V.wt("wind", 0, "Sonnensystem"), 0.4)
    fx.rise(V.wt("year", 0, "165") - 0.8, 1.2, 300, 800, 0.05); fx.ding(V.wt("year", 0, "165") + 0.4, 1568, 0.15)
    fx.whoosh(V.wt("lap", 0, "einmal") - 0.6, 2.4, 0.07); fx.impact(V.wt("lap", 0, "2011"), 0.35)
    fx.buzzer(V.wt("eye", 0, "nicht"), 0.06)
    fx.whoosh(V.wt("triton", 0, "falsche") - 0.2, 0.8, 0.35, rev=True)
    for k in range(10): fx.ding(V.wt("diamonds", 0, "Diamanten") - 0.2 + k * 0.18, 2400 + 300 * (k % 4), 0.05, 0.5)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "neptun")
