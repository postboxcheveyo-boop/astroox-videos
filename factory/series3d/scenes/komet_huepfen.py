"""komet-huepfen: Extremtest im 3D-Look (23.12.2026). Auf dem Kometen Tschuri wiegt man rund 1 Gramm; ein Huepfer reicht, und man kommt nie wieder runter.
Zum Wiederverwenden: fenster() Bildfenster mit eigener Farbwelt · sucher() Kamerasucher · leine() Seil als Kurve · weg() Bahn, durchgezogen oder gestrichelt · huepf() Astronaut springt und rudert."""
import math, cv2, numpy as np, bausteine, ablaeufe
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, cl, prop
sn, cs, pi = math.sin, math.cos, math.pi
GM = 666.0      # m^3/s^2, Komet 67P
_c = {}

# ------------------------------------------------------------------ Werkzeuge
def linie(P, W_, th, rgb, a=1.):
    q = np.array([P.xy(x, y)[:2] for x, y in W_]) * 8
    if len(q) > 1: ov = P.img.copy() if a < .98 else P.img; cv2.polylines(ov, [q.astype(np.int32)], False, rgb[::-1], max(1, int(th * P.cam[2])), cv2.LINE_AA, 3); a < .98 and cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)
def bez(a, b, c, n=40): return [((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * b[0] + u * u * c[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * b[1] + u * u * c[1]) for u in np.linspace(0, 1, n)]
def leine(P, a, c, durch, th=11):
    """Leine von a nach c, durch = wie weit sie durchhaengt (Pixel, 0 = straff)"""
    m = ((a[0] + c[0]) / 2 + durch * .55, (a[1] + c[1]) / 2 + durch); W_ = bez(a, m, c); linie(P, W_, th + 7, (92, 40, 10)); linie(P, W_, th, (255, 176, 40)); linie(P, [(x - 2, y - 2) for x, y in W_], th * .3, (255, 232, 160))
def weg(P, W_, k, rgb, th=9, strich=False, a=1.):
    """Bahn bis zum Anteil k; strich = gestrichelt (nur gedacht)"""
    n = int(len(W_) * cl(k))
    if n < 2: return
    if not strich: linie(P, W_[:n], th + 6, (24, 16, 44), .6 * a); linie(P, W_[:n], th, rgb, a); return
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(W_), axis=0).T))]
    for d in np.arange(0, L[n - 1] - 24, 46): i, j = np.searchsorted(L, d), np.searchsorted(L, d + 26); linie(P, W_[i:max(i + 2, j)], th, rgb, a)
def fenster(P, x, y, w, h, name, fn, t0=None, rand=(244, 241, 250)):
    """Bildfenster mit eigenem Hintergrund (Farbwelt name), fn(P) zeichnet darin"""
    k = 1. if t0 is None else back((P.t - t0) / .4, 1.4) if P.t > t0 else 0
    if k < .02: return
    X, Y, z = P.xy(x, y); w2, h2 = w * z * k / 2, h * z * k / 2; H, W = P.img.shape[:2]; r = [int(v) for v in (X - w2, Y - h2, X + w2, Y + h2)]; b = [max(0, r[0]), max(0, r[1]), min(W, r[2]), min(H, r[3])]
    if b[2] - b[0] < 4 or b[3] - b[1] < 4: return
    if name not in _c: o, u = (np.array(S3.THEMES[name][i][::-1], np.float32) for i in (0, 1)); g = np.linspace(0, 1, 256)[:, None, None]; _c[name] = np.repeat((o * (1 - g) + u * g), 4, 1).astype(np.uint8)
    ck = ("mask", r[2] - r[0], r[3] - r[1])
    def rr(im, q, rad_, col): cv2.rectangle(im, (q[0] + rad_, q[1]), (q[2] - rad_, q[3]), col, -1); cv2.rectangle(im, (q[0], q[1] + rad_), (q[2], q[3] - rad_), col, -1); [cv2.circle(im, c, rad_, col, -1, cv2.LINE_AA) for c in ((q[0] + rad_, q[1] + rad_), (q[2] - rad_, q[1] + rad_), (q[0] + rad_, q[3] - rad_), (q[2] - rad_, q[3] - rad_))]
    rd = max(4, min(44, int(min(w2, h2) * .5))); rr(P.img, (r[0] - 12, r[1] - 2, r[2] + 12, r[3] + 24), rd + 10, (40, 18, 24)); rr(P.img, (r[0] - 11, r[1] - 11, r[2] + 11, r[3] + 11), rd + 10, rand[::-1]); alt = P.img.copy()
    P.img[b[1]:b[3], b[0]:b[2]] = cv2.resize(_c[name], (r[2] - r[0], r[3] - r[1]))[b[1] - r[1]:b[3] - r[1], b[0] - r[0]:b[2] - r[0]]; fn(P); m = np.zeros((H, W), np.uint8); rr(m, r, rd, 255); s = (slice(b[1], b[3]), slice(b[0], b[2])); mm = (m[s].astype(np.float32) / 255)[..., None]; neu = P.img[s].copy(); P.img[:] = alt; P.img[s] = (neu * mm + alt[s] * (1 - mm)).astype(np.uint8)
def sterne(P, seed, n, x0, x1, y0, y1):
    r = np.random.default_rng(seed)
    for _ in range(n): X, Y, z = P.xy(r.uniform(x0, x1), r.uniform(y0, y1)); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(r.uniform(1.2, 3.6) * 8), (235, 225, 210), -1, cv2.LINE_AA, 3)
def feld(P, y=1347, sc=1.08, flip=False, dx=0., tint=(1.22, 1.18, 1.2)):
    """Kometenboden ueber die ganze Breite, y = Bildmitte des Bodens"""
    sp = prop("kometfeld")["spr"][0]; X, Y, z = P.xy(540 + dx, y); S3.blit(P.img, sp, X, Y, sc * z, 0, 1, sx=-1 if flip else 1, tint=tint); u = int(Y + sp.h * sc * z / 2 - 4); H = P.img.shape[0]
    if 0 < u < H: P.img[u:] = P.img[max(0, u - 1):u].mean((0, 1)).astype(np.uint8)
def tschuri(P, x, y, sc, rot=0., a=1., frame=None, licht=.5, tint=(1.2, 1.17, 1.2)):
    q = prop("tschuri"); f = int(P.t * 14) % q["n"] if frame is None else int(frame) % q["n"]; sp = q["spr"][f]; X, Y, z = P.xy(x, y); licht and P.halo(x, y, 640 * sc, (120, 130, 255), licht); S3.blit(P.img, sp, X, Y, sc * z, rot, a, tint=tint)
def huepf(P, x, yf, sc, e, rot=0., a=1., sh=.35):
    """Astronaut: e = Sekunden seit dem Ausholen (Absprung bei e = .36), danach rudert er in der Luft. yf = Fuesse"""
    f = 0 if e < 0 else e * 30 if e < .62 else 16 + ((e - .5333) * 26) % 30; P.p("astronaut_huepft", x, yf - 337 * sc, sc, None, frame=int(f // 2 * 2), rot=rot, a=a, sh=sh)
def staub(P, x, y, t0, n=22, breit=300, hoch=190, dauer=1.6, gr=1., seed=2, farbe=(.60, .54, .57)):
    r = np.random.default_rng(seed); sp = prop("wolke")["spr"][0]
    for i in range(n):
        u = (P.t - t0 - .01 * i) / (dauer * r.uniform(.6, 1.2)); w = r.uniform(-1, 1); hh = r.uniform(.2, 1); s = r.uniform(.10, .30) * gr
        if 0 < u < 1: X, Y, z = P.xy(x + w * breit * eout(u, 2), y - hh * hoch * eout(u, 2)); S3.blit(P.img, sp, X, Y, s * z * (.4 + .9 * u), 0, .8 * (1 - u) ** 1.3, tint=farbe)
def brocken(P, x, y, t0, n=16, v=300, seed=5, sc=.16):
    """kleine Steine fliegen langsam weg und fallen nicht zurueck"""
    r = np.random.default_rng(seed)
    for i in range(n):
        e = P.t - t0; a_ = r.uniform(-2.9, -.25); q = r.uniform(.4, 1); w = r.uniform(-90, 90); s = r.uniform(.3, 1) * sc
        if e > 0: P.p("mondgestein", x + cs(a_) * v * q * e ** .8, y + sn(a_) * v * q * e ** .8, s, None, rot=w * e, a=cl(1.7 - e), sh=0, frame=i * 5, )
def sucher(P, x, y, w, h, k=0., t0=None):
    """Kamerasucher: Ecken, Kreuz; k = 0 sucht (weiss), 1 = gefunden (gruen)"""
    c = tuple(lerp(a_, b_, k) for a_, b_ in zip((255, 255, 255), (110, 255, 140))); L = min(w, h) * .22
    for q, r in ((-1, -1), (1, -1), (-1, 1), (1, 1)): X, Y = x + q * w / 2, y + r * h / 2; linie(P, [(X - q * L, Y), (X, Y), (X, Y - r * L)], 18, (16, 12, 30), .6); linie(P, [(X - q * L, Y), (X, Y), (X, Y - r * L)], 10, c)
    linie(P, [(x - 24, y), (x + 24, y)], 5, c); linie(P, [(x, y - 24), (x, y + 24)], 5, c)
    if sn(P.t * 9) > -.3: X, Y, z = P.xy(x - w / 2 + 34, y - h / 2 + 34); cv2.circle(P.img, (int(X), int(Y)), int(13 * z), (50, 50, 250), -1, cv2.LINE_AA)
def dunkel(P, k, loch=None):
    """Bild abdunkeln (k = 0..1), loch = (x, y, w, h) bleibt hell mit weichem Rand"""
    H, W = P.img.shape[:2]; m = np.full((H // 4, W // 4), 1 - k, np.float32)
    if loch: X, Y, z = P.xy(loch[0], loch[1]); w, h = loch[2] * z / 2, loch[3] * z / 2; cv2.rectangle(m, (int((X - w) / 4), int((Y - h) / 4)), (int((X + w) / 4), int((Y + h) / 4)), 1., -1); m = cv2.GaussianBlur(m, (0, 0), 5)
    m = cv2.resize(m, (W, H))[..., None]; P.img[:] = (P.img * (m * np.array((1., .97, .94), np.float32) + (1 - m) * .0)).astype(np.uint8)
def abb(P, y0, y1, k=1.):
    """nach unten ins Dunkle auslaufen lassen (y0 bis y1), darunter bleibt es dunkel"""
    H = P.img.shape[0]; y1 = max(y0 + 2, min(H, y1)); g = 1 - .92 * k * ss_(np.linspace(0, 1, y1 - y0))[:, None, None]; P.img[y0:y1] = (P.img[y0:y1] * g).astype(np.uint8)
    if y1 < H and k > .5: P.img[y1:] = P.img[y1 - 3:y1].mean((0, 1)).astype(np.uint8)
def ss_(x): return x * x * (3 - 2 * x)
def uhr(P, x, y, sc, s, **k): P.p("stoppuhr", x, y, sc, None, frame=int(round(s)) % 60, **k)

def direct(V):
    Z = worte(V); T = V.dur; H, DA, S1, S2, S3_, PH, AB, SP, SC, EN = (Z[k] for k in ("hook", "da", "stufe1", "stufe2", "stufe3", "philae", "abprall", "spalte", "schaum", "ende"))

    def hook(P, t, oxi):     # Absprung, Kamera fliegt mit, der Komet bleibt unter ihm zurueck
        h = H; t1 = h[1] - .12; Q = P.teil(h.a, t1, None, "oben")
        if Q:
            ab = h("Hüpf") + .36; e = t - ab; k = max(0, e); f = 1500 * ein(k / 1.15, 2); zs = ss(.55, 1.15, k)      # Boden faehrt weg, der ganze Komet kommt von unten
            if zs > .01: s = .30 + 1.75 * (1 - eout((k - .5) / 2.3, 3)); tschuri(Q, 540 + 110 * eout(k / 2.4, 2), 1015 + 900 * (1 - eout((k - .5) / 1.3, 3)), s, 14 * (1 - eout((k - .5) / 2.4, 2)), licht=.55 * zs)
            if f < 1300: feld(Q, 1347 + f)
            staub(Q, 540, 1090 + f, ab, 16, 260, 120, 1.0); brocken(Q, 540, 1080 + f, ab, 12, 300)
            r = eout(k / 2.6, 2); y = 1110 - 75 * eout(k / .8, 2) - 180 * r; huepf(Q, 540 - 60 * r, y, .92 - .38 * ss(.5, 2.4, k), t - ab + .36, -26 * r * sn(k * 1.1) + 10 * r)
            if 0 < k < 1.6: [Q.trail([(540 + dx, y + 30 + 60 * j) for j in range(5, -1, -1)], (150, 210, 255), 9, .55 * (1 - k / 1.6)) for dx in (-150, 150, -70, 70)]
            Q.word("EIN HÜPFER", 540, 330, 168, -2, h("und") + .05, "gold", shine=.8); Q.word("NIE WIEDER", 540, 270, 150, h("nie") - .1, None, "cream"); Q.word("RUNTER!", 540, 425, 190, h("runter") - .15, None, "rot")
        Q = P.teil(t1, None, "unten")
        if Q: feld(Q, 1380, flip=True); Q.p("astronaut_klammert", 560, 1135, .80, None, fps=26, anchor="foot", sh=.3); Q.word("WIE BLEIBST", 540, 280, 138, h("bleibst") - .3, None, "cream"); Q.word("DU UNTEN?", 540, 440, 178, h("hier") - .1, None, "gold"); brocken(Q, 440, 1080, h("bleibst"), 9, 210, 3)
        oxi()

    def da(P, t, oxi):     # der ganze Komet, Massband, dann neben der Badeente
        h = DA; te = h("geformt") - .12; k = ss(te, te + .5, t); ho = 110 * ss(h[1] - .4, h[1] + .05, t); x, y, s = lerp(540, 285, k), lerp(730, 690, k) - ho, lerp(.88, .56, k) * (1 + .5 * (1 - eout((t - h.a) / .9, 3))); q = back((t - h("Badeente") - .25) / .4, 1.6) if t > h("Badeente") + .25 else 0
        P.halo(540, 720, 700, (110, 90, 255), .35)
        tschuri(P, x, y + 8 * sn(t * 1.6) - 20 * ho / 110 * sn(t * 5.5), s, 3 * sn(t * 1.1) - 6 * ho / 110 * sn(t * 5.5), frame=(30 + 14 * sn(t * .8)) if k < .5 else 0, licht=.6)
        P.word("TSCHURI", 540, 320, 190, h("Tschuri") - .12, te, "gold")
        P.dim(150, 930, 1125, h("Gut") - .05, te - .05, 1.); P.tag("gut 4 km", 540, 1125, 62, "blau", h("4") - .08, te)
        if t > te: P.p("badeente", 800, 700 - ho + (8 + 22 * ho / 110) * sn(t * (1.6 if ho < 1 else 5.5) + 1), 1.02, h("eine") - .15, None, frame=0, inn="drop", rot=9 * ho / 110 * sn(t * 5.5)); [P.burst(800, 420, h[1] + .5 + .55 * j, 16, "heart", 330, .9, 3 + j) for j in range(3)]; P.word("=", 548, 700 - ho, 180, h("Badeente") - .02, h[1] - .3, "cream", inn="pop")
        if q > .02:      # der Komet bekommt ein Entengesicht
            hx, hy = x - 171 * s, y - 192 * s + 8 * sn(t * 1.6); P.eyes(hx - 8, hy - 6, 178 * s * q, "wow" if t > h[1] else "happy", t); X, Y, z = P.xy(hx - 172 * s, hy + 42 * s); c = np.array([(-88, 6), (-30, -34), (34, -26), (34, 34), (-30, 36)]) * s * q * z * 1.25 + (X, Y); cv2.fillPoly(P.img, [np.int32((c + (0, 7)) * 8)], (20, 60, 150), cv2.LINE_AA, 3); cv2.fillPoly(P.img, [np.int32(c * 8)], (40, 128, 255), cv2.LINE_AA, 3); cv2.polylines(P.img, [np.int32([c[0] * 8, (c[2] * .5 + c[3] * .5) * 8])], False, (24, 78, 190), 4, cv2.LINE_AA, 3)
            P.burst(hx, hy, h("Badeente") + .28, 22, "star", 260, .8, 4)
        P.tag("QUAK?", 330, 290, 74, "gelb" if False else "gold", h[1] + .25, None, rot=-6)
        oxi()

    def stufe1(P, t, oxi):     # Digitalwaage auf dem Kometen, daneben die Bueroklammer daheim
        h = S1; te = h("daheim") - .15; k = ss(te, te + .45, t); feld(P, 1400, dx=-60 * k); x, s = lerp(540, 285, k), lerp(.94, .70, k); yw = lerp(1000, 1060, k); P.halo(x, yw - 300 * s, 520 * s, (120, 200, 255), .45)
        P.p("waage_digital", x, yw, s * 1.05, None, sh=.5); g = h("Gramm"); u = ss(h("wiegst") - .1, g - .10, t); v = 80000 ** (1 - u); huepf(P, x, yw - 66 * s * 1.05 + 14 - 10 * max(0, sn(t * 5)) * u, s * .92, -1)
        P.label(f"{int(v):,}".replace(",", "'") + " g", x, yw + 100 * s * 1.05, int(74 * s), (130, 255, 170) if u >= 1 else (255, 214, 120)); P.burst(x, yw + 80 * s, g - .05, 22, "spark", 360, .7, 3)
        P.word("1 GRAMM", 540, 325, 200, h("1") - .1, te, "gold"); P.tag("auf Tschuri", 285, 385, 50, "lila", te + .2)
        def erde(P): P.p("boden_wiese", 795, 1080, .62, None, sh=0); P.p("waage_digital", 795, 985, .62, None, sh=.4); P.p("bueroklammer", 795, 985 - 41, .50, h("Büroklammer") - .22, None, anchor="foot", inn="drop", fps=22); P.label("1 g" if t > h("Büroklammer") + .1 else "0 g", 795, 985 + 62, 46, (130, 255, 170))
        fenster(P, 795, 780, 440, 660, "tag", erde, te + .05); P.tag("daheim", 795, 420, 50, "gruen", te + .3)
        oxi()

    def stufe2(P, t, oxi):     # Fallrennen in zwei Fenstern, danach in Echtzeit
        h = S2; t1 = h[1] - .16; Q = P.teil(h.a, t1, None, "links"); y0, y1 = 690, 985; te, tk = h("Erde"), h("Hier"); tz = h("Minuten") + .12
        if Q:
            def links(P):
                e = t - te; P.p("boden_wiese", 285, 1090, .62, None, sh=0); P.p("junge_shock" if e > .1 else "junge_hold", 180, 1040, .62, None, anchor="foot"); y = y0 if e < 0 else y0 + (y1 - y0) * (e / .51) ** 2 if e < .51 else y1 - 90 * abs(sn((e - .51) * 7)) * math.exp(-(e - .51) * 2.6); P.p("fussball", 370, y, .23, None, frame=0, rot=60 * cl(e))
            def rechts(P):
                sterne(P, 5, 26, 560, 1030, 420, 820); feld(P, 1210, .62, dx=255); huepf(P, 700, 1040, .56, -1); s = 125 * ss(tk, tz, t) ** 1. if t > tk else .5 * cl((t - te) / .51); y = y0 + (y1 - y0) * min(1, .5 * GM / 2000 ** 2 * s * s / 1.3); P.p("fussball", 888, y, .23, None, frame=0)
                P.trail([(888, y0 - 20 + (y - y0) * j / 6) for j in range(7)], (255, 200, 120), 6, .5)
            fenster(Q, 285, 760, 460, 680, "tag", links); fenster(Q, 795, 760, 460, 680, "deep", rechts)
            Q.word("ERDE", 285, 325, 92, h.a + .1, None, "gruen", inn="pop"); Q.word("TSCHURI", 795, 325, 92, h.a + .2, None, "lila", inn="pop"); s = 120 * ss(tk, tz, t)
            e = cl((t - te) / .51) * .5; uhr(Q, 140, 520, .32, e * 60 * 2 if e < .5 else 30); Q.tag(f"{e:.1f} s".replace(".", ","), 285, 1145, 62, "gruen" if e >= .5 else "dunkel")
            uhr(Q, 660, 520, .32, s % 60, rot=4 * sn(t * 34) * (tk < t < tz)); Q.tag(f"{int(s) // 60}:{int(s) % 60:02d} min" if t > tk else f"{e:.1f} s".replace(".", ","), 795, 1145, 62, "rot" if s >= 119.9 else "dunkel"); Q.tag("Zeitraffer", 880, 480, 36, "blau", tk, None)
            Q.burst(888, y1, tz - .06, 18, "spark", 200, .6, 6); Q.burst(370, y1, te + .5, 18, "spark", 200, .6, 7)
        Q = P.teil(t1, None, "rechts")
        if Q:      # Echtzeit: nach 10 s ist der Ball erst knapp 1 cm gesunken
            feld(Q, 1400, flip=True); s = 7 + (t - t1) * 1.5; yb = 560 + min(12, .5 * 1.665e-2 * s * s * 7); Q.p("fussball", 690, yb, .78, None, frame=0, float_=0); [Q.trail([(690 + dx, 330 + 14 * j) for j in range(5)], (255, 200, 130), 6, .35) for dx in (-80, 0, 80)]
            Q.pfeil(690, 830, 690, 900 + 14 * sn(t * 5), 12, (110, 220, 255), .8); uhr(Q, 900, 420, .40, s); Q.tag("nach 10 s: knapp 1 cm", 770, 1000, 44, "blau", t1 + .25)
        oxi()

    def stufe3(P, t, oxi):     # Absprung, Schritttempo, Bahn ohne Rueckkehr, 5 cm auf der Erde
        h = S3_; t1, t2, t3 = h("Schon") - .05, h("Komet") - .06, h[1] - .10; Q = P.teil(h.a, t1, None, "links")
        if Q: ab = h("hüpf") + .12; e = max(0, t - ab); feld(Q, 1347 + 260 * ein(e / .6, 2)); staub(Q, 560, 1090, ab, 14, 260, 120, .9); brocken(Q, 560, 1080, ab, 12, 380); huepf(Q, 560, 1110 - 620 * ein(e / .75, 1.3) - 60 * eout(e / .2), .92, t - ab + .36, 10 * e); Q.word("HÜPF!", 540, 320, 220, h("hüpf") - .08, None, "gold")
        Q = P.teil(t1, t2, "rechts", "unten")
        if Q:
            Q.halo(720, 640, 460, (90, 190, 255), .5); q = eout((t - t1 - .1) / .6, 3); Q.p("tacho", 740, 640, .50, None); Q.p("tacho_nadel", 740, 640, .50, None, rot=-135 + 270 * .18 * q + 2 * sn(t * 20)); Q.p("spaziergaenger", 330, 1120, 1.02, None, anchor="foot", fps=36); Q.p("wippe_brett", 330, 1140, 1.0, None, sh=0) if False else None; Q.tag("3,6 km/h", 740, 880, 74, "orange", t1 + .1); Q.word("SCHRITTTEMPO", 540, 300, 130, h("Schritttempo") - .1, None, "cream", .02)
        Q = P.teil(t2, t3, "oben", "rechts")
        if Q:      # Bahn verlaesst den Kometen
            u = eout((t - t2 - .05) / 1.6, 2); tschuri(Q, 420, 990, .50, -4, frame=0, licht=.55); W_ = bez((375, 830), (500, 640), (930, 470), 60); i = int(59 * u); weg(Q, W_, u, (255, 190, 70), 10)
            for a_ in range(3): r = ((t * .9 + a_ / 3) % 1); y_ = lerp(W_[i][1], 860, .25 + .75 * r); x_ = lerp(W_[i][0], 420, .25 + .75 * r); Q.halo(x_, y_, 26, (120, 170, 255), .8 * (1 - u) * sn(pi * r))
            huepf(Q, W_[i][0], W_[i][1] + 130 * .42, .40 - .10 * u, .62 + (t - t2), 60 * u); Q.tag("3,6 km/h", W_[i][0] - 215 + 40 * u, W_[i][1] - 60 * u + 10, 46, "orange", t2 + .1); Q.word("ZU SCHNELL!", 540, 290, 150, h("nicht") - .1, None, "rot")
        Q = P.teil(t3, None, "links")
        if Q:      # Erde: 5 cm neben dem Lineal, im richtigen Verhaeltnis zum Schuh (28 cm)
            hz = h("5") - .10; e = t - hz; g = lambda e_, d=.16: eout(e_ / .20, 2) if 0 < e_ < .20 else 1. if .20 <= e_ < .20 + d else 1 - ein((e_ - .20 - d) / .20, 2) if .20 + d <= e_ < .40 + d else 0; hp = max(g(e, .80), g(t - h("Erde"))); K = 19.5      # 19,5 px = 1 cm
            himmel(Q, "tag", ss(t3 - .3, t3 + .15, t)); Q.p("wiesenfeld", 540, 1380, 1.08, None, sh=0); Q.halo(540, 800, 600, (255, 250, 220), .25); by = 1005; gr = K * 28 / (2.8 * 1000 / 3.5); linie(Q, [(150 + 6 * j, by) for j in range(125)], 5, (40, 90, 40), .5); Q.p("lineal", 830, by - 437 * K / 87.5, K / 87.5, None, sh=.4)
            y5 = by - 5 * K; a5 = cl((t - hz) / .2); linie(Q, [(150, y5), (965, y5)], 5, (255, 90, 60), .85 * a5); a5 > .5 and [Q.pfeil(940, by - 2.5 * K, 940, z_, 7, (60, 90, 255)) for z_ in (y5, by)]; Q.word("5 cm", 730, 330, 200, hz, None, "gold", inn="pop"); Q.tag("mit gleichem Schwung", 540, 1120, 48, "gruen", h("damit") - .05); X, Y, z = Q.xy(455, by + 8); ov = Q.img.copy(); cv2.ellipse(ov, (int(X), int(Y)), (int(290 * z), int(26 * z)), 0, 0, 360, (24, 70, 26), -1, cv2.LINE_AA); cv2.addWeighted(ov, .45, Q.img, .55, 0, Q.img); Q.p("turnschuhe", 455, by - 5 * K * hp - (.80 + 1.75) * 285.7 * gr + 6, gr, None, sh=0); Q.burst(455, y5, hz + .2, 18, "spark", 460, .6, 3)
        oxi()

    def philae(P, t, oxi):     # Philae sinkt; zwei Harpunen; sie zuenden nicht
        h = PH; t1, t2 = h("Zwei") - .15, h[1] - .12; Q = P.teil(h.a, t1, None, "links")
        if Q:
            u = cl((t - h.a) / (t1 - h.a)); feld(Q, 1420); Q.p("rosetta", 850 - 40 * u, 340 - 30 * u, .50, None, sh=.2, float_=6); y = lerp(420, 800, u ** 1.1); Q.trail([(470 + 60 * (1 - j / 6), y - 420 + 60 * j) for j in range(6)], (255, 190, 110), 8, .45)
            Q.p("philae_genau", 500, y, .62, None, rot=4 * sn(t * 1.5), fps=20); Q.halo(500, y - 40, 330, (120, 170, 255), .25); Q.word("2014", 300, 300, 190, h("2014") - .1, None, "gold"); Q.tag("Philae", 800, y - 40, 66, "blau", h("Philae") - .08); Q.tag("100 kg, 1 m gross", 800, y + 50, 38, "dunkel", h("Philae") + .15) if False else None; Q.tag("fast verloren!", 780, y + 70, 48, "rot", h("verloren") - .1, rot=-4)
        Q = P.teil(t1, None, "rechts")
        if Q:
            feld(Q, 1540); fest = h("festhalten"); kl = h("zünden"); zit = 6 * sn(t * 55) * ss(t2, t2 + .1, t) * (1 - ss(kl + .15, kl + .3, t)); q = .5 + .5 * sn(t * 7); yp = 590 + 6 * sn(t * 1.7); Q.p("philae_genau", 540, yp, .95, None, frame=0, sh=.3)
            for i, x in enumerate((459, 621)):
                t0 = t1 + .05 + .22 * i; Q.halo(x, 858 + yp - 590, 130, (255, 190, 90), .5 * q * (t < t2)); Q.p("harpune", x + zit * (1 - 2 * i), 820 + yp - 590, .363, t0, None, inn="pop", frame=0); Q.tag(str(i + 1), x - 100 + 200 * i, 806, 56, "blau", t0 + .2)
                if t > fest - .35 and t < t2 + .1:      # gedachter Schuss in den Boden
                    a_ = cl((t - fest + .35) / .2) * (1 - cl((t - t2) / .1)); weg(Q, [(x, 957 + 4 * j) for j in range(50)], cl((t - fest + .35) / .4), (120, 235, 255), 10, True, a_); Q.halo(x, 1160, 80, (120, 235, 255), .7 * a_ * q)
            Q.word("KLICK.", 540, 235, 165, kl - .05, None, "grau" if False else "cream", inn="pop"); Q.stempel("KEIN SCHUSS", 560, 1090, h("nicht") - .05, sz=84, rot=-5)
        oxi()

    # Philaes Weg im Massstab: Komet 870 px * s breit = rund 4,3 km, also 1 km = 202 px * s
    def bild_bahn(Q, t, k, s=.70, x=520, y=960):
        tschuri(Q, x, y, s, 0, frame=0, licht=.55); A, B = (x - 330 * s, y - 335 * s), (x - 72 * s, y - 255 * s); return bez(A, (x - 190 * s, A[1] - 440 * s), B, 90)      # beide Landeplaetze liegen auf dem kleinen Teil (ESA)

    def abprall(P, t, oxi):     # Abprall, 1 km hoch, fast 2 Stunden; dann der gedachte schnellere Abprall
        h = AB; t1 = h[1] - .12; pr = h("prallt"); tb = h("Einen") + .22; Q = P.teil(h.a, tb, None, "unten")
        if Q:
            e = t - pr; y = lerp(230, 700, ein((t - h.a + .1) / (pr - h.a + .1), 1.4)) if e < 0 else 700 - 560 * eout(e / 1.7, 1.6); feld(Q, 1370 + 300 * ein(cl(e) / 1., 2)); staub(Q, 520, 985, pr, 26, 420, 210, 1.3, 1.3); brocken(Q, 520, 975, pr, 18, 430, 8, .2)
            Q.p("philae_genau", 520 + 90 * max(0, e), y, .66, None, rot=(-5 if e < 0 else 42 * eout(e / 1.2, 2)), frame=0); Q.burst(520, 985, pr, 24, "spark", 420, .6, 9); Q.word("BOING!", 540, 240, 170, pr - .02, None, "rot")
        Q = P.teil(tb, None, "oben")
        if not Q: oxi(); return
        ku = ss(t1 - .15, t1 + .35, t); W_ = bild_bahn(Q, t, 1, lerp(1.05, .56, ku), lerp(690, 450, ku), lerp(1090, 1000, ku))
        kk = 1 - ss(t1 - .12, t1 + .16, t)
        if kk > .01:
            u = cl((t - tb + .1) / (h("lang") + .1 - tb)); u = .5 * eout(u / .45, 2) if u < .45 else .5 + .5 * ein((u - .45) / .55, 1.5); i = int(89 * u); weg(Q, W_, u, (90, 225, 255), 10, False, kk); Q.halo(*W_[i], 110, (110, 210, 255), .6 * kk); Q.p("philae_genau", W_[i][0], W_[i][1], .22, None, rot=150 * u, frame=0, sh=0, a=kk); yo = min(p[1] for p in W_); xk = min(W_, key=lambda p: p[1])[0]; L1 = W_[0][1] - yo
            kh = h("Kilometer"); 
            if t > kh - .1: a_ = eout((t - kh + .1) / .3); weg(Q, [(W_[0][0] + 10 + 4 * j, W_[0][1]) for j in range(int((xk + 40 - W_[0][0]) / 4))], a_, (255, 230, 150), 5, True, kk); linie(Q, [(xk, yo + 6), (xk, yo + 6 + (L1 - 10) * a_)], 8, (255, 210, 90), kk); [linie(Q, [(xk - 18, y_), (xk + 18, y_)], 8, (255, 210, 90), kk) for y_ in (yo + 6, yo + 6 + (L1 - 10) * a_)]; Q.tag("1 km", xk + 110, yo - 62, 58, "gold", kh - .05, t1 - .12)
            m = 110 * ss(tb - .25, h("Stunden") + .1, t); Q.p("stoppuhr", 170, 540, .46, tb + .15, t1 - .12, frame=int(m) % 60); Q.word(f"{int(m) // 60} h {int(m) % 60:02d} min", 520, 315, 140, tb + .1, t1 - .2, "gold", 0, "pop", fixed=True, shine=-9)
        if t > t1 - .12:
            Q.halo(*W_[-1], 60, (110, 255, 150), .9 * (1 - kk)); weg(Q, W_, 1, (110, 235, 150), 9, False, 1 - kk); v_ = ((t - t1) / 1.25) % 1; vi = int(89 * v_); Q.p("philae_genau", W_[vi][0], W_[vi][1] - 14, .17, None, rot=150 * v_, frame=0, sh=0, a=(1 - kk) * ss(0, .1, v_) * (1 - ss(.9, 1, v_))); brocken(Q, W_[0][0], W_[0][1], h("so") - .1, 16, 330, 7, .20); Q.burst(W_[0][0], W_[0][1], h("so") - .1, 26, "spark", 360, .9, 5); Q.tag("wirklich: 38 cm/s", 815, 745, 44, "gruen", t1 + .15); a0 = W_[0]; F_ = [(a0[0] + 40 * q + 760 * q ** 1.15, a0[1] - 560 * q ** .72) for q in np.linspace(0, 1, 90)]; tg = h("so") - .1; u = .30 * eout((t - tg) / 1.5, 2) if t < h("wohl") - .1 else .30 + .70 * ss(h("wohl") - .1, h("weg") + .1, t)
            if t > tg: i = int(89 * u); weg(Q, F_, u, (255, 110, 80), 9, True); Q.p("philae_genau", F_[i][0], F_[i][1], .20 * (1 - .55 * u), None, rot=260 * u, frame=0, sh=0); Q.halo(*F_[i], 90, (255, 130, 90), .5)
            Q.tag("gleich schnell: 1 m/s", 800, 640, 44, "rot", h("schnell") - .1); Q.word("WOHL FÜR IMMER", 530, 235, 104, h("wohl") - .1, None, "cream"); Q.word("WEG!", 450, 385, 175, h("weg") - .08, None, "rot")
        oxi()

    def spalte(P, t, oxi):     # Kamerabilder absuchen, zwei Jahre vergehen, dann die dunkle Spalte
        h = SP; t1 = h("In") - .15; Q = P.teil(h.a, t1, None, "links")
        if Q:
            feld(Q, 960, 1.62, flip=True); u = (t - h.a) / (t1 - h.a); x, y = 540 + 230 * sn(u * 9 + .6), 720 + 150 * sn(u * 6.2 + 1.2); dunkel(Q, .62 * ss(h.a - .02, h.a + .35, t) * (1 - ss(t1 - .32, t1 - .02, t)), (x, y, 380, 340)); sucher(Q, x, y, 400, 360); m = 11 + 2 * int(lerp(0, 11.01, ss(h.a + .25, h("Jahren") + .05, t))); j, mo = 2014 + (m - 1) // 12, (m - 1) % 12
            mo = min(mo, 8) if j == 2016 else mo; Q.word(('JAN', 'FEB', 'MÄR', 'APR', 'MAI', 'JUN', 'JUL', 'AUG', 'SEP', 'OKT', 'NOV', 'DEZ')[mo], 310, 320, 165, h.a + .05, None, "gold", 0, "pop", shine=-9); Q.word(str(j), 750, 320, 165, h.a + .05, None, "gold", 0, "pop", shine=-9); Q.word("?", x + 4, y + 50, 180, h.a + .2, None, "cream", inn="pop") if u < .9 else None
        Q = P.teil(t1, None, "rechts")
        if Q:
            dk = ss(t1 - .25, t1 + .12, t) * (1 - ss(h.z - .26, h.z - .02, t)); z = .90 + .10 * eout((t - t1) / 1.6, 2); Q.p("philae_spalte", 520, 700, z, None, sh=0, frame=0); X, Y, z_ = Q.xy(520, 700); u = int(Y + 800 * z * z_ - 6); abb(P, 1050, u, dk); f = ss(h("dunklen"), h("Spalte") + .05, t); dunkel(Q, .60 * dk, (545, 765, lerp(820, 640, f), lerp(760, 600, f))); sucher(Q, 545, 765, lerp(840, 660, f), lerp(780, 620, f), f); Q.word("GEFUNDEN!", 540, 330, 165, h("Spalte") - .1, None, "gruen", .03); Q.tag("Sept. 2016", 560, 1120, 54, "blau", h("Spalte") + .1)
        oxi()

    def schaum(P, t, oxi):     # Bohren: hart, oder locker wie Schaum
        h = SC; t1, t2, t3 = h("Nur") - .10, h("als") - .12, h[1] - .30; Q = P.teil(h.a, t1, None, "links")
        if Q: feld(Q, 1400); y = 740 + 60 * ss(h("fest") - .1, h("fest") + .5, t); w = ss(h("bohr") - .1, h("bohr") + .1, t); staub(Q, 560, 1095, h("bohr"), 24, 260, 150, 1.2); brocken(Q, 560, 1080, h("bohr") + .1, 14, 260, 4); Q.p("eisbohrer", 560 + 3 * sn(t * 60) * w, y, 1.05, h.a + .02, None, frame=int(t * 40) % 30 if w > 0 else 0, inn="drop"); Q.word("FESTBOHREN?", 540, 300, 150, h("fest") - .1, None, "cream", .025)
        Q = P.teil(t1, t2, "rechts", "oben")
        if Q:
            th, ts = h("hart"), h("lockerer"); Q.halo(290, 850, 420, (120, 150, 255), .4); Q.halo(790, 850, 420, (255, 255, 255), .22 * ss(ts - .2, ts, t)); e = max(0, t - th + .15); hop = 46 * abs(sn(e * 13)) * math.exp(-e * 1.6) if t > th - .15 else 0
            Q.p("eisbohrer", 290, 560 - hop, .62, h("Mal") - .05, None, inn="drop", frame=int(t * 40) % 30); Q.p("brocken_ganz", 290, 890, .56, t1 + .02); [Q.burst(290, 760, th - .12 + .24 * j, 20, "spark", 330, .5, 3 + j) for j in range(3)]; Q.tag("HART", 290, 1110, 74, "grau", th - .05)
            yb = 560 + 330 * ein((t - ts + .10) / .55, 2); Q.p("brocken_schaum", 790, 890, .56, t1 + .12); bild = P.img.copy(); Q.p("eisbohrer", 790, yb, .62, h("mal", 2) - .05, None, inn="drop", frame=int(t * 40) % 30)
            kx, ky = int(Q.xy(790, 846)[0]), int(Q.xy(790, 846)[1]); P.img[max(0, ky):, max(0, kx - 170):kx + 170] = bild[max(0, ky):, max(0, kx - 170):kx + 170] if ky < 1900 else P.img[max(0, ky):, max(0, kx - 170):kx + 170]      # Bohrspitze steckt im Schaum
            Q.burst(790, 780, ts + .35, 24, "spark", 300, .7, 8, ((255, 255, 255), (250, 240, 225))); Q.tag("LOCKER", 790, 1110, 74, "weiss", ts - .02); Q.word("EIS", 540, 290, 150, h("Eis") - .1, None, "eis")
        Q = P.teil(t2, None, "unten")
        if Q:
            c = h("Cappuccino"); k = ss(t3, t3 + .4, t); himmel(Q, "dusk", .0); Q.halo(540, 760, 620, (255, 190, 120), .5); f = int(cl((t - c + .1) / 1.15) * 38) // 2 * 2; x, s = lerp(540, 775, k), lerp(1.0, .66, k); y = lerp(720, 640, k); Q.p("cappuccino", x, y, s, None, frame=f, sh=.45)
            [Q.trail([(x + dx + 22 * sn(t * 2 + j * .7 + dx), y - 230 * s - 26 * j) for j in range(7)][::-1], (90, 100, 110), 16, .35) for dx in (-120, 110)] if f > 20 else None; Q.word("SCHAUM", 540, 290, 190, h("Cappuccino") + .55, t3, "cream")
        oxi()
        if t > t3 + .02:      # Oxi steckt im Schaum
            k = eout((t - t3) / .75, 2); [P.p("schaumberg", x_ + 10 * sn(t * 1.3 + y_), y_ + 760 * (1 - k) + 8 * sn(t * 2 + x_), s_, None, sh=0, flip=f_) for y_, s_, f_, x_ in [(1215, .74, True, 640), (1235, .74, False, 60), (1230, .74, True, 1010), (1245, .86, False, 330)] + [(1430 + 190 * j, 1.05, j % 2 == 0, 540 + q * 620 + 90 * (j % 2)) for j in range(3) for q in (-1, 0, 1)]]

    def ende(P, t, oxi):     # von allein gar nicht; Leine; Huepfverbot; Oxi huepft
        h = EN; t1, t2 = h("Du") - .12, h[1] - .12; Q = P.teil(h.a, t1, None, "links")
        if Q: u = max(0, t - h("von") + .3); feld(Q, 1400, flip=True); huepf(Q, 640, 1110 - 95 * u ** 1.5, .80, .62 + (t - h.a) if u > .1 else -1, 8 * u); [Q.pfeil(640 + dx, 1160, 640 + dx, 1080 - 30 * u, 9, (150, 220, 255), .5) for dx in (-190, 190)] if u > .2 else None; Q.word("VON ALLEIN:", 540, 285, 125, h("von") - .1, None, "cream", .02); Q.word("GAR NICHT", 540, 425, 175, h("gar") - .1, None, "rot", .025)
        Q = P.teil(t1, None, "rechts")
        if Q:
            v = h("Leine"); zi = h("Raumschiff"); wk = ss(t2 - .05, t2 + .35, t); feld(Q, 1400); sx, sy = 430 + 60 * wk + 150 * ss(h("so") + .1, h("so") + 1.0, t) + 12 * sn(t * .9), 400 + (9 + 14 * wk) * sn(t * (1.7 + 1.3 * wk)) + 45 * wk; Q.p("leinenschiff", sx, sy, .46, t1 + .02, None, fps=20, inn="drop"); W0 = (sx - 5, sy + 104)
            ks = eout((t - v + .25) / .24); ab = zi - .20; e = max(0, t - ab); q = eout(e / .55, 2) * (1 - ss(ab + .72, ab + 1.35, t)); ax, ay = 660 + 215 * q + 6 * sn(t * 2), 1110 - 330 * q      # huepft schraeg weg, Leine wird straff, Ruck, Winde holt ihn zurueck
            sf = cl(q * 1.6); E_ = (ax - 44, ay - 178); C_ = (lerp(W0[0], E_[0], ks), lerp(W0[1], E_[1], ks))
            huepf(Q, ax, ay, .58, (.62 + e) if e > .05 and q > .02 else -1, 16 * q + 5 * sn(e * 20) * ss(.5, .6, e) * (1 - ss(.7, 1.1, e)))
            if t > v - .25: leine(Q, W0, C_, 130 * (1 - sf) * ks, 6)
            if t > v - .25 and ks > .95: X, Y, z = Q.xy(*E_); cv2.circle(Q.img, (int(X), int(Y)), int(13 * z), (20, 70, 150), -1, cv2.LINE_AA); cv2.circle(Q.img, (int(X), int(Y)), int(8 * z), (90, 200, 255), -1, cv2.LINE_AA); Q.burst(*E_, v + .02, 14, "spark", 170, .5, 5)
            Q.word("LEINE!", 270, 330, 130, v - .1, t2, "gold", maxw=460) if False else None; Q.tag("LEINE", 330, 735, 62, "gold", v + .05, t2, rot=-5)
            Q.p("huepfverbot", 900, 1165, .62, h("bloss") - .06, None, anchor="foot", inn="drop", rot=8 * sn((t - h("bloss")) * 7) * (.35 + math.exp(-max(0, t - h("bloss")) * .9))); Q.burst(900, 1120, h("bloss") + .24, 16, "spark", 280, .5, 6)
            P.word("UPS!", 640, 255, 190, h("Ups") - .05, None, "rot", inn="pop")
        oxi()
        so = h("so") + .30
        if t > so: k = t - so; ox, oy = S3.track(O['pos'], t)[:2]; [P.fixed.trail([(ox + dx, oy + 30 + 34 * j) for j in range(5, -1, -1)], (150, 210, 255), 9, .7 * cl(1.6 - k)) for dx in (-60, 0, 60)]
        if t > so: P.fixed.burst(OXE[0], 1150, so + .04, 16, "spark", 240, .5, 8, ((150, 170, 190), (200, 210, 220)))

    def himmel(P, name, k):
        if k < .01: return
        key = ("h", name)
        if key not in _c: a, b = (np.array(S3.THEMES[name][i][::-1], np.float32) for i in (0, 1)); g = np.linspace(0, 1, 1920)[:, None, None]; _c[key] = np.repeat((a * (1 - g) + b * g).astype(np.uint8), 1080, 1)
        cv2.addWeighted(_c[key], k, P.img, 1 - k, 0, P.img)
    OXE = (215, 1165, .50)
    L_, R_ = (150, 1165, .42), (930, 1165, .42)
    O = oxi_plan(V, [(H.a, L_, "point", "happy", dict(zu=(540, 700))), (H("Hüpf") + .36, None, "shock", "wow", dict(zu=(540, 500), huepf=True)), (H("nie"), None, "up", "wow", dict(zu=(540, 480))), (H[1] - .1, (165, 1165, .46), "think", "think", dict(zu=(540, 760))), (H("Boden"), None, "shrug", "think", dict(zu=(540, 700))),
                     (DA.a, (890, 765, .32), "wave", "joy", dict(zu=(540, 700))), (DA("Gut") - .1, None, "up", "wow", dict(zu=(540, 760))), (DA("geformt"), (140, 1165, .40), "think", "think", dict(zu=(400, 640))), (DA("Badeente") + .1, None, "shock", "wow", dict(zu=(700, 640), huepf=True)), (DA[1] - .28, (545, 1190, .58), "talk", "wow", dict(zu=(400, 500), huepf=True)),
                     (S1.a, (905, 1165, .42), "pointL", "think", dict(zu=(540, 820))), (S1("Gramm"), None, "shock", "wow", dict(zu=(540, 800), huepf=True)), (S1("daheim") - .1, (540, 1175, .34), "side", "happy", dict(zu=(795, 780))), (S1("Büroklammer"), None, "thumbs", "joy", dict(zu=(795, 780))),
                     (S2.a, (540, 1170, .36), "think", "think", dict(zu=(540, 600))), (S2("Erde"), None, "sideL", "happy", dict(zu=(285, 800))), (S2("Hier"), None, "side", "wow", dict(zu=(795, 750))), (S2("Minuten"), None, "shock", "wow", dict(zu=(795, 950), huepf=True)), (S2[1] - .26, (300, 1185, .80), "hips", "meh", dict(zu=(690, 560))),
                     (S3_.a, L_, "up", "joy", dict(zu=(560, 600))), (S3_("Schon"), (95, 1165, .30), "up", "wow", dict(zu=(740, 640))), (S3_("Komet") - .05, (900, 1165, .42), "shock", "wow", dict(zu=(600, 450), huepf=True)), (S3_("fest"), None, "wave", "sad", dict(zu=(800, 350))), (S3_[1], (120, 1165, .34), "side", "think", dict(zu=(500, 900))), (S3_("5"), None, "shrug", "meh", dict(zu=(500, 900))),
                     (PH.a, (140, 1165, .42), "point", "happy", dict(zu=(500, 650))), (PH("verloren"), None, "shock", "sad", dict(zu=(500, 750))), (PH("Zwei"), (105, 1165, .34), "up", "happy", dict(zu=(540, 560))), (PH("Harpunen"), None, "thumbs", "joy", dict(zu=(750, 700))), (PH("zünden"), None, "shock", "wow", dict(zu=(330, 700), huepf=True)), (PH("nicht"), None, "sad", "sad", dict(zu=(540, 700))),
                     (AB.a, (890, 1165, .42), "pointL", "wow", dict(zu=(520, 700))), (AB("prallt"), None, "shock", "wow", dict(zu=(520, 700), huepf=True)), (AB("Kilometer"), None, "up", "wow", dict(zu=(520, 400))), (AB("Stunden"), None, "think", "think", dict(zu=(520, 500))), (AB[1], (955, 1165, .36), "think", "think", dict(zu=(450, 700))), (AB("wohl"), None, "wave", "sad", dict(zu=(700, 400))), (AB("weg"), None, "sad", "sad", dict(zu=(900, 300))),
                     (SP.a, (150, 1165, .40), "hold", "think", dict(zu=(540, 720))), (SP("Jahren"), None, "shrug", "meh", dict(zu=(540, 600))), (SP("dunklen"), None, "point", "wow", dict(zu=(545, 770))), (SP("Spalte"), None, "up", "joy", dict(zu=(545, 770), huepf=True)),
                     (SC.a, (170, 1165, .44), "point", "joy", dict(zu=(560, 850))), (SC("fest"), None, "thumbs", "happy", dict(zu=(560, 850))), (SC("Nur"), (540, 1170, .36), "sideL", "think", dict(zu=(290, 850))), (SC("hart"), None, "shock", "wow", dict(zu=(290, 800), huepf=True)), (SC("lockerer"), None, "side", "wow", dict(zu=(790, 850))), (SC("als"), (130, 1165, .36), "think", "think", dict(zu=(540, 640))),
                     (SC[1] - .28, (330, 1185, .82), "shock", "wow", dict(zu=(700, 560), huepf=True)),
                     (EN.a, (170, 1165, .44), "think", "think", dict(zu=(640, 700))), (EN("gar"), None, "wave", "sad", dict(zu=(640, 600))), (EN("Du"), (190, 1165, .44), "up", "happy", dict(zu=(610, 420))), (EN("Raumschiff"), None, "thumbs", "joy", dict(zu=(700, 800))), (EN("bloss"), None, "hips", "think", dict(zu=(700, 850))),
                     (EN[2] - .26, OXE, "talk", "happy", dict(zu=(700, 760))), (EN("Meinst"), None, "shrug", "joy", dict(zu=(480, 760))), (EN("so"), None, "up", "joy", dict(zu=(480, 700))), (EN("Ups") - .1, None, "shock", "wow", dict(zu=(540, 1100)))],
                 hops=[], spins=[(EN("Ups") + .55, 1.1)])
    so = EN("so") + .30; O["pos"] = [q for q in O["pos"] if q[0] < so] + [(so, (190, 800, .54), .8, "out"), (so + .7, (200, 560, .44), T - so - .75, "io")]; O["hops"] = [q for q in O["hops"] if q < so - .1]
    return dict(
        mood="suspense", counter=None, theme=dict(hook="space", da="deep", stufe1="cold", stufe2="rose", stufe3="teal", philae="space", abprall="deep", spalte="cold", schaum="dusk", ende="space"), trans=dict(da="zoom", stufe1="left", stufe2="right", stufe3="left", philae="down", abprall="left", spalte="zoom", schaum="left", ende="up"),
        scenes=dict(hook=hook, da=da, stufe1=stufe1, stufe2=stufe2, stufe3=stufe3, philae=philae, abprall=abprall, spalte=spalte, schaum=schaum, ende=ende),
        cam=[(0, (0, 0, 1.0)), (S1.a, (0, 0, 1.0), .01), (S1("1"), (0, 0, 1.05), .5), (S1("daheim") - .15, (0, 0, 1.0), .4), (S2[1], (0, 0, 1.05), 2.), (S3_.a, (0, 0, 1.0), .01), (PH("Zwei"), (0, 0, 1.04), 2.2), (PH.z, (0, 0, 1.0), .01), (AB[1], (36, -40, 1.09), 3.6), (SP.a, (0, 0, 1.0), .01), (SC("als"), (0, 0, 1.0), .1), (EN.a, (0, 0, 1.0), .01)],
        shake=[(H("Hüpf") + .36, 12), (S1("Gramm"), 7), (S2("Erde") + .5, 8), (S3_("hüpf") + .12, 12), (S3_("5") + .3, 5), (PH("nicht"), 9), (AB("prallt"), 20), (AB("weg"), 8), (SP("Spalte"), 6), (SC("hart"), 10), (EN("gar"), 8), (EN("bloss") + .24, 9)],
        rumble=[(SC("bohr"), SC("Nur") - .1, 4)], blur=[(H("Hüpf") + .8, H("Hüpf") + 1.5)], warp=[(.05, .5)], flash=[(AB("prallt"), .10)],
        oxi=O, sfx=ton("komet-huepfen", dazu=[(.02, "whoosh", .30)]))
