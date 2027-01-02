"""planeten-k2 «Mars» + «Venus: unten» (2.1.2027): Anflug, blauer Sonnenuntergang, Strandtag auf dem Mars mit Stoppuhr, Gummiseil, Rangliste; die nette Maske faellt,
Luftwuerfel im echten Verhaeltnis, Steigflug auf 35 km (eine einzige Fahrt im echten Massstab), Temperatur gegen Druck auf der Wippe, Druckuhr;
Venus: Sturz auf den Boden, 92 Luftsteine auf einer Dose, Tauchfahrt auf 900 m, Backofen gibt auf, Bleisoldaten schmelzen, Maschinen mit weisser Fahne, Venera 13, Hitze-Saeulen aller Planeten, Rangliste.
Zum Wiederverwenden: verlauf() Himmel, land() Boden quer ohne Naht, druckuhr() Uhr mit Zeiger (-1 nichts, 0 Erde, 1 zu viel), wuerfel() Luftteilchen im Glaswuerfel, gummiseil(), hoch() Steigflug im Massstab, tauch() Tauchfahrt, fahne()."""
import math, cv2, numpy as np, bausteine, ablaeufe, planeten_teile as PT
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, blit
from venus_landung import rauch, flamme
sn, cs, pi = math.sin, math.cos, math.pi
_c = {}

# ------------------------------------------------ Werkzeuge
def schieb(P): A, B = P.xy(540, 760), getattr(P, "fixed", P).xy(540, 760); return A[0] - B[0], A[1] - B[1]
def lege(P, B, k=1.):
    """volles Bild an seinen Platz legen, faehrt mit dem Abschnitt mit"""
    dx, dy = schieb(P); dx, dy = int(dx) * (abs(dx) > 26), int(dy) * (abs(dy) > 26); W, H = S3.W, S3.H
    if k < .01 or abs(dx) >= W or abs(dy) >= H: return
    a, b, c, d = max(0, dx), min(W, W + dx), max(0, dy), min(H, H + dy); s = B[c - dy:d - dy, a - dx:b - dx]; P.img[c:d, a:b] = s if k > .99 else cv2.addWeighted(s, k, P.img[c:d, a:b], 1 - k, 0)
_korn = np.random.default_rng(1).integers(0, 3, (S3.H, S3.W, 1), np.uint8).repeat(3, 2)
def verlauf(P, stufen, k=1., hell=None):
    """senkrechter Farbverlauf: stufen = [(y 0..1, (r, g, b)), ...]; hell = (x, y, radius, (r, g, b), staerke) zusaetzlicher Schein (Bildpunkte)"""
    key = repr((stufen, hell))
    if key not in _c:
        if len(_c) > 60: [_c.pop(q) for q in [q for q in _c if isinstance(q, str)][:30]]
        v = np.linspace(0, 1, S3.H // 4); B = np.stack([np.interp(v, [s[0] for s in stufen], [s[1][j] for s in stufen]) for j in (2, 1, 0)], 1)[:, None].repeat(S3.W // 4, 1).astype(np.float32)
        if hell: yy, xx = np.mgrid[0:S3.H // 4, 0:S3.W // 4].astype(np.float32) * 4; d = np.hypot(xx - hell[0], (yy - hell[1]) * 1.15) / hell[2]; m = (np.exp(-d ** 1.3) * hell[4])[..., None]; B = B * (1 - m) + np.array(hell[3][::-1], np.float32) * m
        _c[key] = cv2.add(cv2.resize(np.clip(B, 0, 255).astype(np.uint8), (S3.W, S3.H), interpolation=cv2.INTER_CUBIC), _korn)
    lege(P, _c[key], k)
def land(P, name, hor, sc=1.5, x=540, tint=(1, 1, 1), flip=False):
    """Boden ueber die ganze Breite; hor = Hoehe des Horizonts in der Mitte"""
    sp = prop(name)["spr"][0]
    if ("hz", name) not in _c: _c["hz", name] = int(np.argmax(sp.m[0][:, sp.w // 2, 3] > 200))
    X, Y, z = P.xy(x, hor + (sp.h / 2 - _c["hz", name]) * sc); blit(P.img, sp, X, Y, sc * z, 0, 1., sx=-1 if flip else 1, tint=tint)
def tp(P, name, x, y, s, tint=(1, 1, 1), rot=0., frame=None, foot=False, a=1., sh=.35, flip=False, fps=30):
    q = prop(name); sp = q["spr"][int(P.t * fps) % q["n"] if frame is None else int(frame) % q["n"]]; X, Y, z = P.xy(x, y); ay = sp.h * .985 if foot else None
    if sh: S_ = sp.shadow(); blit(P.img, S_, X + 16 * s * z, Y + 26 * s * z, s * z * 4, rot, sh * a, None, None if ay is None else (ay + 60) / 4)
    blit(P.img, sp, X, Y, s * z, rot, a, None, ay, -1 if flip else 1, tint=tint)
def fall(t, t0, h=900, d=.32):
    """Hoehe ueber dem Boden beim Herabfallen mit kleinem Huepfer; None = noch nicht da"""
    e = t - t0
    return None if e < 0 else h * (1 - eout(e / d, 2)) if e < d else 26 * math.exp(-(e - d) * 7) * abs(sn((e - d) * 13))
def druckuhr(P, x, y, s, v, t0=None, t1=None, rot=0.):
    """grosse Druckuhr; v = -1 (kein Druck) .. 0 (wie zu Hause, gruen) .. 1 (viel zu viel)"""
    k = 1. if t0 is None else bausteine._inout(P.t, t0, t1)
    if k < .02: return
    w = math.radians(rot); los = v is None; v = v or 0; S_ = prop("druckuhr")["spr"][0]; X, Y, z = P.xy(x, y); q = s * z * k; blit(P.img, S_.shadow(), X + 16 * q, Y + 34 * q, q * 4, rot, .42); blit(P.img, S_, X, Y, q, rot); d = 44.8 * q; los or blit(P.img, prop("druckuhr_zeiger")["spr"][0], X - sn(w) * d, Y + cs(w) * d, q * .896, rot + 120 * v)
def wuerfel(P, x, y, s, n, farbe, r=9, tempo=1., seed=2):
    """Glaswuerfel mit n huepfenden Luftteilchen (im Raum, hinten kleiner)"""
    sp = prop("luftkasten")["spr"][0]; f = max(sp.w, sp.h) / 270 * s; D = (-41 * f, 100 * f); ex, ey, ez = (147 * f, -14 * f), (0, -156 * f), (-65 * f, -31 * f); R_ = np.random.default_rng(seed); tri = lambda v: 1 - abs(v % 2 - 1); L = []
    for i in range(n): u, v, w = (.06 + .88 * tri(R_.uniform(0, 2) + P.t * tempo * R_.uniform(.25, .6) * (1 if R_.random() > .5 else -1)) for _ in range(3)); L.append((w, x + D[0] + u * ex[0] + v * ey[0] + w * ez[0], y + D[1] + u * ex[1] + v * ey[1] + w * ez[1]))
    X, Y, z = P.xy(x, y); blit(P.img, sp, X, Y, s * z)
    for w, a, b in sorted(L, reverse=True):
        X, Y, z = P.xy(a, b); q = r * z * (1.1 - .35 * w); c = [v * (1 - .35 * w) for v in farbe[::-1]]; cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(q * 8), c, -1, cv2.LINE_AA, 3); cv2.circle(P.img, (int((X - q * .3) * 8), int((Y - q * .3) * 8)), int(q * .36 * 8), (255, 255, 255), -1, cv2.LINE_AA, 3)
def gummiseil(P, t0, zug, vorn=False):
    """Rettungsring faellt bei t0 an zwei Seilen von oben um Oxis Bauch und zieht ihn ab zug hoch (seine Bahn steht in oxi_plan). Einmal VOR oxi() (hinten) und einmal NACH oxi() mit vorn=True.
    Nie ein einzelnes Seil hinter dem Kopf enden lassen, das wirkt wie ein Erhaengter."""
    t = P.t
    if t < t0: return
    x, y, s = PT._oxi_ort(P); k = eout((t - t0) / .30) if t < zug else 1.; ry = y - 330 * s - 1500 * (1 - k); F_ = P.fixed; X, Y, z = F_.xy(x, ry, .35); a, b, d = 205 * s * z, 62 * s * z, 92 * s * z; oben = Y - 820 * s * z; wb = 7 * math.exp(-max(0, t - t0 - .3) * 5) * sn(t * 50) * (t > t0 + .28)
    def seil(p, q):
        for c, th in (((24, 60, 120), 12), ((60, 150, 255), 7)): cv2.line(P.img, (int(p[0] * 8), int(p[1] * 8)), (int(q[0] * 8), int(q[1] * 8)), c, max(2, int(th * s / .42)), cv2.LINE_AA, 3)
    for i in range(36):      # Ring aus 36 Stuecken, hinten 180..360 Grad, vorn 0..180
        if (i < 18) != vorn: continue
        w0, w1 = math.radians(i * 10), math.radians(i * 10 + 10.6); weiss = (i // 3) % 3 == 1; h = .80 + .20 * sn((w0 + w1) / 2) if vorn else .62; c = (245, 246, 250) if weiss else (40, 112, 255); pts = [(X + wb + a * cs(w), Y + b * sn(w) + o) for w, o in ((w0, -d / 2), (w1, -d / 2), (w1, d / 2), (w0, d / 2))]; cv2.fillConvexPoly(P.img, np.int32(np.array(pts) * 8), tuple(v * h for v in c), cv2.LINE_AA, 3); g = [(p[0], p[1] + d * .16) for p in pts[:2]] + [(p[0], p[1] - d * .58) for p in pts[2:]]; cv2.fillConvexPoly(P.img, np.int32(np.array(g) * 8), tuple(min(255, v * h * 1.12 + 22) for v in c), cv2.LINE_AA, 3)
    if vorn: [seil((X + wb + q * a * .98, Y - d * .1), (X + wb * .4 + q * a * .30, oben)) for q in (-1, 1)]; seil((X + wb * .4 - a * .30, oben), (X + wb * .4 + a * .30, oben)); seil((X + wb * .4, oben), (X, -60))
def feld(P, x, y, s, a0, a1, k, farbe=(70, 80, 255)):
    """farbiges Feld auf dem Zifferblatt der Stoppuhr (Winkel in Grad ab 12 Uhr)"""
    if k < .02: return
    X, Y, z = P.xy(x, y + 52 * s); r = 148 * s * z; L = P.img.copy(); cv2.ellipse(L, (int(X), int(Y)), (int(r * .84), int(r * .84)), -90, a0, a0 + (a1 - a0) * k, farbe, int(r * .24), cv2.LINE_AA); cv2.addWeighted(L, .80, P.img, .20, 0, P.img)
def fahne(P, x, y, s, t0, seite=1):
    """kleine weisse Fahne geht hoch: gibt auf"""
    k = back((P.t - t0) / .4, 1.8)
    if k < .05: return
    A, B = P.xy(x, y), P.xy(x + seite * 16 * s, y - 190 * s * k); cv2.line(P.img, (int(A[0]), int(A[1])), (int(B[0]), int(B[1])), (40, 70, 110), int(11 * s), cv2.LINE_AA); cv2.line(P.img, (int(A[0]) - 1, int(A[1])), (int(B[0]) - 1, int(B[1])), (110, 160, 206), int(5 * s), cv2.LINE_AA); n = 14; o = []; u = []
    for i in range(n): q = i / (n - 1); w = 9 * s * sn(P.t * 9 - q * 5) * q; o.append((B[0] + seite * q * 128 * s * k, B[1] + w)); u.append((B[0] + seite * q * 122 * s * k - seite * 4 * s, B[1] + 82 * s * k + w * 1.2))
    for i in range(n - 1): h = .86 + .14 * cs(P.t * 9 - i / (n - 1) * 5 + .6); cv2.fillConvexPoly(P.img, np.int32(np.array([o[i], o[i + 1], u[i + 1], u[i]]) * 8), (252 * h, 250 * h, 248 * h), cv2.LINE_AA, 3)
def staub(P, x, y, t0, farbe=(.55, .72, 1.), n=14, gr=1., breit=420): rauch(P, x, y, t0, n, farbe, gr, 1.2, 5, breit, 130)
def schwer(P, k):
    """dicke Luft: von oben wird es dunkel und schwer"""
    if k < .01: return
    if "schwer" not in _c: v = np.linspace(1, 0, S3.H)[:, None, None] ** 1.3; _c["schwer"] = (1 - v * np.array((.88, .80, .62))).astype(np.float32)
    P.img[:] = (P.img * (1 - k + k * _c["schwer"])).astype(np.uint8)

MT = ((.96, .97, 1.06))      # Mars mittags
def mars_himmel(P, e, sx=1180):
    """e = 1 Mittag .. 0 Sonnenuntergang (blau)"""
    e = round(e * 24) / 24; m = lambda a, b: tuple(lerp(p, q, e) for p, q in zip(a, b)); sy = lerp(668, 130, e); hx, hy = sx + 420, sy - 285
    verlauf(P, [(0, m((50, 38, 52), (196, 140, 96))), (.40, m((112, 82, 84), (226, 176, 128))), (.62, m((150, 116, 104), (240, 204, 160))), (1, m((120, 86, 76), (230, 180, 140)))], 1., (hx, hy, lerp(330, 300, e), m((120, 190, 255), (255, 244, 224)), lerp(.95, .55, e))); return sy - 285 + 0
def venus_himmel(P, k=0., a=1.): verlauf(P, [(0, (92 + 30 * k, 40 - 6 * k, 14)), (.45, (206, 110 - 24 * k, 36)), (.62, (244, 164 - 30 * k, 70)), (1, (190, 96, 34))], a)
def sand(P, n=70, y0=700, y1=1180, a=1., tempo=230, farbe=(150, 190, 240)):
    """feiner Sand weht ueber den Boden (nach rechts)"""
    r = np.random.default_rng(12)
    for i in range(n):
        d = r.uniform(.4, 1.5); x = (r.uniform(0, 2100) + P.t * tempo * d) % 2100 - 510; y = lerp(y0, y1, r.uniform(0, 1) ** 1.3) + 9 * sn(P.t * 3 * d + i); X, Y, z = P.xy(x, y); L = int(10 * d * z) + 2; h = a * r.uniform(.35, .8)
        if 6 < X < S3.W - 30 and 6 < Y < S3.H - 6: q = P.img[int(Y) - 2:int(Y) + 3, int(X):int(X) + L]; q[:] = (q * (1 - h) + np.array(farbe) * h).astype(np.uint8)
def venus_boden(P, hor=905, k=0.): land(P, "venusboden", hor, 1.5, tint=(.82, .92 - .08 * k, 1.05 + .1 * k)); P.halo(540, hor - 10, 1100, (255, 150, 60), .30)

KMW = [(.3, 1.9, 1.5), (1.05, 3.1, 1.2), (.62, 4.6, 1.6), (.1, 5.9, 1.2), (.9, 7.2, 1.4), (.45, 8.6, 1.1), (1.1, 9.9, 1.3), (.15, 10.9, 1.)]
def hoch(P, km, ppk, yf):
    """Steigflug im echten Massstab: Oxi ist auf km, steht im Bild auf yf; ppk = Bildpunkte pro Kilometer. Gibt y(km) zurueck"""
    Y = lambda k: yf - (k - km) * ppk; rows = np.arange(0, S3.H, 4); ho = km - (rows + 285 - yf) / ppk; B = np.stack([np.interp(ho, [-2, 0, 4, 12, 22, 35, 50], v) for v in ((232, 250, 224, 158, 88, 40, 24), (196, 222, 166, 84, 38, 16, 10), (150, 176, 100, 40, 20, 12, 8))], 1).astype(np.uint8)[:, None].repeat(S3.W // 4, 1); lege(P, cv2.resize(B, (S3.W, S3.H), interpolation=cv2.INTER_LINEAR))
    g = ss(18, 33, km); r = np.random.default_rng(5)
    for i in range(150):
        x, y, q = (r.uniform(0, S3.W) + P.t * 26) % S3.W, (r.uniform(0, 620) + P.t * 9) % 620, r.uniform(.5, 2.4); hk = km - (y + 285 - yf) / ppk; a = ss(17, 32, hk) * (.6 + .4 * sn(P.t * 3 + i))
        a > .05 and cv2.circle(P.img, (int(x * 8), int(y * 8)), int(q * 8), (255 * a, 245 * a, 235 * a), -1, cv2.LINE_AA, 3)
    sc = ppk / 120
    for i, (u, k, q) in enumerate(KMW * 2):
        x = -420 + 1920 * ((u * .8 + .37 * (i // 8) + .012 * P.t) % 1.1) - 60; y = Y(k + .5 * (i // 8)); -500 < y - 285 < S3.H + 500 and tp(P, "wolke", x, y, max(.16, 1.25 * q * sc ** .62), sh=0, a=.92)
    return Y
def tauch(P, d, yw):
    """unter Wasser in der Tiefe d (Meter); yw = Hoehe der Wasserlinie im Bild"""
    k = ss(0, 900, d) ** .7; oy = schieb(P)[1]; y0 = int(cl(yw - 285 + oy, 0, S3.H)); v = np.linspace(0, 1, S3.H)[:, None]; a, b = np.array((206, 148, 52)) * (1 - k) + np.array((34, 14, 5)) * k, np.array((130, 62, 14)) * (1 - k) + np.array((12, 5, 3)) * k; B = (a * (1 - v) + b * v).astype(np.uint8)[:, None].repeat(S3.W, 1); alt = P.img[:y0].copy() if y0 > 0 else None; lege(P, B)
    if alt is not None and abs(schieb(P)[0]) < 30: P.img[:y0] = alt
    if k < .75 and abs(oy) < 400:
        L = np.zeros((S3.H // 4, S3.W // 4, 3), np.uint8)
        for i in range(8): b_ = 30 + i * 68 + 14 * sn(P.t * .6 + i); q = (30 + 12 * sn(P.t * 1.1 + i * 2)) * (1 - k / .75) * (1 - abs(oy) / 400); cv2.fillPoly(L, [np.int32([(b_, y0 / 4), (b_ + 22, y0 / 4), (b_ - 30, 270), (b_ - 90, 270)])], (q * 1.5, q * 1.25, q * .7), cv2.LINE_AA)
        cv2.add(P.img, cv2.resize(cv2.GaussianBlur(L, (0, 0), 7), (S3.W, S3.H)), P.img)
    r = np.random.default_rng(9)
    for i in range(70): x, y, q = r.uniform(0, S3.W), (r.uniform(0, S3.H) - d * 2.6 * r.uniform(.8, 1.2)) % S3.H, r.uniform(1, 3.2); y > y0 and cv2.circle(P.img, (int(x * 8), int(y * 8)), int(q * 8), (150 - 70 * k, 120 - 60 * k, 70 - 30 * k), -1, cv2.LINE_AA, 3)
def in_kuppel(P, X, Y, r, oxi, ort):
    """Oxi sitzt hinter der runden Glaskuppel des Tauchboots: nur im Kreis sichtbar, darueber Glas"""
    alt = P.img.copy(); m = np.zeros(P.img.shape[:2], np.uint8); cv2.circle(m, (int(X * 8), int(Y * 8)), int(r * 8), 255, -1, cv2.LINE_AA, 3); x0, x1, y0, y1 = max(0, int(X - r - 4)), min(S3.W, int(X + r + 4)), max(0, int(Y - r - 4)), min(S3.H, int(Y + r + 4))
    if x1 <= x0 or y1 <= y0: return
    oxi and oxi(); g = P.img[y0:y1, x0:x1].astype(np.float32); g = g * .84 + np.array((255, 214, 150), np.float32) * .12; a = m[y0:y1, x0:x1, None] / 255.; neu = alt[y0:y1, x0:x1] * (1 - a) + g * a; P.img[:] = alt; P.img[y0:y1, x0:x1] = np.clip(neu, 0, 255).astype(np.uint8)
    cv2.ellipse(P.img, (int(X), int(Y)), (int(r * .84), int(r * .84)), 0, -62, -18, (255, 250, 240), max(3, int(r * .07)), cv2.LINE_AA); cv2.ellipse(P.img, (int(X), int(Y)), (int(r * .84), int(r * .84)), 0, -8, 2, (255, 250, 240), max(3, int(r * .07)), cv2.LINE_AA)
def blasen(P, x, y, n=10, h=420, sp=60, r=11, seed=0):
    for i in range(n): u = (P.t * (.5 + .08 * (i % 4)) + i / n + seed * .37) % 1; X, Y, z = P.xy(x + sp * sn(i * 5 + u * 5) * (.3 + u), y - h * u); R = r * (.4 + .3 * (i % 3) + .5 * u) * z; a = 1 - u * u; cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(R * 16), (255 * a + 40 * (1 - a), 226 * a + 20 * (1 - a), 180 * a), 3, cv2.LINE_AA, 4)
# Steine auf der Dose, Planeten mit Temperatur in Grad
STEINE = [(i % 15, i // 15) for i in range(90)] + [(6, 6), (8, 6)]
PLAN = [("mercury", "Merkur", 50, 430), ("venus", "Venus", 86, 465), ("earth", "Erde", 90, 15), ("mars", "Mars", 58, -65), ("jupiter", "Jupiter", 140, -110), ("saturn", "Saturn", 88, -140), ("uranus", "Uranus", 84, -195), ("neptune", "Neptun", 82, -200)]
def TF(k): return int(round(30 / pi * math.acos(1 - 2 * cl(k))))      # Bild des Thermometers mit Fuellstand k
def direct(V):
    Z = worte(V); T = V.dur; M, L, VE, SO = Z["mars"], Z["luft"], Z["venus"], Z["sonde"]
    # ================================================= Mars
    wueste, blau, sonn, aeq, warm20 = M("Wüste"), M("blauer"), M("Sonnenuntergang"), M("Äquator"), M("20"); hier, an, zehn, sek, genau = M("Hier"), M("an"), M("10"), M("Sekunden"), M("Genau"); B1, C1, E1 = wueste - .48, M[0] + 4.15, genau - .06; stopp = sek - .05; LAUF1 = (an + .12, stopp, 12)
    def mars(P, t, oxi):
        Q = P.teil(M.a, B1, None, "zoom")
        if Q:      # Anflug auf den freundlichen Planeten
            k = ss(-.3, B1 + .2, t); R = lerp(150, 400, k ** 1.3); x, y = lerp(1180, 1030, k), lerp(600, 760, k); Q.planet("mars", x, y, R, lon=-60 + 16 * t, lat=6, sun=(-42, 20), glow=(255, 150, 90)); fr = M("freundlicher"); Q.eyes(x, y, R, "happy" if t > fr - .05 else "wow", t, (-.6, .2), ss(.35, .7, t)); Q.burst(x, y - R * .3, fr, 12, "heart", 520, .9, 3, size=.8); Q.word("MARS", 375, 430, 200, M("Mars") - .06, None, "gold", .04)
        Q = P.teil(B1, E1, "unten", "links")
        if Q:      # eine Landschaft: Abend, dann Mittag am Strand, dann laeuft die Stoppuhr
            e = 1 - ss(blau - .35, sonn + .50, t) if t < C1 else ss(C1, C1 + .55, t); sy = mars_himmel(Q, e) + 285; t > B1 + .2 and Q.halo(1180, sy, 150, (255, 255, 245), .9); X, Y, z = Q.xy(1180, sy); t > B1 + .2 and cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(30 * 8 * z), (255, 252, 244), -1, cv2.LINE_AA, 3)
            q = lerp(.52, 1.02, e); land(Q, "marsduene", 712, 1.50, tint=(q * lerp(1.25, 1, e), q, q)); Q.halo(1180, 820, 700, (110, 170, 255), .28 * (1 - e))
            if B1 - .3 < t < C1 + .9: rx = 210 + 150 * (t - B1) + 900 * ein((t - C1) / .9, 2) * (t > C1); tp(Q, "marsrover", rx, 985, .58, (q * lerp(1.2, 1, e), q, q), 1.2 * sn(t * 9), foot=True); staub(Q, rx - 170, 975, B1 + .2 + int((t - B1) / .5) * .5, (.35 * q, .5 * q, .82 * q), 5, .45, 70)
            sand(Q, 80, 760, 1190, lerp(.45, .8, e))
            if t > C1:
                h = lambda a: fall(t, a); s_ = (.98, .97, 1.03)
                for n, x, y, sc, a, rot, fl in (("sonnenschirm", 1062, 1075, 1.05, C1 + .25, 8, False), ("surfboard" if 0 else "surfbrett", 1362, 1062, .74, C1 + 1.15, 5, False), ("liegestuhl", 915, 1130, .78, C1 + .62, 0, True), ("kokosdrink", 1225, 1135, .40, C1 + 1.50, 0, False), ("badeente", 600, 1150, .30, C1 + 1.85, 0, False)):
                    d = h(a); d is not None and tp(Q, n, x, y - d, sc, s_, rot + (3 * sn(t * 2.2) if n in ("badeente", "sonnenschirm") else 0), foot=True, flip=fl, frame=None if n == "kokosdrink" else 0)
                u = t - warm20 + .25      # Ball huepft in der schwachen Schwerkraft des Mars hoch und langsam vorbei
                if 0 < u < 3.2: q_ = (u / 1.15) % 1; tp(Q, "fussball", 1560 - 640 * u, 1105 - 300 * (4 * q_ * (1 - q_)) * .74 ** int(u / 1.15), .26, s_, -260 * u, frame=0, sh=.25)
                th = warm20 - .95; d = h(th)
                if d is not None: tp(Q, "thermometer", 255, 1165 - d, 1.02, s_, -4, foot=True, frame=TF(.22 * ss(warm20 - .5, warm20 + .2, t))); staub(Q, 255, 1150, th + .3, (.45, .62, .95), 8, .5, 160)
                u = 1 if t < hier + .6 else 1 - ein((t - hier - .6) / .3); u > .03 and (Q.count(f"{int(20 * ss(warm20 - .5, warm20 + .2, t))} °C", 585, 470 - 400 * (1 - u), 190, warm20 - .5, None, "gold"), Q.tag("Boden am Äquator, mittags", 585, 610 - 400 * (1 - u), 42, "dunkel", warm20 - .2))
                st = M("Stoppuhr") - .28
                if t > st:      # grosse Stoppuhr im Sand
                    d = h(st); w = 72 * cl((t - LAUF1[0]) / (LAUF1[1] - LAUF1[0])); ru = 11 * math.exp(-max(0, t - stopp) * 5) * sn((t - stopp) * 46) * (t > stopp); steht = t > stopp; steht and Q.halo(590, 700, 560, (255, 50, 50), .55 * math.exp(-(t - stopp) * 1.1) + .2)
                    n = prop("stoppuhr")["n"]; tp(Q, "stoppuhr", 560 + ru, 715 - d + 10 * (an < t < an + .12), 1.16, (.72, .72, 1.25) if steht else (1, 1, 1), 2 * sn(t * 9) * (LAUF1[0] < t < stopp), frame=int(w / 360 * n) % n, sh=.4); feld(Q, 560 + ru, 715 - d, 1.16, 60, 90, ss(zehn - .1, zehn + .5, t)); staub(Q, 590, 1010, st + .3, (.45, .62, .95), 10, .7, 240); Q.burst(590, 400, an, 18, "spark", 260, .5, 4)
                    t > stopp - .9 and Q.word("10–15 s", 1055, 440, 165, zehn - .06, None, "rot" if steht else "gold", .03, "pop", maxw=640); Q.burst(590, 700, stopp, 34, "spark", 620, .7, 6, col=((70, 70, 255), (190, 190, 255)))
        Q = P.teil(E1, None, "rechts")
        if Q: Q.rangliste(E1 + .02, PT.STAND["mars"], "Mars", None, PT.STAND["k1"], 480, 750, 1.28, wechsel=genau + .22)
        PT.ballon(P, 1); t < E1 + .1 and gummiseil(P, stopp - .30, stopp + .22); oxi(); t < E1 + .1 and gummiseil(P, stopp - .30, stopp + .22, vorn=True)

    # ================================================= Die Luft ist ein Betrug
    bet, da, druck, hun = L("Betrug"), L("da"), L("Druck"), L("100-mal"); M1 = da - .22; H1 = L[1] - .12; km35, hoehe_, drei, flug, D1 = L("35"), L("Höhe"), L("3-mal"), L("Flugzeug"), L[2] - .16; temp, es, drk, wenig, verl, zuviel = L("Temperatur"), L("Es"), L("Es") - .02, L("wenig", 2), L("verloren"), L("Und", 2); E2 = wenig - .42; F2 = L[3] - .08
    def luft(P, t, oxi):
        Q = P.teil(L.a, M1, None, "links")
        if Q:      # die nette Maske faellt
            x, y, R = 680, 700, 325; b = bet - .08; Q.planet("mars", x, y, R, lon=150 + 6 * t, lat=6, sun=(-42, 20), glow=(255, 120, 80)); Q.eyes(x, y, R, "wow", t, (.9 * sn(t * (7 if t > b else 2.6)), .1)); e = max(0, t - b); w = 2 * sn(t * 2) * (e == 0) + 150 * e * e + 30 * e; zu = eout((t - L.a) / .5); tp(Q, "marsmaske", x + 47 + 300 * e + 500 * (1 - zu), y + 104 + 1700 * e * e - 220 * e, .88, rot=w)
            Q.stempel("BETRUG!", x + 430, 455, bet + .05, M1 - .36, "rot", 100, -9); Q.p("warnung", x + 560, 830, .42, bet + .28, M1 - .36, rot=6 * sn(t * 6))
        Q = P.teil(M1, H1, "rechts", "unten")
        if Q:      # gleicher Wuerfel, gleiche Luft? 220 gegen 2 Teilchen
            k = ss(M1 + .1, M1 + 1.0, t); wuerfel(Q, 190, 765, 1.10, int(220 * k), (120, 196, 255), 10, 1., 2); wuerfel(Q, 1070, 765, 1.10, 2, (255, 160, 90), 10, 1., 11)
            for x, n, tx in ((190, "earth", "Luft auf der Erde"), (1070, "mars", "Luft auf dem Mars")): Q.tag(tx, x + 20, 1115, 46, "blau" if n == "earth" else "orange", M1 + .1); Q.planet(n, x - 275, 1115, 46, lon=t * 30, sun=(-40, 20))
            druckuhr(Q, 455, 930, .27, .02 * sn(t * 9), druck - .2); druckuhr(Q, 1335, 930, .27, -.97 + .012 * sn(t * 31), druck - .05); Q.word("DRUCK", 630, 350, 105, druck - .05, hun - .33, "cream", .02, "pop"); Q.word("über 100x kleiner", 630, 350, 122, hun - .2, None, "gold", .014, "pop", maxw=900)
        Q = P.teil(H1, D1, "oben", "unten")
        if Q:      # eine Fahrt: hinauf auf 35 km, dann zurueck auf den ganzen Massstab
            k = ss(H1, km35 + .15, t); km = 35 * k; z = ss(km35 + .35, drei + .35, t); ppk = math.exp(lerp(lerp(math.log(118), math.log(25), k), math.log(15.2), z)); yf = lerp(lerp(905, 790, k), 622, ss(hoehe_ - .1, hoehe_ + .4, t)); Y = hoch(Q, km, ppk, yf); y0 = Y(0); sc = lerp(1.5, .95, z)
            if y0 < 2700: land(Q, "tagland", y0 + 6, max(sc, 1.25), tint=(1, 1, 1)); z > .5 and Q.halo(540, y0, 1200, (170, 210, 255), .35 * z)
            if z < .6: [Q.trail([(x, 1500 - ((t - H1) * 3300 * (.8 + .3 * (i % 3)) + 330 * i) % 1900 + 36 * j) for j in range(5, -1, -1)], (255, 236, 220), 7, .5 * (1 - z / .6) * ss(0, .3, k) * (1 - ss(.9, 1, k))) for i, x in enumerate((-330, -60, 560, 820, 1120, 1400))]
            for a_, x_, y_, d_ in ((26.35, 700, 300, 1), (27.15, -380, 330, 1), (27.75, 1100, 560, -1)):      # Sternschnuppen
                u = (t - a_) / .55; 0 < u < 1 and Q.trail([(x_ + d_ * 620 * max(0, u - .22 + .022 * j), y_ + 190 * max(0, u - .22 + .022 * j)) for j in range(11)], (255, 244, 226), 9, sn(pi * u))
            Q.count(f"{km:.0f} km", 900, lerp(560, 455, z), lerp(230, 170, z), H1 + .25, None, "gold", maxw=700)
            if z > .3:      # Massstab: dreimal die Flughoehe
                x = 1385; h3 = (Y(0) - Y(35)) / 3
                for i in range(3):
                    u = back((t - drei - .05 - .24 * i) / .35, 1.3)
                    if u > .02: ya, yb = Y(0) - h3 * i - 5, Y(0) - h3 * i - h3 * u + 5; c = ((255, 176, 84), (110, 200, 255), (120, 214, 120))[i]; A, B = Q.xy(x, ya), Q.xy(x, yb); cv2.line(P.img, (int(A[0]), int(A[1]) - 18), (int(B[0]), int(B[1]) + 18), (30, 20, 40), 44, cv2.LINE_AA); cv2.line(P.img, (int(A[0]), int(A[1]) - 18), (int(B[0]), int(B[1]) + 18), c, 32, cv2.LINE_AA); Q.tag(f"{i + 1}x", x - 86, (ya + yb) / 2, 40, "dunkel", drei + .2 + .24 * i)
                fx = lerp(-760, 820, ss(drei - .45, flug + .45, t)) + 40 * (t - flug); fy = Y(35 / 3) + 4 * sn(t * 3); [Q.trail([(fx - 900, fy + 12 + j), (fx - 420, fy + 12 + j), (fx - 90, fy + 12 + j)], (255, 250, 245), 9, .6) for j in (-7, 11)]; tp(Q, "flugzeug", fx, fy, .42, frame=0); Q.tag("Flugzeug", fx - 20, fy + 86, 42, "weiss", flug - .1); Q.trail([(fx + 130, fy), (x - 120, fy)], (230, 236, 250), 5, .5 * ss(flug, flug + .4, t))
        Q = P.teil(D1, E2, "zoom", "oben")
        if Q:      # Wippe: was wiegt schwerer, Temperatur oder Druck?
            k = back((t - drk + .05) / .5, 1.9) if t > drk - .05 else 0; k = lerp(-.45 * ss(L("Problem") - .2, temp + .1, t) * 0, 1, k); w = lerp(4.5 * sn(t * 2.6), 15, cl(k, 0, 1.2)); cx, cy = 560, 905; r = math.radians(w); tp(Q, "wippe_fuss", cx, cy + 84, .62, foot=False); tp(Q, "wippe_brett", cx, cy - 72, 1.95 * 520 / max(prop("wippe_brett")["spr"][0].w, 1), rot=w)
            p = lambda d, h: (cx + d * cs(r) + h * sn(r), cy - 72 + d * sn(r) - h * cs(r)); sink = max(0, t - drk) if t > drk else 0; a, b = p(-405, 14), p(405, 14); hop = 34 * sn(pi * cl((t - drk - .05) / .7)) if t > drk else 0
            tp(Q, "thermometer", a[0], a[1] + 6 - hop, .74, (1, 1, 1), w * .8 + hop * .12, foot=True, frame=0); druckuhr(Q, b[0] + 20 * sn(r), b[1] - 205, .44, -.5 * ss(drk, drk + .6, t) + .05 * sn(t * 7), rot=w * .8)
            Q.tag("Temperatur", a[0] - 20 - 190 * cl(k), max(372, a[1] - 440) + 60 * cl(k), 64, "blau", L("grösstes")); Q.word("DRUCK", 965, 400, 190, drk - .12, None, "rot", .03); t > temp and Q.strike(a[0] - 20 - 190 * cl(k), max(372, a[1] - 440) + 60 * cl(k), 330, -16, temp + .15, E2 + .4); Q.burst(b[0], 1000, drk + .18, 40, "spark", 560, .8, 5); staub(Q, b[0], 1040, drk + .15, (.7, .6, .8), 10, .7, 260)
        Q = P.teil(E2, F2, "unten", "links")
        if Q:      # Druckuhr: zu wenig ... und zu viel?
            g = ss(zuviel - .1, zuviel + .9, t); v = lerp(lerp(0, -.97, back((t - wenig - .02) / .45, 1.3)), .97, g); v += .02 * sn(t * 47) * (abs(v) > .9); cx, cy = 610, 700; Q.halo(cx + 430 * v, cy, 760, (255, 130, 30) if v > 0 else (70, 90, 255), .5 * abs(v))
            Q.planet("mars", 110, 590, 125, lon=t * 14, sun=(-40, 20), a=1.) if v < .5 else None; R = 250 * ss(0, 1, g); R > 4 and Q.planet("venus", 1160, 640, R, lon=t * 12, sun=(150, 20) if g < .5 else (118 - 30 * g, 20), glow=(255, 170, 60))
            druckuhr(Q, cx, cy, .82, v); Q.tag("zu wenig", 110, 775, 58, "rot", wenig + .05, zuviel + .3); Q.stempel("VERLOREN", 1085, 560, verl - .04, zuviel - .12, "rot", 74, 8); Q.word("ZU VIEL?", 1215, 1010, 140, L("viel") - .08, None, "gold", .03, "pop", maxw=500)
            if g > .9: Q.burst(cx + 250, cy + 130, zuviel + .9, 24, "spark", 380, .6, 8)
        Q = P.teil(F2, None, "rechts")
        if Q:      # ertappt
            x, y, R = 330, 690, 285; Q.planet("mars", x, y, R, lon=100 + 8 * t, lat=6, sun=(-42, 20), glow=(255, 120, 80)); Q.eyes(x, y, R, "sad", t, (.8, .3)); tp(Q, "marsmaske", 665, 955, .60, rot=52 + 2 * sn(t * 2)); Q.stempel("BETRUG!", x - 20, 425, F2 - 1, None, "rot", 62, -9)
        bal = H1 - .2 < t < D1; (not M1 - .3 < t < H1) and PT.ballon(P, 1, lerp(.9, .66, ss(hoehe_ - .1, hoehe_ + .5, t)) if bal else 1.); oxi()

    # ================================================= Venus
    gleich, erde, boden_, dr3, ueber = VE("gross"), VE("Erde"), VE("Boden"), VE("Druck"), VE("Überfluss"); A3 = VE("an") - .14; neunz, stark, tief, n900, meer_ = VE("90-mal"), VE("stark"), VE("Tiefe"), VE("900"), VE("Meer"); C3, D3, E3, F3 = VE[1] - .14, VE("So", 2) if 0 else VE("viel") - .32, VE[2] - .14, VE("Blei") - .16; g465, viel, ofen, schm = VE("465"), VE("heisser"), VE("Backofen"), VE("schmelzen"); bumm = boden_ + .14
    def venus(P, t, oxi):
        if t > A3 + .10: venus_himmel(P.fixed, .5)      # Grund, damit beim Wischen nichts Rosarotes durchscheint
        Q = P.teil(VE.a, A3, None, "zoom")
        if Q:      # fast gleich gross, echtes Verhaeltnis
            R = 292; Rv = R * 12104 / 12742; x1, x2, y = 300, 1030, 800; Q.planet("earth", x1, y, R * back((t - VE.a - .1) / .5, 1.2), lon=10 + 9 * t, lat=14, sun=(-42, 20), glow=(100, 170, 255)); Q.planet("venus", x2, y, Rv, lon=9 * t, lat=4, sun=(-42, 20), glow=(255, 200, 110)); Q.eyes(x2, y, Rv, "happy", t, (-.5, .2), ss(VE("Venus"), VE("Venus") + .3, t))
            Q.word("VENUS", 665, 390, 190, VE("Venus") - .06, None, "gold", .035); k = ss(gleich - .25, gleich + .3, t); k > 0 and [cv2.ellipse(P.img, tuple(int(v) for v in Q.xy(x2, y)[:2]), (R, R), 0, a + t * 14, a + t * 14 + 7 * k, (255, 220, 170), 5, cv2.LINE_AA) for a in range(0, 360, 12)]; Q.tag("Erde", x1, 1125, 46, "blau", VE.a + .5); Q.tag("Venus", x2, 1125, 46, "orange", VE("Venus") + .1)
        Q = P.teil(A3, C3, "unten", "links")
        if Q:      # Sturz durch die Wolken auf den Boden, Druck liegt auf allem
            f = ss(A3 - .1, bumm, t) if t < bumm else 1; k = ss(bumm, ueber + .6, t); venus_himmel(Q, .6 * k); dy = 1500 * (1 - f) ** 1.5; venus_boden(Q, 905 + dy, k)
            if t < bumm + .5:
                r = np.random.default_rng(3)
                for i in range(12): q = r.uniform(.8, 1.4); tp(Q, "wolke", r.uniform(-400, 1480), (r.uniform(0, 2100) - (t - A3) * 4200 * q) % 2100 - 100, 1.3 * q, (.45, .74, 1.0), sh=0, a=.8 * (1 - ss(bumm - .15, bumm + .25, t)))
            staub(Q, 0, 1120, bumm, (.38, .62, .95), 16, 1.0, 330); bru = ueber - .12; z_ = max(0, t - bru); druckuhr(Q, 1180, 745, .60, .97 + .022 * sn(t * 53) if t < bru else None, bumm + .05, rot=5 * math.exp(-z_ * 5) * sn(z_ * 40)); h = fall(t, dr3 - .18, 800, .2); q = back((t - dr3 + .18) / .2) * 1.; e = max(0, t - dr3); w = 1 - .16 * math.exp(-e * 6) * cs(e * 20) * (e > 0)
            schwer(P, .75 * k * (1 - ss(C3 - .34, C3 - .04, t)))
            if z_ > 0 and z_ < 1.3: X, Y, zz = Q.xy(1180 + 60 - 620 * z_, 745 - 900 * z_ + 1500 * z_ * z_); blit(P.img, prop("druckuhr_zeiger")["spr"][0], X, Y, .60 * zz, 116 + 900 * z_); Q.burst(1180, 745, bru, 30, "spark", 560, .8, 5); Q.burst(1180, 745, bru + .05, 16, "star", 420, .7, 8, size=.5)
            if h is not None: Q.word("DRUCK", 555, 660 - (h if h > 30 else 0), 300, dr3 - .6, None, "gold", 0, "pop", maxw=790); staub(Q, 490, 800, dr3, (.38, .62, .95), 12, .8, 380)
            [Q.pfeil(x, 400 + 26 * sn(t * 8 + i), x, 500 + 26 * sn(t * 8 + i), 15, (80, 190, 255), .9, ueber - .25 + .08 * i) for i, x in enumerate((-250, 200, 420, 700, 920, 1400)) if 0]
        Q = P.teil(C3, D3, "rechts", "unten")
        if Q:      # ein Stein = Luftdruck zu Hause, hier sind es ueber 90
            venus_himmel(Q, .4); venus_boden(Q, 905, .5); t1 = C3 + .12; n0 = neunz - .22; n1 = stark + .12; zer = ss(stark - .05, stark + .38, t); dx, dy = 560, 1135; sp = prop("dose"); ho = sp["spr"][0].h * .46; tp(Q, "dose", dx, dy, .46, frame=int(29 * zer), foot=True); senk = ho * .30 * zer; py = dy - ho * .97 + senk; wk = .7 * sn(t * 31) * (n0 < t < stark + .5); tp(Q, "wippe_brett", dx, py, 1000 / prop("wippe_brett")["spr"][0].w, rot=wk); bx, by = 64, 50; gez = 0
            for i, (c, r_) in enumerate(STEINE):
                a = t1 if i == 7 else n0 + (n1 - n0) * (i if i < 90 else 90 + (i - 89) * 9) / 92 ** 1.0; h = fall(t, a, 800, .22)
                if h is None: continue
                gez += 1; tp(Q, "luftstein", dx + (c - 7) * bx, py - 40 - r_ * by - h - (r_ * 1.2) * 0, .158, sh=0)
            Q.tag("1 Stein = Luftdruck bei dir", 560, py - 165 if t < n0 + .1 else -900, 44, "blau", t1 + .2, n0 - .02)
            t > n0 and Q.count(f"{max(1, min(90, gez))}x", 560, 410, 210, n0, None, "gold"); Q.burst(dx, dy - 120, stark + .1, 36, "spark", 620, .7, 9); staub(Q, dx, dy, stark + .1, (.38, .62, .95), 10, .7, 300)
        Q = P.teil(D3, E3, "oben", "links")
        if Q:      # Tauchfahrt: 900 m, gleicher Druck
            d = 900 * ss(D3 + .1, n900 + .55, t) ** 1.25; yw = 560 - d * 9; yw > 250 and verlauf(Q, [(0, (90, 170, 232)), (1, (206, 232, 250))]); tauch(Q, d, yw); k = ss(0, 900, d)
            if yw > 200: X0 = np.arange(0, S3.W + 40, 40); ox, oy = schieb(Q); pts = [(x + ox, yw - 285 + oy + 9 * sn(x * .013 + t * 3)) for x in X0]; cv2.polylines(P.img, [np.int32(pts)], False, (255, 246, 226), 9, cv2.LINE_AA)
            wx = 1560 - (t - D3 - .35) * 900; tp(Q, "wal", wx, 1235 - d * .22, .78, (1, .9 - .3 * k, .9 - .4 * k), 4 * sn(t * 2)); sx, sy = 430 + 16 * sn(t * 1.4), 815 + 10 * sn(t * 2); q = 1 - .30 * k; spl = ss(tief - .16, tief + .2, t); sx -= 190 * spl; bar = 1 + d / 10.06; v = .97 * math.log(bar) / math.log(90.5)
            if k > .25: B = np.zeros((S3.H // 4, S3.W // 4, 3), np.uint8); X, Y, z = Q.xy(sx + 120, sy - 92); cv2.fillPoly(B, [np.int32([(X / 4, Y / 4 - 2), (X / 4 + 190, Y / 4 - 24), (X / 4 + 190, Y / 4 + 78), (X / 4, Y / 4 + 3)])], (52 * k, 84 * k, 96 * k), cv2.LINE_AA); cv2.add(P.img, cv2.resize(cv2.GaussianBlur(B, (0, 0), 5), (S3.W, S3.H)), P.img)
            bs = .46 * bar ** (-1 / 3); hx, hy = sx - 62, sy - 150; bx, by = hx - 46 + 8 * sn(t * 2), hy - 150 - 60 * bs; A_, B_ = Q.xy(hx, hy + 30), Q.xy(bx, by + 190 * bs); cv2.line(P.img, tuple(int(v_) for v_ in A_[:2]), tuple(int(v_) for v_ in B_[:2]), (236, 232, 250), 4, cv2.LINE_AA); tp(Q, "luftballon", bx, by, bs, (1.05 * q, 1.05 * q, 1.18 * q), -6 + 3 * sn(t * 2), frame=0, sh=0)      # Oxis Ballon draussen: der Druck presst die Luft darin zusammen (Boyle, echtes Verhaeltnis)
            wb = 3 * sn(t * 1.4) + 5 * (1 - spl); tp(Q, "tauchboot", sx, sy, .50, (q, q, q), wb, frame=int(t * 26)); gx, gy = sx + 139, sy + 15 + 2.4 * wb; X, Y, z = Q.xy(gx, gy); in_kuppel(P, X, Y, 96 * z, oxi if t > D3 + .1 else None, (gx, gy)); blasen(Q, sx - 250, sy, 10, 560, 50, 12)
            if spl < .98: Q.count(f"{d:.0f} m", 1120, 430 - 500 * spl, 200, D3 + .25, None, "eis", maxw=620); druckuhr(Q, 1235, 790, .40, v + .015 * sn(t * 41) * (k > .9), D3 + .3, tief - .1)
            if spl > .02:      # rechts schiebt sich die Venus daneben: beide Uhren gleich
                xg = int(lerp(S3.W + 10, 1005, spl)); alt = P.img[:, :xg].copy(); venus_himmel(Q, .5); venus_boden(Q, 905, .6); tp(Q, "venera13_licht", 1300, 1125, .50, frame=0, foot=True); P.img[:, :xg] = alt; cv2.line(P.img, (xg, 0), (xg, S3.H), (240, 250, 255), 9, cv2.LINE_AA)
                [druckuhr(Q, x, 560, .36, .97 + .015 * sn(t * 41 + x), tief - .02) for x in (-235, 850)]; Q.tag("gut 900 m Tiefe", 90, 1120, 50, "blau", tief + .08); Q.tag("Venus-Boden", 950, 1120, 50, "orange", tief + .2); Q.tag("gleich viel Druck", 585, 360, 54, "weiss", tief + .3)
        Q = P.teil(E3, F3, "rechts", "links")
        if Q:      # Backofen gibt auf
            k = ss(E3, g465 + 1.1, t); venus_himmel(Q, 1.); venus_boden(Q, 905, 1.); th = fall(t, E3 + .32); th is not None and tp(Q, "thermometer", 265, 1165 - th, 1.28, rot=-3, foot=True, frame=TF(.05 + .95 * ss(g465 - .45, VE("Grad"), t))); gr = int(round(465 * ss(g465 - .45, VE("Grad") - .05, t))); Q.halo(265, 760, 420, (255, 70, 30), .5 * k); Q.count(f"{gr} °C", 660, 420, 215, g465 - .45, None, "gold", maxw=720)
            ox, oy = 905, 1150; h = fall(t, E3 + .25); m = ss(viel, ofen + .6, t)
            if h is not None:
                tp(Q, "kuechenofen", ox + 5 * sn(t * 47) * m, oy - h + 20 * m, .66 * (1 - .06 * m), (1 - .35 * m, 1 - .25 * m, 1.15), 5 * m + 2 * sn(t * 3), foot=True); Q.eyes(ox - 12, oy - 250 - h + 30 * m, 205, "sad" if t > viel - .1 else "happy", t, (-.5, 0)); Q.tag("Backofen", ox, 690 - h, 44, "dunkel", E3 + .6); fahne(Q, ox + 190, oy - 350, 1.15, ofen - .05); rauch(Q, ox, oy - 380, viel + .1, 12, (.30, .32, .38), 1.0, 1.6, 7, 140, 260); rauch(Q, ox, oy - 380, ofen + .35, 9, (.30, .32, .38), .9, 1.5, 8, 140, 240)
            [flamme(Q, x, 1150 + 20 * (i % 2), .24 + .07 * (i % 2), i) for i, x in enumerate((455, 560, 1215, 1330, 1430)) if t > g465 + .12 * i]; P.extrem("hitze", .30 * k * ss(E3, E3 + .3, t) * (1 - ss(F3 - .34, F3 - .05, t)))
        Q = P.teil(F3, None, "rechts")
        if Q:      # Blei schmilzt, einer nach dem anderen
            venus_himmel(Q, 1.); venus_boden(Q, 840, 1.); Q.tag("Blei", 560, 400, 84, "grau", F3 + .2)
            for i, (x, y, s_) in enumerate(((270, 960, .52), (860, 960, .52), (-20, 1060, .74), (1130, 1060, .74), (555, 1165, 1.06))): a = VE("würde") - .22 + (.0, .0, 0, 0, 0)[i] + .20 * ((i + 1) % 5); h = fall(t, F3 - .2 + .05 * i, 300, .2) or 0; u = cl((t - a) / 1.05); Q.halo(x, y - 60, 300 * s_, (255, 110, 40), .6 * u); tp(Q, "bleisoldat", x, y - h, s_, (1.06, 1.08, 1.12 + .18 * u), frame=int(32 * u), foot=True)
        if not D3 - .31 < t < E3: PT.ballon(P, 1); oxi()

    # ================================================= Sonde, du, Rangliste
    masch, geben, laeng, ven, dz, zwei, sieb = SO("Maschinen"), SO("geben"), SO("längsten"), SO("Venera"), SO("13"), SO("2"), SO("7"); B4 = SO("Am") - .16; du, paar, sek4, hoech, soh, keinem, plan = SO("du", 2), SO("paar"), SO("Sekunden"), SO("höchstens"), SO("So", 2), SO("keinem"), SO("Planeten"); C4, W4 = SO[1] - .14, soh - .14; G4 = SO[2] - .2; vfuer, vorerst, auge = SO("für"), SO("Vorerst"), SO("Auge"); O4 = SO[3] - .3; LAUF2 = (du - .05, sek4 + .25, 3)
    def sonde(P, t, oxi):
        if t < W4 + .1: venus_himmel(P.fixed, .8, 1 - ss(W4 - .25, W4 + .08, t))
        Q = P.teil(SO.a, B4, None, "links")
        if Q:      # Maschinen ergeben sich
            venus_himmel(Q, .8); venus_boden(Q, 860, .7)
            for i, (n, x, y, s_, a) in enumerate((("roboter", 180, 1120, .98, masch - .05), ("laptop", 575, 1075, .72, masch + .42), ("marsrover", 960, 1135, .88, geben + .25), ("kamera", 1340, 1090, .62, geben + .62))):
                u = ss(a, a + .5, t); h = prop(n)["spr"][0].h * s_; q = 1 - .45 * u; tp(Q, n, x + 4 * sn(t * 60) * u * (1 - ss(a + .5, a + .8, t)), y + 10 * u, s_ * (1 - .05 * u), (q, q, q), (-9, 7, -6, 10)[i] * u, foot=True, frame=0 if u > 0 else None); Q.burst(x, y - h * .6, a, 26, "spark", 330, .6, i + 3); rauch(Q, x, y - h * .7, a + .05, 10, (.28, .30, .36), .8, 1.5, i, 100, 250); fahne(Q, x + 60, y - h * .78, 1.25, a + .22)
        Q = P.teil(B4, C4, "rechts", "oben")
        if Q:      # Venera 13: Rekord am Boden
            venus_himmel(Q, .5); venus_boden(Q, 905, .5); la = laeng + .05; aus = sieb + .78; h = lerp(900, 0, ss(B4 - .1, la, t) ** 1.0) if t < la else 14 * math.exp(-(t - la) * 7) * abs(sn((t - la) * 12)); fertig_ = ss(aus, aus + .1, t); x, y = 320, 1122; Q.halo(x, 800, 560, (255, 226, 160), .42 * (1 - fertig_)); q = 1 - .42 * fertig_; tp(Q, "venera13_licht", x, y - h, .82, (q, q, q), 3 * sn(t * 5) * (t < la), frame=0 if t < aus else 1, foot=True); staub(Q, x, y - 10, la, (.38, .62, .95), 18, 1.1, 420)
            Q.burst(965, 700, sieb + .3, 40, "star", 700, .9, 3, size=.7); Q.word("VENERA 13", 965, 425, 160, ven - .06, None, "cream", .025, maxw=830); m = int(round(127 * ss(dz + .25, sieb + .25, t))); Q.count(f"{m // 60} h {m % 60:02d} min", 965, 670, 200, dz + .25, None, "rot" if t > aus else "gold", maxw=850); Q.tag("Rekord am Boden der Venus", 890, 850, 48, "gruen", sieb + .1); rauch(Q, x, y - 430, aus, 9, (.28, .30, .36), .9, 1.4, 3, 110, 240); [P.fixed and Q.p("medaille", 1345, 905, .42, sieb + .22, rot=8 * sn(t * 3)) for _ in (0,)]
        Q = P.teil(C4, W4, "unten", "links")
        if Q:      # und du?
            k = ss(C4, sek4, t); venus_himmel(Q, 1.); venus_boden(Q, 905, 1.); steht = t > LAUF2[1]; ru = 12 * math.exp(-max(0, t - LAUF2[1]) * 5) * sn((t - LAUF2[1]) * 46) * steht; steht and Q.halo(1010, 690, 600, (255, 40, 40), .5); n = prop("stoppuhr")["n"]; u = cl((t - LAUF2[0]) / (LAUF2[1] - LAUF2[0])); tp(Q, "stoppuhr", 1010 + ru, 715, 1.15, (.72, .72, 1.25) if steht else (1, 1, 1), frame=int(n * .05 * u), sh=.4); Q.burst(1010, 700, LAUF2[1], 36, "spark", 640, .7, 6, col=((70, 70, 255), (190, 190, 255))); Q.word("UND DU?", 440, 400, 165, du - .2, paar - .05, "gold", .03, "pop"); Q.word("SEKUNDEN", 470, 400, 165, sek4 - .08, None, "rot", .025, "pop", maxw=660)
            [flamme(Q, x, 1160 + 18 * (i % 2), .25 + .06 * (i % 2), i) for i, x in enumerate((-340, 60, 190, 560, 690, 1380))]; P.extrem("hitze", .34 * k * (1 - ss(W4 - .34, W4 - .05, t)))
        Q = P.teil(W4, G4, "rechts", "links")
        if Q:      # jeder Planet steht auf seiner Hitze-Saeule (Hoehe = Temperatur ab dem absoluten Nullpunkt, Werte aus skript.md)
            heiss = ss(keinem, keinem + .5, t); base = 1085; x = -385; gap = (1850 - sum(2 * r for _, _, r, _ in PLAN) - 90) / 7
            for i, (n, nm, r, c) in enumerate(PLAN):
                w_ = r * (1.5 if n == "saturn" else 1); x += w_; h = 445 * (c + 273) / 738 * back((t - soh + .1 - .07 * i) / .55, 1.15); h *= 1 + .012 * sn(t * 9) * (n == "venus") * heiss; f = cl((c + 200) / 665); col = [float(np.interp(f, [0, .32, .6, 1], q)) for q in ((70, 90, 255, 255), (130, 200, 150, 60), (255, 255, 60, 30))]; b_ = 46
                if h > 3:
                    A, B = Q.xy(x - b_, base - h), Q.xy(x + b_, base); z = A[2]; cv2.rectangle(P.img, (int(A[0]), int(A[1])), (int(B[0]), int(B[1])), tuple(col[::-1]), -1, cv2.LINE_AA); cv2.rectangle(P.img, (int(A[0]), int(A[1])), (int(A[0] + 16 * z), int(B[1])), tuple(min(255, v * .8 + 70) for v in col[::-1]), -1); cv2.fillConvexPoly(P.img, np.int32([(B[0], A[1]), (B[0] + 20, A[1] - 13), (B[0] + 20, B[1] - 13), (B[0], B[1])]), tuple(v * .55 for v in col[::-1]), cv2.LINE_AA); cv2.fillConvexPoly(P.img, np.int32([(A[0], A[1]), (A[0] + 20, A[1] - 13), (B[0] + 20, A[1] - 13), (B[0], A[1])]), tuple(min(255, v * 1.1 + 40) for v in col[::-1]), cv2.LINE_AA)
                n == "venus" and Q.halo(x, base - h * .6, 460, (255, 80, 30), .7 * heiss); Q.planet(n, x, base - h - r * .96 - 8, r, lon=t * 14 + i * 40, lat=8, sun=(-38, 22)); n == "venus" and Q.eyes(x, base - h - r - 6, r, "happy", t, (.5, .2), heiss)
                n == "venus" and heiss > .3 and [flamme(Q, x + d, base + 4, .20 * heiss, j) for j, d in enumerate((-62, 62))]; Q.label(nm, x, base + 38, 40 if n != "venus" else 46, (255, 240, 220), W4 + .1)
                n == "venus" and Q.tag("465 °C", x + 228, 520, 62, "rot", keinem - .1)
                x += w_ + gap
            Q.word("HEISSESTER PLANET", 620, 375, 130, keinem - .05, None, "gold", .012, "pop", maxw=1150)
        Q = P.teil(G4, O4, "rechts", "oben")
        if Q:      # Venus faellt auf den letzten Platz. Vorerst.
            Q.rangliste(G4 + .05, PT.STAND["k2"], "Venus", None, PT.STAND["mars"], 500, 735, 1.10, wechsel=vfuer - .42, letzter="Venus"); Q.stempel("VORERST!", 860, 1092, vorerst, None, "orange", 66, -5)
            u = back((t - SO("Behalte") + .05) / .5, 1.2)
            if u > .02:      # Lupe: die Venus zwinkert uns an
                x, y, R = lerp(-600, 98, u), lerp(1250, 928, u), 128; cv2.circle(P.img, tuple(int(v) for v in Q.xy(x, y)[:2]), int(R * .98), (92, 44, 34), -1, cv2.LINE_AA); sp = prop("lupe")["spr"][0]; X, Y, z = Q.xy(x, y); blit(P.img, sp, X - R * .46 * z, Y + R * .43 * z, 3.0 * R * z / sp.w, 0, 1., sx=-1); Q.planet("venus", x, y, R * .84, lon=t * 20, lat=6, sun=(-40, 22), glow=(255, 200, 110)); Q.eyes(x, y, R * .84, "love" if 0 else "happy" if t > auge - .1 else "wow", t, (.5, .1)); Q.burst(x, y, auge, 16, "star", 320, .8, 4, size=.6)
        Q = P.teil(O4, None, "unten")
        if Q:      # Oxi huepft mit heissen Sohlen davon, die Venus bleibt zurueck
            e = t - O4; k = ss(T - 1.5, T, t); x, y, R = lerp(1010, 1230, k), lerp(790, 640, k), lerp(315, 190, k); Q.planet("venus", x, y, R, lon=t * 10, lat=6, sun=(-46, 22), glow=(255, 160, 70)); [flamme(Q, x + R * d, y - R * (1 - .42 * d * d) * .97, .34 * R / 330, i) for i, d in enumerate((-.6, -.2, .25, .62))]; Q.eyes(x, y, R, "happy", t, (-.7, .3))
            ho = [SO("Autsch")] + [SO("Heiss", j) for j in (2, 3, 4) if 0]; fx, fy, fs = PT._oxi_ort(P); gl = ss(O4, O4 + .4, t) * (1 - ss(T - 1.2, T - .5, t)); P.halo(fx, fy - 10, 300 * fs, (255, 110, 30), .95 * gl); [gl > .1 and flamme(P, fx + q * 88 * fs, fy + 6, .30 * fs * gl, i) for i, q in enumerate((-1, 0, 1))]; t < T - 1.1 and [rauch(P, fx + 70 * (-1) ** i * fs, 1150, O4 + .35 + .34 * i, 6, (.75, .78, .86), .55, .8, i, 70, 170) for i in range(8)]
        PT.ballon(P, 1, lerp(1 if t < O4 else .88, .62, ss(W4 + .1, W4 + .2, t) * (1 - ss(G4 + .1, G4 + .5, t)))); C4 - .1 < t < W4 and gummiseil(P, hoech - .55, hoech + .1); oxi(); C4 - .1 < t < W4 and gummiseil(P, hoech - .55, hoech + .1, vorn=True)

    lauf = PT.stoppuhr([LAUF1, LAUF2])
    def uhr(t): return None if t > O4 - .2 or L.a <= t < VE.z - .05 or t < .55 else lauf(t) if t < L.a or t >= LAUF2[0] else "0:00"
    nx, ny = 540, 1130
    return dict(
        mood="mysterious", counter=None, theme=dict(mars="rose", luft="dusk", venus="gold", sonde="space"), trans=dict(luft="left", venus="zoom", sonde="left"),
        scenes=dict(mars=mars, luft=luft, venus=venus, sonde=sonde), uhr=uhr, uhr_titel="STOPPUHR", uhr_rot=[(stopp, L.a), (LAUF2[1], O4)],
        cam=[(0, (0, 0, 1.0)), (hier, (20, 0, 1.03), 3.5), (E1, (0, 0, 1.0), .4), (wenig, (0, 0, 1.03), 3.), (F2, (0, 0, 1.0), .4), (B4 + .3, (-20, 0, 1.03), 4.), (C4, (0, 0, 1.0), .4)],
        shake=[(stopp, 20), (bet, 14), (drk + .15, 24), (bumm, 34), (dr3, 20), (stark + .05, 22), (laeng + .05, 20), (LAUF2[1], 20), (vfuer + .1, 14)], rumble=[(neunz - .2, stark, 5), (A3, bumm, 8)], blur=[(A3, bumm)], warp=[(.05, .5), (T - .5, .55)], flash=[(stopp, .35), (LAUF2[1], .3)],
        oxi=oxi_plan(V, [(0.02, "links", "wave", "happy", dict(zu=(1000, 700))), (wueste, None, "point", "wow", dict(zu=(1180, 600))), (C1 + .3, None, "thumbs", "joy", dict(zu=(800, 900))), (hier, None, "think", "think", dict(zu=(590, 700))), (an - .05, None, "point", "joy", dict(zu=(590, 700), huepf=True)), (zehn + .1, None, "shock", "wow", dict(zu=(590, 700))), (stopp + .22, (-120, -500, .42), "up", "wow", dict(zu=(-120, 300))), (E1 + .05, (1300, -400, .42), None, None), (genau + .3, (1290, 1130, .42), "sideL", "think", dict(zu=(300, 800))),
                         (L.a + .05, (-190, 1130, .42), "side", "think", dict(zu=(680, 700))), (bet + .05, None, "shock", "wow", dict(zu=(680, 700), huepf=True)), (M1 + .05, (625, 1130, .34), "up", "think", dict(zu=(1000, 600))), (hun, None, "pointL", "wow", dict(zu=(1000, 650))), (H1 - .05, (250, 905, .40), "fly", "joy", dict(zu=(250, 200))), (H1 + .5, (250, 790, .40), None, None), (hoehe_ - .1, (250, 622, .24), "fly", "wow", dict(zu=(700, 900))), (flug, None, "point", "wow", dict(zu=(800, 950))),
                         (D1, (-290, 1130, .38), "think", "think", dict(zu=(560, 800))), (drk, None, "shock", "wow", dict(zu=(900, 800))), (E2 + .1, None, "sad", "sad", dict(zu=(560, 700))), (zuviel, None, "shrug", "think", dict(zu=(900, 700))), (F2 + .06, (1060, 1150, .66), "talk", "sad", dict(zu=(330, 690), huepf=True)),
                         (VE.a + .1, (-250, 1130, .36), "point", "happy", dict(zu=(900, 800))), (A3 + .02, (-200, 700, .40), "up", "wow", dict(zu=(-60, 1200))), (bumm - .28, (-250, 1130, .40), "down", "wow", dict(zu=(500, 700), legs="tuck")), (dr3, None, "hug", "sad", dict(zu=(560, 640))), (C3 + .05, (1300, 1130, .40), "sideL", "think", dict(zu=(560, 700))), (stark, None, "shock", "wow", dict(zu=(560, 900))),
                         (D3 - .30, (569, 1015, .29), "side", "happy", dict(zu=(1100, 800))), (n900 - .2, None, "point", "wow", dict(zu=(900, 1000))), (tief - .16, (379, 1015, .29), None, None), (E3, (-230, 1130, .38), "shock", "wow", dict(zu=(500, 700))), (viel, None, "point", "wow", dict(zu=(905, 900))), (F3 + .1, (-330, 1130, .34), "salute", "meh", dict(zu=(550, 900))), (schm, None, "shock", "wow", dict(zu=(550, 1000))),
                         (SO.a + .1, (-250, 1130, .38), "sad", "sad", dict(zu=(600, 900))), (B4 + .05, (-260, 1130, .36), "salute", "happy", dict(zu=(330, 800))), (sieb + .1, None, "thumbs", "joy", dict(zu=(985, 670))), (C4 + .05, (-130, 1150, .50), "hips", "think", dict(zu=(1010, 700))), (sek4 - .05, None, "shock", "wow", dict(zu=(1010, 700), huepf=True)), (hoech + .1, (-130, -600, .50), "up", "wow", dict(zu=(-130, 0))), (W4 + .1, (-900, 1130, .3), None, None), (W4 + .5, (1290, 800, .36), "pointL", "wow", dict(zu=(-200, 600))), (plan, None, "hug", "wow", dict(zu=(-200, 600))),
                         (G4 + .1, (1300, 1130, .42), "pointL", "meh", dict(zu=(600, 900))), (vorerst, None, "think", "think", dict(zu=(600, 900))), (auge - .2, None, "point" if 0 else "sideL", "happy", dict(zu=(10, 800))), (O4 + .02, (150, 1150, .62), "shock", "sad", dict(zu=(540, 1100), huepf=True)), (T - 1.15, "links", "wave", "happy", dict(zu=(900, 600)))],
                     hops=[SO[3] + .28 + .36 * i for i in range(5)], spins=[]),
        sfx=ton("planeten-k2", dazu=[(.02, "whoosh", .25)]))
