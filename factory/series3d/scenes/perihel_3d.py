"""perihel-3d: Heute Nacht war die Sonne so nah wie nie im Jahr (Umbau in 3D, 22.12.2026), ohne Fakten-Zaehler.
Echt gerechnet: Kepler-Bahn, Balken 147/152 im Massstab, Einfallswinkel an der Erdkugel (Zuerich 19,9 Grad), Lichtfleck der Taschenlampe, Vorsprung im Rennen (3,4 %), Tage von Winter und Sommer."""
import math, cv2, numpy as np, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, cl, prop
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
EX = .45          # gezeichnete Exzentrizitaet (echt 0,0167)
KIPP, HOCH = 23.4, 19.9          # Achse, Mittagshoehe der Sonne in Zuerich am 3. Januar
GELB, BLAU, ORA = (120, 220, 255), (255, 170, 80), (60, 150, 255)          # Spurfarben BGR
WI, SO = (70, 150, 255), (255, 140, 46)          # Winter / Sommer RGB

# ------------------------------------------------ Kleinteile
def balken_bild(w, h, col, q=2):          # plastischer Balken als Sprite (RGB)
    im = np.zeros((int(h * q), int(w * q), 4), np.uint8); H_, W_ = im.shape[:2]; r = int(min(H_, W_) * .28); m = np.zeros((H_, W_), np.uint8)
    cv2.rectangle(m, (r, 0), (W_ - r - 1, H_ - 1), 255, -1); cv2.rectangle(m, (0, r), (W_ - 1, H_ - r - 1), 255, -1); [cv2.circle(m, p, r, 255, -1, cv2.LINE_AA) for p in ((r, r), (W_ - r - 1, r), (r, H_ - r - 1), (W_ - r - 1, H_ - r - 1))]
    y = np.linspace(0, 1, H_)[:, None]; f = 1.16 - .50 * y; f = f + .55 * np.exp(-((y - .17) / .07) ** 2); c = np.array(col[::-1], float)[None, None]; im[..., :3] = np.clip(c * f[..., None] + 26 * np.exp(-((y - .17) / .07) ** 2)[..., None], 0, 255); im[..., 3] = m; return S3.Spr(im)
_b = {}
def balk(P, x0, x1, y, h, col, a=1.):          # Balken von x0 bis x1
    w = x1 - x0
    if w < 3 or a < .02: return
    k = (tuple(col), int(h), max(4, int(round(w / 4) * 4)))
    if k not in _b: _b[k] = balken_bild(k[2], h, col)
    s = _b[k]; X, Y, z = P.xy((x0 + x1) / 2, y); S = s.shadow(); S3.blit(P.img, S, X + 8, Y + 14, z * 2, 0, .4 * a); S3.blit(P.img, s, X, Y, z / 2, 0, a, sx=w / k[2])
def sonne(P, x, y, R, mood="happy", look=(0, 0), a=1.):
    P.sonne(x, y, R, a=a); P.eyes(x, y, R, mood, P.t, look, a)
def erde(P, x, y, R, lon, lat=10, kipp=0., sun=(-52, 24), mood=None, look=(0, 0), glow=(110, 170, 255), a=1.):
    if kipp:          # Kugel kippt im Bild (positiv = gegen den Uhrzeiger), das Licht bleibt, woher es kommt
        c, q = cs(rad(kipp)), sn(rad(kipp)); vx, vy = cs(rad(sun[1])) * sn(rad(sun[0])), sn(rad(sun[1])); vz = cs(rad(sun[1])) * cs(rad(sun[0])); x0, y0 = vx * c + vy * q, -vx * q + vy * c; so = (round(math.degrees(math.atan2(x0, vz)), 1), round(math.degrees(math.asin(cl(y0, -1, 1))), 1))
        X, Y, z = P.xy(x, y); k = S3.planet_img("earth", R * z, lon % 360, lat, so, 0., None); P.halo(x, y, R * 1.22, glow, .55 * a); S3.blit(P.img, k, X, Y, R * z / k.R, -kipp, a)
    else: P.planet("earth", x, y, R, lon=lon % 360, lat=lat, sun=sun, spin=0., glow=glow, a=a)
    mood and P.eyes(x, y, R, mood, P.t, look, a)
def achse(P, x, y, R, kipp, a=1.):          # Stab hinter der Erde (davor zeichnen)
    P.p("achse_stab", x, y, R * 3.0 / 1100, None, rot=kipp, a=a, sh=.25)
def flocken(P, k, n=46, y1=1230):          # weiche 3D-Schneeflocken, k = Dichte 0..1
    r = np.random.default_rng(12); t = P.t
    for i in range(int(n * k)):
        q, x0, y0 = r.uniform(.5, 1.5), r.uniform(0, 1180), r.uniform(0, 1500); y = (y0 + t * 260 * q) % 1500 - 90; x = (x0 + 38 * sn(t * 1.4 * q + i) - t * 46 * q) % 1180 - 50; a = min(1, k * 1.5) * (1 - ss(y1 - 60, y1 + 70, y))
        if a < .03: continue
        if i % 4 == 0: P.p("schneeflocke", x, y, .10 + .07 * q, None, rot=t * 60 * q + i * 40, a=a, sh=.15, phase=i * .3)
        else: X, Y, z = P.xy(x, y); c = P.img.copy() if a < .95 else P.img; cv2.circle(c, (int(X * 16), int(Y * 16)), int((3 + 5 * q) * 16), (255, 250, 244), -1, cv2.LINE_AA, 4); a < .95 and cv2.addWeighted(c, a, P.img, 1 - a, 0, P.img)
def strich(P, pts, col, th, a=1., an=1., luecke=0):          # gestrichelte Kurve (BGR)
    n = int((len(pts) - 1) * cl(an)); q = [P.xy(*p)[:2] for p in pts[:n + 1]]
    if n < 1 or a < .02: return
    c = P.img.copy(); [cv2.line(c, (int(q[i][0] * 8), int(q[i][1] * 8)), (int(q[i + 1][0] * 8), int(q[i + 1][1] * 8)), col, th, cv2.LINE_AA, 3) for i in range(n) if not luecke or (i // luecke) % 2 == 0]; cv2.addWeighted(c, a, P.img, 1 - a, 0, P.img)

# ------------------------------------------------ Umlaufbahn (von schraeg oben): M = 0 sonnennah (3. Januar, links), .5 sonnenfern (Juli, rechts)
def kep(M, e):
    m = 2 * pi * M; E = m
    for _ in range(12): E -= (E - e * sn(E) - m) / (1 - e * cs(E))
    return E
NEI = [.62, 345]          # Blickwinkel, Groesse
def bahn_p(E, e, X=540, Y=690, A=None, nei=None): A = A or NEI[1]; return X - A * (cs(E) - e), Y + A * math.sqrt(1 - e * e) * sn(E) * (nei or NEI[0])          # Sonne im Brennpunkt bei (X, Y)
def bahn_z(P, e, X, Y, A=None, a=.8, an=1., col=(255, 190, 130)): q = [bahn_p(i / 120 * 2 * pi, e, X, Y, A) for i in range(121)]; P.trail(q[: max(2, int(121 * an))], tuple(c * .55 for c in col), 5, a); strich(P, q, col, 4, .75 * a, an)

# ------------------------------------------------ Lichtfleck der Taschenlampe auf dem Boden, echt gerechnet
def boden_xy(x, y): d = 6.2 - y * .72; f = 1180 / d; return 540 + x * f, 610 + (2.55 - y * .69) * f * .62          # Bodenebene -> Bild (x rechts, y nach hinten)
_g = {}
def lampe_boden(P, h, X0=0., an=1.):          # h = Winkel des Strahls zum Boden (Grad); Boden mit Platten, Helligkeit ~ 1 / beleuchtete Flaeche
    N, M = 540, 360
    if not _g:
        xs = np.linspace(-3.0, 3.0, N, dtype=np.float32)[None].repeat(M, 0); ys = np.linspace(1.55, -1.75, M, dtype=np.float32)[:, None].repeat(N, 1); _g["x"], _g["y"] = xs, ys; fx, fy = (xs + 9) % .5, (ys + 9) % .5; fu = np.minimum(np.minimum(fx, .5 - fx), np.minimum(fy, .5 - fy)); k = np.clip(fu / .016, 0, 1) * .45 + .55; no = cv2.resize(np.random.default_rng(4).random((36, 54)).astype(np.float32), (N, M), interpolation=cv2.INTER_CUBIC) * .10 + .92; _g["t"] = k * no
        q0 = np.float32([[0, 0], [N, 0], [N, M], [0, M]]); q1 = np.float32([boden_xy(*p) for p in ((-3, 1.55), (3, 1.55), (3, -1.75), (-3, -1.75))]); _g["q"] = (q0, q1); _g["rand"] = np.clip(np.minimum(np.minimum(xs + 3, 3 - xs) / .5, np.minimum(1.55 - ys, ys + 1.75) / .35), 0, 1) ** .8
    s = sn(rad(h)); r = .52; d = np.hypot((_g["x"] - X0) * s, _g["y"]) / r; L = np.clip(1.10 - d, 0, 1); L = np.clip(L / .22, 0, 1) ** 1.4 * s * an; I = (.34 + .92 * L) * _g["t"]; hw = np.clip(L - .75, 0, 1) * .5
    im = np.stack([I * (150 + 40 * L) + hw * 80, I * (150 + 88 * L) + hw * 120, I * (176 + 79 * L) + hw * 120], -1); q1 = np.float32([P.xy(*p)[:2] for p in _g["q"][1]]); m = cv2.getPerspectiveTransform(_g["q"][0], q1); wa = cv2.warpPerspective(np.clip(im, 0, 255).astype(np.uint8), m, (S3.W, S3.H), flags=cv2.INTER_LINEAR); al = cv2.warpPerspective((_g["rand"] * 255).astype(np.uint8), m, (S3.W, S3.H)); al = cv2.merge([al] * 3); P.img[:] = cv2.add(cv2.multiply(P.img, cv2.bitwise_not(al), scale=1 / 255), cv2.multiply(wa, al, scale=1 / 255))
def kegel(P, p0, w0, p1, p2, col, a):          # heller Lichtkegel von der Lampe (Oeffnung w0) zu den Raendern p1, p2
    a_ = math.atan2((p1[1] + p2[1]) / 2 - p0[1], (p1[0] + p2[0]) / 2 - p0[0]); nx, ny = -sn(a_) * w0, cs(a_) * w0; A, B = (p0[0] + nx, p0[1] + ny), (p0[0] - nx, p0[1] - ny); p1, p2 = (p1, p2) if (p1[0] - p0[0]) * nx + (p1[1] - p0[1]) * ny > 0 else (p2, p1); licht(P, [A, p1, p2, B], col, a)
def licht(P, pts, col, a):          # Flaeche aus Licht (addiert, weicher Rand)
    q = np.array([P.xy(*p)[:2] for p in pts]); L = np.zeros((S3.H // 2, S3.W // 2, 3), np.uint8); cv2.fillPoly(L, [np.int32(q / 2 * 16)], tuple(float(c * a) for c in col), cv2.LINE_AA, 4); L = cv2.GaussianBlur(L, (0, 0), 3); P.img[:] = cv2.add(P.img, cv2.resize(L, (S3.W, S3.H), interpolation=cv2.INTER_LINEAR))

def direct(V):
    Z = worte(V); T = V.dur
    H, O, J_, A, L, U, R, E = (Z[k] for k in ("hook", "orbit", "july", "axis", "lampe", "sued", "tempo", "ende"))

    # ------------------------------------------------ gemeinsames Bild fuer Anfang und Schluss
    def kuscheln(P, t, t0, nah, wort=True):          # Sonne rueckt an die Erde heran
        k = eout((t - t0 + .55) / max(.6, nah - t0 + .35), 3); spr = .06 * math.exp(-max(0, t - nah) * 5) * sn((t - nah) * 22) if t > nah else 0; x = lerp(1120, 735, k); R_ = 335 * (1 + spr); P.halo(x, 700, 900, (255, 170, 70), .5)
        ex = 268 - 14 * ss(nah - .2, nah, t); sonne(P, x, 775 + 8 * sn(t * 1.8), R_, "love" if t > nah else "happy", (-1, 0)); erde(P, ex, 830 + 10 * sn(t * 2.1 + 1), 172, 35 - (t - t0) * 9, 30, sun=(60, 12), mood="love" if t > nah else "wow", look=(1, -.2)); P.burst(430, 720, nah, 20, "heart", 420, 1.1, 3, size=.8); P.burst(430, 750, nah, 26, "spark", 420, .8, 5); P.tag("nicht massstäblich", 800, 1152, 34, "dunkel", t0 - .3, None)
    def winter(P, t, t0, wort, schal=True):          # verschneites Feld, dahinter die riesige Sonne
        k = eout((t - t0 + .3) / .8, 3); sonne(P, 545, 660 + 150 * (1 - k), 300, "happy" if t < wort + .5 else "wow", (.3, .5)); P.boden("schneefeld", 1296, 1.12); P.p("haus", 215, 985, .52, t0 + .02, inn="drop", anchor="foot"); P.p("schneemann", 800, 1130, .86, t0 + .16, inn="drop", anchor="foot", rot=3 * sn(t * 5.2) * ss(wort, wort + .3, t)); P.extrem("kaelte", .62 * ss(wort - .35, wort + .5, t)); flocken(P, .45 + .55 * ss(wort - .3, wort + .3, t))

    def hook(P, t, oxi):     # Sonne kuschelt mit der Erde -> trotzdem Schnee
        w = H("Winter")
        Q = P.teil(H.a, H[1] - .02, None, "oben")
        if Q: kuscheln(Q, t, H.a - .2, H("nah")); Q.word("HEUTE NACHT", 540, 265, 118, -.6, None, "cream", .02, shine=.6); Q.word("SO NAH!", 540, 415, 190, H("so") - .1, None, "gold", .03, "pop"); 
        Q = P.teil(H[1] - .02, None, "unten")
        if Q: winter(Q, t, H[1], w); Q.word("TROTZDEM", 540, 250, 118, H("trotzdem") - .1, None, "cream", .02, "pop"); Q.word("WINTER?!", 540, 385, 178, w - .1, None, "eis", .03, "pop")
        oxi()

    # ------------------------------------------------ Nacht im Schlafzimmer, Abstand, Bahn
    def orbit(P, t, oxi):
        d3, k33 = O("3"), O("33")
        Q = P.teil(O.a, O[1] - .1, None, "links")
        if Q:
            Q.halo(540, 760, 760, (70, 90, 190), .5); Q.planet("moon", 965, 455, 66, lon=0, sun=(-123, 5), glow=(150, 170, 230)); Q.p("bett", 455, 900, .92, None, fps=15, sh=.35); Q.p("nachttisch", 905, 1010, .62, None, sh=.35)
            for i in range(3): u = ((t - O.a) * .55 + i / 3) % 1; Q.word("Z", 330 + 120 * u + 24 * sn(u * 7 + i), 700 - 260 * u, 60 + 60 * u, -9, None, "eis", 0, "pop") if .06 < u < .92 and t < k33 - .1 else None
            g = back((t - d3 + .15) / .5, 1.3) if t > d3 - .15 else 0; x, y, s = lerp(905, 540, g), lerp(845, 545, g), lerp(.27, 1.12, g); w = (t > k33) * 7 * math.exp(-(t - k33) * 1.6) * sn((t - k33) * 52); g > .1 and (Q.strahlen(x, y, 620 * g, (110, 255, 215), 14, .4 * g), Q.halo(x, y, 480 * g, (80, 255, 210), .45)); Q.p("wecker", x + w, y, s, None, rot=w * .8, frame=45 if t >= k33 else 10, sh=.4); Q.burst(540, 545, k33, 34, "spark", 560, .8, 4, col=((210, 255, 90), (255, 255, 255)))
            Q.tag("Schweizer Zeit", 540, 800, 40, "dunkel", k33 + .25, None); Q.word("AM NÄCHSTEN", 540, 285, 124, O("Abstand") - .1, None, "gold", .02, "pop")
        Q = P.teil(O[1] - .1, O[2] - .1, "rechts", "zoom")
        if Q:
            z = O("147"); k = ss(O[1] - .1, z + .9, t); sonne(Q, 208, 700, 184, "love", (1, 0)); erde(Q, 900, 700, 92, 60 - t * 14, 15, sun=(-66, 6), mood="happy", look=(-1, 0)); Q.dim(410, 795, 700, O[1] + .1, None, 1.15)
            for i in range(4): u = (t * .7 + i / 4) % 1; Q.halo(lerp(395, 790, u), 700 + 60 * sn(i * 2.2), 46, (255, 220, 140), .8 * sn(pi * u))
            Q.count(f"{int(147 * k + .02)} Mio. km", 540, 370, 168, O[1] + .05, None, "gold"); Q.tag("3. Januar 2027", 540, 960, 56, "blau", z + .5, None); Q.tag("nicht massstäblich", 540, 1060, 34, "dunkel", O[1] + .3, None)
        Q = P.teil(O[2] - .1, None, "zoom")
        if Q:
            kr = O("Kreis"); NEI[:] = 1., 300; e = EX * back((t - O("kein") + .05) / .55, 1.5) * (t > O("kein") - .05); strich(Q, [(540 + 300 * cs(q), 700 + 300 * sn(q)) for q in np.linspace(0, 2 * pi, 91)], (120, 110, 255), 5, .9 * ss(O("Erdbahn"), O("Erdbahn") + .2, t), 1, 2); bahn(Q, t, e, (t - O[2]) * .10 - .13)
            Q.burst(540, 700, kr, 14, "spark", 200, .7, 3); t > kr - .1 and (Q.trail([(518, 700), (562, 700)], (120, 110, 255), 9, .9), Q.trail([(540, 678), (540, 722)], (120, 110, 255), 9, .9)); Q.tag("Mitte", 640, 650, 44, "rot", kr - .1); Q.tag("Kreis", 800, 450, 50, "rot", O("kein") + .15); Q.tag("Erdbahn", 700, 840, 46, "blau", O("Erdbahn")); NEI[:] = .62, 345; Q.word("KEIN KREIS!", 540, 300, 150, O("kein") - .05, None, "rot", .025, "pop"); Q.tag("übertrieben gezeichnet", 540, 1060, 38, "dunkel", O("kein") + .3, None)
        oxi()
    def bahn(P, t, e, M, tags=False, X=None):
        X = 540 - NEI[1] * e if X is None else X; bahn_z(P, e, X, 700); x, y = bahn_p(kep(M, e), e, X, 700); vorn = y > 700
        def er(): erde(P, x, y, 52 + 10 * (y - 700) / 214 * (NEI[0] < 1), -t * 40, 15, kipp=0, sun=(-60 if x > X else 60, 8), mood="happy")
        vorn or er(); sonne(P, X, 700, 88 if NEI[0] < 1 else 78, "happy", (cl((x - X) / 200, -1, 1), 0)); vorn and er(); return x, y

    # ------------------------------------------------ Juli: weiter weg, 5 Millionen, 13 Mondstrecken
    BX, KM = 90, 900 / 152.1          # Balken: 900 px = 152,1 Mio. km
    def july(P, t, oxi):
        ju, m152 = J_("Juli"), J_("152")
        Q = P.teil(J_.a, J_[1] - .1, None, "oben")
        if Q:
            u = ss(J_.a - .1, m152 + .35, t); e = EX; X = 540 - 345 * e; x, y = bahn(Q, t, e, -.02 + .52 * u, X=X); r = 147.1 / (1 - .0167) * (1 - .0167 * cs(kep(.5 * u, .0167))); Q.trail([(lerp(X + 60, x - 40, i / 8), lerp(700, y, i / 8)) for i in range(9)], (120, 200, 255), 7, .8)
            for i in range(9):          # Licht stroemt von der Sonne in alle Richtungen
                v = (t * .75 + i / 9) % 1; w_ = i * 2.4; Q.halo(X + (95 + 420 * v) * cs(w_), 700 + (95 + 420 * v) * sn(w_) * .62, 54, (255, 215, 130), .75 * sn(pi * v))
            Q.count(f"{int(r + .02)} Mio. km", 540, 330, 168, J_.a - .2, None, "gold"); xa, ya = bahn_p(0, e, X, 700); xb, yb = bahn_p(pi, e, X, 700); Q.tag("Januar", xa + 10, ya - 112, 48, "blau", J_.a, None); Q.tag("Juli", xb - 10, yb + 128, 56, "orange", ju - .05, None); Q.tag("übertrieben gezeichnet", 540, 1060, 34, "dunkel", J_.a - .2, None)
        t5 = J_("5"); Q = P.teil(J_[1] - .1, J_[2] - .1, "unten", None)
        g = ss(J_[2] - .35, J_[2] + .15, t)          # das Reststueck waechst zum grossen Balken
        if Q:
            a = 1 - g; k1, k2 = eout((t - J_[1] + .1) / .5), eout((t - J_[1] - .1) / .6); x1 = BX + 147.1 * KM; x2 = BX + 152.1 * KM; Q.tag("Januar: 147", 250, 380 - 900 * g, 50, "blau", J_[1] - .1); balk(Q, BX, lerp(BX, x1, k1), 480 - 900 * g, 84, WI); Q.tag("Juli: 152", 230, 620 - 900 * g, 50, "orange", J_[1] + .1); balk(Q, BX, lerp(BX, x1, k2), 720 - 900 * g, 84, SO)
            for i, (yy, co) in enumerate(((480, (150, 200, 255)), (720, (255, 210, 120)))):          # Licht laeuft ueber die Balken
                for v in ((t * .9 + i * .3) % 1, (t * .9 + .5 + i * .3) % 1): BX + v * (x1 - BX) < lerp(BX, x1, (k1, k2)[i]) and Q.halo(BX + v * (x1 - BX), yy - 900 * g, 150, co, .8 * sn(pi * v) * a)
            Q.burst((x1 + x2) / 2, 720, t5, 24, "spark", 460, 1.2, 9)
        if J_[1] - .1 < t < J_[3] - .1:
            Q = P.teil(J_[1] - .1, J_[3] - .25, "unten", "links")
            if Q:
                x1, x2 = BX + 147.1 * KM, BX + 152.1 * KM; pu = 1 + .25 * abs(sn((t - t5) * 6)) * (t5 < t < J_[2] - .3); q = ss(J_("Unterschied"), J_("Unterschied") + .25, t); y = lerp(720, 520, g); q > 0 and Q.halo((x1 + x2) / 2, y, 170 * pu * (1 - g), (255, 210, 90), .9); balk(Q, lerp(x1, BX, g), lerp(x2, 990, g) if q > 0 else x1, y, 84 * (pu if g == 0 else 1), (255, 200, 50), q)
                if t < J_[2] - .1: Q.pfeil(860, 905, 968, 790, 15, GELB, 1, t5 - .1); Q.word("+5 Mio. km", 640, 985, 124, t5 - .05, J_[2] - .35, "gold", .02, "pop")
                if t > J_[2] - .1:          # 13 Strecken Erde-Mond auf dem Balken
                    ta, tb = J_[2] - .05, J_("13-mal") + .6; n = 13; w = 900 / n; u = cl((t - ta) / (tb - ta)) * n; i = min(n - 1, int(u)); f = u - int(u) if u < n else 1; [balk(Q, BX + j * w + 3, BX + (j + 1) * w - 3, 520, 60, (255, 226, 130) if j < u else (190, 140, 30)) for j in range(n) if j < u + .2]
                    erde(Q, BX - 6, 432, 44, -t * 30, 10, mood="happy")
                    for j in range(int(u)): Q.planet("moon", BX + (j + 1) * w, 452, 19, lon=0, sun=(-40, 20))
                    mx, my = BX + (i + ss(0, 1, f)) * w, 452 - 150 * 4 * f * (1 - f) * (u < n); Q.planet("moon", mx, my, 34, lon=t * 60, sun=(-40, 20), glow=(200, 210, 255)); Q.eyes(mx, my, 34, "wow" if u < n else "happy", t); Q.burst(540, 700, tb, 26, "star", 560, 1., 4, size=.7); Q.count(f"{min(13, int(u + .02))}x", 540, 760, 330, J_[2], None, "gold"); Q.tag("Strecke Erde – Mond", 540, 960, 58, "blau", J_[2] + .1, None);
        Q = P.teil(J_[3] - .25, None, "rechts")
        if Q:
            o3 = J_[3]; Q.p("sonne_comic", 800, 440, .62, None, rot=6 * sn(t * 1.3), fps=20); Q.word("JULI", 300, 320, 170, o3 - .15, None, "gold", .03, "pop"); Q.boden("boden_wiese", 1296, 1.12); Q.p("sonnenschirm", 815, 1150, .90, o3 - .15, None, inn="drop", anchor="foot", fps=20); Q.p("glace", 566, 838, .40, o3 + .1, None, rot=6 + 3 * sn(t * 2.2)); Q.p("thermometer", 965, 985, .42, o3 + .2, None, inn="drop"); P.extrem("hitze", .35 * ss(o3, o3 + .5, t))
        oxi()
        if t > J_[3] + .2:          # Oxi schwitzt
            for i, (dx, dy) in enumerate(((-118, -70), (112, -40), (-128, 20), (124, 60))): u = (t * 1.1 + i * .27) % 1; P.p("tropfen", 325 + dx * (1 + .35 * u), 745 + dy + 170 * u * u, .11, None, a=min(1, u * 6) * (1 - ss(.75, 1, u)), sh=.2)

    # ------------------------------------------------ schiefe Achse
    def axis(P, t, oxi):
        sch = A("schiefen"); eb = A("Licht") - .15
        Q = P.teil(A.a, A[1] - .1, None, "zoom")
        if Q:
            x, y, R_ = 540, 735, 235; k = ss(sch - .3, sch + .05, t); Q.halo(x, y, 520, (90, 140, 255), .5); achse(Q, x, y, R_, -KIPP); erde(Q, x, y, R_, 45 - (t - A.a) * 16, 0, KIPP, sun=(58, 6), mood="wow" if t < sch else "happy")
            strich(Q, [(x, y - 350 + i * 700 / 40) for i in range(41)], (255, 255, 255), 5, .85 * k, 1, 2); q = [(x - 318 * sn(rad(w)), y - 318 * cs(rad(w))) for w in np.linspace(0, KIPP, 20)]; k > .1 and Q.trail(q[: max(2, int(20 * k))], GELB, 12, 1.); Q.count(f"{KIPP * k:.1f}°".replace(".", ","), 195, 560, 118, sch - .2, None, "gold")
            Q.word("WARUM WINTER?", 540, 270, 118, A.a + .05, sch - .45, "eis", .02, "pop"); Q.word("SCHIEF!", 540, 270, 150, sch - .1, None, "gold", .03, "pop")
        Q = P.teil(A[1] - .1, eb, "zoom", "links")
        if Q:          # Januar und Juli: Achse zeigt immer in dieselbe Richtung
            we = A("weggeneigt"); bahn_z(Q, 0, 540, 630, 372, .7); sonne(Q, 540, 630, 122, "happy", (-1, 0)); xs = (168, 912)
            for x, su, tg, fa, t0 in ((xs[0], (62, 10), "Januar", "blau", A[1] - .1), (xs[1], (-62, 10), "Juli", "orange", A("Hälfte"))):
                kk = back((t - t0) / .4, 1.5) if t > t0 else 0
                if kk > .05: achse(Q, x, 630, 104 * kk, -KIPP); erde(Q, x, 630, 104 * kk, 200 - t * 26, 0, KIPP, sun=su); Q.tag(tg, x + (30 if x < 540 else -30), 815, 50, fa, t0 + .1)
            pu = abs(sn((t - A("Hälfte")) * 5)); Q.halo(128, 555, 120, (110, 190, 255), .55 * ss(A("Hälfte") - .1, A("Hälfte") + .1, t) * (.6 + .4 * pu)); wx, wy = 168 - 104 * sn(rad(KIPP)), 630 - 104 * cs(rad(KIPP)); Q.pfeil(wx + 6, wy - 62, wx - 74 * 1.0, wy - 150, 14, (255, 220, 130), 1, we - .1); Q.word("WEG VON DER SONNE", 540, 290, 100, we - .15, None, "eis", .014, "pop"); Q.tag("Die Achse zeigt immer gleich", 640, 1030, 44, "dunkel", A("ist") + .2); Q.tag("Abstände nicht massstäblich", 640, 1125, 34, "dunkel", A[1])
        Q = P.teil(eb, None, "rechts")
        if Q: flach(Q, t)
        oxi()
    def flach(P, t):          # Sonnenlicht kommt von rechts; gleich breite Buendel an der Erdkugel
        x, y, R_ = 330, 745, 330; fl = A("flach"); achse(P, x, y, R_ * .93, -KIPP); erde(P, x, y, R_, 278, 0, KIPP, sun=(88, 0)); an = ss(A("Licht") - .1, A("trifft") + .15, t)
        for w, br, col, tx, ty in ((90 - HOCH, 26, (255, 190, 90), "flach", 0), (0, 26, (90, 200, 255), "steil", 1)):
            yc = y - R_ * sn(rad(w)); k = R_; px = lambda q: x + math.sqrt(max(1, R_ * R_ - (y - q) ** 2)); ya, yb = yc - br, yc + br; xe = lambda q: lerp(1150, px(q), an); licht(P, [(1150, ya), (xe(ya), ya)] + [(xe(q), q) for q in np.linspace(ya, yb, 9)[1:-1]] + [(xe(yb), yb), (1150, yb)], col, .62)
            for i in range(5): u = (t * .9 + i / 5) % 1; X_ = lerp(1130, px(yc), u); u < an and P.halo(X_, yc + 12 * sn(i * 2.1), 34, (255, 240, 200), .8)
            if t > fl - .15 - .3 * ty: g = ss(fl - .15, fl + .15, t); w0, w1 = math.asin(cl((y - yb) / R_, -1, 1)), math.asin(cl((y - ya) / R_, -1, 1)); P.trail([(x + (R_ + 6) * cs(q), y - (R_ + 6) * sn(q)) for q in np.linspace(w0, w1, 16)], col, max(3, 26 * g), min(1., 3 * g))
        zx, zy = x + R_ * cs(rad(90 - HOCH)), y - R_ * sn(rad(90 - HOCH)); P.p("pin", zx, zy, .24, A("Licht"), anchor="foot", inn="drop", rot=0); P.tag("Zürich", zx - 150, zy - 78, 50, "blau", A("Licht") + .15); P.word("FLACH", 800, 300, 140, fl - .1, None, "eis", .03, "pop"); P.tag("steil", 850, y - 82, 48, "orange", fl + .05)

    # ------------------------------------------------ Taschenlampe, dann Licht auf Zuerichs Boden
    def lampe(P, t, oxi):
        s0, gr, schw, tb = L("schräg"), L("grösser"), L("schwächer"), L[1] - .1
        Q = P.teil(L.a, tb, None, "oben")
        if Q:
            h = lerp(90, 20, ss(s0 - .35, gr, t)) + 1.2 * sn(t * 2); an = ss(L("Taschenlampe") - .25, L("Taschenlampe") - .05, t); X0 = .95 * ss(s0 - .35, gr, t); lampe_boden(Q, h, X0, an); c = rad(h); lx, lz = -1.95 * cs(c), 2.05 * sn(c); f = 1180 / 6.2; gx, gy = boden_xy(X0, 0); px, py = gx + lx * f * 1.12, gy - lz * f * 1.12; r_ = .50 / sn(c); a, b = boden_xy(X0 - r_, 0), boden_xy(X0 + r_, 0)
            an > .02 and kegel(Q, (px, py), 44, a, b, (120, 190, 235), .34 * an); Q.p("taschenlampe", px - 118 * cs(c), py - 118 * sn(c), .76, None, rot=h, frame=0, sh=0); Q.halo(px, py, 120, (255, 225, 150), .9 * an)
            s0 - .1 < t and strich(Q, [boden_xy(X0 + .5 * cs(q), .5 * sn(q)) for q in np.linspace(0, 2 * pi, 61)], (255, 235, 160), 7, .95 * ss(s0 - .1, s0 + .2, t), 1, 2)
            Q.tag("vorher", boden_xy(X0, 0)[0], boden_xy(X0, 0)[1] - 78, 40, "blau", gr - .1); hl = sn(c) * an; Q.tag("Helligkeit am Boden", 610, 1022, 44, "dunkel", L("Taschenlampe") - .1); balk(Q, 300, 880, 1105, 62, (52, 58, 104)); balk(Q, 300, 300 + 580 * hl, 1105, 62, tuple(int(lerp(p, q, hl)) for p, q in ((120, 255), (110, 206), (90, 70)))); Q.tag(f"{round(100 * hl)} %", 955, 1105, 54, "orange", L("Taschenlampe") - .05)
            Q.tag("klein + hell", 790, 470, 56, "orange", L("Taschenlampe") + .1, s0 - .05); Q.word("GRÖSSER", 540, 285, 150, gr - .1, schw - .3, "gold", .025, "pop"); Q.word("SCHWÄCHER", 540, 285, 140, schw - .1, None, "eis", .02, "pop"); s0 - .1 < t and Q.tag(f"Winkel {h:.0f}°", 840, 560, 54, "dunkel", s0 + .2)
        Q = P.teil(tb, None, "unten")
        if Q:          # Lichtbuendel mit fester Breite: 1 / sin(Hoehe) Felder
            zr, d3, ob, so = L("Zürich"), L("3-mal"), L("ganz"), L("Sonne"); up = ss(so - .1, ob + .45, t); h = lerp(HOCH, 90, up); c = rad(h); w = 150; fu = w / sn(c); yb = 945; xl = 250 - 25 * up; an = ss(L("verteilt") - .3, L("verteilt") + .15, t)
            for j in range(-3, 9): balk(Q, xl - 1 + j * w + 4, xl - 1 + (j + 1) * w - 4, yb + 46, 82, (92, 100, 148))
            for j in range(-3, 9):
                q = cl(fu / w - j) if j >= 0 else 0; vis = an * (1 if j == 0 else ss(L("Mittagslicht") - .1 + .2 * (j - 1), L("Mittagslicht") + .1 + .2 * (j - 1), t)); q * vis > .02 and balk(Q, xl + j * w + 4, xl + j * w + 4 + (w - 8) * q, yb + 46, 82, tuple(int(lerp(v0, v1, .38 + .62 * sn(c))) for v0, v1 in ((92, 255), (100, 206), (148, 70))), vis)
            [balk(Q, xl + j * w + 4, xl + (j + 1) * w - 4, yb + 46, 82, (150, 140, 120), .75 * up) for j in (1, 2) if fu / w < j + .98]
            Lg = lerp(500, 500, up); dx, dy = cs(c), -sn(c); licht(Q, [(xl, yb), (xl + fu, yb), (xl + fu + dx * Lg, yb + dy * Lg), (xl + dx * Lg, yb + dy * Lg)], (60, 150, 215), .62 * an); sd = lerp(500, 500, up); sx, sy = xl + fu / 2 + dx * sd, yb + dy * sd - 6 * sn(t * 2); sonne(Q, sx, sy, 92, "happy", (-1 + up, .8)); Q.p("grossmuenster", 128, yb + 12, .60, zr - .35, None, anchor="foot", inn="drop"); Q.tag("Zürich, 3. Januar, Mittag", 540, 300, 48, "blau", zr - .1, so - .15); Q.tag("Sonne ganz oben", 720, 330, 48, "orange", so + .1)
            Q.word("fast 3x", 420, 470, 190, d3 - .1, so - .2, "gold", .03, "pop"); Q.word("1x", 760, 500, 230, ob - .3, None, "gold", .03, "pop"); Q.tag("Januar: fast 3x", 760, 690, 54, "blau", so - .05)
        oxi()

    # ------------------------------------------------ Australien
    def sued(P, t, oxi):
        um, do, ho = U("umgekehrt"), U("Dort") - .15, U("Hochsommer")
        Q = P.teil(U.a, do, None, "oben")
        if Q:
            k = ss(U.a - .2, U("Australien") + .3, t); g = back((t - um + .1) / .6, 1.2) if t > um - .1 else 0; erde(Q, 540, 850, 262, lerp(30, 134, k), lerp(30, -26, k), 180 * g, sun=(-30, -20)); Q.halo(540, 850, 300, (255, 190, 90), .18); Q.tag("Australien", 540, 1085, 62, "orange", U("Australien") - .05, None); Q.word("UMGEKEHRT!", 540, 270, 138, um - .1, None, "gold", .02, "pop"); Q.p("kaenguru", 540, 850, .46, um + .12, None, inn="pop", anchor="foot", fps=48)
        Q = P.teil(do, None, "unten")
        if Q:
            sonne(Q, 250, 520, 128, "happy", (.6, .4)); Q.boden("strand", 1296, 1.12); Q.p("palme", 905, 1040, .92, do + .02, inn="drop", anchor="foot", fps=20); Q.p("sonnenschirm", 215, 1075, .74, do + .12, inn="drop", anchor="foot", fps=20); q = ss(U[1] - .35, U[1] + .1, t); Q.p("kaenguru", lerp(590, 800, q), 1130, lerp(.98, .74, q), do + .2, inn="drop", anchor="foot", fps=48); Q.word("HOCHSOMMER!", 540, 275, 128, ho - .1, None, "gold", .02, "pop"); Q.p("koffer", 545, 1165, .52, U[1] - .1, anchor="foot", inn="drop", rot=5 * sn(t * 9)); Q.burst(540, 400, ho, 26, "confetti", 620, 1.2, 5)
        oxi()

    # ------------------------------------------------ Geschenk, Rennen, Tage
    def paket(P, x, y, s, t, auf, zit=0.):
        k = eout((t - auf) / .5) if t > auf else 0; r = zit * sn(t * 38); P.p("geschenk_box", x + r, y, s, None, sh=.4)
        if k > 0: P.halo(x, y - 70 * s, 420 * s * k, (255, 220, 120), .9 * (1 - .5 * ss(auf + .4, auf + 1.4, t))); P.strahlen(x, y - 120 * s, 700 * s * k, (255, 220, 130), 12, .5 * (1 - ss(auf + .8, auf + 1.6, t)))
        k < 1 and P.p("geschenk_deckel", x + r + 330 * s * k, y - 182 * s - 460 * s * k * (1.4 - k), s * (1 - .5 * k), None, rot=r + 130 * k, a=1 - ein(k, 4), sh=.3)
    def tempo(P, t, oxi):
        na, sk = R("Nähe"), R("schenkt"); r0 = R("rund") - .15
        Q = P.teil(R.a, R[1] - .1, None, "links")
        if Q:
            sonne(Q, 540, 560, 190, "happy" if t < sk else "love", (0, .9)); Q.p("koffer", 350, 1085, .50, None, anchor="foot", rot=-86 * ein(cl((t - R.a - .15) / .4), 2) + 7 * math.exp(-max(0, t - R.a - .55) * 6) * sn((t - R.a - .55) * 24) * (t > R.a + .55), a=1 - ss(sk - .3, sk - .1, t)); Q.word("MOMENT!", 540, 285, 170, R.a, sk - .2, "rot", .03, "pop"); k = eout((t - sk + .15) / .45) if t > sk - .15 else 0; k > 0 and paket(Q, 540, lerp(560, 960, k) - 40 * abs(sn((t - sk) * 7)) * math.exp(-(t - sk) * 2.5) * (t > sk + .2), .82 * min(1, k + .25), t, 1e9, 5 * ss(R("etwas") - .2, R("etwas"), t)); Q.tag("für dich", 250, 880, 52, "gruen", R("dir") - .1, None, 8 * sn(t * 2)); Q.burst(540, 940, sk + .25, 22, "star", 420, .9, 6, size=.7)
        Q = P.teil(R[1] - .1, r0, "rechts", "oben")
        if Q:
            e = EX; X = 540 - 345 * e; M = -.16 + (t - R[1]) * .115; q = [bahn_p(kep(M - .10 * (1 - i / 12), e), e, X, 700) for i in range(13)]; Q.trail(q, (120, 220, 255), 26, .9); x, y = bahn(Q, t, e, M, X=X); Q.tag("nah = schneller", 330, 960, 54, "blau", R("Sonne") - .1, None); Q.word("SCHNELLER!", 540, 300, 140, R("schneller") - .1, None, "gold", .02, "pop"); Q.tag("übertrieben gezeichnet", 540, 1060, 34, "dunkel", R[1], None)
        Q = P.teil(r0, R[2] - .1, "unten", "links")
        if Q: rennen(Q, t, r0)
        Q = P.teil(R[2] - .1, None, "rechts")
        if Q: tage(Q, t)
        oxi()
    def rennen(P, t, r0):          # beide starten gleich; echter Unterschied 30,29 zu 29,29 km/s
        v = 1150; u = max(0, t - r0 - .25); weg = v * (u - .35 * (1 - math.exp(-u / .35))); vor = weg * (1 - 29.29 / 30.29)
        for j in range(3): P.p("laufbahn", 540 + ((j * 1388 - weg) % 4164) - 1388, 985, .97, None, sh=.3)
        P.wind(420, 900, 8, 2300, .30 * ss(.2, .8, u), richtung=-1)
        for nm, y, x, fa, R_ in (("Juli", 868, 275, "orange", 86), ("Januar", 1035, 275 + vor, "blau", 96)):
            P.trail([(x - R_ * .6 - 190 * ss(0, .6, u) * (1 - i / 7), y + 8 * sn(i + t * 20)) for i in range(8)], (90, 170, 255) if nm == "Juli" else (255, 200, 120), 40, .55); erde(P, x, y - 3 * abs(sn(t * 13)), R_, -t * 260, 8, 0, sun=(-40, 26)); P.eyes(x, y, R_, "happy" if nm == "Januar" else "wow", t, (1, 0)); P.tag("Juli: 105'400 km/h" if nm == "Juli" else "Januar: 109'000 km/h", x + R_ + (248 if nm == "Juli" else 272), y - 6, 42, fa, r0 + (.05 if nm == "Juli" else .15))
        z = R("3600"); P.count(f"+{int(3600 * ss(z - .25, z + .75, t) / 100 + .01) * 100}", 540, 330, 230, z - .25, None, "gold"); P.tag("Kilometer pro Stunde", 540, 520, 54, "dunkel", z + .2);
    def tage(P, t):          # ein Feld = ein Tag; Winter 88,98, Sommer 93,65
        t0, f5, kz = R[2] - .05, R("fast"), R("kürzer"); w = 41; n1, n2 = 88.98, 93.65; yb = 988; paket(P, 130, 1125, .34, t, t0 + .1)
        for x0, n, col, nm, fa, z in ((85, n1, WI, "Winter", "blau", "89 Tage"), (585, n2, SO, "Sommer", "orange", "93,7 Tage")):
            for i in range(int(math.ceil(n))):
                te = t0 + .12 + i * .0125; k = eout((t - te) / .35)
                if t < te: break
                x, y = x0 + (i % 10) * w + w / 2, yb - (i // 10) * w * 1.06; f = min(1, n - i); X_, Y_ = lerp(130, x, k), lerp(1085, y, k) - 160 * sn(pi * k); mehr = nm == "Sommer" and i >= n1 - .5; c = (255, 226, 90) if mehr and t > f5 - .1 else col; pu = 1 + (.16 * abs(sn((t - f5) * 6)) if mehr and t > f5 - .1 else 0); b = (w - 6) * pu; mehr and t > f5 - .1 and P.halo(X_, Y_, 46, (255, 220, 90), .7); balk(P, X_ - b / 2, X_ - b / 2 + b * f, Y_, b, c)
            P.tag(nm, x0 + 205, 512, 52, fa, t0 + .35 if nm == "Winter" else R("Winter") + .1); P.word(z, x0 + 205, 402, 78, t0 + 1.0 if nm == "Winter" else R("Tage") - .2, None, "eis" if nm == "Winter" else "gold", .015, "pop", maxw=430)
        P.word("FAST 5 TAGE!", 540, 268, 136, f5 - .1, None, "gold", .02, "pop"); P.burst(790, 640, R("5"), 16, "star", 380, 1., 7, size=.7)
        P.tag("Winter 2026/27 und Sommer 2026", 545, 1125, 34, "dunkel", t0 + .6)

    # ------------------------------------------------ Schluss: Oxi schiebt an, dann wie am Anfang
    def ende(P, t, oxi):
        w = E("Winter"); s = E("Schneller")
        Q = P.teil(E.a, E[1] - .12, None, "rechts")
        if Q:
            u = max(0, t - s); x = 745 + 14 * sn(t * 9) * (t > s) + 60 * ss(s, s + .8, t); Q.wind(420, 1080, 12, 2600, .6 * ss(s - .1, s + .3, t), richtung=1); erde(Q, x, 800, 265, 20 - t * 30 - 210 * u * u, 8, sun=(-50, 26), mood="wow"); Q.word("SCHNELLER!", 540, 320, 150, s - .1, None, "gold", .02, "pop")
            for i in range(5): v = (t * 1.6 + i / 5) % 1; t > s and Q.p("wolke", 560 - 260 * v, 1060 - 60 * v + 22 * sn(i * 3), .10 + .16 * v, None, a=.5 * (1 - v), sh=0)
        Q = P.teil(E[1] - .12, E("Und") - .05, "links", "oben")
        if Q: kuscheln(Q, t, E[1] - .1, E("nah")); Q.word("SO NAH!", 540, 330, 190, E("nah") - .1, None, "gold", .03, "pop")
        Q = P.teil(E("Und") - .05, None, "unten")
        if Q: winter(Q, t, E("Und") - .1, w); Q.word("TROTZDEM", 540, 250, 118, E("trotzdem") - .1, None, "cream", .02, "pop"); Q.word("WINTER!", 540, 385, 190, w - .1, None, "eis", .03, "pop")
        oxi()

    S_ = (540, 700)
    return dict(
        mood="playful", counter=None, theme=dict(hook="cold", orbit="deep", july="dusk", axis="space", lampe="deep", sued="tag", tempo="rose", ende="cold"), trans=dict(orbit="left", july="left", axis="up", lampe="left", sued="right", tempo="zoom", ende="left"),
        scenes=dict(hook=hook, orbit=orbit, july=july, axis=axis, lampe=lampe, sued=sued, tempo=tempo, ende=ende),
        cam=[(0, (0, 0, 1.0)), (J_.a + .3, (0, 0, 1.0)), (J_[1] - .3, (0, -14, 1.07)), (J_[1] + .1, (0, 0, 1.0)), (J_[2] - .3, (0, -10, 1.05)), (J_[2] + .1, (0, 0, 1.0))], shake=[(O("33"), 12), (H("nah"), 10), (R("schenkt") + .3, 10), (J_("13-mal") + .6, 8)], blur=[], warp=[(.05, .5), (E("Schneller"), .9)], flash=[(O("33"), .25)],
        oxi=oxi_plan(V, [(H.a, "klein_links", "up", "love", dict(zu=(540, 700))), (H("nah"), None, "hug", "love"), (H[1] - .1, (440, 1165, .50), "shock", "wow", dict(zu=(545, 600))), (H[2] - .28, "gross_links", "hug", "sad", dict(zu=(700, 700))),
                         (O.a, (610, 1190, .44), "think", "meh", dict(zu=(450, 800))), (O("3") - .1, None, "shock", "wow", dict(zu=(540, 545), huepf=True)), (O[1] - .1, "rechts", "sideL", "happy", dict(zu=(400, 500))), (O[2] - .1, "links", "think", "think", dict(zu=S_)), (O("kein"), None, "shrug", "meh"),
                         (J_.a, "links", "side", "happy", dict(zu=(760, 700))), (J_("152"), None, "up", "wow", dict(zu=(860, 600))), (J_[1] - .1, "links", "point", "think", dict(zu=(940, 700))), (J_("5"), None, "shock", "wow", dict(zu=(940, 720))), (J_[2] - .1, "klein_links", "up", "joy", dict(zu=(540, 450))), (J_("Mond"), None, "thumbs", "joy"),
                         (A.a, "links", "think", "think", dict(zu=(540, 700))), (A("schiefen"), None, "side", "wow", dict(zu=(560, 650), tilt=12)), (A[1] - .1, (150, 1185, .44), "up", "talk", dict(zu=(168, 640))), (A("weggeneigt"), None, "sad", "sad", dict(zu=(168, 700))), (A("Licht") - .15, "rechts", "sideL", "think", dict(zu=(440, 560))),
                         (L.a, "links", "hold", "happy", dict(zu=(540, 700))), (L("grösser"), None, "shock", "wow", dict(zu=(540, 900))), (L("schwächer"), None, "sad", "meh", dict(zu=(540, 900))), (L[1] - .1, "klein_rechts", "sideL", "think", dict(zu=(400, 900))), (L("3-mal"), None, "up", "wow", dict(zu=(450, 900))), (L("ganz"), None, "pointL", "happy", dict(zu=(330, 450))),
                         (U.a, "links", "think", "think", dict(zu=(540, 800))), (U("umgekehrt"), None, "shock", "wow", dict(zu=(540, 600), roll=0)), (U("Dort"), "klein_links", "up", "joy", dict(zu=(560, 700))),
                         (R.a, "rechts", "shock", "wow", dict(zu=(540, 480))), (R("schenkt"), None, "hold", "love", dict(zu=(540, 900), huepf=True)), (R[1] - .1, "rechts", "sideL", "happy", dict(zu=S_)), (R("rund") - .1, "klein_links", "up", "joy", dict(zu=(700, 800))), (R[2] - .1, (985, 1190, .30), "sideL", "wow", dict(zu=(760, 700))), (R("fast"), None, "up", "joy", dict(zu=(760, 600))),
                         (E.a - .1, (300, 1185, .80), "side", "joy", dict(zu=(760, 800), roll=8)), (E[1] - .15, "klein_links", "hug", "love", dict(zu=(540, 700))), (E("Und") - .1, (440, 1165, .50), "shrug", "sad", dict(zu=(545, 600)))],
                     hops=[E("Schneller")], spins=[], props=[["schal", H[1] - .2, H.z + .05], ["schwimmring", U[1] - .35, U.z + .05], ["schal", E("Und") - .3, T + 1]]),
        sfx=ton("perihel-3d", dazu=[(.02, "whoosh", .30)]))
