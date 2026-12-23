"""heissester-planet: Regie im 3D-Look v2. KELT-9b, der heisseste bekannte Planet. Test: Was uebersteht 4300 Grad?
Helfer zum Wiederverwenden: kelt() (selbst leuchtender Planet, Farbe aus der Temperatur, Blickwinkel Tag/Nacht), dampf(), pegel() (steigende Hitze), spektrum() (Regenbogen mit echten Eisenlinien), saeule(), strahl() (Wasserstrahl), wind() (Gas wird weggeblasen)"""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
sn, cs = math.sin, math.cos
S3.THEMES.update(k_glut=((44, 12, 26), (120, 36, 22), (210, 84, 34), (150, 40, 60), (190, 84, 40)), k_ofen=((58, 18, 40), (140, 52, 30), (235, 120, 40), (170, 50, 80), (220, 110, 50)), k_nacht=((16, 6, 20), (64, 14, 20), (140, 30, 26), (70, 20, 60), (110, 30, 26)), k_sauna=((60, 30, 18), (120, 66, 34), (190, 110, 60), (150, 80, 50), (180, 110, 60)))
_c = {}; GL = (.62, .74, 1.10)     # fluessiges Eisen orangerot faerben (sonst sieht es aus wie Eigelb)
# ------------------------------------------------------------------ Planet
_ST = np.array([(.0, 92, 12, 10), (.18, 150, 24, 10), (.38, 214, 58, 14), (.60, 250, 120, 26), (.80, 255, 186, 74), (1., 255, 232, 160)], np.float32)
def kelt(P, x, y, R, w=25., a=1., schein=1., neig=-10., d=1.):
    """KELT-9b: w = Blickwinkel in Grad (0 = Tagseite, 180 = Nachtseite, 90 = halb). Farbe = Temperatur (2300 bis 4300 Grad), Gasbaender ziehen mit dem Wind"""
    if R < 2 or a < .02: return
    X, Y, z = P.xy(x, y, d); r = R * z; n = int(min(720, max(60, r * 2)) // 8 * 8)
    if ("g", n) not in _c:
        q = (np.arange(n, dtype=np.float32) - n / 2 + .5) / (n / 2 - 1.5); yy, xx = np.meshgrid(q, q, indexing="ij"); rr = xx * xx + yy * yy; zz = np.sqrt(np.clip(1 - rr, 0, 1)); al = np.clip((1 - np.sqrt(rr)) * (n / 2) + .5, 0, 1); _c["g", n] = (xx, yy, zz, al)
    xx, yy, zz, al = _c["g", n]; g = math.radians(neig); X_, Y_ = xx * cs(g) + yy * sn(g), -xx * sn(g) + yy * cs(g); lon = np.arctan2(X_, zz) + math.radians(w); lat = np.arcsin(np.clip(Y_, -1, 1)); c = np.cos(lat) * np.cos(lon + .20)
    T = cv2.GaussianBlur(S3.N1, (0, 0), 1.2) if "T" not in _c else _c["T"]; _c["T"] = T; t = P.t
    def nz(fx, fy, ox, oy): return cv2.remap(T, ((lon * fx + ox) % 420).astype(np.float32), ((lat * fy + oy) % 838).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    w1 = nz(66.8, 130, t * 9, 200); b = nz(66.8, 420, t * 16 + 60 * w1, 90) * .6 + .4 * np.sin(lat * 15 + w1 * 5) * .5 + .2; T_ = .10 + .78 * np.clip(.5 + .56 * c, 0, 1) ** 1.25 + (b - .42) * .24
    T_ -= .22 * (1 - zz) ** 2.2; T_ = np.clip(T_, 0, 1); im = np.stack([np.interp(T_, _ST[:, 0], _ST[:, k]) for k in (3, 2, 1)], -1); im = np.dstack([im * al[..., None], al * 255]); tag = .5 + .5 * cs(math.radians(w))
    if schein: halo(P.img, X, Y, r * (1.75 + .04 * sn(t * 3)), (255, int(70 + 80 * tag), int(26 + 30 * tag)), (.35 + .35 * tag) * schein * a); halo(P.img, X, Y, r * 1.28, (255, int(110 + 90 * tag), 60), (.30 + .35 * tag) * schein * a)
    S3.blit(P.img, S3.Spr(np.clip(im, 0, 255).astype(np.uint8), True), X, Y, r / (n / 2 - 1.5), 0, a)
# ------------------------------------------------------------------ Helfer
def tp(P, name, x, y, s, tint=(1, 1, 1), rot=0., frame=None, foot=False, a=1., sh=.3, fps=30, flip=False):
    q = prop(name); i = int(P.t * fps) % q["n"] if frame is None else int(cl(frame, 0, q["n"] - 1)); sp = q["spr"][i]; X, Y, z = P.xy(x, y); ay = sp.h * .985 if foot else None
    if s < .01 or a < .02: return
    if sh: S = sp.shadow(); S3.blit(P.img, S, X + 16 * s * z, Y + 30 * s * z, s * z * 4, rot, sh * a, None if ay is None else S.w / 2, None if ay is None else (ay + 60) / 4)
    S3.blit(P.img, sp, X, Y, s * z, rot, a, None, ay, -1 if flip else 1, tint=tint)
def weich():
    """weiche Dampfwolke (aus der 3D-Wolke, Kanten verwischt)"""
    if "wo" not in _c: q = prop("wolke")["spr"][0].m[0].astype(np.float32); q = cv2.copyMakeBorder(q, 60, 60, 60, 60, cv2.BORDER_CONSTANT); q = cv2.GaussianBlur(q, (0, 0), 26) * .85 + cv2.GaussianBlur(q, (0, 0), 48) * .35; _c["wo"] = S3.Spr(np.clip(q, 0, 255).astype(np.uint8), True)
    return _c["wo"]
def dampf(P, x, y, t0, n=12, farbe=(.42, .66, 1.05), gr=1., dauer=1.6, seed=1, breit=220, hoch=380, bis=None):
    """aufsteigende Dampfwolken; bis = laufend nachliefern bis zu dieser Zeit"""
    r = np.random.default_rng(seed); sp = weich(); per = dauer * 1.25
    for i in range(n):
        dx, dy, s, v = r.uniform(-1, 1) * breit, -r.uniform(.4, 1) * hoch, r.uniform(.24, .52) * gr, r.uniform(.8, 1.2); e = P.t - t0 - i * (per / n if bis else .03)
        if e < 0: continue
        if bis: k = int(e / per); e -= k * per; st = P.t - e
        if bis and st > bis: continue
        u = e / (dauer * v)
        if 0 < u < 1: X, Y, z = P.xy(x + dx * (.35 + .65 * eout(u)) + 16 * sn(P.t * 2 + i), y + dy * eout(u, 1.6)); S3.blit(P.img, sp, X, Y, s * z * (.30 + .95 * u), 40 * (i % 3 - 1), .80 * ss(0, .12, u) * (1 - u) ** 1.1, tint=farbe)
def glutregen(P, k=1., n=46, seed=4, v=300, y1=1180):
    """Funken steigen auf (Hitze)"""
    r = np.random.default_rng(seed)
    for i in range(n):
        x0, sp, ph, g = r.uniform(0, 1080), r.uniform(.6, 1.4) * v, r.uniform(0, 1500), r.uniform(1.5, 4.5); y = y1 - (P.t * sp + ph) % 1150; a = k * ss(0, 160, y1 - y) * ss(60, 320, y); X, Y, z = P.xy(x0 + 24 * sn(P.t * 1.7 + i), y)
        if a > .05: cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(g * 8 * min(1, a * 1.3)), (90, 190, 255), -1, cv2.LINE_AA, 3); i % 3 == 0 and halo(P.img, X, Y, g * 7, (255, 130, 40), .35 * a)
def ruhig(P, k=.62, y=1120):
    if k > .995: return
    H = P.img.shape[0]; g = 1 - (1 - np.minimum(1, np.array([k + .10, k + .02, k]))[None]) * np.clip((np.arange(y, H) - y) / 260, 0, 1)[:, None]; g = (g * 255).astype(np.uint8)[:, None]; z = P.img[y:H]; z[:] = cv2.multiply(z, np.broadcast_to(g, z.shape), scale=1 / 255)
def linie(P, W_, th, rgb): q = np.array([[P.xy(x, y)[0] * 8, P.xy(x, y)[1] * 8] for x, y in W_], np.int32); cv2.polylines(P.img, [q], False, rgb[::-1], max(1, int(th * P.cam[2])), cv2.LINE_AA, 3)
def saeule(P, x, y0, h, b, k, farbe, a=1.):
    """Glasroehre, die sich mit Glut fuellt (k 0..1)"""
    x0, y1, z = P.xy(x - b / 2, y0); S = int(b * z); Hh = int(h * z)
    if S < 6: return
    n = 2; im = np.zeros((Hh * n + 40, S * n + 40, 4), np.uint8); o = 20; r = S * n // 2; rr = lambda c, i, yo=0: (cv2.rectangle(im, (o + i, o + r + yo), (o + S * n - i, o + Hh * n - r), c, -1), cv2.circle(im, (o + r, o + r + yo), r - i, c, -1, cv2.LINE_AA), cv2.circle(im, (o + r, o + Hh * n - r), r - i, c, -1, cv2.LINE_AA))
    rr((245, 240, 250, 255), 0); rr((58, 26, 44, 255), 9); f = int((Hh * n - 2 * r) * (1 - k))
    if k > .01: rr((*farbe[::-1], 255), 18, f); cv2.line(im, (o + 34, o + r + f), (o + 34, o + Hh * n - r), (*[min(255, c + 70) for c in farbe[::-1]], 255), 12, cv2.LINE_AA)
    S3.blit(P.img, S3.Spr(im), x0 + S / 2, y1 - Hh / 2, 1 / n, 0, a); k > .05 and halo(P.img, x0 + S / 2, y1 - (Hh - 2 * r / n) * k - r / n, S * 2.2, farbe, .5 * a)
def pegel(P, y, a=1.):
    """alles unter y glueht: die Hitze steigt"""
    X, Y, z = P.xy(540, y); H, W = P.img.shape[:2]; xs = np.arange(0, W + 24, 24); top = [(int(x), int(Y + 9 * sn(x * .012 + P.t * 4) + 5 * sn(x * .03 - P.t * 6))) for x in xs]; m = np.zeros((H // 4, W // 4), np.uint8); cv2.fillPoly(m, [np.array([(p[0] // 4, p[1] // 4) for p in top] + [(W // 4, H // 4), (0, H // 4)], np.int32)], 255); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 1.2), (W, H)).astype(np.float32) / 255
    gy = np.clip((np.arange(H, dtype=np.float32) - Y) / 700, 0, 1)[:, None]; f = (m * (.62 - .16 * gy) * a)[..., None]; col = np.stack([lerp(40, 20, gy), lerp(150, 50, gy), lerp(255, 200, gy)], -1); P.img[:] = (P.img * (1 - f) + col * f).astype(np.uint8); cv2.polylines(P.img, [np.array(top, np.int32)], False, (150, 225, 255), 7, cv2.LINE_AA); G = np.zeros((H // 4, W // 4, 3), np.uint8); cv2.polylines(G, [np.array([(p[0] // 4, p[1] // 4) for p in top], np.int32)], False, (40, 120, 220), 9, cv2.LINE_AA); P.img[:] = cv2.add(P.img, cv2.resize(cv2.GaussianBlur(G, (0, 0), 8), (W, H)))
_FE = (404.6, 407.2, 414.4, 426.0, 427.2, 430.8, 432.6, 438.4, 440.5, 495.8, 516.7, 526.9, 532.8, 537.1, 540.6, 543.5)     # Eisenlinien (Fe I) in Nanometern
def spektrum(P, x0, x1, y, h, k, kl):
    """Regenbogen (400-660 nm) mit echten Eisenlinien; k = Breite 0..1, kl = Linien 0..1"""
    n = 900; lam = np.linspace(400, 660, n); g = lambda m, s: np.exp(-((lam - m) / s) ** 2); rgb = np.stack([g(615, 48) + .45 * g(425, 22), g(540, 42) * .95 + .35 * g(590, 25), g(455, 34) + .25 * g(415, 20)], -1); rgb = np.clip(rgb * 255 * 1.05 + 18, 0, 255); im = np.repeat(rgb[None, :, ::-1], 120, 0)
    for i, l in enumerate(_FE): a = cl(kl * len(_FE) - i); f = np.exp(-((lam - l) / 1.05) ** 2) * a * .96; im *= (1 - f)[None, :, None]
    X0, Y, z = P.xy(x0, y); w = (x1 - x0) * z * max(.02, k); m = np.zeros((120, n), np.uint8); cv2.rectangle(m, (18, 0), (n - 19, 119), 255, -1); cv2.rectangle(m, (0, 18), (n - 1, 101), 255, -1); [cv2.circle(m, (a, b), 18, 255, -1, cv2.LINE_AA) for a in (18, n - 19) for b in (18, 101)]
    im = cv2.resize(np.dstack([im, m]).astype(np.uint8), (max(4, int(w)), int(h * z)), interpolation=cv2.INTER_AREA); S3.blit(P.img, S3.Spr(im), X0 + w / 2, Y, 1.)
def strahl(P, a, b, k, t):
    """Wasserstrahl von a nach b (Bogen), k = wie weit"""
    n = 46; W_ = []
    for i in range(int(n * k) + 1): u = i / n; W_.append((lerp(a[0], b[0], u), lerp(a[1], b[1], u) - 150 * u * (1 - u) * 2 + 7 * sn(u * 16 - t * 20) * u))
    if len(W_) < 2: return
    for th, c in ((46, (40, 120, 220)), (32, (90, 180, 250)), (13, (225, 246, 255))): linie(P, W_, th, c)
    r = np.random.default_rng(5)
    for i in range(40):
        u = (t * 1.7 + r.random()) % 1; o = r.uniform(-1, 1) * (16 + 46 * u); q = lerp(a[0], b[0], u), lerp(a[1], b[1], u) - 300 * u * (1 - u) + o
        if u < k: X, Y, z = P.xy(*q); cv2.circle(P.img, (int(X), int(Y)), int(r.uniform(3, 8)), (255, 226, 170), -1, cv2.LINE_AA)
def wind(P, x, y, R, k, n=150, seed=7, laenge=900, col=(255, 150, 70), hoch=1.):
    """Gas wird vom Planeten nach rechts weggeblasen (Schweif)"""
    if k < .02: return
    r = np.random.default_rng(seed); L = np.zeros((P.img.shape[0] // 2, P.img.shape[1] // 2, 3), np.uint8); A = np.zeros_like(L)
    for i in range(int(n * k)):
        b, v, ph, q = r.uniform(-1.35, 1.35), r.uniform(.5, 1.1), r.random(), r.uniform(.6, 1.6); u = (P.t * v * .8 + ph) % 1; yy = sn(b) * R * (1 + .55 * u) * hoch + 14 * sn(u * 9 + i); xx = cs(b) * R * .92 + laenge * u ** 1.15; a = ss(0, .08, u) * (1 - u) ** 1.3 * k; X, Y, z = P.xy(x + xx, y + yy); X2, Y2, _ = P.xy(x + xx - 70 * u - 14, y + sn(b) * R * (1 + .55 * max(0, u - .06)) * hoch + 14 * sn(u * 9 + i)); c = tuple(float(j * a) for j in col[::-1])
        cv2.line(L, (int(X2 * 4), int(Y2 * 4)), (int(X * 4), int(Y * 4)), c, max(1, int(5 * q * (1 - .4 * u))), cv2.LINE_AA, 3); cv2.circle(A, (int(X / 2), int(Y / 2)), int((10 + 34 * u) * q), tuple(j * .16 for j in c), -1)
    G = cv2.add(cv2.add(cv2.GaussianBlur(L, (0, 0), 5), L), cv2.GaussianBlur(A, (0, 0), 13)); P.img[:] = cv2.add(P.img, cv2.resize(G, (P.img.shape[1], P.img.shape[0])))
def wolkenboden(P, u, t):
    """gluehende Wolkendecke bis zum Horizont, faehrt von unten herein (u = 1 draussen, 0 da)"""
    for i, (yy, f) in enumerate(((1090, (.66, .84, 1.12)), (1180, (.52, .70, 1.06)), (1290, (.40, .56, .98)), (1440, (.30, .44, .86)), (1640, (.22, .34, .72)))):
        for q in (-1, 0, 1): tp(P, "wolkenmeer", 540 + 1290 * q + 50 * sn(t * .5 + i * 2), yy + 230 + 6 * sn(t + i) + 950 * u, 1.02, f, sh=0, flip=(i + q) % 2 == 1)
def blasen(P, x, y, b, h, k, seed=2, n=16):
    """kochende Oberflaeche: Blasen wachsen und platzen"""
    r = np.random.default_rng(seed)
    for i in range(n):
        an, q, ph, g = r.uniform(0, 6.28), r.random() ** .5, r.random(), r.uniform(12, 32); u = (P.t * 2.6 + ph) % 1; X, Y, z = P.xy(x + b * q * cs(an), y + h * q * sn(an) - 14 * u); R_ = g * u ** .5 * z * k
        if R_ > 2: cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(R_ * 8), (40, 170, 255), -1, cv2.LINE_AA, 3); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(R_ * 8), (190, 240, 255), 3, cv2.LINE_AA, 3); cv2.circle(P.img, (int((X - R_ * .3) * 8), int((Y - R_ * .35) * 8)), int(R_ * .22 * 8), (255, 255, 255), -1, cv2.LINE_AA, 3)
        e = u * 1.
        if i % 2 == 0: Y2 = Y - (60 + 190 * ph) * e; cv2.circle(P.img, (int(X * 8), int(Y2 * 8)), int(max(1, 7 * (1 - e) * k * z) * 8), (90, 200, 255), -1, cv2.LINE_AA, 3)

def direct(V):
    Z = worte(V); T = V.dur; H, D, E, W, K, A, N, G, U, X_ = (Z[k] for k in ("hook", "da", "eisen", "wolfram", "keramik", "wasser", "nacht", "stern", "wende", "ende"))
    STUFEN = [(E("Bratpfanne") - .2, 20), (E("schmilzt") + .15, 1538), (E("kocht") + .08, 2862)]; STUF_K = [(K("Labor") - .3, 20), (K("Schluss") + .1, 2000), (K("4000") + .15, 4000), (K("Kein") + .5, 4300)]

    def hook(P, t, oxi):
        kf = ss(H("meisten") - .1, H("Sterne") + .5, t); raus = ein((t - H("Was") + .15) / .35)
        for i, (x, y, r, nm) in enumerate(((165, 640, 92, "stern_rot"), (930, 620, 100, "stern_rot"), (300, 1015, 0.01, "stern_rot"), (905, 890, 84, "stern_rot"))):
            s_ = -1 if x < 540 else 1; px = x + s_ * (46 * kf + 420 * raus) + 5 * sn(t * 23 + i) * kf; P.sonne(px, y + 8 * sn(t * 1.6 + i), r * (1 - .14 * kf), nm, lon=146 + 3 * i + t); P.eyes(px, y + 8 * sn(t * 1.6 + i), r * .92, "happy" if t < H("heisser") else "sad", t + i, (-s_, .1))
        glutregen(P, .8)
        R = 235 * (1 + .10 * back((t - H("heisser")) / .4, 2)) - 26 * ss(H("Was") - .2, H("Was") + .2, t); wi = 18 + 7 * sn(t * .5); yk = 760 - 66 * ss(H("Was") - .2, H("Was") + .2, t); kelt(P, 540, yk, R, wi); P.eyes(540, yk + 6, R * .92, "wow" if H("heisser") - .1 < t < H("Was") else "happy", t, (.0, .1)); P.tag("KELT-9b", 540, yk + R + 40, 60, "orange", .35, H("Was") - .3)
        P.word("HEISSER ALS DIE", 540, 292, 118, -9, H("Was") - .35, "gold", 0, maxw=960); P.word("MEISTEN STERNE", 540, 418, 118, -9, H("Was") - .35, "cream", 0, maxw=960)
        for i, (nm, x, y, s_, f) in enumerate((("pfanne_ei", 375, 1045, .34, None), ("birne_alt", 640, 1030, .32, 6), ("keramik", 880, 1035, .30, 0))): P.p(nm, x + 8 * sn(t * 2 + i), y + 12 * sn(t * 3 + i * 2), s_, H("Was") + .10 + .24 * i, None, inn="drop", frame=f, rot=6 * sn(t * 2.4 + i))
        P.word("WAS ÜBERSTEHT DAS?", 540, 330, 128, H("Was") - .02, None, "cream", .022, "pop", maxw=980); oxi()

    def da(P, t, oxi):
        Q = P.teil(D.a, D[1] - .1, None, "links")
        if Q:
            kl = ss(D("Lava") - .35, D("Lava") + .1, t); xk, yk, rk = lerp(600, 830, kl), lerp(760, 400, kl), lerp(330, 118, kl); Q.strahlen(xk, yk, rk * 2.1, (255, 150, 60), 14, .35 * (1 - .4 * kl)); kelt(Q, xk, yk, rk, 12 + 5 * sn(t)); Q.eyes(xk, yk + 6, rk * .9, "happy", t, (-.6 * kl, .4 * kl))
            v = int(4300 * ss(D("Tagseite") + .2, D("4300") + .55, t)); v = v // 10 * 10; Q.tag("TAGSEITE", 540, 252, 54, "orange", D("Tagseite") - .1, D("Lava") - .3); Q.count(f"{v} °C", 540, 396, 190, D("Tagseite") + .2, D("Lava") - .3, "gold")
            if t > D("Lava") - .3:
                e = D("Lava") - .2; h_ = 590; kk = eout((t - e - .15) / .7); k2 = eout((t - e - .3) / .9); gr = back((t - e) / .4, 1.5)
                saeule(Q, 555, 1120, h_ * gr, 92, kk * 1200 / 4300, (255, 90, 40)); saeule(Q, 830, 1120, h_ * gr, 92, k2, (255, 196, 80)); Q.p("vulkan", 290, 1125, .68, e, None, anchor="foot", inn="drop"); Q.tag("Lava", 290, 1090, 52, "rot", D("Lava") + .1); Q.tag("1200 °C", 555, 905, 50, "rot", D("gerade")); Q.tag("4300 °C", 830, 640, 56, "gold", e + .9)
        Q = P.teil(D[1] - .1, None, "rechts", None)
        if Q:
            S_ = [(150, 545, "stern_rot", 62), (345, 520, "stern_rot", 56), (735, 525, "stern_rot", 60), (930, 550, "stern_rot", 54), (140, 745, "stern_rot", 58), (940, 750, "stern_rot", 62), (325, 745, "stern_rot", 50), (755, 750, "stern_orange", 76), (300, 975, "sun", 88), (790, 985, "stern_weiss", 104)]; zw = D("rote"); kp = D("Und", 1)
            for i, (x, y, nm, r) in enumerate(S_):
                t0 = D("meisten") - .15 + .085 * i; k = back((t - t0) / .4, 2)
                if t < t0: continue
                rot_ = nm == "stern_rot"; hop = 24 * abs(sn((t - zw - i * .07) * 9)) * math.exp(-max(0, t - zw - i * .07) * 3) if rot_ and t > zw + i * .07 else 0; f = 1 if rot_ else 1 - .10 * ss(zw, zw + .4, t); rr = r * k * f * (1 - .12 * ss(kp, kp + .4, t) * rot_); Q.sonne(x, y - hop, rr, nm, lon=140 + 2 * i + .5 * t if rot_ else None, a=1 if rot_ else 1 - .78 * ss(zw, zw + .4, t))
                if rot_: Q.eyes(x, y - hop, rr * .95, "happy" if t < kp + .1 else "sad", t + i, (cl((540 - x) / 300, -1, 1), .1))
            if t > kp - .2: k = back((t - kp + .2) / .45, 1.8); Q.strahlen(540, 640, 300 * k, (255, 170, 80), 12, .5); kelt(Q, 540, 660, 118 * k, 14); Q.eyes(540, 664, 108 * k, "happy", t)
            Q.word("7 VON 10", 540, 300, 150, D("kleine") - .1, kp - .3, "rot", .03, "pop"); Q.word("SIE SIND KÜHLER", 540, 300, 118, kp + .05, None, "cream", .025, "pop", maxw=940); Q.tag("Rote Zwerge: höchstens 3600 °C", 540, 408, 46, "rot", D("kühler") - .15); Q.tag("4300 °C", 540, 800, 50, "gold", kp + .25)
            Q.tag("Rote Zwerge", 540, 420, 52, "rot", zw, kp - .3)
        oxi()

    def boden(P, hub=0., d=.6):
        kelt(P, 540, 2010 - hub, 980, 6, 1., .8, d=d); glutregen(P, 1., 60, v=420)
    def eisen(P, t, oxi):
        Q = P.teil(E.a, E[1] - .12, None, "links")
        if Q:
            boden(Q, d=1.); tf = E("Bratpfanne") - .25; Q.word("DER TEST", 540, 420, 170, E("Machen") - .1, tf - .1, "cream", .03, "pop"); pass
            for i, (nm, f, s_) in enumerate((("pfanne_ei", None, .44), ("birne_alt", 4, .34), ("keramik", 0, .36))): Q.p(nm, 230 + 310 * i, 740 + 14 * sn(t * 3 + i), s_, E("Machen") + .02 + .13 * i, tf - .1, inn="pop", frame=f)
            if t > tf:
                e = t - tf; yf = -260 + 960 * back(cl(e / .55), 1.1); ts, tk, td = E("schmilzt"), E("kocht"), E("wird"); wob = 5 * sn(t * 31) * ss(tf + .6, ts, t); weg = 1 - ein((t - E("Dampf") + .2) / .8, 1.6)
                for i in range(9): x = 160 + 95 * i; q = (t * 2.2 + i * .37) % 1; linie(Q, [(x, yf + 160 - 560 * q), (x + 6, yf + 60 - 560 * q)], 7, (255, 170 - i % 3 * 30, 70)) if t < ts else None
                fr = 14 * ss(tf + .75, ts - .1, t) + 24 * ss(ts - .1, tk - .1, t); y_ = yf + 40 * ss(ts, tk, t)
                if t < E("Eisen") - .05: Q.p("pfanne_ei", 540 + wob, y_, .88)
                else: tp(Q, "pfanne", 540 + wob, y_, .88 * (.25 + .75 * weg), frame=fr, a=cl(weg * 2.2), tint=GL); ka = ss(E("Eisen"), tk, t) * weg; Q.halo(500, y_ + 20, 480, (255, 120, 40), .5 * ka)
                if t < E("Eisen") + .5: dampf(Q, 440, y_ - 20, E("Eisen") - .12, 10, (.95, .97, 1.), .7, .8, 3, 120, 200)
                if t > tk - .12: blasen(Q, 500, y_ + 8, 300 * weg, 70 * weg, weg * ss(tk - .12, tk + .15, t), n=20)
                dampf(Q, 500, y_, td + .05, 22, gr=1.35, dauer=1.4, breit=360, hoch=520); dampf(Q, 500, y_, E("Dampf") - .1, 20, (.36, .56, 1.), 1.5, 1.6, 9, 400, 560)
            Q.tag("EISEN", 540, 268 + 30, 60, "blau", E("Eisen") - .1, E("schmilzt") - .15); Q.word("SCHMILZT", 540, 410, 170, E("schmilzt") - .06, E("kocht") - .2, "gold", .02, "pop"); Q.word("KOCHT", 540, 410, 190, E("kocht") - .06, E("wird") - .15, "rot", .02, "pop"); Q.word("DAMPF!", 540, 410, 210, E("Dampf") - .1, None, "cream", .02, "pop")
            ruhig(Q, 1 - .38 * (1 - ss(E[1] - .45, E[1] - .15, t)))
        Q = P.teil(E[1] - .12, E[2] - .15, "rechts", "links")
        if Q: glutregen(Q, .8); Q.halo(740, 640, 440, (255, 110, 40), .45); Q.p("pfanne_rest", 765, 690 + 10 * sn(t * 3), .72, E[1] + .02, None, fps=20, rot=-6 + 3 * sn(t * 9)); dampf(Q, 560, 640, E[1], 12, gr=.7, dauer=1.2, breit=70, hoch=240, bis=E[2] - .6)
        Q = P.teil(E[2] - .15, None, "rechts", None)
        if Q:
            tl = E("Forscher"); te = E("Eisendampf"); kelt(Q, 800, 455, 128, 60 - 8 * sn(t * .6)); Q.eyes(800, 458, 116, "wow" if t > te else "happy", t, (-.7, .5))
            for i in range(14): an = i * .8 + t * .5; q = 165 + 26 * sn(t * 1.3 + i * 2); X, Y, z = Q.xy(800 + q * cs(an), 455 + q * sn(an) * .9); cv2.circle(Q.img, (int(X), int(Y)), 9, (110, 190, 255), -1, cv2.LINE_AA); halo(Q.img, X, Y, 34, (255, 150, 70), .5)
            if t > tl: k = ss(tl, tl + .5, t); Q.trail([(lerp(690, lerp(690, 452, k), u), lerp(520, lerp(520, 838, k), u)) for u in np.linspace(0, 1, 16)], (90, 170, 255), 12, .8)
            Q.p("forscherin_point", 165, 1135, .72, E("Kein") - .1, None, anchor="foot", inn="drop"); Q.p("telescope", 385, 960, .66, E("Witz") - .1, None, inn="drop")
            ks = eout((t - E("fanden") + .15) / .5)
            if ks > 0: spektrum(Q, 560, 1035, 850, 170, ks, cl((t - te + .15) / .8))
            Q.tag("Licht vom Planeten", 797, 735, 40, "dunkel", E("fanden") + .1); Q.tag("EISEN", 850, 985, 66, "blau", te + .15); [Q.p("pfeil", x, 940, .17, te + .3 + .1 * i, None, rot=-90, frame=0, sh=0) for i, x in enumerate((610, 668))]
            Q.tag("KELT-9b", 800, 290, 44, "orange", E("Kein") + .1); Q.word("ECHT!", 300, 400, 150, E("Kein") - .05, None, "gold", .03, "pop")
        if t < E[1] - .2: P.anzeige(STUFEN, "°C")
        oxi()

    def wolfram(P, t, oxi):
        t2 = W("Kein") - .1; Q = P.teil(W.a, t2, None, "links")
        if Q:
            g = ss(W("aus") - .1, W("Glühbirne") + .5, t); Q.strahlen(540, 640, 620, (255, 210, 120), 16, .55 * g); Q.halo(540, 640, 640, (255, 190, 90), .6 * g); Q.p("birne_alt", 540, 745, .96, W.a + .02, None, inn="drop", frame=int(18 * g)); Q.halo(540, 622, 190, (255, 200, 110), .85 * g)
            Q.tag("WOLFRAM", 805, 470, 62, "blau", W("Wolfram") - .05); k = eout((t - W("Wolfram") - .1) / .3); k > 0 and linie(Q, [(770, 512), (lerp(770, 625, k), lerp(512, 602, k))], 8, (255, 255, 255))
        t3 = W("schmilzt") - .02; Q = P.teil(t2, t3, "rechts", "zoom")
        if Q:
            yT = lambda g_: 1105 - 655 * g_ / 3400; ta, tb = W("Metall") - .2, W("aus", 2) + .15; tc, td = W("Doch"), W("3400") + .75; temp = 0 if t < ta else lerp(0, 2500, cl((t - ta) / (tb - ta))) if t < tb else lerp(2500, 3400, ss(tc, td, t)); yp = yT(temp)
            M_ = (("BLEI", 327, 250, "bleisoldat", .30), ("GOLD", 1064, 760, "goldbarren", .40), ("EISEN", 1538, 270, "pfanne", .36), ("WOLFRAM", 3400, 690, "birne_alt", .36)); weg = {}
            for i, (nm, g_, x, r_, s_) in enumerate(M_):
                y = yT(g_); tm = ta + (tb - ta) * g_ / 2500 if g_ < 2500 else td; weg[nm] = tm; e = t - tm; X0, X1 = x - 175, x + 175; k = eout((t - t2 - .05 * i) / .4)
                linie(Q, [(x - 175 * k, y + 4), (x + 175 * k, y + 4)], 14, (250, 244, 255)); linie(Q, [(x - 170 * k, y + 9), (x + 170 * k, y + 9)], 5, (170, 150, 190))
            pegel(Q, yp + 4, ss(t2 - .28, t2 + .05, t) * (1 - ss(t3 - .45, t3 - .03, t)))
            for i, (nm, g_, x, r_, s_) in enumerate(M_):
                y = yT(g_); e = t - weg[nm]; t0 = t2 + .10 + .10 * i; w_ = 1 - ein((e - .5) / .5)
                if nm == "WOLFRAM":
                    f = 20 * ss(ta, td, t) + 18 * ss(td + .1, W("das") + .35, t); g = ss(ta, td, t) * (1 - .72 * ss(td + .25, td + .8, t)); Q.p(r_, x, y - 34, s_, t0, None, frame=int(f), inn="drop"); Q.halo(x, y - 80, 150 + 90 * g, (255, 200, 110), .8 * g); Q.burst(x, y - 80, td + .15, 26, "spark", 260, .7, 3); Q.strahlen(x, y - 80, 300, (255, 210, 120), 12, .5 * g)
                elif nm == "GOLD": e < .12 and Q.p(r_, x, y - 62, s_, t0, None, inn="drop"); e >= .12 and tp(Q, "pfanne", x - 20, y - 24, .36 * w_, frame=lerp(28, 38, cl(e / .4)), tint=(.8, 1.05, 1.1))
                elif nm == "EISEN": tp(Q, r_, x + 16, y - 48 + 24 * ss(0, .5, e), s_ * w_ * back((t - t0) / .4), frame=lerp(0, 38, cl((e + .15) / .55)), tint=GL if e > -.1 else (1, 1, 1))
                else: tp(Q, r_, x, y - 100, s_ * w_ * back((t - t0) / .4), frame=38 * cl((e + .05) / .5))
                dampf(Q, x, y - 10, weg[nm] + .35, 7, gr=.6, dauer=.9, breit=110, hoch=170, seed=i); tx = x + 330 if x < 540 else x - 330
                if nm != "WOLFRAM": Q.tag(f"{nm} {g_} °C", x + (372 if x < 500 else -372), y - 34, 40, "dunkel" if e < 0 else "rot", t0 + .1)
                else: Q.tag("WOLFRAM 3400 °C", 300, y - 34, 42, "blau" if e < 0 else "rot", t0 + .1)
            ruhig(Q, 1 - .40 * ss(t2 - .28, t2 + .05, t) * (1 - ss(t3 - .45, t3 - .03, t))); P.anzeige([(t2 + .1, 20 + int(temp) // 10 * 10 if temp < 3390 else 3400)], "°C")
        Q = P.teil(t3, None, "zoom", None)
        if Q:
            f = lerp(21, 37, ss(t3 + .02, W("das") + .15, t)); g = 1 - .75 * ss(t3 + .3, W("das") + .2, t); glutregen(Q, 1.); Q.strahlen(540, 640, 640, (255, 180, 90), 16, .5 * g); Q.halo(540, 660, 660, (255, 130, 50), .55); tp(Q, "birne_alt", 540, 770, 1.12, frame=f); Q.halo(540, 626, 200, (255, 200, 110), .7 * g); Q.burst(540, 626, t3 + .25, 34, "spark", 420, .9, 4); Q.word("SCHMILZT!", 540, 345, 170, t3 + .1, None, "rot", .02, "pop"); P.anzeige([(0, 3400)], "°C")
        oxi()

    def keramik(P, t, oxi):
        t2 = K("Kein") - .12; Q = P.teil(K.a, t2, None, "links")
        if Q:
            tm = K("4000"); g = ss(K("Labor"), tm, t); f = 14 * ss(K("aus"), K("Schluss"), t) + 10 * ss(K("Schluss"), tm, t) + 14 * ss(tm, tm + .85, t); ze = 5 * sn(t * 34) * ss(K("Schluss"), tm, t) * (t < tm + .3); glutregen(Q, .3 + .7 * g)
            for i in range(7): q = .34 + .50 * ss(K("aus"), tm, t); tp(Q, "feuer", 190 + 117 * i, 1140 + 6 * sn(t * 9 + i), q * (1 + .12 * sn(t * 12 + i * 2)), (.30, 1.0, 1.18), 6 * sn(t * 8 + i), foot=True, sh=0) if t > K("aus") - .2 else None
            Q.halo(540, 700, 560, (255, 130, 40), .6 * g); xk = 540 + ze; Q.p("keramik", xk, 700, .84, K.a + .05, None, inn="drop", frame=int(f)); kf = ein((t - tm + .20) / .60, 2); yk = 372 + 500 * kf + 10 * sn(t * 3) * (1 - kf)
            if t > K("Rekord") - .1: e = (t - K("Rekord") + .1) / .4; tp(Q, "krone", xk + 20 * kf, lerp(-200, yk, back(cl(e), 1.1)), .42 * (1 - ein((t - tm - .6) / .4)), rot=-9 + 40 * kf, frame=int(t * 30) % 60 if kf == 0 else 0)
            Q.p("forscher_talk" if t < tm else "forscher_shock", 140, 1140, .58, K("Labor") - .35, None, anchor="foot", inn="drop"); Q.tag("REKORD-KERAMIK", 540, 975, 58, "blau", K("Keramik") - .05 if False else K("Rekord") + .25, tm - .2); Q.word("SCHLUSS!", 540, 350, 180, tm + .12, None, "rot", .02, "pop"); Q.burst(540, 760, tm + .05, 40, "spark", 480, .9, 3); dampf(Q, 540, 860, tm + .4, 14, gr=1.1, dauer=1.2, breit=300, hoch=360)
        Q = P.teil(t2, None, "rechts", None)
        if Q:
            glutregen(Q, 1.); B = (("pfanne", 230, "EISEN", .46, 40, K("bekannter")), ("birne_alt", 540, "WOLFRAM", .42, 0, K("Stoff")), ("keramik", 850, "KERAMIK", .42, 0, K("bleibt")))
            for i, (nm, x, tx, s_, dy, ts) in enumerate(B):
                linie(Q, [(x - 145, 812), (x + 145, 812)], 16, (250, 244, 255)); Q.halo(x, 740, 220, (255, 130, 50), .5); f = lerp(24, 38, ss(t2, ts + .1, t)); tp(Q, nm, x, {0: 760, 1: 640, 2: 728}[i], s_, frame=int(f), tint=GL if i == 0 else (1, 1, 1)); dampf(Q, x, 770, t2 + .2 * i, 9, gr=.62, dauer=1.2, breit=90, hoch=240, bis=T, seed=i + 3); Q.tag(tx, x, 872, 44, "dunkel", t2 + .1); Q.stempel("WEG", x, 752, ts, None, "rot", 66, -9)
            Q.word("NICHTS BLEIBT FEST", 540, 385, 150, K("bleibt") + .1, None, "cream", .02, "pop", maxw=980); Q.tag("bei normalem Druck", 480, 985, 42, "dunkel", K("bleibt") + .4)
        P.anzeige(STUF_K, "°C"); oxi()

    def wasser(P, t, oxi):
        t2 = A[1] - .15; Q = P.teil(A.a, t2, None, "links")
        if Q:
            kelt(Q, 850, 440, 190, 14); Q.eyes(850, 445, 170, "happy", t, (-.7, .7)); ts = A("Wasser") - .3; k = eout((t - ts) / .35, 2); xs, ys = 698, 800
            W_ = [((1 - u) ** 2 * 474 + 2 * u * (1 - u) * 400 + u * u * 640, (1 - u) ** 2 * 1050 + 2 * u * (1 - u) * 1160 + u * u * 1235) for u in np.linspace(0, 1, 24)]; linie(Q, W_, 60, (176, 160, 132)); linie(Q, W_, 48, (228, 216, 190)); linie(Q, [(a - 6, b - 8) for a, b in W_], 14, (248, 240, 222))
            Q.p("spritze", 603, 855 + 5 * sn(t * 30) * (k > 0), .62, A.a + .05, None, rot=-38, inn="pop")
            if k > 0: strahl(Q, (xs + 12, ys - 22), (815, 575), k, t); dampf(Q, 815, 560, ts + .22, 16, (1., 1., 1.), .95, .9, 2, 210, 240, bis=t2 + .3)
        Q = P.teil(t2, None, "rechts", None)
        if Q:
            tr = A("zerreisst"); tz = A("Wasser", 2) ; za = ss(tr - .1, tz, t); ab = eout((t - tz) / .7, 2); zi = 9 * za * (1 - ab); sh = t > tr - .15; glutregen(Q, .5 + .5 * za); r = np.random.default_rng(3)
            for i in range(7):     # kleine Molekuele dahinter, sie zerfallen auch
                x, y = ((130, 420), (930, 440), (110, 900), (970, 880), (80, 640), (1000, 660), (300, 1090))[i]; q = eout((t - tz - .03 * i) / .8, 2); y += 12 * sn(t * 1.7 + i); s_ = .17; w = i * 1.1 + t * .4; m = "shock" if t > tz - .1 else "froh"
                for j, an in ((1, w - .91), (2, w + .91)): d_ = 64 + 190 * q; tp(Q, f"atom_h_{m}", x + d_ * cs(an), y + d_ * sn(an), s_ * .72, sh=0, frame=0, a=1 - .5 * q)
                tp(Q, f"atom_o_{m}", x, y, s_, sh=0, frame=0, a=1 - .3 * q)
            ox_, oy_ = 540 + zi * sn(t * 47), 640 + zi * cs(t * 39) - 40 * ab; f = "shock" if sh else "froh"; k = back((t - t2) / .45, 1.4); an = math.radians(52)
            for s_ in (-1, 1): d_ = 268 + 30 * za + 170 * ab; hx, hy = ox_ + s_ * d_ * sn(an) * 1.0, oy_ + d_ * cs(an) + 30 * ab; ab < .1 and linie(Q, [(ox_, oy_), (hx, hy)], 44 - 26 * za, (255, 236, 200)); tp(Q, f"atom_h_{f}", hx, hy, .50 * k, rot=s_ * 26 * ab); Q.tag("H", hx, hy - 165 * 1, 60, "weiss", tz + .5 + .1 * (s_ > 0))
            tp(Q, f"atom_o_{f}", ox_, oy_, .72 * k); Q.tag("O", ox_ + 235, oy_ - 90, 60, "rot", tz + .45); Q.burst(540, 720, tz, 44, "spark", 560, .9, 6); Q.tag("H2O", 540, 345, 66, "blau", t2 + .1, tr - .1); Q.word("ZERRISSEN!", 540, 305, 170, tz + .02, None, "gold", .02, "pop", maxw=960)
        oxi()

    def nacht(P, t, oxi):
        t2 = N[1] - .12; Q = P.teil(N.a, t2, None, "links")
        if Q:
            u = ss(N("ab") - .25, N("Nachtseite") + .55, t); w = 180 * u; xs = 540 - 760 * sn(math.radians(w) * .5 + .0) - 120; hv = cs(math.radians(w)); xs = 540 - 620 * sn(math.radians(w)) if False else lerp(-190, 540, ss(.15, .95, u)); Q.halo(xs, 670, 700 * (1 - .35 * u), (170, 200, 255), .75)
            if u < .96: Q.sonne(xs, 670, 190, "stern_blau")
            kelt(Q, 540, 735, 262, w, 1., .9 - .3 * u); Q.eyes(540, 740, 240, "happy" if t < N("Nachtseite") else "sleep" if False else "happy", t, (0, .1)) if u < .35 else None
            if u > .75:     # Zipfelschatten: schmaler heller Rand vom Stern dahinter
                X, Y, z = Q.xy(540, 735); L = np.zeros((480, 270, 3), np.uint8); cv2.circle(L, (int(X / 4), int(Y / 4)), int(264 * z / 4), (255, 214, 170), 2, cv2.LINE_AA); Q.img[:] = cv2.add(Q.img, cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (Q.img.shape[1], Q.img.shape[0])))
            Q.tag("NACHTSEITE", 540, 262, 62, "lila", N("Nachtseite") - .05); Q.word("ÜBER 2000 °C", 540, 390, 122, N("Auch") - .05, None, "cream", .025, "pop")
            tf = N("deine") - .15
            if t > tf: tp(Q, "pfanne", 560, lerp(-200, 810, back(cl((t - tf) / .4), 1.1)), .80, frame=lerp(6, 34, ss(N("deine") + .15, N("schmelzen") + .3, t)), tint=GL); Q.halo(520, 780, 420, (255, 110, 40), .45 * ss(N("Pfanne"), N("schmelzen"), t)); dampf(Q, 520, 830, N("schmelzen") + .1, 12, gr=.9, dauer=1., breit=260, hoch=260)
        Q = P.teil(t2, None, "rechts", None)
        if Q: glutregen(Q, .8); kelt(Q, 800, 470, 210, 172, 1., .9); Q.eyes(800, 475, 190, "happy", t, (-.6, .7)); Q.p("nachttisch", 830, 1140, .58, t2 + .05, None, anchor="foot", inn="drop"); Q.p("wecker", 830, 815, .34, t2 + .2, None, inn="drop", rot=7 * sn(t * 40) * (t > t2 + .6), frame=10)
        oxi()

    def stern(P, t, oxi):
        t2 = G("Himmel") - .02; Q = P.teil(G.a, t2, None, "links")
        if Q:
            k = back((t - G.a - .05) / .5, 1.3); pu = 1 + .012 * sn(t * 7); Q.halo(380, 690, 620, (150, 190, 255), .7); Q.sonne(380, 690, 236 * k * pu, "stern_blau"); Q.eyes(380, 696, 205 * k, "wow" if t < G("Viel") else "happy", t, (.7, .5))
            an = t * 2.1 + 2.6; px, py = 380 + 400 * cs(an), 640 + 105 * sn(an)
            Q.tag("SCHULD!", 380, 330, 76, "rot", G("Schuld") - .02, G("Viel") - .15, -5) if False else Q.word("SCHULDIG!", 540, 318, 140, G("Schuld") - .03, G("Viel") - .15, "rot", .025, "pop")
            ts = G("heisser") - .35
            if t > ts: q = back((t - ts) / .4, 1.6); Q.sonne(835, 760, 106 * q, "sun"); Q.eyes(835, 764, 98 * q, "sad", t, (-.8, -.2))
            Q.tag("sein Stern", 380, 955, 54, "blau", G("Stern") - .1); Q.tag("Sonne", 835, 905, 50, "orange", ts + .1); Q.word("10'000 °C", 350, 365, 118, G("Viel") - .05, None, "eis", .02, "pop", maxw=560); Q.word("5500 °C", 835, 590, 84, ts + .15, None, "gold", .02, "pop", maxw=380); Q.tag("ca.", 0, -400, 10)
            kelt(Q, 905, 430 - 6 * sn(t * 2), 44, 40) if t < ts - .1 else None
        Q = P.teil(t2, None, "rechts", None)
        if Q:
            ts = t2 - .22; k = eout((t - ts) / .65, 3); ys = lerp(1750, 800, k); Q.halo(540, ys, 900, (150, 190, 255), .75 * k); Q.sonne(540, ys, 455, "stern_blau")
            xw, yw = 540, 330; Q.p("wolkenmeer", 540, 1330, .86, None, sh=0) if False else None
            wolkenboden(P.fixed, max(1 - eout((t - t2 + .25) / .5), ein((t - G.z + .34) / .32, 2)), t)
            kd = back((t - t2 + .1) / .4, 2); X, Y, z = Q.xy(330, 285); t > t2 - .1 and (cv2.circle(Q.img, (int(X), int(Y)), int(24 * max(0, kd)), (255, 255, 255), 3, cv2.LINE_AA), halo(Q.img, X, Y, 26 * kd, (255, 170, 40), .7), cv2.circle(Q.img, (int(X * 8), int(Y * 8)), int(6.5 * 8 * kd), (120, 226, 255), -1, cv2.LINE_AA, 3)); Q.tag("die Sonne bei uns", 645, 285, 48, "orange", t2); t > t2 + .3 and linie(Q, [(356, 285), (384, 285)], 6, (255, 255, 255))
            Q.dim(90, 990, 690, G("70-mal") - .15, None); Q.tag("70-mal so breit", 540, 830, 100, "dunkel", G("70-mal") - .05); ruhig(Q, 1 - .30 * ss(t2 - .2, t2 + .2, t) * (1 - ss(G.z - .34, G.z - .04, t)))
        oxi()

    def wende(P, t, oxi):
        t2 = U[1] - .12; Q = P.teil(U.a, t2, None, "links")
        if Q:
            kd = ss(U("Und", 2) - .1, U("davon") + .2, t); kr = ss(U("riesige") - .3, U("riesige") + .3, t); Q.halo(-120, 690, 760, (160, 200, 255), .8); Q.sonne(-330, 690, 480, "stern_blau"); R = 235 * (1 - .10 * kd) + 6 * sn(t * 24) * kd; xk = 430; wind(Q, xk, 690, R, .22 + .78 * kd, 190); kelt(Q, xk, 690, R, -48); Q.eyes(xk, 696, R * .9, "sad" if t > U("Und", 2) - .1 else "wow" if t < U("Er") else "happy", t, (.3, 0))
            Q.word("UND ER SELBST?", 540, 320, 122, U("Planet") - .1, U("Er") - .2, "cream", .025, "pop", maxw=900)
            if U("Er") < t < t2: q = back((t - U("riesige") + .1) / .4, 2) * (1 - kd); t > U("riesige") - .1 and q > .1 and (Q.planet("earth", 830, 500, 11 * q, lon=10), linie(Q, [(830, 522), (830, 560)], 6, (255, 255, 255)))
            Q.tag("Erde", 830, 600, 48, "blau", U("riesige"), U("Und", 2) - .2); Q.word("GASKUGEL", 540, 330, 160, U("Gaskugel") - .1, U("Und", 2) - .15, "gold", .025, "pop"); Q.word("DAMPFT DAVON!", 560, 330, 136, U("dampft") - .06, None, "rot", .02, "pop", maxw=940)
        Q = P.teil(t2, None, "rechts", None)
        if Q:
            te = U("So") - .20; kelt(Q, 230, 440, 128, -40); Q.eyes(230, 444, 116, "sad", t, (.6, .5)); wind(Q, 230, 440, 128, .45, 110, laenge=170); ld = te + .30; e = t - ld; wi = -11 * (1 - ss(t2, t2 + .1, 0)) if e < 0 else -11 * math.exp(-e * 3.2) * cs(e * 9); q = math.radians(wi); cx, cy = 610, 985
            Q.p("wippe_fuss", cx, 1140, .80, None, anchor="foot"); b = 300; ax, ay = cx - b * cs(q), cy - b * sn(q); bx, by = cx + b * cs(q), cy + b * sn(q); tp(Q, "wippe_brett", cx, cy, .80, rot=wi)
            ga = ss(U("Sekunde") - .3, U("10'000") + .5, t); sp = weich()
            for i, (dx, dy, s_) in enumerate(((0, -70, .62), (-88, -58, .48), (90, -56, .48), (-42, -140, .46), (48, -146, .44), (0, -206, .34))): k = back((ga * 7 - i) / 1.2, 1.6) if ga * 7 > i else 0; X, Y, z = Q.xy(ax + dx + 5 * sn(t * 2 + i), ay + dy + 5 * sn(t * 2.6 + i * 2)); k > .02 and S3.blit(Q.img, sp, X, Y, s_ * k * z, 0, .97, tint=(.46, .70, 1.08))
            for i in range(5):      # jede Sekunde ein Schub Gas
                u = (t - t2 - .1 - i * .9) / .8; X, Y, z = Q.xy(lerp(300, ax, cl(u)), lerp(480, ay - 120, cl(u)) - 160 * cl(u) * (1 - cl(u))); 0 < u < 1 and S3.blit(Q.img, sp, X, Y, .30 * z * (1 - .3 * u), 0, .9 * ss(0, .15, u) * (1 - ss(.85, 1, u)), tint=(.46, .70, 1.08))
            if t > te: a = cl((t - te) / .30); Q.p("eiffelturm", bx, lerp(300, by - 14, a * a) , .40, None, anchor="foot", rot=wi * .6)
            Q.burst(bx, by - 10, ld, 24, "spark", 300, .7, 4); v = int(10000 * ss(U("mindestens"), U("10'000") + .5, t)); v = v // 100 * 100; Q.p("stoppuhr", 480, 325, .27, U("Sekunde") - .1, None); Q.tag("pro Sekunde", 725, 320, 54, "orange", U("Sekunde")); vt = f"{v // 1000}'{v % 1000:03d}" if v >= 1000 else str(v); Q.count(f"mind. {vt} t", 712, 465, 100, U("mindestens") - .05, None, "gold", maxw=640)
            Q.tag("Eiffelturm", bx - 30, 1100, 42, "blau", ld + .15); Q.tag("Gas", ax - 10, 1100, 46, "orange", U("Gas") - .1)
        oxi()

    def ende(P, t, oxi):
        t2, t3 = X_[1] - .12, X_[2] + .12; Q = P.teil(X_.a, t2, None, "links")
        if Q:
            ta, tv = X_("bläht"), X_("verschluckt"); u = ss(ta - .1, tv + .55, t); R = lerp(130, 820, u ** 1.35); xs = lerp(300, 200, u); f = ss(ta, ta + .8, t); px = 835; kp = 1 - ein((t - tv - .12) / .35); Q.halo(xs, 660, R * 1.8, (int(lerp(170, 255, f)), int(lerp(200, 90, f)), int(lerp(255, 50, f))), .6)
            kp > 0 and (kelt(Q, px + 5 * sn(t * 37) * f, 660, 84 * kp, -60), Q.eyes(px + 5 * sn(t * 37) * f, 662, 78 * kp, "wow" if t > ta else "happy", t, (-1, 0)))
            f < 1 and Q.sonne(xs, 660, R, "stern_blau"); f > .01 and Q.sonne(xs, 660, R, "stern_rot", lon=150, a=f); Q.eyes(lerp(xs, 330, u), 660, min(R, 330) * .9, "happy" if t < tv else "wow" if t < tv + .55 else "happy", t, (.8, 0)); Q.tag("in ferner Zukunft", 540, 285, 50, "dunkel", X_("Irgendwann") - .05); Q.word("GLUCK!", 690, 440, 170, tv + .42, None, "cream", .03, "pop", maxw=600); ruhig(Q, .66)
        Q = P.teil(t2, t3, "rechts", "links")
        if Q:
            glutregen(Q, .7); I_ = (("pfanne", 170, 470, .32, 0, X_("Was") + .28), ("birne_alt", 415, 465, .31, 14, X_("übersteht")), ("keramik", 660, 470, .29, 0, X_("diese")), ("wasser", 895, 470, .24, 0, X_("Hitze")))
            for i, (nm, x, y, s_, f, ts) in enumerate(I_):
                y += 6 * sn(t * 2 + i)
                if nm == "wasser": [tp(Q, "atom_h_froh", x + q * 74, y + 58, s_ * .72, frame=0) for q in (-1, 1)]; tp(Q, "atom_o_froh", x, y - 12, s_, frame=0)
                else: Q.p(nm, x, y, s_, None, frame=f)
                Q.p("kreuz", x + 52, y + 62, .24, ts, None)
            tn = X_("Nicht"); tp_ = X_("Planet") + .12; k = 1 + .06 * sn(t * 5) * (t > tn); Q.strahlen(540, 800, 520, (255, 160, 70), 14, .5 * ss(tn - .4, tn, t)); kp = 1 - .30 * ss(tp_, tp_ + .5, t); k *= kp; wind(Q, 540, 800, 185 * k, ss(tn, tp_ + .3, t), 190, laenge=620); kelt(Q, 540, 800, 185 * k, 20); Q.eyes(540, 806, 168 * k, "wow" if t < tp_ else "sad", t, (0, -.4)); Q.p("kreuz", 650, 910, .46, tp_ + .05, None); Q.burst(650, 910, tp_ + .05, 40, "spark", 520, .9, 8); Q.word("NICHTS?", 540, 285, 0.1, 999); Q.word("NICHT EINMAL ER", 540, 290, 132, tn - .05, None, "cream", .025, "pop", maxw=940)
        Q = P.teil(t3, None, "rechts", None)
        if Q:
            H_, W_ = Q.img.shape[:2]; X, Y, z = Q.xy(190, 760); sp = prop("sauna")["spr"][0]; s_ = 1.35; x0 = int(max(0, X - sp.w * s_ * z / 2)); x1 = int(min(W_, X + sp.w * s_ * z / 2)); y1 = int(Y + sp.h * s_ * z / 2) - 6
            if y1 < H_ and x1 > x0: Q.img[max(0, y1):, x0:x1] = (34, 72, 120)
            S3.blit(Q.img, sp, X, Y, s_ * z, 0, 1.); ya = max(0, y1 - 130)
            if y1 > ya and x1 > x0 and ya < H_: yb = min(H_, y1 + 6); f = np.clip((np.arange(ya, yb) - ya) / 130, 0, 1)[:, None, None]; Q.img[ya:yb, x0:x1] = (Q.img[ya:yb, x0:x1] * (1 - f) + np.array((34, 72, 120)) * f).astype(np.uint8)
            dampf(Q, 860, 1000, t3 - .8, 16, (1., 1., 1.), 1.0, 2.0, 4, 240, 560, bis=T + 1); dampf(Q, 420, 1150, t3 - 1.2, 10, (1., 1., 1.), .9, 2.4, 6, 380, 420, bis=T + 1); Q.tag("80 °C", 800, 420, 92, "gruen", X_("Sauna") - .1); ruhig(Q, .60)
        oxi()

    L_ = "links"; R_ = "rechts"
    return dict(
        mood="suspense", counter=None, theme=dict(hook="space", da="dusk", eisen="k_glut", wolfram="deep", keramik="k_ofen", wasser="teal", nacht="k_nacht", stern="cold", wende="rose", ende="space"),
        trans=dict(da="zoom", eisen="left", wolfram="right", keramik="left", wasser="right", nacht="left", stern="right", wende="left", ende="right"),
        scenes=dict(hook=hook, da=da, eisen=eisen, wolfram=wolfram, keramik=keramik, wasser=wasser, nacht=nacht, stern=stern, wende=wende, ende=ende),
        cam=[(0, (0, 0, 1.0)), (H("heisser"), (0, -10, 1.05), .4), (H("Was") - .2, (0, 0, 1.0), .4), (D.a, (0, 0, 1.0), .01), (D("4300"), (0, 0, 1.05), 1.), (D("Lava") - .3, (0, 0, 1.0), .4), (E.a, (0, 0, 1.0), .01), (E("Dampf"), (0, -10, 1.05), .6), (E[1] - .2, (0, 0, 1.0), .3), (W.a, (0, 0, 1.0), .01), (W("Glühbirne"), (0, -40, 1.10), 1.), (W("Kein") - .3, (0, 0, 1.0), .3), (K.a, (0, 0, 1.0), .01), (K("4000"), (0, 0, 1.05), .7), (K("Kein") - .3, (0, 0, 1.0), .3), (A.a, (0, 0, 1.0), .01), (A("zerreisst"), (0, 0, 1.05), .8), (A("einzelne"), (0, 0, 1.0), .4), (N.a, (0, 0, 1.0), .01), (G.a, (0, 0, 1.0), .01), (U.a, (0, 0, 1.0), .01), (U("dampft"), (30, 0, 1.05), .6), (U[1] - .3, (0, 0, 1.0), .3), (X_.a, (0, 0, 1.0), .01), (X_("Nicht"), (0, 0, 1.0), .1), (X_("Planet"), (0, 0, 1.05), .5), (X_[2] - .3, (0, 0, 1.0), .2)],
        shake=[(H("heisser"), 9), (D("4300") + .55, 12), (E("Bratpfanne") + .1, 9), (E("Dampf"), 12), (W("3400") + .8, 12), (K("4000") + .05, 14), (K("bekannter") + .05, 7), (K("Stoff") + .05, 7), (K("bleibt") + .05, 7), (A("Wasser", 2), 14), (N("deine") + .2, 7), (G("Stern"), 8), (U("dampft"), 8), (U("So") + .10, 14), (X_("verschluckt") + .3, 16), (X_("Planet") + .12, 14)],
        rumble=[(E("schmilzt"), E("Dampf") + .4, 3), (W("Doch"), W("3400") + .8, 4), (K("Schluss"), K("4000"), 5), (X_("bläht"), X_("verschluckt"), 4)], blur=[], warp=[(.05, .5)], flash=[(W("3400") + .8, .10), (A("Wasser", 2), .08)],
        oxi=oxi_plan(V, [(H.a, L_, "wave", "happy", dict(zu=(540, 760))), (H("heisser"), None, "shock", "wow", dict(zu=(540, 740), huepf=True)), (H("Was") - .1, (130, 1165, .36), "think", "think", dict(zu=(540, 900))),
                         (D.a, (180, 1165, .50), "point", "wow", dict(zu=(620, 700))), (D("4300") + .4, None, "shock", "wow", dict(zu=(620, 700), huepf=True)), (D("Lava") - .3, (110, 1165, .34), "side", "think", dict(zu=(300, 1000))), (D[1] - .1, (540, 1165, .34), "up", "joy", dict(zu=(540, 600))), (D("rote"), None, "point", "happy", dict(zu=(300, 560))), (D("Und"), None, "thumbs", "wow", dict(zu=(540, 640), huepf=True)),
                         (E.a, (170, 1165, .46), "hold", "joy", dict(zu=(540, 720))), (E("schmilzt"), None, "shock", "wow", dict(zu=(540, 720), huepf=True)), (E("wird"), None, "sad", "sad", dict(zu=(540, 700))), (E[1] - .26, (330, 1185, .82), "shock", "sad", dict(zu=(740, 640), huepf=True)), (E[2] - .1, (575, 1165, .28), "side", "happy", dict(zu=(790, 850))), (E("Eisendampf"), None, "up", "wow", dict(zu=(790, 850), huepf=True)),
                         (W.a, (175, 1165, .48), "point", "joy", dict(zu=(540, 640))), (W("Kein") - .1, (950, 1165, .34), "pointL", "think", dict(zu=(600, 900))), (W("Doch"), None, "up", "wow", dict(zu=(690, 420))), (W("schmilzt"), None, "shock", "wow", dict(zu=(690, 420), huepf=True)),
                         (K.a, (930, 1165, .46), "pointL", "joy", dict(zu=(540, 640))), (K("Schluss"), None, "shock", "wow", dict(zu=(540, 700), huepf=True)), (K("Kein") - .1, (965, 1165, .30), "shrug", "sad", dict(zu=(540, 700))),
                         (A[0] - .26, (330, 1185, .82), "point", "joy", dict(zu=(850, 520), huepf=True)), (A[1] - .1, (540, 1165, .30), "shock", "wow", dict(zu=(540, 640))), (A("einzelne"), None, "sad", "sad", dict(zu=(540, 640))),
                         (N.a, (170, 1165, .44), "point", "happy", dict(zu=(540, 650))), (N("Auch"), None, "shock", "wow", dict(zu=(540, 700), huepf=True)), (N[1] - .26, (330, 1185, .82), "shrug", "wow", dict(zu=(760, 520), huepf=True)),
                         (G.a, (620, 1165, .34), "pointL", "meh", dict(zu=(380, 640))), (G("Viel"), None, "shock", "wow", dict(zu=(380, 640))), (G("und") - .1, (150, 1165, .36), "up", "wow", dict(zu=(540, 700))), (G("70-mal"), None, "shock", "wow", dict(zu=(540, 700), huepf=True)),
                         (U.a, (900, 1165, .46), "pointL", "think", dict(zu=(430, 690))), (U("Gaskugel"), None, "up", "wow", dict(zu=(430, 690), huepf=True)), (U("dampft"), None, "wave", "sad", dict(zu=(430, 690))), (U[1] - .1, (120, 1165, .33), "think", "think", dict(zu=(560, 700))), (U("So") + .1, None, "shock", "wow", dict(zu=(890, 800), huepf=True)),
                         (X_.a, (930, 1165, .42), "sideL", "think", dict(zu=(300, 660))), (X_("verschluckt"), None, "shock", "wow", dict(zu=(700, 660), huepf=True)), (X_[1] - .1, (150, 1165, .42), "think", "think", dict(zu=(540, 600))), (X_("Nicht"), None, "shrug", "sad", dict(zu=(540, 800))), (X_[2] - .26, (400, 1185, .86), "up", "joy", dict(zu=(700, 640), huepf=True))],
                     hops=[], spins=[], props=[["feuerwehrhelm", A.a - .1, A[1] - .1], ["schlafmuetze", N[1] - .3, G.a + .02], ["saunahut", X_[2] - .35, T + 1]]),
        sfx=ton("heissester-planet", dazu=[(.02, "whoosh", .30)]))
