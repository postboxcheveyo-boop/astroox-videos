"""zwei-sonnen: Oxi unter zwei Sonnen (Kepler-16b), 26.12.2026. Solarheizung mit laufender Anzeige, zwei Schatten (echter Umriss), Loch in der Sonne, 100 Waermepunkte, Kerzen gegen Lagerfeuer, zwei Jacken.
Zum Wiederverwenden: welt(P, lg, lk, ...) Mond mit zwei Sonnen, Bodenlicht aus beiden Sternen gerechnet · schatten() Oxis Umriss als farbiger Schatten am Boden · stern2() eingefaerbter Stern · bahnen() Doppelstern mit Planet von oben im Massstab."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, W, H
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
_z = dict(t=0., brille=[]); _gesicht = S3.draw_face
def _mitbrille(b, grid, *a, **k):      # Sonnenbrille auf: vom Gesicht nur den Mund zeichnen
    v = b.copy() if any(p <= _z["t"] < q for p, q in _z["brille"]) else None; o = _gesicht(b, grid, *a, **k)
    if v is not None: g = np.array(grid, float).reshape(7, 9, -1)[..., :2]; p, q = g[4, 0] * .7 + g[3, 0] * .3, g[4, 8] * .7 + g[3, 8] * .3; yy, xx = np.mgrid[0:b.shape[0], 0:b.shape[1]]; m = yy < p[1] + (xx - p[0]) * (q[1] - p[1]) / (q[0] - p[0]); b[m] = v[m]
    return o
S3.draw_face = _mitbrille
S3.THEMES.update(zs_tag=((10, 10, 34), (44, 30, 74), (120, 66, 80), (26, 18, 50), (140, 90, 110)), zs_rot=((10, 5, 18), (46, 12, 30), (104, 26, 36), (22, 8, 24), (130, 50, 60)), zs_heim=((96, 56, 34), (176, 110, 66), (214, 146, 90), (120, 72, 44), (220, 160, 110)), zs_kalt=((8, 18, 48), (24, 64, 124), (70, 130, 190), (14, 34, 78), (100, 160, 210)))
ORG, ROT = (255, 158, 62), (255, 74, 40)

# ------------------------------------------------------------------ Helfer
def tp(P, name, x, y, s, tint=(1, 1, 1), rot=0., frame=None, a=1., fps=30, flip=False, foot=False, phase=0., sh=0., sx=1.):      # tint = BGR
    q = prop(name); sp = q["spr"][int((P.t + phase) * fps) % q["n"] if frame is None else int(frame) % q["n"]]; X, Y, z = P.xy(x, y); ay = sp.h * .985 if foot else None
    if sh: S = sp.shadow(); S3.blit(P.img, S, X + 14 * s * z, Y + 26 * s * z, s * z * 4, rot, sh * a, None if ay is None else S.w / 2, None if ay is None else (ay + 60) / 4, sx)
    S3.blit(P.img, sp, X, Y, s * z, rot, a, None, ay, (-1 if flip else 1) * sx, tint=tint)
def himmel(P, oben, unten, a=1., y0=-100, y1=1300):
    x0, o_, _ = P.xy(-120, -700); x1, u_, _ = P.xy(1200, 2600); l, r, o, u = max(0, int(x0)), min(W, int(x1)), max(0, int(o_)), min(H, int(u_))
    if r <= l or u <= o or a < .01: return
    A, B = P.xy(0, y0)[1], P.xy(0, y1)[1]; g = np.clip((np.arange(o, u) - A) / (B - A), 0, 1)[:, None]; f = (np.array(oben[::-1]) * (1 - g) + np.array(unten[::-1]) * g)[:, None]; z = P.img[o:u, l:r]
    z[:] = np.broadcast_to(f, z.shape).astype(np.uint8) if a > .99 else (z * (1 - a) + f * a).astype(np.uint8)
def ruhig(P, k=.60, a=1130):      # unter dem Untertitel abdunkeln
    g = 1 - (1 - k) * np.clip((np.arange(a, H) - a) / 240, 0, 1); z = P.img[a:H]; z[:] = cv2.multiply(z, np.broadcast_to((g * 255).astype(np.uint8)[:, None, None], z.shape), scale=1 / 255)
def nachhall(P):
    for c in P.st.cap:
        e = (P.t - c["t1"]) / .16
        if 0 <= e < 1: sp = P.st.cap_img(c, len(c["w"]) - 1); S3.blit(P.img, sp, 540, 1165 + sp.h / 2, 1., 0, 1 - e)
def stern2(P, x, y, R, art="g", a=1., hell=1., schein=1.):
    """Kepler-16 A («g», orange) oder B («k», rot) mit lebendigem Schein"""
    if a < .01 or R < 2: return
    c, nm, ti = (ORG, "stern_orange", (.50, .74, 1.06)) if art == "g" else (ROT, "stern_rot", (.72, .82, 1.0)); t = P.t
    if schein: P.halo(x, y, R * (2.9 + .12 * sn(t * 3)), c, .72 * a * schein); P.strahlen(x, y, R * 2.2, c, 14, .40 * a * schein, 6); P.strahlen(x, y, R * 1.8, c, 9, .34 * a * schein, -8)
    s = S3.planet_img(nm, R, t * 9 if art == "g" else -t * 11, 5); X, Y, z = P.xy(x, y); S3.blit(P.img, s, X, Y, R * z / s.R, 0, a, tint=tuple(v * hell for v in ti))
def funken(P, x0, y0, x1, y1, col, n=9, a=1., v=1.1, r=9):      # Licht stroemt von der Sonne zur Platte
    for i in range(n): u = (P.t * v + i / n) % 1; P.halo(lerp(x0, x1, u), lerp(y0, y1, u) - 30 * sn(pi * u), r * 3.2, col, a * sn(pi * u))
def licht(lg, lk):      # BGR-Faerbung aller Dinge am Boden: orange + rot + ein Rest Sternenlicht
    r = np.array([.055, .060, .115]) + lg * np.array([.93, .74, .54]) + lk * np.array([.34, .10, .085]); return tuple(float(v) for v in r[::-1])
_st = np.random.default_rng(5).uniform(0, 1, (130, 4)); _H0 = 830      # Hoehe der Horizontlinie in der Bildmitte
def welt(P, lg=1., lk=1., g=(300, 430, 118), k=(790, 345, 40), dy=0., planet=(930, 700, 150), gh=1., kh=1.):
    """Mond unter zwei Sonnen. lg/lk = Licht der grossen/kleinen Sonne am Boden (0..1), g/k = (x, y, R) am Himmel, untergehen = y gross; dy = Boden tiefer"""
    t = P.t; himmel(P, (8, 8, 30), tuple(int(v) for v in np.array((14, 14, 38)) + lg * np.array((104, 50, 44)) + lk * np.array((34, 4, 6))), 1., -60, _H0 + 60 + dy); vis = 1 - .62 * lg
    for x, y, q, w in _st:
        X, Y, _ = P.xy(x * 1160 - 40, y * 900); xi, yi = int(X), int(Y)
        if 6 < xi < W - 6 and 6 < yi < H - 6: f = vis * (.3 + .7 * q) * (.65 + .35 * sn(t * (3 + 4 * w) + w * 40)); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int((1.2 + 2.2 * q * q) * 16), tuple(float(b_ + (c - b_) * cl(f)) for c, b_ in zip((255, 236, 220), P.img[yi, xi])), -1, cv2.LINE_AA, 4)
    if planet: x, y, R = planet; s = S3.planet_img("exo_gestreift", R, t * 3, 10, (-58, 26)); X, Y, z = P.xy(x, y); f = .16 + .84 * max(lg, .20 * lk); S3.blit(P.img, s, X, Y, R * z / s.R, 0, 1, tint=tuple(f * v for v in ((.80, .90, 1.05) if lg > .3 else (.5, .55, 1.1))))
    g and stern2(P, *g, "g", 1., gh); k and stern2(P, *k, "k", 1., kh); tp(P, "moonfloor", 540, 1347 + dy, 1.08, licht(lg, lk)); flirren(P, .25 + .75 * lg)
_fl = np.random.default_rng(9).uniform(0, 1, (46, 5))
def flirren(P, a=1., col=(255, 226, 190), y0=300, y1=1200):
    """Staubkoernchen treiben im Sonnenlicht ueber den Boden"""
    t = P.t
    for i, (x, y, v, r, w) in enumerate(_fl): u = (x * 1300 + t * (70 + 150 * v)) % 1300 - 110; P.halo(u, lerp(y0, y1, y) + 26 * sn(t * (1 + w) + i), 9 + 15 * r, col, a * (.40 + .35 * sn(t * (2 + 3 * w) + i)))
def schnuppe(P, t0, x, y, dx=360, dy=130):
    e = (P.t - t0) / .7
    if 0 < e < 1.25: k, q = cl(e), cl(e - .28); P.trail([(x + dx * lerp(q, k, i / 9), y + dy * lerp(q, k, i / 9)) for i in range(10)], (255, 236, 214), 9, 1 - ss(.95, 1.25, e))
def heizung(P, x, y, s, k, tint=(1, 1, 1)):
    """Solarheizung; k = 0 kalt .. 1 glueht"""
    k = cl(k); tp(P, "solarheizung", x, y, s, tint, frame=round(12 * k), foot=True, sh=.4); hx, hy = x - 10 * s, y - 235 * s
    if k > .04: P.halo(hx, hy, 330 * s * (1 + .05 * sn(P.t * 11)), (255, 84, 24), .62 * k); [P.trail([(hx + (i - 1) * 120 * s + 16 * s * sn(P.t * 5 + j * .9 + i), hy - (120 + 34 * j + (P.t * 90 + 40 * i) % 90) * s) for j in range(6)], (70, 130, 255), 9 * s * 2, .42 * k) for i in range(3)]
def mal(P, tint):      # ganzes Bild (samt Oxi) einfaerben, tint = BGR
    if max(abs(v - 1) for v in tint) > .01: P.img[:] = cv2.multiply(P.img, tuple(float(v) for v in tint) + (1.,))
def zitter(P, oxi):      # Oxi schlottert
    F_ = P.fixed; c = F_.cam; F_.cam = (c[0] + 7 * sn(P.t * 62), c[1]) + tuple(c[2:]); oxi(); F_.cam = c
def oxi_licht(oxi, tint):      # Oxi im gleichen Licht wie der Boden
    alt = S3.blit; S3.blit = lambda *a, **k: alt(*a, **{**k, "tint": tint})
    try: oxi()
    finally: S3.blit = alt
def _oxilage(P):
    t = P.t; O = st.D["oxi"]; d = st.oxi and st.oxi.get(str(min(st.N - 1, int(t * S3.FPS))))
    if not d: return None
    x, y, sc = track(O["pos"], t); y += 9 * sn(t * 2.1) * (sc / .5); X, Y, z = P.fixed.xy(x, y, .35); return d, X, Y, sc * z * 900 / st.oxi.get("h", 900)
def schatten(P, vx, vy, mal_=(.12, .12, .34), dazu=(6, 4, 34), k=1.):
    """Oxis echter Umriss als Schatten am Boden: vx, vy = wohin ein Punkt der Hoehe 1 faellt; mal_ / dazu = Farbe im Schatten (BGR)"""
    q = _oxilage(P)
    if q is None or k < .01: return
    d, X, Y, sc = q; im = cv2.imread(f"{st.dir}/oxi3d/{d['img']}", -1)[..., 3]; fx, fy = d["foot"]; Y -= 14 * sc
    M = np.float32([[sc, -vx * sc, X - fx * sc + fy * vx * sc], [0, -vy * sc, Y + fy * vy * sc]]); m = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA); m = cv2.GaussianBlur(m, (0, 0), 3.2).astype(np.float32)[..., None] / 255 * k
    y, x = np.nonzero(m[..., 0] > .004)
    if not len(y): return
    r = slice(y.min(), y.max() + 1), slice(x.min(), x.max() + 1); z = P.img[r].astype(np.float32); m = m[r]; P.img[r] = np.clip(z * (1 - m) + (z * np.float32(mal_) + np.float32(dazu)) * m, 0, 255).astype(np.uint8)
def oxibrille(P, k):
    t = P.t; q = _oxilage(P)
    if q is None or k < .02: return
    d, X, Y, sc = q; O = st.D["oxi"]
    for h in O.get("hops", []): u = (t - h - .06) / .36; Y -= 4 * u * (1 - u) * 120 * track(O["pos"], t)[2] / .5 if 0 < u < 1 else 0
    fx, fy = d["foot"]; g = np.array(d["grid"], float).reshape(7, 9, -1)[..., :2]; m = g[2, 4] * .85 + g[3, 4] * .15; e = g[3, 7] - g[3, 1]; b = float(np.hypot(*e)); sp = prop("sonnenbrille")["spr"][0]; S3.blit(P.img, sp, X + (m[0] - fx) * sc, Y + (m[1] - fy) * sc - 420 * (1 - k), b * 1.52 * sc / sp.w, math.degrees(math.atan2(e[1], e[0])), min(1, k * 3))
def linie(P, a, b, th, col, al=1.):
    (x0, y0, z), (x1, y1, _) = P.xy(*a), P.xy(*b); ov = P.img.copy() if al < .99 else P.img; cv2.line(ov, (int(x0 * 8), int(y0 * 8)), (int(x1 * 8), int(y1 * 8)), tuple(col[::-1]), max(1, int(th * z)), cv2.LINE_AA, 3); al < .99 and cv2.addWeighted(ov, al, P.img, 1 - al, 0, P.img)
def ring(P, x, y, r, col, th=3, al=.7, n=64):
    X, Y, z = P.xy(x, y); ov = P.img.copy(); [cv2.ellipse(ov, (int(X * 16), int(Y * 16)), (int(r * z * 16),) * 2, 0, i * 360 / n, (i + .55) * 360 / n, col[::-1], th, cv2.LINE_AA, 4) for i in range(n)]; cv2.addWeighted(ov, al, P.img, 1 - al, 0, P.img)
# Kepler-16 im Massstab: Abstand der Sterne 0,224 AE, Schwerpunkt teilt ihn nach den Massen 0,69 : 0,20; Planet 0,705 AE; Umlaufzeiten 41,08 und 228,8 Tage
AE = 545.; RA, RB, RP = .224 * .203 / .893 * AE, .224 * .690 / .893 * AE, .705 * AE
def bahnen(P, x, y, tage):
    """Blick von oben; nach 50,07 Tagen steht die kleine Sonne vom Planeten aus wieder genau vor der grossen"""
    wp = 2 * pi * tage / 228.78 - .32; wb = 2 * pi * tage / 41.08 - .32; ring(P, x, y, RP, (150, 170, 240), 4, .6, 72); ring(P, x, y, RB, (255, 110, 80), 3, .45, 36); p = (x + RP * cs(wp), y - RP * sn(wp)); b = (x + RB * cs(wb), y - RB * sn(wb)); a = (x - RA * cs(wb), y + RA * sn(wb))
    d = abs((wb - wp + pi) % (2 * pi) - pi); k = 1 - ss(.05, .28, d)
    if k > .02: linie(P, a, p, 13 + 5 * sn(P.t * 16), (255, 224, 140), .8 * k)
    stern2(P, *a, 56, "g", 1., 1., .7); stern2(P, *b, 25, "k", 1., 1., .8); P.planet("exo_gestreift", *p, 42, lon=tage * 9, sun=(-90, 10)); return p, k

# ------------------------------------------------------------------ Regie
def direct(V):
    Z = worte(V); T = V.dur; HK, OR, SA, LO, AB, LS, EN = (Z[k] for k in ("hook", "ort", "schatten", "loch", "abend", "loesung", "ende"))
    pk, hz = HK[1] - .12, HK[2] - .12; _z["brille"] = [(-1, pk), (hz, OR.a)]
    ecl0, ecl1 = LO[1] - .10, LO.z      # Finsternis am Boden
    unter = AB("unter") + .10; aus = AB[2] - .25
    STUF = [(HK("Heizung") - .1, 0), (HK("Sonnenlicht") + .55, 100), (LO("Viertel") + .45, 75), (AB.a + .05, 100), (AB("Nein") + .95, 4), (AB("gefroren") + .10, 0)]
    stufen = lambda t: STUF if t >= AB.a else STUF[:3] + [(T + 90 + i, w) for i, (_, w) in enumerate(STUF[3:])]
    mess = lambda P, t1=None: P.anzeige(stufen(P.t), "%", vor="HEIZUNG ", farben=((255, 90, 40), (70, 150, 255)), y=178, t1=t1)
    warm = lambda t: ss(HK("Heizung"), HK("Sonnenlicht") + .4, t)

    def hook(P, t, oxi):
        _z["t"] = t; h = HK; fr = h("erfrierst") - .10
        Q = P.teil(0, pk, None, "links")
        if Q:
            k = ss(fr - .1, fr + .45, t); p1 = back((t - .0) / .4, 2) if t < .4 else 1; q1 = 1 + .16 * math.exp(-abs(t - h("zwei") - .1) * 7); welt(Q, 1, 1, (320, 470, 128 * q1), (770, 400, 46 * q1), planet=(980, 690, 130)); tp(Q, "sonnenschirm", 800, 1010, .86, licht(1, 1), frame=0, sh=.3); tp(Q, "liegestuhl", 770, 1160, .60, licht(1, .6), foot=True, sh=.4); oxi(); oxibrille(P, 1.)
            Q.word("2 SONNEN", 540, 215, 168, -.6, fr - .10, "gold", .03, "pop")
            if k > .01: P.extrem("kaelte", .95 * k * (1 - ss(pk - .30, pk - .04, t))); Q.word("ERFRIERST!", 540, 640, 164, fr, None, "eis", .025); Q.burst(540, 640, fr + .05, 34, "ice", 560, 1.0, 3)
        Q = P.teil(pk, hz, "rechts", "oben")
        if Q:
            himmel(Q, (120, 74, 46), (214, 150, 96)); [linie(Q, (x, -400), (x, 2600), 5, (104, 62, 38), .55) for x in range(-40, 1160, 150)]; tp(Q, "garderobe", 540, 330, .86, sh=.35, frame=0); kj = h("keine") - .05; sw = 5 * sn(t * 3) + (11 * math.exp(-(t - kj) * 2.4) * sn((t - kj) * 13) if t > kj else 0); g_ = 1 + (.14 * math.exp(-(t - kj) * 4) if t > kj else 0); tp(Q, "daunen_rot", 540, 510, .62 * g_, rot=sw, frame=10, sh=.4);
            Q.p("koffer_offen", 560, 1140, 1.06, None, anchor="foot", frame=0); c0 = h("Sonnencreme") - .1
            if t > c0: e = eout((t - c0) / .45); tp(Q, "sonnencreme", lerp(980, 600, e), lerp(620, 905, e) - 260 * sn(pi * e), .54, rot=360 * (1 - e) + 8 * sn(t * 3), sh=.3)
            for nm, ta, zx, zs in (("badehose", h("Warum") + .02, 440, .40), ("kokosdrink", h("Warum") + .42, 700, .42)):
                if t > ta: e = eout((t - ta) / .5); tp(Q, nm, lerp(1180, zx, e), lerp(420, 930, e) - 300 * sn(pi * e), zs, rot=-300 * (1 - e) + 6 * sn(t * 4 + zx), sh=.3)
            Q.burst(600, 900, c0 + .42, 16, "star", 240, .7, 2, size=.6); Q.tag("VERGESSEN!", 540, 612, 52, "rot", h("Jacke") - .02, None, rot=-7); oxi()
        Q = P.teil(hz, None, "unten")
        if Q:
            w = warm(t); welt(Q, 1, 1, (330, 455, 122), (770, 385, 44), planet=(985, 590, 76)); ob = ss(h[3] - .35, h[3], t); hx = lerp(690, 830, ob); lst = ss(h("braucht") - .1, h("Sonnenlicht") + .1, t); heizung(Q, hx, 1120, lerp(.50, .42, ob), w, licht(1, .5)); lst > .01 and [funken(Q, sx, sy, hx + 20, 760, c, 8, lst * (1 - .35 * ob)) for sx, sy, c in ((400, 520, ORG), (760, 430, ROT))]
            oxi(); oxibrille(P, 1.)
            if t > h[3]: Q.p("sonnencreme", 590, 960, .40, h[3] + .1, rot=14 + 8 * sn(t * 9)); Q.burst(330, 455, h("Doppelt"), 20, "star", 330, .8, 4, size=.7)
        mess(P); ruhig(P); nachhall(P)

    def ort_(P, t, oxi):
        _z["t"] = t; h = OR; c1 = h[1] - .14; mo = h("Also") - .12
        Q = P.teil(h.a, c1, None, "links")
        if Q:
            u = (t - h.a) * .55 + 2.2; a = (600 - 30 * cs(u), 420 + 9 * sn(u)); b = (600 + 150 * cs(u), 420 - 40 * sn(u)); vorn = sn(u) < 0
            for q in ((b, 30, "k"), (a, 78, "g")) if not vorn else ((a, 78, "g"), (b, 30, "k")): stern2(Q, *q[0], q[1], q[2])
            k = back((t - h.a - .25) / .5, 1.4); Q.planet("exo_gestreift", 640, 800, 232 * k + 1, lon=t * 7, sun=(-14, 48), glow=(120, 190, 210)); Q.eyes(640, 812, 232 * k + 1, "happy", t); Q.word("KEPLER-16b", 540, 245, 142, h("Kepler") - .08, None, "gold", .03, "pop"); Q.stempel("ECHT!", 830, 985, h("wirklich") - .02, None, "gruen", 84, -10)
            e0 = h("245") - .10
            if t > e0:
                r = ss(e0 + .2, h("entfernt") - .1, t); A, B_ = (165, 640), (415, 770); Q.planet("earth", *A, 62 * back((t - e0) / .35, 1.8) + 1, lon=20 + t * 12); L = [(lerp(A[0] + 70, B_[0], i / 24), lerp(A[1] + 26, B_[1], i / 24) - 60 * sn(pi * i / 24)) for i in range(int(24 * r) + 1)]; [Q.halo(*p, 24, (255, 220, 150), .85) for p in L]; Q.tag(f"{int(245 * r)} Lichtjahre", 300, 520, 54, "blau", e0 + .05)
            oxi()
        Q = P.teil(c1, mo, "rechts", "oben")
        if Q:
            Q.planet("exo_gestreift", 540, 1330, 556, lon=t * 9, sun=(-30, 40), glow=(120, 190, 210)); f0 = h("keinen") - .15; e = max(0, t - f0)
            y = 330 + 620 * e * e * 1.25; sink = ss(960, 1240, y); y < 1360 and tp(Q, "liegestuhl", 540 + 20 * sn(t * 4), y, .62, rot=46 * e * (1 - sink * .4) - 14, a=1 - ss(1060, 1170, y))
            for i in range(9): q = i / 8; bz = math.exp(-((q - .5) / .22) ** 2) * 60 * sn(cl((t - f0 - .85) / .7) * pi); tp(Q, "wolke", 60 + 960 * q + 26 * sn(t * .8 + i), 1010 + 70 * abs(q - .5) * 2 - bz + 10 * sn(t * 1.3 + i * 2), .78, (.95, .93, .80), frame=i * 5)
            for i in range(10): q = i / 9; tp(Q, "wolke", 20 + 1040 * q - 20 * sn(t * .7 + i), 1130 + 6 * sn(t * 1.5 + i), .92, (.86, .82, .66), frame=i * 7)
            Q.word("NUR GAS!", 540, 250, 170, h("festen") - .05, None, "cream", .03, "pop"); oxi()
        Q = P.teil(mo, None, "unten")
        if Q:
            la = h("zum") - .10; Q.planet("exo_gestreift", 890, 470, 150, lon=t * 5, sun=(-40, 30)); stern2(Q, 210, 330, 60, "g"); stern2(Q, 420, 280, 22, "k"); k = back((t - mo - .1) / .5, 1.5); Q.halo(540, 830, 430, (200, 200, 255), .4); mo_ = S3.planet_img("moon", 262, t * 6, 8, (-46, 30)); mx, my, mz = Q.xy(540, 850); S3.blit(Q.img, mo_, mx, my, (262 * k + 1) * mz / mo_.R, 0, 1, tint=(.88, .98, 1.42)); Q.p("flagge_mond", 600, 610, .42, la + .15, anchor="foot", inn="drop"); Q.stempel("ERFUNDEN", 560, 900, h("erfinden") - .02, None, "lila", 84, -9); oxi()
        ruhig(P); nachhall(P)

    def schatten_(P, t, oxi):
        _z["t"] = t; h = SA; s0 = h("Schatten") - .55; go, kr = h("orange") - .05, h("rot") - .05; gl = ss(h[2] - .2, h[2] + .2, t); fb = ss(h("kleine", 2) - .1, h("rot", 2) + .1, t)
        g, k = (215, 540, 122 * (1 + .14 * math.exp(-abs(t - go) * 6))), (850, 490, 44 * (1 + .22 * math.exp(-abs(t - kr) * 6))); welt(P, 1, 1, g, k, planet=(985, 720, 84)); m1, m2 = ss(s0, s0 + .5, t), ss(s0 + .35, s0 + .85, t)
        schatten(P, -.60, .46, (.80, .78, .74), (0, 0, 0), m2); schatten(P, .74, .50, (.10, .10, lerp(.16, .40, fb)), (5, 4, lerp(8, 56 + 34 * gl * (.5 + .5 * sn(t * 9)), fb)), m1)
        if fb > .02 and gl < .9: funken(P, 830, 530, 690, 1070, ROT, 12, fb * (1 - gl), 1.3, 11)
        P.tag("orange", 215, 722, 54, "orange", go, h[1] - .2); P.tag("rot", 850, 592, 54, "rot", kr, h[1] - .2); P.word("2 SCHATTEN", 540, 215, 150, s0 + .05, h[1] - .15, "cream", .025, "pop"); P.word("ROTER SCHATTEN", 540, 356, 86, h("rot", 2) - .30, None, "rot", .02, "pop"); schnuppe(P, h.a + .5, 380, 190); schnuppe(P, h("Zwei") + .1, 300, 150, 420, 110); oxi(); ruhig(P, .6, 1165); nachhall(P)

    def loch(P, t, oxi):
        _z["t"] = t; h = LO; c1, c2 = h("etwa") - .12, h[1] - .12
        Q = P.teil(h.a, c1, None, "links")
        if Q:
            z = 1 + .05 * (t - h.a); lo = h("Loch"); x = track([(0, 1010), (lo - .75, 620, .85, "out"), (h("schiebt") - .2, 505, 1.5)], t); auf = ss(h("kleine") - .1, h("kleine") + .3, t); stern2(Q, 540, 690, 290 * z, "g", 1., 1.); stern2(Q, x, 672, 143 * z, "k", 1., lerp(.10, .80, auf), .9 * auf); auf > .05 and Q.eyes(x, 680, 143 * z, "happy", t, a=auf); Q.word("EIN LOCH!", 540, 255, 168, lo - .10, h("kleine") - .05, "cream", .03, "pop"); Q.tag("die kleine Sonne", x, 905, 54, "rot", h("kleine") + .25); oxi()
        Q = P.teil(c1, c2, "rechts", "oben")
        if Q:
            tg = 50.07 * ss(c1 + .15, h("50") + .05, t); p, k = bahnen(Q, 540, 700, tg); Q.tag("von oben", 205, 335, 46, "dunkel", c1 + .05); Q.word(f"TAG {int(tg + .02)}", 540, 205, 128, -9, None, "gold", 0, "pop", 1., True, 0.); k > .6 and tg > 40 and Q.tag("wieder ein Loch!", 540, 960, 56, "orange", h("50") + .05); oxi()
        Q = P.teil(c2, None, "unten")
        if Q:
            d = ss(c2 + .25, h("Viertel") + .45, t); lg = 1 - .42 * d; x = lerp(590, 372, ss(c2, h("Viertel") + .45, t)); welt(Q, lg, 1, (370, 530, 150), None, planet=(965, 520, 84), gh=1.); stern2(Q, x, 522, 74, "k", 1., .62, .25); heizung(Q, 760, 1125, .50, 1 - .45 * d, licht(lg, .6)); funken(Q, 480, 560, 740, 770, ORG, 7, .9 - .45 * d); oxi_licht(oxi, tuple(lerp(1, v, .5 * d) for v in licht(lg, .6))); Q.tag("ein Viertel weniger", 370, 330, 56, "blau", h("Viertel") - .05); mess(P)
        ruhig(P); nachhall(P)

    def abend(P, t, oxi):
        _z["t"] = t; h = AB; c1, c2 = h[1] - .14, h[2] - .30
        Q = P.teil(h.a, c1, None, "links")
        if Q:
            e = ss(h("geht") - .3, unter + .25, t); lg = 1 - ss(.45, 1, e); r = h("Reicht"); ky = lerp(300, 420, ss(h.a, c1, t)); gk = 1 + .35 * ss(r - .1, r + .3, t); welt(Q, lg, 1, (330, lerp(520, 1060, e), 128), (735, ky, 46 * gk), planet=(960, 640, 80)); t > r - .1 and Q.eyes(735, ky + 4, 46 * gk * 1.25, "wow", t); hk = lerp(1, .10, ss(.35, 1, e)); heizung(Q, 720, 1125, .50, hk, licht(lg, 1)); lg < .9 and funken(Q, 740, ky + 60, 730, 770, ROT, 5, .5 * (1 - lg), .6, 8); oxi_licht(oxi, tuple(lerp(1, v + .22, 1 - lg) for v in licht(lg, 1))); schnuppe(Q, h("unter") + .05, 180, 300); schnuppe(Q, h("Reicht") + .3, 120, 520, 300, 90); P.p("fragezeichen", 900, 400, .42, r + .15, c1 - .25, frame=0)
        Q = P.teil(c1, c2, "rechts", "weich")
        if Q:
            himmel(Q, (8, 6, 22), (54, 14, 26)); flirren(Q, .8, (255, 120, 80), 300, 1300); n0 = h("Nein") + .02
            for i in range(100):
                xx, yy = i % 10, i // 10; X, Y = 252 + xx * 64, 432 + yy * 62; blb = i in (44, 45, 54, 55); an = 1. if blb else 1 - ss(0, .22, t - n0 - .55 * math.hypot(xx - 4.5, yy - 4.5) / 6.4); c = ROT if blb else ORG
                if an < 1: x_, y_, z_ = Q.xy(X, Y); cv2.circle(Q.img, (int(x_ * 8), int(y_ * 8)), int(17 * z_ * 8), (74, 50, 48), -1, cv2.LINE_AA, 3)
                if an > .02: tp(Q, "feuer", X, Y,   .125 * (1 + .08 * sn(t * 12 + i)) * (1 + (.55 * ss(n0 + .7, n0 + 1.1, t) if blb else 0)), (.55, .60, 1.) if blb else (1, 1.25, 1.1), a=an, phase=i * .13); Q.halo(X, Y, 34 + (26 if blb else 0), c, .5 * an)
            Q.stempel("NEIN!", 540, 660, n0, h("Sie") - .05, "rot", 110, -7); Q.word("NUR 4 VON 100", 540, 325, 108, h("rund") - .10, None, "rot", .02, "pop"); oxi()
        Q = P.teil(c2, None, "unten")
        if Q:
            s_ = ss(c2 + .15, h("gefroren") + .1, t); lk = 1 - ss(.45, .95, s_); welt(Q, 0, lk, None, (600, lerp(560, 960, s_), 58), planet=(940, 560, 80)); s_ < .9 and Q.eyes(600, lerp(560, 960, s_) + 4, 70, "sad", t, a=1 - ss(.55, .8, s_)); tp(Q, "moonfloor", 540, 1347, 1.08, licht(0, lk)); Q.p("creme_eis", 800, 1130, .60, h[2] + .02, anchor="foot", inn="drop"); Q.burst(800, 960, h[2] + .34, 26, "ice", 380, .9, 6); P.extrem("kaelte", .72 * ss(c2, c2 + .8, t) * (1 - ss(h.z - .30, h.z - .05, t))); zitter(P, oxi)
        (mess(P, h("grosse")) if t < c1 else mess(P, h.z - .35)); ruhig(P); nachhall(P)

    def loesung(P, t, oxi):
        _z["t"] = t; h = LS; c1, c2, c3, c4 = h[1] - .14, h[2] - .14, h("leuchten") - .22, h[4] - .16
        Q = P.teil(h.a, c1, None, "links")
        if Q:
            m = h("minus") - .10; q = 1 + .10 * math.exp(-abs(t - h("beiden")) * 5); stern2(Q, 175, 500, 82 * q, "g"); stern2(Q, 345, 440, 30 * q, "k"); zi = 5 * sn(t * 38) * ss(m - .3, m, t); Q.planet("exo_gestreift", 560 + zi, 800, 226, lon=t * 6, sun=(-46, 34), glow=(140, 200, 255)); Q.eyes(560 + zi, 812, 226, "sad" if t > h("hat") else "happy", t); Q.p("thermometer", 880, 790, .86, h("Planet") - .1, frame=0); Q.tag("im Schnitt", 620, 392, 50, "dunkel", h("Schnitt") - .05); Q.word("–85 °C", 540, 250, 190, m, None, "eis", .03, "pop"); P.extrem("kaelte", .5 * ss(m, m + .5, t) * (1 - ss(c1 - .35, c1 - .1, t))); oxi()
        Q = P.teil(c1, c2, "rechts", "oben")
        if Q:
            A = 700; w1, w2 = ss(c1 + .05, h("ist") + .25, t), ss(h("ist") + .1, h("dran") + .1, t); ya, yb = 500, 860
            linie(Q, (150, ya), (150 + .705 * A * w1, ya), 9, (120, 220, 255)); linie(Q, (150, yb), (150 + A * w2, yb), 9, (255, 214, 120)); stern2(Q, 120, ya + 10, 40, "g", schein=.7); stern2(Q, 190, ya - 34, 15, "k", schein=.7); Q.planet("exo_gestreift", 150 + .705 * A * w1, ya, 48, lon=t * 9, sun=(-80, 10)); Q.sonne(140, yb, 58); Q.planet("earth", 150 + A * w2, yb, 42, lon=t * 20, sun=(-50, 14), glow=(110, 170, 255)); Q.label("Kepler-16b", 150 + .705 * A, ya - 92, 44, t0=h("ist") + .2); Q.label("Erde", 150 + A, yb - 84, 44, t0=h("dran")); Q.tag("105 Mio. km", 400, ya + 92, 52, "blau", h("näher") - .05); Q.tag("150 Mio. km", 500, yb + 100, 52, "orange", h("dran") + .12); Q.word("NÄHER DRAN!", 540, 262, 138, h("näher") - .05, None, "cream", .025, "pop"); oxi()
        Q = P.teil(c2, c3, "unten", "links")
        if Q:
            f = 210; k0, kk = h("kleine") - .05, h("kühle") - .05; ys = 830; Q.sonne(800, ys - f + 60, f); Q.eyes(800, ys - f + 70, f, "happy", t); g_ = back((t - c2 - .1) / .4, 1.8); r1, r2 = .649 * f, .226 * f; stern2(Q, 275, ys - r1 + 60, r1 * g_ + 1, "g"); Q.eyes(275, ys - r1 + 66, r1, "wow", t); stern2(Q, 500, ys - r2 + 60, r2 * g_ + 1, "k"); Q.eyes(500, ys - r2 + 62, r2 * 1.15, "wow", t)
            Q.label("unsere Sonne", 800, 950, 46, t0=c2 + .1); Q.label("Kepler-16", 370, 950, 46, t0=c2 + .1); Q.word("KLEIN", 270, 262, 134, k0, None, "cream", .025, "pop"); Q.word("+ KÜHL", 750, 262, 134, kk, None, "eis", .025, "pop"); Q.tag("4200 °C", 262, 1035, 44, "orange", kk); Q.tag("3000 °C", 500, 1035, 44, "rot", kk + .12); Q.tag("5500 °C", 800, 1035, 48, "gold", kk + .24); oxi()
        Q = P.teil(c3, c4, "rechts", "links")
        if Q:
            sb = h("Siebtel") - .10; so = h("unsere", 2) - .15; Q.sonne(170, 830, 82, a=1.); stern2(Q, 135, 480, 53, "g"); stern2(Q, 238, 450, 19, "k")
            tp(Q, "gluehbirne", 400, 480, .40 * back((t - c3 - .5) / .4, 2) if t > c3 + .5 else 0, frame=0, sh=.3); t > c3 + .5 and Q.halo(400, 455, 160, (255, 210, 110), .7)
            for i in range(7):
                ti = sb + .05 + i * .10; e = back((t - ti) / .32, 2); xx, yy = 370 + (i % 4) * 172 + (86 if i > 3 else 0), 750 + (i // 4) * 195
                if t > ti: tp(Q, "gluehbirne", xx, yy, .36 * e, frame=0, sh=.3); Q.halo(xx, yy - 20, 140, (255, 210, 110), .6)
            Q.word("1 : 7", 690, 470, 190, sb, None, "gold", .03, "pop"); Q.word("SO HELL LEUCHTEN SIE", 540, 270, 84, c3 + .15, None, "cream", .012, "pop"); oxi()
        Q = P.teil(c4, None, "rechts")
        if Q:
            himmel(Q, (8, 10, 30), (44, 34, 74)); L_ = h("Lagerfeuer") - .25; k1 = h("Kerzen") - .30; n = ss(L_, L_ + .3, t); tp(Q, "moonfloor", 540, 1347, 1.08, tuple(lerp(a, b, n) for a, b in ((.52, .46), (.40, .52), (.36, .84)))); Q.halo(300, 1010, 420 + 26 * sn(t * 9), (255, 170, 80), .34 + .05 * sn(t * 13)); flirren(Q, .9, (255, 200, 150), 350, 1250); schnuppe(Q, h("Kerzen") + .15, 420, 260); schnuppe(Q, h("ersetzen") + .35, 560, 420, 380, 100)
            for x, tt, s_, md in ((140, c4 + .15, .62, 0), (320, k1, .48, 0)):
                if t > tt: tp(Q, "fackel_kerze", x, 1040, s_ * back((t - tt) / .35, 2), foot=True, phase=x * .01); Q.halo(x, 1040 - 470 * s_, 130 * s_ * 2, (255, 170, 70), .7); Q.eyes(x, 1040 - 190 * s_, 98 * s_, "wow" if n > .5 else "happy", t)
            if t > L_: tp(Q, "lagerfeuer", 815, 1110, .60 * back((t - L_) / .42, 1.8), foot=True, fps=20); Q.halo(815, 880, 470, (255, 130, 40), .75 * n); Q.burst(790, 800, L_ + .15, 34, "spark", 420, 1., 8)
            Q.word("2 KERZEN", 262, 500, 92, k1 + .02, None, "cream", .025, "pop", maxw=440); Q.word("LAGERFEUER", 775, 330, 100, L_ + .1, None, "gold", .02, "pop", maxw=520); oxi()
        ruhig(P); nachhall(P)

    def ende(P, t, oxi):
        _z["t"] = t; h = EN; c1 = h[1] - .34
        Q = P.teil(h.a, c1, None, "oben")
        if Q:
            himmel(Q, (120, 74, 46), (214, 150, 96)); [linie(Q, (x, -400), (x, 2600), 5, (104, 62, 38), .55) for x in range(-40, 1160, 150)]; tp(Q, "garderobe", 540, 330, .86, sh=.35, frame=0); p0, p1, r0 = h("packt") - .22, h("Oxi") - .12, h("nächste") - .1; Q.p("koffer_offen", 560, 1140, 1.06, None, anchor="foot", frame=0); e = ein((t - r0) / .5, 2) if t > r0 else 0
            if e < 1: tp(Q, "creme_eis", 600 + 640 * e, 1000 - 420 * sn(e * pi * .7), .46, rot=200 * e, sh=.3)
            for nm, hx, tt, zx in (("daunen_rot", 265, p0, 470), ("daunen_blau", 815, p1, 660)): e = eout((t - tt) / .45) if t > tt else 0; tp(Q, nm, lerp(hx, zx, e), lerp(505, 925, e) - 130 * sn(pi * e), lerp(.52, .44, e), rot=5 * sn(t * 3) * (1 - e) + (-10 if zx < 560 else 10) * e, frame=10, sh=.35)
            Q.burst(560, 930, p1 + .42, 20, "star", 300, .7, 4, size=.7); oxi()
        Q = P.teil(c1, None, "unten")
        if Q:
            zj = h("Jacken") - .30; q1 = 1 + .16 * math.exp(-abs(t - h("Sonnen") - .1) * 6); welt(Q, 1, 1, (200, 430, 122 * q1), (880, 380, 46 * q1), planet=(980, 720, 110)); oxi(); Q.word("2 SONNEN", 540, 215, 150, h[1] - .05, zj - .15, "gold", .02, "pop"); Q.word("2 JACKEN", 540, 215, 160, zj + .05, None, "gold", .02, "pop"); Q.burst(540, 760, zj + .1, 40, "confetti", 620, 1.4, 5)
        ruhig(P); nachhall(P)

    zj = EN("Jacken") - .30
    return dict(
        mood="suspense_3", counter=None, theme=dict(hook="zs_tag", ort="space", schatten="zs_tag", loch="zs_tag", abend="zs_rot", loesung="zs_kalt", ende="zs_heim"), trans=dict(ort="left", schatten="right", loch="left", abend="right", loesung="left", ende="right"),
        scenes=dict(hook=hook, ort=ort_, schatten=schatten_, loch=loch, abend=abend, loesung=loesung, ende=ende),
        cam=[(0, (0, 0, 1.0)), (2.2, (0, 0, 1.03), 1.6), (pk - .2, (0, 0, 1.), .4), (pk + .2, (0, 0, 1.07), 3.0), (hz - .2, (0, 0, 1.), .4), (SA.a, (0, 0, 1.05), 4.5), (SA[1] - .1, (0, 60, 1.16), 2.2), (SA.z - .35, (0, 0, 1.), .5), (AB.a + .2, (0, 0, 1.07), 3.4), (AB[1] - .3, (0, 0, 1.), .4), (AB[1] + .1, (0, 0, 1.05), 2.8), (AB[2] - .4, (0, 0, 1.), .3), (LS[4] - .1, (0, 0, 1.045), 2.8), (EN.a - .3, (0, 0, 1.), .3)], shake=[(HK("erfrierst"), 10), (AB[2] + .3, 8)], blur=[], warp=[(.05, .4)], flash=[],
        oxi=oxi_plan(V, [(HK.a, (250, 1165, .56), "wave", "joy", dict(zu=(540, 700))), (HK("trotzdem") - .1, None, "shock", "wow", dict(zu=(540, 640))),
                         (pk, (150, 1165, .46), "think", "think", dict(zu=(540, 600))), (HK("aber") - .05, None, "shrug", "meh", dict(zu=(540, 520))), (hz, (230, 1165, .52), "side", "happy", dict(zu=(690, 900))), (HK("braucht"), None, "up", "wow", dict(zu=(560, 400))),
                         (HK[3] - .1, (300, 1185, .80), "up", "joy", dict(zu=(420, 400), huepf=True)), 
                         (OR.a, (150, 1165, .44), "point", "wow", dict(zu=(600, 700))), (OR("245") - .1, None, "up", "wow", dict(zu=(300, 600))), (OR[1] - .1, (930, 1165, .44), "shock", "wow", dict(zu=(540, 800))), (OR("Also") - .1, (160, 1165, .44), "think", "think", dict(zu=(540, 800))), (OR("Mond") - .3, (540, 640, .40), "up", "joy", dict(zu=(540, 300), huepf=True)),
                         (SA.a, (500, 935, .50), "talk", "happy", dict(zu=(225, 400))), (SA("kleine") - .1, None, "point", "happy", dict(zu=(860, 340))), (SA("Schatten") - .5, None, "up", "wow", dict(zu=(640, 1050))), (SA[1], None, "think", "think", dict(zu=(760, 1050))), (SA[2] - .1, None, "up", "joy", dict(zu=(700, 1000), huepf=True)),
                         (LO.a, (130, 1165, .42), "shock", "wow", dict(zu=(560, 640))), (LO("Die") - .1, None, "point", "happy", dict(zu=(560, 640))), (LO("etwa") - .1, (100, 1165, .36), "think", "think", dict(zu=(540, 700))), (LO[1] - .1, (240, 1165, .52), "hug", "sad", dict(zu=(420, 470))), (LO("Heizung"), None, "side", "sad", dict(zu=(730, 950))),
                         (AB.a, (240, 1165, .52), "shock", "wow", dict(zu=(330, 700))), (AB("Reicht"), None, "hug", "think", dict(zu=(735, 450))), (AB[1] - .1, (120, 1165, .40), "shock", "sad", dict(zu=(540, 600))), (AB[2] - .28, (320, 1185, .78), "hug", "wow", dict(zu=(760, 900))),
                         (LS.a, (130, 1165, .42), "hug", "sad", dict(zu=(560, 700))), (LS[1] - .1, (945, 1165, .40), "pointL", "wow", dict(zu=(500, 600))), (LS[2] - .1, (550, 625, .30), "side", "happy", dict(zu=(560, 700))), (LS("leuchten") - .2, (985, 1165, .36), "side", "think", dict(zu=(540, 700))), (LS("Siebtel"), None, "shock", "wow", dict(zu=(600, 700))), (LS[4] - .12, (500, 1165, .40), "think", "meh", dict(zu=(250, 900))), (LS("Lagerfeuer") - .15, None, "side", "love", dict(zu=(790, 850))),
                         (EN.a, (150, 1165, .46), "think", "happy", dict(zu=(540, 700))), (EN("packt") - .1, None, "up", "joy", dict(zu=(560, 800), huepf=True)), (EN[1] - .30, (540, 1185, .88), "talk", "joy", dict(zu=(540, 600))), (zj, None, "up", "joy", dict(zu=(540, 500), huepf=True))],
                     props=[["jacke_rot", EN[1] - .32, T + 1], ["pudelmuetze", EN[1] - .32, T + 1], ["jacke_blau", zj, T + 1]], start="da"),
        sfx=ton("zwei-sonnen", dazu=[(.02, "whoosh", .28)]))
