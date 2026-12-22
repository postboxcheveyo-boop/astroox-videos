"""Auf diesem Mond kannst du fliegen: Titan (Umbau in 3D, 22.12.2026), Geschichte ohne Fakten-Zaehler.
Echt gerechnet: Sprunghoehe und Sprungdauer Erde/Titan (gleicher Absprung, g = 9,81 und 1,352), 4-mal so viele Teilchen im gleichen Wuerfel, Durchmesser Titan/Merkur/Mond im Massstab."""
import math, cv2, numpy as np
import bausteine, stage3d as S3
from stage3d import ss, back, eout, ein, lerp, track, cl, prop
sn, cs, pi = math.sin, math.cos, math.pi
S3.THEMES["titan"] = ((92, 48, 20), (226, 146, 70), (246, 176, 96), (176, 98, 44), (236, 160, 88))      # dichter orangefarbener Dunst
ORT = ("hook", "flug", "see", "ende")      # Szenen am Boden: dort sieht man wegen des Dunstes keine Sterne
SPUR = (255, 205, 130)                     # Spurfarbe (BGR, hellblau)

def direct(V):
    w = V.wt; lt = V.lt; s0 = {c["key"]: c["start"] for c in V.scenes}; s1 = {c["key"]: c["end"] for c in V.scenes}; T = V.dur; J = lambda **k: k
    _st = st.stars; st.stars = lambda img, t, cx, cy: None if V.at(t)["key"] in ORT else _st(img, t, cx, cy)
    mon, du, fli, fluA, arm, kein, mot, nur, anl, wie, zwei, tri = w("hook", 0, "Mond"), w("hook", 0, "du"), w("hook", 0, "fliegen"), w("hook", 0, "Flügeln"), w("hook", 0, "Armen"), w("hook", 1, "Kein"), w("hook", 1, "Motor"), w("hook", 1, "Nur"), w("hook", 1, "Anlauf"), w("hook", 1, "Wie"), w("hook", 1, "Zwei"), w("hook", 1, "Tricks")
    tit, gro, sat, gr2, mer = w("titan", 0, "Titan"), w("titan", 0, "grösste"), w("titan", 0, "Saturnmond"), w("titan", 0, "Grösser"), w("titan", 0, "Merkur")
    eins, luf, sti, bod, vie, dic, uns = w("luft", 0, "eins"), w("luft", 0, "Luft"), w("luft", 0, "Stickstoff"), w("luft", 0, "Boden"), w("luft", 0, "viermal"), w("luft", 0, "dichter"), w("luft", 0, "uns")
    zw2, kra, sie, wieg, k70, kil, fue, k10, sos, eim, ox1, fas = w("schwer", 0, "zwei"), w("schwer", 0, "Schwerkraft"), w("schwer", 0, "Siebtel"), lt("schwer", 1), w("schwer", 1, "70"), w("schwer", 1, "Kilo"), w("schwer", 1, "fühlst"), w("schwer", 1, "10"), w("schwer", 1, "So"), w("schwer", 1, "Putzeimer"), lt("schwer", 2), w("schwer", 2, "fast")
    lei, nac, mit, anz, k40, kmh, an2 = w("studenten", 0, "Leicester"), w("studenten", 0, "nachgerechnet"), w("studenten", 0, "Mit"), w("studenten", 0, "Flügelanzug"), w("studenten", 0, "40"), w("studenten", 0, "kmh"), w("studenten", 0, "Anlauf")
    bol, mi3, dre, gfl, gut, k20, dan, heb, ab_, gle, ox2, unda, abh = w("flug", 0, "Usain"), w("flug", 0, "Mit"), w("flug", 0, "dreimal"), w("flug", 0, "grösseren"), w("flug", 0, "gut"), w("flug", 0, "20"), w("flug", 0, "Dann"), w("flug", 0, "hebst"), w("flug", 0, "ab"), w("flug", 0, "gleitest"), lt("flug", 1), w("flug", 1, "und"), w("flug", 1, "abheben")
    min_, k179, kal, dru, nic, abr, bhz, hel, sau = w("haken", 0, "minus"), w("haken", 0, "179"), w("haken", 0, "kalt"), w("haken", 1, "Druckanzug"), w("haken", 1, "nicht"), w("haken", 1, "Aber"), w("haken", 1, "beheizten"), w("haken", 1, "Helm"), w("haken", 1, "Sauerstoff")
    see_, nwa, was, fls, met, eth, ox3, erg, dab, bni = w("see", 0, "Seen"), w("see", 0, "Nicht"), w("see", 0, "Wasser"), w("see", 0, "flüssigem"), w("see", 0, "Methan"), w("see", 0, "Ethan"), lt("see", 1), w("see", 1, "Erdgas"), w("see", 1, "Da"), w("see", 1, "nicht")
    nas, dro, dra, sta, j28, ank, j34 = w("drohne", 0, "NASA"), w("drohne", 0, "Flugdrohne"), w("drohne", 0, "Dragonfly"), w("drohne", 0, "Start"), w("drohne", 0, "2028"), w("drohne", 0, "Ankunft"), w("drohne", 0, "2034")
    ox4, mch, ich, flg = lt("ende", 0), w("ende", 0, "mich"), w("ende", 0, "Ich"), w("ende", 0, "Flügel")

    # ---------------------------------------------------------------- Kulisse und Helfer
    def wolken(P, t, tempo, y0=330, y1=640, n=5, a=.42, gr=1., seed=0):      # Dunstschwaden ziehen vorbei
        sp = prop("wolke")["spr"][0]
        for i in range(n):
            q = .55 + .45 * ((i * 7 + seed) % 5) / 4; x = (i * 397 + seed * 131 - t * tempo * q) % 1900 - 400; y = lerp(y0, y1, ((i * 3 + seed) % n) / max(1, n - 1)); X, Y, z = P.xy(x, y + 10 * sn(t * .8 + i)); S3.blit(P.img, sp, X, Y, gr * q * z, 0, a, sx=1.7, tint=(.55, .80, 1.05))
    def titan(P, t, name="titanboden", dx=0, dy=0, tempo=40, wo=True):
        P.halo(540, 800 + dy * .4, 900, (255, 200, 120), .24); wo and wolken(P, t, tempo); P.p(name, 540 + dx, 1347 + dy, 1.10, None, sh=0)
    def pfeil(P, x, y, x2, y2, th, col, a=1.):
        d = math.hypot(x2 - x, y2 - y)
        if d < 12 or a < .03: return
        ux, uy = (x2 - x) / d, (y2 - y) / d; k = th * 2.6; P.trail([(lerp(x, x2 - ux * k * .5, i / 6), lerp(y, y2 - uy * k * .5, i / 6)) for i in range(7)], col, th, a); X, Y, z = P.xy(x2, y2); q = np.array([(X, Y), (X - ux * k * z - uy * k * .62 * z, Y - uy * k * z + ux * k * .62 * z), (X - ux * k * z + uy * k * .62 * z, Y - uy * k * z - ux * k * .62 * z)]); ov = P.img.copy() if a < .98 else P.img; cv2.fillPoly(ov, [np.int32(q * 16)], tuple(float(c) for c in col), cv2.LINE_AA, 4); a < .98 and cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)
    def wind(P, t, y0, y1, n=9, tempo=2100, a=.55, col=(200, 235, 255)):     # Fahrtwind
        for i in range(n): x = 1300 - (t * tempo * (.7 + .1 * (i % 4)) + i * 311) % 1700; y = lerp(y0, y1, (i * .618) % 1); P.trail([(x + 190 - 24 * j, y) for j in range(9)], col, 6, a)
    def staub(P, t, x, y, n=7, a=.6, r=1.):      # Staub hinter Laeufern
        sp = prop("wolke")["spr"][0]
        for i in range(n): u = (t * 1.9 + i / n) % 1; X, Y, z = P.xy(x - 40 - 230 * u * r, y - 34 * u + 8 * sn(i * 9)); S3.blit(P.img, sp, X, Y, (.05 + .16 * u) * r * z, 0, a * (1 - u), tint=(.44, .66, .88))
    def hut(P, x, y, sc, t0, t1, nr):
        P.p("zauberhut", x, y, sc, t0, t1, anchor="foot", inn="drop"); P.tag(nr, x, y + 42, 62, "lila", t0 + .1, t1)

    # ---------------------------------------------------------------- Hook: Flieger kommt auf uns zu; Jetpack verboten; Anlauf; zwei Zauberhuete
    def hook(P, t, oxi):
        titan(P, t, tempo=110); hoch = ein((t - kein + .12) / .4, 2)
        if t < kein + .35:
            g = ss(fluA - .3, fluA + .25, t); x = 540 + 95 * sn(t * 1.35 + .3) * (1 - g); y = 800 - 40 * g + 24 * sn(t * 2.1) - 1500 * hoch; sc = lerp(.70, .92, ss(0, .9, t)) + .13 * g; sch = 1 - .5 * hoch
            P.halo(x, y, 620, (255, 236, 190), .45); X, Y, z = P.xy(x, 1120); ov = P.img.copy(); cv2.ellipse(ov, (int(X), int(Y)), (int(300 * sc * sch), int(34 * sc * sch)), 0, 0, 360, (16, 40, 78), -1, cv2.LINE_AA); cv2.addWeighted(ov, .34 * (1 - hoch), P.img, 1 - .34 * (1 - hoch), 0, P.img)
            for s in (-1, 1): P.trail([(x + s * (470 * sc) + s * 9 * j, y - 80 * sc + 16 * j + 5 * sn(t * 9 + j)) for j in range(9, -1, -1)], (255, 250, 240), 9, .55)
            P.burst(x, y, fli + .02, 26, "star", 700, 1., 2, size=.75); P.p("flieger_vorn", x, y, sc, None, rot=7 * sn(t * 1.35 + 1.9) * (1 - g), sh=.2)
            P.word("DU KANNST", 540, 272, 112, -.5, fluA - .45, "cream", .02); P.word("FLIEGEN!", 540, 420, 196, -.45, fluA - .45, "gold", .02, shine=.5);
            if t > fluA - .2:
                P.word("FLÜGEL", 540, 300, 190, fluA - .12, kein - .2, "blau", .03, "pop"); wk = 1 - hoch
                for s in (-1, 1): e = eout((t - arm + .35) / .3); pfeil(P, 540 + s * 262, 1075, 540 + s * lerp(262, 262, e), lerp(1075, 905 + 8 * sn(t * 9), e), 17, (90, 205, 255), e * wk)
                P.burst(200, 740, fluA + .02, 14, "spark", 300, .7, 3); P.burst(880, 740, fluA + .02, 14, "spark", 300, .7, 4)
        if kein - .1 < t < nur + .2:
            o = 1400 * ein((t - nur + .22) / .32, 2); wob = 5 * sn(t * 30) * (t < mot + .1); P.halo(540 + o, 740, 520, (255, 170, 90), .5); P.p("jetpack", 540 + o + wob, 750, 1.05, kein - .06, inn="drop"); P.p("verbot", 540 + o, 750, 1.16, mot + .05, rot=3 * sn(t * 4)); P.word("KEIN MOTOR", 540, 300, 150, mot - .1, nur - .18, "rot", .02, "pop")
        if nur - .2 < t < wie + .25:       # Anlauf ueber den Titanboden
            u = (t - nur + .2) / (wie + .15 - nur + .2); x = lerp(-240, 800, u) + 700 * ein((t - wie + .12) / .35, 2); y = 1105 - 520 * ein((t - wie + .12) / .35, 1.6); staub(P, t, x, 1095, 9, .8, 1.3) if t < wie else None; P.p("flieger_lauf", x, y, .86, None, anchor="foot", rot=-14 * ein((t - wie + .2) / .3)); wind(P, t, 640, 1040, 7, 1700, .4); P.word("NUR ANLAUF!", 540, 320, 158, anl - .22, wie - .12, "cream", .02, "pop")
        if t > wie - .12:
            P.word("Wie geht das?", 540, 300, 134, wie, zwei - .12, "cream", .015, "pop"); a = 26 * math.exp(-max(0, t - tri) * 3) * abs(sn((t - tri) * 11)) * (t > tri)
            for x, t_, nr, ph in ((285, zwei - .72, "TRICK 1", 0), (795, zwei - .52, "TRICK 2", 1)):
                hut(P, x, 1030 - a, .92, t_, None, nr); t > t_ + .3 and P.halo(x, 690, 230, (255, 226, 130), .55 + .2 * sn(t * 9 + ph)); P.word("?", x, 650, 260, zwei + .1 + ph * .12, None, "gold", 0, "pop", wave=16); P.burst(x, 720, zwei + .12 + ph * .12, 18, "star", 300, 1., 7 + ph, size=.6)
            P.word("ZWEI TRICKS", 540, 300, 150, zwei - .05, None, "cream", .02, "pop")
        oxi()

    # ---------------------------------------------------------------- Titan: Bahn um Saturn, Krone, Groessenvergleich mit Merkur
    def titan_(P, t, oxi):
        s = s0["titan"]
        if t < gr2 + .15:
            z = ss(tit - .22, tit + .25, t); weg = ein((t - gr2 + .22) / .3, 2); o = -1300 * weg; b = 2 * pi * (.17 + (t - s) * .30); R = 400; tx, ty = 540 + R * cs(b), 640 + R * .33 * sn(b); X, Y, r = lerp(tx, 540, z) + o, lerp(ty, 815, z), lerp(46, 248, z); sx, sy, sr = lerp(540, 190, z) + o, lerp(640, 545, z), lerp(150, 66, z)
            P.bahn(540, 640, R, .33, a=.6 * (1 - z)) if z < .95 else None; vor = sn(b) > 0
            if not vor or z > 0: P.planet("saturn", sx, sy, sr, lon=t * 12, lat=14, sun=(-38, 22))
            if z < .02: P.planet("titan", X, Y, r, lon=t * 20, sun=(-38, 22), glow=(255, 190, 90)); P.label("Titan", X, Y - 78, 46, (255, 226, 160))
            if vor is False or z > 0: pass
            else: P.planet("saturn", sx, sy, sr, lon=t * 12, lat=14, sun=(-38, 22)); P.planet("titan", X, Y, r, lon=t * 20, sun=(-38, 22), glow=(255, 190, 90)); P.label("Titan", X, Y - 78, 46, (255, 226, 160))
            if z >= .02:
                P.halo(X, Y, r * 1.9, (255, 190, 90), .6 * z); [P.halo(X, Y, r * (1.10 + .05 * i), (255, 176, 80), .30 * z) for i in range(3)]
                for i, (n_, dx, dy, r_, tt) in enumerate((("enceladus", 330, -70, 34, gro - .1), ("mimas", 395, 30, 28, gro), ("callisto", 325, -190, 46, gro + .1), ("europa", -345, 130, 40, gro + .2))):      # kleinere Saturnmonde (Symbolbilder)
                    k = back((t - tt) / .4) if t > tt else 0; k > .02 and P.planet(n_, X + dx, Y + dy + 8 * sn(t * 2 + i), r_ * k, lon=t * 20 + i * 70, sun=(-38, 22)); k > .5 and P.eyes(X + dx, Y + dy + 8 * sn(t * 2 + i), r_ * k, "wow", t + i, (-1 if dx > 0 else 1, 0))
                P.planet("titan", X, Y, r, lon=t * 14, sun=(-38, 22)); P.eyes(X, Y, r, "happy" if t > gro else "wow", t, a=ss(.6, 1, z)); P.p("krone", X + 6, Y - r + 34, .60, sat - .26, None, rot=5 * sn(t * 2.4), anchor="foot", inn="drop") if weg < .9 else None
            P.word("TITAN", 540, 300, 230, tit - .04, gr2 - .25, "gold", .03); P.burst(540, 740, tit + .05, 34, "spark", 720, .9, 11); P.burst(540, 520, sat + .06, 20, "star", 420, 1., 12, size=.7); P.tag("grösster Saturnmond", 490, 1108, 50, "orange", sat - .1, gr2 - .25)
        if t > gr2 - .2:
            f = 445 / 5150; YB = 985
            for i, (n_, d, nm, zahl, x, tt, md) in enumerate((("titan", 5150, "Titan", "5150 km", 270, gr2 - .16, "happy"), ("mercury", 4879, "Merkur", "4880 km", 745, mer - .42, "sad"), ("moon", 3475, "unser Mond", "3475 km", 960, mer + .22, "wow"))):
                if i == 2: continue
                k = back((t - tt) / .5, 1.6) if t > tt else 0; r = d * f / 2 * k * 1.0
                if k > .02:
                    yy = YB - r - 30 * abs(sn((t - tt) * 7)) * math.exp(-max(0, t - tt) * 2.4); P.planet(n_, x, yy, r, lon=t * 14 + 40, sun=(-38, 22), glow=(255, 190, 90) if not i else None); P.eyes(x, yy, r, md, t, (1 if not i else -1, 0), a=ss(.7, 1, k)); P.label(nm, x, YB + 50, 56, (255, 240, 220), tt + .1); P.label(zahl, x, YB + 108, 46, (255, 200, 120), tt + .2)
            P.tag("+270 km", 508, 560, 46, "blau", mer + .1, rot=-4)
            P.word("GRÖSSER", 540, 300, 160, gr2 - .08, None, "gold", .02, "pop"); P.word("als ein Planet!", 540, 428, 92, w("titan", 0, "Planet") - .1, None, "cream", .012, "pop"); P.burst(745, 760, mer - .1, 18, "spark", 380, .8, 13)
        oxi()

    # ---------------------------------------------------------------- Trick 1: gleicher Wuerfel, viermal so viele Teilchen
    KS = 208.; YAW = math.radians(24); PI_ = math.radians(12); tri_ = lambda v: 2 * abs(2 * (v % 1) - 1) - 1
    TE = np.random.default_rng(5).uniform(0, 1, (40, 7))
    def teilchen(P, X, Y, sc, n, t, tempo, t0, dt):
        L = []
        for i in range(n):
            q = TE[i]; e = t - t0 - i * dt
            if e < 0: continue
            x, y, z = (.86 * tri_(q[j] + t * tempo * (.10 + .16 * q[j + 3])) for j in range(3)); k = eout(e / .3); z = lerp(2.6, z, k); a, b = x * cs(YAW) - y * sn(YAW), x * sn(YAW) + y * cs(YAW); L.append((b, X + a * KS * sc * 1.106, Y - (z * cs(PI_) + b * sn(PI_)) * KS * sc * 1.106, q[6] * 360 + t * 120 * (q[3] - .5) * 2, k))
        for b, x, y, r, k in sorted(L, reverse=True): P.p("stickstoff", x, y, .35 * sc * (1 - .10 * b), None, rot=r, sh=.12, a=min(1, k * 2))
    def luft(P, t, oxi):
        s = s0["luft"]
        if t < bod - .05:
            o = 1500 * ein((t - bod + .35) / .3, 2); hut(P, 540, 1060 + o, 1.12, s + .02, None, "TRICK 1"); P.halo(540, 640 + o, 520, (120, 200, 255), .5 * ss(luf - .2, luf, t))
            for i in range(16):       # Luftteilchen steigen aus dem Hut
                e = t - luf + .12 - i * .055
                if e > 0: u = 1 - math.exp(-2.6 * e); an = -pi / 2 + (i % 7 - 3) * .20 + .06 * sn(i * 7); d = (330 + 40 * (i * 5 % 7)) * u; P.p("stickstoff", 540 + d * cs(an) * 1.25 + 16 * sn(t * 2 + i), 680 + d * sn(an) * .95 - 30 * u + o, .50 * min(1, e * 6), None, rot=i * 47 + t * 70 * (-1) ** i, sh=.2)
            P.burst(540, 700, luf - .1, 26, "star", 420, 1., 21, size=.7); P.word("LUFT", 540, 285, 190, eins - .12, sti - .1, "blau", .03, "pop"); P.word("STICKSTOFF", 540, 285, 140, sti - .02, bod - .3, "cream", .015, "pop")
        if t > bod - .32:
            in_ = 900 * (1 - eout((t - bod + .32) / .45)); sc = 1.0; E_, T_ = (280, 775), (800, 775)
            for (x, y), nm, fb, n, tm, t0, dt in ((E_, "Erde", "blau", 8, .9, bod - .1, .03), (T_, "Titan", "orange", 32, .52, vie - .25, .022)):
                y += in_; P.halo(x, y, 330, (110, 170, 255) if n == 8 else (255, 180, 90), .45); P.p("luftkasten", x, y, .68, None, sh=.25); teilchen(P, x, y, .68, n, t, tm, t0, dt); P.tag(nm, x, 1040 + in_, 60, fb)
            P.word("1x", 280, 505, 120, bod + .1, None, "cream", 0, "pop"); P.word("4x", 800, 490, 215, vie + .05, None, "gold", 0, "pop"); P.burst(800, 760, vie + .35, 40, "spark", 560, .9, 22); P.word("DICHTERE LUFT", 540, 285, 122, dic - .1, None, "cream", .012, "pop")
            if t > uns - .1: e = eout((t - uns + .1) / .5); P.planet("earth", 130, 1125, 58 * e, lon=8 + t * 10, lat=40, sun=(-38, 22), glow=(110, 170, 255)); P.eyes(130, 1125, 58 * e, "wow", t); P.planet("titan", 1000, 1125, 58 * e * .404 / .404 * .72, lon=t * 12, sun=(-38, 22), glow=(255, 190, 90)); P.eyes(1000, 1125, 42 * e, "happy", t)
        oxi()

    # ---------------------------------------------------------------- Trick 2: gleicher Absprung (echte Wurfparabel), Waage, Putzeimer
    GE, GT, V0 = 9.81, 1.352, 2.80; PM = 112.     # Pixel pro Meter
    def sprung(t, g): D = 2 * V0 / g; u = max(0, t) % (D + (.16 if g > 5 else .5)); return max(0, V0 * u - g * u * u / 2) if t > 0 else 0
    def schwer(P, t, oxi):
        s = s0["schwer"]
        if t < wieg + .15:
            o = -1300 * ein((t - wieg + .22) / .35, 2); t0 = zw2 + .12
            for x, g, bd, nm, fb in ((275, GE, "boden_wiese", "Erde", "blau"), (800, GT, "boden_titan", "Titan", "orange")):
                h = sprung(t - t0, g) * PM; P.p(bd, x + o, 1078, .70, s + .02 if g > 5 else s + .12, sh=.3); X, Y, z = P.xy(x + o, 1040); k = 1 / (1 + h / 180); t > s + .35 and cv2.ellipse(P.img, (int(X), int(Y)), (int(70 * k * z), int(13 * k * z)), 0, 0, 360, (24, 60, 30) if g > 5 else (22, 50, 90), -1, cv2.LINE_AA)
                if h > 60: P.trail([(x + o, lerp(1010, 1040 - h, i / 8)) for i in range(9)], (150, 220, 255), 26, .55)
                P.p("junge_cheer" if h > 25 else "junge_idle", x + o, 1044 - h, .74, s + .2, anchor="foot", inn="drop", sh=.25); P.tag(nm, x + o, 1150, 54, fb, s + .3)
                if g > 5 and t > t0 + .3: P.tag("40 cm", 118 + o, 975, 46, "blau", t0 + .3)
                if g < 5 and h > 200: P.tag("fast 3 Meter", x + o, 1044 - h + 62, 46, "orange", t0 + 1.45)
            P.tag("TRICK 2", 540 + o, 470, 72, "lila", zw2 - .28, kra + .15); P.word("SCHWERKRAFT", 540, 285, 130, kra - .08, sie - .22, "cream", .012, "pop"); P.word("nur 1/7", 540, 275, 190, sie - .12, wieg - .15, "gold", .03, "pop"); P.burst(540, 300, sie, 24, "spark", 520, .8, 31)
        if wieg - .2 < t < ox1 + .05:
            m = ss(fue - .15, fue + .35, t); aus = ein((t - ox1 + .35) / .3, 2); xo = 1300 * (1 - eout((t - wieg + .2) / .45)); pl = ss(sos - .1, sos + .35, t)
            for x0, nm, bd, fb, kg in ((lerp(540, -700, m), "Erde", "boden_wiese", "blau", 70), (lerp(1800, lerp(540, 300, pl), m), "Titan", "boden_titan", "orange", 10)):
                x = x0 + xo - 1500 * aus * (kg == 10)
                if not -500 < x < 1500: continue
                P.p(bd, x, 1080, .88, None, sh=.3); P.p("waage", x, 1010, .74, None, sh=.3); hp = 0 if kg == 70 else 0; P.p("mann_idle" if kg == 70 else "mann_laugh" if t > k10 else "mann_shock", x, 985 - hp, .92, None, anchor="foot", sh=.25); P.tag(nm, x, 1150, 54, fb)
            if t < fue + .1: P.count(f"{int(70 * eout((t - wieg - .1) / (k70 - wieg)) + .3)} kg", 540, 330, 220, wieg + .1, fue - .15, "cream")
            else: P.count(f"{int(round(lerp(70, 10, ss(fue + .05, k10 + .05, t))))} kg", lerp(540, 540, pl), 320, 220, fue + .1, ox1 - .3, "gold"); P.tag("fühlt sich so an", 540, 506, 48, "dunkel", k10 + .05, ox1 - .3)
            P.burst(540, 320, k10 + .04, 30, "spark", 640, .9, 32)
            if t > sos: P.word("=", 540, 800, 190, sos + .15, ox1 - .35, "cream", 0, "pop"); P.p("putzeimer", 795 - 1500 * aus, 1100, 1.0, eim - .42, None, anchor="foot", inn="drop", rot=3 * sn(t * 3)); P.burst(795, 760, eim - .08, 22, "ice", 330, .9, 33); P.tag("10 Liter", 800 - 1500 * aus, 1150, 50, "gold", eim + .05)
        if t > ox1 - .3:           # Oxi schwebt, Federn segeln
            P.halo(540, 760, 700, (255, 200, 230), .35)
            for i in range(9): e = t - ox1 + .25 - i * .07; x = 90 + (i * 383) % 930; y = -60 + 330 * max(0, e) + (i % 3) * 60; e > 0 and P.p("feder", x + 60 * sn(t * 1.6 + i * 2), y, .34 + .10 * (i % 3), None, rot=40 * sn(t * 1.6 + i * 2), phase=i * .3, sh=.25)
            P.word("FEDERLEICHT!", 540, 300, 140, fas - .12, None, "cream", .02, "pop")
        oxi()

    # ---------------------------------------------------------------- Studenten rechnen an der Tafel; Tacho bis 40
    def kreide(P, tx, x, y, sz, t0, col=(246, 250, 244)):       # Kreideschrift erscheint von links
        n = int(len(tx) * eout((P.t - t0) / .55, 1.4)); n > 0 and P.label(tx[:n], x - (S3.F(sz).getlength(tx) - S3.F(sz).getlength(tx[:n])) / 2, y, sz, col)
    def studenten(P, t, oxi):
        s = s0["studenten"]
        if t < mit + .15:
            o = -1700 * ein((t - mit + .40) / .33, 2); y0 = 700 + o; P.halo(540, y0, 760, (255, 200, 150), .3); P.p("schultafel", 540, y0, .86, s - .05, inn="drop", sh=.35)
            if t > s + .4: P.p("flieger_steht", 330, y0 - 135, .36, s + .42, sh=0); pfeil(P, 330, y0 - 20, 330, y0 - 20 + 1, 4, (0, 0, 0), 0); kreide(P, "Titan", 720, y0 - 235, 66, s + .5, (255, 214, 120)); kreide(P, "Luft  4×", 720, y0 - 150, 60, lei - .1); kreide(P, "Gewicht  1/7", 720, y0 - 72, 60, lei + .05); kreide(P, "Anlauf  = ?", 540, y0 + 48, 84, nac - .55, (255, 214, 120))
            for nm, x, d, fl_ in (("forscherin_point", 205, .12, False), ("maedchen_think", 560, .3, False), ("junge_cheer" if t > nac + .35 else "junge_think", 880, .22, True)): P.figur(nm, x, 1165 + o * .3, .70 if x != 205 else .78, s + d, mit - .42, flip=fl_, phase=d * 3)
            P.tag("Uni Leicester", 540, 262 + o, 66, "blau", lei - .12, mit - .22, rot=-3); P.p("gluehbirne", 950, 405 + o, .42, nac + .30, mit - .25, rot=8 * sn(t * 5)); P.burst(950, 405, nac + .34, 24, "spark", 360, .8, 41)
        if t > mit - .12:
            in_ = 1300 * (1 - eout((t - mit + .12) / .45)); v = 40 * ss(anz - .2, k40 + .1, t) + (.5 * sn(t * 40) if t > k40 + .1 else 0); X, Y, Z = 540, 690 + in_ * .6, .66; P.halo(X, Y, 560, (255, 170, 90), .45); P.p("tacho", X, Y, Z, None); R = 232 * Z
            for f_, tx in ((0, "0"), (1 / 3, "20"), (2 / 3, "40"), (1., "60")): a = math.radians(225 - 270 * f_); P.label(tx, X + R * cs(a), Y - R * sn(a), 44, (255, 240, 220))
            P.p("tacho_nadel", X, Y, Z, None, rot=-135 + 270 * v / 60); P.count(f"{int(round(v))} km/h", 540, 305, 190, k40 - .45, None, "gold"); P.burst(X + 170, Y - 120, k40 + .08, 34, "spark", 520, .9, 42)
            P.p("laufbahn", 540, 1100 + in_, .80, None, sh=.3); u = (t - mit + .2) / (s1["studenten"] - mit + .2); x = lerp(-150, 760, eout(u, 1.5)); staub(P, t, x, 1075, 7, .5); P.p("flieger_lauf", x, 1082, .62, None, anchor="foot"); P.tag("Anlauf", 190, 965, 54, "gruen", an2 - .1, rot=-4); wind(P, t, 860, 1050, 5, 1500, .35)
        oxi()

    # ---------------------------------------------------------------- Flug: Sprinter, groessere Fluegel, abheben, gleiten, Oxi hebt ab
    def flug(P, t, oxi):
        s = s0["flug"]; hoeh = 900 * ss(heb - .1, ab_ + .5, t) * (1 - ss(ox2 - .45, ox2 - .1, t)); titan(P, t, dx=0, dy=hoeh * .55, tempo=130 if t < heb else 420)
        if t < mi3 + .1:                     # zwei Bilder: Flieger auf Titan, Sprinter auf der Erde, gleich schnell
            o = -1400 * ein((t - mi3 + .25) / .33, 2); dx = 40 * sn(t * 2.2)
            def oben(P): P.halo(540 + o, 640, 700, (255, 200, 120), .5); wolken(P, t, 500, 520, 580, 4, .5, .7); P.p("titanboden", 540 + o - (t * 260) % 160 + 80, 985, .86, None, sh=0); wind(P, t, 540, 760, 6, 2300, .5); staub(P, t, 540 + dx + o, 795, 7, .6); P.p("flieger_lauf", 540 + dx + o, 800, .52, None, anchor="foot")
            def unten(P): P.halo(800 + o, 900, 420, (255, 244, 200), .7); [P.p("baum", (x0 - t * 620) % 1500 - 200 + o, 1090, .36, None, anchor="foot", sh=0) for x0 in (0, 330, 700, 1090)]; P.p("laufbahn", 540 + o - (t * 900) % 111, 1168, .98, None, sh=0); wind(P, t, 890, 1090, 6, 2300, .5, (255, 255, 255)); staub(P, t + .3, 530 - dx + o, 1142, 6, .35); P.p("sportler_sprint", 540 - dx + o, 1152, .555, None, anchor="foot")
            P.bildschirm(s - .3, 540 + o, 652, 930, 326, oben, farbe=(196, 118, 56)); P.bildschirm(s - .2, 540 + o, 1012, 930, 326, unten, farbe=(104, 178, 238)); P.tag("Titan", 190 + o, 515, 50, "orange", s + .05); P.tag("Erde", 180 + o, 875, 50, "blau", s + .15)
            P.word("WIE USAIN BOLT", 540, 300, 122, bol - .2, mi3 - .15, "gold", .012, "pop"); P.tag("Topspeed 44 km/h", 540 + o, 422, 54, "dunkel", bol + .15, mi3 - .15); P.p("medaille", 850 + o, 955, .36, bol + .30, rot=8 * sn(t * 3))
        if mi3 - .2 < t < ox2 - .2:
            in_ = -900 * (1 - eout((t - mi3 + .2) / .45)); g = t > gfl; u = ss(heb - .12, ab_ + .35, t); xl = 470 + in_; yl = 1090; wk = 1 if t > gfl - .02 else 0; pu = 1 + .22 * math.exp(-max(0, t - gfl) * 7) * cs((t - gfl) * 16) if g else 1 + .03 * sn(t * 30) * ss(dre, gfl, t); wind(P, t, 520, 1040, 9, 1500 if t < heb else 2300, .45)
            if t < heb + .12:
                staub(P, t, xl, 1080, 8, .7, 1.1); P.p("flieger_lauf_gross" if g else "flieger_lauf", xl, yl - (18 if g else 0), (.98 if g else .84) * pu, None, anchor="foot"); P.halo(xl, 830, 460, (150, 210, 255), .6 * math.exp(-max(0, t - gfl) * 3) if g else 0)
            else:
                e = t - heb; x = lerp(470, 540, u) + 60 * sn((t - gle) * 1.5) * ss(gle - .2, gle + .4, t) + 1500 * ein((t - ox2 + .55) / .4, 2); y = lerp(850, 720, u) + 26 * sn(t * 2.2); [P.trail([(x + sx * 1 - 34 * j, y + sy + 14 * j * (1 - u) + 6 * sn(t * 8 + j)) for j in range(11, -1, -1)], (255, 250, 238), 9, .55) for sx, sy in ((-390, -30), (300, -130))]; P.halo(x, y, 560, (255, 240, 200), .4); P.p("flieger_flug_gross", x, y, 1.02, None, rot=lerp(-20, 0, ss(ab_, gle, t)) + 5 * sn(t * 1.5), sh=.2)
            P.word("3x GRÖSSER", 540, 300, 150, dre - .1, gut - .42, "blau", .015, "pop"); P.burst(470, 800, gfl + .02, 36, "star", 620, 1., 43, size=.8)
            for s_ in (-1, 1): e_ = ss(gfl, gfl + .3, t) * (1 - ss(gut - .3, gut, t)); pfeil(P, 470 + s_ * 250, 1140, 470 + s_ * (250 + 110 * e_), 1140, 15, (90, 205, 255), e_)
            P.count(f"{int(round(lerp(40, 21.6, ss(gut - .1, k20 + .1, t)) - .5))} km/h", 540, 300, 190, gut - .1, dan - .1, "gold"); P.tag("reichen schon!", 540, 455, 56, "gruen", k20 + .25, dan - .1)
            P.word("ABHEBEN!", 540, 300, 180, heb - .02, gle - .18, "cream", .02, "drop"); P.word("...und gleiten", 540, 300, 128, gle - .1, ox2 - .4, "cream", .015, "pop"); P.burst(470, 1060, heb + .05, 34, "spark", 620, .8, 44)
        if t > ox2 - .3:                     # Oxi mit Fluegeln
            wind(P, t, 520, 1100, 8, 1300 + 1500 * (t > unda), .4); x, y = OXF(t); t < abh and staub(P, t, x - 60, 1170, 9, .8, 1.3); t > abh and P.trail([(x - 26 * j, y - 200 + 30 * j) for j in range(9, -1, -1)], SPUR, 60, .7); P.word("ANLAUF...", 540, 300, 150, ox2 - .02, unda - .12, "cream", .02, "pop"); P.word("ABHEBEN!", 540, 300, 190, abh - .1, None, "gold", .02, "drop"); P.burst(480, 1100, abh, 40, "spark", 760, .9, 45); P.burst(480, 1000, abh + .02, 16, "star", 560, 1., 46, size=.8)
        oxi()
    def OXF(t): p = track(OPOS, t); return float(p[0]), float(p[1])

    # ---------------------------------------------------------------- Kaelte; kein Druckanzug, aber Heizung, Helm, Sauerstoff
    def haken(P, t, oxi):
        s = s0["haken"]; zi = eout((t - s) / .6)
        if t < dru - .1:
            fr = ss(min_, kal, t); yy = -1200 * ein((t - dru + .42) / .3, 2); z = lerp(0, 1, ss(min_ - .4, k179 + .75, t)); g = lambda c: 1 + c / 179     # Skala: 0 Grad oben, -179 unten
            P.halo(360, 780, 620, (130, 200, 255), .45); P.skala(s + .1, [(1., "0 °C"), (g(-89), "–89 °C"), (.0, "–179 °C")], 1 - z, 940, 1060, 480, t1=dru - .4) ; z > .45 and P.label("kältester Ort", 765, lerp(1060, 480, g(-89)) + 48, 38, (200, 220, 255), None, dru - .45); z > .45 and P.label("der Erde", 765, lerp(1060, 480, g(-89)) + 92, 38, (200, 220, 255), None, dru - .45)
            q = 7 * fr * sn(t * 58); P.p("boden_eis", 320, 1080 + yy, .80, s + .05, sh=.3); P.p("flieger_steht", 320 + q, 1035 + yy, .78, s + .1, anchor="foot", inn="drop"); t > kal and P.p("eiswuerfel", 320 + q * .3, 815 + yy, 1.28, kal, rot=2 * sn(t * 3), a=.50, sh=0)
            P.count(f"–{int(179 * z)} °C", 540, 330, 215, min_ - .45, dru - .42, "eis"); P.burst(540, 330, k179 + .75, 34, "ice", 640, 1., 51)
        if dru - .35 < t < abr + .15:
            o = 1300 * (1 - eout((t - dru + .35) / .4)) - 1400 * ein((t - abr + .15) / .3, 2); P.halo(540 + o, 740, 560, (150, 190, 255), .5); P.p("platform_v", 540 + o, 1085, .62, None); P.p("druckanzug", 540 + o, 1080, .98 * (1 + .03 * sn(t * 7)), None, anchor="foot"); P.word("DRUCKANZUG?", 540, 300, 130, dru - .15, abr - .15, "cream", .015, "pop"); P.p("verbot", 540 + o, 760, 1.18, nic, rot=3 * sn(t * 4)); P.tag("Luftdruck: 1,5× Erde", 540 + o, 1150, 52, "blau", dru + .12)
        if t > abr - .2:
            in_ = 1300 * (1 - eout((t - abr + .2) / .45)); h = ss(bhz - .1, bhz + .3, t); P.halo(540 + in_, 800, 640, (255, 130, 50), .55 * h + .08 * sn(t * 8) * h); P.p("boden_eis", 540 + in_, 1085, .98, None, sh=.3); P.p("flieger_steht" if h < .02 else "flieger_heiz", 540 + in_, 1040, 1.02, None, anchor="foot"); P.word("BEHEIZT", 540, 300, 165, bhz - .08, hel - .25, "rot", .02, "pop")
            for i in range(6): u = (t * .8 + i / 6) % 1; h > .3 and P.trail([(400 + i * 56 + 12 * sn(t * 6 + i + j * .8), 560 - 130 * u - 11 * j) for j in range(8, -1, -1)], (70, 150, 255), 10, .6 * sn(pi * u) * h)
            P.tag("Helm", 185, 560, 58, "blau", hel - .08); e = eout((t - hel) / .3); pfeil(P, 262, 590, lerp(262, 418 + 6 * sn(t * 9), e), lerp(590, 640, e), 13, (90, 205, 255), e); P.p("sauerstoff", 890, 575, .62, sau - .1, rot=-6 + 5 * sn(t * 3)); P.tag("Sauerstoff", 870, 760, 50, "blau", sau + .02); P.burst(185, 560, hel, 16, "spark", 280, .7, 52); P.burst(890, 580, sau, 16, "spark", 280, .7, 53); P.p("haken", 540, 330, .62, sau + .25)
        for i in range(13): u = (t * .15 + i * .137) % 1; P.p("schneeflocke", (i * 173) % 1080 + 40 * sn(t + i), 250 + 900 * u, .06 + .04 * (i % 3), None, rot=t * 50 + i * 40, a=.7 * ss(0, .1, u) * (1 - ss(.85, 1, u)), sh=0)
        P.p("eiszapfen_rand", 540, 175 - 420 * (1 - zi), .98, None, sh=.2)
        oxi()

    # ---------------------------------------------------------------- Methansee: Flug darueber, Wasser nein, Methan und Ethan, Baden verboten
    LY = 985
    def see(P, t, oxi):
        s = s0["see"]; titan(P, t, "titansee", tempo=60); 
        for i in range(9):          # Lichtstreifen auf dem See
            y = LY - 95 + 24 * i; wd = 120 + 210 * sn(pi * (i + 1) / 10); x = 540 + 60 * sn(t * .7 + i * 2.1); P.trail([(x - wd * .5 + wd * j / 8, y + 4 * sn(t * 2.4 + j + i)) for j in range(9)], (120, 190, 250), 5, .38 * (.5 + .5 * sn(t * 1.7 + i * 1.9)))
        if t < fls + .2:
            u = (t - s) / (fls - s); x = lerp(130, 760, ss(0, 1, u)) + 900 * ein((t - fls + .1) / .3, 2); y = 640 + 22 * sn(t * 2.1) - 40 * u; nm = "flieger_flug"; sp = prop(nm)["spr"][int(t * 30) % prop(nm)["n"]]; X, Y, z = P.xy(x, LY + (LY - y) * .30); S3.blit(P.img, cv2_flip(sp, int(t * 30) % 60), X + 5 * sn(t * 6), Y, .62 * z, 0, .20, tint=(.6, .75, .9)); P.trail([(x - 300 - 28 * j, y + 40 + 5 * sn(t * 8 + j)) for j in range(9, -1, -1)], (255, 250, 238), 8, .5); P.p(nm, x, y, .84, None, rot=4 * sn(t * 1.6), sh=.15)
            P.word("SEEN AUF TITAN", 540, 300, 126, see_ - .15, nwa - .15, "cream", .012, "pop"); [P.burst(540, LY, see_, 18, "spark", 420, .8, 61)]
            if t > nwa: P.p("tropfen", 330, 500, .62, was - .25, fls - .15, rot=5 * sn(t * 4)); P.p("verbot", 330, 505, .74, was + .12, fls - .15); P.word("kein Wasser", 540, 300, 130, nwa + .02, fls - .15, "blau", .012, "pop")
        for nm, tx, x, tt, sz, fb in (("methan", "Methan", 290, met, .74, "orange"), ("ethan", "Ethan", 790, eth, .78, "gold")):      # Molekuele steigen aus dem See
            if t > tt - .28 and t < ox3 + .1: e = eout((t - tt + .28) / .5); o = -900 * ein((t - ox3 + .32) / .3, 2); P.halo(x, 640 + o, 300, (255, 200, 120), .5 * e); P.p(nm, x, lerp(LY, 640, e) + 10 * sn(t * 2.3 + x) + o, sz * min(1, .3 + e), None, sh=.25); P.tag(tx, x, 860, 62, fb, tt - .02, ox3 - .3); P.burst(x, LY - 20, tt - .24, 16, "spark", 260, .7, int(x))
        P.word("flüssiges Gas", 540, 300, 130, fls + .1, ox3 - .35, "cream", .012, "pop")
        if t > ox3 - .3:                     # Gasblasen steigen aus dem See, Dampf zischt aus der Flasche
            for i in range(14):
                u = ((t - ox3) * (.55 + .05 * (i % 4)) + i * .618) % 1; e = ss(ox3 - .3, ox3 + .1, t); x = 70 + (i * 263) % 960; P.p("wasserkugel", x + 18 * sn(t * 3 + i), lerp(1010, 470, u), (.07 + .05 * (i % 3)) * (.5 + .7 * u), None, a=.75 * e * ss(0, .1, u) * (1 - ss(.85, 1, u)), sh=0)
            sp = prop("wolke")["spr"][0]
            for i in range(6): u = ((t - ox3) * 1.5 + i / 6) % 1; X, Y, z = P.xy(200 + 40 * sn(i * 3) * u, 640 - 230 * u); t > ox3 + .3 and S3.blit(P.img, sp, X, Y, (.07 + .26 * u) * z, 0, .6 * (1 - u), tint=(1., 1., 1.))
            P.p("gasflasche", 200, 900, .98, ox3 - .1, anchor=None, inn="drop", rot=4 * sn(t * 2.6)); P.word("ERDGAS?!", 540, 300, 180, erg - .1, dab - .05, "gold", .02, "pop"); P.burst(200, 760, erg, 20, "spark", 360, .8, 63)
            bx = 890 - 40 * sn(t * .9); P.p("badeente", bx, 905 + 9 * sn(t * 2.6), .52, dab - .45, rot=6 * sn(t * 2.2)); t > dab and P.trail([(bx - 120 + 30 * j, 986 + 3 * sn(t * 4 + j)) for j in range(9)], (170, 215, 255), 6, .6); P.stempel("BADEN VERBOTEN", 540, 320, bni - .30, None, "rot", 92, -5)
        oxi()
    _fl = {}
    def cv2_flip(sp, i):      # Spiegelbild im See
        if i not in _fl: _fl[i] = S3.Spr(np.ascontiguousarray(sp.m[0][::-1]), True)
        return _fl[i]

    # ---------------------------------------------------------------- Dragonfly: Vorstellung, Reise 2028 bis 2034, Landung
    def drohne(P, t, oxi):
        s = s0["drohne"]; lan = ank + .10
        if t < sta + .1:
            o = -1300 * ein((t - sta + .22) / .33, 2); kl = back((t - dro + .25) / .5, 1.4) if t > dro - .25 else 0; g_ = ss(dra + .02, dra + .4, t); x, y = 540 + o + 20 * sn(t * 1.5) - 60 * g_, lerp(700, 610, g_) + 14 * sn(t * 2.3); P.halo(x, y, 680, (120, 180, 255), .5); P.strahlen(x, y, 620 * kl, (255, 210, 150), 14, .35, 9)
            if t < dro + .1: P.planet("earth", 540, 740, 230 * (1 - ein((t - dro + .25) / .3, 2)) * back((t - s) / .4), lon=-95 + 6 * sn(t), lat=32, sun=(-38, 22), glow=(110, 170, 255))
            P.tag("NASA", 540, 470, 92, "blau", nas - .08, dro - .2, rot=-4); kl > .02 and P.p("dragonfly", x, y, lerp(.92, .66, g_) * kl, None, rot=3 * sn(t * 1.7)); P.burst(540, 700, dro - .1, 40, "spark", 780, .9, 71)
            P.word("DRAGONFLY", 540, 300, 150, dra - .1, sta - .2, "gold", .02); P.p("auto", 430 + o, 1175, 1.16, dra + .22, anchor="foot", inn="drop"); P.tag("so gross wie ein Auto", 470 + o, 812, 50, "orange", dra + .32)
        if sta - .2 < t < lan + .1:          # Reise
            k = eout((t - sta + .2) / .45); o = 1300 * (1 - k) - 1400 * ein((t - lan + .2) / .3, 2); A, B = (180 + o, 1000), (845 + o, 650); pt = lambda v: (lerp(A[0], B[0], v) + 120 * sn(pi * v * 2) * (1 - v * .4), lerp(A[1], B[1], v) + 90 * sn(pi * v)); u = ss(j28 - .1, lan - .12, t); P.trail([pt(i / 40) for i in range(41)], (200, 150, 110), 5, .6); P.planet("earth", *A, 118, lon=t * 14 - 60, lat=30, sun=(-38, 22), glow=(110, 170, 255)); P.planet("saturn", B[0] + 40, B[1] - 60, 92, lon=t * 12, lat=14, sun=(-38, 22)); P.planet("titan", *B, 52, lon=t * 20, sun=(-38, 22), glow=(255, 190, 90)); P.label("Titan", B[0] - 20, B[1] - 190, 50, (255, 226, 160))
            if u > 0: P.trail([pt(max(0, u - .30 + .025 * i)) for i in range(13)], SPUR, 24); a, b = pt(u), pt(min(1, u + .02)); P.halo(*a, 130, (255, 220, 160), .8); P.p("rakete_flug", a[0], a[1], .36, None, rot=math.degrees(math.atan2(b[1] - pt(max(0, u - .02))[1], b[0] - pt(max(0, u - .02))[0])) + 90)
            else: P.p("rakete_flug", A[0], A[1] - 130, .36, sta - .1, rot=20)
            P.count(str(int(2028 + 6 * u + .02)), 540, 330, 250, j28 - .12, lan - .15, "gold"); P.burst(A[0], A[1] - 90, j28, 26, "spark", 420, .8, 72); P.tag("Start", 250, 330 + 150, 56, "blau", sta - .02, j28 + .5, rot=-5); P.tag("6 Jahre Flug", 300, 620, 52, "dunkel", j28 + .75, lan - .2, rot=-4)
        if t > lan - .2:                     # Landung auf Titan
            e = eout((t - lan + .2) / .4); u = ss(lan - .1, j34 + .45, t); y = lerp(330, 855, u) + 5 * sn(t * 9) * (1 - u); P.halo(540, 800, 700, (255, 180, 90), .55 * e); P.p("boden_titan", 540, 1070 + 700 * (1 - e), 1.45, None, sh=.3); u < .98 and [P.trail([(540 + s_ * (160 + 16 * j), 1000 - 2 * j) for j in range(9)], (120, 190, 240), 9, .35 * u) for s_ in (-1, 1)]
            staub(P, t, 480, 1010, 8, .6 * ss(.7, 1, u) * (1 - ss(j34 + .7, j34 + 1.5, t)), 1.6); P.p("dragonfly", 540, y, .86, None, rot=3 * sn(t * 2) * (1 - u)); P.word("2034", 540, 320, 260, j34 - .10, None, "gold", .03); P.burst(540, 1000, j34 + .45, 30, "spark", 620, .9, 73); P.tag("Ankunft", 540, 510, 60, "blau", j34 + .12)
        oxi()

    # ---------------------------------------------------------------- Ende: Flieger und Drohne sind schon oben, Oxi holt die Fluegel (Bild wie am Anfang)
    def ende(P, t, oxi):
        titan(P, t, tempo=110); q = ss(ox4 - .2, flg + .2, t); x = lerp(800, 875, q) + 20 * sn(t * 1.6); y = lerp(600, 690, q) + 20 * sn(t * 2.2); k = lerp(.60, .46, q); P.trail([(x - 330 * k - 22 * j, y + 40 * k + 5 * sn(t * 8 + j)) for j in range(9, -1, -1)], (255, 250, 238), 8, .5); P.p("flieger_flug", x, y, k, None, rot=-5 + 4 * sn(t * 1.6), sh=.2)
        P.p("dragonfly", lerp(170, 195, ss(ox4 - .2, flg, t)), 690 + 18 * sn(t * 1.9), .34, None, rot=4 * sn(t * 2), sh=.2); P.tag("Halt!", 905, 930, 66, "rot", mch - .3, ich - .05, rot=5)
        ox_, oy_ = OXF(t); t > flg - .1 and P.halo(ox_, oy_ - 300, 560, (255, 236, 190), .6 * ss(flg - .1, flg + .2, t)); P.burst(ox_, oy_ - 330, flg, 34, "star", 620, 1.1, 81, size=.8); P.burst(ox_, oy_ - 330, flg + .02, 26, "spark", 700, .9, 82)
        P.word("DU KANNST", 540, 272, 112, flg + .22, None, "cream", .02); P.word("FLIEGEN!", 540, 420, 196, flg + .34, None, "gold", .02)
        oxi()

    OPOS = [(0, (-120, 1330, .44)), (0, (165, 1175, .44), .95, "out"), (kein - .2, (890, 1175, .46), .5), (nur - .2, (905, 1175, .42), .4), (zwei - .35, (540, 1165, .40), .45, "back"),
            (s0["titan"] - .15, (930, 1175, .44), .5), (gr2 - .25, (510, 1165, .36), .5), (s0["luft"] - .15, (160, 1165, .48), .5), (bod - .3, (540, 1165, .38), .45, "back"),
            (s0["schwer"] - .15, (540, 1165, .40), .5), (wieg - .25, (905, 1165, .44), .5), (sos - .1, (545, 1165, .32), .45), (ox1 - .30, (540, 1120, .80), .45, "back"), (ox1 + .55, (540, 1010, .80), .9), (fas + .1, (560, 1070, .80), .9),
            (s0["studenten"] - .15, (390, 1172, .30), .5), (mit - .15, (930, 1165, .44), .5), (s0["flug"] - .15, (965, 1185, .32), .5), (mi3 - .2, (905, 1165, .42), .5), (heb - .1, (905, 1100, .42), .4), (gle, (890, 1165, .42), .6),
            (ox2 - .35, (260, 1185, .74), .45, "back"), (ox2 + .5, (480, 1185, .74), 1.2), (abh - .06, (560, 860, .74), .55, "out"), (abh + .5, (600, 930, .74), .5),
            (s0["haken"] - .15, (645, 1175, .34), .5), (dru - .35, (905, 1165, .44), .5), (abr - .2, (165, 1165, .44), .5), (s0["see"] - .15, (930, 1175, .42), .5), (met - .3, (540, 1175, .36), .45), (ox3 - .30, (560, 1185, .74), .45, "back"),
            (s0["drohne"] - .15, (160, 940, .40), .5), (dro - .2, (900, 1165, .44), .5), (sta - .25, (800, 1165, .44), .5), (ank - .1, (925, 1165, .42), .5), (s0["ende"] - .25, (540, 1190, .78), .45, "back"), (flg + .12, (540, 1050, .70), .55, "out"), (flg + .75, (540, 1100, .70), .6)]
    schritte = [ox2 + .25 + .27 * i for i in range(8) if ox2 + .25 + .27 * i < abh - .3]
    return dict(
        mood="playful", counter=None, theme=dict(hook="titan", titan="deep", luft="teal", schwer="rose", studenten="dusk", flug="titan", haken="cold", see="titan", drohne="space", ende="titan"), trans=dict(titan="zoom", luft="left", schwer="up", studenten="left", flug="right", haken="left", see="right", drohne="up", ende="left"),
        scenes=dict(hook=hook, titan=titan_, luft=luft, schwer=schwer, studenten=studenten, flug=flug, haken=haken, see=see, drohne=drohne, ende=ende),
        cam=[(0, (0, 0, 1.0)), (fluA - .2, (0, 0, 1.05), .5), (kein - .1, (0, 0, 1.0), .3), (tit, (0, 0, 1.04), 1.6), (gr2 - .2, (0, 0, 1.), .4), (vie, (0, 0, 1.05), 1.0), (s0["schwer"], (0, 0, 1.), .001), (k10, (0, 0, 1.04), .5), (ox1 - .3, (0, 0, 1.), .4), (k40, (0, 0, 1.05), .6), (s0["flug"], (0, 0, 1.), .001), (heb, (0, -20, 1.05), .6), (ox2 - .3, (0, 0, 1.), .4), (kal, (0, 0, 1.05), .4), (dru - .3, (0, 0, 1.), .3), (s0["see"], (0, 0, 1.), .001), (met, (0, 0, 1.04), 1.2), (ox3 - .3, (0, 0, 1.), .4), (dra, (0, 0, 1.04), .8), (sta - .2, (0, 0, 1.), .3)],
        blur=[(kein - .05, kein + .3), (nur - .2, nur + .1), (wie - .1, wie + .2), (gr2 - .2, gr2 + .1), (heb, heb + .4), (abh - .05, abh + .3), (abr - .2, abr + .2)],
        warp=[(.05, .5), (tit - .2, .5), (j28, 1.4)],
        shake=[(fli, 8), (mot + .06, 14), (zwei, 8), (tit + .02, 12), (sat + .05, 12), (mer - .1, 9), (vie + .4, 13), (sie, 11), (k10 + .04, 12), (eim - .1, 13), (k40 + .1, 12), (gfl, 14), (heb, 12), (abh, 16), (k179 + .75, 15), (nic, 12), (was + .12, 9), (bni - .2, 14), (dro - .1, 12), (j34 + .45, 13), (flg, 12)], rumble=[(kein, mot + .05, 5), (mit, k40, 4), (j28 - .1, ank, 4)],
        flash=[(fli, .08), (tit, .10), (gfl, .12), (abh, .12), (dro - .08, .10), (flg, .10)],
        oxi=dict(
            keys=[(0, "fly", J(yaw=22, pitch=-8, roll=18, legs="fly", fl=1.6, look=[20, 12])), (.95, "up", J(yaw=16, look=[22, 14])), (fluA - .1, "point", J(yaw=14, look=[20, 14])), (kein - .1, "shock", J(yaw=-14, look=[-22, 12])), (mot + .05, "hips", J(yaw=-12, look=[-20, 10], tilt=6)), (nur - .1, "sideL", J(yaw=-16, look=[-24, 4])), (wie - .1, "think", J(yaw=-6, look=[-6, 14], tilt=8)), (zwei - .1, "up", J(yaw=0, look=[0, 8])),
                  (s0["titan"] - .1, "pointL", J(yaw=-14, look=[-20, 14])), (tit, "up", J(yaw=-14, look=[-22, 10])), (sat, "shock", J(yaw=-12, look=[-20, 16])), (gr2 - .1, "sideL", J(yaw=-10, look=[-18, 12])), (mer - .1, "side", J(yaw=12, look=[18, 12])),
                  (s0["luft"] - .1, "side", J(yaw=16, look=[20, 6])), (luf, "shock", J(yaw=14, look=[20, 16])), (sti, "think", J(yaw=12, look=[18, 16], tilt=8)), (bod - .1, "sideL", J(yaw=-14, look=[-20, 12])), (vie, "point", J(yaw=16, look=[22, 14])), (uns, "shrug", J(yaw=-6, look=[-14, 10], tilt=-6)),
                  (s0["schwer"] - .1, "hold", J(yaw=6, look=[10, 8])), (kra, "shock", J(yaw=16, look=[22, 18])), (sie, "point", J(yaw=16, look=[20, 20])), (wieg - .1, "sideL", J(yaw=-14, look=[-22, 8])), (k70, "think", J(yaw=-14, look=[-20, 12], tilt=8)), (fue, "pointL", J(yaw=-14, look=[-20, 14])), (k10, "shock", J(yaw=-12, look=[-18, 16])), (sos, "sideL", J(yaw=-10, look=[-16, 8])), (eim - .2, "side", J(yaw=14, look=[20, 6])), (ox1 - .2, "up", J(yaw=6, roll=6, legs="fly", look=[6, 6])), (ox1 + .75, "shrug", J(yaw=-10, roll=-9, legs="fly", look=[-6, 4], tilt=6)), (fas, "up", J(yaw=8, roll=8, legs="fly", look=[4, 6])),
                  (s0["studenten"] - .1, "up", J(yaw=8, look=[10, 16])), (nac, "think", J(yaw=8, look=[10, 16], tilt=8)), (mit - .1, "pointL", J(yaw=-14, look=[-20, 14])), (k40, "shock", J(yaw=-14, look=[-22, 14])), (an2, "up", J(yaw=-14, look=[-20, 6])),
                  (s0["flug"] - .1, "fly", J(yaw=22, pitch=-8, roll=14, legs="fly", fl=1.6, look=[20, -6])), (mi3 - .1, "sideL", J(yaw=-16, look=[-22, 8])), (gfl, "shock", J(yaw=-16, look=[-22, 12])), (gut, "think", J(yaw=-14, look=[-18, 16], tilt=8)), (heb, "up", J(yaw=-14, look=[-20, 16])), (gle, "wave", J(yaw=-12, look=[-18, 16])), (ox2 - .2, "talk", J(yaw=26, look=[12, 2])), (ox2 + .4, "down", J(yaw=34, pitch=8, look=[8, 2])), (unda - .1, "hug", J(yaw=30, pitch=12, legs="tuck", look=[6, 2])), (abh - .06, "fly", J(yaw=16, pitch=-10, roll=16, legs="fly", fl=1.8, look=[6, 12])),
                  (s0["haken"] - .1, "shock", J(yaw=-12, look=[-18, 10])), (min_, "hug", J(yaw=8, look=[14, 14])), (kal, "shock", J(yaw=-12, look=[-20, 10])), (dru - .2, "think", J(yaw=-14, look=[-20, 12], tilt=8)), (nic, "hips", J(yaw=-14, look=[-18, 12])), (abr - .1, "side", J(yaw=14, look=[20, 10])), (hel - .05, "up", J(yaw=12, look=[10, 18])), (sau, "thumbs", J(yaw=14, look=[20, 12])),
                  (s0["see"] - .1, "pointL", J(yaw=-14, look=[-20, 12])), (nwa, "think", J(yaw=-14, look=[-20, 14], tilt=8)), (met - .1, "sideL", J(yaw=-14, look=[-22, 14])), (eth, "shock", J(yaw=-10, look=[-8, 16])), (ox3 - .2, "sideL", J(yaw=-16, look=[-20, 4])), (erg, "shock", J(yaw=-8, look=[-6, 6])), (dab - .1, "shrug", J(yaw=10, look=[8, 4], tilt=-8)), (bni - .1, "hips", J(yaw=0, look=[0, 6], tilt=5)),
                  (s0["drohne"] - .1, "salute", J(yaw=14, look=[18, 10])), (dro - .1, "shock", J(yaw=-14, look=[-20, 14])), (dra, "up", J(yaw=-14, look=[-20, 12])), (sta - .1, "wave", J(yaw=-14, look=[-22, 8])), (j28 + .3, "point", J(yaw=0, look=[4, 18])), (ank + .1, "sideL", J(yaw=-14, look=[-20, 14])), (j34 + .4, "up", J(yaw=-14, look=[-18, 10])),
                  (s0["ende"] - .1, "up", J(yaw=8, look=[8, 16])), (mch, "wave", J(yaw=10, look=[8, 12])), (ich - .05, "talk", J(yaw=-4, look=[0, 4])), (flg - .08, "up", J(yaw=0, legs="fly", fl=1.6, look=[0, 6])), (flg + .7, "fly", J(yaw=8, roll=8, legs="fly", fl=1.7, look=[0, 6]))],
            pos=OPOS,
            face=[(0, "joy"), (fluA, "wow"), (kein, "wow"), (mot + .1, "meh"), (nur, "happy"), (wie, "think"), (zwei, "joy"), (s0["titan"], "happy"), (tit, "wow"), (sat, "joy"), (gr2, "think"), (mer, "wow"), (s0["luft"], "happy"), (luf, "wow"), (sti, "think"), (bod, "happy"), (vie, "wow"), (uns, "joy"), (s0["schwer"], "happy"), (kra, "wow"), (sie, "joy"), (wieg, "think"), (fue, "happy"), (k10, "wow"), (eim, "joy"), (ox1 - .1, "joy"),
                  (s0["studenten"], "happy"), (nac, "think"), (mit, "happy"), (k40, "wow"), (s0["flug"], "joy"), (mi3, "happy"), (gfl, "wow"), (gut, "think"), (heb, "wow"), (gle, "love"), (ox2 - .1, "joy"), (abh, "joy"), (s0["haken"], "wow"), (min_, "sad"), (kal, "wow"), (dru, "think"), (nic, "happy"), (abr, "think"), (bhz, "happy"), (sau, "joy"), (s0["see"], "happy"), (see_, "love"), (nwa, "think"), (met, "wow"), (ox3 - .1, "wow"), (dab, "meh"), (s0["drohne"], "happy"), (dro, "wow"), (dra, "joy"), (sta, "happy"), (j28 + .3, "wow"), (j34 + .4, "joy"), (s0["ende"], "wow"), (ich, "happy"), (flg, "joy")],
            hops=[.95, fluA, mot + .1, zwei + .1, tit + .05, sat + .1, mer, vie + .4, sie + .05, k10 + .05, eim, k40 + .12, gfl + .05, heb + .05] + schritte + [k179 + .8, nic + .05, sau + .1, met, ox3 + .05, bni - .15, dro, dra + .1, j34 + .5, ox4 + .05, mch], spins=[(tri + .1, .6), (gle + .3, .7)], props=[["fluegel", ox2 - .35, s1["flug"] + .15], ["fluegel", flg - .06, T + 1]]),
        sfx=[(.02, "whoosh", .34), (.35, "sting", .20), (fli, "hit", .30), (fluA - .1, "whoosh", .28), (fluA, "sparkle", .30), (arm - .3, "pop", .26), (kein - .08, "rocket", .30), (mot + .05, "wrong", .30), (mot + .06, "hit", .32), (nur - .2, "whoosh", .30), (anl - .2, "pop", .28), (wie - .1, "whoosh", .28), (zwei - .44, "hit", .28), (zwei - .24, "hit", .28), (tri, "sparkle", .34),
             (tit - .25, "riser", .20), (tit, "impact", .42), (sat - .02, "hit", .34), (sat + .05, "correct", .26), (gro, "pop", .22), (gr2 - .15, "whoosh", .28), (mer - .2, "hit", .30), (w("titan", 0, "Planet"), "pop", .24),
             (eins, "hit", .26), (luf - .1, "sparkle", .34), (luf, "whoosh", .26), (sti, "pop", .28), (bod - .3, "whoosh", .26), (vie - .2, "riser", .24), (vie + .06, "impact", .40), (dic, "pop", .26), (uns - .1, "boing", .20),
             (zw2 - .25, "pop", .28), (zw2 + .12, "boing", .26), (zw2 + .85, "boing", .16), (kra - .1, "pop", .24), (sie - .05, "impact", .36), (wieg - .1, "whoosh", .26), (k70, "ding", .26), (fue - .1, "whoosh", .28), (k10 + .02, "correct", .32), (eim - .12, "impact", .38), (eim + .02, "pop", .24), (ox1 - .1, "oxi_blip", .24), (fas - .1, "sparkle", .28),
             (lei - .1, "pop", .28), (s0["studenten"] + .45, "tick_loop", .14, 1.6), (nac + .3, "ding", .34), (mit - .2, "whoosh", .28), (anz, "riser", .22), (k40 + .08, "impact", .38), (k40 + .12, "ding", .26), (an2 - .1, "pop", .26),
             (s0["flug"] + .1, "whoosh", .28), (bol - .2, "hit", .28), (bol + .3, "sparkle", .28), (mi3 - .2, "whoosh", .26), (dre - .1, "pop", .28), (gfl - .02, "impact", .42), (gfl + .05, "sparkle", .30), (gut - .1, "tick_loop", .16, .7), (k20 + .1, "correct", .30), (heb - .05, "whoosh", .42), (heb, "impact", .34), (gle - .1, "sparkle", .26), (ox2 - .25, "whoosh", .24), (abh - .1, "whoosh", .42), (abh, "impact", .44), (abh + .1, "sparkle", .32),
             (min_ - .3, "riser", .28), (k179 + .74, "impact", .40), (kal, "sparkle", .30), (dru - .3, "whoosh", .28), (nic, "wrong", .28), (nic + .02, "hit", .30), (abr - .2, "whoosh", .28), (bhz, "rocket", .16), (hel - .08, "pop", .32), (sau - .08, "pop", .32), (sau + .25, "correct", .28),
             (s0["see"] + .2, "whoosh", .24), (see_ - .1, "pop", .28), (was + .12, "wrong", .26), (fls - .1, "whoosh", .24), (met - .2, "boing", .24), (met, "ding", .26), (eth - .2, "boing", .24), (eth, "ding", .26), (ox3 - .1, "oxi_blip", .22), (ox3 + .15, "hit", .28), (erg - .08, "impact", .32), (dab - .4, "boing", .22), (bni - .22, "impact", .42),
             (nas - .08, "radio", .18), (dro - .2, "riser", .20), (dro - .08, "impact", .40), (dra - .05, "sparkle", .34), (dra + .3, "hit", .26), (sta - .2, "whoosh", .26), (j28 - .1, "rocket", .36), (j28 + .75, "pop", .24), (ank - .1, "whoosh", .28), (j34 - .05, "ding", .30), (j34 + .45, "impact", .42),
             (ox4 - .1, "oxi_blip", .22), (mch - .3, "pop", .28), (flg - .1, "whoosh", .34), (flg, "impact", .40), (flg + .05, "sparkle", .36), (flg + .35, "hit", .24)])
