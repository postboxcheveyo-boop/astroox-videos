from kit import *

THEMES = {"space": ((6, 12, 20), (20, 55, 65)), "ice": ((10, 30, 50), (60, 110, 130)), "dark": ((2, 2, 6), (10, 12, 20)), "green": ((15, 30, 10), (60, 80, 20))}
STAR_WEIGHT = {"space": 1.0, "dark": 1.0}
MUSIC = dict(root=49, bpm=86, seed=101)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"cold": "ice", "dark": "dark", "smell": "green"}.get(k, "space")
def backdrop_wanted(V, t): return V.at(t)["key"] in ("telescope",)
def backdrop(im, t, cy): paste_c(im, uranus(560, t * 0.03), 540, cy)
def tilted(r, t, ang=98):
    p = uranus(r, t * 0.08)
    return p.rotate(ang - 90, resample=Image.BICUBIC)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "URANUS", lambda im, d, t, x, y, k: paste_c(im, uranus(240, t * 0.03), x, y, k))

def tilt(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("tilt", 0, "Seite") + 0.3) / 1.2)
    ang = lerp(0, 98, g)
    cx, cy = 540, 720
    p = uranus(220, t * 0.1).rotate(-ang, resample=Image.BICUBIC)
    paste_c(im, p, cx, cy, kin)
    a = math.radians(-90 - ang) * -1
    ax, ay = math.sin(math.radians(ang)), -math.cos(math.radians(ang))
    d.line([cx - ax * 330, cy - ay * 330, cx + ax * 330, cy + ay * 330], fill=A(ORANGE, kin), width=8)
    pop_text(im, f"{int(98 * g)}°", F("black", 150), CREAM, 540, 360, clamp((t - V.wt("tilt", 0, "Seite")) / 0.35))
    d.text((540, 1080), "rollt wie eine Kugel", font=F("bold", 48), fill=A(WHITE, clamp((t - V.wt("tilt", 0, "rollt")) / 0.5)), anchor="mm")

def dark(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 720
    glow_disc(d, 140, 720, 60, (255, 200, 80), kin); d.ellipse([80, 660, 200, 780], fill=A((255, 225, 120), kin))
    for k in range(6): d.line([200, 720 - 50 + k * 20, 360, 720 - 50 + k * 20], fill=A((255, 220, 150), 0.3 * kin), width=4)
    paste_c(im, tilted(200, t), cx + 80, cy, kin)
    d.pieslice([cx + 80 - 200, cy - 200, cx + 80 + 200, cy + 200], -90 + 0, 90, fill=(0, 0, 10, int(170 * kin)))
    g = eio((t - V.wt("dark", 0, "42") + 0.5) / 1.0)
    pop_text(im, f"{int(42 * g)} Jahre", F("black", 120), CREAM, 540, 340, clamp((t - V.wt("dark", 0, "42") + 0.5) / 0.35))
    d.text((540, 1050), "Nacht am Pol", font=F("black", 60), fill=A(CYAN, g), anchor="mm")

def cold(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("cold", 0, "224") + 0.8) / 1.2)
    thermometer(d, 280, 380, 1000, 0.85 - 0.8 * g, (90, 180, 255), kin)
    pop_text(im, f"−{int(224 * g)} °C", F("black", 140), (210, 240, 255), 690, 620, clamp((t - V.wt("cold", 0, "kälteste")) / 0.35))
    rng = np.random.default_rng(6)
    for k in range(40):
        x = rng.random() * W; y = (rng.random() * 900 + t * 60 * (0.5 + rng.random())) % 900 + 280
        s = 3 + rng.random() * 4
        d.line([x - s, y, x + s, y], fill=A(WHITE, kin * 0.7), width=2); d.line([x, y - s, x, y + s], fill=A(WHITE, kin * 0.7), width=2)
    stamp(im, "KÄLTESTER PLANET", (120, 200, 255), 690, 820, clamp((t - V.wt("cold", 0, "Planeten")) / 0.35), rot=-5, size=64)

def egg(d, x, y, s, k):
    d.ellipse([x - 60 * s, y - 80 * s, x + 60 * s, y + 80 * s], fill=A((245, 240, 225), k))
    d.line([x - 60 * s, y, x - 20 * s, y - 20 * s, x + 10 * s, y + 10 * s, x + 60 * s, y - 15 * s], fill=A((150, 140, 120), k), width=int(6 * s))

def smell(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, uranus(170, t * 0.05), 540, 720, kin)
    ke = eo((t - V.wt("smell", 0, "faulen") + 0.2) / 0.5)
    for i, (x, y) in enumerate([(230, 1000), (850, 960), (180, 520), (900, 500)]):
        egg(d, x, y + 8 * math.sin(t * 3 + i), 0.8, ke)
    for k in range(6):
        x0 = 400 + k * 55; ph = t * 2 + k
        pts = [(x0 + 18 * math.sin(ph + j * 0.7), 520 - j * 22) for j in range(9)]
        d.line(pts, fill=A((160, 210, 80), ke * 0.8), width=7)
    pop_text(im, "PFUI!", F("black", 140), LIME, 540, 340, clamp((t - V.wt("smell", 0, "Eiern")) / 0.35))

def telescope(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    sp = Image.new("RGBA", (500, 500), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
    ds.polygon([(60, 330), (400, 120), (440, 190), (100, 400)], fill=(190, 140, 80))
    ds.ellipse([390, 100, 470, 210], fill=(120, 90, 50))
    ds.line([180, 380, 120, 490], fill=(120, 90, 50), width=14); ds.line([220, 360, 290, 490], fill=(120, 90, 50), width=14)
    paste_c(im, sp, 330, 820, kin)
    g = eo((t - V.wt("telescope", 0, "Teleskop") + 0.2) / 0.6)
    for k in range(3): d.line([560, 640, 860, 430 - k * 20], fill=A((180, 230, 240), 0.3 * g), width=4)
    paste_c(im, uranus(60, t * 0.1), 860, 420, g)
    pop_text(im, "1781", F("black", 150), CREAM, 540, 370, clamp((t - V.wt("telescope", 0, "1781")) / 0.35))
    d.text((760, 1080), "William Herschel", font=F("bold", 46), fill=A(WHITE, clamp((t - V.wt("telescope", 0, "1781")) / 0.5)), anchor="mm")

def names(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 720
    paste_c(im, uranus(130, t * 0.05), cx, cy, kin)
    nm = ["Miranda", "Ariel", "Titania", "Oberon", "Puck", "Juliet"]
    for i, n_ in enumerate(nm):
        a = t * 0.3 + i * math.pi / 3
        x, y = cx + 330 * math.cos(a), cy + 250 * math.sin(a)
        k = eo((t - V.wt("names", 0, "Monde") - i * 0.15) / 0.4)
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=A((210, 210, 215), k))
        d.text((x, y - 40), n_, font=F("bold", 38), fill=A(WHITE, k), anchor="mm")
    pop_text(im, "SHAKESPEARE", F("black", 110), CREAM, 540, 330, clamp((t - V.wt("names", 0, "Shakespeare")) / 0.35))

def rings(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 720
    kr = eo((t - V.wt("rings", 0, "13") + 0.3) / 0.8)
    p = uranus(170, t * 0.05)
    paste_c(im, p, cx, cy, kin)
    for i in range(13):
        rx = 200 + i * 12; ry = 230 + i * 12
        if i / 13 > kr: break
        d.ellipse([cx - rx * 0.32, cy - ry, cx + rx * 0.32, cy + ry], outline=A((120, 140, 150), 0.7), width=3)
    pop_text(im, "13 RINGE", F("black", 110), CREAM, 540, 1110, clamp((t - V.wt("rings", 0, "13")) / 0.35))

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, uranus(210, t * 0.03), x, y, k))

DRAW = dict(hook=hook, tilt=tilt, dark=dark, cold=cold, smell=smell, telescope=telescope, names=names, rings=rings, outro=outro)

def sfx(V, fx):
    fx.whoosh(V.wt("tilt", 0, "Seite") - 0.3, 1.2, 0.3); fx.impact(V.wt("tilt", 0, "Seite") + 0.9, 0.4)
    fx.drone(V.lt("dark"), 4.0, 45, 0.07)
    fx.whistle_down(V.wt("cold", 0, "224") - 0.8, 1.2, 0.06); fx.chime(V.wt("cold", 0, "Planeten"), (2093, 2637, 3136), 0.07, 0.07)
    fx.boing(V.wt("smell", 0, "Eiern"), 0.15, up=False); fx.buzzer(V.wt("smell", 0, "Eiern") + 0.35, 0.05)
    fx.ding(V.wt("telescope", 0, "Teleskop"), 1568, 0.15); fx.impact(V.wt("telescope", 0, "1781"), 0.35)
    for k in range(6): fx.pop(V.wt("names", 0, "Monde") + k * 0.15, 900 + k * 80, 0.08)
    for k in range(13): fx.ding(V.wt("rings", 0, "13") - 0.3 + k * 0.06, 1500 + k * 60, 0.03, 0.5)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "uranus")
