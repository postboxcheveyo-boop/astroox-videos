"""Weitere Himmelskoerper (Monde, Zwergplaneten, Exoplaneten, Sterne): Texturen selbst berechnet, an echten Aufnahmen bzw. Messungen orientiert.
Exoplaneten sind immer Kuenstlerbilder: im Video nie als echtes Foto ausgeben."""
import math, numpy as np, cv2
A = lambda c, a, **k: dict(atm=c, a=a, **k)
NEU = {
 # Monde und Zwergplaneten
 "io": A((1, .8, .3), .12, e=.5), "europa": A((.6, .8, 1), .12, e=.42), "ganymede": A((.6, .7, 1), .05, e=.46), "callisto": A((0, 0, 0), 0, e=.5), "titan": A((1.0, .62, .2), .9, e=.5), "enceladus": A((.6, .85, 1), .3, e=.36),
 "triton": A((.8, .8, 1), .15, e=.42), "mimas": A((0, 0, 0), 0, e=.42), "charon": A((0, 0, 0), 0, e=.45), "ceres": A((0, 0, 0), 0, e=.55), "eris": A((.7, .8, 1), .1, e=.38), "haumea": A((0, 0, 0), 0, e=.4, flat=.62), "makemake": A((1, .6, .4), .08, e=.45),
 # Erde und Nachbarn in anderen Zeiten
 "erde_urzeit": A((1.2, .45, .15), .8, e=.6), "erde_schneeball": A((.4, .7, 1.2), .9, e=.36), "erde_verbrannt": A((1.1, .5, .2), .5, e=.55), "mars_nass": A((.35, .6, 1.1), .8, e=.5), "mars_gruen": A((.35, .65, 1.1), .8, e=.5), "mond_rot": A((1, .2, .05), .15, e=.42),
 # Exoplaneten
 "exo_lava": A((1.3, .4, .1), .9, e=.62), "exo_ozean": A((.25, .6, 1.3), 1.1, e=.5), "exo_eis": A((.6, .9, 1.2), .6, e=.4), "exo_schwarz": A((1.1, .12, .05), .55, e=.5), "exo_glasregen": A((.2, .45, 1.3), 1.0, e=.52), "exo_heiss": A((1.3, .7, .4), 1.2, e=.5), "exo_rosa": A((1.2, .4, .8), .8, e=.5), "exo_wueste": A((1, .7, .4), .5, e=.48),
 "exo_wald": A((.4, .9, .8), .9, e=.5), "exo_diamant": A((.8, .9, 1.2), .4, e=.45), "exo_gestreift": A((.6, .8, 1.2), .6, e=.48), "exo_auge": A((.5, .8, 1.2), .6, e=.45), "exo_lila": A((.8, .4, 1.3), .8, e=.52), "exo_ringe": A((1, .7, .5), .4, e=.46, rings=True),
 # Neptun in echter Farbe (blass blaugruen, Irwin u. a. 2024), gleiche Baender wie "neptune"
 "neptune_blass": A((.55, .85, .95), .55, e=.50),
 # Sterne (leuchten selbst)
 "stern_rot": A((1.7, .5, .2), 1.4, emit=1.1), "stern_blau": A((.5, .8, 1.9), 1.7, emit=1.25), "stern_weiss": A((1.2, 1.3, 1.6), 1.5, emit=1.2), "stern_orange": A((1.6, .8, .3), 1.4, emit=1.15), "stern_neutron": A((.7, .9, 1.9), 1.8, emit=1.3), "stern_braun": A((1.2, .3, .3), .8, emit=.8), "stern_riese": A((1.8, .45, .12), 1.7, emit=1.05)}

def make(n, K):
    """K = Modul planets (fbm, ramp, bands, craters, _P, _la, _lo, TW, TH). Rueckgabe: Bild, Hoehenfeld oder None"""
    f, R, bands, cr = K.fbm, K.ramp, K.bands, K.craters; la, lo = K._la, K._lo; P = K._P; H = None; sd = 200 + 7 * (sorted(set(NEU) - {"neptune_blass"}) + ["neptune_blass"]).index(n); one = np.ones_like(lo); cl = np.clip; ab = np.abs
    def pt(lon, lat): a, b = math.radians(lon), math.radians(lat); return np.array([math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b)], np.float32)
    def dist(lon, lat): return np.arccos(cl(P @ pt(lon, lat), -1, 1))
    def risse(s, nr, br=.006, tiefe=4):     # Linien (Grosskreise, leicht gewellt)
        rng = np.random.default_rng(s); m = np.zeros((K.TH, K.TW), np.float32); w = f(s + 1, 4, 3.0)
        for _ in range(nr): k = rng.normal(size=3).astype(np.float32); k /= np.linalg.norm(k); m = np.maximum(m, np.exp(-((P @ k + .10 * (w - .5) + rng.uniform(-.4, .4)) / (br * rng.uniform(.6, 2))) ** 2) * rng.uniform(.4, 1))
        return m
    def mix(a, b, m): return a * (1 - m[..., None]) + np.array(b, np.float32) * m[..., None] if not isinstance(b, np.ndarray) else a * (1 - m[..., None]) + b * m[..., None]
    if n == "neptune_blass":
        b, q = bands(73, 10, .06); im = R(.5 * b + .5 * q, [(0, (92, 160, 186)), (.6, (120, 188, 206)), (1, (168, 218, 226))]); c = np.array([math.cos(math.radians(-20)), 0, math.sin(math.radians(-20))], np.float32); e = cl(1 - np.arccos(cl(P @ c, -1, 1)) / .06, 0, 1) ** .8; return mix(im, (70, 126, 156), .5 * e), None
    if n == "io":
        a = f(sd, 7, 2.2, warp=.6); im = R(a, [(0, (150, 96, 40)), (.35, (222, 176, 66)), (.6, (246, 220, 120)), (1, (252, 244, 206))]); rng = np.random.default_rng(sd)
        for _ in range(46): d = dist(rng.uniform(-180, 180), math.degrees(math.asin(rng.uniform(-.9, .9)))); r = rng.uniform(.012, .05); im = mix(im, (206, 84, 34), .55 * np.exp(-((d - r * 1.7) / (r * .5)) ** 2)); im = mix(im, (40, 24, 20), np.exp(-(d / r) ** 4) * .9)
        d = dist(25, -12); im = mix(im, (214, 70, 30), .8 * np.exp(-((d - .22) / .045) ** 2)); return im, None
    if n in ("europa", "enceladus"):
        a = f(sd, 7, 2.6); im = R(a, [(0, (176, 160, 146) if n == "europa" else (214, 228, 240)), (.5, (226, 218, 206) if n == "europa" else (240, 247, 252)), (1, (252, 250, 246))]); m = risse(sd, 46 if n == "europa" else 14, .005)
        im = mix(im, (150, 84, 58) if n == "europa" else (120, 176, 216), .72 * m)
        if n == "enceladus": s = sum(np.exp(-((lo * np.cos(la) * .9 + o) / .018) ** 2) for o in (-.2, -.07, .07, .2)) * cl((-la - .95) * 5, 0, 1); im = mix(im, (70, 160, 220), cl(s, 0, 1) * .9)
        im, h = cr(im, sd + 3, 40, rmax=.025, depth=.2); return im, h * .5 - m * .5
    if n in ("ganymede", "callisto", "ceres", "charon", "mimas", "triton", "eris", "haumea", "makemake"):
        pal = dict(ganymede=((78, 68, 62), (136, 122, 110), (206, 196, 184)), callisto=((44, 38, 36), (88, 76, 68), (150, 136, 122)), ceres=((62, 62, 66), (104, 102, 102), (150, 148, 146)), charon=((96, 92, 92), (146, 140, 138), (186, 180, 176)), mimas=((130, 130, 134), (172, 172, 174), (212, 212, 214)),
                   triton=((186, 156, 146), (222, 200, 192), (244, 236, 232)), eris=((200, 200, 204), (232, 232, 234), (250, 250, 252)), haumea=((176, 178, 186), (214, 216, 222), (240, 242, 246)), makemake=((140, 74, 52), (190, 120, 92), (226, 176, 150)))[n]
        a = f(sd, 7, 2.2, warp=.5); im = R(a, [(0, pal[0]), (.5, pal[1]), (1, pal[2])]); cnt = dict(callisto=900, ceres=480, mimas=620, ganymede=300, charon=260, triton=40, eris=60, haumea=50, makemake=70)[n]
        if n == "ganymede": im = im * (1 - .35 * cl((f(sd + 5, 4, 1.8) - .5) * 5, 0, 1)[..., None]); im = mix(im, (214, 206, 196), .35 * risse(sd + 6, 26, .02))
        if n == "charon": im = mix(im, (150, 66, 44), .75 * cl((la - .95 + .15 * a) * 4, 0, 1) * one)
        im, h = cr(im, sd + 3, cnt, rmax=.07 if n != "callisto" else .05)
        if n == "mimas": d = dist(18, 8) / .27; h = h + np.where(d < 1, -(1 - d * d) * 1.6, 0) + np.exp(-((d - 1) / .12) ** 2) * 1.1 + np.exp(-(d / .16) ** 2) * 1.2; im = im * (1 - .12 * np.exp(-(d / .9) ** 4))[..., None]
        if n == "ceres":
            for lo_, la_, r in ((12, 18, .03), (17, 16, .014), (8, 21, .010)): im = mix(im, (250, 250, 255), np.exp(-(dist(lo_, la_) / r) ** 2) * .95)
        if n == "triton": im = mix(im, (150, 128, 120), .4 * cl((f(sd + 8, 5, 6.0) - .55) * 5, 0, 1) * cl((-la + .1) * 3, 0, 1)); im = mix(im, (190, 210, 216), .5 * cl((la - .25) * 3, 0, 1) * one)
        return im, h
    if n == "titan": b, a = bands(sd, 8, .05); return R(.35 * b + .65 * a, [(0, (196, 124, 40)), (.5, (226, 160, 66)), (1, (244, 196, 110))]), None
    if n in ("erde_urzeit", "exo_lava", "erde_verbrannt"):
        a = f(sd, 8, 2.4, warp=.8); g = f(sd + 2, 6, 5.0, warp=1.0); im = R(a, [(0, (34, 22, 22)), (.5, (72, 48, 44)), (1, (118, 82, 70))]) if n != "erde_verbrannt" else R(a, [(0, (96, 60, 40)), (.5, (158, 108, 72)), (1, (206, 166, 122))]); k = np.exp(-((g - .5) / .035) ** 2) * (1 if n == "exo_lava" else .8 if n == "erde_urzeit" else .35); see = cl((.33 - a) * 9, 0, 1) if n != "erde_verbrannt" else 0 * a; q = cl(k + see, 0, 1)
        im = mix(im, (255, 96, 18), q); im = mix(im, (255, 214, 96), cl(q - .55, 0, 1) * 1.6); im, h = cr(im, sd + 4, 120, rmax=.05) if n != "exo_lava" else (im, None); return im, (a - .5) * 2 - q
    if n in ("erde_schneeball", "exo_eis"): a = f(sd, 8, 2.2, warp=.5); im = R(a, [(0, (150, 196, 226)), (.4, (214, 232, 244)), (1, (252, 254, 255))]); m = risse(sd, 34, .005); return mix(im, (84, 150, 206), .7 * m), (a - .5) * 1.4 - m * .6
    if n in ("mars_nass", "mars_gruen", "exo_ozean", "exo_wald", "exo_lila"):
        a = f(sd, 8, 1.7, warp=.7); lvl = dict(mars_nass=.50, mars_gruen=.46, exo_ozean=.78, exo_wald=.52, exo_lila=.55)[n]; m = cl((a - lvl) * 26, 0, 1); b = f(sd + 2, 6, 5.0)
        sea = R(a / lvl, [(0, (8, 32, 84)), (.8, (16, 72, 140)), (1, (54, 150, 190))]) if n != "exo_lila" else R(a / lvl, [(0, (40, 14, 74)), (.8, (84, 30, 130)), (1, (170, 90, 200))]); L = dict(mars_nass=((168, 84, 48), (214, 138, 92)), mars_gruen=((64, 122, 54), (196, 128, 80)), exo_ozean=((120, 170, 96), (226, 214, 160)), exo_wald=((34, 112, 62), (120, 150, 74)), exo_lila=((196, 74, 128), (250, 170, 150)))[n]
        im = sea * (1 - m[..., None]) + R(b, [(.2, L[0]), (.8, L[1])]) * m[..., None]; w = cl((f(sd + 5, 7, 3.4, warp=1.4) - .56) * 5, 0, 1); im = mix(im, (250, 252, 255), .85 * w); im = mix(im, (250, 252, 255), cl((ab(np.sin(la)) - .90 + .05 * b) * 20, 0, 1) * one); return im, (a - .5) * 2 * m + .3 * w
    if n == "mond_rot": im = K.make("moon"); g = im.mean(-1, keepdims=True); return g * np.array([1.05, .42, .24]) + 10, cr.h
    if n in ("exo_heiss", "exo_rosa", "exo_gestreift", "exo_glasregen", "exo_schwarz", "exo_ringe"):
        pal = dict(exo_heiss=[(0, (190, 60, 24)), (.5, (250, 150, 60)), (1, (255, 232, 180))], exo_rosa=[(0, (176, 56, 110)), (.5, (236, 124, 160)), (1, (255, 208, 214))], exo_gestreift=[(0, (40, 90, 120)), (.4, (110, 180, 190)), (.7, (236, 226, 200)), (1, (220, 140, 90))], exo_glasregen=[(0, (12, 40, 130)), (.5, (28, 92, 206)), (1, (150, 200, 250))], exo_schwarz=[(0, (6, 5, 8)), (.6, (18, 13, 18)), (1, (46, 20, 20))], exo_ringe=[(0, (150, 96, 70)), (.5, (216, 160, 116)), (1, (246, 220, 186))])[n]
        b, a = bands(sd, 18 if n != "exo_glasregen" else 12, .10); im = R(.7 * b + .3 * a, pal)
        if n == "exo_glasregen": im = mix(im, (232, 244, 255), .5 * np.exp(-((f(sd + 3, 6, 8.0, warp=1.5) - .5) / .03) ** 2))
        return im, None
    if n == "exo_wueste": a = f(sd, 8, 3.0, warp=.7); im = R(a, [(0, (170, 104, 50)), (.5, (222, 160, 90)), (1, (250, 214, 150))]); im, h = cr(im, sd, 70, rmax=.05); return im, h * .6 + .6 * np.sin(a * 60) * .25
    if n == "exo_diamant": a = f(sd, 7, 3.0); d = f(sd + 1, 5, 9.0); im = R(a, [(0, (40, 44, 58)), (.6, (90, 96, 116)), (1, (150, 158, 180))]); return mix(im, (240, 250, 255), cl((d - .72) * 12, 0, 1)), (d - .5) * 2
    if n == "exo_auge": d = dist(0, 0) + .10 * (f(sd, 6, 4.0) - .5); a = f(sd + 2, 7, 3.0); im = R(a, [(0, (190, 214, 232)), (1, (252, 254, 255))]); im = mix(im, (20, 90, 160), cl((.75 - d) * 8, 0, 1)); return mix(im, (190, 140, 90), cl((.36 - d) * 9, 0, 1)), None
    pal = dict(stern_rot=[(0, (120, 16, 4)), (.5, (226, 62, 18)), (1, (255, 150, 70))], stern_blau=[(0, (40, 110, 236)), (.5, (120, 184, 255)), (1, (240, 250, 255))], stern_weiss=[(0, (190, 206, 236)), (.5, (236, 242, 255)), (1, (255, 255, 255))], stern_orange=[(0, (196, 80, 10)), (.5, (250, 146, 40)), (1, (255, 216, 130))], stern_neutron=[(0, (120, 160, 250)), (.5, (200, 222, 255)), (1, (255, 255, 255))], stern_braun=[(0, (60, 14, 20)), (.5, (130, 40, 34)), (1, (196, 90, 60))], stern_riese=[(0, (150, 24, 4)), (.5, (236, 86, 20)), (1, (255, 190, 90))])[n]
    if n == "stern_braun": b, a = bands(sd, 16, .12); return R(.6 * b + .4 * a, pal), None
    a = f(sd, 8, 5.0 if n != "stern_riese" else 2.6, warp=.4); g = f(sd + 1, 4, 40.0 if n != "stern_riese" else 14.0); im = R(.6 * a + .4 * g, pal)
    if n in ("stern_rot", "stern_orange"): im = im * (1 - .7 * cl((f(sd + 4, 5, 4.0) - .72) * 9, 0, 1))[..., None]
    return im, None
