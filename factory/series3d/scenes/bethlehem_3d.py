"""Der Stern von Bethlehem (22.12.2026): Krimi mit zwei Verdaechtigen, im 3D-Look. Umbau von «bethlehem» mit neuem Text.
Planetenbahnen 7 v. Chr. sind echt berechnet (ephem, 1. Feb. bis 7. Jan., alle 10 Tage: Laenge, Breite in Grad)."""
import math, cv2, numpy as np
import bausteine
from stage3d import ss, back, eout, ein, lerp, track, cl, prop
sn, cs = math.sin, math.cos
JU = [(-6.23, -1.14), (-3.84, -1.13), (-1.43, -1.12), (0.98, -1.11), (3.37, -1.11), (5.72, -1.12), (8.01, -1.12), (10.21, -1.14), (12.31, -1.15), (14.29, -1.17), (16.11, -1.2), (17.76, -1.23), (19.21, -1.26), (20.43, -1.3), (21.39, -1.35), (22.06, -1.39), (22.42, -1.44), (22.47, -1.49), (22.18, -1.55), (21.57, -1.59), (20.67, -1.63), (19.54, -1.66), (18.25, -1.68), (16.9, -1.69), (15.6, -1.68), (14.44, -1.66), (13.5, -1.63), (12.86, -1.59), (12.55, -1.54), (12.58, -1.49), (12.96, -1.43), (13.67, -1.38), (14.68, -1.32), (15.96, -1.27), (17.48, -1.22)]
SA = [(5.93, -2.09), (7.12, -2.07), (8.36, -2.06), (9.63, -2.06), (10.89, -2.06), (12.14, -2.07), (13.36, -2.08), (14.53, -2.09), (15.62, -2.12), (16.64, -2.14), (17.55, -2.17), (18.35, -2.21), (19.01, -2.25), (19.53, -2.29), (19.89, -2.34), (20.08, -2.39), (20.1, -2.43), (19.94, -2.48), (19.62, -2.53), (19.15, -2.57), (18.54, -2.6), (17.83, -2.63), (17.06, -2.65), (16.27, -2.66), (15.49, -2.66), (14.78, -2.64), (14.17, -2.62), (13.7, -2.59), (13.39, -2.56), (13.26, -2.52), (13.31, -2.48), (13.55, -2.43), (13.96, -2.39), (14.55, -2.35), (15.28, -2.31)]
def bahn_xy(B, d):     # Tag seit 1. Feb. -> Bild (Osten links, Hoehenunterschied 4-fach verstaerkt)
    q = min(max(d / 10, 0), len(B) - 1.001); i = int(q); a, b = B[i], B[i + 1]; return 560 - (lerp(a[0], b[0], q - i) - 15.5) * 55, 690 - (lerp(a[1], b[1], q - i) + 1.9) * 180
JSUN, SSUN = (-38, 24), (-38, 24)

def direct(V):
    w = V.wt; s0 = {c["key"]: c["start"] for c in V.scenes}; s1 = {c["key"]: c["end"] for c in V.scenes}; T = V.dur; J = lambda **k: k
    kein, stern, ox1 = w("hook", 0, "kein"), w("hook", 0, "kein") + .22, V.lt("hook", 1)
    verd, n1, tref, joh, rech, vier, zur, jup, sat, sieb, vchr = w("kepler", 0, "Verdächtiger"), w("kepler", 0, "1"), w("kepler", 0, "Planetentreffen"), w("kepler", 0, "Johannes"), w("kepler", 0, "rechnet"), w("kepler", 0, "400"), w("kepler", 0, "zurück"), w("kepler", 0, "Jupiter"), w("kepler", 0, "Saturn"), w("kepler", 0, "7"), w("kepler", 0, "Christus")
    drei, zieh, vorb, nur, voll, denn, erde, ueb, uns, rueck = w("dreimal", 0, "dreimal"), w("dreimal", 0, "ziehen"), w("dreimal", 0, "vorbei"), w("dreimal", 0, "nur"), w("dreimal", 0, "Vollmonde"), V.lt("dreimal", 1), w("dreimal", 1, "Erde"), w("dreimal", 1, "überholt"), w("dreimal", 1, "uns"), w("dreimal", 1, "rückwärts")
    ox2, si2, genau, jes, paar, frue, kal = V.lt("jahr", 0), w("jahr", 0, "7"), V.lt("jahr", 1), w("jahr", 1, "Jesus"), w("jahr", 1, "paar"), w("jahr", 1, "früher"), w("jahr", 1, "Kalender")
    v2, n2, kom, fuenf, chi, bes, siebz, tage, oder, nova, plz, zehn, hell, ox3 = w("komet", 0, "Verdächtiger"), w("komet", 0, "2"), w("komet", 0, "Komet"), w("komet", 0, "5"), w("komet", 0, "Chinas"), w("komet", 0, "Besenstern"), w("komet", 0, "70"), w("komet", 0, "Tage"), V.lt("komet", 1), w("komet", 1, "Nova"), w("komet", 1, "plötzlich"), w("komet", 1, "10'000mal"), w("komet", 1, "heller"), V.lt("komet", 2)
    pl3, ko3, no3, ver = w("komet", 2, "Planeten"), w("komet", 2, "Komet"), w("komet", 2, "Nova"), w("komet", 2, "verwirrt")
    tr2, j20, selb, jup2, sat2, nah, fast, y400 = w("y2020", 0, "Planetentreffen"), w("y2020", 0, "2020"), w("y2020", 0, "selbst"), w("y2020", 0, "Jupiter"), w("y2020", 0, "Saturn"), w("y2020", 0, "nah"), w("y2020", 0, "fast"), w("y2020", 0, "400")
    spur, off, aber, heil, oben, sat3, frueh, neun, jup3, ox4, froh, weih = w("heute", 0, "Spur"), w("heute", 0, "offen"), V.lt("heute", 1), w("heute", 1, "Heiligabend"), w("heute", 1, "oben"), w("heute", 1, "Saturn"), w("heute", 1, "frühen"), w("heute", 1, "9"), w("heute", 1, "Jupiter"), V.lt("heute", 2), w("heute", 2, "Frohe"), w("heute", 2, "Weihnachten")
    CX = 1500

    def jupiter(P, x, y, R, mood=None, a=1., **k): P.planet("jupiter", x, y, R, lon=P.t * 22, lat=4, sun=JSUN, glow=(255, 190, 130), a=a, **k); mood and P.eyes(x, y, R, mood, P.t, a=a)
    def saturn(P, x, y, R, mood=None, a=1., **k): P.planet("saturn", x, y, R, lon=P.t * 18, lat=13, sun=SSUN, glow=(255, 220, 150), a=a, **k); mood and P.eyes(x, y, R * .95, mood, P.t, a=a)
    def punkt(P, x, y, r, col, a=1.):     # heller Lichtpunkt am Himmel
        q = 1 + .08 * sn(P.t * 7 + x); P.halo(x, y, r * 7 * q, col, .85 * a); P.halo(x, y, r * 2.6, (255, 255, 255), a); X, Y, z = P.xy(x, y); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(r * z * 16), (255, 255, 255), -1, cv2.LINE_AA, 4) if a > .5 else None
    def verdacht(P, nr, t0, t1):          # Steckbrief-Zeile oben
        P.tag("VERDÄCHTIGER", 440, 275, 66, "rot", t0 - .12, t1, rot=-2 + sn(P.t * 2)); P.word(nr, 850, 275, 210, t0 + .45, t1, "gold", 0, "pop")
    def suchlicht(P, t0, x, y):           # zwei wandernde Lichtkegel
        a = ss(t0, t0 + .4, P.t)
        for s in (-1, 1):
            b = sn(P.t * 1.7 + s) * .10; X0, Y0 = 540 + s * 560, 1240; dx, dy = x - X0 + 700 * b, y - Y0; L = math.hypot(dx, dy) * 1.25; ux, uy = dx / math.hypot(dx, dy), dy / math.hypot(dx, dy); p = [(X0 - uy * 24, Y0 + ux * 24), (X0 + ux * L - uy * 170, Y0 + uy * L + ux * 170), (X0 + ux * L + uy * 170, Y0 + uy * L - ux * 170), (X0 + uy * 24, Y0 - ux * 24)]; M = np.zeros((480, 270, 3), np.uint8); cv2.fillPoly(M, [np.int32(np.array([P.xy(*q)[:2] for q in p]) / 4 * 16)], (90, 105, 125), cv2.LINE_AA, 4); M = cv2.resize(cv2.GaussianBlur(M, (0, 0), 5), (1080, 1920)); cv2.add(P.img, cv2.convertScaleAbs(M, alpha=.55 * a), P.img)

    # ------------------------------------------------ Hook: Bethlehem, Stern, Karawane -> KEIN STERN?
    def hook(P, t, oxi):
        weg = ein((t - ox1 + .2) / .45, 2); sy = 505 + 8 * sn(t * 1.6)
        P.strahlen(560, sy, 620, (255, 205, 110), 14, .50 * (1 - ss(stern, stern + .2, t)), 6)
        if t < stern + .06: P.trail([(560, sy + 560), (560, sy + 330), (560, sy + 90)], (110, 200, 255), 26, .55); j = 9 * sn(t * 75) * ss(kein - .3, kein, t); P.halo(560, sy, 430, (255, 210, 120), .85); P.p("stern8", 560 + j, sy, .80 * (1 + .03 * sn(t * 5)), None, fps=22, sh=0)
        P.burst(560, sy, stern + .04, 70, "spark", 760, 1., 3); P.burst(560, sy, stern + .04, 18, "star", 640, 1.1, 4)
        if t > stern: P.word("?", 560, 470, 340, stern - .02, ox1 - .1, "gold", 0, "pop", wave=12)
        weg < .7 and P.p("bethlehem", 575, 925 + 1600 * weg, .90, None, sh=.3)
        for i, (nm, d, sc) in enumerate((("kamel", 0., .40), ("weiser_walk", 185., .37), ("koenig_walk", 320., .37))):
            x = lerp(-150, 560, eout(t / 6.5, 1.4)) - d; weg < .7 and P.p(nm, x + 130, 1128 + 1600 * weg - 20 * ss(150, 420, x), sc, None, anchor="foot", fps=26, phase=i * .3, sh=.3)
        P.word("BETHLEHEM", 540, 235, 150, -.6, kein - .15, "cream", .03, shine=.7); P.word("KEIN STERN?", 540, 235, 150, kein - .08, ox1 + .1, "rot", .02, "pop")
        if t > ox1 - .1:
            for i, (nm, x, y, sc) in enumerate((("fragezeichen", 230, 470, .8), ("fragezeichen", 520, 330, 1.05), ("fragezeichen", 830, 480, .75))): P.p(nm, x, y + 14 * sn(t * 3 + i), sc, ox1 + .05 + i * .22, None, fps=24, phase=i * .4, inn="drop")
        oxi()

    # ------------------------------------------------ Kepler: Verdaechtiger 1, Planetentreffen, Zeitreise ins Jahr 7 v. Chr.
    def kepler(P, t, oxi):
        s = s0["kepler"]
        if t < joh + .5:
            verdacht(P, "1", verd, joh - .25); suchlicht(P, s + .1, 540, 690); e = back((t - tref + .22) / .55, 1.3)
            if t > tref - .25:
                x = 330 * (1 - e) * 2.2; a = t > tref + .45; jupiter(P, 345 - x, 720 + 8 * sn(t * 2), 165, "wow" if a else "happy"); saturn(P, 740 + x, 690 + 8 * sn(t * 2 + 1), 112, "wow" if a else "happy")
            else: P.word("?", 540, 720, 420, n1 + .05, tref - .3, "cream", 0, "pop", wave=12)
            P.burst(560, 700, tref + .22, 44, "spark", 620, .8, 5); P.burst(560, 700, tref + .22, 10, "star", 520, 1., 6, size=.8); P.tag("PLANETENTREFFEN", 625, 1000, 62, "orange", tref + .15, joh - .25)
        X = CX + 540
        if t > joh - .5:
            P.halo(X, 780, 640, (150, 160, 255), .28); P.p("cabin", X - 190, 1105, .60, None, sh=.3) if False else None
            P.p("boden_metall", X - 60, 1082, .82, joh - .45, None, sh=.3); P.p("armillar", X + 190, 1050, .82, joh - .15, anchor="foot", fps=16, inn="drop"); P.p("kepler_think" if t < zur + .3 else "kepler_point" if t < sieb else "kepler_cheer", X - 210, 1055, .92, None, anchor="foot", sh=.3)
            P.tag("Johannes Kepler", X - 60, 1138, 44, "blau", joh + .1)
            if t < zur + .05: P.tag("vor 400 Jahren", X, 320, 72, "lila", vier - .15, zur - .15)
            else:
                k = ss(zur, jup - .1, t); v = int(round(lerp(1606, -7, k)))
                if t < sieb - .12: P.count(str(abs(v)), X, 300, 250, zur, sieb - .15, "gold"); P.label("n. Chr." if v > 0 else "v. Chr.", X, 440, 64, (255, 232, 200), zur + .1, sieb - .25)
                P.word("7 v. Chr.", X, 300, 220, sieb - .08, None, "gold", .03, "pop"); P.burst(X, 320, sieb, 40, "spark", 620, .8, 8)
            if t > jup - .15: jupiter(P, X - 10 + 400 * (1 - eout((t - jup + .15) / .5)) * -1, 592 + 6 * sn(t * 2), 88, "happy")
            if t > sat - .15: saturn(P, X + 250 + 400 * (1 - eout((t - sat + .15) / .5)), 580 + 6 * sn(t * 2 + 1), 62, "happy"); P.burst(X + 110, 585, sat + .3, 20, "star", 420, 1., 9, size=.7)
        oxi()

    # ------------------------------------------------ Dreimal: echte Bahnen am Himmel, zwei Vollmonde, Ueberholen auf der Innenbahn
    def dreimal(P, t, oxi):
        s = s0["dreimal"]
        if t < denn + .4:
            z = ss(nur - .2, nur + .25, t); d = lerp(62, 338, ss(s + .25, vorb + .35, t)); off = -1300 * ein((t - nur + .2) / .4, 2)
            if z < 1:
                for B, c in ((JU, (90, 170, 255)), (SA, (120, 220, 255))): P.trail([(bahn_xy(B, q)[0] + off, bahn_xy(B, q)[1]) for q in np.linspace(62, d, 90)], c, 9, .95)
                (x, y), (u, v) = bahn_xy(JU, d), bahn_xy(SA, d); P.word("3x", 540, 300, 250, drei - .08, nur - .2, "gold", 0, "pop")
                for i, (dd, mo) in enumerate(((117, "Mai"), (242, "Oktober"), (307, "Dezember"))):
                    ti = next((s + .25 + q / 200 * (vorb + .1 - s) for q in range(201) if lerp(62, 338, ss(s + .25, vorb + .35, s + .25 + q / 200 * (vorb + .1 - s))) > dd), vorb); a, b = bahn_xy(JU, dd), bahn_xy(SA, dd); mx, my = (a[0] + b[0]) / 2 + off, (a[1] + b[1]) / 2
                    if t > ti: P.halo(mx, my, 150, (255, 230, 150), .8 * math.exp(-(t - ti) * 2) + .15); P.tag(mo, (350, 590, 850)[i] + off, 985 + (i % 2) * 85, 50, ("orange", "blau", "gruen")[i], ti); P.trail([((350, 590, 850)[i] + off, 940 + (i % 2) * 85), (mx, my + 60)], (190, 190, 200), 5, .8); P.burst(mx, my, ti, 22, "spark", 330, .7, 20 + i)
                saturn(P, u + off, v, 50); jupiter(P, x + off, y, 60)
            if z > 0:
                q = 1300 * (1 - eout((t - nur + .15) / .45)) - 1300 * ein((t - denn + .15) / .35, 2); jupiter(P, 120 + q, 690, 62, "happy"); saturn(P, 960 + q, 690, 46, "happy")
                for i, x in enumerate((358, 712)): k = back((t - voll + .25 - i * .22) / .4, 1.6); P.planet("moon", x + q, 690, max(1.6, 168 * k), lon=t * 5 + i * 40, lat=5, sun=(-20, 14), glow=(210, 220, 255)) if t > voll - .25 + i * .22 else None; P.burst(x + q, 690, voll - .1 + i * .22, 18, "spark", 330, .6, 24 + i)
                P.dim(150 + q, 930 + q, 940, nur + .15); P.word("2 VOLLMONDE", 540 + q, 330, 150, voll - .1, denn - .05, "cream", .02, "pop"); P.label("Abstand am Himmel: rund 1 Grad", 610 + q, 1030, 44, (255, 226, 180), voll + .2, denn - .1)
        if t > denn - .25:
            q = 1300 * (1 - eout((t - denn + .2) / .5)); k = cl((t - erde + .1) / (rueck + .35 - erde)); sx, sy = 540 + q, 1010; aE, aJ = math.radians(lerp(-152, -28, k)), math.radians(lerp(-95.2, -84.8, k)); E_ = (sx + 215 * cs(aE), sy + 215 * sn(aE)); G = (sx + 500 * cs(aJ), sy + 500 * sn(aJ)); f = (G[1] - 290) / max(40, E_[1] - G[1]) * 1.0; f = min(f, 1.1); S_ = (G[0] + (G[0] - E_[0]) * f, 290)
            for R_ in (215, 500): P.trail([(sx + R_ * cs(b), sy + R_ * sn(b)) for b in np.linspace(math.radians(-172), math.radians(-8), 60)], (170, 120, 95), 6, .9)
            P.sonne(sx, sy, 78); xs = [(G2[0] + (G2[0] - E2[0]) * min((G2[1] - 290) / max(40, E2[1] - G2[1]), 1.1), 290) for kk in np.linspace(0, k, 26) for aa, bb in ((math.radians(lerp(-152, -28, kk)), math.radians(lerp(-95.2, -84.8, kk))),) for E2 in ((sx + 215 * cs(aa), sy + 215 * sn(aa)),) for G2 in ((sx + 500 * cs(bb), sy + 500 * sn(bb)),)]
            if t > uns - .3: P.trail(xs, (70, 130, 255), 14, 1)
            P.trail([E_, G, S_], (120, 235, 255), 7, ss(uns - .4, uns - .1, t)); P.trail([(sx + 215 * cs(b), sy + 215 * sn(b)) for b in np.linspace(max(math.radians(-172), aE - .7), aE, 14)], (255, 190, 90), 18)
            jupiter(P, G[0], G[1], 78, "happy" if t < rueck - .3 else "wow"); P.planet("earth", E_[0], E_[1], 58, lon=t * 60, lat=10, sun=(-38, 24), glow=(110, 180, 255)); P.eyes(E_[0], E_[1], 58, "happy", t)
            punkt(P, S_[0], S_[1], 11, (255, 200, 130), ss(uns - .3, uns, t)); P.tag("so sehen wir ihn", 300 + q, 390, 44, "dunkel", uns, None); P.tag("innen schneller!", 800 + q, 815, 46, "gruen", ueb - .1, rueck - .5) if t < rueck else None
            P.p("pfeil", 800 + q, 392, .34, rueck - .35, None, flip=True, fps=0); P.word("RÜCKWÄRTS", 610 + q, 705, 128, rueck - .10, None, "gold", .02, "pop")
        oxi()

    # ------------------------------------------------ Jahr: 7 VOR Christus?! -> Jesus kam wohl frueher zur Welt
    def jahr(P, t, oxi):
        s = s0["jahr"]
        if t < genau + .1:
            o = -1300 * ein((t - genau + .2) / .3, 2); P.p("kalender", 720 + o, 760, .78, s + .05, inn="drop", fps=24); P.word("7 VOR", 670 + o, 300, 215, si2 - .06, None, "gold", .02, "pop"); P.word("CHRISTUS?!", 640 + o, 465, 140, w("jahr", 0, "Christus") - .05, None, "cream", .015, "pop"); P.burst(700 + o, 320, si2, 30, "spark", 560, .8, 30)
        if t > genau - .1:
            y = 1010; q = eout((t - genau) / .5); P.trail([(70, y), (70 + 940 * q, y)], (150, 120, 105), 10); xs = 300; xk = 850
            P.halo(xs, 800, 420, (255, 200, 110), .75 * ss(jes - .1, jes + .3, t)); P.strahlen(xs, 760, 420, (255, 205, 120), 12, .45 * ss(jes, jes + .4, t), 6); P.p("stall", xs, y - 8, .60, jes - .12, anchor="foot", inn="drop"); P.p("stern8", xs, 440 + 8 * sn(t * 2), .32, jes + .25, fps=22, sh=0); P.burst(xs, 700, jes + .2, 26, "star", 460, 1.1, 31, size=.7)
            P.tag("etwa 7 bis 4 v. Chr.", xs - 20, y + 74, 42, "orange", jes + .35); P.p("kalender", xk, 830, .50, kal - .5, inn="drop", fps=24); P.tag("Jahr 1", xk, y + 74, 46, "blau", kal - .3)
            P.word("FRÜHER!", 620, 300, 175, frue - .10, None, "gold", .02, "pop"); P.dim(440, 740, 640, frue + .05) if t > frue else None; P.label("ein paar Jahre", 590, 580, 46, (255, 232, 200), frue + .15)
        oxi()

    # ------------------------------------------------ Komet: Verdaechtiger 2, China 5 v. Chr., Besenstern; Nova; Oxi verwirrt
    def komet(P, t, oxi):
        s = s0["komet"]; X = CX + 540
        if t < fuenf + .3:
            verdacht(P, "2", v2, fuenf - .25); suchlicht(P, s + .1, 540, 690); k = (t - kom + .30) / 1.0
            if k > 0: x, y = lerp(1500, 420, eout(k, 2.2)), lerp(330, 780, eout(k, 2.2)); P.komet(x, y + 8 * sn(t * 3), 96, -32); P.eyes(x, y + 8 * sn(t * 3), 100, "happy", t); P.tag("KOMET", 640, 1010, 80, "blau", kom + .15, fuenf - .25)
            else: P.word("?", 540, 720, 420, n2 + .05, kom - .35, "cream", 0, "pop", wave=12)
        if fuenf - .5 < t < oder + .3:
            o = -1300 * ein((t - oder + .2) / .4, 2); P.halo(X + o, 760, 620, (120, 220, 220), .25); P.p("boden_wiese", X - 235 + o, 1125, .50, fuenf - .4, sh=.3); P.p("astronom_cn_shock" if bes - .1 < t < siebz - .2 else "astronom_cn_point", X - 245 + o, 1092, .92, None, anchor="foot", sh=.3); P.tag("China, 5 v. Chr.", X - 200 + o, 300, 60, "gruen", fuenf - .1, bes - .2)
            if t < bes + .2: P.p("schriftrolle", X + 230 + o, 770, .78, w("komet", 0, "notieren") - .15, bes - .12, fps=24, inn="drop")
            if t > bes - .15:
                b = back((t - bes + .12) / .5, 1.5); r = 48 + 5 * sn(t * 2.4); x, y = X + 150 + o, 640; c, s_ = cs(math.radians(r - 90)), sn(math.radians(r - 90)); P.halo(x, y, 420 * b, (150, 210, 255), .6); P.komet(x - 330 * c * .55, y - 330 * s_ * .55 + 60, 40 * max(.05, b), -42 + 5 * sn(t * 2.4), .75, L=16.); P.p("besen", x, y, .98 * max(.01, b), None, rot=r + 180, fps=20, sh=.3); P.burst(x, y, bes + .05, 36, "spark", 560, .9, 33)
                P.word("BESENSTERN", X - 0 + o, 285, 145, bes - .05, siebz - .12, "cream", .015, "pop"); v = int(lerp(1, 70, eout((t - siebz + .12) / .55))); P.count(f"{v}+", X - 130 + o, 285, 230, siebz - .12, None, "gold"); P.word("Tage", X + 245 + o, 300, 120, tage - .08, None, "cream", .02, "pop")
        if oder - .3 < t < ox3 + .16:
            q = 1300 * (1 - eout((t - oder + .2) / .45)) - 1700 * max(0, (t - ox3 + .26) / .42) ** 2; x, y = X + q, 700; e = t - plz - .12; P.word("NOVA?", x, 300, 210, nova - .12, zehn - .15, "gold", .03, "pop")
            for i, (a, b, r) in enumerate(((-330, -160, 5), (290, -230, 6), (-210, 220, 5), (350, 170, 7), (-390, 60, 4), (120, 330, 5))): punkt(P, x + a, y + b, r, (190, 210, 255), .8)
            if e < 0: punkt(P, x, y, 7 + 2 * ss(-1.2, 0, e) * abs(sn(t * 14)), (255, 210, 160)); P.trail([(x + 75 * cs(b), y + 75 * sn(b)) for b in np.linspace(0, 6.4, 40)], (120, 220, 255), 7, ss(w("komet", 1, "Stern") - .2, w("komet", 1, "Stern") + .1, t))
            else: P.halo(x, y, 700, (255, 225, 170), .9 * math.exp(-e * .8)); P.strahlen(x, y, 620, (255, 220, 150), 16, .8 * math.exp(-e * .4), 14); P.ablauf("nova", x, y, 1.15, plz + .12, fps=17); P.halo(x, y, 210, (255, 255, 240), .95); P.burst(x, y, plz + .12, 80, "spark", 900, 1.2, 34)
            v = int(round(10000 * eout((t - zehn + .1) / .75, 2.2), -1)); P.count(f"{v // 1000}'{v % 1000:03d}x" if v >= 1000 else f"{v}x", x, 285, 230, zehn - .1, None, "gold"); P.word("HELLER", x, 1040, 150, hell - .08, None, "cream", .02, "pop")
        if t > ox3 - .2:
            y0 = 560; P.halo(X, 700, 560, (170, 130, 255), .35); W_ = max(0, t - ver + .2)
            for i, tt in enumerate((pl3, ko3, no3)):
                k = back((t - tt + .10) / .4, 1.8) if t > tt - .1 else 0
                if k <= 0: continue
                a = -math.pi / 2 + (i - 1) * 1.02 + W_ * 2.4; x, y = X - 20 + 350 * cs(a), 770 + 390 * sn(a) * (1 if W_ == 0 else .82)
                if i == 0: jupiter(P, x - 40, y, 84 * k); saturn(P, x + 78, y - 34, 44 * k)
                elif i == 1: P.komet(x - 30, y + 30, 46 * k, -40, L=6.)
                else: P.halo(x, y, 170 * k, (255, 220, 150), .9); P.p("nova", x, y, .42 * k, None, frame=8 + int(t * 9) % 6, sh=0)
                P.burst(x, y, tt, 18, "spark", 280, .6, 36 + i)
            for i, (dx, dy) in enumerate(((-390, 480), (400, 470), (-380, 900))): P.word("?", X + dx, dy, 170, ver - .1 + i * .12, None, "gold", 0, "pop", wave=14)
        oxi()

    # ------------------------------------------------ 2020: Kinder am Fernrohr, zwei Punkte neben dem Vollmond (echtes Groessenverhaeltnis)
    def y2020(P, t, oxi):
        s = s0["y2020"]; X = CX + 540
        if t < nah + .1:
            P.p("boden_schnee", 540, 1080, .98, s + .02, sh=.3); P.p("telescope", 610, 1035, .60, s + .12, anchor="foot", fps=0, inn="drop"); P.p("junge_point" if t < jup2 - .1 else "junge_cheer", 345, 1050, .62, None, anchor="foot", sh=.3); P.p("maedchen_point" if t < jup2 - .1 else "maedchen_cheer", 830, 1050, .60, None, anchor="foot", phase=.4, sh=.3, flip=True)
            P.tag("21. Dezember 2020", 540, 280, 66, "rot", j20 - .12, jup2 - .1); a = ss(tr2 - .2, tr2 + .2, t); punkt(P, 500, 545, 10, (255, 190, 120), a); punkt(P, 590, 480, 7, (255, 230, 170), a); P.halo(545, 512, 330, (255, 220, 160), .35 * a)
            P.label("Jupiter", 350, 560, 60, (255, 214, 150), jup2 - .1); P.label("Saturn", 735, 465, 60, (255, 236, 190), sat2 - .1); P.burst(500, 545, jup2, 14, "spark", 220, .6, 40); P.burst(590, 480, sat2, 14, "spark", 220, .6, 41)
        if t > nah - .5:
            k = back((t - nah + .35) / .6, 1.1); P.planet("moon", X, 762, 296 * max(.02, k), lon=20 + t * 3, lat=4, sun=(-14, 10), glow=(200, 215, 255), a=.92); P.tag("Vollmond zum Vergleich", X, 1125, 44, "dunkel", nah + .1)
            x, y = X - 62, 740; P.halo(X, 740, 210, (30, 24, 60), 0); punkt(P, x, y + 12, 13, (255, 180, 100)); punkt(P, x + 126, y - 12, 9, (255, 225, 150)); P.dim(x, x + 126, 830, nah + .25, th=.55); P.word("SO NAH!", X, 285, 200, nah - .1, y400 - .5, "cream", .02, "pop")
            v = int(lerp(1, 397, eout((t - y400 + .35) / .8))); P.count(str(v), X - 0, 270, 240, y400 - .35, None, "gold"); P.label("Jahre lang nie so nah", X, 408, 52, (255, 232, 200), y400 + .1)
        oxi()

    # ------------------------------------------------ Heute: Spuren offen -> Heiligabend: Saturn und Jupiter am echten Himmel
    def heute(P, t, oxi):
        s = s0["heute"]; X = CX + 540
        if t < aber + .3:
            for i, (x, n, f) in enumerate(((225, "1", "orange"), (540, "2", "blau"), (855, "2b", "lila"))): P.p("podium", x, 1110, .56, s + .02 + i * .10, anchor="foot", inn="drop")
            yy = 690; jupiter(P, 190, yy, 74 * eout((t - s - .3) / .3)); saturn(P, 292, yy - 60, 40 * eout((t - s - .3) / .3)); P.komet(515, yy + 20, 52 * max(.03, eout((t - s - .4) / .3)), -58, L=5.); P.halo(855, yy, 200, (255, 220, 150), .9); P.p("nova", 855, yy, .5, s + .5, frame=8 + int(t * 9) % 6, sh=0)
            [P.word("?", x, 445 + 10 * sn(t * 3 + i), 170, spur - .1 + i * .14, None, "gold", 0, "pop", wave=6) for i, x in enumerate((225, 540, 855))]; P.stempel("NOCH OFFEN", 540, 280, off - .12, farbe="rot", sz=92, rot=-5)
        if t > aber - .4:
            P.trail([(X + 900 * cs(b), 1010 - 560 * sn(b)) for b in np.linspace(.62, 2.52, 60)], (120, 70, 60), 5, .6)
            P.p("boden_schnee", X, 1085, 1.0, None, sh=.3); P.p("haus", X - 150, 1040, .60, None, anchor="foot", fps=0, sh=.3); P.p("tannenbaum", X + 175, 1050, .72, None, anchor="foot", fps=20, sh=.3); P.p("schneemann", X + 20, 1090, .40, None, anchor="foot", fps=20, sh=.3)
            R = np.random.default_rng(8)
            for i in range(46): x0, v, r = R.uniform(-560, 560), R.uniform(60, 150), R.uniform(2, 6); y = (R.uniform(0, 1100) + t * v) % 1130 + 120; XX, YY, z = P.xy(X + x0 + 24 * sn(t * 1.2 + i), y); cv2.circle(P.img, (int(XX * 16), int(YY * 16)), int(r * z * 16), (255, 250, 244), -1, cv2.LINE_AA, 4)
            P.word("HEILIGABEND", X, 270, 140, heil - .12, sat3 - .15, "cream", .02, "pop"); g = "love" if t > ox4 else "happy"
            if t > sat3 - .3: k = eout((t - sat3 + .3) / .9); x, y = lerp(X - 420, X - 215, k), lerp(1000, 520, k) + 95 * ss(froh - .15, froh + .2, t); saturn(P, x, y + 6 * sn(t * 2), 78, g); P.tag("Saturn: früher Abend", X - 258, 662, 39, "orange", frueh - .3, froh - .1); P.burst(X - 215, 520, sat3 + .5, 18, "star", 330, 1., 44, size=.6)
            if t > jup3 - .5: k = eout((t - jup3 + .4) / 1.1); x, y = lerp(X + 620, X + 245, k), lerp(1050, 470, k) + 130 * ss(froh - .15, froh + .2, t); jupiter(P, x, y + 6 * sn(t * 2 + 1), 100, g); P.tag("Jupiter: ab 21 Uhr", X + 252, 632, 39, "blau", jup3 + .1, froh - .1); P.burst(X + 245, 470, jup3 + .6, 18, "star", 330, 1., 45, size=.6)
            P.burst(X, 480, ox4 + .1, 14, "heart", 460, 1.2, 46, g=-60)
            P.word("FROHE", X, 240, 150, froh - .08, None, "gold", .02, "pop"); P.word("WEIHNACHTEN!", X, 390, 122, weih - .08, None, "gold", .015, "pop"); P.burst(X, 500, weih + .05, 80, "confetti", 820, 1.8, 47, g=520); P.p("stern8", X + 175, 640, .16, weih, fps=22, sh=0)
        oxi()

    fly = J(yaw=34, roll=16, legs="fly", fl=1.4, look=[18, 4]); cut = lambda k: (s0[k], (0, 0, 1.0), .001)
    return dict(
        counter=None, mood="mysterious", theme=dict(hook="space", kepler="deep", dreimal="cold", jahr="dusk", komet="teal", y2020="space", heute="deep"),
        trans=dict(kepler="up", dreimal="zoom", jahr="left", komet="zoom", y2020="up", heute="left"), scenes=dict(hook=hook, kepler=kepler, dreimal=dreimal, jahr=jahr, komet=komet, y2020=y2020, heute=heute),
        cam=[(0, (0, 20, 1.06)), (.05, (0, 0, 1.0), 1.6), (kein - .1, (0, -20, 1.05), .4), (ox1 - .15, (0, 0, 1.0), .4), cut("kepler"), (tref + .1, (0, 0, 1.05), .5), (joh - .3, (CX, 0, 1.0), .55), (zur, (CX, 0, 1.05), 1.2), cut("dreimal"), (zieh, (0, 0, 1.03), 1.0), (nur - .2, (0, 0, 1.0), .4), (rueck - .2, (0, -20, 1.05), .4),
             cut("jahr"), (si2, (0, 0, 1.05), .3), (genau - .1, (0, 0, 1.0), .3), (jes, (-20, 0, 1.04), .5), (frue, (0, 0, 1.0), .5), cut("komet"), (kom + .2, (0, 0, 1.04), .4), (fuenf - .3, (CX, 0, 1.0), .55), (bes, (CX, 0, 1.05), .4), (oder - .2, (CX, 0, 1.0), .4), (plz + .1, (CX, 0, 1.07), .3), (ox3 - .2, (CX, 0, 1.0), .3),
             cut("y2020"), (tr2, (0, -30, 1.06), 1.0), (nah - .3, (CX, 0, 1.0), .55), (y400, (CX, 0, 1.05), .8), cut("heute"), (aber - .3, (CX, 0, 1.0), .55), (oben, (CX, -40, 1.04), .8), (ox4 - .2, (CX, 0, 1.0), .5)],
        blur=[(joh - .27, joh + .15), (fuenf - .27, fuenf + .15), (nah - .27, nah + .15), (aber - .27, aber + .15)], warp=[(.02, .5), (joh - .2, .3), (zur, 1.6), (fuenf - .2, .3), (nah - .2, .3), (aber - .2, .3)],
        shake=[(stern + .03, 18), (ox1 + .1, 6), (tref + .22, 16), (sieb, 12), (si2, 12), (frue, 7), (kom + .2, 8), (bes + .05, 12), (plz + .12, 24), (ver, 8), (jup2, 4), (off, 16), (weih, 10)], rumble=[(zur, sieb - .1, 5), (plz + .1, ox3 - .3, 5)], flash=[(stern + .03, .14), (plz + .12, .30), (weih, .10)],
        oxi=dict(
            keys=[(0, "up", J(yaw=-14, look=[-18, 18])), (kein - .1, "think", J(yaw=-14, look=[-18, 14], tilt=8)), (stern, "shock", J(yaw=-10, look=[-14, 16])), (ox1 - .12, "talk", J(yaw=-8, look=[-6, 4], tilt=6)), (w("hook", 1, "Was") - .1, "shrug", J(yaw=-6, look=[-4, 6], tilt=-8)),
                  (s0["kepler"] - .1, "think", J(yaw=14, look=[18, 10])), (tref, "shock", J(yaw=14, look=[18, 12])), (joh - .3, "fly", fly), (joh + .35, "sideL", J(yaw=-16, look=[-22, 8])), (zur, "shock", J(yaw=-14, look=[-18, 16])), (sat, "up", J(yaw=-12, look=[-16, 14])),
                  (s0["dreimal"] - .1, "point", J(yaw=14, look=[18, 14])), (drei + .6, "think", J(yaw=12, look=[14, 14])), (voll, "shock", J(yaw=10, look=[12, 14])), (denn, "side", J(yaw=16, look=[20, 10])), (ueb, "up", J(yaw=14, look=[18, 10])), (rueck - .2, "shock", J(yaw=12, look=[16, 14])),
                  (ox2 - .15, "shock", J(yaw=14, look=[14, 8])), (si2 + .5, "shrug", J(yaw=12, look=[12, 8], tilt=-8)), (genau, "think", J(yaw=-14, look=[-20, 6])), (jes, "sideL", J(yaw=-16, look=[-22, 6])), (frue, "up", J(yaw=-12, look=[-16, 12])), (kal, "thumbs", J(yaw=-10, look=[-12, 8])),
                  (s0["komet"] - .1, "think", J(yaw=-14, look=[-18, 10])), (kom, "shock", J(yaw=-14, look=[-18, 12])), (fuenf - .3, "fly", fly), (fuenf + .35, "sideL", J(yaw=-16, look=[-22, 10])), (bes, "up", J(yaw=-14, look=[-18, 16])), (oder, "think", J(yaw=-14, look=[-18, 14], tilt=8)), (plz + .05, "shock", J(yaw=-12, look=[-16, 16])), (ox3 - .15, "talk", J(yaw=6, look=[4, 14])), (ko3, "up", J(yaw=-4, look=[0, 18])), (no3, "point", J(yaw=8, look=[10, 16])), (ver - .35, "shrug", J(yaw=0, look=[0, 2], tilt=10)),
                  (s0["y2020"] - .1, "wave", J(yaw=-12, look=[-12, 8])), (tr2, "sideL", J(yaw=-14, look=[-20, 18])), (nah - .3, "fly", fly), (nah + .35, "hold", J(yaw=-12, look=[-18, 12])), (y400, "shock", J(yaw=-12, look=[-16, 16])),
                  (s0["heute"] - .1, "think", J(yaw=14, look=[18, 10], tilt=8)), (off, "shrug", J(yaw=12, look=[14, 14], tilt=-8)), (aber - .3, "fly", fly), (aber + .35, "up", J(yaw=-8, look=[-10, 18])), (sat3, "sideL", J(yaw=-16, look=[-22, 16])), (jup3, "point", J(yaw=10, look=[12, 18])), (ox4 - .12, "hug", J(yaw=-4, look=[0, 12])), (froh - .1, "up", J(yaw=0, look=[0, 6])), (T - 1.0, "wave", J(yaw=0, look=[0, 4]))],
            hops=[stern + .05, ox1, tref + .25, sieb, voll, ox2, frue, kom + .2, bes + .05, plz + .15, ox3, y400, off, sat3 + .4, ox4, weih], spins=[(ver + .15, .8), (weih + .35, .7)],
            pos=[(0, (930, 1165, .44)), (ox1 - .25, (560, 1175, .98), .45, "back"), (s0["kepler"] - .15, (150, 1165, .44), .5), (joh - .3, (930, 1165, .44), .5), (s0["dreimal"] - .15, (120, 1165, .38), .5), (ox2 - .28, (300, 1180, .82), .45, "back"), (genau - .1, (640, 1168, .38), .5),
                 (s0["komet"] - .15, (925, 1165, .46), .5), (fuenf - .3, (935, 1165, .44), .5), (ox3 - .28, (520, 1180, .86), .45, "back"), (s0["y2020"] - .15, (980, 1165, .36), .5), (nah - .3, (935, 1165, .46), .5), (s0["heute"] - .15, (120, 1165, .36), .5), (aber - .3, (930, 1165, .42), .5), (ox4 - .28, (840, 1180, .60), .45, "back")],
            face=[(0, "joy"), (kein - .1, "think"), (stern, "wow"), (ox1 + .9, "think"), (s0["kepler"], "think"), (tref, "wow"), (joh, "happy"), (zur, "wow"), (sieb, "joy"), (s0["dreimal"], "happy"), (voll, "wow"), (denn, "think"), (ueb, "joy"), (rueck - .1, "wow"), (ox2 - .1, "wow"), (genau, "think"), (jes, "happy"), (frue, "wow"), (kal, "joy"), (s0["komet"], "think"), (kom, "wow"), (fuenf, "happy"), (bes, "joy"), (oder, "think"), (plz, "wow"), (ox3 - .1, "think"), (ver - .4, "meh"), (s0["y2020"], "joy"), (nah, "wow"), (s0["heute"], "think"), (aber, "happy"), (sat3, "joy"), (ox4 - .1, "love"), (froh, "joy")], props=[]),
        sfx=[(.02, "whoosh", .28), (.2, "sparkle", .42), (.25, "impact", .40), (kein - .25, "riser", .18), (stern + .03, "explosion", .20), (stern + .03, "impact", .45), (ox1 - .1, "oxi_blip", .22), (ox1 + .1, "pop", .25), (ox1 + .32, "pop", .25), (ox1 + .54, "pop", .25),
             (verd - .1, "hit", .42), (n1 + .1, "impact", .40), (tref - .1, "whoosh", .26), (tref + .22, "impact", .50), (tref + .25, "correct", .22), (joh - .25, "whoosh", .22), (joh + .1, "hit", .26), (vier - .1, "pop", .28), (zur - .05, "tick_loop", .26, jup - zur + .3), (zur, "riser", .20), (jup, "pop", .30), (sat, "pop", .30), (sieb - .03, "impact", .50), (sieb + .02, "sparkle", .30),
             (drei, "hit", .34), (zieh - .2, "ding", .26), (vorb - .55, "ding", .28), (vorb, "ding", .30), (nur - .1, "whoosh", .24), (voll - .15, "pop", .34), (voll + .07, "pop", .34), (voll + .25, "sting", .16), (denn - .1, "whoosh", .24), (ueb - .2, "rocket", .16), (uns, "ding", .20), (rueck - .1, "wrong", .22), (rueck, "hit", .32),
             (ox2 - .1, "oxi_blip", .24), (si2 - .03, "impact", .42), (genau, "whoosh", .22), (jes, "sparkle", .40), (jes + .15, "hit", .26), (frue, "correct", .26), (kal - .3, "hit", .24), (v2 - .1, "hit", .42), (n2 + .1, "impact", .40), (kom - .25, "whoosh", .40), (kom + .2, "ding", .24), (fuenf - .25, "whoosh", .22), (fuenf, "pop", .26), (chi - .5, "hit", .22), (bes - .1, "whoosh", .30), (bes + .05, "boing", .30), (siebz - .1, "tick_loop", .24, .6), (tage, "hit", .30),
             (oder - .1, "whoosh", .20), (nova, "sting", .20), (plz - .5, "riser", .24), (plz + .12, "explosion", .46), (plz + .12, "impact", .40), (zehn + .6, "ding", .28), (hell, "hit", .30), (pl3, "pop", .32), (ko3, "whoosh", .22), (no3, "sparkle", .26), (ver, "boing", .28), (tr2, "sparkle", .28), (j20, "hit", .28), (jup2, "ding", .26), (sat2, "ding", .24), (nah - .2, "whoosh", .24), (nah + .05, "hit", .34), (y400 - .3, "tick_loop", .24, .7), (y400 + .45, "correct", .24),
             (s0["heute"] + .1, "hit", .22), (s0["heute"] + .2, "hit", .22), (s0["heute"] + .3, "hit", .22), (off, "impact", .50), (aber - .25, "whoosh", .24), (heil, "sparkle", .30), (sat3, "whoosh", .22), (sat3 + .5, "ding", .28), (jup3 - .3, "whoosh", .22), (jup3 + .6, "ding", .30), (ox4 - .1, "oxi_blip", .22), (weih, "correct", .32), (weih + .02, "sparkle", .42), (weih + .05, "hit", .26)])
