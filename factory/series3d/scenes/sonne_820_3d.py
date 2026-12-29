"""sonne-820-3d: Oxi zaubert die Sonne weg (29.12.2026, Umbau von sonne-820). Fliegt die Erde weg, bevor es dunkel wird?
Zum Wiederverwenden: raumtuch() Raum als Trampolin, die Delle glaettet sich als Welle nach aussen · welli() Schwerkraftwelle als gruene Figur (Partner von photon) · ringe() Lichtfront und Schwerkraftfront · leer() gestrichelte leere Stelle · seil3() · strandtag() Strand bei Tag und Nacht · tuch() Zaubertuch ueber einer Kugel · chirp() Messkurve."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, W, H
from gewicht_3d import tp, himmel, ruhig, nachhall, linie, flirren, schnuppe, sterne
from sonnenfahrt_3d import oxi_an, poly
from urknall_3d import photon, ball
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
S3.THEMES.update(s8_tag=((70, 150, 232), (176, 218, 248), (190, 226, 250), (110, 170, 230), (230, 240, 250)), s8_nacht=((6, 8, 30), (18, 26, 66), (40, 54, 120), (20, 26, 70), (50, 60, 130)))
GOLD, GRUEN = (255, 206, 92), (120, 255, 160)
mix = lambda a, b, k: tuple(lerp(x, y, k) for x, y in zip(a, b))

# ------------------------------------------------------------------ Helfer
def oxi_g(P, klein, gross=None, t0=0., t1=99.):      # Oxi hier; waehrend t0-t1 gross am zweiten Platz
    k = 0. if gross is None else back((P.t - t0 + .28) / .45, 1.2) * (1 - ss(t1 + .10, t1 + .45, P.t)) if P.t > t0 - .28 else 0.
    oxi_an(P, *(mix(klein, gross, k) if gross else klein))
def kurve(P, pts, col, th, a=1., glut=0.):      # weiche Linie, col = RGB
    q = np.int32(np.array([P.xy(x, y)[:2] for x, y in pts]) * 8); z = P.xy(0, 0)[2]
    if glut > .02:
        x0, y0 = np.maximum(q.min(0) // 8 - 96, 0); x1, y1 = q.max(0) // 8 + 96; x1, y1 = min(W, x1), min(H, y1)
        if x1 > x0 and y1 > y0: L = np.zeros((y1 - y0, x1 - x0, 3), np.uint8); cv2.polylines(L, [q - np.int32([x0 * 8, y0 * 8])], False, tuple(int(c * glut * a) for c in col[::-1]), max(1, int(th * 2.4 * z)), cv2.LINE_AA, 3); s_ = 4; K = cv2.GaussianBlur(cv2.resize(L, (max(1, L.shape[1] // s_), max(1, L.shape[0] // s_))), (0, 0), 4); P.img[y0:y1, x0:x1] = cv2.add(P.img[y0:y1, x0:x1], cv2.resize(K, (L.shape[1], L.shape[0])))
    ov = P.img if a > .98 else P.img.copy(); cv2.polylines(ov, [q], False, tuple(int(c) for c in col[::-1]), max(1, int(th * z)), cv2.LINE_AA, 3); a > .98 or cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)
def ell(cx, cy, rx, ry, a0=0., a1=2 * pi, n=72): return [(cx + rx * cs(lerp(a0, a1, i / n)), cy + ry * sn(lerp(a0, a1, i / n))) for i in range(n + 1)]
def leer(P, x, y, R, a=1.):      # hier war die Sonne
    if a < .02: return
    w = P.t * .35; P.halo(x, y, R * 1.5, (120, 110, 190), .22 * a)
    for i in range(14): kurve(P, ell(x, y, R, R, w + i * pi / 7, w + (i + .58) * pi / 7, 7), (232, 222, 255), 7, .85 * a)
def licht_(P, x, y, r, mood="happy", look=(0, 0)): photon(P, x, y, r, None, look); P.halo(x, y, r * 1.25, (255, 226, 130), .55); r > 16 and P.eyes(x, y, r * 1.18, mood, P.t, look)
def welli(P, x, y, r, mood="happy", look=(0, 0), a=1.):      # die Schwerkraft als kleine Figur, Partner von photon()
    P.halo(x, y, r * 3.6, (80, 255, 150), .55 * a)
    for s in (-1, 1):
        for i in range(3): q = (P.t * 1.5 + i / 3) % 1; R = r * (1.15 + 1.1 * q); kurve(P, [(x + s * R * cs(b), y + R * sn(b)) for b in np.linspace(-.75, .75, 10)], GRUEN, r * .13 * (1 - q) + 2, .9 * a * (1 - q))
    ball(P, x, y, r, (64, 214, 116), a); r > 16 and P.eyes(x, y, r * 1.18, mood, P.t, look, a)
def ringe(P, cx, cy, q, rx, ry, a=1., d=.035):      # Lichtfront (gold) und Schwerkraftfront (gruen) laufen gemeinsam
    if q < .02: return
    kurve(P, ell(cx, cy, rx * q, ry * q), GOLD, 13, a, .8); kurve(P, ell(cx, cy, rx * (q - d), ry * (q - d)), GRUEN, 13, a, .6)
def erde(P, x, y, R, mood=None, hell=1., lon=0., von=(-60, 20), look=(0, 0), a=1.):
    """hell = 1 Tagseite sichtbar, 0 = im Dunkeln"""
    P.halo(x, y, R * 1.75, (90, 160, 255), (.30 + .30 * hell) * a); P.planet("earth", x, y, R, lon=lon, sun=von, a=a)
    if hell < .98: X, Y, z = P.xy(x, y); ov = P.img.copy(); cv2.circle(ov, (int(X * 16), int(Y * 16)), int(R * 1.01 * z * 16), (52, 26, 14), -1, cv2.LINE_AA, 4); cv2.addWeighted(ov, .74 * (1 - hell) * a, P.img, 1 - .74 * (1 - hell) * a, 0, P.img); kurve(P, ell(x, y, R * .985, R * .985), (110, 160, 255), 5, .7 * (1 - hell) * a, .5)
    if mood: P.eyes(x, y, R, mood, P.t, look, a)
def tuch(P, x, y, R, bild, a=1.): s = R * 1.04 / 196; tp(P, "zaubertuch", x, y - 20 * s, s, frame=int(bild) // 2 * 2, a=a)
def seil3(P, a, b, durch=0., col=(255, 226, 160), th=9): kurve(P, [(lerp(a[0], b[0], u), lerp(a[1], b[1], u) + durch * 4 * u * (1 - u)) for u in np.linspace(0, 1, 14)], (96, 60, 40), th + 5); kurve(P, [(lerp(a[0], b[0], u), lerp(a[1], b[1], u) + durch * 4 * u * (1 - u)) for u in np.linspace(0, 1, 14)], col, th)
def buehne(P, auf=1., y=640):      # Vorhang links und rechts: das All als Zauberbuehne
    b = 1.9; [tp(P, "vorhang", x, y, b, (1, 1, 1), flip=f, sx=1.05) for x, f in ((lerp(330, -78, auf), 0), (lerp(750, 1158, auf), 1))]
NT = (.60, .42, .35)
def strandtag(P, n=0.):
    """Strand mit Palme und Meer, n = Nacht 0..1"""
    himmel(P, mix((40, 138, 232), (4, 6, 24), n), mix((190, 232, 252), (22, 34, 84), n), 1., -100, 950); n > .02 and sterne(P, n, 170, 860, 7); t_ = mix((1, 1, 1), NT, n)
    P.wolken(24, 300, 520, 4, .8 * (1 - .93 * n), .8, 3); a, b = P.xy(-120, 890)[:2]; x0, x1, y0 = max(0, int(a)), min(W, int(P.xy(1200, 0)[0])), int(b)
    if x1 > x0 and 0 < y0 < H - 130:
        g = np.linspace(0, 1, 130)[:, None, None]; P.img[y0:y0 + 130, x0:x1] = np.uint8(np.array(mix((196, 142, 30), (54, 28, 10), n)) * (1 - g) + np.array(mix((226, 208, 110), (96, 56, 26), n)) * g)
        for i in range(26): X = (i * 173 + P.t * (16 + 5 * (i % 4))) % 1300 - 110; Y = 900 + (i * 37) % 80; kurve(P, [(X, Y), (X + 46 + 12 * (i % 3), Y)], mix((255, 255, 255), (120, 150, 220), n), 4, .55)
    tp(P, "strand", 540, 1330, 1.12, t_); tp(P, "palme", 120, 790, .98, t_, 2.5 * sn(P.t * 1.1), sh=.3)
def leute(P, froh=True, n=0., t0=0.):
    t_ = mix((1, 1, 1), (.62, .46, .40), n); f = ("frau_laugh", "junge_laugh") if froh else ("frau_shock", "junge_shock"); tp(P, "sonnenschirm", 905, 860, .78, t_, sh=.3); tp(P, "liegestuhl", 800, 1040, .62, t_, sh=.4, flip=True)
    [tp(P, nm, x, y, s, t_, foot=True, sh=.35, phase=i * .4) for i, (nm, x, y, s) in enumerate(((f[0], 640, 1080, .72), (f[1], 955, 1130, .70)))]
def raumtuch(P, cx, cy, R, front, ti=.40, HH=300):
    """Raum als gespanntes Tuch: Delle in der Mitte; innerhalb von front (0..1) ist sie schon glatt. Gibt pos(q, winkel) zurueck"""
    def hoch(q):
        w = 1. if front <= 0 else ss(front - .10, front + .02, q); v = HH * w / (1 + (q / .20) ** 2) - HH / 26 * w
        return v - (0 if front <= 0 else 34 * min(1, front / .25) * math.exp(-((q - front) / .055) ** 2))
    pos = lambda q, a: (cx + R * q * cs(a), cy + R * ti * q * sn(a) + hoch(q)); QS = np.linspace(0, 1, 23); NA = 44; Z_ = [hoch(q) for q in QS]; pts = [[P.xy(*pos(q, 2 * pi * j / NA))[:2] for j in range(NA + 1)] for q in QS]; al = []
    for i in range(22):
        for j in range(NA): a = 2 * pi * (j + .5) / NA; al.append((sn(a) * (QS[i] + QS[i + 1]), i, j))
    for d, i, j in sorted(al):
        st = (Z_[i] - Z_[i + 1]) / HH; a = 2 * pi * (j + .5) / NA; li = .62 + .95 * st * (cs(a) * .6 + sn(a) * .5) * 2 + .30 * (d + 2) / 4; q = (QS[i] + QS[i + 1]) / 2; gl = math.exp(-((q - front) / .06) ** 2) if front > 0 else 0; c = (np.array((190, 92, 66)) * np.clip(li, .25, 1.7) + np.array((90, 190, 60)) * gl).clip(0, 255)
        cv2.fillPoly(P.img, [np.int32(np.array([pts[i][j], pts[i][j + 1], pts[i + 1][j + 1], pts[i + 1][j]]) * 8)], tuple(float(v) for v in c), cv2.LINE_AA, 3)
        if j % 4 == 0: cv2.line(P.img, tuple(int(v * 8) for v in pts[i][j]), tuple(int(v * 8) for v in pts[i + 1][j]), (246, 190, 160), 2, cv2.LINE_AA, 3)
        if i % 2 == 1: cv2.line(P.img, tuple(int(v * 8) for v in pts[i + 1][j]), tuple(int(v * 8) for v in pts[i + 1][j + 1]), (246, 190, 160), 2, cv2.LINE_AA, 3)
    kurve(P, [pos(1, 2 * pi * j / 60) for j in range(61)], (255, 214, 120), 12); return pos
def chirp(P, x, y, w, h, k):      # Messkurve: immer schneller und hoeher, dann Stille; k = 0..1
    r_ = lambda d: [(x - w / 2 - d, y - h / 2 - d), (x + w / 2 + d, y - h / 2 - d), (x + w / 2 + d, y + h / 2 + d), (x - w / 2 - d, y + h / 2 + d)]; poly(P, [(a + 8, b + 16) for a, b in r_(14)], (14, 10, 34), .6); poly(P, r_(14), (236, 238, 250)); poly(P, r_(0), (14, 24, 46))
    [linie(P, (x - w / 2 + w * i / 8, y - h / 2 + 4), (x - w / 2 + w * i / 8, y + h / 2 - 4), 2, (44, 66, 104)) for i in range(1, 8)]; [linie(P, (x - w / 2 + 4, y - h / 2 + h * i / 4), (x + w / 2 - 4, y - h / 2 + h * i / 4), 2, (44, 66, 104)) for i in range(1, 4)]
    def f(u): e = cl(u / .80); return .03 * sn(u * 210) + (sn(16 * e + 52 * e ** 4) * (.10 + .80 * e ** 3) if u < .80 else .9 * sn(u * 300) * math.exp(-(u - .80) * 40))
    p = [(x - w / 2 + 12 + (w - 24) * u, y - h * .44 * f(u)) for u in np.linspace(0, max(.01, k), int(12 + 340 * k))]; kurve(P, p, GRUEN, 6, 1., .8); P.halo(*p[-1], 40, (170, 255, 190), .9)
def uhr(s): return f"{int(s) // 60}:{int(s) % 60:02d}"

# ------------------------------------------------------------------ Regie
def direct(V):
    Z = worte(V); T = V.dur; HK, LI, NE, EI, ME, KR, DU, EN = (Z[k] for k in ("hook", "licht", "newton", "einstein", "messung", "kreis", "dunkel", "ende"))
    WEG = HK("weggezaubert") + .10; NACHT = DU("Schlag") - .04; ANK = DU("Moment") - .05; REISS = NE("reisst") - .02; KNALL = ME("2017") - .05; WZ = ME("keine") + .05; LZ = WZ + 1.7; RAUS = EN("Sonne") - .08

    def hook(P, t, oxi):
        h = HK; c1 = h[1] - .14; Q = P.teil(0, c1, None, "links")
        if Q:      # Zauberbuehne im All
            sterne(Q, 1., 130, 1250); x, y, R = 610, 640, 215
            if t < WEG: Q.halo(x, y, R * 2.5, (255, 190, 80), .8); Q.planet("sun", x, y, R, lon=t * 14); Q.eyes(x, y, R, "wow" if t > .35 else "happy", t); tuch(Q, x, y - 330 * (1 - ss(0, .5, t)), R, 14 * ss(.12, .85, t) if t > .12 else 0)
            else:
                e = t - WEG; leer(Q, x, y, R * .96, ss(.15, .5, e)); e < .62 and tuch(Q, x, y + 260 * ein(e / .62, 2), R, 14 + 24 * ss(0, .5, e), 1 - ss(.42, .62, e))
                for i in range(14): a = i * 2 * pi / 14; u = .36 + .64 * eout(e / .8); X, Y, z = Q.xy(x + 400 * u * cs(a), y + 330 * u * sn(a)); e < .8 and S3.blit(Q.img, prop("wolke")["spr"][0], X, Y, (.20 + .24 * u) * z, i * 40, (1 - u) * .8, tint=(1.05, 1., .98))
                Q.burst(x, y, WEG, 46, "star", 640, 1.2, 3)
            buehne(Q); erde(Q, 850, 1030, 122, "wow" if t > WEG else "happy", 1, t * 16, (-46, 34), (-5, 5))
            Q.word("SIMSALABIM!", 540, 250, 122, -.6, WEG - .10, "cream", .0, "pop"); Q.word("WEG!", 540, 260, 210, WEG, None, "gold", .03, "pop"); Q.tag("Gedankenexperiment", 540, 388, 44, "dunkel", -.4); oxi_an(Q, 235, 1165, .66)
        Q = P.teil(c1, None, "rechts")
        if Q:      # was kommt zuerst?
            sterne(Q, 1., 120, 1200, 6); cx, cy, rx, ry = 540, 660, 380, 200; w = 2.55 + (t - c1) * .50; ex, ey = cx + rx * cs(w), cy + ry * sn(w); kurve(Q, ell(cx, cy, rx, ry), (150, 140, 220), 5, .8); leer(Q, cx, cy, 104); td = h("davon") - .1; tk = h("dunkel") - .15
            if t > td:      # Geister-Erde fliegt davon
                e = t - td; w0 = 2.55 + (td - c1) * .50; X0, Y0 = cx + rx * cs(w0), cy + ry * sn(w0); vx, vy = -rx * sn(w0) / 200, ry * cs(w0) / 200
                e < 1.05 and erde(Q, X0 + vx * 330 * eout(e), Y0 + vy * 330 * eout(e), 70, "wow", 1, 40, a=.6 * (1 - ss(.7, 1.05, e))); Q.pfeil(X0 + vx * 120, Y0 + vy * 120, X0 + vx * 280, Y0 + vy * 280, 15, (255, 170, 110), .9, td); Q.tag("Wegfliegen?", 212, 1030, 47, "rot", td)
            erde(Q, ex, ey, 98, "wow", 1, t * 30, (60, 10)); t > tk and (erde(Q, 640, 935 - 8 * abs(sn(t * 5)), 50 * back((t - tk) / .35), "wow", .05, 40), Q.label("ODER", 455, 1044, 36, (255, 255, 255), tk - .1), Q.tag("Dunkel?", 640, 1030, 47, "dunkel", tk)); Q.word("WAS KOMMT ZUERST?", 540, 270, 108, h[1] + .1, None, "cream", .012, "pop"); oxi_an(Q, 900, 1165, .50)
        ruhig(P, .74); nachhall(P)

    def licht(P, t, oxi):
        h = LI; c1 = h[1] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # der Lichtstrahl hat ein Ende: dahinter ist nichts mehr
            sterne(Q, .9, 120, 1200, 9); A, B = (215, 560), (850, 950); k = lerp(.10, .55, cl((t - h.a) / (c1 - h.a))); d = math.hypot(B[0] - A[0], B[1] - A[1]); ux, uy = (B[0] - A[0]) / d, (B[1] - A[1]) / d; at = lambda q, s=0: (lerp(A[0], B[0], q) - uy * s, lerp(A[1], B[1], q) + ux * s); leer(Q, *A, 124)
            q1 = 1 - 150 / d; poly(Q, [at(k, -46), at(q1, -62), at(q1, 62), at(k, 46)], (255, 176, 60), .55, True); poly(Q, [at(k, -24), at(q1, -34), at(q1, 34), at(k, 24)], (255, 232, 150), .75, True)
            for i in range(12): q = (i / 12 + t * .16) % 1; k + .03 < q < q1 and Q.halo(*at(q, 26 * sn(i * 2.4 + t * 3)), 26, (255, 250, 214), .95)
            for i in range(5): q = k * i / 5; i and linie(Q, at(q, -15), at(q, 15), 6, (255, 255, 255), .5)
            linie(Q, A, at(k), 4, (255, 255, 255), .22); erde(Q, *B, 150, "happy", 1, t * 14, (-60, 26), (-10, 6)); licht_(Q, *at(k), 66, "happy", (8, -4)); Q.tag("Das letzte Licht", *at(k + .02, -128), 52, "gold", h("letzte")); Q.tag("Leer", A[0], A[1] + 178, 50, "dunkel", h.a + .1)
            Q.word("8:20 MIN", 540, 285, 200, h("8") - .10, None, "gold", .02, "pop"); Q.tag("Noch unterwegs!", 505, 1105, 54, "blau", h("unterwegs") - .12); oxi_an(Q, 160, 1165, .42)
        Q = P.teil(c1, None, "rechts")
        if Q:      # am Strand merkt niemand etwas
            strandtag(Q); sx, sy = 740, 430; Q.halo(sx, sy, 380, (255, 240, 180), .7); Q.planet("sun", sx, sy, 112, lon=t * 8); Q.eyes(sx, sy, 112, "happy", t); flirren(Q, .7, (255, 246, 210), 500, 1100); leute(Q); e = (t - c1) / .8; u = e % 1; tp(Q, "fussball", lerp(745, 890, u if int(e) % 2 == 0 else 1 - u), 890 - 190 * 4 * u * (1 - u), .24, rot=t * 200, sh=.2)
            tw = h("ganz") - .1; Q.tag("Längst weggezaubert!", 750, 600, 46, "rot", tw); Q.tag("Noch hell:", 300, 215, 48, "dunkel", c1 + .1); Q.count(uhr(500 - 260 * (t - c1) / (h.z - c1)), 600, 232, 120, c1 + .1, None, "gold"); oxi_g(Q, (300, 1165, .50), (330, 1175, .70), h[2], h.ende(2))
        ruhig(P, .74); nachhall(P)

    def newton(P, t, oxi):
        h = NE; c1 = h("Wie") - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Schwerkraft als Seil: Newton sagt, es ist sofort weg
            sterne(Q, 1., 130, 1200, 12); cx, cy, rx, ry = 560, 690, 330, 200; nix = h("gar") - .05; los = h("sofort") - .08; w = lambda q: 4.35 + (q - los) * .20; W0 = w(min(t, los)); ex, ey = cx + rx * cs(W0), cy + ry * sn(W0); kurve(Q, ell(cx, cy, rx, ry), (150, 140, 220), 5, .75)
            vx, vy = -rx * sn(W0), ry * cs(W0); n_ = math.hypot(vx, vy); vx, vy = vx / n_, vy / n_
            if t > los:
                e = t - los; dd = 170 * e + 900 * e * e; linie(Q, (ex, ey), (ex + vx * 1500, ey + vy * 1500), 5, (255, 170, 110), .6); X, Y = ex + vx * dd, ey + vy * dd; Q.trail([(X - vx * 40 * i, Y - vy * 40 * i) for i in range(9)], (110, 180, 255), 26, .7); erde(Q, X, Y, 104, "wow", 1, t * 60, (50, 14)) if dd < 1400 else None
            else: erde(Q, ex, ey, 104, "sad" if t > nix else "think" if False else "wow", 1, t * 30, (50, 14))
            leer(Q, cx, cy, 100)
            if t < nix: d = math.hypot(ex - cx, ey - cy); seil3(Q, (cx, cy), (ex - (ex - cx) / d * 96, ey - (ey - cy) / d * 96), 10 * sn(t * 5)); [Q.halo(lerp(cx, ex, q), lerp(cy, ey, q), 30, GRUEN, .9 * sn(pi * q)) for q in [(1 - t * 1.4 + i / 4) % 1 for i in range(4)]]; schnuppe(Q, h.a + .15, 120, 260, 420, 120); schnuppe(Q, h.a + .75, 640, 330, 340, 120); schnuppe(Q, h.a + 1.4, 420, 1000, 380, 90); flirren(Q, .6, (255, 190, 240), 300, 1150); Q.tag("Was hält sie?", cx + 10, cy + 160, 56, "gruen", h("hält") - .1)
            elif t < nix + .5: e = (t - nix) / .5; [seil3(Q, (lerp(cx, ex, q) + 30 * e, lerp(cy, ey, q) + 260 * e * e), (lerp(cx, ex, q + .14) - 20 * e, lerp(cy, ey, q + .14) + 220 * e * e + 40 * e)) for q in (.05, .28, .52)]
            nt = h("Nach") - .05
            if t > nt: tp(Q, "newton_point" if t > los else "newton_talk", 205, 1120 + 500 * (1 - back((t - nt) / .4, 1.4)), .92, foot=True, sh=.35); Q.tag("Newton", 205, 1140, 48, "rot", nt + .15); tp(Q, "apfel", 385, 1080, .30 * back((t - nt - .1) / .4) if t > nt + .1 else .001, sh=.3)
            Q.word("SCHWERKRAFT: 0", 540, 245, 124, nix, los - .05, "rot", .012, "pop"); Q.word("SOFORT WEG!", 540, 240, 160, los, None, "gold", .014, "pop"); oxi_an(Q, 925, 1165, .46)
        Q = P.teil(c1, None, "rechts")
        if Q:      # Ball an der Schnur
            himmel(Q, (58, 34, 128), (226, 96, 150), 1., -100, 1300); Q.strahlen(520, 640, 900, (255, 170, 220), 14, .16, 14); hx, hy, R = 610, 790, 280; w0 = rad(251); om = 9.6; w = w0 + om * (t - REISS)
            kurve(Q, ell(hx, hy, R, R), (255, 226, 240), 4, .35)
            if t < REISS: bx, by = hx + R * cs(w), hy + R * sn(w); [tp(Q, "fussball", hx + R * cs(w - .16 * i), hy + R * sn(w - .16 * i), .40, a=.16) for i in (3, 2, 1)]; seil3(Q, (hx, hy), (bx, by), 0, th=10)
            else:
                e = t - REISS; tx, ty = -sn(w0), cs(w0); bx, by = hx + R * cs(w0) + tx * R * om * e * .5, hy + R * sn(w0) + ty * R * om * e * .5; X0, Y0 = hx + R * cs(w0), hy + R * sn(w0); linie(Q, (X0, Y0), (X0 + tx * 1400, Y0 + ty * 1400), 5, (255, 255, 255), .5); Q.trail([(bx - tx * 34 * i, by - ty * 34 * i) for i in range(8)], (255, 240, 220), 28, .6)
                seil3(Q, (hx, hy), (hx + 120 * cs(w0 + 5 * e), hy + 120 * sn(w0 + 5 * e)), 30, th=10); Q.burst(X0, Y0, REISS, 16, "spark", 300, .7, 5)
            Q.word("SCHNAPP!", 540, 255, 180, REISS, None, "cream", .02, "pop"); tp(Q, "fussball", bx, by, .42, rot=t * 300, sh=.3); oxi_an(Q, 425, 1170, .80)
        ruhig(P, .74); nachhall(P)

    def einstein(P, t, oxi):
        h = EI; c1 = h("Wer") - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Raum als Trampolin
            sterne(Q, .9, 110, 700, 5); po = h("Auch") - .05; f = 0. if t < po else .04 + .52 * cl((t - po) / (c1 + .2 - po)); cx, cy = 560, 655; pos = raumtuch(Q, cx, cy, 480, f, .42, 240); a = 2.55 - (t - h.a) * .16
            if t < po: Q.halo(cx, cy + 170, 260, (255, 180, 80), .7); Q.planet("sun", cx, cy + 150, 96, lon=t * 10); Q.eyes(cx, cy + 150, 96, "wow" if t > po - .5 else "happy", t)
            else: Q.burst(cx, cy + 150, po, 30, "star", 420, .9, 8); e = t - po; [S3.blit(Q.img, prop("wolke")["spr"][0], *(lambda q: (q[0], q[1]))(Q.xy(cx + 300 * eout(e / .6) * cs(i), cy + 150 + 190 * eout(e / .6) * sn(i))), .30, i * 50, max(0, .8 * (1 - eout(e / .6, 2))), tint=(1.05, 1., .98)) for i in range(8) if e < .6]
            ex, ey = pos(.80, -a); erde(Q, ex, ey - 62, 78, "happy", 1, t * 24, (-40, 20)); t > po + .4 and [Q.pfeil(cx + 480 * f * 1.02 * cs(b), cy + 211 * f * 1.02 * sn(b), cx + 480 * (f + .16) * cs(b), cy + 211 * (f + .16) * sn(b), 11, GRUEN, .95) for b in (.35, 1.57, 2.8, 5.9)]
            tp(Q, "professor_talk" if t < po else "professor_point", 890, 1150 + 500 * (1 - back((t - h.a) / .5, 1.3)), .80, foot=True, sh=.35, flip=True); Q.tag("Einstein", 890, 1165, 48, "blau", h("Einstein")); Q.word("BRAUCHT ZEIT!", 540, 245, 150, h("braucht") - .1, None, "gold", .014, "pop"); Q.word("NEIN!", 540, 265, 190, h("widersprach") - .1, h("braucht") - .2, "rot", .02, "pop"); t > po and Q.tag("Noch nicht da", ex + 290, ey - 60, 48, "gruen", h("Schwerkraft") + .2); oxi_an(Q, 180, 1168, .50)
        Q = P.teil(c1, None, "zoom")
        if Q:
            himmel(Q, (120, 26, 52), (196, 58, 60), 1., -100, 1300); poly(Q, [(600, -200), (1500, -200), (1500, 2200), (425, 2200)], (32, 66, 170)); poly(Q, [(592, -200), (612, -200), (446, 2200), (426, 2200)], (255, 255, 255)); [Q.trail([(x + d * j * 26, 420 + 90 * i) for j in range(6)], (255, 255, 255), 6, .28) for i in range(8) for x, d in (((t * 900 + i * 310) % 500, -1), (1080 - (t * 900 + i * 210) % 480, 1))]
            tp(Q, "newton_talk", 275, 1060, 1.12, foot=True, sh=.35); tp(Q, "professor_talk", 815, 1060, 1.12, foot=True, sh=.35, flip=True, phase=.9); Q.word("VS", 540, 720, 190, c1 + .12, None, "gold", 0, "pop"); Q.word("WER HAT RECHT?", 540, 270, 130, h("Wer") - .05, None, "cream", .012, "pop"); Q.tag("Sofort weg!", 265, 440, 56, "rot", c1 + .1); Q.tag("Erst in 8 Min.!", 805, 440, 56, "blau", c1 + .25); oxi_an(Q, 545, 1180, .40)
        ruhig(P, .74); nachhall(P)

    def stern(P, x, y, R, mood="happy"): P.halo(x, y, R * 2.4, (130, 190, 255), .8); P.sonne(x, y, R, "stern_neutron"); mood and P.eyes(x, y, R * .9, mood, P.t)
    def messung(P, t, oxi):
        h = ME; c1, c2, c3, c4 = h[1] - .14, h("fast") - .14, h[2] - .14, h("lagen") - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # zwei Neutronensterne stossen zusammen
            sterne(Q, 1., 150, 1250, 14); cx, cy = 540, 680
            if t < KNALL:
                u = cl((t - h.a) / (KNALL - h.a)); r = 285 * (1 - u ** 1.6) + 34; w = 4 * u + 15 * u ** 3; [kurve(Q, ell(cx, cy, 90 + 420 * q, 60 + 300 * q), GRUEN, 7, .7 * (1 - q) * u) for q in [(t * (.8 + u) + i / 4) % 1 for i in range(4)]]
                for s in (0, pi): Q.trail([(cx + r * cs(w + s - .13 * i), cy + r * .62 * sn(w + s - .13 * i)) for i in range(9)], (150, 200, 255), 26, .6)
                [stern(Q, cx + r * cs(w + s), cy + r * .62 * sn(w + s), 82, "wow" if u > .55 else "happy") for s in sorted((0, pi), key=lambda s: sn(w + s))]; Q.tag("Zwei Neutronensterne", 620, 1090, 52, "blau", h.a + .3, KNALL)
            else:
                e = t - KNALL; Q.halo(cx, cy, 760 * eout(e / .5), (255, 236, 200), max(0, 1.1 - e * .8)); Q.ablauf("nova", cx, cy, 1.25, KNALL); ringe(Q, cx, cy, .10 + .62 * e, 640, 450, max(.0, 1 - e * .35)); Q.burst(cx, cy, KNALL, 60, "spark", 760, 1.2, 7)
            Q.word("2017 GEMESSEN", 540, 270, 146, KNALL + .02, None, "gold", .014, "pop"); oxi_an(Q, 160, 1165, .46)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # die Messanlage zittert
            himmel(Q, (24, 52, 120), (120, 150, 214), 1., -100, 1300); sterne(Q, .8, 90, 600, 3); an = h("Schwerkraftwellen") - .2; k = ss(c1 + .3, an + .2, t); zt = 5 * k * sn(t * 47); q0 = (t - c1 + .15) * .75; Q.wolken(70, 300, 520, 4, .30, .8, 4)
            for i in range(9): q = q0 - i * .34; 0 < q < 1.3 and kurve(Q, ell(540, 130, 1050 * q, 1050 * q, .28, pi - .28, 40), GRUEN, 16, .85 * ss(0, .15, q), .9)
            tp(Q, "messanlage", 520 + zt, 765 + .6 * zt, .80 + .012 * sn(t * 31) * k, sh=.4); chirp(Q, 480, 1085, 740, 160, .02 + .95 * cl((t - c1 - .1) / (h("Neutronensternen") + .5 - c1 - .1))); Q.tag("Messgerät", 240, 560, 52, "orange", c1 + .30); Q.pfeil(270, 600, 370, 690, 14, (255, 190, 110), 1., c1 + .40); Q.word("SCHWERKRAFTWELLEN", 540, 265, 108, an + .1, None, "cream", .010, "pop")
            if t > h("zwei") - .1: Q.tag("2 Neutronensterne", 730, 405, 50, "blau", h("zwei") - .05); w = t * 5; [stern(Q, 270 + 88 * cs(w + s), 395 + 40 * sn(w + s), 52, "happy") for s in sorted((0, pi), key=lambda s: sn(w + s))]
            oxi_an(Q, 960, 1168, .38)
        Q = P.teil(c2, c3, "rechts", "links")
        if Q:      # Wettrennen durchs All
            sterne(Q, .8, 80, 1200, 8); e = t - c2; Q.galaxie("galaxie", 900 - 210 * e, 420, 150, a=.8); Q.galaxie("galaxie", 330 - 130 * e, 1030, 110, a=.7); [Q.trail([(1250 - (e * 1500 + i * 173) % 1500 + 40 * j, 330 + 78 * i) for j in range(6)], (190, 200, 255), 5, .45) for i in range(11)]
            x = lerp(300, 700, cl(e / 2.2)); [Q.trail([(x - 40 * i + d, y + 7 * sn(i * .8 - t * 16)) for i in range(9)], c, 40, .55) for y, c, d in ((600, (90, 206, 255), -30), (880, (140, 255, 120), 30))]; licht_(Q, x - 30, 600, 96, "joy", (5, 0)); welli(Q, x + 30, 880, 96, "joy", (5, 0)); Q.tag("Licht", x - 30, 460, 58, "gold", c2 + .25); Q.tag("Schwerkraft", x + 30, 1025, 58, "gruen", c2 + .4); Q.word("GLEICHZEITIG?", 540, 280, 140, h("gleichzeitig") - .1, None, "cream", .012, "pop"); oxi_an(Q, 130, 1168, .38)
        Q = P.teil(c3, c4, "rechts", "links")
        if Q:      # Start zur Zeit der Dinosaurier
            himmel(Q, (90, 70, 170), (255, 176, 130), 1., -100, 900); e = t - c3; [Q.trail([(x0 + 420 * u + 300 * e - 26 * i, y0 - 60 * u + 10 * i - 40 * e) for i in range(10)], c, 22, .9) for x0, y0, c, u in ((110, 420, (90, 206, 255), 0), (140, 510, (140, 255, 120), 0))]; licht_(Q, 110 + 300 * e, 420 - 40 * e, 40, "joy"); welli(Q, 140 + 300 * e, 510 - 40 * e, 40, "joy")
            tp(Q, "urwiese", 540, 1440, 1.10); tp(Q, "langhals", 790, 1130, .84, foot=True, sh=.35); tp(Q, "langhals", 420, 1090, .48, foot=True, sh=.3, phase=.6); tp(Q, "ammonit", 200, 1120, .34, sh=.3); Q.word("VOR 130 MIO. JAHREN", 540, 260, 112, h("130") - .1, None, "gold", .010, "pop"); oxi_an(Q, 560, 1175, .36)
        Q = P.teil(c4, None, "rechts")
        if Q:      # Ziel: die Erde. Abstand in echter Zeit: 1,7 Sekunden
            sterne(Q, 1., 120, 1200, 10); Q.halo(540, 1330, 700, (90, 160, 255), .5); Q.planet("earth", 540, 1560, 640, lon=t * 3, lat=24, sun=(-40, 40)); zx = 600; tp(Q, "zielbogen", zx, 740, .80, sh=.35); Q.label("ZIEL", zx, 575, 92, (232, 56, 58))
            def lauf(tz, y): e = t - tz; return (zx + 300 * e / .30 if e < 0 else zx + 40 + (250 if y < 800 else 170) * eout(e / .5), y - 20 * abs(sn(t * 9)) * (e > .5))
            xw, yw = lauf(WZ, 925); xl, yl = lauf(LZ, 765); xw > -200 and (t < WZ + .5 and Q.trail([(xw - 34 * i, yw) for i in range(9)], (140, 255, 120), 34, .6), welli(Q, xw, yw, 74, "joy")); xl > -200 and (t < LZ + .5 and Q.trail([(xl - 34 * i, yl) for i in range(9)], (90, 206, 255), 34, .6), licht_(Q, xl, yl, 74, "joy"))
            [Q.tag(tx, x - 74 - br, y, 40, f, tz + .5) for tx, x, y, f, tz, br in (("Schwerkraft", xw, yw, "gruen", WZ, 150), ("Licht", xl, yl, "gold", LZ, 80))]
            Q.burst(zx, 925, WZ, 26, "confetti", 420, 1.1, 2); Q.burst(zx, 765, LZ, 26, "confetti", 420, 1.1, 3); s_ = cl(t - WZ, 0, 1.7); Q.count(f"{s_:.1f} s".replace(".", ","), 540, 310, 190, WZ, None, "gold"); Q.tag("Unterschied nach 130 Mio. Jahren", 540, 440, 42, "dunkel", WZ + .1); tf = h("Fotofinish") - .05; tp(Q, "kamera", 860, 1080, .42, rot=-6 + 4 * sn(t * 3), sh=.3)
            if t > tf: e = t - tf; Q.halo(860, 1050, 520, (255, 255, 255), max(0, .45 - e * 2))
            oxi_g(Q, (150, 1168, .44), (270, 1178, .66), h[3], h.ende(3))
        ruhig(P, .74); nachhall(P)

    def kreis(P, t, oxi):
        h = KR; c1 = h[1] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # zwei erste Plaetze
            himmel(Q, (70, 40, 150), (236, 130, 120), 1., -100, 1300); Q.strahlen(540, 700, 1000, (255, 220, 150), 16, .20, 9); hp = lambda p: 34 * abs(sn(t * 5 + p)); tp(Q, "podest_zwei", 540, 975, .76, sh=.4); [Q.label("1", x, 1052, 92, (74, 60, 180)) for x in (388, 692)]
            licht_(Q, 388, 760 - hp(0), 96, "joy", (4, 0)); welli(Q, 692, 760 - hp(.6), 96, "joy", (-4, 0)); Q.tag("Licht", 388, 910, 52, "gold", h.a + .2); Q.tag("Schwerkraft", 692, 910, 44, "gruen", h("Schwerkraft") - .1); tp(Q, "professor_cheer", 978, 1130, .78, foot=True, sh=.35)
            Q.word("EINSTEIN HATTE RECHT", 540, 280, 104, h("Einstein") - .05, h("genauso") - .15, "cream", .010, "pop"); Q.word("GLEICH SCHNELL!", 540, 280, 138, h("genauso") - .1, None, "gold", .012, "pop"); Q.burst(540, 700, h("recht") - .05, 50, "confetti", 700, 1.4, 5); Q.burst(540, 560, h("schnell"), 40, "confetti", 700, 1.4, 6); oxi_an(Q, 130, 1165, .44)
        Q = P.teil(c1, None, "rechts")
        if Q:      # beide Fronten sind noch unterwegs, die Erde kreist um nichts
            sterne(Q, 1., 130, 1200, 21); bahn(Q, t); tn = h("gar") - .05; Q.word("KREIST UM NICHTS", 540, 270, 118, tn, None, "cream", .012, "pop"); Q.word("8 MINUTEN LANG", 540, 270, 130, h("8") - .1, tn - .1, "gold", .012, "pop"); Q.pfeil(650, 935, 588, 832, 13, (232, 222, 255), 1., tn); Q.tag("Hier ist nichts!", 650, 975, 54, "lila", tn); fq = front(t); [linie(Q, (CX + d * RX * fq * .74, CY - RY * fq * .67), (CX + d * (RX * fq * .74 + 60), CY - RY * fq * .67 - 60), 5, (255, 255, 255)) for d in (-1, 1) if t > h("noch")]; Q.tag("Licht", CX - RX * fq * .74 - 80, CY - RY * fq * .67 - 80, 48, "gold", h("noch") - .1); Q.tag("Schwerkraft", CX + RX * fq * .74 + 90, CY - RY * fq * .67 - 80, 48, "gruen", h("noch")); oxi_an(Q, 940, 1168, .44)
        ruhig(P, .74); nachhall(P)
    CX, CY, RX, RY, FE = 540, 745, 390, 255, 1.
    front = lambda q: FE * cl((q - KR[1] - 3.0 + 3.4) / (ANK - KR[1] - 3.0 + 3.4)); wi = lambda q: 4.35 + (q - ANK) * .36
    def bahn(P, t):
        kurve(P, ell(CX, CY, RX, RY), (150, 140, 220), 5, .8); leer(P, CX, CY, 92, 1); ringe(P, CX, CY, min(front(t), .995) if t < ANK else 1 + (t - ANK) * .5, RX, RY, 1 if t < ANK else max(0, 1 - (t - ANK) * 1.6)); w = wi(min(t, h_los)); x, y = CX + RX * cs(w), CY + RY * sn(w); d = 0.
        if t > h_los: e = t - h_los; d = 260 * e + 760 * e * e
        vx, vy = -RX * sn(w), RY * cs(w); n_ = math.hypot(vx, vy); vx, vy = vx / n_, vy / n_
        if t > h_los: linie(P, (x, y), (x + vx * 1500, y + vy * 1500), 5, (255, 170, 110), .6)
        hell = 1 - ss(ANK, ANK + .12, t); X, Y = x + vx * d, y + vy * d; d < 1500 and erde(P, X, Y, 96, "happy" if t < ANK else "wow", hell, t * 24, (math.degrees(math.atan2(CX - X, 420)), 12)); return x, y
    h_los = DU("fliegt") - .45
    def dunkel(P, t, oxi):
        h = DU; c1, c2 = h[1] - .02, h("geradeaus") - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:
            n = ss(NACHT, NACHT + .10, t); strandtag(Q, n); sx, sy = 740, 430
            if n < .95: Q.halo(sx, sy, 380, (255, 240, 180), .7 * (1 - n)); Q.planet("sun", sx, sy, 112, lon=t * 8); Q.eyes(sx, sy, 112, "happy", t); Q.tag("Noch hell:", 300, 215, 48, "dunkel", -9); Q.count(uhr(math.ceil(max(0, 6 * (NACHT - t) / (NACHT - h.a)))), 600, 232, 120, -9, None, "rot")
            else: Q.halo(560, 960, 420, (120, 160, 255), .32); schnuppe(Q, NACHT + .3, 420, 420, 420, 130)
            flirren(Q, .8, (255, 246, 210) if n < .5 else (150, 190, 255), 500, 1100); leute(Q, n < .5, n); Q.word("LICHT AUS!", 540, 280, 180, NACHT + .02, None, "eis", .02, "pop"); oxi_an(Q, 300, 1165, .54)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # beides kommt im selben Moment an
            sterne(Q, 1., 130, 1200, 21); Q.word("IM SELBEN MOMENT", 540, 245, 112, h("selben") - .15, None, "gold", .010, "pop"); Q.tag("Licht: weg", 345, 1100, 44, "gold", ANK); Q.tag("Schwerkraft: weg", 765, 1100, 44, "gruen", ANK + .05); x, y = bahn(Q, t); Q.burst(x, y, ANK, 34, "spark", 420, .8, 4); oxi_an(Q, 130, 1168, .44)
        Q = P.teil(c2, None, "rechts")
        if Q:      # die Erde rast ins Dunkle, der Mond kommt mit
            sterne(Q, .7, 100, 1200, 23); e = t - c2; [Q.trail([(1300 - (e * 1900 + i * 211) % 1700 + 60 * j, 250 + 74 * i) for j in range(6)], (200, 210, 255), 6, .5) for i in range(13)]; x, y = 640 + 60 * ss(DU[2] - .2, DU[2] + .2, t) + 26 * sn(t * 2), 700 + 20 * sn(t * 3.1); [Q.trail([(x - 215 - abs(d) * .35 - 34 * i, y + d + 3 * sn(i - t * 9 + d)) for i in range(9)], (255, 190, 130), 13, .6) for d in (-130, -50, 40, 125)]; erde(Q, x, y, 215, "wow", .10, t * 20, (40, 20), (5, 0)); mx, my = x + 330 * cs(t * 1.3 + 2.6), y + 110 * sn(t * 1.3 + 2.6); Q.halo(mx, my, 90, (120, 150, 230), .5); Q.planet("moon", mx, my, 46, sun=(60, 20)); Q.eyes(mx, my, 46, "wow", t)
            Q.word("GERADEAUS INS ALL", 540, 270, 118, h("geradeaus") - .05, h[2] - .2, "eis", .010, "pop"); Q.word("UPS!", 540, 290, 230, h[2], None, "rot", .03, "pop"); oxi_g(Q, (170, 1168, .48), (320, 1180, .84), h[2], h.ende(2) + 9)
        ruhig(P, .74); nachhall(P)

    def ende(P, t, oxi):
        h = EN; c1, c2 = h("Und") - .14, h("8") - .16; Q = P.teil(h.a, c1, None, "links")
        if Q:      # die Sonne kommt aus dem Hut und fliegt weit weg an ihren alten Platz
            sterne(Q, 1., 130, 1250); hx, hy = 640, 1010; e = t - RAUS; ax, ay = 400, 480; ank = h("zurück") + .05; u = cl(e / (ank - RAUS)) if e > 0 else 0; leer(Q, ax, ay, 82, 1 - ss(ank - .1, ank + .1, t))
            wk = sn(t * 34) * 5 * ss(h.a + .1, RAUS, t) * (e < 0); 
            if e > 0: Q.halo(hx, hy - 130, 420, (255, 210, 110), .9 * max(0, 1 - e * .9)); x, y = lerp(hx, ax, u ** .9), lerp(hy - 140, ay, 1 - (1 - u) ** 2) - 60 * sn(pi * u); R = lerp(190, 78, u) * min(1, .3 + e * 5); Q.halo(x, y, R * 2.5, (255, 190, 80), .8); Q.planet("sun", x, y, R, lon=t * 14); Q.eyes(x, y, R, "joy", t); Q.trail([(lerp(hx, x, i / 9), lerp(hy - 140, y, i / 9)) for i in range(10)], (90, 206, 255), 18, .5 * (1 - u * .6))
            else: Q.halo(hx, hy - 110, 240, (255, 210, 110), .7 * ss(h.a, RAUS, t))
            tp(Q, "zauberhut", hx, hy, .98 * (1 + .03 * sn(t * 30) * (e < 0) + .10 * math.exp(-max(0, e) * 6) * (e > 0)), rot=wk, sh=.4); Q.burst(hx, hy - 150, RAUS, 50, "star", 720, 1.2, 9); Q.burst(ax, ay, ank, 24, "spark", 260, .7, 4); buehne(Q)
            Q.word("TADAAA!", 540, 270, 190, RAUS, None, "gold", .02, "pop"); Q.tag("150 Mio. km weit weg", 440, 612, 46, "dunkel", ank); oxi_an(Q, 225, 1168, .62)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # das neue Licht muss erst wieder reisen
            sterne(Q, 1., 120, 1200, 31); ax, ay = 230, 470; Q.halo(ax, ay, 230, (255, 190, 80), .8); Q.planet("sun", ax, ay, 88, lon=t * 9); Q.eyes(ax, ay, 88, "happy", t); q = .30 + .10 * (t - c1); kurve(Q, ell(ax, ay, 620 * q, 620 * q), GOLD, 11, .95, .8); kurve(Q, ell(ax, ay, 620 * q - 22, 620 * q - 22), GRUEN, 11, .95, .6); x, y = 800 + 24 * (t - c1), 920 - 14 * (t - c1); [Q.trail([(x - 140 + d * .3 - 24 * i, y + 40 + d + 11 * i) for i in range(8)], (255, 190, 130), 10, .6) for d in (-70, 0, 60)]; erde(Q, x, y, 140, "think" if False else "sad", .08, t * 20, (40, 20), (-5, 4)); Q.word("UND JETZT?", 540, 270, 160, h("Und") - .05, None, "cream", .014, "pop"); Q.tag("Neues Licht", ax + 210, ay + 190, 50, "gold", c1 + .15); oxi_an(Q, 170, 1168, .48)
        Q = P.teil(c2, None, "rechts")
        if Q:      # alle warten im Dunkeln
            strandtag(Q, 1); Q.halo(560, 960, 420, (120, 160, 255), .32); [schnuppe(Q, c2 + a, x, y, 420, 130) for a, x, y in ((.05, 560, 520), (.45, 160, 430), (.85, 640, 420), (1.3, 90, 500))]; schnuppe(Q, h("nichts") + .5, 560, 300, 400, 150); flirren(Q, 1.5, (170, 205, 255), 480, 1130); tp(Q, "sonnenschirm", 905, 860, .78, (.62, .46, .40), sh=.3); tp(Q, "liegestuhl", 800, 1040, .62, (.62, .46, .40), sh=.4, flip=True); [tp(Q, nm, x, y, s, (.66, .50, .44), foot=True, sh=.35) for nm, x, y, s in (("frau_think", 640, 1080, .72), ("junge_idle", 955, 1130, .70))]
            Q.tag("Noch dunkel:", 300, 330, 48, "dunkel", c2 + .1); Q.count(uhr(500 - (t - c2)), 630, 342, 130, c2 + .1, None, "gold"); Q.word("NICHTS.", 540, 520, 200, h("nichts") - .06, None, "eis", .03, "pop"); oxi_an(Q, 300, 1168, .58)
        ruhig(P, .74); nachhall(P)

    L_, R_ = (235, 1165, .66), (900, 1165, .50)      # Plaetze nur fuer die Blickrichtung
    return dict(
        mood="playful_2", counter=None, theme=dict(hook="space", licht="space", newton="dusk", einstein="cold", messung="deep", kreis="space", dunkel="s8_nacht", ende="space"), trans=dict(licht="left", newton="left", einstein="right", messung="left", kreis="right", dunkel="left", ende="left"),
        scenes=dict(hook=hook, licht=licht, newton=newton, einstein=einstein, messung=messung, kreis=kreis, dunkel=dunkel, ende=ende),
        cam=[(0, (0, 0, 1.0)), (WEG, (0, 0, 1.03)), (HK[1], (0, 0, 1.0)), (KR[1], (0, 0, 1.0)), (DU.a - .3, (0, 0, 1.05)), (DU.a, (0, 0, 1.0)), (EN("8") - .1, (0, 0, 1.0)), (T, (0, 0, 1.07))], shake=[(WEG, 12), (REISS, 8), (KNALL, 18), (NACHT, 12), (ANK, 10), (RAUS, 12)], blur=[], warp=[], flash=[(WEG, .22), (KNALL, .28), (ME("Fotofinish") - .05, .35)],
        oxi=oxi_plan(V, [(0, L_, "pointL", "joy", dict(zu=(620, 620))), (WEG - .35, None, "up", "wow", dict(zu=(620, 620))), (WEG + .3, None, "point", "joy", dict(zu=(620, 620), huepf=True)), (HK[1] - .1, R_, "think", "think", dict(zu=(540, 660))), (HK("dunkel") - .1, None, "shock", "wow", dict(zu=(400, 700))),
                         (LI.a, (160, 1165, .42), "point", "happy", dict(zu=(560, 760))), (LI("unterwegs") - .1, None, "up", "joy", dict(zu=(600, 850))), (LI[1] - .1, (300, 1165, .50), "hips", "happy", dict(zu=(640, 500))), (LI("ganz"), None, "thumbs", "joy", dict(zu=(640, 500))), (LI[2] - .1, (330, 1175, .80), "talk", "joy", dict(zu=(700, 700), huepf=True)),
                         (NE.a, (925, 1165, .46), "think", "think", dict(zu=(560, 640))), (NE("gar"), None, "shock", "wow", dict(zu=(560, 640), huepf=True)), (NE("Wie") - .1, (470, 1170, .80), "up", "joy", dict(zu=(640, 500))), (REISS + .05, None, "shock", "wow", dict(zu=(900, 420), huepf=True)),
                         (EI.a, (180, 1168, .50), "side", "wow", dict(zu=(560, 700))), (EI("Auch"), None, "point", "wow", dict(zu=(560, 640))), (EI("Wer") - .1, (545, 1180, .40), "shrug", "think", dict(zu=(540, 600))),
                         (ME.a, (160, 1165, .46), "side", "happy", dict(zu=(540, 680))), (KNALL + .05, None, "shock", "wow", dict(zu=(540, 680), huepf=True)), (ME[1] - .1, (960, 1168, .38), "pointL", "wow", dict(zu=(540, 800))), (ME("fast") - .1, (130, 1168, .38), "wave", "joy", dict(zu=(600, 700))), (ME[2] - .1, (560, 1175, .36), "up", "joy", dict(zu=(400, 600))), (ME("lagen") - .1, (150, 1168, .44), "point", "wow", dict(zu=(600, 800))), (ME[3] - .1, (300, 1178, .78), "up", "joy", dict(zu=(700, 800), huepf=True)),
                         (KR.a, (130, 1165, .44), "wave", "joy", dict(zu=(540, 760), huepf=True)), (KR("genauso"), None, "thumbs", "joy", dict(zu=(540, 760))), (KR[1] - .1, (940, 1168, .44), "sideL", "happy", dict(zu=(540, 690))), (KR("gar") - .1, None, "shrug", "wow", dict(zu=(540, 690))),
                         (DU.a, (300, 1165, .54), "hips", "happy", dict(zu=(640, 420))), (NACHT + .05, None, "shock", "wow", dict(zu=(640, 420), huepf=True)), (DU[1] - .1, (130, 1168, .44), "point", "wow", dict(zu=(700, 900))), (DU("geradeaus") - .1, (170, 1168, .48), "shock", "sad", dict(zu=(600, 700))), (DU[2] - .1, (320, 1180, .84), "talk", "wow", dict(zu=(600, 600), huepf=True)),
                         (EN.a, (225, 1168, .62), "pointL", "think", dict(zu=(640, 900))), (RAUS + .05, None, "up", "joy", dict(zu=(420, 500), huepf=True)), (EN("Und") - .1, (170, 1168, .48), "point", "happy", dict(zu=(600, 700))), (EN("8") - .1, (300, 1168, .58), "think", "think", dict(zu=(640, 400))), (EN("nichts") - .1, None, "shrug", "sad", dict(zu=(560, 500))), (T - .8, None, "shrug", "meh", dict(zu=(540, 700)))],
                     hops=[], spins=[], props=[["zylinder", -1, EN.a - .02], ["zauberstab", -1, T + 1]]),
        sfx=ton("sonne-820-3d", dazu=[(.02, "whoosh", .30), (WEG, "pop", .5), (KNALL, "impact", .5), (NACHT, "impact", .45)]))
