"""wasser-im-helm (EVA-23, Luca Parmitano, 16.7.2013): wahre Geschichte im 3D-Look, 22.12.2026.
Zum Wiederverwenden: helm(P, x, y, s, l) = Helm mit steigendem Wasser (l = 0..1), seil(), rohr() mit fliessendem Wasser, funk() mit Stoerung, tropf()."""
import math, cv2, numpy as np, bausteine, ablaeufe
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
sn, cs, pi = math.sin, math.cos, math.pi

def helm(P, x, y, s, l, t0=None, t1=None, rot=0., name="helm_wasser", ventil=False, **k):
    """l = Wasserstand 0..1 (vorn: .35 Ohren, .65 Augen, 1 Nase); das Wasser schwappt leicht weiter"""
    n = 58 if name == "helm_wasser" else 46; f = cl(l * n / n + .022 * sn(P.t * 4.2) * (.3 + l), 0, 1) * n
    P.p(name, x, y, s, t0, t1, rot=rot + 1.6 * sn(P.t * 1.7), frame=f, **k)
    if name == "helm_seite" and not ventil:      # rotes Ventil grau, bis es wichtig wird
        X, Y, z = P.xy(x + 125 * s, y - 34 * s); R = int(105 * s * z); H, W = P.img.shape[:2]; y0, y1, x0, x1 = max(0, int(Y) - R), min(H, int(Y) + R), max(0, int(X) - R), min(W, int(X) + R)
        if y1 > y0 and x1 > x0: q = P.img[y0:y1, x0:x1].astype(np.float32); m = np.clip((q[..., 2] - np.maximum(q[..., 1], q[..., 0]) - 60) / 40, 0, 1); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5))), (0, 0), 2)[..., None]; g = q.max(2, keepdims=True) * .72 * np.array((1.06, 1., .95), np.float32); P.img[y0:y1, x0:x1] = np.clip(q * (1 - m) + g * m, 0, 255).astype(np.uint8)
def weg(pts, n=60):
    """glatte Kurve durch Punkte, gleichmaessig verteilt"""
    q = [pts[0]] + list(pts) + [pts[-1]]; R = []
    for i in range(1, len(q) - 2):
        a, b, c, d = (np.array(q[j], float) for j in (i - 1, i, i + 1, i + 2))
        for u in np.linspace(0, 1, 16, endpoint=False): R.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    R = np.array(R + [np.array(pts[-1], float)]); L = np.r_[0, np.cumsum(np.hypot(*np.diff(R, axis=0).T))]; g = np.linspace(0, L[-1], n); return np.stack([np.interp(g, L, R[:, 0]), np.interp(g, L, R[:, 1])], 1)
def linie(P, W_, th, rgb, dy=0.):
    q = np.array([[P.xy(x, y + dy)[0] * 8, P.xy(x, y + dy)[1] * 8] for x, y in W_], np.int32)
    if len(q) > 1: cv2.polylines(P.img, [q], False, rgb[::-1], max(1, int(th * P.cam[2])), cv2.LINE_AA, 3)
def seil(P, W_, th=15, tempo=0.):
    """gedrehtes Seil"""
    linie(P, W_, th + 7, (70, 34, 14)); linie(P, W_, th, (255, 138, 44)); linie(P, W_, th * .34, (255, 204, 140), -th * .22); L = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(W_), axis=0).T))]; off = (P.t * tempo) % 34
    for d in np.arange(off, L[-1], 34): i = min(len(W_) - 2, int(np.searchsorted(L, d))); a, b = np.array(W_[max(0, i - 1)]), np.array(W_[i + 1]); v = (b - a) / (np.hypot(*(b - a)) + 1e-6); n = np.array([-v[1], v[0]]); c = np.array(W_[i]); linie(P, [c - n * th * .42 - v * 7, c + n * th * .42 + v * 7], 4, (176, 74, 14))
def rohr(P, W_, th, voll=(70, 170, 255), k=1., a_=1., leer=(62, 72, 104), tempo=.35, punkte=9):
    """durchsichtiges Rohr; k = bis wohin es gefuellt ist, dazu fliessende Lichtpunkte"""
    linie(P, W_, th + 12, (206, 216, 236)); linie(P, W_, th, leer); n = int(len(W_) * cl(k))
    if n > 1: linie(P, W_[:n], th - 4, voll); [P.halo(*W_[int(((P.t * tempo + i / punkte) % 1) * (n - 1))], th * 1.1, (225, 245, 255), .75) for i in range(punkte)]
    linie(P, W_, max(3, th * .16), (240, 248, 255), -th * .27)
def boden(P, y):
    """glaenzender Boden: alles ueber der Linie y spiegelt sich dunkel darunter"""
    k = int(P.xy(540, y)[1]); H, W = P.img.shape[:2]
    if 60 < k < H - 4: n = min(H - k, k); m = P.img[k - n:k][::-1].astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), 5); g = np.linspace(.62, .16, n)[:, None, None]; P.img[k:k + n] = np.clip(m * g + np.array((52, 30, 18)) * (1 - g), 0, 255).astype(np.uint8)
def kegel(P, x, y, L, grad, breit, a, col=(255, 236, 180)):
    """weicher Lichtkegel einer Helmlampe (grad = Richtung, breit = halber Oeffnungswinkel)"""
    X, Y, z = P.xy(x, y); L *= z; q = .25; H, W = P.img.shape[:2]; w, h = int(W * q), int(H * q); m = np.zeros((h, w), np.float32); g, b = math.radians(grad), math.radians(breit)
    A = [(X, Y)] + [(X + L * cs(g + b * k), Y + L * sn(g + b * k)) for k in np.linspace(-1, 1, 9)]; cv2.fillPoly(m, [np.array([[px * q * 8, py * q * 8] for px, py in A], np.int32)], 1., cv2.LINE_AA, 3)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); d = np.hypot(xx - X * q, yy - Y * q) / (L * q); m = cv2.GaussianBlur(m, (0, 0), 5) * np.clip(1 - d, 0, 1) ** 1.3 * a; m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    P.img[:] = np.clip(P.img + m * np.array(col[::-1], np.float32), 0, 255).astype(np.uint8)
def flasche_wasser(P, name, x, y, s, f):
    """kraeftiges Blau hinter einer durchsichtigen Flasche, genau bis zum Wasserspiegel des Bildes f"""
    X, Y, z = P.xy(x, y); S_ = prop(name)["spr"]; L = lambda i, v: (lambda im: (S3.blit(im, S_[i], X, Y, s * z), im)[1])(np.full(P.img.shape, v, P.img.dtype)); b, w = L(int(f), 0), L(int(f), 255); al = 1 - (w[..., 1].astype(np.float32) - b[..., 1]) / 255
    d = np.abs(b.astype(np.int16) - L(0, 0)).sum(2) > 24; m = d.sum(1) > .5 * np.maximum(1, (al > .05).sum(1)); k = np.flatnonzero(m & (al.max(1) > .05))
    if len(k): m = cv2.GaussianBlur((al > .04).astype(np.float32), (0, 0), 1.5) ; m[:k[0]] = 0; m = cv2.erode(m, np.ones((9, 9)))[..., None] * .80; P.img[:] = (P.img * (1 - m) + np.array((255, 128, 26), np.float32) * m).astype(np.uint8)
def tropf(P, x, y0, y1, n=3, per=.62, s=.34):
    for i in range(n):
        u = (P.t / per + i) % n / n; q = u * n * per
        if q < per * 1.6: y = y0 + 1500 * q * q * .55; P.p("tropfen", x, y, s * min(1, q * 8), rot=0, sh=0) if y < y1 else P.burst(x, y1, P.t - (q - math.sqrt((y1 - y0) / 825)), 9, "spark", 120, .35, 3 + i, col=((255, 210, 140), (255, 240, 220)))
def funk(P, x, y, x2, y2, gut, col=(255, 220, 140)):
    """Funkwellen von A nach B; gut = 1 klar ... 0 zerhackt"""
    r = np.random.default_rng(int(P.t * 16))
    for i in range(5):
        u = (P.t * .8 + i / 5) % 1; X, Y = lerp(x, x2, u), lerp(y, y2, u); w = math.atan2(y2 - y, x2 - x); R = 34 + 56 * u; A = np.linspace(-.7, .7, 12); pts = [(X + R * cs(w + a) + (1 - gut) * r.normal(0, 17), Y + R * sn(w + a) + (1 - gut) * r.normal(0, 17)) for a in A]
        if gut > .5 or r.random() < .55: P.trail(pts if gut > .5 else pts[:int(r.integers(4, 12))], col if gut > .5 else (80, 90, 255), 12, sn(pi * u) * (.95 if gut > .5 else .8))
def pfeil(P, x, y, x2, y2, t0, col=(90, 210, 255), th=15): P.pfeil(x, y, x2, y2, th, col, 1., t0) if P.t > t0 else None

def direct(V):
    Z = worte(V); T = V.dur
    def erde(P, y, R, lon=12, sun=(-36, 30), **k): P.planet("earth", 540, y, R, lon=lon + P.t * 1.6, lat=30, sun=sun, glow=(110, 170, 255), **k)

    # ------------------------------------------------ Hook: Helm fuellt sich, Kamera faehrt zurueck, woher?
    def hook(P, t, oxi):
        h = Z["hook"]; mi, wo = h("Mitten") - .12, h("woher"); e1 = h[1] - .12
        x, y, s = track([(0, (560, 765, 1.12)), (mi, (560, 640, .34), .75), (e1, (560, 775, .92), .5, "back")], t); fig = ss(mi + .30, mi + .42, t) * (1 - ss(e1 + .02, e1 + .10, t)); k = ss(mi, mi + .8, t) * (1 - ss(e1, e1 + .5, t)); wasser = track([(0, (.30,)), (.05, (.80,), 1.9), (e1, (.62,), .3), (wo, (.86,), 1.4)], t)[0]
        erde(P, 1960 - 560 * k, 760); P.halo(x, y, 620 * s + 120, (80, 160, 255), .5)
        if k > .02:     # winzig im grossen Nichts
            seil(P, weg([(x + 40, y + 230), (x + 190, y + 330), (x + 330, y + 120), (1180, y + 190)]), 9 * k + 1); P.word("MITTEN IM ALL", 540, 262, 128, mi + .15, e1 - .2, "eis", .03)
        P.word("FAST ERTRUNKEN", 540, 262, 124, -.60, mi - .05, "cream", .02, shine=.5)
        if fig < 1: helm(P, x, y, s, wasser, sh=.35)
        if fig > 0: P.p("astronaut_shock", x, y + 155, 1.02 * s / .34, None, a=fig, rot=7 * sn(t * 1.7), sh=.3); P.p("wasserkugel", x, y - 27, .0001, None)
        for i, (dx, dy, sx, sy) in enumerate(((-470, -60, -330, -40), (450, -250, 316, -170), (470, 180, 330, 120))):
            q = wo - .1 + i * .20
            if t > q: P.halo(x + dx, y + dy, 120, (90, 190, 255), .6); w = 14 * sn(t * 6 + i); pfeil(P, x + dx * .98 + w, y + dy, x + sx * .98 + w, y + sy, q); P.word("?", x + dx * (.86 if i == 0 else .90), y + dy - 118, 150, q, None, "gold", 0, "pop", wave=10)
        P.word("WOHER?", 540, 262, 170, wo - .08, None, "gold", .03); P.burst(x, y, h("Wasser"), 26, "spark", 520, .7, 4, col=((255, 200, 110), (255, 245, 225)))
        oxi()

    # ------------------------------------------------ Ort: Raumstation, dann das Wasser am Hinterkopf
    def ort_(P, t, oxi):
        h = Z["ort"]; lu, dr, st, mn, hk, ns = h("Luca"), h("draussen"), h("Raumstation"), h("44"), h("Hinterkopf"), h("nass")
        Q = P.teil(h.a, h[1] - .1, None, "links")
        if Q:
            erde(Q, 1720, 800, 20); q = eout((t - h.a) / 3.6, 2); ix, iy = 560 + 60 * (1 - q), 596 - 10 * q; Q.p("iss", ix, iy, 1.22 + .06 * q, None, sh=0, fps=12); ax, ay = track([(0, (ix + 90, iy + 70, .0)), (lu - .35, (640, 905, .56), .8, "out")], t)[:2]; s = track([(0, (.05,)), (lu - .35, (.56,), .8, "out")], t)[0]
            if s > .08: seil(Q, weg([(ix + 40, iy + 60), (ix - 60, iy + 190), (ax - 150, ay - 60), (ax - 20, ay + 30)]), 8); Q.p("astronaut_float", ax, ay + 8 * sn(t * 2), s, None, sh=.25); Q.p("schluessel", ax + 118, ay - 40, .001, None)
            Q.word("JULI 2013", 540, 262, 160, h("Juli") - .1, None, "gold", .03); Q.tag("Luca Parmitano", 700, 1085, 46, "orange", h("Parmitano") - .15, None); Q.burst(ax, ay - 90, dr, 12, "star", 230, .6, 6, size=.55); Q.halo(ix, iy, 420, (255, 230, 170), .35 * math.exp(-max(0, t - st) * 3) * (t > st))
        Q = P.teil(h[1] - .1, None, "rechts")
        if Q:
            wa = track([(0, (.0,)), (hk - .35, (.62,), 1.5), (h[2], (1.,), 1.8)], t)[0]; z = track([(0, (1.12,)), (hk - .1, (1.26,), .9)], t)[0]; pl = 125 * ss(h[2] - .35, h[2] + .15, t); hx, hy = 560 + pl, 780; Q.halo(hx, hy, 640, (90, 170, 255), .35); helm(Q, hx, hy, z, wa, name="helm_seite")
            Q.p("stoppuhr", 190, 400, .52 * (1 + .03 * sn(t * 19) * (t < mn + .9)), h[1] + .05, inn="drop", frame=int(44 * ss(h[1], mn + .75, t))); Q.count(f"{int(44 * ss(h[1], mn + .75, t))}", 420, 262, 190, h[1] + .05, h[2] - .1); Q.label("Minuten", 755, 278, 78, (255, 236, 210), h("Minuten") - .1, h[2] - .1)
            Q.halo(hx + 130 * z, hy - 60, 210, (70, 190, 255), .75 * ss(hk - .1, hk + .2, t) * (.75 + .25 * sn(t * 8))); pfeil(Q, 1010 + .3 * pl, 470 - .5 * pl, hx + 178 * z - .15 * pl, hy - 118 - .3 * pl, hk - .1); Q.tag("nass!", 930, 420, 58, "blau", ns - .1, h[2] - .1, rot=5)
        oxi()

    # ------------------------------------------------ Spur 1: Trinkbeutel; der Pegel steigt weiter
    def spur1(P, t, oxi):
        h = Z["spur1"]; tb, do, me = h("Trinkbeutel"), h("Doch"), h("mehr"); q = ss(do - .25, do + .2, t); f = h.z - .95
        P.halo(lerp(540, 270, q), 690, 460, (255, 190, 120), .4); aus = 1 - ss(do - .27, do + .18, t); r = max(prop("trinkbeutel")["spr"][0].w, prop("trinkbeutel")["spr"][0].h) * 1.02
        if t >= do - .27 and aus > .01: P.strahlen(540, 705, r, (150, 160, 255), 14, .5 * aus, 14); P.halo(540, 705, r * .85, (150, 160, 255), .8 * aus)      # Strahlen weich ausblenden
        P.silhouette("trinkbeutel", 540, 705, 1.02, t_auf=tb - .12) if t < do - .27 else P.p("trinkbeutel", lerp(540, 262, q), 705 + 10 * sn(t * 2) * q, lerp(1.02, .74, q), None, rot=-6 * q + 3 * sn(t * 2.2) * q)
        if tb < t < do + .1: [P.p("tropfen", 540 + 118 + 26 * i + 60 * ((t * .8 + i * .33) % 1), 470 - 130 * ((t * .8 + i * .33) % 1), .22, sh=0, a=1 - (t * .8 + i * .33) % 1) for i in range(3)]
        R = P.teil(do - .05, None, "rechts")
        if R:
            l = track([(0, (.14,)), (do + .1, (.52,), .8), (h("immer") - .25, (.74,), 1.)], t)[0]; R.halo(720, 700, 470, (80, 170, 255), .45); helm(R, 725, 735, .78, l); y0 = 980
            R.p("shaft", 1030, 740, .001, None); [pfeil(R, 1015, y0 - 150 * i - 40 * ((t * 1.4) % 1), 1015, y0 - 95 - 150 * i - 40 * ((t * 1.4) % 1), do + .25 + .3 * i) for i in range(3)]
        P.spur(1, "Der Trinkbeutel?", h.a + .25, h.z + 1, falsch=f, sx=300, unten=1000); oxi()

    # ------------------------------------------------ Spur 2: Schweiss
    def spur2(P, t, oxi):
        h = Z["spur2"]; sw, ab, vi, o = h("Schweiss"), h("Aber"), h("viel"), h[1]; q = ss(ab - .2, ab + .25, t); x = lerp(540, 235, q)
        P.halo(x, 760, 420, (255, 170, 120), .4); P.p("sportler_sprint", x, 1080, lerp(1.10, .80, q), h("Verdacht") - .1, anchor="foot", inn="drop"); P.wind(520, 1000, 7, 1700, .35 * (1 - .5 * q), richtung=-1)
        for i in range(9):
            u = (t * 1.25 + i / 9) % 1
            if t > sw - .3: P.p("tropfen", x - 60 - 260 * u * (1 - .45 * q) + 40 * sn(i * 2.1), 560 + 60 * sn(i * 1.7) - 150 * u + 330 * u * u, (.17 + .05 * (i % 3)) * min(1, u * 8), rot=60 + 40 * u, sh=0, a=1 - ss(.75, 1, u))
        k = eout((t - ab + .1) / 1.1) if t > ab - .1 else 0
        if k > 0: X, Y = 730, 700; P.halo(X, Y, 480 * k, (80, 180, 255), .55); P.p("wasserkugel", X, Y + 10 * sn(t * 2), 1.12 * k + .05 * math.exp(-max(0, t - vi) * 5) * (t > vi), None, sh=.3); P.word("SO VIEL?", X - 15, Y + 10, 118, vi - .35, o - .15, "cream", .03, "pop", maxw=430); P.burst(X, Y, ab + .35, 26, "spark", 470, .7, 8, col=((255, 200, 110), (255, 245, 225)))
        P.spur(2, "Schweiss?", h.a + .25, h.z + 1, falsch=h("keiner") + .1, sx=740, unten=900); oxi()

    # ------------------------------------------------ Kleben: Erde gegen All, Gelee, Handschuh gegen Scheibe
    def kleben(P, t, oxi):
        h = Z["kleben"]; tr, ni, es, kl, ge, un, wi, gn = h("tropft"), h("nicht"), h("Es"), h("klebt"), h("Gelee"), h("Und"), h("wegwischen"), h("nicht", 2)
        Q = P.teil(h.a, es - .1, None, "oben")
        if Q:
            Q.trail([(552 + 26 * cs(i), 250 + i * 88) for i in range(9)], (255, 240, 225), 7, .8); Q.tag("Erde", 275, 300, 58, "gruen", h.a + .02, None); Q.tag("Weltall", 805, 300, 58, "lila", h("All") - .12, None)
            Q.p("wasserhahn", 250, 560, .66, None); tropf(Q, 338, 668, 1080); Q.p("putzeimer", 338, 1110, .001, None); linie(Q, [(150, 1092), (500, 1092)], 12, (90, 190, 255)); linie(Q, [(190, 1089), (460, 1089)], 4, (210, 240, 255))
            k = .10 + .90 * eout((t - tr + .5) / 1.5) if t > tr - .5 else .10; Q.p("wasserhahn", 790, 560, .66, None); Q.halo(878, 745, 330 * k, (90, 190, 255), .6); Q.p("wasserkugel", 878, 655 + 140 * k + 3 * sn(t * 5), .62 * k, None, rot=6 * sn(t * 4), sh=.25); Q.word("KLEBT!", 815, 1050, 110, ni - .1, None, "eis", .03, "pop")
        Q = P.teil(es - .1, un - .06, "unten", "links")
        if Q:
            Q.halo(600, 680, 600, (90, 180, 255), .4); helm(Q, 590, 760, 1.16, track([(0, (.55,)), (es, (1.,), 1.2)], t)[0], name="helm_seite"); pfeil(Q, 1010, 440, 765, 640, kl - .1); Q.p("gelee", 270, 960, .72, h("wie") - .08, inn="drop"); Q.halo(270, 950, 260, (255, 110, 150), .5 * ss(ge - .2, ge, t)); Q.tag("wie Gelee", 300, 300, 58, "rot", ge - .25, None, rot=-4)
        Q = P.teil(un - .06, None, "rechts")
        if Q:
            hx, hy = 650, 770; d = (t - wi) / .42; b = abs(sn(pi * d)) if t > wi else 1; e = d % 1; n = int(d); gx = hx - 400 - 230 * (b if t > wi else 1 + max(0, (wi - t)) * 2)
            helm(Q, hx + (5 * sn(t * 70) * math.exp(-e * 6) if t > wi else 0), hy, 1.12, .52); Q.p("glove", gx + 60, hy + 40, .92, None, rot=-8, sh=.35)
            if t > wi: [(Q.burst(hx - 235, hy + 20, wi + .42 * i, 14, "spark", 260, .4, 20 + i), Q.trail([(hx - 235 + (40 + 150 * min(1, (t - wi - .42 * i) * 3)) * .35 * cs(a), hy + 10 + (40 + 150 * min(1, (t - wi - .42 * i) * 3)) * sn(a)) for a in np.linspace(0, 6.3, 26)], (255, 235, 200), 6, max(0, 1 - (t - wi - .42 * i) * 3))) for i in range(max(0, n - 1), min(n + 1, 4))]
            Q.word("GEHT NICHT!", 540, 262, 146, gn - .25, None, "rot", .025, "pop")
        oxi()

    # ------------------------------------------------ Blind: Ohren, Augen, Sonne weg, Funk stockt, Nase
    def blind(P, t, oxi):
        h = Z["blind"]; oh, au, da, so, ut, fu, stk, na = h("Ohren"), h("Augen"), h("Dann"), h("Sonne"), h("unter"), h("Funk"), h("stockt"), h("Nase"); w2 = h[1]
        Q = P.teil(h.a, da - .06, None, "links")
        if Q:
            l = track([(0, (.24,)), (h("kriecht"), (.46,), oh - h("kriecht")), (oh + .12, (.92,), au - oh + .02)], t)[0]; z = 1.13 + .06 * ss(oh, au + .4, t); hx, hy = 570, 755; Q.halo(hx, hy, 660, (80, 170, 255), .45); helm(Q, hx, hy, z, l)
            Q.tag("Ohren", 175, 470, 60, "blau", oh - .12, None, rot=-4); pfeil(Q, 190, 530, hx - 172 * z, hy - 62, oh - .05); Q.tag("Augen", 900, 420, 60, "blau", au - .12, None, rot=4); pfeil(Q, 880, 485, hx + 84 * z, hy - 100, au - .05); Q.burst(hx, hy - 70, au, 24, "spark", 470, .7, 5, col=((255, 200, 110), (255, 245, 225)))
        Q = P.teil(da - .06, w2 - .08, "rechts", "zoom")
        if Q:
            k = ss(so - .5, ut + .25, t); n = ss(ut - .3, ut + .35, t); sx, sy = 770, lerp(500, 1010, k); Q.halo(sx, sy, 620, (255, 170, 80), .9 * (1 - n)); Q.sonne(sx, sy, 118 * (1 - .25 * k), a=1.) if sy < 985 else None
            erde(Q, 1690, 800, 30, sun=(lerp(-10, 96, k), lerp(40, 10, k))); Q.trail([(540 + 806 * cs(a), 1690 + 806 * sn(a)) for a in np.linspace(-1.95, -.75, 30)], (90, 170, 255), 9, (1 - n) * .9)
            Q.p("iss", 300, 420, .62, None, sh=0, fps=12, a=1); ax, ay = 520, 800; Q.p("astronaut_leine_nass", ax, ay + 8 * sn(t * 2), .62, None, sh=.2); P.extrem("dunkel", .55 * n)
            Q.halo(ax + 150, ay - 60, 170, (255, 240, 180), .7 * n); kegel(Q, ax + 175, ay - 75, 430, 4, 17, .55 * n)
            if t > ut: funk(Q, 360, 500, ax + 70, ay - 130, 1. if t < stk - .1 else 0.); Q.blase("Luca, hörst du …" if t < stk - .12 else "Lu… krrz … du", 700, 380, 52, h("Der") - .1, None, -1)
        Q = P.teil(w2 - .08, None, "zoom")
        if Q:
            l = track([(0, (.90,)), (w2 + .1, (1.,), na + .15 - w2)], t)[0]; z = 1.14 + .10 * ss(w2, na + .5, t); hx, hy = 540, 770; Q.halo(hx, hy, 640, (60, 130, 230), .35); helm(Q, hx, hy, z, l); P.extrem("dunkel", .42 + .05 * sn(t * 5)); [Q.halo(hx + s * 295 * z, hy - 195 * z, 210, (255, 236, 170), .75) for s in (-1, 1)]
            u = ((t - w2) * 1.6) % 1; Q.trail([(hx + (120 + 420 * u) * cs(a), hy - 40 + (120 + 420 * u) * sn(a)) for a in np.linspace(0, 6.3, 40)], (90, 80, 255), 10, .7 * (1 - u)); Q.word("NASE", 540, 262, 170, na - .12, None, "rot", .03, "pop"); pfeil(Q, 850, 960, hx + 24, hy - 48, na - .1, (90, 90, 255))
        oxi()

    # ------------------------------------------------ Leine: blind zurueck, letzter Ausweg Ventil
    def leine(P, t, oxi):
        h = Z["leine"]; fo, si, zu, w2, ve, oe, lo, ra = h("folgt"), h("Sicherungsleine"), h("zurück"), h[1], h("Ventil"), h("öffnen"), h("Loch"), h("Raumanzug")
        Q = P.teil(h.a, w2 - .1, None, "links")
        if Q:
            k = ss(h.a, w2, t); ax = lerp(330, 500, k); ay = 735 + 10 * sn(t * 2.3); s = lerp(.42, .74, ss(si - .4, zu + .3, t)); lx, ly = lerp(1120, 900, ss(si - .4, zu + .3, t)), lerp(560, 560, k); Q.halo(lx, ly, 420, (255, 180, 90), .6 * ss(si - .5, zu, t)); Q.p("schleuse_aussen", lx, ly, s, None, sh=.2)
            fr = (t * 30) % 60; p_ = sn(2 * pi * fr / 60); h1, h2 = (ax + .98 * 244 * (.311 - .20 * p_), ay + .98 * 244 * (.80 + .05 * p_)), (ax + .98 * 244 * (.81 + .155 * p_), ay + .98 * 244 * .630)
            m_ = lambda u: (lerp(ax + 76, ax + 194, u), lerp(ay + 194, ay + 150, u)); W_ = weg([(-80, ay + 236), (ax - 200, ay + 222), m_(0), m_(1), (ax + 285, ay + 85), (lx - 60 * s / .74, ly + 40)], 90); Q.p("astronaut_leine_nass", ax, ay, .98, None, sh=.3, frame=int(fr)); vor = P.img.copy(); seil(Q, W_, 15, 0)
            for hh in (h1, h2): X, Y, z_ = Q.xy(*hh); m = np.zeros(P.img.shape[:2], np.float32); cv2.circle(m, (int(X), int(Y)), int(30 * z_), 1., -1, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]; P.img[:] = (P.img * (1 - m) + vor * m).astype(np.uint8)
            P.extrem("dunkel", .50); Q.halo(ax + 240, ay - 90, 260, (255, 240, 180), .75); kegel(Q, ax + 255, ay - 95, 520, -6, 18, .50); Q.halo(lx - 40, ly, 260, (255, 180, 90), .55 * ss(si - .2, zu, t))
            u = (t * 1.1) % 1; g = W_[int(u * 89)]; Q.halo(g[0], g[1], 60, (255, 220, 160), .9 * ss(si - .1, si + .2, t)); Q.word("FAST BLIND", 540, 262, 146, h("Fast") - .1, si - .2, "cream", .03); Q.tag("Sicherungsleine", 330, 1010, 52, "orange", si - .1, None, rot=-2)
        Q = P.teil(w2 - .1, None, "rechts")
        if Q:
            z = track([(0, (1.08,)), (ve - .1, (1.22,), .5)], t)[0]; hx, hy = 520, 775; vx, vy = hx + 106 * z, hy - 34 * z; auf = ss(lo - .12, lo + .05, t); Q.halo(hx, hy, 620, (255, 110, 90), .28 + .1 * sn(t * 6)); helm(Q, hx + 5 * sn(t * 80) * auf, hy, z, .92, name="helm_seite", ventil=True); Q.halo(vx + 10, vy, 170, (255, 60, 40), (.65 + .35 * sn(t * 11)) * ss(ve - .1, ve + .1, t))
            Q.word("PLAN B", 540, 262, 180, h("letzter") - .1, lo - .2, "cream", .03); pfeil(Q, 955, 480, vx + 62, vy - 34, ve - .05, (80, 90, 255)); Q.tag("Ventil", 910, 425, 60, "rot", ve - .1, None, rot=4)
            Q.tag("nur im Notfall!", 800, 1090, 52, "gold", oe - .1, None, rot=-3)
            if auf > 0:
                r = np.random.default_rng(5)
                for i in range(34): u = ((t - lo) * 1.9 + i / 34) % 1; b = r.uniform(-.30, .34) + .10; L = 620 * u * r.uniform(.6, 1.1); X, Y = vx + 34 + L * cs(b), vy + L * sn(b); (t - lo) * 1.9 > i / 34 and (Q.trail([(X - 46 * cs(b), Y - 46 * sn(b)), (X - 20 * cs(b), Y - 20 * sn(b)), (X, Y)], (255, 235, 205), 8, .4 * (1 - u)) if i % 3 else Q.p("tropfen", X, Y, .20 * (1 - .4 * u), rot=-90, sh=0, a=.5 * (1 - u)))
                Q.word("EIN LOCH?!", 540, 262, 160, lo - .05, None, "rot", .025, "pop")
        oxi()

    # ------------------------------------------------ Rettung: Schleuse, Helm ab, 1,5 Liter
    def rettung(P, t, oxi):
        h = Z["rettung"]; sch, hi, he, ab, w2, li, wa, pe, vo = h("schafft"), h("hinein"), h("Helm"), h("ab"), h[1], h("1,5"), h("Wasser"), h("PET"), h("voll")
        Q = P.teil(h.a, w2 - .08, None, "oben")
        if Q:
            hb = he - .02; Q.p("schleuse_innen", 540, 700, 1.13, None, frame=29 * ss(hi - .35, hi + .28, t), sh=0); boden(Q, 1395); fx, fs = track([(0, (540, .10)), (h.a + .15, (470, .92), hi - h.a - .2, "out")], t); fy = lerp(630, 1130, ss(h.a + .1, hi, t))
            if t < hb: Q.p("astronaut_float", fx, fy, fs, None, anchor="foot", sh=.3)
            else:
                u = t - hb; Q.p("astronaut_nass", 470, 1130, .98 * (1 + .07 * math.exp(-u * 8)), None, anchor="foot", sh=.35); Q.p("raumhelm", 470 + 330 * eout(u / 1.4), 640 - 330 * eout(u / 1.2) + 20 * sn(t * 2), .66, None, rot=120 * eout(u / 1.5), sh=.3); Q.burst(470, 690, hb, 34, "spark", 520, .8, 9, col=((255, 200, 110), (255, 245, 225)))
                r = np.random.default_rng(8)
                for i in range(13): a, d, g = r.uniform(-2.9, .2), r.uniform(160, 460), r.uniform(.07, .24); q = eout(u / 1.1, 2); Q.p("wasserkugel", 470 + d * cs(a) * q, 720 + d * .85 * sn(a) * q + 8 * sn(t * 2 + i), g * min(1, u * 6), None, phase=i * .3, sh=.2)
            Q.p("frau_cheer", 850, 1130, .80, hi + .05, anchor="foot", inn="drop"); Q.tag("Luke zu", 250, 300, 50, "gruen", hi + .12, None, rot=-4); Q.word("HELM AB!", 580, 262, 1, 99, None)
        Q = P.teil(w2 - .08, None, "unten")
        if Q:
            f = 39 * track([(0, (.02,)), (li - .1, (.55,), wa - li + .2), (pe - .15, (1.,), vo - pe + .15)], t)[0]; bx, by = 700, 715; Q.halo(bx, by, 560, (90, 180, 255), .5); Q.burst(bx, by, vo, 30, "star", 480, .9, 7, size=.8); flasche_wasser(Q, "petflasche_offen", bx, by, .94, f); Q.p("petflasche_offen", bx, by, .94, None, frame=f, sh=.4); Q.p("raumhelm", 250, 480 + 12 * sn(t * 1.8), .78, None, rot=62 + 4 * sn(t * 2), sh=.35)
            for i in range(8):
                u = (t * .75 + i / 8) % 1; X = lerp(335, bx, u); Y = 470 - 240 * sn(pi * min(1, u * .86)) + 20; t < vo + .1 and Q.p("wasserkugel", X, Y - 20, .13 * (1 - .35 * u) * min(1, u * 9), None, phase=i * .2, sh=.15, a=1 - ss(.9, 1, u))
            Q.word("1,5 LITER", 300, 812, 112, li - .1, None, "gold", .03, "pop", maxw=470); Q.label("bis zu", 235, 712, 58, (255, 236, 210), h("bis") - .1, None); dk = vo + .18; t > dk - .3 and Q.p("flaschendeckel", bx, by - 361 - 260 * (1 - eout((t - dk + .3) / .3)), .92, None, sh=.2)
        oxi()

    # ------------------------------------------------ Loesung: Kuehlanzug, Trommel, Wasser in der Atemluft
    def loesung(P, t, oxi):
        h = Z["loesung"]; ku, an, wz, lc, vs, kw, lf, at = h("Kühlung"), h("Anzugs"), h("Winzige"), h("Löcher"), h("verstopft"), h("Kühlwasser"), h("lief"), h("Atemluft")
        Q = P.teil(h.a, wz - .08, None, "links")
        if Q:
            Q.silhouette("kuehlanzug", 540, 735, .90, t_auf=ku); Q.word("?", 540, 262, 190, h.a + .02, ku - .15, "gold", 0, "pop", wave=12); Q.word("KÜHLUNG", 540, 262, 170, ku - .05, None, "eis", .03)
            if t > ku: Q.halo(540, 830, 330, (60, 160, 255), .55 * (.7 + .3 * sn(t * 9))); [Q.halo(540 + 78 * sn(t * 3 + i * 1.3), 660 + (t * 260 + i * 62) % 430, 34, (190, 230, 255), .9) for i in range(7)]; Q.tag("Wasser-Schläuche", 760, 1075, 46, "blau", an - .15, None, rot=-2); pfeil(Q, 880, 1020, 655, 850, an - .1)
        Q = P.teil(wz - .08, kw - .08, "rechts", "zoom")
        if Q:
            x, y, z = 540, 735, track([(0, (.80,)), (wz, (.90,), 1.2)], t)[0]; Q.halo(x, y, 640, (120, 160, 255), .4); Q.p("siebtrommel", x, y, z, None, sh=.4); n = 0
            for r_, m_ in ((.30, 6), (.56, 12), (.82, 18)):
                for i in range(m_):
                    a = 2 * pi * i / m_ + .2 * r_; hx, hy = x + 400 * z * r_ * cs(a), y - 400 * z * .97 * r_ * sn(a) + 14 * z; ti = lc - .15 + .021 * ((n * 23) % 36); n += 1; u = (t - ti) / .26
                    if t < ti + .2: v = (t * 1.5 + n * .37) % 1; Q.p("tropfen", hx, hy + 12 + 74 * v * v, .115 * min(1, v * 6), rot=0, sh=0, a=1 - v)
                    if u > 0: q = eout(cl(u)); j = 420 * (1 - q); Q.p("kruemel", hx + j * cs(a + .5), hy - j * sn(a + .5), .215 * z / .9, None, frame=int(n * 23 + 50 * (1 - q)) % 60, sh=.4)
            Q.tag("Wasserabscheider", 540, 1120, 48, "blau", wz - .05, lc + 9)
            Q.word("VERSTOPFT!", 540, 262, 150, vs - .15, None, "rot", .025, "pop")
        Q = P.teil(kw - .08, None, "zoom")
        if Q:
            A = weg([(-60, 960), (120, 960), (250, 900)]); B = weg([(330, 800), (420, 610), (560, 640), (640, 800), (800, 860), (935, 760), (905, 610), (800, 560)], 110); k = ss(lf - .1, at + .1, t); Q.halo(300, 860, 330, (90, 180, 255), .5); rohr(Q, A, 46, k=1., tempo=.9, punkte=5); rohr(Q, B, 46, k=k, tempo=.45)
            for i in range(9): u = (t * .42 + i / 9) % 1; q = B[int(u * 109)]; u > k and Q.halo(q[0], q[1], 34, (235, 245, 255), .85)
            Q.p("siebtrommel", 300, 850, .38, None, sh=.4); [Q.p("kruemel", 300 + 152 * r_ * cs(2 * pi * i / m_ + .2 * r_), 855 - 148 * r_ * sn(2 * pi * i / m_ + .2 * r_), .10, None, frame=(i * 7) % 60, sh=.2) for r_, m_ in ((.30, 6), (.56, 12), (.82, 18)) for i in range(m_)]; helm(Q, 700, 455, .62, ss(at - .35, h.z, t) * .95, name="helm_seite"); Q.halo(800, 440, 170, (70, 190, 255), .8 * ss(at - .2, at + .1, t))
            Q.tag("Kühlwasser", 250, 1065, 50, "blau", kw - .02, None); Q.tag("Atemluft", 770, 965, 50, "weiss", h("in") - .05, None)
        oxi()

    # ------------------------------------------------ Woche: 7 Tage vorher, der Trinkbeutel vor Gericht
    def woche(P, t, oxi):
        h = Z["woche"]; sc, wo, vh, he, ns, su, ag, tb = h("Schon"), h("Woche"), h("vorher"), h("Helm"), h("nass"), h("Schuld"), h("angeblich"), h("Trinkbeutel")
        Q = P.teil(h.a, su - .08, None, "links")
        if Q:
            q = ss(vh - .1, vh + .3, t); Q.halo(540, 700, 560, (255, 170, 200), .35); Q.p("kalender", lerp(540, 250, q), lerp(700, 640, q), lerp(1.28, .74, q), h.a + .05, rot=4 * sn(t * 2), inn="drop"); n = min(7, int((t - sc) / .14)) if t > sc else 0
            for i in range(n): u = t - sc - .14 * i; u < 1.1 and Q.tag(f"{16 - i}. Juli", lerp(540, 250, q) + 520 * u * (1 if i % 2 else -1), 690 - 380 * u + 900 * u * u, 46, "weiss", None, None, rot=260 * u * (1 if i % 2 else -1), a=1 - ss(.7, 1.1, u))
            Q.word("7 TAGE VORHER", 540, 262, 132, wo - .15, None, "gold", .02)
            R = Q if t > vh - .1 else None
            if R: x = lerp(1350, 700, eout((t - vh + .1) / .45)); R.halo(x, 745, 460, (80, 170, 255), .45); helm(R, x, 745, .92, .20 + .42 * ss(he - .2, ns + .2, t)); R.tag("nass!", 900, 430, 60, "blau", ns - .1, None, rot=5); R.burst(x, 720, ns, 22, "spark", 420, .6, 6, col=((255, 200, 110), (255, 245, 225)))
        Q = P.teil(su - .08, None, "rechts")
        if Q:
            un = tb + .22; fr = ss(un, un + .15, t); bx, by = 400, 700 - 30 * back((t - un) / .35) * (t > un); Q.halo(bx, by, 480, (255, 210, 130), .4 + .3 * fr); Q.p("trinkbeutel", bx, by, .92, None, rot=(3 * sn(t * 9) if not fr else 6 * sn(t * 11)), sh=.35); Q.eyes(bx, by + 60, 150, "happy" if fr else "sad", t, (0, 0)); Q.p("anklagebank", bx, 990, .86, None, sh=.4); Q.p("richter_point", 850, 1150, .92, None, anchor="foot", flip=True, sh=.35)
            Q.stempel("SCHULDIG!", 560, 330, su + .12, un - .15, "rot", 100, -7); Q.stempel("UNSCHULDIG!", 540, 330, un, None, "gruen", 100, -5); Q.burst(bx, by, un, 40, "confetti", 620, 1.1, 11)
        oxi()

    # ------------------------------------------------ Ende: der Schnorchel
    def ende(P, t, oxi):
        h = Z["ende"]; dn, ei, sn_, o = h("danach"), h("Einen"), h("Schnorchel"), h[1]; x = track([(0, (540,)), (o - .3, (745,), .5)], t)[0]; auf = sn_ - .08
        P.silhouette("anzug_schnorchel", x, 745, .86, t_auf=auf); P.word("?", 540, 262, 200, h("was") - .1, ei - .1, "gold", 0, "pop", wave=14); P.word("SCHNORCHEL", 540, 262, 146, auf - .05, None, "gold", .025)
        if t > auf + .1:
            u = ((t - auf) * .9) % 1; W_ = weg([(x - 2, 865), (x - 24, 822), (x + 10, 775), (x + 36, 735), (x + 16, 690), (x + 16, 655), (x + 6, 612)]); [P.halo(*W_[int(((t * .9 + i / 4) % 1) * 59)], 34, (190, 255, 235), .9) for i in range(4)]
            pfeil(P, x - 250 if t < o - .3 else x + 262, 560, x - 40 if t < o - .3 else x + 62, 610 if t < o - .3 else 640, auf + .1) if t < o - .3 else None; P.tag("frische Luft", x + 30 if t < o - .3 else x + 20, 1130, 46, "gruen", sn_ + .35, None)
        oxi()

    H = Z["hook"]; O = Z["ort"]; S1 = Z["spur1"]; S2 = Z["spur2"]; K = Z["kleben"]; B = Z["blind"]; L = Z["leine"]; R = Z["rettung"]; LO = Z["loesung"]; WO = Z["woche"]; E = Z["ende"]; TR = LO("verstopft")
    return dict(
        mood="suspense", counter=None, theme=dict(hook="space", ort="cold", spur1="dusk", spur2="rose", kleben="teal", blind="deep", leine="space", rettung="cold", loesung="teal", woche="rose", ende="deep"),
        trans=dict(ort="zoom", spur1="left", spur2="up", kleben="right", blind="zoom", leine="left", rettung="zoom", loesung="up", woche="left", ende="zoom"),
        scenes=dict(hook=hook, ort=ort_, spur1=spur1, spur2=spur2, kleben=kleben, blind=blind, leine=leine, rettung=rettung, loesung=loesung, woche=woche, ende=ende),
        cam=[(0, (0, 0, 1.0)), (O.a, (0, 0, 1.0), .01), (O[0] + .3, (0, 10, 1.05), 2.5), (O[1] - .2, (0, 0, 1.0), .3), (B[1] - .1, (0, 0, 1.0), .1), (B[1] + .1, (0, -10, 1.05), 1.4), (L.a, (0, 0, 1.0), .01), (E.a, (0, 0, 1.0), .01), (E("Einen"), (0, 0, 1.04), .5)],
        shake=[(H("ertrinkt"), 7), (H("woher"), 8), (O("nass"), 9), (S1.z - .95, 14), (S2("keiner") + .1, 14), (K("wegwischen"), 9), (K("wegwischen") + .42, 11), (K("wegwischen") + .84, 13), (B("Augen"), 9), (B("Nase"), 13), (L("Loch"), 20), (R("hinein") + .25, 13), (R("Helm"), 12), (R("voll"), 7), (LO("Kühlung"), 9), (TR, 13), (WO("Schuld") + .12, 13), (WO("Trinkbeutel") + .22, 14), (E("Schnorchel") - .08, 14)],
        rumble=[(L("Loch"), L.z - .2, 5)], blur=[(O[1] - .32, O[1] + .1), (K("Es") - .32, K("Es") + .1), (B("Dann") - .3, B("Dann") + .1), (L[1] - .32, L[1] + .1), (LO("Winzige") - .3, LO("Winzige") + .1)],
        warp=[(.05, .6), (H("Mitten"), .9), (H[1], .3), (L.a, .8), (L[1], .3), (E.a, .3)], flash=[(L("Loch"), .12), (R("Helm"), .10), (E("Schnorchel") - .08, .14)],
        oxi=oxi_plan(V, [(H.a, (150, 1165, .46), "shock", "wow", dict(zu=(560, 700))), (H("Mitten") - .1, None, "shock", "sad", dict(zu=(560, 640))), (H("woher"), None, "think", "think", dict(zu=(560, 500), tilt=8)),
                         (O.a, "klein_links", "wave", "happy", dict(zu=(600, 560))), (O("Luca"), None, "point", "joy", dict(zu=(640, 900))), (O[1] - .15, "links", "side", "think", dict(zu=(560, 700))), (O("Hinterkopf"), None, "shock", "wow", dict(zu=(700, 660), huepf=True)),
                         (S1.a, "klein_rechts", "think", "think", dict(zu=(540, 650))), (S1("Doch") - .1, (560, 1165, .36), "shock", "wow", dict(zu=(720, 700))), (S1.z - .95, None, "shrug", "meh", dict(zu=(300, 900))),
                         (S2.a, "klein_rechts", "sideL", "happy", dict(zu=(450, 700))), (S2("Aber"), (470, 1165, .38), "shock", "wow", dict(zu=(730, 650))),
                         (K.a, (540, 1165, .34), "think", "think", dict(zu=(300, 800))), (K("tropft"), None, "point", "wow", dict(zu=(850, 750))), (K("Es"), "rechts", "sideL", "wow", dict(zu=(600, 640))), (K("Gelee") - .1, None, "hold", "love", dict(zu=(270, 940))), (K("wegwischen") - .1, "klein_links", "shrug", "sad", dict(zu=(560, 720))),
                         (B.a, "klein_links", "shock", "wow", dict(zu=(570, 700))), (B("Dann"), "klein_rechts", "sad", "sad", dict(zu=(700, 700))), (B("stockt"), None, "talk", "wow", dict(zu=(520, 560))), (B[1] - .1, "klein_links", "hug", "sad", dict(zu=(540, 720))),
                         (L.a, "klein_rechts", "hug", "sad", dict(zu=(500, 740))), (L("Sicherungsleine"), None, "sideL", "think", dict(zu=(650, 760))), (L[1] - .1, "klein_links", "think", "think", dict(zu=(560, 720))), (L("Loch") - .05, None, "shock", "wow", dict(zu=(640, 700), huepf=True)),
                         (R.a, "klein_links", "up", "wow", dict(zu=(500, 800))), (R("Helm"), None, "up", "joy", dict(zu=(470, 760), huepf=True)), (R[1] - .1, "klein_links", "side", "wow", dict(zu=(700, 700))), (R("voll"), None, "point", "wow", dict(zu=(700, 640))),
                         (LO.a, "klein_links", "think", "think", dict(zu=(540, 700))), (LO("Kühlung"), None, "point", "joy", dict(zu=(540, 760), huepf=True)), (LO("Winzige") - .1, "klein_rechts", "sideL", "think", dict(zu=(540, 720))), (TR, None, "shock", "wow", dict(zu=(540, 700))), (LO("Kühlwasser"), (560, 1165, .34), "point", "think", dict(zu=(700, 600))), (LO("Atemluft"), None, "shock", "wow", dict(zu=(760, 480), huepf=True)),
                         (WO.a, "klein_links", "think", "think", dict(zu=(540, 640))), (WO("Helm"), None, "shock", "wow", dict(zu=(700, 720))), (WO("Schuld") - .1, "klein_links", "side", "meh", dict(zu=(400, 700))), (WO("Trinkbeutel") + .2, None, "up", "joy", dict(zu=(400, 650), huepf=True)),
                         (E.a, "klein_links", "think", "think", dict(zu=(540, 700))), (E("Schnorchel") - .05, None, "shock", "wow", dict(zu=(540, 700), huepf=True))],
                     hops=[], spins=[(T - 1.0, .7)], props=[["taucherbrille", E[1] - .35, T + 1]]),
        sfx=ton("wasser-im-helm", dazu=[(.02, "whoosh", .30)]))
