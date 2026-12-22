"""sl-reise-3d: Sturz ins Schwarze Loch, 3D-Look v2 (22.12.2026, Produktions-Agent 5). Schwarze Loecher aus loch3d.py (gerechnete Lichtwege).
Zum Wiederverwenden: dehn() = Figur wird zur Nudel, gummi() = Bildbereich ziehen (auch Oxi), kopf() = nur der Kopf einer Figur, sterne() = Sterne in einem runden Ausschnitt"""
import math, numpy as np, cv2, bausteine, ablaeufe, loch3d as LO, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop, Spr, blit
sn, cs, pi = math.sin, math.cos, math.pi

def dehn(P, name, x, y, sc, st=1., eng=1., wob=0., rot=0., a=1., frame=None, tint=(1, 1, 1), sh=.3):
    """Figur wird zur Nudel: (x, y) = Kopfmitte, st = Laenge (1 = normal), eng = Breite an den Fuessen, wob = Schlaengeln; die Fuesse werden am staerksten gezogen"""
    q = prop(name); sp = q["spr"][int(P.t * 30) % q["n"] if frame is None else int(frame) % q["n"]]; X, Y, z = P.xy(x, y)
    if st < 1.01 and eng > .99: blit(P.img, sp, X, Y, sc * z, rot, a, None, sp.h * .23, tint=tint); return
    h, w = sp.h, sp.w; H2 = int(h * st); m = 90; u = np.linspace(0, 1, H2, dtype=np.float32); k = 1 + .75 * min(1, st - 1); v = u ** (1 / k) if st > 1 else u
    f = .23 * (1 - 1 / st); br = 1 - (1 - eng) * np.clip((u - .06) / .5, 0, 1) ** .8; off = wob * np.sin(u * 7.5 - P.t * 5.) * u ** 1.3
    xx = (np.arange(w + 2 * m, dtype=np.float32)[None] - m - w / 2 - off[:, None]) / br[:, None] + w / 2; yy = np.repeat((v * (h - 1))[:, None], w + 2 * m, 1); im = cv2.remap(sp.m[0], xx.astype(np.float32), yy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); s2 = Spr(im, True); ay = H2 * (.23 ** k); blit(P.img, s2, X, Y, sc * z, rot, a, None, ay, tint=tint)
def gummi(img, xc, hw, foot, k, eng=.35):
    """zieht einen Bildstreifen um xc nach oben in die Laenge (k = 0..1), der Fuss (y = foot) bleibt stehen"""
    if abs(k) < .01: return
    n = int(foot); x = np.arange(S3.W, dtype=np.float32); w = np.exp(-((x - xc) / hw) ** 4) * k; yy = np.arange(n, dtype=np.float32)[:, None]; MY = foot - (foot - yy) / (1 + w[None]); MX = np.repeat((xc + (x - xc) * (1 + eng * w))[None], n, 0); img[:n] = cv2.remap(img, MX.astype(np.float32), MY.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
_ko = {}
def kopf(name="astronaut_shock", frame=0):
    if (name, frame) not in _ko: im = prop(name)["spr"][frame].m[0]; h = int(im.shape[0] * .445); c = im[:h].astype(np.float32); c *= np.clip((h - np.arange(h)) / 10., 0, 1)[:, None, None]; _ko[(name, frame)] = Spr(c, True)
    return _ko[(name, frame)]
_zf = {}
def zerfall(P, name, x, y, sc, st, e, frame=0):
    """Figur zerspringt in Kloetzchen (e = Sekunden seither), die unteren werden schneller weggezogen"""
    if (name, frame) not in _zf:
        im = prop(name)["spr"][frame].m[0]; g = 40; L = []; R = np.random.default_rng(3); m = np.zeros((g, g), np.uint8); cv2.rectangle(m, (5, 5), (g - 6, g - 6), 255, -1); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((7, 7), np.uint8)), (0, 0), .8).astype(np.float32)[..., None] / 255
        for v in range(0, im.shape[0] - g + 1, g):
            for u in range(0, im.shape[1] - g + 1, g):
                c = im[v:v + g, u:u + g]
                if c[..., 3].mean() > 90: L.append((Spr((c * m).astype(np.uint8), True), (u + g / 2 - im.shape[1] / 2), (v + g / 2 - .23 * im.shape[0]), v / im.shape[0], *R.uniform(-1, 1, 3)))
        _zf[(name, frame)] = L
    q = 1 - math.exp(-3.2 * e)
    for sp, u, v, h, a, b, c in _zf[(name, frame)]: X, Y, z = P.xy(x + sc * (u * (1 + .55 * q) + 46 * a * q + 8 * sn(P.t * 3 + a * 9) * q), y + sc * (v * lerp(1, st, h) + 40 * b * q + (6 + 40 * h) * q + 14 * e * h)); blit(P.img, sp, X, Y, sc * z * 1.12, c * 200 * q + 40 * c * e, 1.)
def ball(P, x, y, r, col, a=1., glow=0.):
    X, Y, z = P.xy(x, y); glow and P.halo(x, y, r * 2.6, col, glow * a); sp = prop("kugel")["spr"][0]; blit(P.img, sp, X, Y, r * z / (sp.w / 2.1), 0, a, tint=(col[2] / 255, col[1] / 255, col[0] / 255))
def photon(P, x, y, r, mood="happy", look=(0, 0), a=1., col=(255, 216, 92)):      # das Licht als kleine Figur
    P.halo(x, y, r * 4.0, col, .8 * a); P.halo(x, y, r * 2.1, tuple(int(c * .5 + 127) for c in col), .6 * a); ball(P, x, y, r, col, a); r > 14 and P.eyes(x, y, r * 1.18, mood, P.t, look, a)
def sterne(P, cx, cy, rx, ry, n=70, seed=12, a=1.):
    R = np.random.default_rng(seed)
    for i in range(n): b, q = R.uniform(0, 2 * pi), math.sqrt(R.random()); X, Y, z = P.xy(cx + rx * q * cs(b), cy + ry * q * sn(b)); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int((1.4 + 2.2 * R.random()) * 8), tuple(int(c * a * (.6 + .4 * sn(P.t * 2 + i))) for c in (255, 235, 220)), -1, cv2.LINE_AA, 3)
def dunkel(P, k):      # Bild abdunkeln
    if k > .01: np.copyto(P.img, cv2.convertScaleAbs(P.img, alpha=1 - k))
def hoch(P, x, y0, y1, a=1., col=(90, 200, 255), th=12): P.pfeil(x, (y0 + y1) / 2, x, y1, th, col, a); P.pfeil(x, (y0 + y1) / 2, x, y0, th, col, a)      # senkrechter Doppelpfeil
def UHR(n): return int(round(n / 60 * prop("stoppuhr")["n"])) % prop("stoppuhr")["n"]      # Zeiger steht auf n Sekunden
ROT, FERN = (90, 90, 255), (255, 214, 150)      # BGR

def direct(V):
    Z = worte(V); T = V.dur

    # ---------------------------------------------------------------- Sturz-Bild (Anfang = Schluss)
    def sturz(P, t, e):      # e = Sekunden seit Sturzbeginn
        r = 96 + 74 * eout(e / 4.4, 2); LO.loch(P, 540, 800, r, 82); q = ss(-.4, 4.3, e); b = -.12 - 2.9 * q; R = lerp(372, 36, q ** 1.2); x, y = 540 + R * 1.0 * cs(b) * 1.05, 800 + R * .80 * sn(b) - 70 * (1 - q); s = lerp(.86, .19, q ** .9)
        pts = [(540 + lerp(372, 36, w ** 1.2) * 1.05 * cs(-.12 - 2.9 * w), 800 + lerp(372, 36, w ** 1.2) * .80 * sn(-.12 - 2.9 * w) - 70 * (1 - w)) for w in [max(0, q - d) for d in np.linspace(.22, 0, 10)]]
        e > .1 and P.trail(pts, (255, 200, 140), 16 * s + 4, .8); P.p("astronaut_shock", x, y, s, rot=20 - 66 * q + 5 * sn(t * 3), sh=.2); return x, y, s

    def hook(P, t, oxi):
        h = Z["hook"]; Q = P.teil(h.a, h[1] - .1, None, "zoom")
        if Q:
            x, y, s = sturz(Q, t, t); Q.word("DU FÄLLST!", 540, 300, 150, -1., h("Was") - .25, "gold", 0, "pop")
            if t < h("Was"): Q.tag("DU", x - 190 * s - 40, y - 150 * s, 54, "orange", h("Du") - .1, h("Was") - .3)
            Q.word("WAS PASSIERT?", 540, 300, 128, h("passiert") - .08, None, "cream", .03, "pop")
            for i, (fx, fy) in enumerate(((180, 470), (905, 520), (860, 1010))): Q.p("fragezeichen", fx, fy, .30, h("jetzt") + .14 * i, float_=10, phase=i * .3)
        Q = P.teil(h[1] - .1, None, "zoom")
        if Q:
            k = ss(h("ausgerechnet") - .05, h("kleine") + .15, t); gx, gy, gr = lerp(640, 735, k), 750, 215 * (1 + .015 * sn(t * 1.6)); auf = ss(h[1], h[1] + .7, t)
            LO.loch(Q, gx, gy, gr * (.6 + .4 * auf), 84, 1., "blau"); LO.gesicht(Q, gx, gy - gr * .27, gr, "sanft" if t < h("schlimmer") else "wow", (-.8, .5))
            zz = 1 + .05 * sn(t * 34) * ss(h("kleine"), h("kleine") + .2, t); kx, ky, kr = lerp(215, 285, k), lerp(1000, 955, k), lerp(30, 92, back(k, 1.5)) * zz
            LO.loch(Q, kx, ky, kr, 83, 1., "rot", 4 * sn(t * 3) * k); k > .1 and LO.gesicht(Q, kx, ky - kr * .16, kr, "boese", (.3, .1), ss(.3, .7, k), .5 + .5 * sn(t * 9))
            Q.tag("KLEIN", lerp(215, 285, k), lerp(1090, 1120, k), 48, "rot", h("Grösse") - .15); Q.tag("RIESIG", gx + 40, 482, 50, "blau", h("Grösse") + .15)
            Q.word("SCHLIMMER!", 540, 330, 150, h("schlimmer") - .08, None, "rot", .025, "pop"); Q.burst(kx, ky, h("schlimmer"), 34, "spark", 520, .8, 5, col=((60, 90, 255), (190, 220, 255)))
        oxi()

    # ---------------------------------------------------------------- kleines Loch
    def klein(P, t, oxi):
        h = Z["klein"]; Q = P.teil(h.a, h[1] - .1, None, "zoom")
        if Q:
            tz = h("zerreisst"); LX, LY = 560, 1065; LO.loch(Q, LX, LY, 54, 82, 1., "rot"); LO.gesicht(Q, LX, LY - 8, 54, "boese", (0, -1), 1., .5 + .5 * sn(t * 8)); q = ss(h.a - .3, tz + .1, t); y = lerp(395, 455, q)
            for i in range(9): u = (t * 1.5 + i * .37) % 1; xx = 250 + 82 * i; t < tz + .4 and Q.trail([(xx, 1000 - 760 * v) for v in np.linspace(max(0, u - .10), u, 5)][::-1], (255, 210, 190), 7, .5 * sn(u * pi)); st = 1 + .55 * ein((t - tz + .15) / .55, 2) if t > tz - .15 else 1; tr = tz + .42
            if t < tr: dehn(Q, "astronaut_shock", LX, y, .74, st, lerp(1, .6, cl(st - 1)), 12 * (st - 1), 6 * sn(t * 4))
            else:
                zerfall(Q, "astronaut_shock", LX, y, .74, 1.3, t - tr)
            Q.burst(LX, y + 60, tr, 40, "spark", 430, .8, 7, col=((80, 200, 255), (240, 250, 255)))
            tl = h("lange") - .1
            if t > tl: a = ss(tl, tl + .25, t); hoch(Q, 800, lerp(910, 815, a), lerp(910, 1010, a), a, (120, 220, 255)); Q.trail([(640, 806), (930, 806)], (200, 200, 220), 6, a); Q.trail([(660, 1020), (930, 1020)], (110, 140, 255), 6, a); Q.tag("lange\nvorher", 900, 912, 42, "blau", tl + .1)
            Q.word("ZERRISSEN!", 540, 300, 150, tz + .02, None, "rot", .025, "pop"); hz = h("Horizont")
            if t > hz - .2: u = ss(hz - .2, hz + .2, t); [Q.bahn(LX, LY, 66 + 44 * ((t * .9 + i / 2) % 1), 1., (255, 210, 120), u * (1 - (t * .9 + i / 2) % 1), 1., 6) for i in range(2)]
            Q.tag("HORIZONT", 352, 975, 40, "gold", hz - .1)
        Q = P.teil(h[1] - .1, h[2] - .1, "zoom", "links")
        if Q:
            LO.schatten(Q, 540, 1540, 660, 1., (255, 176, 90), 14); Q.halo(540, 900, 560, (255, 150, 60), .35)
            for i, (nm, s, te, vx) in enumerate((("fussball", .34, .0, -1), ("apfel", .36, .6, 1), ("donut", .20, 1.2, -1), ("badeente", .36, 1.8, 1))):
                e = (t - h[1] - te) / 1.25
                if 0 < e < 1: xx = 540 + vx * lerp(560, 150, e); yy = 640 + 480 * e * e - 120 * sn(e * pi); g = ss(.72, 1., e); Q.p(nm, xx, yy, s * (1 - .55 * g), rot=vx * -260 * e, a=1 - g, sh=.2)
            Q.p("einbahn", 540, 905, .74, h[1] + .15, anchor="foot", inn="drop"); Q.tag("DER RAND", 812, 868, 50, "gold", h("Rand") - .12, rot=8); Q.word("KEIN ZURÜCK", 610, 1055, 104, h("kein") - .08, None, "rot", .025, "pop")
        Q = P.teil(h[2] - .1, h("nur") - .05, "rechts", "oben")
        if Q:
            gl = h("schwer"); wi = 9 * (1 - ss(h("10") - .3, gl - .1, t)) + 2.2 * sn((t - gl + .1) * 11) * math.exp(-(t - gl + .1) * 5) * (t > gl - .1); cx, cy = 560, 930; dy = lambda xx: (xx - cx) * math.tan(math.radians(wi)); Q.halo(cx, 780, 620, (255, 150, 90), .3)
            Q.p("wippe_fuss", cx, cy + 112, .56, None); Q.p("wippe_brett", cx, cy, .80, None, rot=wi); n = 0; bx = 280
            for rei, m in enumerate((4, 3, 2, 1)):
                for j in range(m):
                    t0 = h("10") - .55 + n * .075; n += 1
                    if t > t0: e = t - t0; sx = bx + (j - (m - 1) / 2) * 80; sy = cy - 58 - rei * 68 + dy(sx) - 700 * (1 - eout(e / .28, 2)); Q.halo(sx, sy, 90, (255, 170, 60), .45); Q.planet("sun", sx, sy, 39, lon=t * 10 + n * 40, sun=(0, 0))
            bx2 = 850; e = t - h("kleines"); e > 0 and LO.loch(Q, bx2, cy - 74 + dy(bx2) - 700 * (1 - eout(e / .3, 2)), 34, 80, 1., "rot"); Q.tag("10 SONNEN", 280, 545, 54, "orange", h("10") + .15); Q.tag("1 LOCH", bx2, 700, 54, "rot", h("kleines") + .3); Q.word("GLEICH SCHWER", 540, 330, 112, gl - .05, None, "gold", .02, "pop")
        Q = P.teil(h("nur") - .05, None, "unten")
        if Q:
            R = 235; X0 = 540; k = back((t - h("nur") + .2) / .5, 1.4); LO.schatten(Q, X0, 640, R * k, 1., (255, 120, 70), 12); LO.gesicht(Q, X0, 630, R * k, "boese", (.6 * sn(t * 2.2), .8), 1., .2)
            t6 = h("60"); km = int(60 * ss(t6 - .15, t6 + .45, t)); Q.count(f"{km} km", X0, 325, 170, h("nur") - .05); tb = h("nur") - .1; Q.dim(X0 - R, X0 + R, 900, tb); ry = 1030; Q.p("autobahn", X0, ry, .80, tb, None, sh=.4)
            q = cl((t - tb - .2) / (h("breit") + .55 - tb)); Q.p("auto", lerp(X0 - R, X0 + R, ss(0, 1, q)), ry - 36 + 3 * sn(t * 30), .24, tb + .1, sh=.3, flip=False); Q.tag("30 Minuten Autobahn", X0, 1126, 46, "blau", h("Kilometer"))
        oxi()

    # ---------------------------------------------------------------- Nudel
    def nudel(P, t, oxi):
        h = Z["nudel"]; ox = h[3]; Q = P.teil(h.a, h[2] + .12, None, "zoom")
        if Q:
            tl = h("Länge"); s1 = .22 * ss(h("Füssen"), h("Kopf"), t); s2 = ss(tl - .35, h("gezogen") + .75, t); st = 1 + s1 + 1.05 * s2; yk = lerp(505, 385, s2); en = lerp(1, .40, cl(st - 1.05)); tp = h("eine") - .02; LO.loch(Q, 600, 1105, 62 * (1 - ss(tp, tp + .2, t)), 83, 1., "rot")
            if t < tp + .1:
                for i in range(12): u = (t * 1.15 + i * .381) % 1; Q.trail([(600 + (300 - 262 * v) * (1 if i % 2 else -1) * (.62 + .05 * i), lerp(430, 1085, v ** 1.5)) for v in np.linspace(max(0, u - .18), u, 8)], (120, 150, 255), 10, .8 * sn(u * pi))
                for i, (nm, te, vx, gs) in enumerate((("badeente", .10, -1, .34), ("apfel", .75, 1, .32), ("donut", 1.4, -1, .20), ("fussball", 2.2, -1, .30))):      # Kleinkram stuerzt am Astronauten vorbei ins Loch
                    e = (t - h.a - te) / 1.15
                    if 0 < e < 1: g = ss(.8, 1., e); Q.p(nm, 600 + vx * lerp(300, 14, e ** 1.6), lerp(300, 1100, e ** 1.7), gs * (1 - .75 * g), rot=vx * 330 * e, a=1 - g, sh=.2)
                dehn(Q, "astronaut_shock", 600, yk, .98, st, en, 26 * s2, 9 * sn(t * 5.2) * (1 - s2)); pu = .5 + .5 * sn(t * 8); a1 = ss(h("Füssen") - .1, h("Füssen") + .15, t) * (1 - s2); a2 = ss(h("Kopf") - .15, h("Kopf") + .1, t) * (1 - s2)
                Q.pfeil(880, 850, 880, 1020 + 26 * pu, 34, ROT, a1); Q.pfeil(880, 575, 880, 632 + 6 * pu, 13, FERN, a2); s2 < .3 and (Q.tag("VIEL ZUG", 880, 805, 50, "rot", h("zieht") - .05, tl - .3), Q.tag("wenig Zug", 880, 527, 44, "blau", h("Kopf") - .05, tl - .3)); Q.word("AUTSCH!", 540, 310, 140, h("Länge") + .05, tp - .15, "eis", .03, "pop")
            if t > tp - .05: tell(Q, t, 570, 860, tp, 1.0, .9); Q.word("NUDEL!", 540, 330, 190, tp + .1, None, "gold", .03, "pop")
        Q = P.teil(h[2] + .12, ox - .32, "rechts", "oben")
        if Q:
            w = h("Spaghettifizierung"); k = .55 * ss(w + .15, w + 1.0, t) + .03 * sn(t * 11) * ss(w, w + .5, t)
            Q.halo(540, 620, 700, (120, 170, 255), .35); Q.p("schultafel", 540, 800, .86, None, sh=.35); Q.word("SPAGHETTI-", 540, 655, 122, w - .1, None, "gold", .02, "pop"); Q.word("FIZIERUNG", 540, 780, 122, w + .35, None, "gold", .02, "pop"); gummi(Q.img, 540, 2500, 1010, k, 0)
            Q.p("forscherin_talk", 285, 1170, .80, h[2] + .15, anchor="foot", inn="drop"); Q.p("professor_point", 890, 1170, .80, h[2] + .3, anchor="foot", inn="drop", flip=True); Q.blase("Kein Witz!", 320, 640, 56, h("wirklich") - .1, w - .15)
        Q = P.teil(ox - .32, None, "unten")
        if Q:
            Q.halo(790, 860, 480, (255, 190, 90), .5); tell(Q, t, 800, 960, None, .72, 0); Q.p("gabel", 860 + 6 * sn(t * 3), 640 + 30 * sn(t * 2.2), .60, None, fps=40, sh=.3)
            for i in range(3): u = (t * .5 + i / 3) % 1; Q.trail([(720 + 70 * i + 18 * sn(v * 7 + t * 3 + i), 760 - 210 * (u + v * .25)) for v in np.linspace(0, 1, 9)], (235, 235, 250), 12, .35 * sn(u * pi))
        oxi(); kn = h("Nein"); gk = .42 * back((t - ox - .1) / .5, 1.8) * (1 if t < kn - .05 else math.exp(-(t - kn + .05) * 6) * cs((t - kn + .05) * 16)) if t > ox + .1 else 0; gummi(P.img, 320, 270, 1180, gk)
    def tell(Q, t, x, y, t0, s, helm=1.):      # Nudelteller; helm: Kopf des Astronauten obendrauf
        if t0 is not None and t < t0: return
        e = 9 if t0 is None else t - t0; sq = 1 + .10 * math.exp(-max(0, e - .28) * 8) * cs(max(0, e - .28) * 22) if e > .28 else 1; yy = y - 900 * (1 - eout(e / .28, 2)) if e < .28 else y; Q.p("nudelteller", x, yy, .92 * s * sq, None, sh=.4)
        if helm: b = kopf(); X, Y, z = Q.xy(x + 6 * sn(t * 3), yy - 262 * s * sq); blit(Q.img, b, X, Y, helm * s * z, 5 * sn(t * 4))
        if t0 is not None: Q.burst(x, y - 60, t0 + .26, 46, "spark", 560, .9, 8, col=((60, 190, 255), (230, 250, 255), (50, 60, 230)))

    # ---------------------------------------------------------------- riesiges Loch
    def riese(P, t, oxi):
        h = Z["riese"]; Q = P.teil(h.a, h[1] - .1, None, "zoom")
        if Q:
            th = h("hindurch"); q = ss(h("riesig") - .1, th + .45, t); top = lerp(1090, -160, q); R = 1500; LO.schatten(Q, 540, top + R, R, 1., (120, 180, 255), 16); 520 < top + 200 and top > 200 and Q.halo(540, top, 700, (90, 150, 255), .4 * (1 - q)); inn = ss(th + .1, th + .8, t)
            if inn > 0: sterne(Q, 540, 560, 620 * (1.3 - .3 * inn), 430 * (1.3 - .3 * inn), 130, 5, inn); Q.halo(540, 640, 620, (70, 120, 255), .35 * inn)
            for i in range(12): u = (t * .9 + i * .381) % 1; xx = 70 + 85 * i; Q.trail([(xx, lerp(1130, 230, v)) for v in np.linspace(max(0, u - .13), u, 6)], (255, 190, 130), 8, .6 * sn(u * pi) * ss(h("gleitest"), h("gleitest") + .5, t))
            for nm, te, xx, gs in (("badeente", h("einfach") - .1, 845, .34), ("donut", h("Und") - .1, 760, .20)):      # faellt gemuetlich mit
                e = (t - te) / 2.3; 0 < e < 1 and Q.p(nm, xx + 26 * sn(t * 2), lerp(1120, 240, e), gs, rot=50 * sn(t * 1.6), a=ss(0, .12, e) * (1 - ss(.82, 1, e)), sh=.2)
            ay = 680 + 10 * sn(t * 1.7); Q.p("astronaut_idle", 520, ay, .98, rot=3 * sn(t * 1.3), sh=.2, frame=int(t * 30)); Q.p("tasse", 655, ay + 60, .26, rot=6 * sn(t * 1.9), sh=.2)
            for i in range(3): u = (t * .6 + i / 3) % 1; Q.trail([(645 + 12 * i + 9 * sn(v * 6 + t * 3 + i), ay + 22 - 62 * (u + v * .5)) for v in np.linspace(0, 1, 7)], (240, 240, 255), 9, .3 * sn(u * pi))
            if 260 < top < 1120: Q.tag("HORIZONT", 215, top + 6, 50, "blau", h("riesig") + .1)
            a = ss(h("merkst") - .1, h("merkst") + .15, t); Q.pfeil(325, 545, 325, 640, 14, (150, 230, 150), a); Q.pfeil(325, 790, 325, 890, 14, (150, 230, 150), a); Q.tag("überall fast\ngleicher Zug", 235, 715, 40, "gruen", h("merkst") - .05); Q.word("NICHTS.", 540, 330, 190, h("nichts") - .08, None, "gruen", .03, "pop")
        Q = P.teil(h[1] - .1, None, "zoom")
        if Q:
            m = h("mitten"); tb = h("Milchstrasse") + .05; e = max(0, t - m + .1); R = 470 * (1 + .02 * (t - h[1])) * math.exp(1.15 * ein(e / 1.5, 2)); ga = 1 - ss(tb - .1, tb + .5, t); Q.galaxie("galaxie", 540, 700, R, 56, 18, 5, ga); ga > .02 and Q.halo(540, 700, 260, (255, 226, 180), .6 * ga)
            if t < m + .4: Q.p("pin", 790, 780, .24, h[1] + .25, m, anchor="foot", inn="drop"); Q.tag("WIR", 790, 830, 46, "orange", h[1] + .4, m); Q.word("MILCHSTRASSE", 540, 320, 118, h[1] + .2, m + .25, "cream", .02, "pop")
            if t > tb - .1:
                r = 150 * back((t - tb + .1) / .5, 1.5); LO.loch(Q, 540, 720, r, 78); LO.gesicht(Q, 540, 720 - r * .16, r, "schlaf" if t < h("schwer") else "sanft", (0, 0)); n4 = h("Millionen"); v = 4e6 * ss(h("4") - .55, n4 + .1, t); tx = f"{int(v):,}".replace(",", "'")
                for i in range(12): u = (t * .42 + i / 12) % 1; b = i * 2.4 + 5 * u; rr = lerp(640, 120, u ** 1.3); f = ss(0, .12, u) * (1 - ss(.80, .98, u)); f > .05 and (Q.halo(540 + rr * cs(b), 720 + rr * .55 * sn(b), 46 * f, (255, 180, 70), .7), Q.planet("sun", 540 + rr * cs(b), 720 + rr * .55 * sn(b), 17 * f, sun=(0, 0)))
                Q.count(tx, 540, 315, 158, h("4") - .5); Q.tag("SONNEN", 540, 452, 58, "orange", h("Sonnen") - .1); Q.tag("Sagittarius A*", 600, 1080, 46, "dunkel", tb + .35)
        oxi()

    # ---------------------------------------------------------------- kein Zurueck
    def zurueck(P, t, oxi):
        h = Z["zurueck"]; ox = h[1]; tl = h("Nicht") - .08; Q = P.teil(h.a, tl, None, "links")
        if Q:
            LO.schatten(Q, 540, 1680, 1120, 1., (120, 230, 220), 14); Q.halo(540, 560, 640, (80, 220, 210), .25); Q.tag("RAND", 175, 640, 46, "blau", h.a + .1)
            sink = ss(h.a - .5, tl + .5, t); y = 765 + 265 * sink; a = 1 - .75 * ss(.75, 1, sink)
            for i in range(9): u = (t * 1.1 + i / 9) % 1; xx = 150 + 98 * i; Q.trail([(xx, 640 + 480 * v) for v in np.linspace(max(0, u - .14), u, 6)], (170, 150, 60), 7, .7 * sn(u * pi))
            Q.halo(600, y + 140, 150, (255, 140, 40), .8 * a); Q.pfeil(410, y - 70, 410, y + 120 + 14 * sn(t * 9), 32, (90, 90, 255), a * ss(h.a, h.a + .2, t)); Q.p("rakete_flug", 600 + 5 * sn(t * 50), y, .56, rot=4 * sn(t * 23), a=a, sh=.2); Q.tag("VOLLGAS!", 850, y - 60, 48, "orange", h("zurück") - .1); Q.word("NIE MEHR!", 540, 330, 165, h("nie") - .08, None, "rot", .03, "pop")
        Q = P.teil(tl, ox - .32, "rechts", "unten")
        if Q:
            LO.schatten(Q, 540, 1600, 930, 1., (120, 230, 220), 14); Q.halo(540, 680, 620, (255, 220, 120), .22)
            for i in range(6):      # Licht: will hinauf, wird mitgerissen
                x0 = 225 + 138 * i; e = (t - tl) - .07 * (i * 5 % 6); y0 = 1600 - math.sqrt(930 ** 2 - (x0 - 540) ** 2) + 66; f = lambda s: (x0 + (540 - x0) * .16 * s, y0 + 70 * s + 62 * s * s); s = max(0, e + .3) * 1.1; x, y = f(s); a = ss(0, .15, e) * (1 - ss(1100, 1190, y)); a > .03 and (Q.trail([(p[0], p[1] - 34) for p in [f(max(-.3, s - .75 + .07 * j)) for j in range(11)]], (110, 220, 255), 15, a * .8), photon(Q, x, y, 40, "wow" if s < 1.0 else "sad", (0, -1.), a))
            Q.word("NICHT EINMAL", 540, 285, 104, tl + .05, None, "cream", .02, "pop"); Q.word("LICHT!", 540, 435, 210, h("Licht") - .08, None, "gold", .03, "pop")
        Q = P.teil(ox - .32, None, "links")
        if Q:
            LO.loch(Q, 760, 560, 118, 82, 1., "blau"); LO.gesicht(Q, 760, 541, 118, "sanft", (-.8, .5)); Q.p("einbahn", 915, 1150, .50, None, anchor="foot"); Q.p("koffer", 660, 1085, .30, ox + .05, inn="drop"); Q.tag("NEIN!", 540, 330, 90, "rot", h("Ohne") - .05, rot=-6)
        oxi()

    # ---------------------------------------------------------------- Freunde
    def fenster(P, x, sc, innen, tint=(1, 1, 1)):
        """Kabinenwand mit Durchblick; innen(P, cx, cy) zeichnet die Aussicht"""
        cy = 960 - 295 * sc; hw, hh = 372 * sc, 292 * sc; a, b = P.xy(x - hw, cy - hh), P.xy(x + hw, cy + hh); r = [int(max(0, a[0])), int(max(0, a[1])), int(min(1080, b[0])), int(min(1920, b[1]))]
        if r[2] > r[0] and r[3] > r[1]: P.img[r[1]:r[3], r[0]:r[2]] = (30, 12, 12); sterne(P, x, cy, hw * 1.35, hh * 1.35, 90); innen(P, x, cy)
        X, Y, z = P.xy(x, 960); blit(P.img, prop("fensterwand")["spr"][0], X, Y, sc * z, 0, 1., tint=tint)
    def geist(P, x, y, s, rot_, a, fr=8, st=1.): dehn(P, "astronaut_float", x, y, s, 1., 1., 0, 8, a, fr, tint=(lerp(1, .42, rot_), lerp(1, .52, rot_), lerp(1, 1.12, rot_)))
    def freunde(P, t, oxi):
        h = Z["freunde"]; ox = h[3]; Q = P.teil(h.a, h[1] - .1, None, "links")
        if Q:
            e = t - h.a
            def aus(P, cx, cy): LO.loch(P, cx + 105, cy + 95, 66, 82); k = 1 - math.exp(-e * 1.15); geist(P, lerp(cx - 250, cx + 62, k), lerp(cy - 170, cy - 48, k), lerp(.60, .42, k), .5 * k, 1., int(40 * k))
            fenster(Q, 540, 1.04, aus); Q.p("astronautin_wave", 170, 1190, .80, None, anchor="foot"); Q.p("kosmonaut_point", 420, 1190, .74, h("Freunde") - .15, anchor="foot", inn="drop"); Q.tag("DEINE FREUNDE", 280, 770, 42, "orange", h("Freunde") - .05, h("nie") - .1); Q.word("NIE ANKOMMEN", 540, 270, 112, h("nie") - .08, None, "cream", .02, "pop"); Q.blase("Immer\nlangsamer!", 262, 735, 38, h("nie"))
        Q = P.teil(h[1] - .1, h[2] - .1, "rechts", "zoom")
        if Q:
            t0 = h[1] - .1; LX = 430; LO.loch(Q, LX, 1080, 60, 83); Q.p("csm", LX - 170, 385, .42, None, float_=8); Q.p("astronautin_idle", LX + 60, 400, .52, None, float_=8, phase=.3); Q.p("stoppuhr", LX + 165, 400, .22, None, float_=8, phase=.3, rot=8); geist(Q, LX, 880, .40, .35, 1., 12)
            for i, (ts, x0, x1, hub, k, txt, tag, col) in enumerate(((.05, 520, 515, 275, 3.4, "sofort da", "gruen", (255, 236, 150)), (h("braucht") - .15 - t0, 560, 590, 172, 1.5, "später", "orange", (255, 160, 64)), (h("länger") - .15 - t0, 610, 640, 62, .8, "viel später", "rot", (255, 70, 50)))):
                e = t - t0 - ts      # drei Lichtteilchen: je spaeter losgeschickt, desto langsamer kommen sie hinauf; das Schild wandert mit
                if e > 0: f = lambda q: (lerp(x0, x1, 1 - math.exp(-k * max(0, q))) + 9 * sn(q * 5 + i), 842 - hub * (1 - math.exp(-k * max(0, q)))); X, Y = f(e); Q.trail([f(e - .45 + .03 * j) for j in range(16)], col[::-1], 12, .9 * ss(0, .3, e)); [Q.trail([(X, Y + 44 + 16 * m), (X, Y + 52 + 16 * m)], col[::-1], 8, .5) for m in range(3)]; photon(Q, X, Y, 40, ("happy", "wow", "sad")[i], (0, -.6), ss(0, .15, e), col); Q.tag(txt, X + (172, 142, 206)[i], Y, 46, tag, t0 + ts + .05)
        Q = P.teil(h[2] - .1, ox - .32, "zoom", "links")
        if Q:
            tf, tv = h("frierst"), h("verblasst"); z_ = ss(h[2] - .1, tv + .8, t); LO.loch(Q, 540, 885, 150 + 8 * z_, 84, tempo=1.); k = ss(h[2] - .1, tf + .25, t); vb = ss(tv - .15, tv + .75, t); e_ = min(t, tf + .3); geist(Q, 540 + 6 * sn(e_ * 2), lerp(400, 462, k), .62, lerp(.25, 1, ss(tf, tv, t)), 1 - .78 * vb, 14 + 30 * min(0, t - tf - .3) if t < tf + .3 else 14)
            Q.halo(540, 540, 330, (255, 60, 40), .55 * ss(tf, tv, t) * (1 - .6 * vb)); Q.word("EINGEFROREN", 540, 300, 128, tf + .02, tv - .15, "eis", .02, "pop"); Q.word("VERBLASST…", 540, 300, 136, tv - .02, None, "rot", .03, "pop")
            a = back((t - tf - .2) / .3, 2) * (1 - vb); a > .05 and [Q.trail([(810 + d, 560 - 62 * a), (810 + d, 560 + 62 * a)], (255, 240, 225), 34, 1.) for d in (-34, 34)]
        Q = P.teil(ox - .32, None, "rechts")
        if Q:
            LO.loch(Q, 790, 800, 100, 84); geist(Q, 790, 525, .46, 1., .22 + .06 * sn(t * 5), 14); Q.p("radio", 830, 1085, .46, ox - .1, inn="drop"); [Q.bahn(830, 1060, 120 + 150 * ((t * .8 + i / 3) % 1), .8, (255, 190, 120), .7 * (1 - (t * .8 + i / 3) % 1), 1., 5) for i in range(3)]; Q.tag("KEIN EMPFANG", 760, 345, 52, "grau", h("Hört") - .1)
        oxi()

    # ---------------------------------------------------------------- Schluss
    def ende(P, t, oxi):
        h = Z["ende"]; ox = h[2]; tn = h("hier"); Q = P.teil(h.a, h[1] - .1, None, "oben")
        if Q:
            w = h("Wahrheit"); lk = ss(h.a + .1, h("Wahrheit") - .1, t); x = 540; X, _, _z = Q.xy(540, 0); X = int(cl(X, 0, 1080)); L = Q.img[:, X:]
            if L.shape[1]: L[:] = (L * .18).astype(np.uint8)
            LO.loch(Q, 270, 860, 74, 84, .9); geist(Q, 270, 590, .50, .9, .55, 14)
            if X < 1080:
                q = (t - h.a) * .9; m = Q.img[:, :X].copy()
                for i in range(7): u = ((t * .55 + i / 7) % 1); Q.bahn(810, 620 + 40 * u, 60 + 420 * u ** 1.6, 1., (255, 170, 90), .75 * sn(u * pi), 1., 5)
                yf = lerp(560, 800, ss(h.a, h.z, t)); [Q.trail([(810 + dx, yf - 330 + dx * .1), (810 + dx * .8, yf - 130)], (255, 220, 170), 8, .7) for dx in (-90, 0, 90)]; Q.p("astronaut_shock", 810, yf, .60, rot=8 * sn(t * 4), sh=.2); Q.img[:, :X] = m
            Q.trail([(540, 240), (540, 1160)], (230, 240, 255), 12); Q.tag("FÜR SIE", 270, 330, 56, "blau", h.a + .05); Q.tag("IN WAHRHEIT", 805, 330, 54, "orange", w - .1); Q.word("LÄNGST DRIN!", 808, 1090, 112, h("längst") - .05, None, "gold", .02, "pop", maxw=470)
        Q = P.teil(h[1] - .1, ox - .2, "unten", "links")
        if Q:
            dunkel(Q, .45 * ss(h[1] - .1, h[1] + .3, t))
            if t < tn + .1:
                for i in range(9): u = ((t * .5 + i / 9) % 1); Q.bahn(560, 1040, 40 + 860 * u ** 1.7, 1., (255, 150, 80), .8 * sn(u * pi), 1., 6)
                k = ss(h("Rand"), tn, t); s2 = k ** 1.4; dehn(Q, "astronaut_shock", 560, lerp(560, 480, s2), .86, 1 + 1.15 * s2, lerp(1, .42, cl(1.3 * s2)), 24 * s2, 8 * sn(t * 3) * (1 - s2))
            ts = h("Sekunden"); n = 13 * ss(h[1] + .1, ts + .12, t); Q.p("stoppuhr", 200, 540, .56, h[1] - .05, tn - .1, inn="drop", frame=UHR(n)); Q.word(f"{int(n + .01)} s", 540, 315, 190 * (1 + .12 * math.exp(-max(0, t - ts - .1) * 7) if t > ts + .1 else 1), -5, tn - .1, "gold", 0, "pop", fixed=True, shine=-9) if t > h[1] - .1 else None; Q.tag("laut NASA-\nSimulation\n(4,3 Mio. Sonnen)", 865, 600, 34, "dunkel", ts, tn - .1)
            if t > tn - .05: tell(Q, t, 570, 860, tn, 1.0, .9); Q.word("AUCH NUDEL!", 540, 320, 140, tn + .1, None, "gold", .02, "pop")
        lo = T - .75; Q = P.teil(ox - .2, lo + .1, "rechts", "unten")
        if Q: Q.halo(780, 900, 480, (255, 190, 90), .5); tell(Q, t, 790, 985, None, .74, .72); Q.word("SCHON WIEDER", 540, 320, 112, h("wieder") - .1, lo - .1, "gold", .02, "pop")
        if t > lo - .1: Q = P.teil(lo + .1, None, "zoom"); Q and sturz(Q, t, t - T)
        oxi()

    H_, K_, N_, R_, U_, F_, E_ = (Z[k] for k in ("hook", "klein", "nudel", "riese", "zurueck", "freunde", "ende")); mi = (600, 700)
    return dict(
        scenes=dict(hook=hook, klein=klein, nudel=nudel, riese=riese, zurueck=zurueck, freunde=freunde, ende=ende),
        cam=[(0, (0, 0, 1.0)), (H_[1] - .2, (0, 0, 1.05), 4., "ease"), (H_[1] + .2, (0, 0, 1.)), (K_.a, (0, 0, 1.)), (K_[1] - .2, (0, 0, 1.05), 3., "ease"), (K_[1] + .3, (0, 0, 1.)), (N_.a, (0, 0, 1.)), (N_("Länge") - .1, (0, 0, 1.07), 4., "ease"), (N_("Länge") + .3, (0, 0, 1.)), (N_.z, (0, 0, 1.)), (T, (0, 0, 1.))],
        shake=[(H_("schlimmer"), 16), (K_("zerreisst") + .42, 20), (N_("eine") + .25, 16), (E_("hier") + .27, 16), (K_("schwer"), 10)], rumble=[(N_("Füssen"), N_("Länge"), 4), (H_("kleine"), H_.z, 3), (U_("zurück"), U_("Nicht"), 4)], blur=[], warp=[(.05, .5), (R_("mitten"), 1.3)], flash=[(K_("zerreisst") + .42, .22), (R_("Milchstrasse") + .05, .22)],
        mood="mysterious", counter=None, theme=dict(hook="space", klein="dusk", nudel="cold", riese="deep", zurueck="teal", freunde="rose", ende="space"), trans=dict(klein="left", nudel="left", riese="up", zurueck="right", freunde="zoom", ende="left"),
        oxi=oxi_plan(V, [(H_.a, "klein_links", "shock", "wow", dict(zu=(560, 700))), (H_("Was"), None, "think", "think", dict(zu=(560, 760))), (H_[1], "klein_rechts", "point", "think", dict(zu=(690, 640))), (H_("kleine"), None, "shock", "wow", dict(zu=(285, 955), huepf=True)),
                         (K_.a, "klein_links", "up", "wow", dict(zu=(600, 400))), (K_("zerreisst") + .3, None, "hug", "sad", dict(zu=(600, 600), huepf=True)), (K_[1], None, "side", "think", dict(zu=(540, 700))), (K_("kein"), None, "shrug", "meh", dict(zu=(540, 1000))), (K_[2], (110, 1165, .34), "think", "think", dict(zu=(560, 850))), (K_("aber"), (110, 1165, .37), "side", "wow", dict(zu=(540, 900))),
                         (N_.a, "klein_links", "side", "wow", dict(zu=(600, 700))), (N_("Länge"), None, "shock", "wow", dict(zu=(600, 600))), (N_("Nudel"), None, "up", "joy", dict(zu=(570, 760), huepf=True)), (N_[2], (530, 1172, .34), "up", "happy", dict(zu=(540, 700))),
                         (R_.a, "klein_rechts", "pointL", "think", dict(zu=(520, 700))), (R_("merkst"), None, "shrug", "meh", dict(zu=(520, 700))), (R_[1], "klein_links", "up", "wow", dict(zu=(540, 700))), (R_("4"), None, "shock", "wow", dict(zu=(540, 600), huepf=True)),
                         (U_.a, "klein_links", "side", "sad", dict(zu=(600, 850))), (U_("Licht"), None, "shock", "wow", dict(zu=(540, 800))),
                         (F_.a, "rechts", "wave", "happy", dict(zu=(560, 620))), (F_("nie"), None, "think", "wow", dict(zu=(560, 640))), (F_[1], (140, 1165, .37), "side", "wow", dict(zu=(430, 700))), (F_[2], "klein_links", "side", "wow", dict(zu=(540, 620))), (F_("verblasst"), None, "sad", "sad", dict(zu=(540, 620))),
                         (F_[3] - .28, "gross_links", "up", "wow", dict(zu=(700, 700), huepf=True)), (F_("mich"), None, "talk", "sad", dict(zu=(760, 760))),
                         (E_.a, (540, 1175, .001), "point", "wow", dict(zu=(800, 620))), (E_[1], "klein_links", "side", "wow", dict(zu=(560, 640))), (E_("Nudel"), None, "shock", "wow", dict(zu=(570, 760), huepf=True)), (E_[2] - .28, "gross_links", "shrug", "meh", dict(zu=(700, 700))), (E_("Doch"), None, "talk", "joy", dict(zu=(760, 800), huepf=True)), (T - .72, "klein_links", "shock", "wow", dict(zu=(560, 700)))],
                     hops=[], spins=[]),
        sfx=ton("sl-reise-3d", dazu=[(.02, "whoosh", .30)]))     # nach der Regie: python3 ablaeufe.py ton sl-reise-3d
