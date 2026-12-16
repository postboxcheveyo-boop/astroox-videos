from kit3 import *

THEMES = {"space": ((5, 8, 22), (20, 30, 60)), "night": ((3, 10, 25), (10, 40, 50))}
STAR_WEIGHT = {"space": 1.0, "night": 1.0}
MUSIC = dict(root=50, bpm=84, seed=261, minor=False)
NIGHT = ("green", "height", "swiss", "south")
def theme_for(V, t): return "night" if V.at(t)["key"] in NIGHT + ("hook", "outro") else "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def hook_sprite(im, d, t, x, y, k):
    aurora(im, d, t, k, y0=y - 380, h=420, n=70)
    mountains(d, k, y=y + 260)

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "POLARLICHTER", hook_sprite, pill_col=LIME)

def sun_earth(im, d, t, k, particles=True, field=False, fk=0.0):
    paste_c(im, sun(150, t * 0.02, glow=150), 40, 720, k)
    ex, ey = 800, 720
    if field and fk > 0:
        for j in range(1, 6):
            r = 70 + j * 45
            d.arc([ex - r * 0.8, ey - r, ex + r * 0.8, ey + r], 200, 340, fill=A(CYAN, fk * 0.5), width=3)
            d.arc([ex - r * 0.8, ey - r, ex + r * 0.8, ey + r], 20, 160, fill=A(CYAN, fk * 0.5), width=3)
    paste_c(im, earthp(80, t * 0.05), ex, ey, k)
    if particles:
        rng = np.random.default_rng(2)
        for i in range(70):
            ph = (t * 0.35 + rng.random()) % 1; y0 = 720 + (rng.random() - 0.5) * 420
            x = lerp(200, ex - 40, ph); y = y0
            if field and fk > 0:
                # bend toward the poles near the Earth
                pole = ey - 85 if y0 < ey else ey + 85
                u = clamp((x - (ex - 300)) / 260)
                y = lerp(y0, pole, eio(u) * fk)
                x = lerp(x, ex + (rng.random() - 0.5) * 40, eio(u) * fk * 0.6)
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=A((255, 220, 140), k * (1 - ph * 0.3)))

def sun_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    sun_earth(im, d, t, kin)
    pop_text(im, "TEILCHEN", F("black", 130), CREAM, 540, 340, clamp((t - V.wt("sun", 0, "Teilchen")) / 0.35))
    txt(d, (540, 460), "Sonnenwind", font=F("black", 56), fill=A(ORANGE, clamp((t - V.wt("sun", 0, "Sonne")) / 0.4)), anchor="mm")

def field(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    fk = eio((t - V.wt("field", 0, "Magnetfeld") + 0.2) / 0.8)
    sun_earth(im, d, t, kin, field=True, fk=fk)
    pop_text(im, "MAGNETFELD", F("black", 120), CYAN, 540, 340, clamp((t - V.wt("field", 0, "Magnetfeld")) / 0.35))
    txt(d, (540, 460), "lenkt sie zu den Polen", font=F("black", 52), fill=A(WHITE, clamp((t - V.wt("field", 0, "Polen")) / 0.4)), anchor="mm")

def green(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    aurora(im, d, t, kin, y0=420, h=480, n=90)
    mountains(d, kin)
    ko = clamp((t - V.wt("green", 0, "Sauerstoff") + 0.2) / 0.4)
    if ko:
        d.ellipse([720, 900, 900, 1080], fill=A((30, 60, 40), ko), outline=A(LIME, ko), width=6)
        txt(d, (810, 990), "O", font=F("black", 110), fill=A(LIME, ko), anchor="mm")
    pop_text(im, "GRÜN = SAUERSTOFF", F("black", 84), LIME, 540, 340, clamp((t - V.wt("green", 0, "grüne")) / 0.35))

def height(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = clamp((t - V.wt("height", 0, "100") + 0.2) / 1.0)
    # ruler: ground at 1100, 300 km at 450
    def y_of(km): return 1100 - km / 300 * 600
    aurora(im, d, t, kin * eio(g), y0=y_of(300), h=y_of(100) - y_of(300), n=70, x0=320, x1=1040)
    mountains(d, kin, y=1110)
    d.line([160, y_of(0), 160, y_of(320)], fill=A(WHITE, kin), width=5)
    for km in (0, 100, 200, 300):
        d.line([140, y_of(km), 180, y_of(km)], fill=A(WHITE, kin), width=5)
        txt(d, (200, y_of(km)), f"{km} km", font=F("black", 38), fill=A(WHITE, kin), anchor="lm")
    pop_text(im, "100–300 km HOCH", F("black", 90), CREAM, 540, 340, clamp((t - V.wt("height", 0, "300")) / 0.35))

def swiss(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ks = clamp((t - V.wt("swiss", 0, "Sonnenstürmen") + 0.2) / 0.6)
    aurora(im, d, t, kin * (0.3 + 0.7 * ks), y0=380, h=440, cols=((255, 80, 150), (120, 255, 160)), n=80, seed=3)
    # alpine silhouette with a Matterhorn-like peak
    pts = [(0, 1000), (140, 900), (260, 950), (420, 760), (470, 700), (520, 780), (640, 880), (780, 820), (900, 900), (W, 860), (W, 1250), (0, 1250)]
    d.polygon(pts, fill=A((12, 14, 26), kin))
    d.polygon([(445, 730), (470, 700), (500, 750), (480, 745)], fill=A((200, 210, 230), kin))
    kf = clamp((t - V.wt("swiss", 0, "Schweiz") + 0.1) / 0.4)
    if kf:
        cx, cy, s = 820, 560, 70
        d.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], 10, fill=A((218, 41, 28), kf))
        d.rectangle([cx - s * 0.18, cy - s * 0.62, cx + s * 0.18, cy + s * 0.62], fill=A(WHITE, kf)); d.rectangle([cx - s * 0.62, cy - s * 0.18, cx + s * 0.62, cy + s * 0.18], fill=A(WHITE, kf))
    pop_text(im, "SOGAR IN DER SCHWEIZ", F("black", 76), CREAM, 540, 340, kf)
    txt(d, (540, 450), "zum Beispiel im Mai 2024", font=F("bold", 48), fill=A(ORANGE, kf * 0.9), anchor="mm")

def planets(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kj = clamp((t - V.wt("planets", 0, "Jupiter") + 0.2) / 0.4); ks = clamp((t - V.wt("planets", 0, "Saturn") + 0.2) / 0.4)
    for (x, sprite, k, r) in [(300, jup(150, t * 0.05), kj, 150), (790, saturn(110, t * 0.05), ks, 110)]:
        if k <= 0: continue
        paste_c(im, sprite, x, 720, k)
        for j in range(3):
            d.ellipse([x - r * 0.55 + j * 6, 720 - r - 30 + j * 8, x + r * 0.55 - j * 6, 720 - r + 20 + j * 4], outline=A((150, 120, 255), k * (0.6 + 0.3 * math.sin(t * 3 + j))), width=6)
    pop_text(im, "AUCH DORT!", F("black", 130), CREAM, 540, 340, clamp((t - V.wt("planets", 0, "Polarlichter")) / 0.35))

def south(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(200, t * 0.03), 540, 720, kin)
    kn = 0.6 + 0.3 * math.sin(t * 2)
    for j in range(3):
        d.ellipse([540 - 120 + j * 10, 720 - 230 + j * 6, 540 + 120 - j * 10, 720 - 170 + j * 4], outline=A(LIME, kin * kn), width=8)
    ks = clamp((t - V.wt("south", 0, "Südpol") + 0.1) / 0.4)
    for j in range(3):
        d.ellipse([540 - 120 + j * 10, 720 + 170 - j * 4, 540 + 120 - j * 10, 720 + 230 - j * 6], outline=A(LIME, ks * kn), width=8)
    txt(d, (540, 440), "Nordlicht", font=F("black", 52), fill=A(WHITE, kin), anchor="mm")
    txt(d, (540, 1000), "Südlicht", font=F("black", 52), fill=A(WHITE, ks), anchor="mm")
    pop_text(im, "SPIEGELBILD", F("black", 120), CREAM, 540, 350, clamp((t - V.wt("south", 0, "Spiegelbild")) / 0.35))

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, hook_sprite)

DRAW = dict(hook=hook, sun=sun_, field=field, green=green, height=height, swiss=swiss, planets=planets, south=south, outro=outro)

def sfx(V, fx):
    fx.whoosh(V.wt("sun", 0, "Teilchen") - 0.2, 1.4, 0.2)
    fx.rise(V.wt("field", 0, "Magnetfeld") - 0.2, 1.0, 300, 700, 0.05); fx.ding(V.wt("field", 0, "Polen"), 1568, 0.1)
    fx.chime(V.wt("green", 0, "Sauerstoff"), (1319, 1568, 2093), 0.08, 0.07)
    fx.rise(V.wt("height", 0, "100") - 0.2, 1.0, 400, 1000, 0.04)
    fx.chime(V.wt("swiss", 0, "Schweiz"), (1568, 2093, 2637, 3136), 0.07, 0.09)
    fx.pop(V.wt("planets", 0, "Jupiter"), 700, 0.2); fx.pop(V.wt("planets", 0, "Saturn"), 900, 0.2)
    fx.pop(V.wt("south", 0, "Südpol"), 800, 0.2); fx.ding(V.wt("south", 0, "Spiegelbild"), 1760, 0.12)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "polarlichter")
