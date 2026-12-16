from kit4 import *

THEMES = {"space": ((5, 5, 20), (25, 25, 60)), "gem": ((20, 30, 60), (60, 90, 140))}
STAR_WEIGHT = {"space": 1.0, "gem": 0.4}
MUSIC = dict(root=54, bpm=98, seed=381, minor=False)
def theme_for(V, t): return "gem" if V.at(t)["key"] == "diamond" else "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def beam(d, x0, y0, x1, y1, k, w=8, col=(255, 240, 180)):
    d.line([x0, y0, x1, y1], fill=A(col, k * 0.35), width=w * 3)
    d.line([x0, y0, x1, y1], fill=A(WHITE, k), width=w)

def hook(V, im, d, t, sc):
    def sp(im, d, t, x, y, k):
        ph = (t * 0.7) % 1
        beam(d, x - 350, y + 150, x - 350 + 700 * ph, y + 150 - 300 * ph, k)
        paste_c(im, star(70), x - 350, y + 150, k)
    draw_hook_common(V, im, d, t, sc, "LICHT", sp)

def speed(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    wind_lines(d, t, kin, 560, 1000, 30, 3000, (255, 240, 200))
    ph = (t * 1.6) % 1
    hx = -100 + 1300 * ph
    beam(d, hx - 420, 780, hx, 780, kin, 14)
    paste_c(im, star(26, (255, 240, 200)), hx, 780, kin)
    g = eio((t - V.wt("speed", 0, "300") + 0.6) / 1.2)
    pop_text(im, f"{de_num(300000 * g)} km/s", F("black", 104), CREAM, 540, 345, clamp((t - V.wt("speed", 0, "Licht")) / 0.35))
    txt(d, (540, 455), "pro SEKUNDE!", font=F("black", 56), fill=A(ORANGE, g), anchor="mm")

def earth(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(200, t * 0.05), 540, 780, kin)
    g = clamp((t - V.wt("earth", 0, "75") + 0.4) / 2.0)
    loops = 7.5 * eio(g)
    a = loops * 2 * math.pi
    for j in range(40):
        aa = a - j * 0.12
        if aa < 0: break
        d.ellipse([540 + 260 * math.cos(aa) - 6, 780 + 260 * math.sin(aa) - 6, 540 + 260 * math.cos(aa) + 6, 780 + 260 * math.sin(aa) + 6], fill=A(GOLD, kin * (1 - j / 40)))
    pop_text(im, f"{loops:.1f}×".replace(".", ","), F("black", 150), CREAM, 540, 345, clamp((t - V.wt("earth", 0, "Sekunde")) / 0.35))
    txt(d, (540, 455), "um die Erde – in 1 Sekunde", font=F("black", 50), fill=A(ORANGE, kin), anchor="mm")

def moon_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, moon(70, 0.1), 880, 700, kin)
    paste_c(im, earthp(110, t * 0.05), 180, 860, kin)
    ph = clamp((t - V.wt("moon", 0, "Sekunde") + 1.2) / 1.3)
    beam(d, 820, 720, lerp(820, 280, ph), lerp(720, 830, ph), kin * (ph > 0))
    pop_text(im, "1,3 SEKUNDEN", F("black", 120), CREAM, 540, 345, clamp((t - V.wt("moon", 0, "Sekunde")) / 0.35))
    txt(d, (540, 455), "vom Mond zur Erde", font=F("black", 52), fill=A(ORANGE, kin), anchor="mm")

def sun_(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sun(140, t * 0.02), 140, 760, kin)
    paste_c(im, earthp(50, t * 0.05), 930, 760, kin)
    ph = clamp(lt / 4.0)
    beam(d, 280, 760, lerp(280, 880, ph), 760, kin)
    clock(d, 640, 1030, 90, kin, t * 4)
    pop_text(im, "8 MINUTEN", F("black", 140), CREAM, 540, 345, clamp((t - V.wt("sun", 0, "acht")) / 0.35))

def limit(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    rocket_x = 200 + 500 * eo(clamp(lt / 3))
    d.line([900, 560, 900, 1060], fill=A(RED, kin), width=8)
    txt(d, (960, 1100), "Lichtgeschwindigkeit", font=F("black", 36), fill=A(RED, kin), anchor="rm")
    d.polygon([(rocket_x + 80, 810), (rocket_x - 60, 760), (rocket_x - 60, 860)], fill=A((230, 230, 240), kin))
    d.polygon([(rocket_x - 60, 780), (rocket_x - 60 - 60 * (1 + 0.2 * math.sin(t * 30)), 810), (rocket_x - 60, 840)], fill=A((255, 160, 40), kin))
    pop_text(im, "UNERREICHBAR", F("black", 120), CREAM, 540, 345, clamp((t - V.wt("limit", 0, "Nichts")) / 0.35))
    txt(d, (540, 455), "für alles mit Masse", font=F("black", 52), fill=A(ORANGE, clamp((t - V.wt("limit", 0, "Masse")) / 0.4)), anchor="mm")

def diamond(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    diamond_gem(d, 540, 780, 2.6, kin)
    ph = (t * 0.5) % 1
    beam(d, 80, 700, lerp(80, 400, clamp(ph * 3)), 700 + 40 * clamp(ph * 3), kin)
    if ph > 0.33: beam(d, 400, 740, lerp(400, 680, clamp((ph - 0.33) * 1.5)), lerp(740, 800, clamp((ph - 0.33) * 1.5)), kin * 0.8, 6, (180, 230, 255))
    pop_text(im, "< HALB SO SCHNELL", F("black", 96), CREAM, 540, 345, clamp((t - V.wt("diamond", 0, "halb")) / 0.35))
    txt(d, (540, 455), "Licht im Diamanten", font=F("black", 52), fill=A(CYAN, kin), anchor="mm")

def year(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.line([120, 800, 960, 800], fill=A(GOLD, kin), width=6)
    for x in (120, 960): d.line([x, 770, x, 830], fill=A(GOLD, kin), width=6)
    txt(d, (540, 860), "1 Lichtjahr", font=F("black", 56), fill=A(WHITE, kin), anchor="mm")
    kb = clamp((t - V.wt("year", 0, "Billionen") + 0.2) / 0.4)
    pop_text(im, "STRECKE, KEINE ZEIT", F("black", 88), CREAM, 540, 345, clamp((t - V.wt("year", 0, "Strecke")) / 0.35))
    txt(d, (540, 700), "≈ 9'460'000'000'000 km", font=F("black", 54), fill=A(ORANGE, kb), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: (paste_c(im, star(80), x - 200, y, k), beam(d, x - 200, y, x - 200 + 400 * ((t * 0.7) % 1), y, k)))

DRAW = dict(hook=hook, speed=speed, earth=earth, moon=moon_, sun=sun_, limit=limit, diamond=diamond, year=year, outro=outro)

def sfx(V, fx):
    fx.whoosh(V.lt("speed") - 0.3, 0.8, 0.3); fx.rise(V.wt("speed", 0, "300") - 0.6, 1.2, 300, 1500, 0.05)
    for k in range(7): fx.pop(V.wt("earth", 0, "75") - 0.4 + k * 0.28, 900 + 80 * k, 0.07)
    fx.ding(V.wt("moon", 0, "Sekunde") + 0.1, 1568, 0.1)
    for k in range(6): fx.tick(V.lt("sun") + 0.3 + k * 0.5, 0.04)
    fx.buzzer(V.wt("limit", 0, "Nichts"), 0.06)
    fx.chime(V.wt("diamond", 0, "Diamanten"), (2093, 2637, 3136, 4186), 0.06, 0.08)
    fx.impact(V.wt("year", 0, "Billionen"), 0.3)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "licht")
