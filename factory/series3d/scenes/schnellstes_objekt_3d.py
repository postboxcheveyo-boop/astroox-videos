"""Zuerich-New York in 33 Sekunden: Parker Solar Probe (Umbau in 3D, 22.12.2026), Geschichte ohne Fakten-Zaehler.
Echt gerechnet: Orte auf dem Globus, Abstaende Sonne/Helios 2/Parker im Massstab, Kepler-Bahn der Sonde (Periapsis 6,86 Mio. km, Apoapsis 0,73 AE) mit echtem Tempo."""
import math, cv2, numpy as np
import bausteine, stage3d as S3
from stage3d import ss, back, eout, ein, lerp, track, cl, prop
sn, cs, pi = math.sin, math.cos, math.pi
GOLD = (90, 205, 255)      # Spurfarbe (BGR)

# ---- Globus: Laenge/Breite -> Bild (gleiche Perspektive wie planets.render_planet mit Abstand 6)
def ort(lo, la, X, Y, R, lon0, lat0, h=1.):
    a, b, c = math.radians(lo - lon0), math.radians(la), math.radians(lat0); x = cs(b) * sn(a) * h; y = (cs(c) * sn(b) - sn(c) * cs(b) * cs(a)) * h; z = (sn(c) * sn(b) + cs(c) * cs(b) * cs(a)) * h; k = R * math.sqrt(35) / (6 - z); return X + x * k, Y - y * k
ZH, NY, HOCH = (8.54, 47.37), (-74., 40.71), .17
def vek(p): a, b = map(math.radians, p); return np.array([cs(b) * cs(a), cs(b) * sn(a), sn(b)])
_a, _b = vek(ZH), vek(NY); _w = math.acos(float(_a @ _b))
def route(u, *G):      # Grosskreis Zuerich -> New York, in der Mitte angehoben
    v = (sn((1 - u) * _w) * _a + sn(u * _w) * _b) / sn(_w); return ort(math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2])), *G, 1 + HOCH * sn(pi * u))
# ---- Bahn der Sonde: Kepler, r in Bruchteilen der Apoapsis
RP = 6.86 / 109.2; EX = (1 - RP) / (1 + RP); AA = (1 + RP) / 2
def kepler(M):         # M in Umlaeufen seit dem sonnennaechsten Punkt -> (r, Winkel, km/h)
    m = 2 * pi * M; E = m if abs(EX) < .8 else m + EX * sn(m) / (1 - sn(m + EX) + sn(m) + 1e-9) if abs(m) > .3 else m * 3
    for _ in range(40): d = (E - EX * sn(E) - m) / (1 - EX * cs(E)); E -= max(-.5, min(.5, d))
    r = AA * (1 - EX * cs(E)); n = 2 * math.atan2(math.sqrt(1 + EX) * sn(E / 2), math.sqrt(1 - EX) * cs(E / 2)); return r, n, 692000 * math.sqrt((2 / r - 1 / AA) / (2 / RP - 1 / AA))
def zahl(n): n = int(n); return f"{n // 1000}'{n % 1000:03d}" if n >= 1000 else str(n)

def direct(V):
    w = V.wt; lt = V.lt; s0 = {c["key"]: c["start"] for c in V.scenes}; s1 = {c["key"]: c["end"] for c in V.scenes}; T = V.dur; J = lambda **k: k
    ny, in_, d33, sek, e0, ding, mens, geb, tmp, kom, nich, mot = w("hook", 0, "New"), w("hook", 0, "in"), w("hook", 0, "33"), w("hook", 0, "Sekunden"), lt("hook", 1) - .1, w("hook", 1, "Ding"), w("hook", 1, "Menschen"), w("hook", 1, "gebaut"), w("hook", 1, "Tempo"), w("hook", 1, "kommt"), w("hook", 1, "nicht"), w("hook", 1, "Motor")
    par, sol, son1, nasa, wie1, wen, kle = w("sonde", 0, "Parker"), w("sonde", 0, "Solar"), w("sonde", 0, "Sonde"), w("sonde", 0, "NASA"), lt("sonde", 1), w("sonde", 1, "weniger"), w("sonde", 1, "Kleinwagen")
    v24, dez, j24, rast, vorb, mit, k692, kmh = w("rekord", 0, "24"), w("rekord", 0, "Dezember"), w("rekord", 0, "2024"), w("rekord", 0, "raste"), w("rekord", 0, "vorbei"), lt("rekord", 1), w("rekord", 1, "692'000"), w("rekord", 1, "Kilometern")
    zh, bern, halb, hsek, einm, erde, dr5, minu, mond, gut, stun, ox1 = w("vergleich", 0, "Zürich"), w("vergleich", 0, "Bern"), w("vergleich", 0, "halben"), w("vergleich", 0, "Sekunde"), lt("vergleich", 1), w("vergleich", 1, "Erde"), w("vergleich", 1, "3,5") if False else 28.92, w("vergleich", 1, "Minuten"), w("vergleich", 2, "Mond"), w("vergleich", 2, "gut"), w("vergleich", 2, "Stunde"), lt("vergleich", 3); mo0 = lt("vergleich", 2); halb -= .35
    nae, zuv, nur, mio, kmt, sch, vorn, tsd, grd, dah, warm, wohn, ox2, ni2 = w("hitze", 0, "näher"), w("hitze", 0, "zuvor"), w("hitze", 0, "Nur"), w("hitze", 0, "Millionen"), w("hitze", 0, "Kilometer"), lt("hitze", 1), w("hitze", 1, "vorne"), w("hitze", 1, "1000"), w("hitze", 1, "Grad"), lt("hitze", 2), w("hitze", 2, "warm"), w("hitze", 2, "Wohnzimmer"), lt("hitze", 3), w("hitze", 3, "nicht")
    woh, tem, vson, selb, fae, wst, stein, bru, jen, stk, zie, und2, sne, unt, sns, dan, hin = w("fall", 0, "woher"), w("fall", 0, "Tempo"), w("fall", 0, "Von"), w("fall", 0, "selbst"), lt("fall", 1), w("fall", 1, "wie"), w("fall", 1, "Stein"), w("fall", 1, "Brunnen"), lt("fall", 2), w("fall", 2, "stärker"), w("fall", 2, "zieht"), w("fall", 2, "Und"), w("fall", 2, "schneller"), w("fall", 3, "unten"), w("fall", 3, "schnellsten"), w("fall", 3, "Dann"), w("fall", 3, "hinaus")
    ox3, fa3, gen, verf, jed, mal, ox4, flz = lt("ende", 0), w("ende", 0, "fällt"), lt("ende", 1), w("ende", 1, "verfehlt"), w("ende", 1, "jedes"), w("ende", 1, "Mal"), lt("ende", 2), w("ende", 2, "Flugzeug")

    def sonde(P, x, y, sc, zx=None, zy=None, rot=None, name="parker", a=1., wob=2.):       # Hitzeschild zeigt immer zur Sonne (zx, zy)
        r = rot if rot is not None else math.degrees(math.atan2(zx - x, -(zy - y))); P.p(name, x, y, sc, None, rot=r + wob * sn(P.t * 2.1), a=a, sh=.3)
    def schatten(P, x, y, sc, rot, tint, a=1.):      # Silhouette
        sp = prop("parker")["spr"][int(P.t * 30) % 60]; X, Y, z = P.xy(x, y); S3.blit(P.img, sp, X, Y, sc * z, rot, a, tint=tint)
    def pfeil(P, x, y, x2, y2, th, col, a=1.):       # leuchtender Pfeil
        d = math.hypot(x2 - x, y2 - y)
        if d < 12 or a < .03: return
        ux, uy = (x2 - x) / d, (y2 - y) / d; k = th * 2.6; P.trail([(lerp(x, x2 - ux * k * .5, i / 6), lerp(y, y2 - uy * k * .5, i / 6)) for i in range(7)], col, th, a); X, Y, z = P.xy(x2, y2); q = np.array([(X, Y), (X - ux * k * z - uy * k * .62 * z, Y - uy * k * z + ux * k * .62 * z), (X - ux * k * z + uy * k * .62 * z, Y - uy * k * z - ux * k * .62 * z)]); ov = P.img.copy() if a < .98 else P.img; cv2.fillPoly(ov, [np.int32(q * 16)], tuple(float(c) for c in col), cv2.LINE_AA, 4); a < .98 and cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)

    # ------------------------------------------------ gemeinsame Kulisse fuer Anfang und Schluss: Atlantik mit beiden Staedten
    def atlantik(P, t, dy=0, neu=True):
        G = (540, 960 + dy, 640, -33 + 1.2 * sn(t * .7), 36); P.planet("earth", G[0], G[1], G[2], lon=G[3], lat=G[4], sun=(-24, 24), glow=(110, 170, 255)); zx, zy = ort(*ZH, *G); nx, ny_ = ort(*NY, *G)
        P.trail([route(i / 40, *G) for i in range(41)], (255, 190, 120), 6, .55)
        for x, y in ((zx, zy), (nx, ny_)): P.halo(x, y, 90, (255, 170, 70), .9)
        P.p("grossmuenster", zx + 22, zy + 24, .55, -1, anchor="foot", inn="drop", sh=.3); P.p("freiheit", nx - 18, ny_ + 26, .62, -1 if not neu else -.28, anchor="foot", inn="drop", sh=.3); return G

    # ------------------------------------------------ Hook: Lichtblitz fliegt Zuerich - New York; geheimnisvolles Ding; Motor durchgestrichen
    def hook(P, t, oxi):
        dy = 1500 * ein((t - e0 + .05) / .45, 2)
        if t < e0 + .5:
            G = atlantik(P, t, dy); u = ss(in_ - .15, sek + .05, t); P.p("flugzeug", *(lambda q: (q[0] - 8, q[1] - 26))(route(.045 + .012 * t, *G)), .22, .25, flip=True, rot=16, sh=.3)
            if u > 0: q = route(u, *G); P.trail([route(max(0, u - .55 + .046 * i), *G) for i in range(13)], (120, 220, 255), 30); P.halo(*q, 190 * (1 - .5 * (u >= 1)), (255, 225, 150), 1.); P.halo(*q, 70, (255, 255, 255), 1.)
            P.word("ZÜRICH – NEW YORK", 540, 235 + dy, 112, -.5, e0 - .1, "cream", .02, shine=.7)
            P.count(f"{int(33 * u + .01)} s", 540, 440 + dy, 205, in_ - .2, e0 - .1, "gold"); P.burst(*route(1, *G), sek + .03, 34, "spark", 420, .8, 3); P.burst(*route(1, *G), sek + .03, 8, "star", 340, .9, 4, size=.7)
        if e0 - .1 < t < tmp - .05:       # Silhouette
            k = back((t - e0) / .5, 1.4) * (1 - ein((t - tmp + .4) / .3, 2)); x, y = 540, 640 + 10 * sn(t * 1.7); P.strahlen(x, y, 620 * max(0, k), (150, 160, 255), 14, .5, 14); P.halo(x, y, 520 * max(0, k), (150, 170, 255), .8)
            if k > .01:
                schatten(P, x, y, 1.03 * k, -14 + 5 * sn(t * 1.3), (.06, .05, .10)); P.word("?", x, y + 26, 330, ding - .1, tmp - .45, "gold", 0, "pop", wave=12)
            for nm, x_, d in (("ingenieurin_point", 170, 0), ("forscher_think", 905, .16)): P.figur(nm, x_, 1108, .70, mens - .1 + d, tmp - .4, "platform_v", phase=d * 4)
            P.burst(540, 640, geb, 22, "spark", 620, .8, 6)
        if t > tmp - .3:                  # der Motor ist es nicht
            k = back((t - tmp + .2) / .45, 1.6); aus = ss(nich, nich + .15, t); x, y = 540, 700
            if k > 0:
                P.halo(x, y, 560, (255, 140, 70), .5 * k); q = 1 + .10 * sn(t * 61); L = 330 * q * (1 - aus) * ss(tmp - .05, tmp + .15, t)
                if L > 5: P.trail([(x, y + 190 + L * i) for i in (1., .8, .6, .4, .2, 0)], (70, 160, 255), 150, .9); P.trail([(x, y + 190 + L * .7 * i) for i in (1., .8, .6, .4, .2, 0)], (170, 235, 255), 80, .9)
                P.p("triebwerk", x + (3 * sn(t * 80) if not aus else 0), y, .82 * k, None, rot=2 * sn(t * 2))
                for i in range(4): u = (t - nich - i * .12) / 1.1; 0 < u < 1 and P.p("wolke", x + 60 * sn(i * 2.2), y + 240 + 40 * i * 0 + 120 * u, .16 + .30 * u, None, a=.55 * (1 - u), sh=0)
            P.p("verbot", x, y, 1.12, nich - .04, rot=3 * sn(t * 3)); P.word("NICHT VOM MOTOR!", 540, 285, 116, mot - .25, None, "cream", .018, "pop")
        oxi()

    # ------------------------------------------------ Sonde: Enthuellung, dann Wippe gegen Kleinwagen
    def sonde_(P, t, oxi):
        s = s0["sonde"]
        if t < wie1 + .1:
            rv = ss(par - .12, par + .10, t); o = -1300 * ein((t - wie1 + .3) / .35, 2); x, y = 540 + o, 800 + 9 * sn(t * 1.6); sc = lerp(.90, .98, ss(par - .1, par + .35, t)) * (1 + .05 * math.exp(-max(0, t - par) * 5)); P.sonne(165 + o, 520, 90) if t < nasa + 9 else None
            P.halo(x, y, 640, (120, 170, 255), .45); rot = -26 + 10 * eout((t - s) / 4) + 2 * sn(t * 1.4)
            if rv < 1: schatten(P, x, y, sc, rot, (.06, .06, .10))
            if rv > 0: P.p("parker", x, y, sc, None, rot=rot, a=rv, sh=.4)
            P.burst(540, 700, par - .02, 46, "spark", 760, .9, 7); P.burst(540, 700, par, 12, "star", 640, 1., 8, size=.8)
            P.word("Parker", 540, 245, 160, par - .12, wie1 - .3, "gold", .02, "pop"); P.word("Solar Probe", 540, 372, 120, sol - .08, wie1 - .3, "cream", .02, "pop")
            for tx, x0, y0, x1, y1, tt, fb in (("Hitzeschild", 850, 610, 640, 565, son1 - .25, "orange"), ("Solarzellen", 850, 1010, 735, 880, son1 + .25, "blau")):
                if t > tt: P.trail([(lerp(x0, x1, i / 5 * eout((t - tt) / .3)) + o, lerp(y0, y1, i / 5 * eout((t - tt) / .3))) for i in range(6)], (255, 235, 215), 7); P.tag(tx, x0 + o, y0, 44, fb, tt, wie1 - .3)
            P.tag("NASA", 215 + o, 735, 70, "blau", nasa - .06, wie1 - .3, rot=-5)
        if t > wie1 - .25:
            kipp = back((t - wen + .05) / .75, 1.5) if t > wen - .05 else 0; wi = 15 * kipp + 1.6 * sn(t * 2.4) + (0 if kipp else 3 * sn((t - wie1) * 5)); cx, cy = 540, 960; q = math.radians(wi); e = lambda d, h: (cx + d * cs(q) + h * sn(q), cy + d * sn(q) - h * cs(q)); in2 = eout((t - wie1 + .25) / .4); yo = 900 * (1 - in2)
            P.halo(540, 820, 620, (120, 200, 255), .35); P.p("wippe_fuss", cx, cy + 118 + yo, .60, None); P.p("wippe_brett", cx, cy + yo, .86, None, rot=wi)
            a = e(-345, 178); b = e(345, 88); P.p("parker", a[0], a[1] - 60 * max(0, sn(pi * cl((t - wen) / .7))) + yo, .46, None, rot=wi * .7 + 3 * sn(t * 2)); P.p("auto", b[0], b[1] + yo, .52, None, rot=wi, flip=True)
            P.burst(b[0], b[1] + 60, wen + .33, 26, "spark", 330, .7, 11); P.tag("685 kg", 230, 480, 66, "gruen", wen - .05, rot=-4); P.tag("über 900 kg", 815, 610, 56, "rot", kle - .1, rot=4); P.word("Leichter!", 540, 300, 150, wen + .18, None, "cream", .02, "pop")
        oxi()

    # ------------------------------------------------ Rekord: Weihnachten 2024, Vorbeiflug, Tacho
    SX, SY, SR = 540, 1210, 470
    def rekord(P, t, oxi):
        s = s0["rekord"]
        if t < rast + .1:
            o = -1300 * ein((t - rast + .4) / .4, 2); P.halo(300 + o, 720, 460, (255, 190, 110), .4); P.p("tannenbaum", 790 + o, 1105, .98, s + .10, anchor="foot", inn="drop"); P.p("kalender", 330 + o, 735, .98, v24 - .42, rot=-5 + 2 * sn(t * 2)); P.tag("24", 326 + o, 775, 100, "weiss", v24 - .02, rot=-5 + 2 * sn(t * 2)); P.word("Dezember", 540, 265, 128, dez - .1, rast - .4, "cream", .02, "pop"); P.word("2024", 540, 400, 170, j24 - .1, rast - .4, "gold", .04); P.burst(330, 740, v24, 24, "spark", 520, .8, 12); P.burst(790, 690, dez + .1, 16, "star", 330, 1.1, 13, size=.7)
            for i in range(16): u = (t * .16 + i * .137) % 1; P.p("schneeflocke", (i * 173) % 1080 + 40 * sn(t + i) + o, 180 + 1050 * u, .07 + .05 * (i % 3), None, rot=t * 50 + i * 40, a=.8 * ss(0, .1, u) * (1 - ss(.85, 1, u)), sh=0)
        if rast - .35 < t < mit + .35:       # Vorbeiflug an der Sonne: zweimal
            yy = 900 * (1 - eout((t - rast + .35) / .45)) + 1100 * ein((t - mit + .28) / .33, 2); P.sonne(SX, SY + yy, SR); P.eyes(SX, SY - 265 + yy, SR * .62, "wow", t, (1.6 * cs((t - rast) * 3), -1))
            for a0, dr, d in ((rast - .02, 1, 610), (vorb - .30, -1, 660)):
                u = (t - a0) / .95
                if -.05 < u < 1.05:
                    pt = lambda v: (SX - dr * d * 1.12 * cs(pi * (.02 + .96 * v)), SY - 40 - d * 1.03 * sn(pi * (.02 + .96 * v))); x, y = pt(u); P.trail([pt(max(-.05, u - .42 + .035 * i)) for i in range(13)], GOLD, 46); P.halo(x, y, 260, (255, 225, 160), .7); sonde(P, x, y, .46, SX, SY, name="parker_glut")
        if t > mit - .25:                    # Tacho
            k = back((t - mit + .25) / .5, 1.3); X, Y, Z = 480, 690, .86 * k; q = .989 * eout((t - k692 + .05) / 1.75, 2.0) + (.004 * sn(t * 47) if t > k692 + 1.2 else 0); P.halo(X, Y, 640, (255, 150, 70), .5); P.p("tacho", X, Y, Z, None); R = 232 * Z
            for f_, tx in ((0, "0"), (.25, "175"), (.5, "350"), (.75, "525"), (1., "700")): a = math.radians(225 - 270 * f_); k > .9 and P.label(tx, X + R * cs(a), Y - R * sn(a), 38, (255, 240, 220))
            k > .9 and P.label("x 1000 km/h", X, Y - 120, 34, (190, 200, 235)); P.p("tacho_nadel", X, Y, Z, None, rot=-135 + 270 * q)
            P.count(zahl(692000 * min(1, 1.004 * eout((t - k692 + .05) / 1.75, 2.0))), X, Y + 272, 94, k692 - .1, None, "gold"); P.word("km/h", X, Y + 350, 76, kmh - .1, None, "cream", .02, "pop"); P.tag("Jet: 900 km/h", 262, 1105, 46, "dunkel", k692 + .5); P.p("flugzeug", 150, 1015, .22, k692 + .45)
            P.burst(X + 250, Y + 150, k692 + 1.7, 40, "spark", 560, .9, 14); P.halo(X, Y, 560, (255, 90, 50), .35 * ss(k692 + 1., k692 + 1.7, t) * (.7 + .3 * sn(t * 12)))
        oxi()

    # ------------------------------------------------ Vergleich: Zuerich-Bern, um die Erde, zum Mond, Anhalter Oxi
    def vergleich(P, t, oxi):
        s = s0["vergleich"]; zip_ = halb + .02
        if t < einm + .1:
            o = -1300 * ein((t - einm + .3) / .35, 2); P.p("berg", 540 + o, 1000, 1.05, s + .02, anchor="foot", a=.95); P.p("berg", 690 + o, 1000, .7, s + .08, anchor="foot", flip=True)
            for x in (245, 835): P.p("boden_wiese", x + o, 1050, .58, s + .05, float_=4, sh=.3)
            P.p("grossmuenster", 235 + o, 1040, .66, zh - .25, anchor="foot", inn="drop"); P.p("baer", 845 + o, 1052, .72, bern - .25, anchor="foot", inn="drop"); P.tag("Zürich", 240 + o, 1105, 48, "blau", zh - .05); P.tag("Bern", 845 + o, 1105, 48, "rot", bern - .05)
            u = (t - zip_) / .5       # genau eine halbe Sekunde: Echtzeit!
            if -.02 < u < 1.5: pt = lambda v: (lerp(235, 845, v) + o, 600 - 60 * sn(pi * cl(v)) + (40 * (v - 1) if v > 1 else 0)); P.trail([pt(max(0, min(1.6, u) - .5 + .042 * i)) for i in range(13)], GOLD, 44, 1 - ss(1.0, 1.5, u)); u < 1.04 and (P.halo(*pt(u), 240, (255, 225, 160), .8), sonde(P, *pt(u), .40, rot=80))
            P.burst(845, 600, zip_ + .5, 34, "spark", 460, .8, 15); P.count(f"{.5 * cl(u):.1f}".replace(".", ",") + " s", 540, 300, 230, zip_ - .1, einm - .25, "gold"); P.p("ausrufezeichen", 845 + o, 560, .50, zip_ + .55)
        if einm - .3 < t < mo0 + .3:         # einmal um die Erde: Bahn mit Verdeckung
            k = back((t - einm + .3) / .5, 1.3) * (1 - ein((t - mo0 + .05) / .3, 2)); X, Y, R = 540, 740, 285 * max(.001, k); u = ss(einm + .2, minu + .02, t); ph = lambda v: 2 * pi * v + pi * .85; pt = lambda v: (X + 1.42 * R * cs(ph(v)), Y + .52 * R * sn(ph(v))); fr = lambda v: sn(ph(v)) > 0; TR = [u - .34 + .017 * i for i in range(21)]; P.halo(X, Y, R * 2, (110, 170, 255), .4)
            def spur(vorn):
                L = []
                for v in TR:
                    if v >= 0 and fr(v) == vorn: L.append(pt(v))
                len(L) > 1 and P.trail(L, GOLD, 32)
                if fr(u) == vorn and k > .3: x, y = pt(u); q = 1 + .22 * sn(ph(u)); P.halo(x, y, 170 * q, (255, 225, 160), .7); sonde(P, x, y, .33 * q, rot=20)
            P.bahn(X, Y, 1.42 * R, .366, a=.35); spur(False); P.planet("earth", X, Y, R, lon=t * 16 - 10, lat=16, sun=(-35, 22)); P.eyes(X, Y, R, "wow" if .1 < u < .98 else "happy", t); spur(True)
            q = u * 210; P.count(f"{int(q) // 60}:{int(q) % 60:02d}", 540, 330, 230, einm + .1, mo0 - .15, "gold"); P.word("Minuten", 540, 1105, 104, einm + .25, mo0 - .15, "cream", .02, "pop"); P.burst(*pt(1), minu + .02, 26, "star", 460, .9, 16, size=.7)
        if t > mo0 - .15:                    # zum Mond
            k = back((t - mo0 + .15) / .5, 1.4); a, b = (190, 960), (850, 520); u = ss(mond - .1, stun + .15, t); pt = lambda v: (lerp(a[0], b[0], v) - 70 * sn(pi * v), lerp(a[1], b[1], v) - 90 * sn(pi * v)); P.trail([pt(i / 30) for i in range(31)], (190, 140, 110), 5, .6 * k); P.planet("earth", *a, 150 * k, lon=t * 14, lat=14, sun=(-35, 22), glow=(110, 170, 255)); P.planet("moon", *b, 112 * k, lon=t * 6, lat=6, sun=(-35, 22), glow=(200, 210, 255)); P.eyes(*b, 112, "happy", t, a=ss(stun, stun + .2, t))
            0 < u < 1 and (P.trail([pt(max(0, u - .4 + .033 * i)) for i in range(13)], GOLD, 36), P.halo(*pt(u), 220, (255, 225, 160), .8), sonde(P, *pt(u), .36, rot=52)); P.p("astronaut_wave", b[0] + 8, b[1] - 104, .30, stun + .12, anchor="foot", inn="drop") if t < T else None
            P.count(f"{int(33 * u + .01)}", 275, 330, 250, mond - .05, None, "gold"); P.word("Minuten", 275, 470, 96, gut - .1, None, "cream", .02, "pop"); P.burst(*b, stun + .12, 30, "spark", 420, .8, 17)
            if t > ox1 - .3: P.p("koffer", 860, 1110, .52, ox1 - .15, anchor="foot", inn="drop"); P.tag("Zur Sonne, bitte!", 790, 730, 46, "weiss", ox1 + .12, rot=-4 + 2 * sn(t * 4)); P.p("daumen", 655, 930, .42, ox1 + .3, rot=-8 + 6 * sn(t * 6)); P.burst(540, 760, ox1 + .3, 26, "confetti", 620, 1.3, 18, g=500)
        oxi()

    # ------------------------------------------------ Hitze: echter Massstab, gluehender Schild, Wohnzimmer dahinter
    def hitze(P, t, oxi):
        s = s0["hitze"]
        if t < sch + .1:
            o = -1300 * ein((t - sch + .42) / .3, 2); m = 18 * (100 / 18) ** ss(nur - .35, nur + .35, t); X, Y = 105 + o, 720; km = lambda d: X + d * m; r = .696 * m; zm = ss(nur - .35, nur + .35, t); dP = lerp(66, 6.86, eout((t - s - .1) / (zuv - s - .1), 2.2)); x = km(dP)
            P.trail([(X, Y), (max(X + 5, 1100 + o), Y)], (130, 100, 90), 5, .8)
            if zm < .98: hx = km(43.4); P.p("satellit", hx - 20, Y - 120, .48, s + .15, rot=8, a=1 - zm); P.label("Helios 2 (1976)", min(hx, 850), Y - 225, 50, (214, 226, 255), s + .3, nur - .35); P.dim(X, hx, Y + 95, s + .45, nur - .4, .8); P.label("43 Mio. km", X + (hx - X) / 2, Y + 205, 66, (214, 226, 255), s + .6, nur - .4)
            for i in range(26):              # Sonnenwind stroemt an der Sonde vorbei
                u = (t * (.75 + .06 * (i % 5)) + i * .381) % 1; b_ = (i * .618 % 1 - .5) * 1.0; x_, c_ = X + 60 + 1000 * u, 60 + 1000 * max(0, u - .13); P.trail([(X + 60 + 1000 * max(0, u - .13 + .026 * j), Y + (60 + 1000 * max(0, u - .13 + .026 * j)) * b_ * .62) for j in range(6)], (110, 190, 255), 9 + 3 * (i % 3), .75 * zm * sn(pi * u) * (1 - ss(sch - .4, sch - .2, t)))
            if t > nur + .15:                # so viele Sonnen passen dazwischen
                for i in range(4): e = t - nur - .42 - i * .30; e > 0 and P.planet("sun", X + r * (3 + 2 * i), Y, r * .97 * back(e / .35, 2), lon=t * 14 + i * 50, a=.50)
            P.sonne(X, Y, max(r, 13)); P.trail([(min(1150 + o, x + 34 * i), Y - 2 * i) for i in range(12, -1, -1)], GOLD, 40, 1 - ss(zuv - .4, zuv + .2, t)); sonde(P, x + 150 - 5 * zm, Y, lerp(.50, .42, zm), X, Y, name="parker_glut" if t > zuv - .2 else "parker")
            P.word("Näher!", 540, 330, 190, nae - .12, zuv - .4, "gold", .03, "pop"); P.word("REKORD!", 540, 330, 180, zuv - .15, nur - .25, "cream", .03); P.burst(330, Y, zuv - .05, 36, "spark", 520, .9, 21); P.dim(X + r, km(6.86), Y + 165, nur + .25, None, .9) if t < sch - .25 else None
            P.count(f"{6.1 * eout((t - nur) / .8):.1f}".replace(".", ",") + " Mio. km", 540, 370, 154, nur + .2, sch - .3, "gold"); P.tag("Platz für 4 Sonnen", 440, 975, 52, "orange", mio + .35, sch - .3)
        if sch - .3 < t < dah + .3:          # Schild gluehend unter der Sonne
            d = ein((t - dah + .15) / .4, 2); yy = -1300 * d; e = eout((t - sch + .3) / .5); P.sonne(375, lerp(-300, 60, e) + yy, 400); x, y = 375 + 4 * sn(t * 40), 800 + 7 * sn(t * 1.7) + yy + 600 * (1 - e)
            for i in range(9): u = ((t * 1.1 + i / 9) % 1); xx = 115 + i * 65; P.trail([(xx + 14 * sn(t * 7 + i + j), 440 + yy + 180 * u + j * 13) for j in range(7)], (70, 170, 255), 13, .8 * sn(pi * u))
            hot = ss(vorn - .3, grd, t); P.halo(x, y - 290, 520, (255, 110, 40), .5 + .45 * hot); P.p("parker", x, y, 1.0, None, a=1); P.p("parker_glut", x, y, 1.0, None, a=hot, sh=0)
            P.skala(sch + .1, [(0, "0 °C"), (.37, "Blei schmilzt"), (.70, "Lava"), (1., "1000 °C")], .98 * ss(sch + .2, grd + .1, t), 960, 1080, 380, t1=dah - .25) if False else P.skala(sch + .1, [(0, "0 °C"), (.5, "500 °C"), (1., "1000 °C")], .98 * ss(sch + .2, grd + .1, t), 960, 1090, 470, t1=dah - .25)
            P.tag("fast 1000 °C", 540, 330, 88, "rot", tsd - .08, dah - .2, rot=-3 + 2 * sn(t * 9)); P.burst(375, 520, tsd, 44, "spark", 620, .9, 22)
        if t > dah - .3:                     # oben Hoelle, unten Stube
            u = eout((t - dah + .3) / .55); yy = 1300 * (1 - u); P.sonne(540, 60 + yy, 300); P.halo(540, 400 + yy, 700, (255, 100, 40), .75 + .1 * sn(t * 9))
            for i in range(11): v = (t * 1.0 + i * .37) % 1; P.p("flamme", 60 + i * 97, 455 + yy + 8 * sn(t * 9 + i), .27 + .07 * sn(t * 13 + i * 2), None, a=.95, sh=0)
            for i in range(24):              # Hitze prasselt auf den Schild, dahinter steigt nur der Dampf der Tasse
                v = (t * (1.7 + .1 * (i % 4)) + i * .381) % 1; xx = 40 + (i * 137) % 1000; P.trail([(xx + (xx - 540) * .25 * (v - 1), 200 + yy + 300 * max(0, v - .22 + .044 * j)) for j in range(6)], (90, 190, 255), 13, .95 * sn(pi * v))
            P.p("schild_quer", 540, 520 + yy, .86, None); P.halo(540, 900 + yy, 640, (255, 214, 150), .30); P.p("wohnzimmer", 540, 945 + yy, .80, None); P.p("katze", 440, 970 + yy - 26 * abs(sn((t - dah) * 5)), .27, dah + .45, anchor="foot", inn="drop"); [P.trail([(565 + 16 * sn(t * 4 + j * .6 + i * 2) + 14 * i, 1072 + yy - 22 * j - 40 * ((t * 1.2 + i * .5) % 1)) for j in range(6)], (235, 235, 245), 9, .55 * sn(pi * ((t * 1.2 + i * .5) % 1))) for i in range(2)]
            P.tag("fast 1000 °C", 540, 330 + yy, 66, "rot", dah - .25, ox2 - .1, rot=2 * sn(t * 9)); P.tag("Schild: nur 11 cm dick", 540, 610 + yy, 44, "dunkel", w("hitze", 2, "es") - .1, ox2 - .1); P.tag("rund 29 °C", 330, 735 + yy, 60, "gruen", warm - .1, ox2 - .1, rot=-4)
            for i in range(6): e = t - ox2 - .1 - i * .22; 0 < e < 1.1 and P.p("tropfen", 730 + 190 * sn(i * 2.3) + 60 * e * (1 if i % 2 else -1), 640 + 420 * e * e, .13, None, sh=0)
            if t > ox2: P.word("NEIN DANKE!", 540, 330, 140, ni2 - .05, None, "cream", .02, "pop"); e = max(0, t - ox2 - .15); P.p("koffer", 330 - 760 * e * e, 1100 - 420 * e + 500 * e * e, .42, ox2 - .1, rot=-300 * e)
        oxi()

    # ------------------------------------------------ Fall: Frage, Sonne zieht, Brunnen, Schwerkraft-Trichter
    CX, CY, SR_, TI, HH = 540, 625, 440, .36, 400
    rr = lambda r: .17 + .83 * (r - RP) / (1 - RP)                             # innen etwas auseinandergezogen, damit die Sonne Platz hat
    def tief(q): return HH * (1 / (q + .10) - 1 / 1.10) / (1 / .22 - 1 / 1.10)
    def tri(q, a): return CX + SR_ * q * cs(a), CY + SR_ * TI * q * sn(a) + min(tief(q), HH * 1.08)
    QS = [1., .86, .73, .61, .50, .41, .33, .265, .21, .17, .14]
    def netz(P, vorn, a=1.):
        L = np.zeros_like(P.img); col = lambda q: tuple(float(c * a * (.55 + .6 * (1 - q))) for c in (255, 150 + 60 * (1 - q), 90 + 120 * (1 - q)))
        X = lambda p: tuple(int(v * 16) for v in P.xy(*p)[:2]); A0, A1 = (0, pi) if vorn else (pi, 2 * pi)
        for q in QS: cv2.polylines(L, [np.int32([X(tri(q, lerp(A0, A1, i / 40))) for i in range(41)])], False, col(q), 3, cv2.LINE_AA, 4)
        for j in range(13): b = A0 + pi * j / 12 + .0; cv2.polylines(L, [np.int32([X(tri(q, b)) for q in np.linspace(1, .14, 26)])], False, col(.6), 2, cv2.LINE_AA, 4)
        y0 = max(0, int(P.xy(0, 330)[1])); y1 = min(S3.H, int(P.xy(0, 1130)[1])); R_ = L[y0:y1]; P.img[y0:y1] = cv2.add(cv2.add(P.img[y0:y1], cv2.GaussianBlur(R_, (0, 0), 6)), R_)
    TP = sns + .02; TA = jen - .35                                             # sonnennaechster Punkt genau auf «unten ... am schnellsten»
    def bahnM(t): return -.5 * (1 - cl((t - TA) / (TP - TA))) ** 1.8 if t < TP else .5 * ((t - TP) / (TP - TA)) ** 1.5
    def fall(P, t, oxi):
        s = s0["fall"]
        if t < vson + .1:
            q = 1 - ein((t - vson + .1) / .25, 2); P.halo(540, 700, 560, (140, 130, 255), .5); P.p("tacho", 540, 720, .70 * q, s + .02); P.p("tacho_nadel", 540, 720, .70 * q, s + .05, rot=-135 + 267 * eout((t - s - .1) / 1.2) + 3 * sn(t * 30)); P.word("?", 540, 745, 420 * q, woh - .05, None, "gold", 0, "pop", wave=16); P.word("Woher?", 540, 285, 170, woh, vson - .15, "cream", .03, "pop")
            for i in range(5): P.word("?", (130, 950, 215, 880, 960)[i], (520, 480, 930, 860, 640)[i], 120, tem - .3 + i * .12, vson - .15, "lila", 0, "pop", wave=12)
        if vson - .2 < t < jen - .05:        # Sonne; dann rutscht sie nach links, rechts kommt der Brunnen
            m = ss(wst - .45, wst + .05, t); X = lerp(540, 285, m); q = back((t - vson + .15) / .45, 1.6) * (1 - ein((t - jen + .4) / .3, 2)); g = ss(fae - .1, fae + .3, t); Y = lerp(720, 960, max(g, m)); R = lerp(260, 165, max(g, m)) * max(.001, q); P.sonne(X, Y, R); P.eyes(X, Y, R, "happy", t)
            P.word("Die Sonne!", 540, 285, 150, vson + .1, fae - .1, "gold", .02, "pop"); P.burst(540, 720, vson, 34, "spark", 700, .9, 24)
            for i in range(8): u = (t * 1.2 + i * .125) % 1; b = i * pi / 4 + .3; g < .5 and pfeil(P, X + cs(b) * (R * 2.15 - 90 * u), Y + sn(b) * (R * 2.15 - 90 * u), X + cs(b) * (R * 1.72 - 90 * u), Y + sn(b) * (R * 1.72 - 90 * u), 13, (110, 210, 255), sn(pi * u) * q * ss(vson + .25, vson + .5, t))
            f = lambda t0, d: cl((t - t0) / d) ** 2
            fp = f(fae + .15, wst - fae + .25) if t < stein - .1 else f(stein, .85); a1 = (1 - ss(.90, 1, fp)) * q * (g if t < stein - .1 else ss(stein - .1, stein, t)); ya = lerp(330, Y - R - 60, fp); P.trail([(X, lerp(ya - 330 * fp, ya - 40, i / 8)) for i in range(9)], GOLD, 40, a1); a1 > .02 and sonde(P, X, ya, .40, X, Y, a=a1, wob=5)
            P.tag("freier Fall", 225, 560, 50, "orange", fae + .35, wst - .45, rot=-5)
            if t > wst - .45:
                o = 900 * (1 - eout((t - wst + .45) / .45)) + 900 * ein((t - jen + .4) / .3, 2); bx = 795 + o; P.p("brunnen_schacht", bx, 700, .80, None); P.sonne(bx, 1010, 62); fb = f(stein, .85); yb = lerp(300, 965, fb); P.trail([(bx, lerp(yb - 300 * fb, yb - 20, i / 8)) for i in range(9)], (230, 200, 190), 24, 1 - ss(.94, 1, fb)); fb < .97 and P.p("fels", bx, yb, .22, wst + .05, rot=300 * fb)
                P.burst(bx, 990, stein + .84, 34, "spark", 380, .8, 25); P.burst(X, Y - R, stein + .84, 34, "spark", 380, .8, 26)
        if t > jen - .45:                    # Trichter
            k = eout((t - jen + .45) / .6); r, n, v = kepler(bahnM(t)); q = rr(r); th = lambda n_: n_ + 1.05; W_ = lambda M: (lambda K: tri(rr(K[0]), th(K[1])))(kepler(M)); x, y = tri(q, th(n)); zx, zy = CX, CY + HH - 12; M = bahnM(t); vor = sn(th(n)) > 0
            netz(P, False, k); P.trail([W_(-.5 + i / 60) for i in range(61)], (150, 120, 90), 5, .7 * k)
            def ding():
                g = (.22 + .20 * (y - CY) / HH) ; L = [W_(M - .10 * (1 - i / 14) ** 1.0 * (.25 + .75 * r)) for i in range(15)]; P.trail(L, GOLD, 20 + 26 * (v / 692000), k); P.halo(x, y, 130 + 130 * v / 692000, (255, 225, 160), .8 * k)
                if t > stk - .4 and t < dan: f_ = ss(stk - .4, zie, t); d = math.hypot(zx - x, zy - y); l_ = min(d * .62, 60 + 95 / max(.35, q)) * f_; ux, uy = (zx - x) / d, (zy - y) / d; pfeil(P, x + ux * 40, y + uy * 40, x + ux * (40 + l_), y + uy * (40 + l_), 10 + 7 / max(.3, q) * .8, (80, 90, 255), f_ * (1 - ss(TP - .5, TP - .2, t)))
                sonde(P, x, y, .30 + g * .45, zx, zy, name="parker_glut" if q < .30 else "parker")
            not vor and ding(); P.sonne(zx, zy, 58 * k); P.eyes(zx, zy, 58, "happy" if t < unt else "wow", t); netz(P, True, .8 * k); vor and ding()
            P.count(zahl(692000 if -.10 < t - TP < .60 else round(v, -3)), 540, 262, 165, jen - .1, None, "gold"); P.word("km/h", 540, 374, 76, jen + .1, None, "cream", .02, "pop"); P.tag("zieht stärker", 240, 890, 44, "rot", stk - .1, und2 - .1, rot=-5); P.tag("wird schneller", 240, 890, 44, "orange", sne - .15, unt - .4, rot=-5); P.tag("MAXIMUM", 215, 1090, 50, "gold", sns - .1, TP + .45); P.burst(zx, zy - 40, TP, 60, "spark", 760, 1., 27); P.tag("und tschüss!", 845, 655, 46, "blau", dan + .35, None, rot=5)
        oxi()

    # ------------------------------------------------ Ende: faellt immer vorbei; Oxi nimmt das Flugzeug (Bild wie am Anfang)
    PER = .87; T0 = verf + .12
    def ende(P, t, oxi):
        s = s0["ende"]
        if t < ox4 - .02:
            g = ss(gen - .35, gen + .15, t); q = 1 - ein((t - ox4 + .35) / .3, 2); zx, zy, R = lerp(660, 610, g), lerp(690, 735, g), lerp(92, 160, g) * q * eout((t - s) / .35 + .2); A_ = max(1., lerp(270, 330, g) * q); M = ((t - T0) / PER) % 1; M -= M > .5
            wi = math.radians(-34); f_ = 1.75
            def pt(M_): r, n, _ = kepler(M_); r = (r - RP) / (1 - RP); d = R * 1.72 / A_ + r; px, py = -d * A_ * cs(n), d * A_ * sn(n) * .88; return zx + 0 - (px * cs(wi) - py * sn(wi)), zy + (px * sn(wi) + py * cs(wi)) * 1.0
            R > 2 and (P.trail([pt(.5 * (i / 50 - 1) ** 3) for i in range(101)], (170, 130, 100), 6, .8 * q), P.sonne(zx, zy, R), P.eyes(zx, zy, R, "wow" if g > .5 and abs(M) < .16 else "happy", t)); x, y = pt(M); S_ = np.cbrt(2 * M); S0 = max(-1, S_ - .55); P.trail([pt(.5 * lerp(S0, S_, i / 24) ** 3) for i in range(25)], GOLD, 38, q); P.halo(x, y, 190, (255, 225, 160), .8 * q); q > .1 and sonde(P, x, y, lerp(.30, .42, g) * q, zx, zy)
            for i, tt in enumerate((T0, T0 + PER, T0 + 2 * PER)): tt < ox4 - .3 and P.burst(*pt(0), tt, 26, "spark", 420, .6, 30 + i)
            P.word("FÄLLT?!", 540, 275, 160, fa3 - .1, gen - .2, "cream", .02, "pop"); P.stempel("VERFEHLT!", 560, 262, verf, ox4 - .3, "rot", 92, -7); P.tag("und wieder!", 455, 1075, 54, "orange", jed - .05, ox4 - .3, rot=5); P.tag("und wieder!", 800, 1090, 54, "gold", mal - .05, ox4 - .3, rot=-5) if ox4 - mal > .7 else None
        if t > ox4 - .4:
            dy = 1500 * (1 - eout((t - ox4 + .4) / .5)); G = atlantik(P, t, dy, False); u = .10 + .34 * ss(ox4 - .2, T, t); a, b = route(u, *G), route(u + .02, *G); P.trail([route(max(0, u - .09 + .01 * i), *G) for i in range(10)], (255, 245, 235), 12, .8); P.p("flugzeug", a[0], a[1] - 12, .56, ox4 - .1, flip=True, rot=math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) - 180 if b[0] < a[0] else 0, float_=5)
            P.word("ZÜRICH – NEW YORK", 540, 235, 112, ox4 + .05, None, "cream", .02); P.tag("9 Stunden. Egal!", 540, 400, 60, "blau", flz + .15, None, rot=-3)
        oxi()

    return dict(
        mood="playful", counter=None, theme=dict(hook="space", sonde="cold", rekord="gold", vergleich="teal", hitze="dusk", fall="deep", ende="space"), trans=dict(sonde="zoom", rekord="left", vergleich="up", hitze="zoom", fall="left", ende="zoom"),
        scenes=dict(hook=hook, sonde=sonde_, rekord=rekord, vergleich=vergleich, hitze=hitze, fall=fall, ende=ende),
        cam=[(0, (0, 0, 1.0)), (sek + .3, (0, 0, 1.05), .4), (e0 - .05, (0, 0, 1.0), .4), (s0["sonde"], (0, 0, 1.), .001), (par, (0, 0, 1.05), 2.4), (wie1 - .3, (0, 0, 1.), .4), (k692 + .3, (0, 0, 1.06), 1.4), (s0["vergleich"], (0, 0, 1.), .001), (nur + .3, (0, 0, 1.07), 2.2), (sch - .3, (0, 0, 1.), .3), (tsd - .3, (0, 0, 1.05), .9), (dah - .3, (0, 0, 1.), .4), (dah + .3, (0, 0, 1.07), 2.4), (s0["fall"], (0, 0, 1.), .001), (und2, (0, 10, 1.04), 2.0), (dan, (0, 0, 1.), 1.0)],
        blur=[(e0 - .05, e0 + .4), (halb, halb + .55), (rast, rast + .95), (dah - .15, dah + .2)],
        warp=[(.05, .5), (rast - .1, 1.7), (einm + .2, 1.8), (mond - .1, 1.3), (TP - .5, .5)],
        shake=[(sek + .05, 14), (ding, 8), (nich, 16), (par, 14), (wen + .33, 14), (v24, 8), (k692 + 1.7, 12), (halb + .5, 14), (stun + .12, 8), (tsd, 14), (stein + .84, 12), (TP, 18), (verf + .1, 16), (jed + .1, 9)], rumble=[(tmp - .05, nich, 6), (rast - .1, vorb + .6, 6), (k692, k692 + 1.7, 5), (und2, TP + .2, 6)],
        flash=[(sek + .05, .08), (par - .02, .14), (halb + .5, .07), (TP, .14)],
        oxi=dict(
            keys=[(0, "fly", J(yaw=24, pitch=-10, roll=20, legs="fly", fl=1.8, look=[10, 14])), (.85, "up", J(yaw=6, look=[8, 16])), (in_ - .1, "sideL", J(yaw=-16, look=[-10, 18])), (sek + .2, "shock", J(yaw=-16, look=[-24, 16])),
                  (e0 + .1, "think", J(yaw=0, look=[0, 20], tilt=8)), (mens, "shrug", J(yaw=-10, look=[-14, 10])), (tmp - .1, "shock", J(yaw=16, look=[20, 14])), (nich - .05, "hips", J(yaw=14, look=[20, 10], tilt=-6)),
                  (s0["sonde"] - .1, "side", J(yaw=16, look=[20, 12])), (par, "up", J(yaw=16, look=[20, 14])), (nasa - .1, "salute", J(yaw=12, look=[14, 8])), (wie1 - .2, "hips", J(yaw=-10, look=[-14, 4])), (wen, "shock", J(yaw=14, roll=-9, look=[18, -4])), (kle, "shrug", J(yaw=12, roll=-6, look=[16, -4], tilt=8)),
                  (s0["rekord"] - .1, "wave", J(yaw=-10, look=[-12, 8])), (dez, "up", J(yaw=-6, look=[-8, 10])), (rast - .2, "shock", J(yaw=-12, look=[-20, 18])), (rast + .5, "shock", J(yaw=14, look=[22, 18])), (vorb + .1, "shock", J(yaw=-14, look=[-22, 18])), (mit - .1, "think", J(yaw=-20, look=[-26, 10])), (k692 + .5, "shock", J(yaw=-20, look=[-26, 12])), (kmh + .3, "up", J(yaw=-16, look=[-22, 10])),
                  (s0["vergleich"] - .1, "pointL", J(yaw=-14, look=[-22, 6])), (bern - .1, "side", J(yaw=14, look=[22, 6])), (halb, "shock", J(yaw=8, look=[8, 20])), (einm - .1, "point", J(yaw=-16, look=[-20, 16])), (minu, "up", J(yaw=-14, look=[-18, 14])), (mo0, "point", J(yaw=-8, look=[-6, 18])), (stun, "up", J(yaw=8, look=[10, 16])), (ox1 - .15, "thumbs", J(yaw=8, look=[4, 4])), (ox1 + .75, "up", J(yaw=-4, look=[0, 6])),
                  (s0["hitze"] - .1, "side", J(yaw=-14, look=[-18, 14])), (zuv - .2, "up", J(yaw=-14, look=[-18, 14])), (nur, "think", J(yaw=-10, look=[-14, 14], tilt=8)), (mio + .3, "shock", J(yaw=-10, look=[-12, 16])), (sch - .1, "shock", J(yaw=10, look=[14, 18])), (tsd, "shock", J(yaw=8, look=[10, 20], pitch=-6)), (dah, "sideL", J(yaw=-14, look=[-20, 6])), (warm, "hips", J(yaw=-12, look=[-16, 4])), (ox2 - .15, "shock", J(yaw=-4, look=[0, 4])), (w("hitze", 3, "ich"), "shrug", J(yaw=-8, look=[-4, 2], tilt=-8)), (ni2 - .1, "shock", J(yaw=-8, look=[4, 4])),
                  (s0["fall"] - .1, "think", J(yaw=-14, look=[-18, 14], tilt=8)), (tem, "shrug", J(yaw=-12, look=[-14, 12])), (vson, "sideL", J(yaw=-16, look=[-20, 14])), (fae, "shock", J(yaw=-14, look=[-20, 16])), (wst - .1, "point", J(yaw=0, look=[6, 16])), (stein, "shock", J(yaw=4, look=[10, 10])), (jen - .3, "think", J(yaw=-14, look=[-18, 16])), (und2, "shock", J(yaw=-16, look=[-20, 12])), (TP - .1, "up", J(yaw=-14, look=[-18, 8])), (dan + .3, "wave", J(yaw=-12, look=[-12, 16])),
                  (s0["ende"] - .1, "shock", J(yaw=6, look=[4, 6])), (fa3, "talk", J(yaw=10, look=[10, 12], tilt=8)), (gen - .1, "think", J(yaw=16, look=[22, 14])), (verf, "shock", J(yaw=14, look=[20, 16])), (jed, "shrug", J(yaw=14, look=[18, 12], tilt=8)), (ox4 - .15, "hips", J(yaw=-4, look=[0, 4], tilt=-6)), (flz - .1, "point", J(yaw=10, look=[8, 12])), (T - 1.0, "wave", J(yaw=0, look=[0, 6]))],
            pos=[(0, (-120, 1330, .44)), (0, (540, 1160, .46), .95, "out"), (e0 + .05, (540, 1160, .36), .5), (tmp - .25, (170, 1165, .50), .5), (s0["sonde"] - .15, (170, 1165, .46), .5), (wie1 - .3, (540, 940, .40), .5, "back"),
                 (s0["rekord"] - .15, (560, 1165, .42), .5), (rast - .3, (125, 1165, .46), .5), (mit - .25, (925, 1165, .46), .5), (s0["vergleich"] - .15, (540, 1165, .36), .5), (einm - .3, (935, 1165, .46), .5), (mo0 - .1, (800, 1165, .50), .5), (ox1 - .30, (370, 1185, .74), .45, "back"),
                 (s0["hitze"] - .15, (930, 1165, .44), .5), (sch - .25, (755, 1165, .42), .5), (dah - .25, (900, 1165, .40), .5), (ox2 - .30, (640, 1190, .74), .45, "back"), (s0["fall"] - .15, (905, 1165, .50), .5), (wst - .4, (535, 1165, .42), .5), (jen - .4, (925, 1165, .44), .5),
                 (s0["ende"] - .2, (260, 1190, .78), .45, "back"), (gen - .2, (135, 1165, .44), .5), (ox4 - .30, (510, 1190, .54), .45, "back")],
            face=[(0, "joy"), (in_, "wow"), (e0 + .1, "think"), (mens, "happy"), (tmp, "wow"), (nich, "meh"), (s0["sonde"], "think"), (par, "wow"), (sol, "joy"), (wie1, "happy"), (wen, "wow"), (kle, "joy"), (s0["rekord"], "joy"), (rast - .1, "wow"), (mit, "think"), (k692 + .2, "wow"), (kmh + .4, "joy"), (s0["vergleich"], "happy"), (halb, "wow"), (hsek + .3, "joy"), (einm, "think"), (minu, "wow"), (mo0, "happy"), (gut, "wow"), (ox1 - .2, "joy"),
                  (s0["hitze"], "happy"), (zuv, "wow"), (nur, "think"), (mio, "wow"), (sch, "think"), (tsd - .1, "wow"), (dah, "happy"), (warm, "love"), (ox2 - .1, "wow"), (ni2 + .5, "meh"), (s0["fall"], "think"), (vson, "wow"), (selb, "happy"), (fae, "wow"), (wst, "think"), (stein, "wow"), (jen, "think"), (und2, "wow"), (sns, "joy"), (s0["ende"], "wow"), (gen, "think"), (verf, "wow"), (jed, "joy"), (ox4 - .1, "joy")],
            hops=[.95, sek + .06, nich + .05, par + .02, wen + .36, dez, k692 + 1.7, halb + .5, minu + .1, stun + .15, ox1 + .05, ox1 + .85, zuv, tsd + .05, ox2 + .05, ni2, vson + .1, stein + .86, TP + .05, ox3 + .05, verf + .1, ox4 + .05, flz], spins=[(sol + .6, .7), (dan + .5, .7), (T - 1.15, .75)], props=[]),
        sfx=[(.02, "whoosh", .30), (.30, "hit", .28), (ny - .2, "hit", .28), (in_ - .1, "tick_loop", .20, sek - in_ + .4), (in_, "rocket", .22), (sek + .05, "impact", .45), (sek + .08, "ding", .30), (e0 - .02, "whoosh", .28), (ding - .08, "sting", .22), (mens - .05, "pop", .28), (mens + .12, "pop", .24), (tmp - .05, "rocket", .34), (nich, "wrong", .30), (nich + .01, "hit", .35), (mot - .2, "pop", .3),
             (par - .55, "riser", .20), (par, "impact", .45), (par + .05, "sparkle", .35), (son1 - .25, "pop", .28), (son1 + .25, "pop", .26), (nasa - .05, "radio", .16), (wie1 - .1, "hit", .22), (wen, "boing", .26), (wen + .33, "impact", .38), (kle, "ding", .22),
             (v24, "hit", .32), (dez + .05, "sparkle", .30), (rast - .15, "whoosh", .38), (rast + .05, "rocket", .34), (vorb - .35, "whoosh", .34), (mit - .2, "pop", .3), (k692 - .1, "riser", .28), (k692 + 1.68, "impact", .42), (k692 + 1.72, "ding", .28),
             (zh - .2, "hit", .24), (bern - .2, "hit", .24), (halb - .02, "whoosh", .42), (halb + .5, "impact", .42), (halb + .6, "boing", .24), (einm + .25, "tick_loop", .20, minu - einm - .1), (einm + .3, "whoosh", .24), (minu + .1, "correct", .30), (mond - .1, "rocket", .28), (stun + .12, "ding", .34), (ox1 - .12, "oxi_jump", .24), (ox1 + .28, "pop", .30),
             (s0["hitze"] + .3, "whoosh", .24), (zuv - .1, "impact", .36), (zuv, "correct", .28), (nur - .3, "whoosh", .30)] + [(nur + .42 + i * .30, "pop", .24) for i in range(4)] + [(sch - .1, "rumble", .30), (tsd - .05, "impact", .38), (tsd, "explosion", .10), (dah - .2, "whoosh", .32), (dah + .5, "pop", .24), (wohn, "sparkle", .28), (ox2 - .1, "oxi_blip", .24), (ox2 + .15, "whoosh", .24), (ni2, "wrong", .22),
             (woh, "boing", .22), (vson, "impact", .34), (vson + .05, "sparkle", .32), (fae + .1, "whoosh", .24), (wst - .3, "whoosh", .26), (stein + .1, "whoosh", .24), (stein + .84, "impact", .42), (stk - .1, "pop", .28), (und2, "riser", .26), (sne - .1, "pop", .28), (TP - .02, "impact", .50), (TP + .03, "explosion", .10), (dan + .1, "whoosh", .32), (dan + .4, "pop", .26),
             (ox3 - .1, "oxi_blip", .25), (gen - .2, "whoosh", .22), (verf + .08, "impact", .40), (T0 + PER, "whoosh", .26), (jed, "pop", .30), (ox4 - .3, "whoosh", .26), (ox4 + .0, "hit", .24), (flz, "ding", .30), (T - 1.1, "oxi_jump", .24)])
