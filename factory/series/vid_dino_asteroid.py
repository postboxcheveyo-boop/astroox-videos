from kit4 import *

THEMES = {"space": ((8, 5, 18), (40, 18, 30)), "jungle": ((40, 90, 60), (140, 170, 110)), "fire": ((60, 15, 5), (160, 60, 15)), "sea": ((20, 60, 110), (60, 120, 170)), "dawn": ((80, 110, 160), (230, 170, 130))}
STAR_WEIGHT = {"space": 1.0, "fire": 0.2}
MUSIC = dict(root=46, bpm=90, seed=401)
def theme_for(V, t):
    k = V.at(t)["key"]
    return {"when": "jungle", "size": "jungle", "crater": "fire", "wave": "sea", "species": "fire", "birds": "dawn"}.get(k, "space")
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def rock(d, x, y, r, k, t=0.0, fire=True):
    if fire:
        for j in range(8):
            u = j / 8
            d.ellipse([x + 60 * u * 3 - r * (1 - u), y - 40 * u * 3 - r * (1 - u), x + 60 * u * 3 + r * (1 - u), y - 40 * u * 3 + r * (1 - u)], fill=A(lerpc((255, 220, 120), (255, 80, 20), u), k * (1 - u) * 0.7))
    asteroid(d, x, y, r, 3, k, col=(110, 90, 80))

def hook(V, im, d, t, sc):
    def sp(im, d, t, x, y, k):
        paste_c(im, earthp(150, t * 0.05), x - 60, y + 90, k)
        ph = (t * 0.25) % 1
        rock(d, x + 260 - 180 * ph, y - 220 + 120 * ph, 34, k, t)
    draw_hook_common(V, im, d, t, sc, "DINO-ASTEROID", sp)

def jungle(d, k):
    d.polygon([(0, 1060), (W, 1040), (W, 1250), (0, 1250)], fill=A((60, 100, 50), k))
    for x in (80, 260, 900, 1000):
        d.rectangle([x - 10, 860, x + 10, 1060], fill=A((90, 60, 40), k))
        for j in range(5):
            a = j * 1.25
            d.polygon([(x, 860), (x + 120 * math.cos(a), 860 + 40 * math.sin(a) + 20), (x + 100 * math.cos(a + 0.3), 860 + 40 * math.sin(a + 0.3) + 35)], fill=A((50, 130, 60), k))

def when(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    jungle(d, kin)
    dino(d, 560, 1060, 1.1, kin)
    g = eio((t - V.wt("when", 0, "66") + 0.6) / 1.2)
    pop_text(im, f"vor {int(66 * g)} MIO. JAHREN", F("black", 96), CREAM, 540, 345, clamp((t - V.wt("when", 0, "schlug")) / 0.35))

def size(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    d.polygon([(520, 990), (760, 640), (1000, 990)], fill=A((120, 120, 140), kin))
    d.polygon([(700, 730), (760, 640), (820, 730)], fill=A(WHITE, kin))
    txt(d, (760, 1030), "höchster Berg: 8,8 km", font=F("bold", 34), fill=A(WHITE, kin), anchor="mm")
    kr = clamp((t - V.wt("size", 0, "zehn") + 0.2) / 0.5)
    asteroid(d, 280, 790, 200 * kr + 1, 3, kr, col=(110, 90, 80))
    txt(d, (280, 1030), "Asteroid: ~10 km", font=F("bold", 34), fill=A(WHITE, kr), anchor="mm")
    pop_text(im, "~10 KM GROSS", F("black", 120), CREAM, 540, 345, kr)

def crater(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kc = eo((t - V.wt("crater", 0, "Krater") + 0.3) / 1.0)
    d.ellipse([540 - 420 * kc, 820 - 160 * kc, 540 + 420 * kc, 820 + 160 * kc], fill=A((60, 25, 10), kin), outline=A((255, 140, 40), kin), width=8)
    d.ellipse([540 - 300 * kc, 820 - 110 * kc, 540 + 300 * kc, 820 + 110 * kc], outline=A((200, 90, 30), kin * 0.7), width=4)
    pop_text(im, "180 KM KRATER", F("black", 110), CREAM, 540, 345, clamp((t - V.wt("crater", 0, "180")) / 0.35))
    txt(d, (540, 455), "in Mexiko", font=F("black", 56), fill=A(ORANGE, clamp((t - V.wt("crater", 0, "Mexiko")) / 0.4)), anchor="mm")

def speed(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, earthp(260, t * 0.03), 640, 1080, kin)
    ph = clamp(lt / 3.5)
    rock(d, lerp(120, 520, ph), lerp(520, 850, ph), 40, kin, t)
    g = eio((t - V.wt("speed", 0, "20") + 0.4) / 1.0)
    pop_text(im, f"{int(20 * g)} km/s", F("black", 140), CREAM, 540, 345, clamp((t - V.wt("speed", 0, "raste")) / 0.35))
    txt(d, (540, 455), "≈ 72'000 km/h", font=F("black", 56), fill=A(ORANGE, g), anchor="mm")

def wave(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("wave", 0, "Tsunamis") + 0.2) / 1.5)
    h = 500 * g
    pts = [(0, 1100)] + [(x, 1100 - h * math.exp(-((x - 300 - 400 * g) / 220) ** 2) - 10 * math.sin(x / 40 + t * 4)) for x in range(0, W + 1, 20)] + [(W, 1250), (0, 1250)]
    d.polygon(pts, fill=A((30, 90, 160), kin))
    stick(d, 900, 1100, 0, (20, 20, 30), kin, scale=0.35)
    pop_text(im, "100+ METER", F("black", 130), CREAM, 540, 345, clamp((t - V.wt("wave", 0, "100")) / 0.35))
    txt(d, (540, 455), "hohe Tsunamis", font=F("black", 56), fill=A(WHITE, g), anchor="mm")

def species(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    ks = clamp((t - V.wt("species", 0, "Viertel") + 0.2) / 0.8)
    for i in range(4):
        x = 220 + i * 210
        gone = i < 3
        c = (110, 110, 110) if (gone and ks > 0.3) else (80, 170, 80)
        dino(d, x + 60, 1000, 0.45, kin * (0.35 if (gone and ks > 0.3) else 1), col=c)
        if gone and ks > 0.3:
            d.line([x - 60, 820, x + 120, 1000], fill=A(RED, ks), width=8)
    pop_text(im, "3/4 STARBEN AUS", F("black", 110), CREAM, 540, 345, ks)

def birds(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    kb = clamp((t - V.wt("birds", 0, "Vögel") + 0.2) / 0.5)
    dino(d, 380, 1080, 0.9, kin * (1 - kb * 0.6))
    for j in range(6):
        bird(d, 600 + j * 70 + 40 * math.sin(t + j), 620 + j * 40 + 20 * math.sin(t * 2 + j), 0.8, kb, t + j, col=(40, 40, 60))
    pop_text(im, "VÖGEL = DINOS", F("black", 120), CREAM, 540, 345, kb)
    txt(d, (540, 455), "ihre Nachfahren leben noch", font=F("black", 50), fill=A((40, 30, 60), kb), anchor="mm")

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: (paste_c(im, earthp(130, t * 0.05), x - 40, y + 60, k), rock(d, x + 200 - 140 * ((t * 0.25) % 1), y - 170 + 90 * ((t * 0.25) % 1), 28, k, t)))

DRAW = dict(hook=hook, when=when, size=size, crater=crater, speed=speed, wave=wave, species=species, birds=birds, outro=outro)

def sfx(V, fx):
    fx.rise(V.wt("when", 0, "66") - 0.6, 1.2, 200, 800, 0.05)
    fx.impact(V.wt("size", 0, "zehn"), 0.35)
    fx.impact(V.wt("crater", 0, "Krater") - 0.3, 0.6); fx.rumble(V.wt("crater", 0, "Krater") - 0.3, 1.2, 0.2)
    fx.whoosh(V.lt("speed") - 0.3, 1.2, 0.25)
    fx.whoosh(V.wt("wave", 0, "Tsunamis"), 1.5, 0.2)
    fx.buzzer(V.wt("species", 0, "Viertel"), 0.05)
    fx.chime(V.wt("birds", 0, "Vögel"), (1568, 2093, 2637, 3136), 0.07, 0.08)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "dino-asteroid")
