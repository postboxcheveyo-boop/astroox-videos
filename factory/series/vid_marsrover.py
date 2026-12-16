from kit4 import *

THEMES = {"mars": ((120, 60, 40), (200, 130, 90)), "space": ((8, 6, 18), (40, 20, 30))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=52, bpm=94, seed=361, minor=False)
def theme_for(V, t): return "space" if V.at(t)["key"] in ("delay",) else "mars"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def hook(V, im, d, t, sc):
    def sp(im, d, t, x, y, k):
        paste_c(im, mars(150, t * 0.03), x - 120, y - 40, k)
        rover(d, x + 120, y + 200, 0.9, k, t)
    draw_hook_common(V, im, d, t, sc, "MARS-ROVER", sp)

def first(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    mars_ground(d, kin)
    rover(d, 330, 1060, 0.8, kin, t, small=True)
    km = clamp((t - V.wt("first", 0, "Mikrowelle") + 0.2) / 0.4)
    d.rounded_rectangle([640, 880, 900, 1040], 14, fill=A((230, 230, 235), km)); d.rectangle([660, 900, 820, 1020], fill=A((40, 40, 50), km))
    for j in range(3): d.ellipse([845, 910 + j * 34, 875, 940 + j * 34], fill=A((150, 150, 160), km))
    pop_text(im, "1997", F("black", 160), CREAM, 540, 345, clamp((t - V.wt("first", 0, "1997")) / 0.35))
    txt(d, (540, 455), "so gross wie eine Mikrowelle", font=F("black", 50), fill=A((60, 20, 10), km), anchor="mm")

def oppy(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    mars_ground(d, kin)
    x = 220 + (lt * 50) % 640
    rover(d, x, 1060, 1.0, kin, t)
    g = eio((t - V.wt("oppy", 0, "15") + 0.5) / 1.4)
    k3 = clamp((t - V.wt("oppy", 0, "drei")) / 0.3)
    txt(d, (300, 560), "geplant: 3 Monate", font=F("black", 46), fill=A(WHITE, k3), anchor="mm")
    if k3: d.line([150, 560, 450, 560], fill=A(RED, clamp((t - V.wt("oppy", 0, "15")) / 0.3)), width=6)
    pop_text(im, f"{int(15 * g)} JAHRE", F("black", 140), CREAM, 680, 345, clamp((t - V.wt("oppy", 0, "15")) / 0.35))

def car(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    mars_ground(d, kin)
    rover(d, 360, 1060, 1.3, kin, t)
    kc = clamp((t - V.wt("car", 0, "Auto") + 0.2) / 0.4)
    # car silhouette
    d.rounded_rectangle([660, 930, 980, 1010], 20, fill=A((70, 120, 200), kc)); d.polygon([(720, 930), (760, 880), (890, 880), (930, 930)], fill=A((70, 120, 200), kc))
    for x in (720, 920): d.ellipse([x - 28, 990, x + 28, 1046], fill=A((30, 30, 35), kc))
    pop_text(im, "AUTO-GROSS", F("black", 130), CREAM, 540, 345, kc)

def heli(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    mars_ground(d, kin)
    rover(d, 260, 1060, 1.1, kin, t)
    up = eio((t - V.wt("heli", 0, "Helikopter") + 0.2) / 1.5)
    helicopter(d, 700, lerp(1020, 640, up), 1.4, kin, t)
    pop_text(im, "FLUG AUF DEM MARS", F("black", 92), CREAM, 540, 345, clamp((t - V.wt("heli", 0, "erste")) / 0.35))
    txt(d, (540, 455), "erstes Fluggerät auf einem anderen Planeten", font=F("bold", 40), fill=A((60, 20, 10), clamp((t - V.wt("heli", 0, "Planeten")) / 0.4)), anchor="mm")

def delay(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(80, t * 0.05), 150, 780, kin)
    paste_c(im, mars(60, t * 0.05), 930, 780, kin)
    ph = ((t - sc["start"]) * 0.3) % 1
    x = lerp(240, 860, ph)
    for j in range(3): d.arc([x - 30 - j * 18, 740 - j * 18, x + 30 + j * 18, 820 + j * 18], -40, 40, fill=A(CYAN, kin * (1 - j * 0.3)), width=5)
    pop_text(im, "BIS 20 MINUTEN", F("black", 104), CREAM, 540, 345, clamp((t - V.wt("delay", 0, "20")) / 0.35))
    txt(d, (540, 455), "Rover fahren selbstständig", font=F("black", 52), fill=A(ORANGE, clamp((t - V.wt("delay", 0, "selbstständig")) / 0.4)), anchor="mm")

def slow(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    mars_ground(d, kin)
    x = 300 + lt * 8
    rover(d, x, 1060, 1.2, kin, t * 0.2)
    snail_x = 760 + lt * 6
    d.ellipse([snail_x - 40, 1000, snail_x + 40, 1060], fill=A((170, 120, 70), kin)); d.ellipse([snail_x - 70, 1040, snail_x + 60, 1062], fill=A((200, 180, 140), kin))
    pop_text(im, "CM PRO SEKUNDE", F("black", 104), CREAM, 540, 345, clamp((t - V.wt("slow", 0, "Zentimeter")) / 0.35))
    txt(d, (540, 455), "sehr langsam", font=F("black", 56), fill=A((60, 20, 10), clamp((t - V.wt("slow", 0, "langsam")) / 0.4)), anchor="mm")

def song(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    mars_ground(d, kin)
    rover(d, 380, 1060, 1.4, kin, t * 0.1)
    kn = clamp((t - V.wt("song", 0, "Geburtstagslied") + 0.2) / 0.4)
    for j in range(5):
        u = ((t * 0.5 + j * 0.2) % 1)
        txt(d, (560 + 260 * u, 820 - 260 * u + 20 * math.sin(t * 3 + j)), "♪", font=F("black", 60), fill=A(GOLD, kn * (1 - u)), anchor="mm")
    d.polygon([(700, 900), (760, 900), (730, 830)], fill=A(PINK, kn)); d.ellipse([722, 822, 738, 838], fill=A(GOLD, kn))
    pop_text(im, "HAPPY BIRTHDAY", F("black", 104), CREAM, 540, 345, kn)
    txt(d, (540, 455), "selbst gesummt", font=F("black", 52), fill=A((60, 20, 10), kn), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: (paste_c(im, mars(130, t * 0.03), x, y - 40, k), rover(d, x + 60, y + 170, 0.7, k, t)))

DRAW = dict(hook=hook, first=first, oppy=oppy, car=car, heli=heli, delay=delay, slow=slow, song=song, outro=outro)

def sfx(V, fx):
    fx.ding(V.wt("first", 0, "1997"), 1568, 0.12); fx.pop(V.wt("first", 0, "Mikrowelle"), 900, 0.2)
    fx.rise(V.wt("oppy", 0, "15") - 0.5, 1.4, 300, 1200, 0.05)
    fx.impact(V.wt("car", 0, "Auto"), 0.3)
    fx.whoosh(V.wt("heli", 0, "Helikopter"), 1.5, 0.15)
    for k in range(3): fx.beep(V.lt("delay") + 0.4 + k * 1.1, 1500, 0.06, 0.04)
    fx.whistle_down(V.wt("slow", 0, "langsam"), 1.0, 0.04)
    fx.chime(V.wt("song", 0, "Geburtstagslied"), (1047, 1319, 1568, 2093), 0.12, 0.08)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "marsrover")
