"""lichtreise-k4 «1 Jahr» + «4 Jahre»: Die Erde dreht eine Runde, 9,5 Billionen km, die Sonne wird zum sechsten Stern der Kassiopeia (echte Sternorte),
Ortsschild SONNENSYSTEM, Oortsche Wolke von innen nach aussen, Flug durch Eisbrocken, Komet, Blick ins Okular, Voyager 30'000 Jahre, das Nichts,
Oxi friert ein, Strecke im echten Massstab, zwei Sandkoerner Bern-Solothurn, Proxima geht auf, Groessenvergleich, Voyager gegen Licht."""
import os, re, json, math, numpy as np, cv2, bausteine, ablaeufe as AB, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, blit, Spr
sn, cs, pi = math.sin, math.cos, math.pi

# ------------------------------------------------ Werkzeuge
def leuchten(P, stuecke, col=(255, 214, 120), th=9, a=1.):
    Q = [np.array([P.xy(*p)[:2] for p in s]) for s in stuecke if len(s) > 1]
    if not Q or a < .02: return
    L = np.zeros((S3.H // 2, S3.W // 2, 3), np.uint8); [cv2.polylines(L, [np.int32(q / 2 * 16)], False, tuple(float(c * a) for c in col[::-1]), max(1, th // 2), cv2.LINE_AA, 4) for q in Q]
    G = cv2.GaussianBlur(L, (0, 0), 7); cv2.add(P.img, cv2.resize(cv2.add(G, L), (S3.W, S3.H), interpolation=cv2.INTER_LINEAR), P.img)
def spur(P, pts, col, th, a=1.): P.trail(pts, col[::-1], th, a)
def schleier(P, col, a):
    if a > .01: ov = np.empty_like(P.img); ov[:] = col[::-1]; cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)
_himmel = None
def himmel(P, a):      # Tageshimmel
    global _himmel
    if _himmel is None: k = np.linspace(0, 1, S3.H)[:, None, None] ** .8; _himmel = np.repeat((np.array([226, 140, 62]) * (1 - k) + np.array([255, 232, 206]) * k).astype(np.uint8), S3.W, 1)
    cv2.addWeighted(_himmel, a, P.img, 1 - a, 0, P.img)
_sp = None
def stern(P, x, y, r, col=(255, 236, 200), a=1., funkeln=0.):
    """Stern mit Lichtkreuz; r = Groesse des hellen Kerns"""
    global _sp
    if _sp is None:
        yy, xx = np.mgrid[-256:256, -256:256].astype(np.float32); X, Y = np.abs(xx), np.abs(yy); v = np.exp(-Y / 2.2 - X / 70) + np.exp(-X / 2.2 - Y / 70) + 1.6 * np.exp(-np.hypot(X, Y) / 9); d = (xx + yy) / 1.414, (xx - yy) / 1.414; v += .35 * (np.exp(-np.abs(d[0]) / 1.6 - np.abs(d[1]) / 34) + np.exp(-np.abs(d[1]) / 1.6 - np.abs(d[0]) / 34)); v = np.clip(v, 0, 1) * 255; _sp = Spr(np.dstack([v, v, v, np.zeros_like(v)]).astype(np.uint8), True)
    q = 1 + .12 * sn(P.t * 5 + x * .1) + funkeln * sn(P.t * 11 + x); P.halo(x, y, r * 7, col, .55 * a); X, Y, z = P.xy(x, y); blit(P.img, _sp, X, Y, r * q * z / 9, 0, a, tint=(col[2] / 255, col[1] / 255, col[0] / 255), add=1.); P.halo(x, y, r * 1.9, (255, 255, 250), a)
def brocken(P, i, x, y, sc, ph=0., tempo=1., rot=0., hell=1., a=1., d=1.):
    q = prop("oortbrocken_" + "abc"[i % 3]); X, Y, z = P.xy(x, y, d); f = (P.t * 30 * tempo * .55 + ph * 60) % q["n"]; t_ = (hell * lerp(1.12, 1, hell), hell, hell * lerp(.82, 1, hell)); blit(P.img, q["spr"][int(f)], X, Y, sc * z, rot, a, tint=t_)
_BF = np.random.default_rng(14); BF = [(_BF.uniform(0, 2 * pi), _BF.uniform(.27, 1.35), _BF.uniform(0, 1), _BF.uniform(.55, 1.15), _BF.uniform(0, 1), _BF.uniform(-40, 40), _BF.uniform(.35, 1.)) for _ in range(46)]
def brockenflug(P, weg, a=1., mx=640, my=690, n=46, hell=1.):
    """Flug durch die Wolke: weg = zurueckgelegte Strecke (laeuft); Brocken kommen aus der Tiefe und ziehen vorbei"""
    L = []
    for i, (w, r, z0, s, ph, ro, tp) in enumerate(BF[:n]):
        z = (z0 - weg) % 1.; zz = .10 + z * 1.5; L.append((zz, i, mx + r * cs(w) * 330 / zz, my + r * sn(w) * 200 / zz, s * .115 / zz, ph, tp, ro, min(1, (1 - z) * 6) * ss(0, .05, z)))
    for zz, i, x, y, s, ph, tp, ro, al in sorted(L, reverse=True): brocken(P, i, x, y, s, ph, tp * .8, ro, hell * lerp(1., .42, cl(zz / 1.5)), al * a)
_OR = np.random.default_rng(6)
def _wolke(n=9000):
    v = _OR.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; r = np.empty(n); k = n // 5; r[:k] = _OR.uniform(.06, .5, k); v[:k, 1] *= .30; r[k:] = _OR.uniform(.42 ** 2.4, 1, n - k) ** (1 / 2.4); return v * r[:, None], _OR.uniform(.25, 1, n), _OR.random(n) < .10
_W = _wolke()
def oort(P, x, y, R, a=1., w=None, neig=.35, seite=0):
    """Oortsche Wolke als Punktwolke im Raum (dreht sich langsam); seite 0 = alles, -1 = nur hinten, 1 = nur vorne"""
    if a < .02: return
    p, h, gr = _W; w = P.t * .10 if w is None else w; c, s = cs(w), sn(w); X = p[:, 0] * c + p[:, 2] * s; Z = -p[:, 0] * s + p[:, 2] * c; Y = p[:, 1] * cs(neig) - Z * sn(neig); Z = p[:, 1] * sn(neig) + Z * cs(neig); q = 1 / (1 - .22 * Z); X0, Y0, z = P.xy(x, y); U = (X0 + X * q * R * z).astype(int); V = (Y0 + Y * q * R * z).astype(int); m = (U > 1) & (U < S3.W - 3) & (V > 1) & (V < S3.H - 3); m &= (Z > 0) if seite > 0 else (Z <= 0) if seite < 0 else True
    M = np.zeros((S3.H, S3.W), np.uint8); val = np.clip(h * (.62 + .45 * Z) * 255 * a, 0, 255).astype(np.uint8); u, v, b, g = U[m], V[m], val[m], gr[m]; [np.maximum.at(M, (v + j, u + i), b) for i, j in ((0, 0), (1, 0), (0, 1), (1, 1))]; [np.maximum.at(M, (v[g] + j, u[g] + i), b[g]) for i in (-1, 0, 1, 2) for j in (-1, 0, 1, 2) if abs(i - .5) + abs(j - .5) < 2.5]
    G = cv2.resize(cv2.GaussianBlur(cv2.resize(M, (S3.W // 4, S3.H // 4), interpolation=cv2.INTER_AREA), (0, 0), 2.5), (S3.W, S3.H), interpolation=cv2.INTER_LINEAR); K = cv2.add(M, G); cv2.add(P.img, cv2.merge([K, cv2.convertScaleAbs(K, alpha=.86), cv2.convertScaleAbs(K, alpha=.66)]), P.img)
_fr = None
def reif(P, k):
    """Bildrand friert zu (k 0..1); wie P.extrem('kaelte'), aber fuer das Querformat und ohne Schneetreiben (im All faellt kein Schnee)"""
    global _fr
    if k < .02: return
    if _fr is None:
        n = cv2.resize(S3.N1, (480, 270)); m = cv2.resize(S3.N2, (480, 270)); yy, xx = np.mgrid[0:270, 0:480].astype(np.float32); d = np.minimum(np.minimum(xx, 479 - xx) / 150, np.minimum(yy, 269 - yy) / 120); r = np.random.default_rng(4); a = np.zeros((270, 480), np.float32)
        for _ in range(420):
            s = r.integers(4); x, y = [(0, r.uniform(0, 270)), (480, r.uniform(0, 270)), (r.uniform(0, 480), 0), (r.uniform(0, 480), 270)][s]; b = math.atan2(135 - y, 240 - x) + r.normal(0, .6); L = r.uniform(12, 60); cv2.line(a, (int(x * 8), int(y * 8)), (int((x + L * cs(b)) * 8), int((y + L * sn(b)) * 8)), float(r.uniform(.25, .8)), 1, cv2.LINE_AA, 3)
        _fr = np.clip(1.15 - d * 2.0 + (n - .4) * .5 + (m - .4) * .35 + a * .5, 0, 2)
    m = np.clip(_fr - 1.25 + 1.0 * k, 0, .9) * min(1, k * 2); m = cv2.resize((m * 255).astype(np.uint8), (S3.W, S3.H), interpolation=cv2.INTER_CUBIC); m3 = cv2.merge([m] * 3); F_ = np.empty_like(P.img); F_[:] = (255, 240, 224); np.copyto(P.img, cv2.add(cv2.multiply(P.img, cv2.bitwise_not(m3), scale=1 / 255), cv2.multiply(F_, m3, scale=1 / 255)))
def haube(P, k, tropf=0.):
    """Schnee und Eiszapfen auf Oxis Kapsel, NACH oxi() zeichnen"""
    if k < .03: return
    t = P.t; O = st.D["oxi"]; x, y, sc = track(O["pos"], t); y += 9 * sn(t * 2.1) * (sc / .5)
    for h in O.get("hops", []): u = (t - h - .06) / .36; y -= 4 * u * (1 - u) * 120 * sc / .5 if 0 < u < 1 else 0
    X, Y, z = P.fixed.xy(x, y, .35); sc *= z; r = 445 * sc; cy = Y - 545 * sc; q = prop("kapsel_schneehaube")["spr"][0]; blit(P.img, q, X, cy, r * (2.7 * lerp(1.06, 1., k)) / q.w, 0, cl(k * 1.3))
    if 0 < tropf < 1:
        for i in range(9): u = (t * 1.6 + i * .37) % 1; blit(P.img, prop("tropfen")["spr"][0], X + r * (-1 + .25 * i), cy + r * .75 + 330 * u * u, .10 * r / 150, 0, sn(pi * tropf) * (1 - u))
def lupe(P, x, y, R, k):
    """Lupe mit dem Sandkorn darin"""
    if k < .02: return
    X, Y, z = P.xy(x, y); cv2.circle(P.img, (int(X), int(Y)), int(R * k * z), (120, 70, 40), -1, cv2.LINE_AA); q = prop("sandkorn"); blit(P.img, q["spr"][int(P.t * 30) % q["n"]], X, Y, 1.5 * R * k * z / q["spr"][0].w, 0, 1.); sp = prop("lupe")["spr"][0]; blit(P.img, sp, X + R * .46 * k * z, Y + R * .43 * k * z, 3.0 * R * k * z / sp.w, 0, 1.)
def kalt():
    """Thermometer mit leerer Saeule und blauer Kugel (aus dem roten umgefaerbt)"""
    if "thermometer_kalt" in S3._props: return
    o = prop("thermometer"); L = []
    for q in o["spr"]:
        m = q.m[0].astype(np.float32).copy(); rot = np.clip((m[..., 2] - m[..., 1] * 1.25 - 14) / 40, 0, 1)[..., None]; breit = (rot[..., 0] > .5).sum(1); yk = int(np.nonzero(breit > .75 * breit.max())[0][0]) - 6; k = (np.arange(q.h) < yk)[:, None, None]; lum = m.max(2, keepdims=True); blau = m[..., [2, 1, 0, 3]].copy(); blau[..., 1] = np.minimum(255, blau[..., 1] + .45 * blau[..., 0]); leer = np.dstack([lum * .92, lum * .86, lum * .88, m[..., 3]]); m = m * (1 - rot) + np.where(k, leer, blau) * rot; L.append(Spr(np.clip(m, 0, 255).astype(np.uint8), True))
    S3._props["thermometer_kalt"] = dict(meta=o["meta"], spr=L, n=len(L))
def tausend(n): return f"{int(n):,}".replace(",", "'")
def zahl(v, n=1): return f"{v:.{n}f}".replace(".", ",")

# Kassiopeia mit echten Sternorten (Rektaszension, Deklination in Grad, Helligkeit). Wer Richtung Proxima fliegt, sieht die Sonne genau gegenueber (RA 37,4 / Dek +62,7), neben Segin.
KAS = [("Caph", 2.29, 59.15, 2.28), ("Schedar", 10.13, 56.54, 2.24), ("Cih", 14.18, 60.72, 2.15), ("Ruchbah", 21.45, 60.24, 2.66), ("Segin", 28.60, 63.67, 3.35), ("Sonne", 37.43, 62.68, -2.7)]
def kas(i, mx=640, my=690, f=58):
    _, ra, de, _ = KAS[i]; a, d, a0, d0 = (math.radians(v) for v in (ra, de, 20., 60.5)); c = sn(d0) * sn(d) + cs(d0) * cs(d) * cs(a - a0); x = -cs(d) * sn(a - a0) / c; y = (cs(d0) * sn(d) - sn(d0) * cs(d) * cs(a - a0)) / c; g = math.degrees(1) * f; return mx - x * g, my + y * g      # Bild um 180 Grad gedreht, nicht gespiegelt

def _direct(V):
    Z = worte(V); T = V.dur; W_, E, X_ = Z["wolke"], Z["eis"], Z["proxima"]
    # ================================================= wolke
    jahr, neun, bil, lj = W_("Jahr"), W_("9,5"), W_("Billionen"), W_("Lichtjahr"); B1 = 2.95; C1 = W_[1] - .16; punkt, hell_, nurS = W_("Punkt"), W_("hellste"), W_("nur", 2); D1 = W_[2] - .14; hause = W_("Hause"); D2 = W_("Du", 3) - .20; mitten, wo = W_("mitten"), W_("Oortschen")
    SX, SY = kas(5)
    def wolke(P, t, oxi):
        if t < B1 + .3:      # ein Jahr = eine Runde der Erde um die Sonne
            k = ss(.10, jahr + .10, t); weg = 1 - ein((t - B1 + .28) / .3) if t > B1 - .28 else 1; w = -pi / 2 - .55 + 2 * pi * k; R = 660 * eout(t / .5) * (1 + .5 * (1 - weg)); r = np.random.default_rng(3)
            P.bahn(540, 510, R, .20, (120, 150, 255), .6 * weg); ex, ey = 540 + R * cs(w), 510 + R * .20 * sn(w); er = 62 * (1 + .25 * sn(w)); erde = lambda: weg > .1 and P.planet("earth", ex, ey, er, lon=t * 300, lat=14, sun=(-60 if ex > 540 else 60, 10), glow=(100, 170, 255))
            sn(w) < 0 and erde()
            for i in range(30):      # abgerissene Tage fliegen uns entgegen
                a0 = .02 + i * .045; u = (t - a0) / .75; b = r.uniform(0, 6.28); q = r.uniform(.5, 1.)
                if 0 < u < 1: P.p("kalenderblatt_leer", 540 + 1150 * q * u * u * cs(b), 480 + 720 * q * u * u * sn(b), .05 + .55 * u * u, None, rot=200 * u * (-1) ** i, a=1 - ss(.85, 1, u), phase=i * .3, sh=.2)
            P.sonne(540, 475, 80 * back(t / .4) * weg) if weg > .05 else None; sn(w) >= 0 and erde()
            P.kapitel(jahr - .04, "1 JAHR", B1 - jahr - .32, None)
        Q = P.teil(B1, C1, "unten", "oben")
        if Q:      # 9,5 Billionen Kilometer = 1 Lichtjahr
            k = ss(B1 + .05, W_("Kilometer") + .1, t); x1 = lerp(-250, 1370, k); y = 660; Q.sonne(-290, y, 58); Q.label("Sonne", -290, y - 105, 36, (255, 232, 190), B1 + .2); leuchten(Q, [[(-210, y), (1400, y)]], (90, 90, 160), 5, .7); spur(Q, [(lerp(-215, x1, i / 12), y) for i in range(13)], (255, 214, 120), 26); stern(Q, x1, y, 15)
            [Q.halo(-215 + (1585) * j / 12, y, 26, (150, 170, 255), .8 if -215 + 1585 * j / 12 > x1 else 0) for j in range(13)]; v = int(95 * k) * 10 ** 11; Q.count(tausend(v), 680, 450, 180, neun - .25, None, "gold", maxw=1330); Q.tag("Kilometer", 1290, 580, 44, "orange", W_("Kilometer") - .08)
            Q.dim(-215, 1395, 770, lj - .55, None, .8); Q.word("1 LICHTJAHR", 720, 940, 215, lj - .32, None, "eis", .02, "pop", maxw=1200); Q.burst(640, 900, lj, 36, "spark", 700, .9, 4)
        Q = P.teil(C1, D1, "rechts", "links")
        if Q:      # die Sonne schrumpft und wird zum sechsten Stern der Kassiopeia
            k = ss(C1 + .15, punkt + .05, t); R = 330 * (1 - k) ** 1.7; x, y = lerp(480, SX, k ** 1.4), lerp(690, SY, k ** 1.4); schleier(P, (4, 4, 18), .45 * k * (1 - ss(D1 - .34, D1 - .02, t))); an = ss(punkt - .15, punkt + .5, t)
            if an > 0:
                ln = [kas(i) for i in range(5)]; g = ss(hell_ + .5, hell_ + 1.2, t); leuchten(Q, [[(lerp(a[0], b[0], .06), lerp(a[1], b[1], .06)), (lerp(a[0], b[0], .94), lerp(a[1], b[1], .94))] for a, b in zip(ln, ln[1:])], (120, 160, 255), 5, .7 * g)
                for i in range(5): stern(Q, *kas(i), 4.6 + (3.4 - KAS[i][3]) * 2.2, (200, 220, 255) if i != 1 else (255, 206, 160), an)
                h = ss(nurS - .2, nurS + .5, t); [Q.halo(lerp(ln[4][0], SX, j / 7), lerp(ln[4][1], SY, j / 7), 17, (255, 214, 130), h) for j in range(1, 7)]
                Q.tag("Sternbild Kassiopeia", 330, 960, 44, "blau", hell_ + .7); Q.tag("... jetzt mit einem Stern mehr", 420, 1050, 40, "dunkel", nurS + .1)
            if R > 14: Q.sonne(x, y, R)
            q = 1 + .5 * math.exp(-max(0, t - hell_) * 3) * (t > hell_)
            if k > .6: stern(Q, x, y, 30 * ss(.6, 1, k) * q, (255, 226, 150), 1., .06)
            Q.tag("Unsere Sonne", SX + 40, SY - 150, 58, "gold", hell_ - .1); Q.burst(SX, SY, hell_, 26, "spark", 360, .8, 5)
        Q = P.teil(D1, D2, "rechts", "zoom")
        if Q:      # Ortsschild
            e = t - D1; [brocken(Q, i, x - 26 * e * s * 4, y, s, i * .3, .5, i * 40, .75) for i, (x, y, s) in enumerate(((1380, 430, .24), (190, 440, .17), (1330, 1010, .34), (1010, 380, .12), (300, 960, .15)))]
            Q.halo(720, 700, 640, (90, 150, 255), .5); Q.p("ortsschild_sonnensystem", 720, 735 + 8 * sn(t * 1.7), 1.0 + .03 * e, None, rot=1.5 * sn(t * 1.3), sh=.4); Q.p("haus", 830, 935 + 8 * sn(t * 1.7), .42, hause - .15, None, anchor="foot"); Q.burst(830, 830, hause + .2, 16, "heart", 260, 1.0, 5, g=-60, size=.6)
        if t > D2 - .32:      # Oortsche Wolke: von innen nach aussen
            z = eout((t - D2 + .3) / 1.9, 2.6); R = 3600 * (1 - z) + 385; cx, cy = lerp(300, 640, z), 745; schleier(P, (3, 3, 16), .35 * ss(D2 - .3, D2 + .2, t)); a = ss(D2 - .3, D2 + .1, t); w = 1.2 + .12 * t; oort(P, cx, cy, R, a, w, seite=-1); P.halo(cx, cy, 1.2 * R, (70, 120, 255), .20 * a); stern(P, cx, cy, 11, (255, 226, 150), a); bx, by = cx + R * .633 * cs(-.5), cy + R * .633 * sn(-.5); oort(P, cx, cy, R, a, w, seite=1)
            g = ss(mitten - .1, mitten + .3, t); spur(P, [(lerp(cx, bx, i / 9), lerp(cy, by, i / 9)) for i in range(10)], (255, 200, 110), 9, g); stern(P, bx, by, 12 * (1 + .3 * sn(t * 9)), (255, 170, 80), g); P.tag("Du", bx + 78, by - 52, 44, "orange", mitten); P.label("Sonne", cx - 14, cy + 62, 36, (255, 232, 190), mitten + .3); P.word("OORTSCHE WOLKE", 640, 405, 150, wo - .1, W_.z - .3, "eis", .02, "pop", maxw=1350)
        oxi()
    # ================================================= eis
    hund, mil, eisig, vie, billi = E("Hunderte"), E("Milliarden"), E("eisige"), E("Vielleicht"), E("Billionen"); F1 = E[1] - .14; G1 = E("Aber") - .14; nie, brk, klein, dunkel, weit = E("nie"), E("Brocken", 2), E("klein"), E("dunkel"), E("weit"); H1 = E[2] - .16; j300, jz, viel, j30, wied, dr = E("300"), E("Jahre"), E("vielleicht", 2), E("30'000"), E("wieder"), E("draussen"); I1 = E[3] - .16; anderth, durch, und2, nichts = E("1,5"), E("durch"), E("Und", 3), E("nichts"); J1 = E[4] - .42
    def eis(P, t, oxi):
        voll = ss(E.a + 2, eisig + 1, t) * .5
        Q = P.teil(E.a, F1, None, "links")
        if Q:      # mitten durch die Eisbrocken
            u = t - E.a; stern(Q, 640, 690, 13, (255, 230, 170)); Q.label("Sonne", 640, 752, 34, (255, 232, 190), E.a + .4, billi); brockenflug(Q, .115 * u + .62, hell=1 - .35 * ss(hund - .2, hund + .2, t) * (1 - ss(F1 - .5, F1, t))); Q.word("HUNDERTE MILLIARDEN", 680, 415, 140, hund - .1, vie - .1, "cream", .015, "pop", maxw=1360); Q.word("BILLIONEN?", 660, 420, 200, billi - .2, None, "gold", .03, "pop")
            Q.tag("In Wirklichkeit weit verstreut: Millionen Kilometer Abstand", 700, 1030, 38, "dunkel", vie, None)
        Q = P.teil(F1, G1, "rechts", "oben")
        if Q:      # ein Brocken faellt nach innen und wird zum Komet
            k = ss(F1 + .05, G1 + .35, t) ** 1.25; X0, Y0 = 330, 640; oort(Q, 1900, 640, 900, .8, 2.2 + .1 * t); w = lerp(-.42, 1.0, k); d = lerp(960, 250, k); x, y = X0 + d * cs(w * .55), Y0 + d * sn(w * .55) * .8; Q.sonne(X0, Y0, 105); pt = lambda q: (X0 + lerp(960, 250, q) * cs(lerp(-.42, 1., q) * .55), Y0 + lerp(960, 250, q) * sn(lerp(-.42, 1., q) * .55) * .8)
            leuchten(Q, [[pt(j / 40 * k) for j in range(41)]], (110, 130, 210), 5, .7); wi = math.degrees(math.atan2(y - Y0, x - X0)); nah = cl(1.25 - d / 900); Q.komet(x, y, 56, wi, .25 + .75 * nah, True, None, 3 + 13 * nah); brocken(Q, 1, x, y, .30, .2, 1.6, 0, 1.); Q.tag("Reise ins innere Sonnensystem", 640, 1050, 44, "dunkel", E("Kometen") + .1); Q.tag("Heimat der Kometen", 1130, 400, 50, "blau", E("Kometen") - .1);
        Q = P.teil(G1, H1, "unten", "links")
        if Q:      # Blick ins Okular: nichts zu sehen
            Q.p("boden_wiese", 40, 1165, 1.0, None, sh=.3); Q.p("telescope", 215, 1115, .98, None, anchor="foot", sh=.3); Q.p("forscherin_think" if t < nie - .1 else "forscherin_shock" if t < brk else "forscherin_sad", -95, 1120, .92, None, anchor="foot", sh=.3)
            cx, cy, R = 765, 690, 318; leuchten(Q, [[(402, 676), (cx - R * .92, cy - 130)], [(402, 690), (cx - R * .92, cy + 130)]], (110, 180, 255), 6, .55); X, Y, z = Q.xy(cx, cy); Rz = int(R * z); cv2.circle(P.img, (int(X), int(Y) + 8), Rz + 34, (30, 18, 14), -1, cv2.LINE_AA); cv2.circle(P.img, (int(X), int(Y)), Rz + 30, (74, 54, 48), -1, cv2.LINE_AA); cv2.circle(P.img, (int(X), int(Y)), Rz + 30, (150, 130, 120), 4, cv2.LINE_AA); cv2.circle(P.img, (int(X), int(Y)), Rz, (30, 13, 9), -1, cv2.LINE_AA); r = np.random.default_rng(12)
            for i in range(46): b, q = r.uniform(0, 6.28), R * .93 * math.sqrt(r.uniform(0, 1)); Q.halo(cx + q * cs(b), cy + q * sn(b), r.uniform(5, 13), (220, 230, 255), .5 + .4 * sn(t * 3 + i))
            s = float(track([(0, .0), (brk - .1, .46, .4, "back"), (klein - .30, .10, .4), (weit, .03, .7, "in")], t)); h = lerp(1., .20, ss(dunkel - .05, dunkel + .35, t)); s > .02 and brocken(Q, 0, cx + 8 * sn(t * 2), cy, s, .1, 1., 10, h, 1 - ss(weit + .45, weit + .7, t))
            for d in ((1, 0), (0, 1)): leuchten(Q, [[(cx + q * d[0] * R * .97, cy + q * d[1] * R * .97), (cx + q * d[0] * R * .70, cy + q * d[1] * R * .70)] for q in (-1, 1)], (255, 120, 70), 4, .8)
            k = 1 if t < brk - .1 or t > weit + .6 else 0; t0 = nie - .1 if t < brk else weit + .62; Q.p("fragezeichen", cx, cy, .62, t0, brk - .3 if t < brk else None, rot=7 * sn(t * 3), sh=.3) if k else None
            for i, (tx, tw) in enumerate((("zu klein", klein), ("zu dunkel", dunkel), ("zu weit weg", weit))): Q.tag(tx, 1275, 430 + 105 * i, 46, ("orange", "lila", "blau")[i], tw - .06)
            Q.tag("gezeichnet, nicht fotografiert", cx - 30, cy + R + 62, 32, "dunkel", brk, klein - .1); Q.tag("Noch nie gesehen!", cx, cy + R + 62, 50, "rot", nie - .05, brk - .1)
        Q = P.teil(H1, I1, "rechts", "links")
        if Q:      # Voyager: 300 Jahre hinein, 30'000 wieder hinaus
            y = 670; k1 = ss(H1 + .2, jz, t); k2 = ss(viel - .1, wied, t); xv = lerp(-190, 20, k1) + 1320 * k2; Q.sonne(-330, y - 30, 58); Q.halo(840, y, 560, (70, 130, 255), .28); r = np.random.default_rng(8)
            for i in range(84):
                bx, by, bs, ph = r.uniform(110, 1290), y + r.normal(0, 95), r.uniform(.045, .16), r.uniform(0, 1)
                if abs(by - y) < 200: brocken(Q, i, bx + 9 * sn(t * .8 + i), by + 7 * cs(t * .7 + i), bs, ph, .5, i * 47, (.55 + .4 * ph) * (1 - .45 * ss(j30, j30 + .5, t)))
            for xx in (60, 1325): leuchten(Q, [[(xx + 40 * cs(b), y + 235 * sn(b)) for b in [-1.2 + 2.4 * j / 20 for j in range(21)]]], (120, 200, 255), 7, .8)
            leuchten(Q, [[(-262, y), (xv - 40, y)]], (120, 180, 255), 7, .8); Q.p("voyager", xv, y - 8 + 6 * sn(t * 2), lerp(.62, .42, k2), None, rot=3 * sn(t)); v = 300 * k1 if k2 <= 0 else 300 + 29700 * k2 ** 1.6; v = int(round(v / 10) * 10) if v < 1000 else int(round(v / 100) * 100); Q.count(tausend(v) + " JAHRE", 560, 415, 175, j300 - .45, None, "blau" if t < viel else "gold", maxw=1300); Q.tag("Nicht massstäblich", 780, y + 262, 34, "dunkel", H1 + .6, j30 - .1); Q.label("Innenrand", 90, y + 262, 34, (190, 220, 255), H1 + .5); Q.label("Aussenrand", 1325, y + 262, 34, (190, 220, 255), H1 + .7)
            if t > j30 - .1: Q.p("boden_schnee", 520, 1130, .62, j30 - .05, None, sh=.3); Q.p("urmensch_wave", 460, 1100, .62, j30 + .05, None, anchor="foot", inn="drop"); Q.p("feuer", 610, 1100, .32, j30 + .2, None, anchor="foot"); Q.tag("Vor 30'000 Jahren war Eiszeit", 1000, 1055, 40, "dunkel", j30 + .35)
        Q = P.teil(I1, und2 + .05, "rechts", "zoom")
        if Q:      # hinaus: Ortsende
            u = t - I1; brockenflug(Q, .30 * u + .2 + .25 * ein(u / 3, 2), 1 - .8 * ss(anderth, durch, t), 760, 690); x = lerp(1900, 840, eout((t - anderth + .55) / .8)); Q.p("ortsschild_sonnensystem", x, 815 + 8 * sn(t * 1.7), .84, None, rot=1.5 * sn(t * 1.3)); Q.strike(x - 4, 672, 760, -14, durch - .08); Q.burst(x, 672, durch, 34, "ice", 560, 1.0, 4); Q.word("1,5 JAHRE", 700, 385, 140, anderth - .1, None, "gold", .02, "pop", maxw=900)
        if t > und2 - .25: schleier(P, (1, 1, 6), .93 * ss(und2 - .25, und2 + 1.1, t) * (1 - .12 * ss(J1, J1 + .5, t)))      # das Nichts
        if und2 + .4 < t < J1 + .2:      # ein paar letzte Staubkoerner treiben vorbei, sonst nichts
            r = np.random.default_rng(31); f = ss(und2 + .4, und2 + 1.4, t) * (1 - ss(J1 - .2, J1 + .2, t))
            for i in range(34): b, z = r.uniform(0, 6.28), (r.uniform(0, 1) + (t - und2) * .07) % 1; P.halo(560 + 1150 * z * cs(b), 740 + 640 * z * sn(b), 5 + 13 * z, (190, 205, 255), .75 * f * z)
        if t > J1 - .1:      # Oxi friert ein
            k = back((t - J1) / .5, 1.3); tf = E("tiefgefroren"); P.halo(1000, 720, 640, (60, 120, 230), .30 * cl(k)); sp = prop("eiszapfen_rand")["spr"][0]; X, Y, z = P.xy(540, 285); blit(P.img, sp, X, Y - 420 * (1 - eout((t - J1) / .5)) + 60, 2000 / sp.w * z, 0, 1.)
            kalt(); P.p("thermometer_kalt", 1270, 760 + 6 * sn(t * 40) * math.exp(-max(0, t - J1 - .3) * 1.2), 1.12, J1 + .15, None, rot=6 * sn(t * 1.5)); P.tag("unter –260 °C", 1210, 1095, 56, "blau", E("Hier", 2)); q = tf - .12
            if t > q: P.p("badeente", 860, 800, .56, q + .02, None, inn="drop", frame=0, sh=0); P.p("eiswuerfel", 860, 800, 1.0, q, None, a=.55, inn="drop", frame=0); P.burst(860, 800, q + .32, 30, "ice", 520, 1.1, 6)
            else: P.p("schneeflocke", 860, 780, .8, E("Brrr") - .05, q - .05, rot=t * 40)
        reif(P, voll * (1 - ss(und2 - .2, und2 + .6, t)) if t < J1 else (.35 + .65 * ss(J1, J1 + 1.2, t)) * (1 - ss(E.z - .35, E.z - .01, t))); oxi(); haube(P, ss(eisig, eisig + 2.2, t))
    # ================================================= proxima
    raum, wie, wa, son, sand, laeg, sand2, dreis, kmw = X_("Raum"), X_("Wie"), X_("Wäre"), X_("Sonne"), X_("Sandkorn"), X_("läge"), X_("Sandkorn", 2), X_("30"), X_("Kilometer"); L1 = wa - .12; L2 = laeg + .22; M1 = X_[1] - .22; vier, mon, prx, naech, N1_ = X_("4"), X_("Monaten"), X_("Proxima"), X_("nächste", 2), X_[2] - .16; kl, zw, kue, schw = X_("kleiner"), X_("Zwerg"), X_("kühler"), X_("schwächer"); O1 = X_[3] - .16; voy, du_, j75, unt = X_("Voyager"), X_("du", 2), X_("75"), X_("unterwegs")
    jahre = lambda t: lerp(1.6, 3.55, ss(X_.a + .1, L1, t)) if t < L1 else lerp(3.55, 3.98, (t - L1) / (vier - .4 - L1)) if t < vier - .4 else lerp(3.98, 4.24, ss(vier - .4, mon + .3, t))
    D_ = 5200.
    def proxima(P, t, oxi):
        Q = P.teil(X_.a, L1, None, "zoom")
        if Q:      # Strecke im echten Massstab: 4,24 Lichtjahre, die Wolke reicht 1,58 weit
            schleier(P, (5, 3, 16), lerp(.80, .72, ss(X_.a, X_.a + .6, t)) * (1 - ss(L1 - .32, L1 - .01, t))); xs, xp, y = -240, 1370, 640; f = (xp - xs) / 4.24; oort(Q, xs, y, 1.58 * f, .9, 2 + .1 * t); stern(Q, xs, y, 12, (255, 226, 150)); Q.sonne(xp, y, 20, "stern_rot"); q = jahre(t); xk = xs + q * f; leuchten(Q, [[(xs, y), (xp, y)]], (90, 80, 140), 4, .8); spur(Q, [(lerp(xs, xk, i / 12), y) for i in range(13)], (255, 214, 120), 15); stern(Q, xk, y, 12, (255, 190, 100))
            for j in range(1, 5): on = q > j; Q.halo(xs + j * f, y, 32, (255, 190, 90) if on else (130, 130, 210), .95); Q.label(f"{j} Jahr" + ("e" if j > 1 else ""), xs + j * f, y + 58, 36, (255, 226, 170) if on else (170, 170, 215), X_.a + .1 + .1 * j)
            Q.label("Proxima", xp, y - 72, 36, (255, 170, 140), X_.a + .5); Q.tag("Strecke im echten Massstab", 200, 1080, 38, "dunkel", X_("durch")); Q.word("WIE LEER?", 850, 430, 175, wie - .08, None, "cream", .03, "pop", maxw=900)
        Q = P.teil(L1, L2, "zoom", "links")
        if Q:      # die Sonne wird zum Sandkorn
            schleier(P, (8, 5, 24), .55 * ss(L1 - .3, L1 + .05, t)); k = ss(sand - .12, sand + .10, t); R = 285; k < 1 and Q.sonne(660, 720, R, a=1 - k); q = prop("sandkorn"); X, Y, z = Q.xy(660, 720); Q.halo(660, 720, 560 * k, (255, 180, 80), .5 * k); k > 0 and blit(P.img, q["spr"][int(t * 30) % q["n"]], X, Y, (R * 2.25 / q["spr"][0].w) * z * (1 + .12 * math.exp(-max(0, t - sand) * 7)), 0, k); Q.burst(660, 720, sand - .05, 34, "spark", 620, .8, 4); Q.dim(660 - R, 660 + R, 395, sand + .08, None, .7); Q.tag("1 Millimeter", 1190, 440, 54, "gold", sand + .16); Q.word("SONNE", 1210, 720, 130, son - .1, sand - .1, "gold", .02, "pop", maxw=420); Q.word("SANDKORN", 1210, 720, 130, sand, None, "cream", .02, "pop", maxw=500)
        Q = P.teil(L2, M1, "rechts", "unten")
        if Q:      # 28,8 Kilometer uebers Land, Bern nach Solothurn
            k = ss(laeg + .85, dreis + .25, t); off = D_ * k; himmel(P, ss(L2 - .25, L2 + .1, t) * (1 - ss(M1 - .3, M1, t))); Q.wolken(-90, 380, 620, 6, .8, .9, 4); sp = prop("tagland")["spr"][0]; s = 1960 / sp.w; w = sp.w * s - 4; j0 = int(math.floor((off - 960) / w))
            for j in range(j0 - 1, j0 + 4):
                x = 540 + j * w - off; X, Y, z = Q.xy(x, 1372); blit(P.img, sp, X, Y, s * z * 1.004, 0, 1., None, sp.h, -1 if j % 2 else 1)
            for u, nm, txt, ort_, b, g in ((40, "baer", "Die Sonne", "Bern", 1.0, L2 + .02), (D_ + 40, "kirche", "Der nächste Stern", "Solothurn", 1.05, dreis - .4)):
                x = 540 + u - off
                if -900 < x < 2100: Q.p(nm, x, 1165, b, None, anchor="foot", sh=.3); Q.tag(ort_, x, 1130, 44, "blau"); q = back((t - g) / .4, 1.6); lupe(Q, x + 470, 800, 150, q); q > .5 and Q.tag(txt, x + 500, 1040, 46, "gold" if nm == "baer" else "rot", g + .1)
            if .02 < k < .98: Q.wind(520, 1080, 9, 3000, .5, (255, 255, 255), -1)
            Q.count(zahl(28.8 * k) + " km", 600, 420, 180, laeg + .7, None, "gold", maxw=800); Q.tag("Dazwischen: nichts", 600, 560, 50, "dunkel", sand2 + .1, dreis + .15); Q.burst(1050, 800, dreis + .3, 28, "spark", 420, .8, 3)
        if t > M1 - .3 and t < N1_ + .3:      # der rote Zwerg geht auf
            Q = P.teil(M1, N1_, "unten", "links")
            if Q:
                k = ss(mon + .10, prx + .25, t); auf = eout((t - M1) / 1.6, 2); R = lerp(980, 265, k); x, y = lerp(540, 640, k), lerp(lerp(2150, 1640, auf), 745, k); schleier(P, (40, 4, 10), .5 * (1 - k) * ss(M1 - .3, M1 + .25, t)); Q.halo(x, y, R * 1.8, (255, 70, 40), .5); Q.sonne(x, y, R, "stern_rot")
                for i, (w0, tt, g) in enumerate(((-.6, vier - .3, 1.), (-2.4, prx, 1.), (.5, naech, .9), (-1.45, naech + 1.1, 1.1))):      # Ausbrueche am Rand
                    u = (t - tt) / 1.5
                    if 0 < u < 1: h_ = .34 * g * sn(pi * u) ** .7; [leuchten(Q, [[(x + R * cs(w0 + .17 * c * q_) * (1 + h_ * c2), y + R * sn(w0 + .17 * c * q_) * (1 + h_ * c2)) for c, c2 in [(-cs(pi * j / 16), sn(pi * j / 16)) for j in range(17)]]], c_, th, .9 * sn(pi * u)) for q_, c_, th in ((1., (255, 110, 50), 12), (.62, (255, 190, 110), 7))]
                P.kapitel(vier - .06, "4 JAHRE", mon - vier + .2, "und knapp 3 Monate", "gold") if t < mon + .7 else None; Q.word("PROXIMA CENTAURI", 730, 400, 140, prx - .08, None, "rot", .018, "pop", maxw=1230); Q.tag("4,24 Lichtjahre entfernt", 640, 1105, 48, "dunkel", naech - .1)
                a = ss(naech, naech + .5, t); stern(Q, 1165, 560, 15, (255, 240, 200), a); stern(Q, 1232, 592, 12, (255, 206, 150), a); Q.label("Alpha Centauri A und B:", 1180, 690, 40, (255, 226, 200), naech + .3); Q.label("ein bisschen weiter weg", 1180, 742, 40, (255, 226, 200), naech + .4)
        Q = P.teil(N1_, O1, "rechts", "oben")
        if Q:      # echter Groessenvergleich: 0,154 Sonnenradien
            R = 620; r = R * .1542; xz, y = 330, 700; Q.sonne(1500, 760, R); Q.sonne(xz, y, r * back((t - N1_) / .5), "stern_rot"); Q.eyes(xz, y, r * 1.15, "happy" if t < schw else "sad", t); Q.tag("Proxima", xz, y - 170, 46, "rot", kl - .1); Q.tag("Sonne", 1210, 470, 54, "gold", N1_ + .3); Q.tag("Durchmesser: nur rund 1/7", xz + 60, y + 165, 44, "dunkel", zw - .15); Q.tag("2'700 °C", xz + 265, y - 10, 50, "rot", kue - .08); Q.tag("5'500 °C", 1180, 700, 58, "orange", kue + .1); Q.tag("leuchtet rund 600-mal schwächer", xz + 60, y + 262, 44, "dunkel", schw - .05)
        Q = P.teil(O1, T - .75, "unten", "rechts")
        if Q:      # Voyager kommt 75'000 Jahre spaeter
            k = ss(voy - .35, j75 + .10, t); y = 610; x = lerp(1560, 470, k); Q.sonne(215, y, 98, "stern_rot"); leuchten(Q, [[(330, y + 88), (1500, y + 88)]], (120, 90, 140), 5, .8); leuchten(Q, [[(x, y + 88), (1500, y + 88)]], (120, 180, 255), 9, .9); Q.p("voyager", x, y - 5 + 6 * sn(t * 2), .60, None, flip=True, rot=-3 * sn(t)); v = 75000 * k; Q.count(tausend(round(v / 100) * 100) + " JAHRE", 780, 865, 180, voy - .3, None, "blau", maxw=1050); Q.burst(430, y, j75 + .1, 30, "spark", 420, .9, 6);
            Q.p("sanduhr", 1385, 890, .50, voy + .1, None, rot=360 * ss(0, 1, ((t - voy) * .9) % 1) if k < 1 else 0, sh=.3); Q.tag("Voyager", 520, 1025, 46, "blau", voy); Q.tag("Du: 4,24 Jahre", 930, 1025, 54, "gold", du_ - .1)
        oxi(); haube(P, 1 - ss(vier + .2, mon + 1.2, t), ss(vier, mon + 1.2, t))
    # ================================================= Oxi
    O = oxi_plan(V, [(0, "links", "side", "wow", dict(zu=(540, 680))), (jahr, None, "up", "joy", dict(huepf=True)), (B1, "klein_links", "point", "wow", dict(zu=(1000, 560))), (lj, None, "up", "joy", dict(huepf=True)), (C1, "klein_links", "side", "wow", dict(zu=(480, 690))), (hell_ - .1, None, "point", "happy", dict(zu=(SX, SY))), (nurS - .3, None, "think", "think", dict(zu=(700, 700))), (D1, "links", "wave", "joy", dict(zu=(720, 650), huepf=True)), (hause - .1, None, "hug", "love", dict(zu=(720, 650))), (D2, "klein_links", "shock", "wow", dict(zu=(640, 700))), (wo, None, "point", "wow", dict(zu=(700, 700))),
                     (E.a + .3, "flug_links", "fly", "wow", dict(zu=(700, 640))), (eisig, None, "hug", "wow", dict(zu=(500, 700))), (vie, None, "think", "think", dict(zu=(560, 430))), (F1, "links", "point", "wow", dict(zu=(1100, 600))), (G1, "klein_rechts", "sideL", "think", dict(zu=(800, 690))), (nie - .1, None, "shrug", "meh", dict(zu=(800, 690))), (brk, None, "pointL", "wow", dict(zu=(800, 690))), (weit, None, "shrug", "sad", dict(zu=(800, 690))),
                     (H1, "klein_links", "side", "talk", dict(zu=(300, 670))), (jz + .1, None, "think", "think", dict(zu=(500, 600))), (j30, None, "shock", "wow", dict(zu=(900, 900))), (I1, "links", "fly", "joy", dict(zu=(900, 650))), (durch, None, "wave", "joy", dict(zu=(820, 650), huepf=True)), (und2 + .1, (560, 770, .055), "down", "meh", dict(zu=(560, 500))), (J1, "gross_links", "hug", "sad", dict(zu=(700, 760))), (E("Hier", 2), None, "shock", "wow", dict(zu=(1000, 760), huepf=True)), (E("tiefgefroren") - .1, None, "hug", "sad", dict(zu=(860, 800))),
                     (X_.a + .15, (760, 1130, .34), "down", "meh", dict(zu=(1000, 640))), (X_("fast"), None, "think", "think", dict(zu=(1100, 640))), (wie, None, "shrug", "meh", dict(zu=(850, 430))), (L1, "links", "point", "wow", dict(zu=(660, 720))), (L2 + .1, "flug_links", "fly", "joy", dict(zu=(900, 700))), (dreis + .2, None, "point", "wow", dict(zu=(1050, 800))), (M1, "links", "shock", "wow", dict(zu=(640, 1000))), (prx, "flug_links", "up", "joy", dict(zu=(640, 745), huepf=True)), (naech, None, "point", "love", dict(zu=(640, 745))), (N1_, "klein_links", "side", "happy", dict(zu=(330, 700))), (kue, None, "think", "think", dict(zu=(700, 700))), (O1, "links", "hips", "happy", dict(zu=(700, 700))), (du_ - .1, None, "thumbs", "joy", dict(zu=(900, 800))), (j75 + .2, None, "shock", "wow", dict(zu=(800, 850))), (unt, None, "shrug", "happy", dict(zu=(600, 800))), (T - .7, "links", "side", "wow", dict(zu=(900, 700)))], start="da", hops=[], spins=[])
    O["pos"] = [(p[0], p[1], 1.7) if len(p) > 2 and p[1][2] == .055 else p for p in O["pos"]]
    def uhr(t):
        if t < jahr + .05: return f"{int(30 + 335 * ss(-.2, jahr + .05, t))} Tage"      # Teil 3 endet bei 30 Tagen, nie rueckwaerts
        if t < I1: return "1 Jahr"
        if t < X_.a: return zahl(lerp(1., 1.6, ss(I1, durch, t)), 1) + (" Jahre" if t > I1 + .35 else " Jahre")
        return zahl(jahre(t), 2 if t > mon else 1) + " Jahre"
    return dict(
        mood="suspense", counter=None, uhr=uhr, theme=dict(wolke="space", eis="cold", proxima="rose"), trans=dict(eis="zoom", proxima="zoom"), scenes=dict(wolke=wolke, eis=eis, proxima=proxima), kapsel=[(0, T + 1)],
        cam=[(0, (0, 0, 1.0)), (lj - .3, (0, 0, 1.03), .8), (C1 - .2, (0, 0, 1.), .3), (hell_, (0, 0, 1.04), 3), (D1 - .2, (0, 0, 1.), .3), (D1 + .4, (0, 0, 1.03), 1.8), (D2 - .1, (0, 0, 1.), .3), (F1 + .2, (0, 0, 1.04), 1.8), (G1 - .2, (0, 0, 1.), .3), (nie, (0, 0, 1.03), 3), (H1 - .2, (0, 0, 1.), .3), (prx + .6, (0, 0, 1.04), 3), (N1_ - .2, (0, 0, 1.), .3)],
        shake=[(jahr, 14), (lj, 8), (hell_, 5), (hause + .15, 6), (durch, 14), (J1 + .1, 6), (E("tiefgefroren") + .2, 14), (sand - .05, 8), (dreis + .3, 7), (vier, 14)], rumble=[(.1, jahr, 3), (E("Brrr"), E.z - .3, 3.2), (M1 + .1, prx, 4)],
        blur=[(.3, jahr), (laeg + .95, dreis + .15), (D2 - .25, D2 + .5)], warp=[(.05, .5), (B1, .4), (I1, max(1.2, und2 - I1)), (T - .3, .5)], flash=[(jahr, .30), (sand - .05, .22), (vier, .22)],
        oxi=O, sfx=ton("lichtreise-k4", dazu=[(.1, "whoosh", .4), (jahr - .02, "impact", .45), (D2 - .2, "whoosh", .4), (durch, "impact", .42), (laeg + .85, "whoosh", .5), (vier - .02, "impact", .45), (M1, "rumble", .25, 2.2)]))

def wortzeiten(V):
    """echte Wortzeiten aus den Aufnahmen (Tempo 1.1) statt der geschaetzten; aendert Untertitel und Z(...) gemeinsam"""
    E = os.path.join(S3.REPO, "factory/long/lichtreise/el"); ch = json.load(open(f"{E}/chunks.json")); bu = lambda s: len(re.sub(r"[^a-zäöüß]", "", s.lower())); sp = {}
    import importlib.util as iu; q = iu.spec_from_file_location("lr_script", f"{E}/../script.py"); m = iu.module_from_spec(q); q.loader.exec_module(m)
    for nm, idxs, te in [(f"helmut_{i + 1}", x, 1.1) for i, x in enumerate(ch["helmut"])] + [("oxi", ch["oxi"], 1.)]:
        f = f"{E}/{nm}.words.json"
        if not os.path.exists(f): continue
        w = json.load(open(f)); w = w if isinstance(w, list) else w["words"]; w = [x for x in w if x.get("type", "word") == "word" and x["text"].strip() and not x["text"].startswith("[")]; p = 0; ende = -9.
        for i in idxs:
            need, got, a = bu(m.LINES[i][1]), 0, p
            while p < len(w) and got < need: got += bu(w[p]["text"]); p += 1
            W_ = [x for x in w[a:p] if bu(x["text"])]
            if W_: lo = max((ende + W_[0]["start"]) / 2 if a else 0., W_[0]["start"] - .08); sp[i] = [((x["start"] - lo) / te, (x["end"] - lo) / te) for x in W_]; ende = W_[-1]["end"]
    for c in V.scenes:
        for L in c["lines"]:
            s = sp.get(L["idx"]); k = [i for i, x in enumerate(L["words"]) if re.search(r"\w", x[0])]
            if s and len(s) == len(k):
                for i, (a, b) in zip(k, s): L["words"][i] = [L["words"][i][0], a, b]
                for i in range(1, len(L["words"])):
                    if i not in k: L["words"][i] = [L["words"][i][0], L["words"][i - 1][2], L["words"][i - 1][2] + .05]
            else: print("Wortzeiten geschaetzt:", L["idx"], len(s or []), len(k))

def direct(V):
    """Oxis Animation wurde mit den geschaetzten Wortzeiten gerendert und bleibt so (hoechstens 1 s Unterschied); Bilder, Untertitel und Ton folgen den echten Wortzeiten."""
    O = _direct(V)["oxi"]; wortzeiten(V); D = _direct(V); D["oxi"] = O; return D
