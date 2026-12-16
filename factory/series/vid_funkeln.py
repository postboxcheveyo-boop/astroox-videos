from kit6 import *

THEMES = {"space": ((3, 5, 18), (20, 25, 55)), "dusk": ((10, 15, 45), (70, 50, 90))}
STAR_WEIGHT = {"space": 0.6, "dusk": 0.6}
MUSIC = dict(root=57, bpm=94, seed=55, minor=False)
def theme_for(V, t): return "dusk" if V.at(t)["key"] in ("sirius",) else "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def pair(d, t, k, reveal=0.0):
    bright_point(d, 330, 760, 10, k, (255, 240, 220), twinkle=1.0, t=t)
    bright_point(d, 750, 760, 12, k, (255, 225, 170))
    if reveal > 0:
        txt(d, (330, 880), "STERN", font=F("black", 50), fill=A(CYAN, reveal), anchor="mm")
        txt(d, (750, 880), "PLANET", font=F("black", 50), fill=A(GOLD, reveal), anchor="mm")

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.35)
    pair(d, t, kin)
    head(im, d, clamp((lt - 0.05) / 0.3), "STERN ODER PLANET?", "in 1 Sekunde erkennen", subk=kl(V, t, "hook", 1))

def air(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    for j in range(5):
        y = 620 + j * 100; d.rectangle([0, y, 1080, y + 100], fill=A(lerpc((60, 90, 150), (150, 90, 70), j % 2), kin * 0.25))
    pts = [(540 + 30 * math.sin(y / 40 + t * 6) * (y - 560) / 500, y) for y in range(560, 1120, 10)]
    d.line(pts, fill=A(WHITE, kin), width=6)
    if before(V, t, "air", 1): head(im, d, kl(V, t, "air"), "DIE LUFT FLIMMERT")
    else: head(im, d, kl(V, t, "air", 1), "WARM + KALT", "Luftschichten lenken das Licht ab")

def point(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    bright_point(d, 300, 800, 5, kin, twinkle=1.0, t=t)
    if not before(V, t, "point", 1):
        k2 = kl(V, t, "point", 1); paste_c(im, jup(70, t * 0.05), 760, 800, k2)
    head(im, d, kl(V, t, "point"), "PUNKT VS. SCHEIBE")

def calm(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, jup(150, t * 0.05), 540, 800, kin)
    rng = random.Random(int(t * 20))
    for _ in range(40):
        a = rng.uniform(0, 6.28); r = rng.uniform(0, 140)
        d.ellipse([540 + r * math.cos(a) - 5, 800 + r * math.sin(a) - 5, 540 + r * math.cos(a) + 5, 800 + r * math.sin(a) + 5], fill=A(WHITE, kin * 0.5 * (1 - kl(V, t, "calm", 1, 1.0))))
    if before(V, t, "calm", 1): head(im, d, kl(V, t, "calm"), "FLACKERN GLEICHT SICH AUS")
    else: head(im, d, kl(V, t, "calm", 1), "PLANETEN: RUHIG")

def sirius(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cols = [(255, 120, 120), (120, 200, 255), (255, 255, 255), (140, 255, 160)]
    c = cols[int(t * 9) % 4]
    bright_point(d, 540, 900, 14, kin, c, twinkle=1.0, t=t)
    mountains(d, kin, 1080)
    if before(V, t, "sirius", 1): head(im, d, kl(V, t, "sirius"), "TIEF = BUNT", "am Horizont funkeln Sterne am stärksten")
    else: head(im, d, kw(V, t, "sirius", 1, "Sirius"), "SIRIUS", "hellster Stern am Nachthimmel")

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    pair(d, t, kin, reveal=kw(V, t, "end", 0, "Stern"))
    end_cta(V, im, d, t, "FUNKELT ER? STERN!", "Teste es heute Abend!", "Was hast du entdeckt? Kommentiere!", head_word="Funkelt")

DRAW = dict(hook=hook, air=air, point=point, calm=calm, sirius=sirius, end=end)
def sfx(V, fx): story_sfx(V, fx); fx.chime(0.4, (2093, 2637, 3136), 0.06, 0.05)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "funkeln")
