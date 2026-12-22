"""Pluto: 7 Fakten 2.0 im 3D-Look (Beispiel fuer die Umstellung, 22.12.2026)."""
import math, cv2, numpy as np
from engine import over, planet_sprite, text3d, object3d, back, ss, W, H, FPS

MOOD = "mysterious"
HIGHLIGHT = ["pluto", "herz", "eis", "mädchen", "zwergplanet", "planet", "kleiner", "mond", "jahr", "erdjahre", "abstimmung",
             "sonde", "asche", "entdeckers", "tombaugh", "welt", "runde", "breit", "verliebt", "planeten", "lieb", "schnell"]

T = {}; PROBE = []
def setup(E):
    T.update(text3d([
        dict(id="pluto", text="PLUTO", color="fff4e6", side="c2531a", size=1.4),
        dict(id="fakten", text="7 FAKTEN", color="ffb36b", side="8a2f0c", size=.6),
        dict(id="km", text="1600 km", color="ffffff", side="ff7a26", size=.8),
        dict(id="y1930", text="1930", color="ffd27a", side="c2531a", size=1.1),
        dict(id="venetia", text="Venetia, 11", color="ffffff", side="35b4ff", size=.6),
        dict(id="y2006", text="2006", color="ffffff", side="ff7a26", size=1.1),
        dict(id="planet", text="PLANET", color="d9dce8", side="5a607a", size=.7),
        dict(id="zwerg", text="ZWERGPLANET", color="ffb36b", side="8a2f0c", size=.7),
        dict(id="mond", text="Mond", color="ffffff", side="5a607a", size=.45),
        dict(id="plutos", text="Pluto", color="ffd27a", side="c2531a", size=.45),
        dict(id="j248", text="248 Jahre", color="ffd27a", side="c2531a", size=.8),
        dict(id="j95", text="9,5 Jahre", color="ffffff", side="35b4ff", size=.8),
        dict(id="kmh", text="50000 km/h", color="ffb36b", side="8a2f0c", size=.65),
        dict(id="clyde", text="Clyde Tombaugh", color="fff4e6", side="c2531a", size=.6),
    ]))
    PROBE.extend(object3d("probe"))

def pop(img, key, x, y, s, t, ta, fade_out=None):
    k = (t - ta) / .35
    if k <= 0: return
    a = 1.0 if fade_out is None else 1 - ss(fade_out, fade_out + .3, t)
    sc = s * back(k) * (1 + .015 * math.sin(t * 2.2)); over(img, T[key], x, y + 6 * math.sin(t * 1.7), sc, a)

def at(E, key, line, word): return E.V.wt(key, line, word)

def hook_over(img, c):
    t, E = c["t"], c["E"]
    pop(img, "pluto", 540, 640, .62, t, .35); pop(img, "fakten", 540, 850, .48, t, 1.3)
def heart_over(img, c):
    t, E = c["t"], c["E"]
    pop(img, "km", 540, 1240, .5, t, at(E, "heart", 1, "1'600"))
def name_over(img, c):
    t, E = c["t"], c["E"]
    over(img, planet_sprite("pluto", 300, view=(0, 8)), 860, 640 + 8 * math.sin(t), 1.0)
    pop(img, "y1930", 420, 700, .55, t, E.V.lt("name", 0) + .2)
    pop(img, "venetia", 420, 900, .55, t, at(E, "name", 0, "Mädchen"))
def dwarf_over(img, c):
    t, E = c["t"], c["E"]
    pop(img, "y2006", 540, 640, .55, t, at(E, "dwarf", 0, "2006"))
    tp = at(E, "dwarf", 0, "Planet"); pop(img, "planet", 540, 860, .55, t, tp)
    kx = ss(tp + .45, tp + .75, t)
    if kx > 0:
        x0, x1 = 330, 330 + 420 * kx
        cv2.line(img, (int(x0), 905), (int(x1), int(905 - 90 * kx)), (40, 40, 230), 22, cv2.LINE_AA)
    pop(img, "zwerg", 540, 1050, .44, t, at(E, "dwarf", 0, "Zwergplanet"))
def small_under(img, c):
    t, E = c["t"], c["E"]; k = ss(0, .5, c["lt"]); kp = ss(0, .4, t - at(E, "small", 0, "kleiner") + .2)
    if k > 0: over(img, planet_sprite("moon", 440, view=(10, 5)), 300, 860, back(k)); pop(img, "mond", 300, 1150, .5, t, E.V.S("small")["start"] + .2)
    if kp > 0: over(img, planet_sprite("pluto", 301, view=(0, 8)), 760, 880, back(kp)); pop(img, "plutos", 760, 1150, .5, t, at(E, "small", 0, "kleiner"))
def year_under(img, c):
    t, E = c["t"], c["E"]; k = ss(0, .5, c["lt"])
    cx, cy, rx, ry = 520, 940, 420, 170
    lay = np.zeros_like(img); cv2.ellipse(lay, (cx, cy), (rx, ry), -8, 0, 360, (255, 200, 140), 4, cv2.LINE_AA)
    img[:] = cv2.add(img, (lay * .6 * k).astype(np.uint8)); img[:] = cv2.add(img, (cv2.GaussianBlur(lay, (0, 0), 6) * .8 * k).astype(np.uint8))
    over(img, planet_sprite("sun", 190), cx - 140, cy, back(k))
    g = ss(at(E, "year", 0, "Jahr"), at(E, "year", 0, "Jahr") + 4.0, t)
    a = math.radians(200 + 135 * g); px = cx + rx * math.cos(a); py = cy + ry * math.sin(a)
    M = cv2.getRotationMatrix2D((0, 0), 8, 1); px, py = cx + (px - cx) * M[0, 0] + (py - cy) * M[0, 1], cy + (px - cx) * M[1, 0] + (py - cy) * M[1, 1]
    over(img, planet_sprite("pluto", 90, view=(0, 8)), px, py, k)
def year_over(img, c):
    t, E = c["t"], c["E"]; pop(img, "j248", 540, 640, .55, t, at(E, "year", 0, "Jahr"))
def probe_under(img, c):
    t, E = c["t"], c["E"]; g = ss(at(E, "probe", 0, "flog") - .3, c["sc"]["end"], t)
    i = int(t * FPS * .5) % len(PROBE); x = 160 + 380 * g; y = 1250 - 400 * g
    over(img, PROBE[i], x, y, .55 + .55 * g, 1.0, -12)
def probe_over(img, c):
    t, E = c["t"], c["E"]; pop(img, "j95", 540, 640, .55, t, at(E, "probe", 0, "flog")); pop(img, "kmh", 540, 820, .55, t, at(E, "probe", 1, "50'000"))
def ashes_under(img, c):
    t, E = c["t"], c["E"]; i = int(t * FPS * .5) % len(PROBE)
    over(img, PROBE[i], 420, 980, 1.15 + .05 * c["k"], 1.0, -8 + 3 * math.sin(t * .6))
def ashes_over(img, c):
    t, E = c["t"], c["E"]; pop(img, "clyde", 540, 650, .6, t, at(E, "ashes", 0, "Entdeckers"))

SCENES = {
    "hook":  dict(bg=dict(type="planet", planet="pluto", cam0=dict(dist=4.2, lon=-75, lat=6, tz=-.35), cam1=dict(dist=3.7, lon=-50, lat=8, tz=-.35), sun=(-110, 10)),
                  oxi=(790, 1860, .84), oxi_clips=["shock"], over=[hook_over]),
    "heart": dict(bg=dict(type="planet", planet="pluto", cam0=dict(dist=3.6, lon=-25, lat=10, tz=-.3), cam1=dict(dist=3.1, lon=2, lat=12, tz=-.3), sun=(-45, 15)),
                  oxi=(830, 1870, .8), oxi_clips=["point_l"], face="joy", over=[heart_over]),
    "name":  dict(bg=dict(type="sky", lon0=40, lon1=46), oxi=(800, 1870, .84), oxi_clips=["think"], face="happy", over=[name_over]),
    "dwarf": dict(bg=dict(type="planet", planet="pluto", cam0=dict(dist=4.2, lon=40, lat=-6, tx=0, tz=-.9), cam1=dict(dist=3.8, lon=52, lat=-4, tz=-.9), sun=(-20, 8)),
                  oxi=(830, 1880, .8), oxi_clips=["idle", "sad"], face="happy", oxi_face="sad", over=[dwarf_over]),
    "small": dict(bg=dict(type="sky", lon0=120, lon1=124), oxi=(880, 1900, .66), oxi_clips=["shock"], under=[small_under]),
    "year":  dict(bg=dict(type="sky", lon0=200, lon1=205), oxi=(860, 1890, .74), oxi_clips=["think"], under=[year_under], over=[year_over]),
    "probe": dict(bg=dict(type="planet", planet="pluto", cam0=dict(dist=9.0, lon=-8, lat=6, tx=0, tz=1.6), cam1=dict(dist=6.0, lon=0, lat=8, tz=1.0), sun=(-50, 12)),
                  oxi=(850, 1890, .74), oxi_clips=["point_l"], under=[probe_under], over=[probe_over]),
    "ashes": dict(bg=dict(type="planet", planet="pluto", cam0=dict(dist=3.2, lon=10, lat=4, tz=1.1), cam1=dict(dist=3.0, lon=16, lat=6, tz=1.1), sun=(-40, 10)),
                  oxi=(860, 1890, .74), oxi_clips=["idle", "wave"], face="happy", under=[ashes_under], over=[ashes_over]),
}

def sfx(E):
    V = E.V
    return [(V.wt("heart", 0, "Herz"), "sparkle", .25), (V.wt("dwarf", 0, "2006"), "impact", .35), (V.wt("dwarf", 0, "Planet") + .45, "wrong", .25),
            (V.wt("small", 0, "kleiner"), "pop", .3), (V.wt("year", 0, "Jahr"), "riser", .18), (V.wt("probe", 0, "flog"), "rocket", .18),
            (V.wt("ashes", 0, "Entdeckers"), "sting", .25)]
