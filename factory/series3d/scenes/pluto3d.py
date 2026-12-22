"""Pluto: 7 Fakten im 3D-Look v2 (22.12.2026) - Vorlage fuer alle neuen 3D-Shorts.
Gleicher Aufbau wie «7 Fakten 2.0» (Zaehler, Farbwelten, Satz-Kasten), aber alles in 3D und mit 2-4 Bildideen pro Fakt."""
import math
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop

E_ = .249     # Exzentrizitaet der Pluto-Bahn
def nu(M):
    """mittlere Anomalie (Umlaeufe seit Perihel) -> wahre Anomalie (rad): Pluto laeuft sonnennah schneller"""
    M = 2 * math.pi * M; E = M
    for _ in range(8): E -= (E - E_ * math.sin(E) - M) / (1 - E_ * math.cos(E))
    return 2 * math.atan2(math.sqrt(1 + E_) * math.sin(E / 2), math.sqrt(1 - E_) * math.cos(E / 2))
SX, SY, AU, TI = 650, 845, 390, .46
def orb(M, k=1.): n = nu(M); r = AU * (1 - E_ ** 2) / (1 + E_ * math.cos(n)) * k; return SX + r * math.cos(n), SY - r * math.sin(n) * TI
M30, M26 = -.2409, .1470     # 1930.13 und 2026.97, Perihel 1989.68, Umlauf 247.9 Jahre

def direct(V):
    w = V.wt; s0 = {c["key"]: c["start"] for c in V.scenes}; s1 = {c["key"]: c["end"] for c in V.scenes}; T = V.dur
    herz, eis, km, brt = w("heart", 0, "Herz"), w("heart", 0, "Eis"), w("heart", 1, "1'600"), w("heart", 1, "breit"); hz2, verl = w("heart", 2, "Herz"), w("heart", 2, "verliebt")
    mae, nam, gro, vor, ast, gew, abst = w("name", 0, "Mädchen"), w("name", 0, "Pluto"), w("name", 1, "Grossvater"), w("name", 1, "Vorschlag"), w("name", 1, "Astronomen"), w("name", 1, "Pluto"), w("name", 1, "Abstimmung"); elf, tau, plz = V.lt("name", 2), w("name", 2, "taufe"), w("name", 2, "Planeten")
    d06, dpl, dzw, arm, lieb = w("dwarf", 0, "2006"), w("dwarf", 0, "Planet"), w("dwarf", 0, "Zwergplanet"), V.lt("dwarf", 1), w("dwarf", 1, "trotzdem"); kle, mon = w("small", 0, "kleiner"), w("small", 0, "Mond")
    j248, erd, y30, ein_, son = w("year", 0, "248"), w("year", 0, "Erdjahre"), w("year", 1, "1930"), w("year", 1, "einzige"), w("year", 1, "Sonne"); nh, flog, neu, zup, uber, k50, sch = w("probe", 0, "New"), w("probe", 0, "flog"), w("probe", 0, "neuneinhalb"), w("probe", 0, "Pluto"), w("probe", 1, "über"), w("probe", 1, "50'000"), w("probe", 1, "schnell")
    asc, ent, cly, so, wel, edt = w("ashes", 0, "Asche"), w("ashes", 0, "Entdeckers"), w("ashes", 0, "Clyde"), w("ashes", 1, "So"), w("ashes", 1, "Welt"), w("ashes", 1, "entdeckt")
    sn = math.sin

    # ------------------------------------------------ Hook + Fakt 1: Pluto bleibt im Bild und dreht sich zum Herz
    def pluto_main(P, t):
        x, y, R, lon = track([(0, (560, 860, 215, -150)), (0, (560, 850, 300, 14), 1.25, "out"), (s0["heart"] - .15, (500, 760, 270, 14), .6), (s0["heart"] + .1, (500, 740, 310, 374), herz - s0["heart"] + .1), (km - .45, (500, 700, 352, 360), .7), (hz2 - .1, (440, 720, 300, 354), .5, "back")], t)
        y += 8 * sn(t * 1.3); lon += 5 * sn(t * .8); P.planet("pluto", x, y, R, lon=lon, lat=9, sun=(-38, 24), glow=(255, 170, 150)); return x, y, R
    def hook(P, t, oxi):
        a = t * 1.5 + 2.6; cx, cy = 560 + 440 * math.cos(a), 850 - 100 * sn(a) + 60 * math.cos(a); front = sn(a) < 0     # Mond Charon kreist
        P.word("PLUTO", 540, 440, 310, -.22, V.scenes[0]["end"] - .30, "cream", .05, shine=1.15)
        if not front: P.planet("moon", cx, cy, 46, lon=t * 20)
        x, y, R = pluto_main(P, t)
        if front: P.planet("moon", cx, cy, 54, lon=t * 20)
        P.p("pill_7", 540, 628, .94, w("hook", 0, "Fakten") - .05, V.scenes[0]["end"] - .28, rot=-2.5 + 1.2 * sn(t * 2)); oxi()
        P.burst(560, 850, .30, 34, "spark", 620, .9, 3); st = w("hook", 0, "berühmtesten")
        for i, (dx, dy) in enumerate(((180, 760), (930, 700), (260, 1090), (880, 1040), (560, 560))):     # Blitzlicht der Fotografen
            q = st + i * .13; P.halo(dx, dy, 210, (255, 255, 255), 1.1 * math.exp(-((t - q) / .05) ** 2)); P.burst(dx, dy, q, 7, "star", 150, .7, i + 5, g=80, size=.8)
    def heart(P, t, oxi):
        x, y, R = pluto_main(P, t); b = 1 + .10 * max(0, sn((t - herz) * 7.4)) ** 6; hy = track([(0, 700.), (herz, 420., .5, "back"), (km - .4, 330., .5)], t)
        if t > verl - 1.2: P.eyes(x - 4, y + 6, R, "love" if t > hz2 + .5 else "happy", t, a=ss(verl - 1.2, verl - 1.0, t))
        if t < hz2 + .2:
            P.halo(500, hy, 260 * b, (255, 80, 130), .55 * ss(herz, herz + .3, t)); P.p("heart", 500, hy, .50 * b * (1 + .0 * t), herz - .04, hz2 - .05)
        P.burst(500, 620, herz, 22, "heart", 480, 1.1, 4, g=-60); P.burst(500, 760, eis - .05, 40, "ice", 560, 1.7, 6, g=260); P.label("Tombaugh Regio", 500, y + R + 62, 50, (255, 226, 205), herz + .25, km - .55)
        if t > km - .5:
            hw = R * .668; P.dim(x - hw, x + hw, y + R * .20, km - .42, hz2 - .15, 1.); n = int(1600 * eout((t - km + .30) / 1.15, 2.4)); P.count(f"≈ {n // 1000}'{n % 1000:03d} km" if n >= 1000 else f"≈ {n} km", 500, 1125, 128, km - .34, hz2 - .2, "gold")
        for i in range(9):     # Herzchen steigen auf
            u = t - verl + 1.0 - i * .17
            if 0 < u < 2.0: q = prop("heart_spin"); P.p("heart_spin", 440 + 330 * sn(i * 2.4) + 30 * sn(u * 4 + i), 980 - 470 * u, .42 + .16 * (i % 3), a=ss(0, .15, u) * (1 - ss(1.4, 2.0, u)), sh=0, phase=i * .31)
        oxi()

    # ------------------------------------------------ Fakt 2: Kamerafahrt Venetia -> Grossvater -> Sternwarte -> Abstimmung
    VX, GX, OX_, BX = 390, 1190, 2000, 3300
    def name(P, t, oxi):
        if t < ast + .6:
            P.halo(VX, 860, 520, (255, 150, 110), .30); P.p("platform", VX, 1105, .46, s0["name"] + .02, float_=5, sh=.3); P.p("venetia", VX, 1098 + 5 * sn(t * 1.9), .80, s0["name"] + .18, anchor="foot", inn="drop", sh=.3)
            P.word("Venetia Burney", 540, 330, 118, mae - .15, gro - .25, "cream", .03, "pop"); P.word("11 Jahre", 540, 440, 84, mae + .20, gro - .25, "gold", .03, "pop"); P.p("bubble_pluto", 745, 650, .80, nam - .06, gro - .20, float_=8); P.burst(745, 610, nam, 12, "star", 420, .8, 8, size=.75)
        if gro - .7 < t < abst: P.p("platform_v", GX, 1105, .46, gro - .5, float_=5, phase=1, sh=.3); P.p("grandpa", GX, 1098 + 5 * sn(t * 1.9 + 3), .82, gro - .35, anchor="foot", inn="drop", sh=.3); P.label("Ihr Grossvater", GX, 420, 62, (255, 236, 214), gro, vor + .5)
        if vor - .4 < t < gew: P.halo(OX_, 800, 520, (150, 170, 255), .35); P.p("platform_v", OX_, 1105, .56, vor - .1, float_=4, phase=2, sh=.3); P.p("observatory", OX_, 1115 + 4 * sn(t * 1.9 + 6), 1.02, vor, anchor="foot", sh=.3); P.label("Sternwarte in Arizona", OX_, 430, 58, (214, 226, 255), ast, gew - .2)
        a0, a1 = vor + .05, ast + .72     # Brief fliegt im Bogen
        if a0 - .25 < t < a1 + .1:
            pt = lambda q: (lerp(GX + 175, OX_ - 40, q), 830 - 430 * 4 * q * (1 - q) * .72 - 230 * q); q = ss(a0, a1, t); P.trail([pt(max(0, q - .32 + .032 * i)) for i in range(11)], (110, 200, 255), 16); X, Y = pt(q); P.p("envelope", X, Y, .62 * (1 - .75 * ss(.86, 1, q)), a0 - .22, rot=-28 + 62 * q)
        P.burst(OX_ - 40, 600, a1 - .05, 26, "spark", 330, .8, 12)
        if t > ast + .4 and t < elf + .3:     # Abstimmung
            B = [(BX - 320, "minerva", "bar_grey", .10), (BX, "cronus", "bar_grey", .10), (BX + 320, "pluto", "bar_orange", 1.)]
            P.word("Abstimmung", BX, 335, 130, gew - .28, None, "cream", .03, "pop")
            for i, (x, nm, bar, h) in enumerate(B):
                g = back((t - gew - .05) / (.45 if h < 1 else .95), 1.4) * h; bar_draw(P, bar, x, 1035, 90 + 335 * g)
                if nm == "pluto": P.halo(x, 500, 300, (255, 190, 90), .5 * ss(gew + .5, gew + .9, t)); P.planet("pluto", x, 1035 - (90 + 335 * g) - 78 - 24 * abs(sn((t - gew) * 6)) * ss(gew + 1, gew + 1.2, t), 82, lon=6 * sn(t * 3), lat=9, sun=(-38, 24)); P.eyes(x, 1035 - (90 + 335 * g) - 78 - 24 * abs(sn((t - gew) * 6)) * ss(gew + 1, gew + 1.2, t), 82, "happy", t)
                P.p("pill_" + nm, x, 1095, .80 if nm != "pluto" else .90, gew - .22 + i * .06)
            P.burst(BX + 320, 560, abst - .05, 60, "confetti", 720, 1.6, 9, g=620); P.burst(BX - 260, 420, abst + .12, 40, "confetti", 560, 1.6, 10, g=620)
        if t > elf - .1:     # Oxi tauft seinen eigenen Planeten
            f = P.fixed; f.p("platform", 330, 1090, .40, elf - .06, tau - .22, float_=5, sh=.3); f.p("venetia", 330, 1084 + 5 * sn(t * 1.9), .74, elf, tau - .24, anchor="foot", inn="drop", sh=.3); k = back((t - tau + .10) / .5, 1.8) if t > tau - .10 else 0
            if k > 0: f.halo(330, 700, 420, (255, 170, 80), .5 * min(1, k)); f.planet("oxi", 330, 740 + 9 * sn(t * 1.7), 205 * k, lon=t * 26, lat=14, sun=(-38, 24), glow=(255, 190, 110)); f.p("sign_oxi", 345, 420 + 9 * sn(t * 1.7) + 128, .92, plz - .10, anchor="foot", inn="drop")
            f.burst(330, 700, tau - .05, 20, "star", 520, 1., 14, size=.8); f.burst(345, 420, plz + .15, 44, "confetti", 620, 1.5, 15, g=560)
        oxi()
    def bar_draw(P, nm, x, base, h):     # Balken waechst: oberes Stueck des 3D-Balkens bis zur Hoehe h
        import stage3d as S3; sp = prop(nm)["spr"][0]; X, Y, z = P.xy(x, base); sc = .86 * z; top = 42; n = int(min(sp.h - top - 42, h / .86)); src = sp.m[0][top - 6: top - 6 + max(8, n)]; S3.blit(P.img, S3.Spr(src.copy(), True), X, Y, sc, 0, 1., None, src.shape[0])

    # ------------------------------------------------ Fakt 3: Pluto fliegt aus der Planeten-Reihe
    ROW = [("mercury", 32, 70, 40), ("venus", 48, 160, -70), ("earth", 52, 262, 50), ("mars", 38, 352, -75), ("jupiter", 118, 505, 25), ("saturn", 70, 690, -95), ("uranus", 60, 800, 85), ("neptune", 58, 905, -75)]
    def dwarf(P, t, oxi):
        up = ss(dpl + .30, dpl + 1.0, t); ya = lerp(870, 700, up); q = 1 - .30 * up
        P.word("2006", 540, 400, 290, d06 - .16, dpl + .52, "cream", .06, shine=d06 + .7)
        for i, (n, R, x, dy) in enumerate(ROW):
            k = back((t - s0["dwarf"] - .05 - i * .055) / .45, 1.6)
            if k > 0 and up < .98: xx = 540 + (x - 540) * q; P.planet(n, xx, ya + dy * q + 7 * sn(t * 2 + i), R * k * q, lon=t * 22 + i * 40, lat=8, sun=(-35, 22), a=1 - ss(.55, .98, up))
        px, py, pr = track([(0, (1008, 900, 46)), (dpl + .42, (1008, 830, 52), .16), (dpl + .56, (540, 815, 225), .62, "back"), (arm - .15, (400, 815, 235), .5, "back"), (lieb - .10, (420, 800, 245), .5, "back")], t); k = back((t - s0["dwarf"] - .5) / .45, 1.6); mood = "wow" if t < dzw + .15 else "sad" if t < lieb else "love"
        if t > dpl - .15 and t < dpl + .75: P.p("pill_planet", 540, 640, .92, dpl - .08, dpl + .62, rot=-3); P.strike(540, 640, 590, -9, dpl + .20, dpl + .66)
        roll = 25 * sn(cl((t - dpl - .56) / .8) * 9) * math.exp(-max(0, t - dpl - .56) * 2.5) if t > dpl + .56 else 0
        P.halo(px, py, pr * 1.9, (120, 170, 255) if t < lieb else (255, 110, 150), .35); P.planet("pluto", px, py + 9 * sn(t * 1.6), pr * max(0, k), lon=-14 + roll, lat=4, sun=(-35, 22)); P.eyes(px, py + 9 * sn(t * 1.6), pr, mood, t, (0, .4 if mood == "sad" else 0), ss(dpl + .5, dpl + .8, t))
        P.p("pill_zwerg", 540, 395, .98, dzw - .07, lieb - .12, rot=2 * sn(t * 2), inn="drop"); P.burst(540, 800, dpl + 1.05, 30, "spark", 520, .8, 17)
        P.burst(420, 640, lieb, 26, "heart", 520, 1.2, 18, g=-80); P.word("Trotzdem lieb!", 540, 410, 128, lieb + .02, None, "cream", .025, "pop"); oxi()

    # ------------------------------------------------ Fakt 4: Groessenvergleich im echten Massstab
    def small(P, t, oxi):
        R = 250; r = R * 2377 / 3475; b = 1010; k = back((t - s0["small"] - .02) / .4, 1.5); x, rr = track([(0, (820, 250)), (kle - .06, (812, r), .34, "back")], t); k2 = back((t - s0["small"] - .16) / .4, 1.5)
        P.planet("moon", 318, b - R, R * k, lon=10 + t * 5, lat=5, sun=(-38, 24), glow=(190, 200, 235)); P.planet("pluto", x, b - rr, rr * k2, lon=-6 + 5 * sn(t), lat=8, sun=(-38, 24), glow=(255, 170, 130)); P.eyes(x, b - rr, rr, "wow" if t < kle + .5 else "happy", t, a=ss(kle - .3, kle - .1, t))
        P.word("Mond", 318, 905, 104, mon - .20, None, "cream", .03, "pop"); P.word("Pluto", 812, 560, 118, kle - .10, None, "gold", .03, "pop"); P.dim(318 - R, 318 + R, 1062, kle + .12, None, .8); P.dim(812 - r, 812 + r, 1062, kle + .22, None, .8)
        P.label("3475 km", 318, 1115, 54, (255, 240, 220), kle + .28); P.label("2377 km", 812, 1115, 54, (255, 214, 120), kle + .38); P.burst(812, 830, kle + .15, 18, "spark", 330, .7, 20); oxi()

    # ------------------------------------------------ Fakt 5: Umlaufbahn (echte Ellipse, echte Geschwindigkeit)
    def year(P, t, oxi):
        a = ss(s0["year"], s0["year"] + .4, t); lap = ss(j248 - .15, erd + .25, t); B = V.lt("year", 1); two = t > B - .1; g = ss(y30 + .35, ein_ + .35, t); ex = back((t - s0["year"]) / .55, 1.2)
        P.trail([orb(i / 90, ex) for i in range(91)], (120, 84, 60), 5, .55 * a); import numpy as np
        if not two and lap > .01: P.trail([orb(M30 + lap * i / 80, ex) for i in range(81)], (90, 200, 255), 12)
        if two and g > .01: P.trail([orb(M30 + (M26 - M30) * g * i / 60, ex) for i in range(61)], (70, 190, 255), 15)
        M = M30 + lap if not two else M30 + (M26 - M30) * g; px, py = orb(M, ex); ea = t * (2.2 + 17 * (ss(j248 - .3, j248, t) - ss(erd, erd + .5, t))) if False else None
        ang = 2.4 * t + 19 * (t - j248) * ss(j248 - .1, j248 + .1, t) if t < erd + .2 else 2.4 * t + 19 * (erd + .2 - j248); X, Y = SX + 118 * math.cos(ang), SY - 118 * TI * sn(ang); behind = sn(ang) > 0
        P.trail([(SX + 118 * math.cos(i / 40 * 2 * math.pi), SY - 118 * TI * sn(i / 40 * 2 * math.pi)) for i in range(41)], (150, 100, 60), 3, .6 * a); pb = py < SY
        def earth(): P.planet("earth", X, Y, 27 * ex, lon=t * 90, sun=(-35, 22))
        def plu(): P.halo(px, py, 120, (255, 190, 140), .4); P.planet("pluto", px, py, (40 if pb else 52) * ex, lon=0, sun=(-35, 22)); P.eyes(px, py, 46, "happy" if not two else "sleep" if False else "wow", t)
        if pb: plu()
        if behind: earth()
        P.halo(SX, SY, 330 + 14 * sn(t * 5), (255, 180, 70), .95); P.planet("sun", SX, SY, 74 * ex, lon=t * 12, lat=5)
        if not behind: earth()
        if not pb: plu()
        n = int(round(248 * lap)); P.count(f"{n}", 540, 385, 270, j248 - .18, B - .25, "gold"); P.word("Erdjahre", 540, 540, 112, erd - .10, B - .25, "cream", .03, "pop")
        fx, fy = orb(M30)
        if t > y30 - .1: P.p("flag1930", fx + 74, fy - 104, .80, y30 - .06, inn="drop")
        hx, hy = orb(M26)
        if t > ein_ + .2: P.p("flagheute", hx + 74, hy - 104, .80, ein_ + .25, inn="drop")
        P.word("1. Runde", 540, 325, 132, ein_ - .22, None, "cream", .03, "pop"); P.word("erst 2178 fertig", 540, 440, 96, son - .10, None, "gold", .025, "pop"); oxi()

    # ------------------------------------------------ Fakt 6: Flug von der Erde an Jupiter vorbei zu Pluto
    def probe(P, t, oxi):
        s = s0["probe"]; go = ss(flog - .15, flog + .9, t); er = lerp(330, 0, ein(go, 1)); P.planet("earth", lerp(180, -160, go), lerp(960, 1240, go), er * back((t - s) / .4, 1.), lon=t * 14 - 20, lat=16, sun=(-30, 24), glow=(120, 180, 255))
        u = (t - neu + .10) / 1.05      # Jupiter saust vorbei (Vorbeiflug Februar 2007)
        if 0 < u < 1: P.planet("jupiter", lerp(1500, -520, ss(0, 1, u)), 760 - 60 * u, 60 + 330 * sn(math.pi * u), lon=t * 40, lat=5, sun=(-30, 20)); P.label("Jupiter", lerp(1500, -520, ss(0, 1, u)), 1090, 56, (255, 226, 190), a := neu)
        R = track([(0, 3.), (zup - .55, 92., .8, "out"), (uber, 235., s1["probe"] - uber)], t); px, py = track([(0, (880, 560)), (uber, (815, 740), 3.)], t)
        if t > zup - .6: P.planet("pluto", px, py, R, lon=8, lat=9, sun=(-38, 24), glow=(255, 180, 150)); P.eyes(px, py, R, "happy", t, a=ss(zup, zup + .3, t))
        x, y, sc, r = track([(0, (230, 900, .20, -8)), (s + .35, (300, 800, .42, -14), .7, "back"), (flog - .1, (470, 800, .66, -12), .8, "back"), (zup - .3, (430, 850, .54, -14), .7), (uber - .05, (420, 830, .66, -18), .5, "back")], t); fl = ss(flog - .2, flog, t)
        if fl: d = math.radians(180 + r + 20); q = .8 + .2 * sn(t * 60); P.trail([(x + math.cos(d) * L * sc * 640, y - math.sin(d) * L * sc * 240 + 60 * sc) for L in (1.25 * q, 1.05 * q, .85, .65, .45, .3)], (255, 190, 90), 46 * sc, fl)
        P.halo(x, y, 420 * sc, (255, 190, 110), .32); P.p("probe", x, y, sc, s + .12, rot=r + 2 * sn(t * 1.6), float_=7)
        P.word("New Horizons", 540, 345, 128, nh - .15, neu - .28, "cream", .03); yv = 9.5 * ss(neu - .05, zup, t); P.count(f"{yv:.1f}".replace(".", ",") + " Jahre", 540, 370, 170, neu - .08, uber - .2, "gold"); v = int(50000 * eout((t - k50 + .25) / 1.2, 2.2)); P.count(f"{v // 1000}'{v % 1000:03d} km/h" if v >= 1000 else f"{v} km/h", 540, 370, 158, k50 - .28, None, "gold", maxw=960); P.label("mehr als", 540, 262, 54, (255, 232, 214), k50 - .10) if t > k50 - .1 else None
        if t > uber:     # Tempo-Streifen im Vordergrund
            import cv2, numpy as np; R_ = np.random.default_rng(4); a_ = ss(uber, uber + .4, t)
            for i in range(16): yy = R_.uniform(280, 1180); L = R_.uniform(160, 420); xx = 1300 - ((t * R_.uniform(2600, 4200) + R_.uniform(0, 2000)) % 2000); ov = P.img[int(yy) - 3:int(yy) + 4, max(0, int(xx)):max(0, int(min(1080, xx + L)))]; ov[:] = cv2.addWeighted(ov, 1 - .30 * a_, np.full_like(ov, 255), .30 * a_, 0) if ov.size else ov
        oxi()

    # ------------------------------------------------ Fakt 7: Clyde Tombaugh reist zu seiner Welt
    def ashes(P, t, oxi):
        s = s0["ashes"]; R, px, py = track([(0, (70, 900, 470)), (so - .1, (90, 860, 480), .6), (wel - .5, (250, 560, 690), 1.0, "back"), (edt + .7, (300, 560, 850), 1.0)], t); arr = wel + .30
        P.planet("pluto", px, py + 6 * sn(t * 1.4), R, lon=track([(0, 40.), (wel - .6, 14., 1.2)], t)[()], lat=9, sun=(-38, 24), glow=(255, 180, 150)); P.eyes(px, py + 6 * sn(t * 1.4), R, "happy" if t < arr + .3 else "love", t, a=ss(wel - .1, wel + .2, t))
        if t < so + 1.2:
            x, y, sc = track([(0, (480, 740, .98)), (ent - .15, (-460, 380, .55), 1.0, "in")], t); P.halo(x, y, 480 * sc, (255, 190, 110), .32); P.p("probe", x, y, sc, None, rot=-8 + 3 * sn(t * 1.2), float_=8)
        if t > ent - .35 and t < so + 1.6:     # Clyde mit Teleskop
            o = ein((t - so - .75) / .8, 2) * 900; P.p("platform_v", 560, 1115 + o, .64, ent - .30, float_=4, sh=.3); P.p("telescope", 740, 1118 + o, .74, ent - .10, anchor="foot", sh=.3); P.p("clyde", 430, 1118 + o, .80, ent - .20, anchor="foot", inn="drop", sh=.3)
        P.word("Clyde Tombaugh", 540, 335, 128, cly - .12, so - .10, "cream", .028, "pop"); P.label("entdeckte Pluto 1930", 540, 432, 54, (255, 214, 130), cly + .35, so - .12)
        a0, a1 = so + .25, arr; u = ss(a0, a1, t); pt = lambda q: (lerp(790, 560, q) - 420 * sn(math.pi * q), lerp(590, 690, q) - 150 * sn(math.pi * q))     # goldene Urne: aus der Sonde, dann der Weg zu Pluto
        ux, uy, us = track([(0, (600, 800, .1)), (asc - .20, (640, 880, .80), .45, "back"), (ent - .15, (790, 590, .46), .5)], t)
        if asc - .2 < t < arr + .05:
            if t > a0: ux, uy = pt(u); us = lerp(.46, .26, u); P.trail([pt(max(0, u - .4 + .033 * i)) for i in range(13)], (90, 205, 255), 26)
            P.halo(ux, uy, 330 * us + 120, (255, 205, 100), .85); [P.halo(ux + 150 * us * math.cos(t * 2 + i * 1.05), uy + 150 * us * sn(t * 2 + i * 1.05), 46, (255, 240, 190), .8) for i in range(6)]; P.p("urn", ux, uy, us, asc - .18)
        P.burst(560, 690, arr, 24, "star", 760, 1.2, 25, size=.8); P.burst(560, 690, arr, 40, "spark", 700, 1.0, 26); P.word("Angekommen.", 540, 360, 140, edt - .05, T - .42, "gold", .03, "pop"); oxi()

    J = lambda **k: k
    return dict(
        mood="playful", theme=dict(hook="space", heart="rose", name="dusk", dwarf="cold", small="space", year="teal", probe="deep", ashes="gold"),
        trans=dict(heart="none", name="left", dwarf="up", small="left", year="zoom", probe="zoom", ashes="left"),
        scenes=dict(hook=hook, heart=heart, name=name, dwarf=dwarf, small=small, year=year, probe=probe, ashes=ashes),
        cam=[(0, (0, 0, 1.0)), (km - .45, (0, 0, 1.03), .7), (hz2 - .1, (0, 0, 1.0), .4), (gro - .28, (GX - 540, 0, 1.0), .62), (vor + .28, ((GX + OX_) / 2 - 540, -40, .86), .5), (ast - .05, (OX_ - 540, 0, 1.0), .65), (gew - .55, (BX - 540, 0, 1.0), .5), (elf - .20, (BX + 900, 0, 1.0), .45), (s0["dwarf"], (0, 0, 1.0), .001), (kle, (0, 0, 1.04), 1.2), (s0["year"], (0, 0, 1.0), .001), (y30 - .2, (-20, 10, 1.05), .8), (s0["probe"], (0, 0, 1.0), .001)],
        blur=[(gro - .24, gro + .2), (ast, ast + .45), (gew - .5, gew - .12), (elf - .18, elf + .15)],
        warp=[(flog - .1, 1.6), (uber - .1, s1["probe"] - uber + .1), (.05, .5), (gew - .3, .3)],
        shake=[(.27, 10), (herz, 9), (d06 + .02, 20), (dpl + .20, 16), (dzw + .20, 18), (kle + .1, 8), (y30 + .2, 9), (plz + .15, 10), (arr_ := w("ashes", 1, "Welt") + .30, 10)], rumble=[(flog - .1, flog + .9, 7), (uber, s1["probe"] - .2, 5)],
        flash=[(w("hook", 0, "berühmtesten") + i * .13, .16) for i in range(4)] + [(dpl + .20, .22), (arr_, .30)],
        oxi=dict(
            keys=[(0, "fly", J(yaw=30, pitch=-14, roll=24, legs="fly", fl=1.7, look=[14, 6])), (.95, "shock", J(yaw=18, look=[20, 6])), (2.15, "side", J(yaw=22, look=[24, 4])), (3.0, "up", J(yaw=8)),
                  (s0["heart"] - .1, "think", J(yaw=-16, look=[-24, 4], tilt=8)), (herz - .12, "shock", J(yaw=-18, look=[-24, 16])), (eis + .15, "sideL", J(yaw=-18, look=[-26, 4])), (km + .3, "shock", J(yaw=-12, look=[-20, 2])), (hz2 - .75, "talk", J(yaw=-6, look=[-6, 2])), (hz2 + .35, "sideL", J(yaw=-14, look=[-18, 6])), (verl - .1, "hold", J(tilt=10, look=[-6, 6])),
                  (s0["name"] - .1, "wave", J(yaw=-20, look=[-26, 2])), (nam - .05, "shock", J(yaw=-22, look=[-24, 12])), (gro - .3, "fly", J(yaw=34, roll=16, legs="fly", fl=1.4, look=[20, 4])), (vor + .1, "point", J(yaw=16, look=[8, 18])), (ast - .1, "fly", J(yaw=34, roll=16, legs="fly", fl=1.4, look=[22, 6])), (gew - .3, "think", J(yaw=14, look=[18, 8])), (gew + .5, "up", J(yaw=10, look=[12, 12])),
                  (elf - .15, "shock", J(look=[0, 4])), (w("name", 2, "Dann") - .1, "hips", J(yaw=-10, look=[-6, 4], tilt=-6)), (tau - .15, "sideL", J(yaw=-20, look=[-24, 6])), (plz - .1, "up", J(yaw=-14, look=[-20, 12])),
                  (s0["dwarf"] - .1, "side", J(yaw=14, look=[16, 14])), (d06, "think", J(yaw=6, look=[6, 18])), (dpl + .2, "shock", J(yaw=-10, look=[-14, 10])), (dzw + .1, "shrug", J(yaw=-14, look=[-18, 6], tilt=8)), (arm - .1, "sad", J(yaw=-24, look=[-26, -2], tilt=6)), (w("dwarf", 1, "Ich") - .2, "hug", J(yaw=-14, look=[-10, 2])), (lieb + .3, "hug", J(yaw=-10, look=[-14, 6], tilt=10)),
                  (s0["small"] - .05, "think", J(yaw=14, look=[22, -6])), (kle - .1, "shock", J(yaw=8, look=[20, 10])), (mon, "shrug", J(yaw=10, look=[14, -2], tilt=-8)),
                  (s0["year"] - .05, "point", J(yaw=16, look=[18, 16])), (j248, "shock", J(yaw=12, look=[14, 16])), (erd - .1, "sad", J(yaw=10, look=[10, -4], pitch=6)), (V.lt("year", 1), "think", J(yaw=14, look=[16, 10], tilt=8)), (ein_ - .1, "shrug", J(yaw=12, look=[10, 10], tilt=10)), (son, "hips", J(yaw=8, look=[12, 12])),
                  (s0["probe"] - .05, "wave", J(yaw=-14, look=[-20, 4])), (flog - .2, "fly", J(yaw=38, roll=30, pitch=-8, legs="fly", fl=2.0, look=[18, 6])), (uber - .1, "fly", J(yaw=40, roll=44, pitch=-10, legs="fly", fl=2.6, look=[16, 2])),
                  (s0["ashes"] - .1, "hold", J(yaw=-14, look=[-20, 6])), (asc - .1, "hold", J(yaw=-18, look=[-22, 0], pitch=5)), (ent, "side", J(yaw=-10, look=[-18, 10])), (so - .1, "salute", J(yaw=-14, look=[-14, 12])), (wel + .2, "up", J(yaw=-12, look=[-14, 14])), (edt + .55, "wave", J(yaw=-4, look=[0, 4]))],
            hops=[.98, 3.02, herz + .02, verl, nam + .02, gew + .75, abst + .1, plz + .05, d06 + .1, kle + .05, erd - .5, arr_ + .1, edt + .6], spins=[(3.95, .7), (abst + .55, .65), (T - 1.25, .8)], props=[("heart", w("dwarf", 1, "Ich") - .1, s1["dwarf"] + .1)],
            pos=[(0, (-140, 1330, .50)), (0, (205, 1165, .56), .95, "out"), (s0["heart"] - .2, (900, 1165, .56), .8), (hz2 - .85, (800, 1185, .74), .5, "back"), (s0["name"] - .15, (885, 1165, .56), .5), (gro - .3, (250, 1000, .42), .6), (vor + .1, (540, 1165, .40), .5), (ast - .1, (170, 1000, .42), .6), (gew - .45, (145, 960, .36), .5), (elf - .25, (770, 1190, .84), .45, "back"),
                 (s0["dwarf"] - .12, (120, 1165, .40), .5), (dpl + .35, (900, 1170, .52), .55), (arm - .2, (820, 1185, .72), .5, "back"), (s0["small"] - .12, (318, 552, .33), .5, "back"), (s0["year"] - .12, (140, 1165, .44), .55), (s0["probe"] - .1, (790, 1160, .54), .5), (flog - .2, (215, 1165, .40), .8), (uber - .05, (215, 1175, .43), .6), (s0["ashes"] - .1, (890, 1165, .54), .5), (so + 1.0, (890, 1185, .62), .6), (T - .7, (840, 1185, .60), .6)],
            face=[(0, "joy"), (.95, "wow"), (2.1, "joy"), (s0["heart"], "think"), (herz - .05, "wow"), (eis + .3, "joy"), (km, "wow"), (hz2 - .7, "joy"), (verl - .6, "love"), (s0["name"], "happy"), (nam, "wow"), (gro - .3, "joy"), (gew - .3, "think"), (gew + .5, "joy"), (elf - .1, "wow"), (elf + 1.3, "joy"), (s0["dwarf"], "happy"), (d06, "think"), (dpl + .2, "wow"), (dzw + .1, "meh"), (arm - .2, "sad"), (w("dwarf", 1, "Ich") - .1, "joy"), (lieb, "love"), (s0["small"], "think"), (kle, "wow"), (s0["year"], "happy"), (j248, "wow"), (erd, "meh"), (V.lt("year", 1), "think"), (ein_, "meh"), (son, "joy"), (s0["probe"], "joy"), (flog, "wow"), (neu + .5, "joy"), (uber, "wow"), (sch, "joy"), (s0["ashes"], "happy"), (asc, "wow"), (ent, "happy"), (wel + .3, "joy")]),
        sfx=[(.02, "whoosh", .30), (.26, "impact", .55), (.95, "oxi_jump", .30), (w("hook", 0, "Fakten") - .05, "pop", .4)] + [(w("hook", 0, "berühmtesten") + i * .13, "shutter", .22) for i in range(4)] + [
            (herz - 1.3, "riser", .22), (herz, "boing", .22), (herz + .02, "impact", .35), (herz + .5, "heartbeat", .5), (eis, "crack", .35), (eis + .05, "sparkle", .30), (km - .4, "whoosh", .18), (brt - .1, "ding", .25), (hz2 + .3, "pop", .3), (verl, "sparkle", .35), (verl + .1, "heartbeat", .4),
            (s0["name"] + .4, "hit", .30), (mae - .1, "pop", .30), (nam - .05, "boing", .20), (nam + .05, "sparkle", .22), (gro - .25, "whoosh", .20), (gro - .02, "hit", .25), (vor, "whoosh", .28), (ast + .66, "ding", .35), (gew - .5, "whoosh", .24), (gew - .1, "drumroll", .22), (abst, "correct", .35), (abst + .02, "explosion", .10), (elf - .15, "oxi_blip", .25), (tau - .05, "pop", .4), (plz + .12, "hit", .35), (plz + .2, "correct", .28),
            (d06 + .02, "impact", .60), (dpl + .19, "wrong", .30), (dpl + .20, "hit", .45), (dpl + .56, "whoosh", .30), (dzw + .18, "impact", .45), (lieb, "sparkle", .35), (kle - .05, "boing", .28), (kle + .15, "ding", .22), (mon, "pop", .3), (j248 - .15, "tick_loop", .22, erd - j248 + .1), (erd, "ding", .32), (y30 + .22, "hit", .38), (ein_ + .5, "hit", .30), (son, "wrong", .16),
            (nh - .1, "radio", .18), (flog - .2, "rocket", .38), (neu, "whoosh", .32), (zup, "ding", .28), (uber - .1, "rumble", .30), (k50 + .75, "impact", .32), (asc - .2, "sparkle", .35), (ent + .1, "hit", .22), (cly - .1, "pop", .28), (so + .25, "whoosh", .20), (so + .3, "riser", .16), (arr_, "impact", .35), (arr_ + .03, "sparkle", .42), (edt, "sting", .22), (T - 1.2, "oxi_jump", .22)])
