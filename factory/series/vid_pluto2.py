from kit import *

THEMES = {"space": ((6, 6, 14), (40, 30, 40)), "warm": ((40, 15, 30), (110, 40, 60))}
STAR_WEIGHT = {"space": 1.0, "warm": 0.5}
MUSIC = dict(root=48, bpm=88, seed=121)
def theme_for(V, t): return "warm" if V.at(t)["key"] in ("heart", "name") else "space"
def backdrop_wanted(V, t): return V.at(t)["key"] in ("dwarf",)
def backdrop(im, t, cy): paste_c(im, pluto(560, 0.0 + 0.02 * math.sin(t * 0.3)), 540, cy)
PL = lambda r, t: pluto(r, 0.03 * math.sin(t * 0.4))

def probe(im, cx, cy, scale, k, rot=0):
    sp = Image.new("RGBA", (360, 260), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
    ds.polygon([(120, 110), (260, 80), (300, 160), (150, 200)], fill=(215, 200, 150))
    ds.ellipse([20, 30, 170, 200], fill=(235, 235, 240)); ds.ellipse([55, 70, 135, 160], fill=(200, 200, 210))
    ds.line([95, 115, 20, 115], fill=(200, 200, 210), width=8)
    ds.rectangle([250, 140, 330, 175], fill=(60, 60, 70))
    if rot: sp = sp.rotate(rot, expand=True, resample=Image.BICUBIC)
    sp = sp.resize((int(sp.width * scale), int(sp.height * scale)), Image.BILINEAR)
    paste_c(im, sp, cx, cy, k)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "PLUTO", lambda im, d, t, x, y, k: paste_c(im, PL(240, t), x, y, k))

def dwarf(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    pop_text(im, "2006", F("black", 160), CREAM, 540, 360, clamp((t - V.wt("dwarf", 0, "2006")) / 0.35))
    kp = eo((t - V.wt("dwarf", 0, "Planet")) / 0.4)
    if kp > 0:
        pill(d, 540, 620, "PLANET", F("black", 80), (80, 80, 90, int(255 * kp)), (255, 255, 255, int(255 * kp)))
        kx = eo((t - V.wt("dwarf", 0, "Planet") - 0.4) / 0.3)
        if kx > 0: d.line([340, 650, 340 + 400 * kx, 590], fill=A(RED, 1), width=18)
    kz = eo((t - V.wt("dwarf", 0, "Zwergplanet")) / 0.4)
    if kz > 0: pill(d, 540, 800, "ZWERGPLANET", F("black", 80), (255, 140, 50, int(255 * kz)), (30, 10, 10, int(255 * kz)))

def small(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    # diameters: Moon 3475 km, Pluto 2377 km
    paste_c(im, moon(200, 0.1), 340, 720, kin); d.text((340, 980), "Mond", font=F("black", 52), fill=A(WHITE, kin), anchor="mm")
    kp = eo((t - V.wt("small", 0, "kleiner") + 0.2) / 0.5)
    paste_c(im, PL(137, t), 800, 760, kp); d.text((800, 980), "Pluto", font=F("black", 52), fill=A(GOLD, kp), anchor="mm")
    pop_text(im, "KLEINER ALS DER MOND", F("black", 74), CREAM, 540, 360, clamp((t - V.wt("small", 0, "Mond")) / 0.35))

def year(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 720
    glow_disc(d, cx - 60, cy, 30, (255, 200, 80), kin); d.ellipse([cx - 90, cy - 30, cx - 30, cy + 30], fill=A((255, 225, 120), kin))
    d.ellipse([cx - 440, cy - 220, cx + 380, cy + 220], outline=A(WHITE, 0.3 * kin), width=3)
    g = clamp((t - V.wt("year", 0, "Jahr")) / 3.0)
    a = math.pi + 2 * math.pi * (1930 - 1930 + 95 / 248) * eio(g)
    px, py = cx - 30 + 410 * math.cos(a), cy + 220 * math.sin(a)
    paste_c(im, PL(26, t), px, py, kin)
    pop_text(im, f"{int(248 * eio(g))} Jahre", F("black", 120), CREAM, 540, 340, clamp((t - V.wt("year", 0, "Jahr")) / 0.35))
    d.text((540, 1050), "seit 1930 erst ~38 % geschafft", font=F("bold", 44), fill=A(WHITE, clamp((t - V.wt("year", 0, "248")) / 0.6)), anchor="mm")

def heart(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    zoom = 1 + 0.25 * eio((t - V.wt("heart", 0, "Herz") + 0.3) / 1.0)
    p = PL(int(260 * zoom), t)
    paste_c(im, p, 540, 730, kin)
    beat = 1 + 0.06 * max(0, math.sin(t * 7)) * clamp((t - V.wt("heart", 0, "Herz")) / 0.3)
    pop_text(im, "♥", F("black", int(130 * beat)), (255, 90, 120), 540, 330, clamp((t - V.wt("heart", 0, "Herz")) / 0.35)) if False else None
    k = clamp((t - V.wt("heart", 0, "Herz")) / 0.35)
    if k > 0:
        s = 70 * beat * back(k); x, y = 540, 330
        d.ellipse([x - s, y - s * 0.75, x, y + s * 0.25], fill=A((255, 90, 120), 1)); d.ellipse([x, y - s * 0.75, x + s, y + s * 0.25], fill=A((255, 90, 120), 1))
        d.polygon([(x - s * 0.97, y - s * 0.1), (x + s * 0.97, y - s * 0.1), (x, y + s * 1.0)], fill=A((255, 90, 120), 1))
    d.text((540, 1060), "Tombaugh Regio", font=F("black", 56), fill=A(CREAM, clamp((t - V.wt("heart", 0, "Eis")) / 0.5)), anchor="mm")
    pop_text(im, "≈ 1'600 km breit", F("black", 72), GOLD, 540, 1140, clamp((t - V.wt("heart", 1, "1'600")) / 0.35))

def name(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    stick(d, 330, 1000, 0, (255, 190, 150), kin, arms_up=t > V.wt("name", 0, "Namen"), scale=1.6)
    d.text((330, 1060), "11 Jahre", font=F("black", 50), fill=A(WHITE, kin), anchor="mm")
    k = eo((t - V.wt("name", 0, "Mädchen")) / 0.5)
    if k > 0:
        d.rounded_rectangle([480, 470, 1000, 700], 50, fill=A(WHITE, k)); d.polygon([(520, 690), (460, 790), (600, 695)], fill=A(WHITE, k))
        d.text((740, 585), "«Pluto!»", font=F("black", 100), fill=A((40, 20, 40), k), anchor="mm")
    d.text((540, 340), "Venetia Burney, 1930", font=F("black", 64), fill=A(CREAM, clamp((t - V.wt("name", 0, "Namen")) / 0.4)), anchor="mm")

def probe_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("probe", 0, "flog")) / 3.0)
    paste_c(im, earth(40), 120, 900, kin)
    paste_c(im, PL(70, t), 960, 520, kin)
    x, y = lerp(170, 870, g), lerp(870, 560, g)
    d.line([170, 870, x, y], fill=A(WHITE, 0.4 * kin), width=4)
    probe(im, x, y, 0.45, kin, rot=20)
    yrs = 9.5 * g
    pop_text(im, f"{de_num(yrs, 1)} Jahre", F("black", 120), CREAM, 540, 340, clamp((t - V.wt("probe", 0, "flog")) / 0.35))
    d.text((540, 1060), "New Horizons, 2006 – 2015", font=F("bold", 46), fill=A(WHITE, kin * 0.85), anchor="mm")
    pop_text(im, "über 50'000 km/h", F("black", 72), GOLD, 540, 1140, clamp((t - V.wt("probe", 1, "50'000")) / 0.35))

def ashes(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    probe(im, 540, 700, 1.3, kin, rot=8 * math.sin(t * 0.5))
    k = eo((t - V.wt("ashes", 0, "Asche")) / 0.5)
    if k > 0:
        glow_disc(d, 520, 690, 36, (255, 220, 150), k)
        d.rounded_rectangle([490, 660, 550, 720], 12, fill=A((210, 180, 120), k))
    pop_text(im, "Clyde Tombaugh", F("black", 96), CREAM, 540, 340, clamp((t - V.wt("ashes", 0, "Entdeckers")) / 0.35))
    d.text((540, 1040), "Entdecker von Pluto (1930)", font=F("bold", 46), fill=A(WHITE, clamp((t - V.wt("ashes", 0, "Clyde")) / 0.5)), anchor="mm")



DRAW = dict(hook=hook, dwarf=dwarf, small=small, year=year, heart=heart, name=name, probe=probe_, ashes=ashes)

def sfx(V, fx):
    fx.impact(V.wt("dwarf", 0, "2006"), 0.4); fx.buzzer(V.wt("dwarf", 0, "Planet") + 0.4, 0.06); fx.ding(V.wt("dwarf", 0, "Zwergplanet"), 1568, 0.15)
    fx.pop(V.wt("small", 0, "kleiner"), 900, 0.2)
    fx.whoosh(V.wt("year", 0, "Jahr"), 3.0, 0.04)
    for k in range(4): fx.heartbeat(V.wt("heart", 0, "Herz") + k * 0.9, 0.25)
    fx.chime(V.lt("name", 0, end=True), (1319, 1568, 2093), 0.08, 0.08)
    fx.whoosh(V.wt("probe", 0, "flog"), 3.0, 0.04); fx.ding(V.wt("probe", 0, "flog") + 3.0, 1760, 0.15)
    fx.chime(V.lt("ashes", 0, end=True), (784, 988, 1175, 1568), 0.15, 0.07)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "pluto")
