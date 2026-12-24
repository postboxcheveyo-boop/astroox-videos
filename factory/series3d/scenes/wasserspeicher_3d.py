"""wasserspeicher-3d: 140 Billionen Mal alle Ozeane und kein Schluck trinkbar, 3D-Look v2 (24.12.2026, Produktions-Agent 1).
Zum Wiederverwenden: wolke() = Dampfwolke mit Gesicht, scheibe() = Gasscheibe raeumlich um ein Schwarzes Loch (hinten/vorne getrennt), quasar() = Loch mit Strahlen, becken() = tausende Schwimmbecken im Feld, tropfenfeld() = genau n Tropfen,
kasten() = durchsichtiger Riesenwuerfel mit Dampf, sauglinie() = Dampf fliesst durch den Trinkhalm, sonnenfeld() = Sonnen bis zum Horizont, h2o() = Wassermolekuel mit Gesicht"""
import math, numpy as np, cv2, bausteine, ablaeufe, loch3d as LO, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop, Spr, blit
sn, cs, pi = math.sin, math.cos, math.pi
st = None; _c = {}

def puffs():
    """fuenf weiche Dampfballen aus Rauschen (blau, helle Kanten)"""
    if "p" not in _c:
        g = np.random.default_rng(5); L = []; n = 340; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32); d = np.hypot(xx - n / 2, yy - n / 2) / (n / 2)
        for i in range(5):
            f = np.zeros((n, n), np.float32)
            for k, w in ((4, .5), (8, .28), (17, .15), (36, .07)): f += w * cv2.resize(g.random((k, k)).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC)
            f = np.clip((f - .28) / .44, 0, 1); a = np.clip(1.25 - d * 1.30 - .55 * (1 - f) * d ** .5, 0, 1) ** 1.15; hell = np.clip(f * .75 + .45 * (1 - (yy + xx * .4) / (n * 1.25)), 0, 1)[..., None]; d0, d1, d2 = (np.array(c, np.float32) for c in ((150, 58, 18), (255, 158, 52), (255, 244, 220))); col = np.where(hell < .5, d0 + (d1 - d0) * hell * 2, d1 + (d2 - d1) * (hell * 2 - 1)); L.append(Spr(np.dstack([col * a[..., None], a * 255]), True))
        _c["p"] = L
    return _c["p"]
_WP = [(lambda b, q, i: (q * cs(b), q * sn(b), .34 + .22 * (1 - q) + .06 * ((i * 7) % 5) / 5, i))(i * 2.39996, math.sqrt((i + .4) / 46), i) for i in range(46)]
def wolke(P, x, y, R, mood=None, a=1., tint=(1, 1, 1), look=(0, 0), hoch=.72, zitter=0., puff=1.):
    """Dampfwolke, quillt langsam; mood = Gesicht (happy, wow, sad, None)"""
    t = P.t; P.halo(x, y, R * 1.9, (70, 150, 255), .55 * a); x += zitter * sn(t * 47)
    for u, v, s, i in sorted(_WP, key=lambda q: -(q[0] ** 2 + q[1] ** 2)): X, Y, z = P.xy(x + R * u * (1 + .035 * sn(t * 1.1 + i)), y + R * v * hoch * (1 + .04 * sn(t * 1.4 + i * 2))); blit(P.img, puffs()[i % 5], X, Y, R * s * puff * 2.6 / 340 * z, i * 67 + 9 * t * (-1) ** i, .92 * a, tint=tint)
    if mood: X = x + 6 * sn(t * 1.3); P.eyes(X, y - .02 * R, R * .92, mood, t, look, a)
_SP = [(lambda g: (g[0] ** .8, g[1] * 2 * pi, g[2] * 2 - 1, .55 + .6 * g[3], int(g[4] * 5), g[5] * 360))(np.random.default_rng(100 + i).random(6)) for i in range(150)]
def scheibe(P, x, y, R, teil, neig=.40, loch=.36, a=1., gr=1., tempo=1., tint=(1, 1, 1), sog=0.):
    """Gas kreist um die Mitte; teil 'hinten' oder 'vorn'; loch = freier Innenrand (0..1), sog = wird nach innen gezogen"""
    L = []
    for r, b, h, s, k, w in _SP:
        q = loch + (1 - loch) * r; q = max(.02, q * (1 - sog)); b = b + P.t * tempo * .42 / max(.15, q) ** 1.2; Y = sn(b) * q
        if (Y < 0) == (teil == "hinten"): L.append((Y, x + R * q * cs(b), y + R * Y * neig + h * R * .07, R * s * .34 * gr * (1 + .18 * Y), k, w + P.t * 20))
    for Y, X, y_, s, k, w in sorted(L): X, y_, z = P.xy(X, y_); blit(P.img, puffs()[k], X, y_, s * 2 / 340 * z, w, .80 * a, tint=tuple(c * (.82 + .22 * Y) for c in tint))
def strahl(P, x, y, wi, L, b0, b1, a=1., col=(150, 210, 255)):
    """Lichtkegel eines Quasars, nach aussen auslaufend"""
    X, Y, z = P.xy(x, y); n = 5; M = np.zeros((S3.H // 4, S3.W // 4, 3), np.float32); w = math.radians(wi)
    for i in range(12):
        u, v = i / 12, (i + 1) / 12; p = lambda q, s: ((X + (L * q * cs(w) - s * lerp(b0, b1, q) * sn(w)) * z) / 4, (Y + (L * q * sn(w) + s * lerp(b0, b1, q) * cs(w)) * z) / 4); k = (1 - u) ** 1.3 * a * (.86 + .14 * sn(P.t * 22 - i * 1.4)); cv2.fillPoly(M, [np.int32(np.array([p(u, 1), p(v, 1), p(v, -1), p(u, -1)]) * 16)], tuple(float(c * k) for c in col[::-1]), cv2.LINE_AA, 4)
    M = cv2.GaussianBlur(M, (0, 0), 3.5); cv2.add(P.img, cv2.resize(np.clip(M, 0, 255).astype(np.uint8), (S3.W, S3.H), interpolation=cv2.INTER_LINEAR), P.img)
def quasar(P, x, y, r, k=1., wi=-68):
    """Loch strahlt: k = 0 dunkel .. 1 gleissend"""
    if k > .02: [strahl(P, x, y, wi + q, r * 8.5 * k, r * .16, r * .85, .85 * k) for q in (0, 180)]; P.halo(x, y, r * (4 + 5 * k), (120, 180, 255), .6 * k)
    LO.loch(P, x, y, r, 78, farbe="blau" if k > .4 else "gold", glut=1 + .7 * k, rot=wi + 90); k > .02 and P.halo(x, y, r * 6.5 * k, (150, 205, 255), .34 * k + .06 * sn(P.t * 17))
def linie(P, pts, th, col, a=1.):      # col RGB
    q = np.int32([[P.xy(*p)[0] * 16, P.xy(*p)[1] * 16] for p in pts]); z = P.cam[2]; c = col[::-1]
    if a > .98: cv2.polylines(P.img, [q], False, c, max(1, int(th * z)), cv2.LINE_AA, 4); return
    b = P.img.copy(); cv2.polylines(b, [q], False, c, max(1, int(th * z)), cv2.LINE_AA, 4); cv2.addWeighted(b, a, P.img, 1 - a, 0, P.img)
def glas(P, x, y, s, f=0, halm=None, rot=0.):
    """Trinkglas, f = Fuellstand 0..39; halm = (dx, rot) Trinkhalm steckt darin"""
    P.halo(x, y, 420 * s, (120, 190, 255), .30)
    if halm: P.p("trinkhalm", x + halm[0] * s, y - 165 * s, 1.18 * s, None, rot=halm[1], sh=.15)
    P.p("trinkglas", x, y, s, None, frame=int(f), rot=rot, sh=.5)
def erde(P, x, y, r, trocken=0., lon=20, a=1.):
    P.planet("earth", x, y, r, lon=lon, lat=12, glow=(110, 170, 255), a=a); trocken > .01 and P.planet("exo_wueste", x, y, r * 1.004, lon=lon, lat=12, a=trocken * a)
def tropfenfeld(w=960, h=490, nx=80, ny=50):
    """genau nx*ny Mini-Wolken als ein Bild"""
    if "tf" not in _c:
        g = np.random.default_rng(3); q = 2; im = np.zeros((h * q, w * q, 4), np.uint8); sp = prop("wolke")["spr"][0]; f = 12.2 * q / sp.w; tex, dv = sp.level(f); t0 = cv2.resize(tex, None, fx=f * dv, fy=f * dv, interpolation=cv2.INTER_AREA).astype(np.float32)
        for j in range(ny):
            for i in range(nx): t_ = t0 * np.array([1, .74, .46, 1], np.float32) * np.array([1 - .25 * g.random()] * 3 + [1], np.float32); hh, ww = t_.shape[:2]; X, Y = int(np.clip((i + .5) * w / nx * q - ww / 2 + g.uniform(-2, 2), 0, w * q - ww)), int(np.clip((j + .5) * h / ny * q - hh / 2 + g.uniform(-2, 2), 0, h * q - hh)); r = im[Y:Y + hh, X:X + ww].astype(np.float32); im[Y:Y + hh, X:X + ww] = (r * (1 - t_[..., 3:] / 255) + t_).clip(0, 255)
        _c["tf"] = im
    return _c["tf"]
AX, AY = (.9135 * 222, .4067 * .6157 * 222), (.4067 * 222, -.9135 * .6157 * 222)      # Bildrichtung der langen und kurzen Beckenseite
def becken(P, x, y, z, a=1., zahl=2800):
    """Feld aus 40 x 70 = 2800 Schwimmbecken, z = Massstab (1 = ein Becken bildfuellend), Mitte = Becken (20, 35)"""
    sp = prop("olympiabecken")["spr"][19]; X0, Y0, zz = P.xy(x, y); s = z * zz; n = 0; I, J = np.meshgrid(np.arange(40), np.arange(70), indexing="ij"); U, V_ = (I - 19.5 * (1 - ss(.12, .5, z)) - 20 * ss(.12, .5, z)) * 4.1, (J - 34.5 * (1 - ss(.12, .5, z)) - 35 * ss(.12, .5, z)) * 2.55; PX, PY = X0 + s * (U * AX[0] + V_ * AY[0]), Y0 + s * (U * AX[1] + V_ * AY[1]); m = (PX > -520 * s) & (PX < S3.W + 520 * s) & (PY > -360 * s) & (PY < S3.H + 360 * s); K = np.maximum(np.abs(I - 20) / 20, np.abs(J - 35) / 35 * (1 + .001 * J)) + I * 1e-6; RG = np.empty(K.size, int); RG[np.argsort(K.ravel(), kind="stable")] = np.arange(K.size); m &= RG.reshape(K.shape) < zahl; o = np.argsort(PY[m])
    k = 1 - ss(.03, .22, z); f = (1, 1 - .14 * k, 1 - .36 * k)
    for q in o: blit(P.img, sp, PX[m][q], PY[m][q], s, 0, a, tint=f)
def sonnenfeld(P, t0, y0=620, reihen=26):
    """Sonnen in Reihen bis zum Horizont (y0)"""
    e = P.t - t0; s = S3.planet_img("sun", 60, 0, 5); H = _c.setdefault("sh", {})
    for j in range(reihen, 0, -1):
        d = .9 + (j - (e * 1.5) % 1) * .62; y = y0 + 560 / d; r = 74 / d; n = int(560 / (170 / d)) + 1; k = cl((e * 34 - (reihen - j)) / 5)
        if k <= 0 or d < .9: continue
        for i in range(-n, n + 1):
            X, Y, z = P.xy(540 + (i + .5 * ((j + int(e * 1.5)) % 2)) * 170 / d, y + 5 * sn(P.t * 3 + i + j)); halo(P.img, X, Y, r * 2.3 * z, (255, 176, 70), .55 * k); blit(P.img, s, X, Y, r * z * back(k, 1.6) / s.R)
def kasten(P, x, y, s, a=1., voll=1.):
    """durchsichtiger Wuerfel: vordere untere Kante bei (x, y), Seite s; innen Dampf"""
    d = s * .34; f = [(x - s / 2, y), (x + s / 2, y), (x + s / 2, y - s), (x - s / 2, y - s)]; h = [(px + d, py - d * .62) for px, py in f]; Q = lambda L: np.int32([[P.xy(*p)[0] * 16, P.xy(*p)[1] * 16] for p in L]); b = P.img.copy()
    [cv2.fillPoly(b, [Q(L)], c, cv2.LINE_AA, 4) for L, c in ((f, (255, 176, 96)), ([f[1], h[1], h[2], f[2]], (220, 128, 60)), ([f[3], f[2], h[2], h[3]], (255, 226, 176)))]; cv2.addWeighted(b, .30 * a, P.img, 1 - .30 * a, 0, P.img)
    for i in range(34):
        r = np.random.default_rng(i + 40).random(5); u = (r[0] + .02 * sn(P.t + i)) ; v = (r[1] + P.t * .03 * (r[3] - .5)) % 1; X, Y, z = P.xy(x - s / 2 + d * r[4] + s * (.10 + .80 * u), y - d * .62 * r[4] - s * (.10 + .80 * v)); r[2] < voll and blit(P.img, puffs()[i % 5], X, Y, s * (.16 + .16 * r[3]) / 340 * z * 1.6, i * 50 + P.t * 10, .34 * a * min(1, v * 8, (1 - v) * 8))
    th = max(4, min(13, s * .016)); [linie(P, L, th * .7, (120, 180, 235), .55 * a) for L in ([h[0], h[1]], [f[0], h[0]], [h[0], h[3]])]; [linie(P, L, th, (214, 238, 255), a) for L in (f + [f[0]], [f[1], h[1], h[2], f[2]], [f[3], h[3], h[2]])]
def bez(a, b, c, u): return tuple((1 - u) ** 2 * p + 2 * u * (1 - u) * q + u * u * r for p, q, r in zip(a, b, c))
_ln = {}
def weg(a, b, c, u):
    """Punkt auf dem Bogen nach echter Strecke (u = 0..1)"""
    if (a, b, c) not in _ln: p = np.array([bez(a, b, c, q) for q in np.linspace(0, 1, 200)]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; _ln[(a, b, c)] = d / d[-1]
    return bez(a, b, c, float(np.interp(cl(u), _ln[(a, b, c)], np.linspace(0, 1, 200))))
def h2o(P, x, y, s, mood="froh", rot=0.):
    w = math.radians(rot); [P.p(f"atom_h_{mood}", x + 175 * s * cs(w + b), y + 175 * s * sn(w + b), .42 * s, None, sh=.2) for b in (.65, 2.49)]; P.p(f"atom_o_{mood}", x, y, .72 * s, None, sh=.2)
def photon(P, x, y, r, mood="happy"): P.halo(x, y, r * 4.2, (255, 214, 110), .8); P.halo(x, y, r * 2.1, (255, 240, 190), .7); sp = prop("kugel")["spr"][0]; X, Y, z = P.xy(x, y); blit(P.img, sp, X, Y, r * z / (sp.w / 2.1), 0, 1, tint=(.36, .85, 1.)); P.eyes(x, y, r * 1.18, mood, P.t, (.6, 0))
def dunkel(P, k): k > .005 and cv2.convertScaleAbs(P.img, P.img, 1 - k)
def wasser(P, a=1.):
    """im Wasserglas: Farbverlauf, Lichtbuendel, Blasen"""
    if a < .02: return
    v = np.linspace(0, 1, S3.H)[:, None, None]; f = np.array([232, 150, 48]) * (1 - v) + np.array([120, 46, 8]) * v; P.img[:] = (P.img * (1 - a) + f * a).astype(np.uint8); B = np.zeros((S3.H // 4, S3.W // 4, 3), np.uint8)
    for i in range(6): b = -60 + i * 210 + 40 * sn(P.t * .5 + i); q = (24 + 10 * sn(P.t * .9 + i * 2)) * a; cv2.fillPoly(B, [np.int32([(b / 4, 0), ((b + 90) / 4, 0), ((b - 230) / 4, 520), ((b - 560) / 4, 520)])], (q * 1.5, q * 1.3, q * .8), cv2.LINE_AA)
    cv2.add(P.img, cv2.resize(cv2.GaussianBlur(B, (0, 0), 9), (S3.W, S3.H)), P.img)
def blasen(P, n=26, a=1., x0=40, x1=1040, y0=1500, y1=150, seed=4, r0=6, r1=20):
    g = np.random.default_rng(seed)
    for i in range(n):
        x, v, r, ph = x0 + (x1 - x0) * g.random(), g.uniform(120, 260), g.uniform(r0, r1), g.random(); u = (P.t * v / (y0 - y1) + ph) % 1; X, Y, z = P.xy(x + 14 * sn(P.t * 2 + i), y0 + (y1 - y0) * u); q = min(1, u * 6, (1 - u) * 6) * a
        if q > .05: cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(r * z * 8), (255, 232, 190), 3, cv2.LINE_AA, 3); cv2.circle(P.img, (int((X - r * .3) * 8), int((Y - r * .35) * 8)), int(r * .24 * 8), (255, 255, 255), -1, cv2.LINE_AA, 3)
def oxibrille(P, k):
    """Sonnenbrille faellt auf Oxis Visier (nach oxi() aufrufen)"""
    t = P.t; O = st.D["oxi"]
    if st.oxi is None or k < .02: return
    d = st.oxi.get(str(min(st.N - 1, int(t * S3.FPS))))
    if not d: return
    PO = P.fixed; x, y, sc = track(O["pos"], t); y += 9 * sn(t * 2.1) * (sc / .5)
    for h in O.get("hops", []): u = (t - h - .06) / .36; y -= 4 * u * (1 - u) * 120 * sc / .5 if 0 < u < 1 else 0
    X, Y, z = PO.xy(x, y, .35); sc *= z * 900 / st.oxi.get("h", 900); fx, fy = d["foot"]; g = np.array(d["grid"], float).reshape(7, 9, -1)[..., :2]; m = g[2, 4] * .85 + g[3, 4] * .15; e = g[3, 7] - g[3, 1]; b = float(np.hypot(*e)); sp = prop("sonnenbrille")["spr"][0]
    S3.blit(P.img, sp, X + (m[0] - fx) * sc, Y + (m[1] - fy) * sc - 420 * (1 - k), b * 1.52 * sc / sp.w, math.degrees(math.atan2(e[1], e[0])), min(1, k * 3))

def direct(V):
    Z = worte(V); T = V.dur; HK, OR, QU, WO, MI, TR, SC, WU, ZE, EN = (Z[k] for k in ("hook", "ort", "quasar", "wolke", "milch", "tropfen", "schluck", "wuerfel", "zeit", "ende"))

    # ------------------------------------------------ Hook: Wolke schluckt Erden, Glas bleibt leer
    def hook(P, t, oxi):
        h = HK; b2 = h[1] - .12; ke = h("keinen")
        Q = P.teil(0, b2, None, "oben")
        if Q:
            R = 330 + 60 * ss(1.6, 4.4, t) + 10 * sn(t * 9) * ss(1.9, 2.2, t) * (1 - ss(4.4, 4.7, t)); D = []
            for i in range(96):
                e = (t - 1.45 - i * .031) / 1.0
                if 0 < e < 1: q = lerp(820, 130, e ** 1.3); w = i * 2.4 + 1.5 * e; D.append((sn(w), 540 + q * cs(w), 740 + q * .72 * sn(w), (40 + 16 * (i % 3)) * (1 - .55 * e) * min(1, e * 6), i))
            s_ = S3.planet_img("earth", 40, 20, 12)
            for w, x, y, r, i in D:
                if w < 0 and y > 420: X, Y, z = Q.xy(x, y); blit(Q.img, s_, X, Y, r * z / s_.R)
            wolke(Q, 540, 740, R, "happy" if t < 1.7 else "wow" if t < 4.5 else "happy", look=(.5 * sn(t * 1.4), 0))
            for w, x, y, r, i in D:
                if w >= 0: X, Y, z = Q.xy(x, y); blit(Q.img, s_, X, Y, r * z / s_.R)
            P.fixed.word("WASSERWOLKE", 540, 300, 118, -.5, h("140") - .22, "eis", .02, "pop"); al = h("wie") - .10
            P.fixed.count("140 BILLIONEN", 540, 296, 138, h("140") - .02, al - .25, "gold"); P.fixed.word("MAL ALLE OZEANE", 540, 300, 124, al, b2 - .25, "cream", .015, "pop")
        Q = P.teil(b2, None, "unten")
        if Q:
            wolke(Q, 560, 470, 150, "happy", look=(0, .7)); u0 = h("trinken")
            for i in range(16):      # Dampf sinkt ins Glas und verfliegt
                u = (t - b2) * .75 - i * .09
                if 0 < u < 1: X, Y, z = Q.xy(560 + 90 * sn(i * 2.4) * (.6 + u), lerp(500, 1040, u)); blit(Q.img, puffs()[i % 5], X, Y, (.30 + .22 * u) * z, i * 50 + t * 30, .55 * (1 - u) ** .7 * min(1, u * 8))
            glas(Q, 560, 880, .84, 0, (66, 9)); P.fixed.word("KEIN SCHLUCK!", 540, 262, 140, ke - .05, None, "rot", .02, "pop")
            Q.p("lupe", 560 + 150 * cs(t * 2.2), 880 + 130 * sn(t * 2.2), .66, h("davon"), sh=.3) if t < h("Schluck") - .05 else None; P.fixed.stempel("LEER!", 570, 890, h("Schluck") - .05, sz=120, rot=-10)
        oxi()

    # ------------------------------------------------ Schwarzes Loch in der Wolke, Wippe gegen die Sonne
    def ort_(P, t, oxi):
        h = OR; lo = h("Schwarzes"); b2 = h[1] - .10; sw = h("schwerer")
        Q = P.teil(h.a, b2, None, "links")
        if Q:
            k = ss(h("umgibt") - .25, lo + .10, t); R = lerp(330, 470, k); scheibe(Q, 540, 760, R, "hinten", .44, .06 + .34 * k, gr=1.35 - .35 * k)
            if k < .98: wolke(Q, 540, 740, R * (1 - .1 * k), "happy" if k < .1 else "wow", a=1 - ss(.15, .85, k))
            LO.loch(Q, 540, 760, 92 * back((t - lo + .30) / .5, 1.6) if t > lo - .30 else 0, 74); t > lo + .30 and LO.gesicht(Q, 540, 760, 90 * back((t - lo - .30) / .3), "boese", (.7 * sn(t * 1.6), .1)); scheibe(Q, 540, 760, R, "vorn", .44, .06 + .40 * k, gr=1.35 - .50 * k)
            P.fixed.word("SCHWARZES LOCH", 540, 300, 128, lo - .05, b2 - .25, "gold", .015, "pop"); Q.burst(540, 760, lo, 30, "spark", 460, .8, 3)
        Q = P.teil(b2, None, "rechts")
        if Q:
            e = t - sw - .16; wi = -13 + 27 * (0 if e < 0 else spring(e, 2.4, 6.)); cx, cy = 500, 960; a = math.radians(wi); L = 350; ex, ey = cx + L * cs(a), cy + L * sn(a); gx, gy = cx - L * cs(a), cy - L * sn(a); Q.halo(540, 820, 620, (150, 150, 255), .30)
            if e < 0: Q.sonne(gx, gy - 96, 78); Q.eyes(gx, gy - 96, 90, "happy", t, (.8, -.3))
            else: f = min(e, 1.4); Q.sonne(gx - 760 * f, gy - 96 - 1300 * f + 300 * f * f, 78); Q.eyes(gx - 760 * f, gy - 96 - 1300 * f + 300 * f * f, 90, "wow", t); Q.trail([(gx - 760 * (f - .03 * i), gy - 96 - 1300 * (f - .03 * i)) for i in range(8, -1, -1) if f - .03 * i > 0], (110, 200, 255), 40, .8)
            Q.p("wippe_fuss", cx, cy + 108, .60, None); Q.p("wippe_brett", cx, cy, .86, None, rot=wi); r = 66
            y = ey - 84 if e >= 0 else ey - 84 - 1100 * min(1, -e / .42)
            if t > sw - .30: LO.loch(Q, ex, y, r, 80); LO.gesicht(Q, ex, y, r, "boese", (-.8, 0))
            Q.burst(ex, ey, sw + .16, 30, "spark", 420, .9, 4, size=1.5); P.fixed.word("MILLIARDEN MAL", 540, 300, 124, h("Milliarden") - .05, sw - .12, "cream", .015, "pop"); P.fixed.word("SCHWERER!", 540, 300, 158, sw + .10, None, "gold", .02, "pop")
        oxi()

    # ------------------------------------------------ Quasar: frisst, strahlt, Sonnenmeer, Sonnenbrille
    def quasar_(P, t, oxi):
        h = QU; fr, so, ox = h("strahlt"), h("wie") - .12, h[1] - .30
        Q = P.teil(h.a, so, None, "oben")
        if Q:
            k = ss(fr - .05, fr + .45, t); r = lerp(150, 104, k); x, y = 540, 760; auf = (.5 + .5 * sn((t - h.a) * 15)) * (1 - k); k > .02 and quasar(Q, x, y, r, k, -72); scheibe(Q, x, y, 480, "hinten", .40, .46, tempo=1.7, a=1 - .45 * k); k <= .02 and LO.loch(Q, x, y, r, 76); LO.gesicht(Q, x, y, r, "boese" if k < .5 else "wow", (0, 0), auf=auf)
            for i in range(26):      # Gas und Tropfen fliegen ins Maul
                u = ((t - h.a) * 1.15 + i / 26 * 3) % 1; w = i * 2.4 + 2.6 * u; q = 470 * (1 - u) ** .8 + 20; s = (1 - .7 * u) * min(1, u * 6) * (1 - ss(fr + .2, fr + .6, t)); X, Y, z = Q.xy(x + q * cs(w), y + q * .55 * sn(w) + 40 * u); s > .02 and (blit(Q.img, puffs()[i % 5], X, Y, .42 * s * z, w * 60, .9) if i % 3 else blit(Q.img, prop("tropfen")["spr"][0], X, Y, .26 * s * z, math.degrees(w) + 90))
            scheibe(Q, x, y, 480, "vorn", .40, .50, tempo=1.7, gr=.80, a=.85 - .60 * k); P.fixed.word("MAMPF!", 540, 300, 170, h("frisst") - .05, fr - .20, "gruen", .03, "pop"); P.fixed.word("ENERGIE!", 540, 300, 168, h("Energie") - .15, so - .25, "eis", .02, "pop"); Q.burst(x, y, fr + .05, 40, "spark", 620, 1., 5, size=1.6)
        Q = P.teil(so, ox, "unten", "links")
        if Q:
            sonnenfeld(Q, so - .25, 680); quasar(Q, 540, 560, 40, 1., -75); P.fixed.word("TAUSEND BILLIONEN", 540, 266, 112, h("tausend") - .08, None, "gold", .012, "pop"); P.fixed.word("SONNEN", 540, 392, 124, h("Sonnen") - .22, None, "cream", .02, "pop")
        Q = P.teil(ox, None, "rechts")
        if Q:
            br = h("Sonnenbrille"); Q.strahlen(760, 560, 900, (190, 220, 255), 16, .55, 14); quasar(Q, 790, 560, 78, 1.1, -64); P.fixed.word("SO HELL!", 700, 300, 130, ox + .15, None, "weiss", .02, "pop")
        oxi(); br = h("Sonnenbrille"); t > br - .15 and oxibrille(P, eout((t - br + .15) / .30))

    # ------------------------------------------------ Groesse der Wolke: Licht braucht Jahrhunderte
    def wolke_(P, t, oxi):
        h = WO; a, b = h("Wasserdampf") - .1, h.z - .35; Q = P.teil(h.a, None, None)
        if Q:
            R = 440; scheibe(Q, 540, 760, R, "hinten", .46, .30); LO.loch(Q, 540, 760, 52, 74); scheibe(Q, 540, 760, R, "vorn", .46, .30); u = ss(a, b, t); x = lerp(70, 1010, u); y = 800 + 34 * sn(u * 9)
            Q.trail([(lerp(70, 1010, max(0, u - .22 + .022 * i)), 800 + 34 * sn(max(0, u - .22 + .022 * i) * 9)) for i in range(11)], (110, 214, 255), 26); photon(Q, x, y, 40, "happy" if u < .55 else "wow"); hu = h("Hunderte") - .12
            Q.dim(80, 1000, 1080, h("reicht"), None, 1.); P.fixed.word("WASSERDAMPF", 540, 300, 140, h("Wasserdampf") - .15, hu - .2, "eis", .015, "pop"); P.fixed.word("HUNDERTE", 540, 268, 136, hu, None, "gold", .02, "pop"); P.fixed.word("LICHTJAHRE", 540, 396, 118, h("Lichtjahre") - .15, None, "cream", .02, "pop")
        oxi()

    # ------------------------------------------------ Milchstrasse: 1 Tropfen gegen 4000
    def milch(P, t, oxi):
        h = MI; ha, vt = h("hat") - .1, h("4000") - .1; k = ss(ha - .15, ha + .35, t); Q = P.teil(h.a, None, None)
        if Q:
            Q.halo(lerp(540, 240, k), lerp(700, 480, k), 420, (150, 140, 255), .35); Q.galaxie("galaxie", lerp(540, 240, k), lerp(700, 480, k), lerp(410, 205, k), 58, 18, 14); P.fixed.word("MILCHSTRASSE", 540, 300, 134, h("Milchstrasse") - .25, ha - .15, "cream", .015, "pop")
            if t > ha: k1 = back((t - ha - .1) / .4) if t > ha + .1 else 0; Q.halo(560, 480, 200 * k1, (90, 170, 255), .5); X, Y, z = Q.xy(560, 490); k1 and blit(Q.img, prop("wolke")["spr"][0], X, Y, .36 * k1 * z, 3 * sn(t * 3), 1, tint=(1, .74, .46)); t > ha + .35 and Q.eyes(560, 490, 84, "happy", t); bausteine.tag(Q, "1", 560, 612, 58, "blau", ha + .35); bausteine.tag(Q, "Milchstrasse", 230, 610, 42, "dunkel", ha + .25)
            if t > vt - .3:
                n = ss(vt - .1, h("Wasserdampf") - .15, t); im = tropfenfeld(); H_ = im.shape[0]; v = int(H_ * (1 - n)); X0, Y0, z = Q.xy(60, 670); bild = im.copy() if n < .995 else im
                if n < .995: bild[:v] = 0
                blit(Q.img, Spr(bild, True), X0 + 480 * z, Y0 + 245 * z, .5 * z)
                if n < .99:
                    for i in range(46): u = (t * 2.6 + i / 46 * 7) % 1; X, Y, z = Q.xy(80 + (i * 389) % 920, lerp(672, 676 + 490 * (1 - n), u)); blit(Q.img, prop("wolke")["spr"][0], X, Y, .062 * z, 0, min(1, u * 5), tint=(1, .74, .46))
                n > .9 and bausteine.tag(Q, "Unsere Wasserwolke", 540, 1120, 50, "lila", h("weniger") + .1)
                P.fixed.count(f"WOLKE: {int(4000 * n)} MAL MEHR" if n > .02 else "", 540, 300, 134, vt - .05, None, "eis")
        oxi()

    # ------------------------------------------------ Ozeane -> Tropfen -> 2800 Schwimmbecken
    def tropfen(P, t, oxi):
        h = TR; oz, ei, tr = h("Ozeane") - .1, h("einen") - .1, h("Tropfen"); b2, zz, ox = h[1] - .12, h("2800"), h[2] - .30
        Q = P.teil(h.a, b2, None, "links")
        if Q:
            k = ss(oz, ei, t); m = ss(ei, tr - .05, t); ex, bx, by = 300, 770, 720; erde(Q, ex, 760, 225, k, lon=10 + 14 * t); Q.eyes(ex, 760, 250, "happy" if t < oz else "wow" if m < .9 else "sad", t, (.7, 0)); r = 190 * k ** .5 * (1 - .93 * m)
            for i in range(54):
                e = (t - oz - i * .018) / .55
                if 0 < e < 1: w = i * 2.4; p = bez((ex + 200 * cs(w), 760 + 200 * sn(w)), (540, 380 + 500 * (i % 2)), (bx, by), e * e * (3 - 2 * e)); X, Y, z = Q.xy(*p); blit(Q.img, prop("tropfen")["spr"][0], X, Y, .16 * z, 0, 1)
            if r > 3 and m < .97: w = .06 * sn(t * 11); sp = prop("wasserkugel")["spr"][0]; Q.halo(bx, by, r * 2, (90, 190, 255), .5); X, Y, z = Q.xy(bx, by); blit(Q.img, sp, X, Y, r * 2.35 / sp.w * (1 - w) * z, 0, 1, sx=1 + 2 * w)
            if t > tr - .12: Q.halo(bx, by, 200, (110, 200, 255), .6); Q.p("lupe", bx + 42, by + 42, 1.02, tr - .02, sh=.3); Q.halo(bx, by, 150, (120, 210, 255), .8); Q.p("tropfen", bx, by, .20 + .16 * ss(tr, tr + .3, t), None, sh=0); Q.burst(bx, by, tr, 24, "spark", 300, .7, 3)
            P.fixed.word("ALLE OZEANE", 540, 300, 140, oz, ei + .05, "eis", .015, "pop"); P.fixed.word("1 TROPFEN", 540, 300, 160, h("einzigen"), b2 - .25, "gold", .02, "pop")
        Q = P.teil(b2, ox, "unten", "rechts")
        if Q:
            f = ss(b2 + .15, zz - .50, t); g = ss(zz - .42, zz + .95, t); n = max(1, int(round(2800 ** g))); z = .90 * (2800 ** g) ** -.477 * (1 + .32 * ss(zz + 1.05, ox + .2, t)); Q.halo(540, 780, 640, (90, 190, 255), .4); w = 1 - ss(zz - .50, zz - .20, t)
            if g <= 0: Q.p("olympiabecken", 540, 860, .90, None, frame=int(19 * f))
            else: becken(Q, 540, lerp(860, 810, g), z, 1., n)
            if w > 0:
                for i in range(22):
                    u = (t * 1.5 + i / 22 * 5) % 1; X, Y, z_ = Q.xy(540 + 150 * sn(i * 2.4), lerp(480, 850, u ** 1.4)); blit(Q.img, prop("tropfen")["spr"][0], X, Y, .11 * z_, 0, w * min(1, u * 6))
                wolke(Q, 540, 430 - 500 * (1 - w), 175, "happy", look=(0, .7))
            P.fixed.count(f"{n}", 540, 330, 200, zz - .30, None, "gold"); P.fixed.word("SCHWIMMBECKEN", 540, 460, 96, h("Olympia") + .25, None, "cream", .012, "pop")
        Q = P.teil(ox, None, "links")
        if Q:
            bh = h("Badehose"); Q.halo(740, 800, 560, (90, 200, 255), .45); Q.p("olympiabecken", 700, 1010, .82, None, frame=19); Q.p("badeente", 850, 960 + 8 * sn(t * 4), .32, ox + .25, inn="drop"); Q.p("badehose", 800, 610, .92, bh - .12, inn="drop", rot=5 * sn(t * 4)); Q.burst(800, 620, bh + .15, 26, "confetti", 420, 1., 6)
        oxi()

    # ------------------------------------------------ Warum: kalt und unvorstellbar duenn
    def schluck(P, t, oxi):
        h = SC; b1, b2, mi = h("Der") - .12, h[1] - .12, h("minus")
        Q = P.teil(h.a, b1, None, "links")
        if Q:
            wa = h("warum"); Q.strahlen(560, 780, 620, (150, 180, 255), 12, .30, 8); glas(Q, 560, 850, .96, 0, (66, 9), rot=4 * sn(t * 5)); P.fixed.word("WARUM?", 540, 290, 190, wa - .1, None, "gold", .025, "pop"); [Q.word("?", x, y, em, wa + .1 + .12 * i, None, "eis", 0, "pop") for i, (x, y, em) in enumerate(((250, 560, 170), (880, 600, 210), (900, 940, 130)))]
        Q = P.teil(b1, b2, "rechts", "links")
        if Q:
            k = ss(b1 + .25, h("53") - .02, t); g = lerp(20, -53, k); wolke(Q, 440, 760, 280, "happy" if k < .3 else "sad", tint=(1, 1 - .02 * k, 1 - .25 * k), zitter=7 * ss(.4, 1, k)); Q.p("thermometer", 880, 740, 1.04, None, frame=int(30 + 29 * k)); k > .5 and Q.burst(440, 700, h("Grad"), 26, "ice", 420, 1.1, 5); P.extrem("kaelte", .82 * k * (1 - ss(b2 - .30, b2, t))); P.fixed.count(f"{'–' if g < -.5 else ''}{abs(int(round(g)))} °C", 540, 300, 190, b1 + .15, b2 - .25, "eis")
        Q = P.teil(b2, None, "rechts")
        if Q:
            lu, du = h("Luft"), h("dünner"); bx = (285, 795); y0 = 800; Q.halo(285, y0, 380, (90, 180, 255), .35)
            Q.p("luftkasten", 285, y0, .80, None, frame=0); n = int(130 * ss(b2, b2 + 1.0, t)); g = np.random.default_rng(8)
            for i in range(130):
                q = g.random(4); tri = lambda v: abs(((v % 2) + 2) % 2 - 1); x = 125 + 320 * tri(q[0] * 2 + t * .35 * (.5 + q[2])); y = 670 + 270 * tri(q[1] * 2 + t * .3 * (.5 + q[3])); i < n and Q.p("stickstoff", x, y, .135, None, rot=q[2] * 360 + t * 90, sh=.15)
            Q.p("luftkasten", 795, y0, .80, None, frame=0); h2o(Q, 795 + 70 * sn(t * .9), y0 + 40 * cs(t * 1.3), .46, "froh" if t < du - .1 else "shock", 16 * sn(t * 1.4)); bausteine.tag(Q, "Luft", 270, 1090, 62, "blau", b2 + .1); bausteine.tag(Q, "Wolke", 800, 1090, 62, "lila", b2 + .25)
            t > du and Q.blase("Hallo? Ist da wer?", 770, 545, 48, t0=du + .15); P.fixed.word("300 BILLIONEN MAL", 540, 280, 114, h("300") - .05, None, "gold", .012, "pop"); P.fixed.word("DÜNNER", 540, 408, 128, du - .05, None, "cream", .02, "pop")
        oxi()

    # ------------------------------------------------ Der Wuerfel neben dem Everest
    def wuerfel(P, t, oxi):
        h = WU; b1, wu, le, vi, ev, ox = h("müsstest") - .12, h("Würfel"), h("leer"), h("viel"), h("Mount"), h[1] - .30
        Q = P.teil(h.a, b1, None, "links")
        if Q: ei = h("einzigen"); glas(Q, 560, 850, .96, 3 * eout((t - h.a) / .4), (66, 9)); Q.p("pfeil_rot", 800, 1000, .5, ei) if False else None; Q.pfeil(860, 1090, 720, 1090, 16, (110, 220, 255), 1., ei); P.fixed.word("1 SCHLUCK", 540, 290, 168, ei - .1, None, "eis", .02, "pop")
        Q = P.teil(b1, ox, "rechts", "links")
        if Q:
            v = np.linspace(0, 1, S3.H)[:, None, None]; Q.halo(540, 1120, 760, (255, 150, 110), .40); s = 150 + 170 * back((t - wu + .1) / .45, 1.5) * (t > wu - .1) + 250 * ss(vi - .15, vi + .75, t) if t > wu - .1 else 0; w = ss(vi - .15, vi + .75, t); x = lerp(660, 585, w); y = 1150
            if s > 0: kasten(Q, x, y, s, 1., 1 - .35 * ss(le, ev, t))
            [Q.p("wolke", 80 + i * 180 + 12 * sn(t + i), 1150 + 14 * (i % 2), .46, None, sh=0, a=.9, phase=i * .3) for i in range(6) if i % 2]
            Q.p("everest", lerp(420, 330, w), 1172 + 330 * (1 - back((t - b1 - .05) / .75, 1.6)), lerp(.47, .22, w), None, anchor="foot", sh=.2); P.wind(560, 1000, 7, 1500, .38 * (1 - w)); [Q.p("wolke", 60 + i * 190 + 10 * sn(t * .8 + i), 1176 + 10 * (i % 2), .50, None, sh=0, phase=i * .4) for i in range(6)]
            if t > le - .25:      # Trinkhalm vom Wuerfel zu Oxi, Dampf fliesst
                e = eout((t - le + .25) / .35); a, m, b = (lerp(600, 520, w), 890), (400, 500), (196, 872); pt = [bez(a, m, b, u * e) for u in np.linspace(0, 1, 26)]; linie(Q, pt, 40, (255, 248, 236)); [linie(Q, pt[j:j + 2], 40, (255, 96, 48)) for j in range(0, 25, 4)]
                for i in range(7): u = (t * 1.3 + i / 7) % 1; X, Y, z = Q.xy(*bez(a, m, b, u)); u < e and blit(Q.img, puffs()[i % 5], X, Y, .17 * z, 0, .85)
            bausteine.tag(Q, "Mount Everest: 8849 m", 690, 1085, 46, "weiss", ev - .15); P.fixed.word("VIEL HÖHER!", 540, 300, 156, vi - .05, None, "gold", .02, "pop");
        Q = P.teil(ox, None, "rechts")
        if Q: du = h("Durst"); Q.halo(780, 800, 480, (255, 160, 90), .4); glas(Q, 800, 860, .84, 0, (66, 9), rot=10 * sn(t * 6) * (1 - ss(du, du + .4, t))); P.fixed.word("DURST!", 700, 330, 180, du - .08, None, "gold", .025, "pop"); Q.p("tropfen", 800, 560 + 6 * sn(t * 4), .34, du + .05, inn="drop") if False else None
        oxi()

    # ------------------------------------------------ Licht unterwegs, Blick zurueck, abgelaufen
    def zeit(P, t, oxi):
        h = ZE; li, un, b2, b3, ox = h("Licht"), h("unterwegs"), h[1] - .12, h("als") - .12, h[2] - .30
        Q = P.teil(h.a, b2, None, "links")
        if Q:
            A, M, B = (190, 580), (900, 480), (850, 960); da = h("Jahre") - .05; u = cl((t - li + .25) / (da - li + .25)); tu = li - .25 + .617 * (da - li + .25); pf = [weg(A, M, B, q) for q in np.linspace(0, 1, 34)]; [cv2.circle(Q.img, tuple(int(v * 8) for v in Q.xy(*p)[:2]), 5 * 8, (200, 150, 130), -1, cv2.LINE_AA, 3) for p in pf]
            wolke(Q, 190, 580, 145, "happy", look=(.8, .4)); us = .617; ks = back((t - tu) / .35) if u > us else 0      # Sonne und Erde entstehen nach 7,4 von 12 Milliarden Jahren
            if ks > 0: sx, sy = 560, 860; Q.sonne(sx, sy, 78 * ks); erde(Q, 850, 960, 96 * min(1, ks), lon=30 * t); Q.burst(sx, sy, tu, 30, "spark", 340, .9, 5, size=1.4)
            ks > 0 and bausteine.tag(Q, "nach 7,4 Mrd. Jahren: Sonne + Erde", 590, 1110, 42, "orange", tu + .02, da + .55)
            p = weg(A, M, B, u); Q.trail([weg(A, M, B, max(0, u - .02 * i)) for i in range(10, -1, -1)], (110, 214, 255), 30); u < .995 and photon(Q, *p, 38, "happy"); u >= .995 and Q.burst(850, 880, da, 26, "spark", 320, .8, 7)
            n = 12 * u; P.fixed.count(f"{int(round(n))} MILLIARDEN", 540, 262, 128, li - .2, None, "gold"); P.fixed.word("JAHRE UNTERWEGS", 540, 374, 90, h("Jahre") - .1, None, "cream", .012, "pop")
        Q = P.teil(b2, b3, "rechts", "oben")
        if Q:
            wa = h("Wasser"); Q.p("radioteleskop", 270, 850, .92, None); Q.trail([(lerp(1000, 300, i / 10), lerp(340, 790, i / 10)) for i in range(11)], (110, 214, 255), 26, .7 + .3 * sn(t * 9))
            [photon(Q, *(lambda q: (lerp(1000, 310, q), lerp(340, 780, q)))((t * .9 + i / 3) % 1), 20) for i in range(3)]; Q.bildschirm(b2 + .2, 760, 780, 480, 420, lambda P: (scheibe(P, 760, 790, 210, "hinten", .5, .25), LO.loch(P, 760, 790, 26, 74), scheibe(P, 760, 790, 210, "vorn", .5, .25))); bausteine.tag(Q, "vor 12 Milliarden Jahren", 740, 1060, 44, "blau", wa - .1); P.fixed.word("BLICK ZURÜCK", 540, 290, 140, h("sehen") - .15, None, "cream", .015, "pop")
        Q = P.teil(b3, ox, "unten", "links")
        if Q:
            x0, x1, y = 130, 960, 860; X = lambda g: lerp(x0, x1, g / 13.8); k = eout((t - b3) / .5); g = lerp(13.8, 1.6, ss(b3 + .25, h("1,6") + .1, t)); linie(Q, [(x0, y), (lerp(x0, x1, k), y)], 26, (70, 64, 130)); linie(Q, [(x0, y), (X(min(g, 13.8 * k)), y)], 26, (110, 190, 255)); Q.halo(x0, y, 150, (255, 180, 90), .8); Q.p("bolt", x0, y - 2, .22, b3 + .1) if False else None
            Q.burst(x0, y, b3 + .1, 30, "spark", 200, .9, 3); bausteine.tag(Q, "Urknall", x0 + 60, y + 92, 46, "orange", b3 - .15); bausteine.tag(Q, "Heute", x1 - 50, y + 92, 46, "gruen", b3 - .05); erde(Q, x1 - 6, y - 96, 58, lon=30 * t); Q.sonne(X(9.2), y - 86, 44); a = ss(b3 + .3, b3 + .6, t); Q.label("Sonne entsteht", X(9.2), y - 176, 40, (255, 226, 170), h("erst"))
            wolke(Q, X(g) + 60 * ss(3, 1.6, g), y - 205, 112, "wow" if g > 2 else "happy"); Q.pfeil(X(g), y - 110, X(g), y - 26, 14, (90, 214, 255)); P.fixed.count(f"{g:.1f}".replace(".", ","), 540, 300, 190, b3 + .1, None, "gold"); P.fixed.word("MILLIARDEN JAHRE ALT", 540, 430, 88, b3 + .2, None, "cream", .01, "pop")
        Q = P.teil(ox, None, "rechts")
        if Q:
            ab = h("abgelaufen"); Q.halo(780, 780, 560, (150, 210, 120), .40); Q.p("wasserkarton", 790, 700, .98, None, rot=3 * sn(t * 3))
            for i in range(9): u = (t * .45 + i / 9) % 1; X, Y, z = Q.xy(700 + 70 * (i % 3) + 26 * sn(t * 3 + i), 420 - 170 * u); blit(Q.img, puffs()[i % 5], X, Y, (.12 + .22 * u) * z, i * 40, .5 * min(1, u * 5) * (1 - u), tint=(.35, 1., .55))
            bausteine.tag(Q, "haltbar bis:", 790, 1030, 46, "weiss", ox + .3); bausteine.tag(Q, "vor 12 Mrd. Jahren", 740, 1112, 54, "dunkel", ox + .55); P.fixed.stempel("ABGELAUFEN!", 745, 640, ab - .05, sz=76, rot=-14)
        oxi()

    # ------------------------------------------------ Pointe: das Wasser in deinem Glas ist aelter als die Sonne
    def ende(P, t, oxi):
        h = EN; gl, b2, wa, al, so = h("Glas"), h[1] - .16, h("Wasser"), h("älter"), h("Sonne")
        Q = P.teil(h.a, b2, None, "zoom")
        if Q:
            Q.halo(560, 800, 620, (90, 180, 255), .45); Q.strahlen(560, 800, 640, (120, 190, 255), 12, .30, 6); glas(Q, 560, 840, 1.04, 37, None, rot=1.5 * sn(t * 7))
            if t > gl - .35: k = eout((t - gl + .35) / .4); X, Y, z = Q.xy(580, 930); sp = prop("tropfen_alt")["spr"][int(t * 30) % prop("tropfen_alt")["n"]]; blit(Q.img, sp, X, Y - 40 * k, .50 * z, 0, .62 * k, tint=(1., .80, .62))
            blasen(Q, 9, .9, 430, 690, 1090, 640, 7, 4, 10); P.fixed.word("NICHT", 540, 250, 150, h("jetzt") - .05, None, "rot", .02, "pop"); P.fixed.word("HINSCHAUEN!", 540, 376, 120, h("nicht") - .02, None, "cream", .012, "pop")
        if t > b2 - .30:
            wasser(P, ss(b2 - .28, b2 + .02, t)); blasen(P, 24, ss(b2 - .1, b2 + .2, t), r0=5, r1=17)
        Q = P.teil(b2, None, "unten")
        if Q:
            sx, sy = 770, 800; ks = back((t - h("wohl") + .30) / .4) if t > h("wohl") - .30 else 0
            Q.burst(sx, sy, so + .05, 30, "star", 420, 1., 5, size=.8)
            if ks > 0: r = 128 * ks; Q.halo(sx, sy, 380, (255, 190, 80), .5 * ks); Q.sonne(sx, sy, r); Q.eyes(sx, sy - 14, r * 1.12, "wow" if t < so else "happy", t, (-.8, .1)); r > 60 and Q.p("nuggi", sx, sy + r * .46, .30 * ks, None, sh=.25, rot=5 * sn(t * 9))
            Q.halo(370, 790, 420, (170, 220, 255), .45); Q.p("tropfen_alt", 370, 790, 1.04, wa - .45, sh=.3); Q.burst(370, 760, wa - .25, 26, "spark", 420, .8, 4, col=((255, 220, 150), (255, 245, 225)))
            P.fixed.word("TEILS ÄLTER", 540, 262, 146, al - .08, None, "gold", .025, "pop"); P.fixed.word("ALS DIE SONNE!", 540, 396, 118, h("als") - .02, None, "cream", .012, "pop");
        oxi()

    return dict(
        mood="mysterious", counter=None, theme=dict(hook="deep", ort="space", quasar="rose", wolke="dusk", milch="space", tropfen="teal", schluck="deep", wuerfel="dusk", zeit="space", ende="cold"), trans=dict(ort="left", quasar="right", wolke="left", milch="up", tropfen="left", schluck="right", wuerfel="left", zeit="right", ende="left"),
        scenes=dict(hook=hook, ort=ort_, quasar=quasar_, wolke=wolke_, milch=milch, tropfen=tropfen, schluck=schluck, wuerfel=wuerfel, zeit=zeit, ende=ende),
        cam=[(0, (0, 0, 1.06)), (.9, (0, 0, 1.0)), (HK[1], (0, 0, 1.0)), (HK.z, (0, 0, 1.04)), (OR.a + .2, (0, 0, 1.0)), (QU.a, (0, 0, 1.0)), (QU("strahlt"), (0, 0, 1.05)), (QU("wie"), (0, 0, 1.0)), (EN[1], (0, 0, 1.0)), (T, (0, 0, 1.045))],
        shake=[(OR("schwerer") + .16, 26), (QU("strahlt") + .05, 14), (ZE("abgelaufen"), 14), (HK("Schluck"), 10)], blur=[], warp=[(.05, .5), (ZE("Licht"), 2.2)], flash=[(QU("strahlt") + .05, .45)],
        oxi=oxi_plan(V, [(0, "links", "wow" if False else "up", "wow", dict(zu=(540, 740))), (HK("140"), None, "shock", "wow", dict(zu=(540, 700))), (HK("wie"), None, "hug", "joy", dict(zu=(540, 700), huepf=True)),
                         (HK[1] - .1, (170, 1165, .50), "think", "think", dict(zu=(560, 700))), (HK("keinen"), None, "shock", "sad", dict(zu=(560, 800))),
                         (OR.a, "rechts", "think", "think", dict(zu=(540, 740))), (OR("Schwarzes"), None, "shock", "wow", dict(zu=(540, 740), huepf=True)), (OR[1], (500, 948, .36), "sideL", "happy", dict(zu=(200, 800))), (OR("schwerer") + .1, None, "shock", "wow", dict(zu=(860, 800), huepf=True)),
                         (QU.a, "links", "side", "wow", dict(zu=(540, 740))), (QU("strahlt"), None, "shock", "wow", dict(zu=(540, 700))), (QU("wie"), "klein_links", "point", "wow", dict(zu=(560, 700))),
                         (WO.a, "klein_links", "wave", "joy", dict(zu=(400, 800))), (WO("Hunderte"), None, "up", "wow", dict(zu=(760, 800))),
                         (MI.a, (930, 640, .42), "pointL", "love", dict(zu=(540, 600))), (MI("4000"), None, "down", "wow", dict(zu=(540, 950))),
                         (TR.a, (540, 1165, .40), "side", "happy", dict(zu=(300, 760))), (TR("einen"), None, "point", "wow", dict(zu=(770, 720))), (TR[1], "klein_links", "point", "happy", dict(zu=(540, 760))), (TR("2800"), None, "shock", "wow", dict(zu=(560, 780), huepf=True)),
                         (SC.a, "links", "shrug", "think", dict(zu=(560, 780))), (SC("Der"), None, "hug", "sad", dict(zu=(600, 700))), (SC[1], (540, 1150, .36), "side", "happy", dict(zu=(280, 800))), (SC("dünner"), None, "shock", "wow", dict(zu=(800, 800))),
                         (WU.a, "links", "hold", "love", dict(zu=(560, 800))), (WU("müsstest"), (110, 1165, .46), "sideL", "happy", dict(zu=(300, 760))), (WU("viel"), None, "up", "wow", dict(zu=(700, 300))),
                         (WU[1] - .1, "gross_links", "talk", "sad", dict(huepf=True)), (ZE[2] - .1, "gross_links", "talk", "wow", dict(huepf=True, zu=(800, 640))), (ZE("abgelaufen"), None, None, "sad"), (ZE.a, "klein_links", "point", "happy", dict(zu=(400, 560))), (ZE("unterwegs"), None, "wave", "joy", dict(zu=(800, 900))), (ZE[1], (90, 1165, .36), "point", "think", dict(zu=(700, 760))), (ZE("als"), (530, 1165, .34), "sideL", "wow", dict(zu=(220, 700))),
                         (EN.a, "links", "hold", "think", dict(zu=(560, 780))), (EN("jetzt"), None, "shock", "wow", dict(zu=(560, 800))), (EN[1], (970, 1165, .34), "pointL", "wow", dict(zu=(400, 740))), (EN("älter"), None, "shock", "wow", dict(zu=(600, 760), huepf=True)), (EN("Sonne") + .5, None, "thumbs", "joy", dict(zu=(560, 760)))],
                     hops=[], spins=[], start="da", props=[["schwimmring", TR[2] - .1, TR.z + .1], ["schal", SC("minus"), SC[1] - .15]]),
        sfx=ton("wasserspeicher-3d", dazu=[(.02, "whoosh", .25)]))
