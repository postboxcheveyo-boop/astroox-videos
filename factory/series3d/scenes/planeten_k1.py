"""planeten-k1 «Einstieg» + «Merkur» (2.1.2027): Haken reisst dir den Raumanzug weg, der Helm springt in die Kamera, sieben Planeten stuerzen an der Kamera vorbei an ihren Platz;
Ausruestungs-Regal («nur 1 Ding»), Luftballon; Schuhbaendel gegen Stoppuhr, Sommertag im Nebel als Raetselbild, Gluecksrad; Merkur: Oxi genau auf der Grenze zwischen Tag und Nacht,
Luftwuerfel, Stoppuhr, Gummiseil, Rangliste; Vakuumkammer mit Bullauge, Schlauch springt ab, Spucke kocht, Luft stroemt zurueck, Regelschild, Lunge aus zwei Ballons, drei Planeten weiter.
Zum Wiederverwenden: fig() Figur/Anzug nahtlos an denselben Fuessen, anflug() Planeten fallen aus der Kamera an ihren Platz, tagnacht() Bild samt Oxi links gluehend, rechts eisig,
kammer() Bullauge mit Innenraum, schlauch() Wellschlauch, nebel_() ziehender Dunst, uhr_gross() Stoppuhr mit Ruck, schrift_schild() Regelschild mit Text."""
import math, cv2, numpy as np, bausteine, ablaeufe, planeten_teile as PT
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, blit
from planeten_k2 import verlauf, land, tp, fall, druckuhr, wuerfel, gummiseil, feld, staub, schieb, TF
from venus_landung import rauch, flamme
sn, cs, pi = math.sin, math.cos, math.pi
_c = {}
SIEBEN = [("mercury", -275, 905, 62), ("venus", -215, 620, 92), ("mars", 90, 440, 72), ("jupiter", 540, 405, 112), ("saturn", 990, 440, 66), ("uranus", 1290, 625, 92), ("neptune", 1370, 910, 88)]

# ------------------------------------------------ Werkzeuge
def fig(P, name, x, fuss, s, rot=0., tint=(1, 1, 1), a=1., frame=None, flip=False, dy=0., cz=.37, sh=.4, sx=1.):
    """grosse Figur: Fuesse auf y = fuss; alle k1-Figuren und Anzuege haben denselben Massstab (293 px je Einheit), so lassen sie sich nahtlos austauschen"""
    q = prop(name); sp = q["spr"][int(P.t * 30) % q["n"] if frame is None else int(frame) % q["n"]]; X, Y, z = P.xy(x, fuss - (cz + 1.24) * 293 * s + dy)
    if sh: blit(P.img, sp.shadow(), X + 18 * s * z, Y + 30 * s * z, s * z * 4, rot, sh * a)
    blit(P.img, sp, X, Y, s * z, rot, a, sx=-sx if flip else sx, tint=tint)
def helm(P, x, y, s, rot=0., a=1.): sp = prop("raumhelm")["spr"][0]; X, Y, z = P.xy(x, y); blit(P.img, sp, X, Y, s * z, rot, a)
def anflug(P, t0, dt=.15, dauer=.95, ab=None):
    """die sieben Planeten kommen von hinter der Kamera, riesig und nah, und fallen an ihren Platz im Bogen"""
    L = []
    for i, (n, x, y, R) in enumerate(SIEBEN):
        u = (P.t - t0 - i * dt) / dauer
        if u <= 0: continue
        k = eout(u, 3); d = lerp(.085, 1., k); wx = (x - 540) * 1.0; vx, vy = 540 + wx / d ** .27, 780 + (y - 780) / d ** .30; L.append((d, n, vx, vy, R / d, i, u))
    for d, n, x, y, R, i, u in sorted(L, reverse=True, key=lambda q: q[0]):
        h = 0 if ab is None else -40 * sn(pi * cl((P.t - ab - .10 * i) / .34)); P.planet(n, x, y + h, R, lon=P.t * 22 + 50 * i, lat=8, sun=(-40, 22), glow=(255, 200, 150) if u > .9 else None)
        if ab is not None and P.t > ab + .10 * i: P.eyes(x, y + h, R * (1 if n != "saturn" else .95), "wow", P.t, ((540 - x) / 700, .5), cl((P.t - ab - .10 * i) / .15))
def uhr_gross(P, x, y, s, a, b, sek, stopp=None, t0=None, f0=None, f1=None, tf=None):
    """grosse Stoppuhr: laeuft von a bis b auf sek Sekunden, bleibt bei stopp mit Ruck rot stehen; f0..f1 = Winkel des roten Feldes ab tf"""
    t = P.t; d = 0.
    if t0 is not None:
        d = fall(t, t0)
        if d is None: return
    n = prop("stoppuhr")["n"]; k = cl((t - a) / (b - a)); rt = stopp is not None and t > stopp; ru = 13 * math.exp(-(t - stopp) * 5) * sn((t - stopp) * 46) if rt else 0.
    rt and P.halo(x, y, 620 * s, (255, 45, 45), .6 * math.exp(-(t - stopp) * 1.1) + .22)
    tp(P, "stoppuhr", x + ru, y - d, s, (.72, .72, 1.25) if rt else (1, 1, 1), 2.2 * sn(t * 9) if a < t < b and not rt else 0, frame=int(sek * k / 60 * n) % n, sh=.4)
    if f0 is not None and t > tf: feld(P, x + ru, y - d, s, f0, f1, ss(tf, tf + .5, t))
def nebel_(P, k, farbe=(255, 214, 130), y0=0, y1=1080, v=26, seed=0):
    """ziehender Dunst ueber das ganze Bild (additiv weich), k = Dichte"""
    if k < .02: return
    if "nb" not in _c: n = np.hstack([S3.N1[:420], S3.N1[:420, ::-1]]); m = np.hstack([S3.N2[:420, ::-1], S3.N2[:420]]); _c["nb"] = [cv2.GaussianBlur(np.hstack([q, q]), (0, 0), 7) for q in (n, m)]
    W, H = S3.W, S3.H; A = 0
    for q, f, sp in ((_c["nb"][seed % 2], 1., 1.), (_c["nb"][1 - seed % 2], .7, -.6)): o = (P.t * v * sp * .25 + 300) % 840; M = np.float32([[W / 480, 0, -o * W / 480], [0, H / 300, -60]]); A = A + f * cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    yy = np.arange(H, dtype=np.float32); w = (np.clip((yy - y0) / 200, 0, 1) * np.clip((y1 - yy) / 200, 0, 1))[:, None]; m = np.clip(A * .62 * w * k, 0, .94)[..., None]; P.img[:] = (P.img * (1 - m) + np.array(farbe[::-1], np.float32) * m).astype(np.uint8)
def tagnacht(P, kt, kn, x=540):
    """faerbt das ganze Bild samt Oxi: links von x gluehend heiss (kt), rechts eisige Nacht (kn); weiche Kante"""
    X = P.xy(x, 760)[0]; xx = np.arange(S3.W, dtype=np.float32)[None]; yy = np.arange(S3.H, dtype=np.float32)[:, None]; m = np.clip((X + (yy - 540) * -.06 - xx) / 26 + .5, 0, 1)[..., None]
    A = 1 + np.array((-.62, -.24, .40), np.float32) * kt; B = (1 + np.array((.26, -.22, -.48), np.float32) * kn) * (1 - .25 * kn); P.img[:] = np.clip(P.img * (A * m + B * (1 - m)), 0, 255).astype(np.uint8)
def schlauch(P, pts, r=17, farbe=(44, 48, 226)):
    """roter Wellschlauch entlang einer Kurve (Stuetzpunkte)"""
    p = np.array(pts, float); n = len(p); u = np.linspace(0, n - 1, 15 * n); q = np.stack([np.interp(u, range(n), p[:, j]) for j in (0, 1)], 1); pad = np.pad(q, ((10, 10), (0, 0)), "edge"); q = np.stack([np.convolve(pad[:, j], np.hanning(21) / np.hanning(21).sum(), "valid") for j in (0, 1)], 1); q[0], q[-1] = p[0], p[-1]; d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; L = np.arange(0, d[-1], r * .62); q = np.stack([np.interp(L, d, q[:, j]) for j in (0, 1)], 1)
    for i, (x, y) in enumerate(q): X, Y, z = P.xy(x, y); R = r * z * (1.06 if i % 2 else .90); h = 1. if i % 2 else .62; cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(R * 8), tuple(v * h for v in farbe), -1, cv2.LINE_AA, 3); cv2.circle(P.img, (int((X - R * .30) * 8), int((Y - R * .42) * 8)), int(R * .26 * 8), tuple(min(255, v * h + 90) for v in farbe), -1, cv2.LINE_AA, 3)
    return q
KX, KY, KS = 540, 846, .925; LY, LR = KY - 18, 2.05 * 189.5 * KS
def kammer(P, innen, licht=1., rot=0., dunst=0., blau=0.):
    """Wand der Vakuumkammer; innen(P) zeichnet, was hinter dem Bullauge steht"""
    X, Y, z = P.xy(KX, LY); r = LR * z
    if abs(X - S3.W / 2) > S3.W + 400: return
    x0, x1, y0, y1 = [int(v) for v in (max(0, X - r - 6), min(S3.W, X + r + 6), max(0, Y - r - 6), min(S3.H, Y + r + 6))]
    if x1 > x0 and y1 > y0:
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); u, v = (xx - X) / r, (yy - Y) / r; h = (.34 + .46 * np.exp(-((u + .15) ** 2 + (v + .75) ** 2) * 1.6)) * (1 - .22 * (np.abs(np.sin(u * 9)) < .09)) * licht; boden = v > .74; h = np.where(boden, h * .62 + .05, h); c = np.array((150 + 70 * blau, 118 + 50 * blau, 96), np.float32); P.img[y0:y1, x0:x1] = np.clip(h[..., None] * c, 0, 255).astype(np.uint8)
        innen(P)
        if dunst > .02: m = np.clip(dunst * (.55 + .55 * np.hypot(u, v)), 0, .9)[..., None]; P.img[y0:y1, x0:x1] = (P.img[y0:y1, x0:x1] * (1 - m) + np.array((226, 216, 206), np.float32) * m).astype(np.uint8)
        L = np.zeros((y1 - y0, x1 - x0, 3), np.uint8); q = lambda a, b: (int((X + a * r - x0)), int(Y + b * r - y0)); [cv2.fillPoly(L, [np.int32([q(a, -1), q(a + w, -1), q(a + w - .75, 1), q(a - .75, 1)])], (30, 26, 22)) for a, w in ((.05, .22), (.38, .09))]; P.img[y0:y1, x0:x1] = cv2.add(P.img[y0:y1, x0:x1], cv2.GaussianBlur(L, (0, 0), 3))
    sp = prop("vakuumkammer")["spr"][0]; X, Y, z = P.xy(KX, KY); blit(P.img, sp, X, Y, KS * z, tint=(1 - .35 * rot, 1 - .35 * rot, 1 + .18 * rot))
def schrift_schild(P, x, y, s, zeilen, a=1., sx=1., rot=0.):
    """Regelschild; zeilen = [(Text, Groesse, t0, stil), ...]"""
    sp = prop("regelschild")["spr"][0]; X, Y, z = P.xy(x, y); blit(P.img, sp.shadow(), X + 18 * s, Y + 34 * s, s * z * 4, rot, .4 * a, sx=sx); blit(P.img, sp, X, Y, s * z, rot, a, sx=sx); n = len(zeilen)
    for i, (tx, em, t0, st) in enumerate(zeilen): P.word(tx, x, y - 179 * s + (i - (n - 1) / 2) * 168 * s, em * s, t0, None, st, .02, "pop", maxw=800 * s, wave=0)
def roentgen(P, x, y, u, t, pop, B=640, H_=470):
    """Roentgenschirm vor der Brust: Rippen, Lunge dehnt sich (u 0..1), Luftpunkte ruecken auseinander, ab pop leuchtet ein Riss und die Punkte entweichen"""
    X, Y, z = P.xy(x, y); pl = lambda pts, c, th: cv2.polylines(P.img, [np.int32([[v * 8 for v in P.xy(*q)[:2]] for q in pts])], False, c, max(1, int(th * z)), cv2.LINE_AA, 3)
    if "roe" not in _c:
        from PIL import Image, ImageDraw; I = Image.new("RGBA", (B + 60, H_ + 70)); d = ImageDraw.Draw(I); d.rounded_rectangle([10, 22, B + 50, H_ + 62], 52, fill=(70, 78, 104, 255)); d.rounded_rectangle([10, 10, B + 50, H_ + 50], 52, fill=(206, 214, 232, 255)); d.rounded_rectangle([34, 34, B + 26, H_ + 26], 36, fill=(9, 22, 52, 255)); [d.line([34, yy, B + 26, yy], fill=(14, 32, 70, 255)) for yy in range(60, H_ + 20, 9)]; d.ellipse([B + 18, H_ + 30, B + 28, H_ + 40], fill=(80, 240, 130, 255)); _c["roe"] = S3.Spr(np.array(I)[..., [2, 1, 0, 3]].copy())
    sp = _c["roe"]; blit(P.img, sp.shadow(), X + 16, Y + 30, 4 * z, 0, .45); blit(P.img, sp, X, Y, z); e = t - pop; zu = ss(0, .5, e); s = .415 * (1 - .18 * zu); tp(P, "lungenballons", x, y + 6, s, (1.25, .92, .80) if e < 0 else (1.0, .70, .62), frame=int(39 * u * (1 - .8 * zu)), sh=0, a=.95)
    w = 1 + .07 * u * (1 - zu)
    for i in range(5):      # Rippen vor der Lunge
        for q in (-1, 1): yy = y - 120 + 68 * i; br = (150 + 62 * sn(pi * (i + 1) / 6)) * w; pl([(x + q * (16 + br * sn(a)), yy - 34 * cs(a) + 30 * (a / 1.57) ** 2) for a in np.linspace(.05, 2.0, 16)], (255, 214, 168), 7)
    pl([(x, y - 190), (x, y + 190)], (255, 226, 190), 13); r = np.random.default_rng(6); sz = .55 + .45 * u
    for i in range(44):
        q = 1 if i % 2 else -1; a, b = r.uniform(0, 6.28), r.uniform(.1, 1) ** .5; px, py = x + q * 104 * (1 + .12 * u) + cs(a) * b * 78 * sz, y + 50 + sn(a) * b * 112 * sz
        if e > 0: f = eout(e / .9, 2); px, py = px + q * f * r.uniform(60, 190), py + f * r.uniform(-150, 90); al = 1 - ss(.35, .95, e)
        else: r.uniform(); r.uniform(); al = 1
        A, B_, _ = P.xy(px + 3 * sn(t * 9 + i), py + 3 * cs(t * 8 + i)); al > .05 and cv2.circle(P.img, (int(A * 8), int(B_ * 8)), int(7 * 8 * al), (255, 225, 130), -1, cv2.LINE_AA, 3)
    if e > 0:
        g = cl(e / .12); g2 = .75 + .25 * sn(t * 20)
        for q in (-1, 1):
            Z_ = [(x + q * (62 + 22 * (-1) ** j + 9 * j), y - 62 + 33 * j * g) for j in range(7)]; pl(Z_, (40, 90, 255), 20); pl(Z_, (200 * g2, 250 * g2, 255), 9)
def himmel_(P, k=1.): verlauf(P, [(0, (6, 5, 20)), (.55, (26, 18, 52)), (1, (60, 42, 84))], k)
def sterne_(P, a=1., seed=3, n=120, y1=560):
    r = np.random.default_rng(seed); dx, dy = schieb(P)
    for i in range(n): x, y, q = r.uniform(0, S3.W) + dx, r.uniform(0, y1) + dy, r.uniform(.6, 2.6); h = a * (.55 + .45 * sn(P.t * 3 + i)); h > .05 and cv2.circle(P.img, (int(x * 8), int(y * 8)), int(q * 8), (255 * h, 240 * h, 230 * h), -1, cv2.LINE_AA, 3)
def flirren(P, k, farbe=(255, 226, 190), n=60, v=(70, -150), seed=2, x0=0., x1=1., gr=1.):
    """schwebende Lichtpunkte, ziehen ueber das Bild (haelt ruhige Bilder lebendig); x0..x1 = Anteil der Breite"""
    if k < .03: return
    r = np.random.default_rng(seed); W, H = S3.W, S3.H; L = np.zeros((H // 2, W // 2, 3), np.uint8)
    for i in range(n):
        q, a, b, g = r.uniform(.5, 1.5), r.random(), r.random(), r.uniform(1.6, 4.2) * gr; x = W * (x0 + (x1 - x0) * ((a + P.t * v[0] * q / W) % 1)) + 22 * sn(P.t * 2 + i); y = (b * H + P.t * v[1] * q) % (H + 40) - 20; h = k * (.45 + .55 * abs(sn(P.t * 2.6 * q + i))); cv2.circle(L, (int(x * 4), int(y * 4)), int(g * 4), tuple(c * h for c in farbe[::-1]), -1, cv2.LINE_AA, 3)
    L = cv2.resize(cv2.add(L, cv2.GaussianBlur(L, (0, 0), 4)), (W, H)); P.img[:] = cv2.add(P.img, L)
def nachhall(P):
    """alter Untertitel blendet 0,18 s aus (helle Boeden), Querformat"""
    for c in P.st.cap:
        e = (P.t - c["t1"]) / .18
        if 0 <= e < 1: sp = P.st.cap_img(c, len(c["w"]) - 1); blit(P.img, sp, S3.W / 2, S3.H - 26 - sp.h / 2, 1., 0, 1 - e)
def dunkel(P, k):
    if k > .01: P.img[:] = (P.img * (1 - k)).astype(np.uint8)
GRAU = (.80, .88, 1.0)      # Merkurboden
NEBEL_BG = [(0, (74, 44, 120)), (.5, (168, 92, 158)), (1, (96, 56, 132))]

def direct(V):
    Z = worte(V); T = V.dur; H, TE, M, L = Z["hook"], Z["teaser"], Z["merkur"], Z["leblanc"]
    # ================================================= Einstieg
    RISS, HELM = H("Raumanzug") - .16, H("Helm") - .12; W1 = H("Auf") + .18; lang_ = H("längsten"); O1 = H("Oxi") - .22; R1 = H("Und") - .02; ding1 = H("Ding"); nimmt = H("nimmt"); lb = H("Luftballon"); D1 = H("Klingt") - .25; dumm = H("dumm"); merk = H("Merk"); X1 = H("Der") - .32; FX, FY, FS = 965, 1168, .90
    FACH = [(-7, 752, "sauerstoff", .56), (358, 752, "jetpack", .53), (722, 752, "regenschirm", .56), (1087, 752, "luftballon", .40), (-7, 1138, "werkzeugkasten", .58), (358, 1138, "fallschirmpaket", .58), (722, 1138, "solarheizung", .41), (1087, 1138, "daunen_rot", .56)]; LICHT = [(ding1 + .30, 0), (ding1 + .62, 1), (nimmt - .25, 6), (nimmt + .10, 7), (nimmt + .36, 5)]
    def hook(P, t, oxi):
        Q = P.teil(0, W1 + .12, None, "unten")
        if Q:      # Haken reisst den Anzug weg, Helm springt in die Kamera
            e = t - RISS; Q.planet("saturn", 215, 770, 230, lon=t * 14, lat=16, sun=(-44, 20), glow=(255, 190, 120)); land(Q, "moonfloor", 800, 1.5, 540, (.92, .80, .94)); Q.halo(FX, 820, 620, (150, 120, 255), .35)
            Q.word("OHNE", 60, 465, 190, -2, None, "cream"); Q.word("RAUMANZUG?", 205, 635, 190, -2, None, "gold", maxw=900)
            hx, hy = FX, FY - 2.21 * 293 * FS
            if e < 0:
                z = .06 * 293 * FS * ss(-.28, 0, e); zi = 9 * sn(t * 60) * (e > -.2); X, Y, _ = Q.xy(FX, hy - 60); cv2.line(P.img, (int(X), -20), (int(X), int(Y)), (40, 50, 66), 13, cv2.LINE_AA); cv2.line(P.img, (int(X) - 2, -20), (int(X) - 2, int(Y)), (110, 150, 190), 5, cv2.LINE_AA); fig(Q, "anzug_voll", FX + zi * .3, FY, FS, dy=-z)
            else:
                wo = 5 * sn(e * 26) * math.exp(-e * 3); fig(Q, "du_shock", FX + 14 * sn(e * 40) * math.exp(-e * 6), FY, FS, frame=int(t * 30))
                if t < HELM: helm(Q, hx + 3, hy + 6 + 3 * sn(t * 22), FS * .985, wo)
                up = 60 * e + 3300 * e * e
                if up < 1900: X, Y, zz = Q.xy(FX + 40 * sn(e * 9), FY - up - 900); fig(Q, "anzug_leer", FX + 30 * sn(e * 9), FY, FS, 14 * sn(e * 11), dy=-up, cz=.25, frame=int(e * 46)); cv2.line(P.img, (int(X), -40), (int(X), int(max(-40, Y + 130))), (60, 90, 130), 11, cv2.LINE_AA)
                Q.burst(FX, 760, RISS, 46, "spark", 620, .7, 3, col=((120, 220, 255), (255, 255, 255))); staub(Q, FX, 1150, RISS, (.72, .68, .80), 12, .8, 360)
                f = (t - HELM) / .62
                if 0 < f < 1: g = ein(f, 2); [helm(Q, lerp(hx, 250, q) , lerp(hy, 640, q) - 340 * sn(pi * min(1, q * 1.1)), FS * lerp(1, 6.4, q ** 2), -300 * q) for q in (g,)]
                Q.burst(hx, hy, HELM, 26, "spark", 460, .6, 9)
        if W1 - .05 < t < R1 + .2:      # sieben Planeten stuerzen an der Kamera vorbei an ihren Platz
            A = P.teil(W1 - .1, R1, "zoom" if 0 else None, "links")
            if A:
                A.strahlen(540, 760, 900, (150, 110, 255), 16, .22 * ss(W1, W1 + .6, t), 8); anflug(A, W1 - .10, .12, .90, H("alle") - .15)
                k = ein((t - O1) / .34) if t > O1 else 0
                if k < 1: uhr_gross(A, 540, 925 - 1300 * k, .84, lang_ + .30, O1 + .3, 9, t0=lang_ - .28); A.word("WO AM LÄNGSTEN?", 540, 600 - 1000 * k, 122, lang_ - .05, None, "gold", .018, "pop", maxw=1120); A.burst(540, 1060, lang_ + .04, 40, "spark", 620, .7, 6)
                fl = ss(W1, W1 + .5, t); dx = 250 * sn(t * 1.5) * (1 - ss(lang_ - .3, lang_, t)); y = lerp(1500, 1085, back(fl, 1.2)) + 14 * sn(t * 2.3)
                if k < 1: fig(A, "du_float" if t < lang_ - .05 else "du_backen", lerp(540 + dx, 860, ss(lang_ - .5, lang_ - .1, t)), y + 40 * ss(lang_ - .5, lang_, t) - 1400 * k, .46, lerp(-200 * (1 - fl), 0, fl) + 8 * sn(t * 1.7))
        Q = P.teil(R1, D1, "rechts", "zoom")
        if Q:      # Ausruestung: nur ein Ding
            verlauf(Q, [(0, (44, 26, 92)), (.7, (92, 50, 138)), (1, (58, 32, 98))]); sp = prop("ausruestung")["spr"][0]; X, Y, z = Q.xy(540, 752); blit(P.img, sp.shadow(), X + 20, Y + 34, 3.6 * z, 0, .5); blit(P.img, sp, X, Y, .90 * z); weg = t > lb - .02
            an = [(a, i) for a, i in LICHT if a <= t]
            for i, (x, y, n, s) in enumerate(FACH):
                if n == "luftballon" and weg: continue
                h = an and an[-1][1] == i and not weg; e = t - an[-1][0] if h else 0; sk = 1 + (.16 * sn(pi * cl(e / .25)) + .06 if h else 0)
                if h: Q.halo(x, y - 150, 300, (255, 220, 120), .8)
                if n == "luftballon": tp(Q, n, x, y - 175 + 6 * sn(t * 2), s * sk, frame=0, sh=.25); continue
                tp(Q, n, x, y - 4, s * sk, foot=True, rot=4 * sn(e * 30) * math.exp(-e * 6) if h else 0, frame=int(t * 30) if n == "jetpack" else 0, sh=.3)
            dunkel(P, .62 * ss(lb - .05, lb + .25, t) * (1 - ss(D1 - .22, D1, t)))
            k = ss(lb - .02, lb + .42, t)
            if weg: bx, by = PT.ballon_xy(P)[0:2]; x, y = lerp(1087, 540, k), lerp(577, 835, k) - 130 * sn(pi * k); Q.halo(x, y, 620 * k, (255, 80, 70), .75); Q.strahlen(x, y, 620 * k, (255, 190, 120), 14, .5 * k, 14); tp(Q, "luftballon", x, y + 8 * sn(t * 3), lerp(.40, .84, back(k, 1.3)), frame=0, rot=4 * sn(t * 2))
            Q.stempel("NUR 1 DING!", 540, 372, ding1 - .12, lb - .1, "rot", 96, -3); Q.word("EIN LUFTBALLON?!", 540, 445, 140, lb + .22, None, "cream", .02, "pop", maxw=1400); Q.burst(540, 800, lb + .30, 34, "spark", 760, .8, 5)
        Q = P.teil(D1, X1, "zoom", "links")
        if Q:      # der Ballon riesig: merk ihn dir
            d = ss(merk - .1, merk + .5, t); x, y = 880, 720 + 14 * sn(t * 1.9); Q.strahlen(x, y, 860, (255, 190, 110), 16, .28 + .3 * d, 9); Q.halo(x, y, 720, (255, 90, 70), .45); sk = 1.20 + .05 * sn(pi * cl((t - merk) / .3)); tp(Q, "luftballon", x, y, sk, frame=0, rot=3 * sn(t * 1.6), sh=.45)
            if t < merk + .5: f = ein((t - merk + .05) / .4) if t > merk - .05 else 0; Q.stempel("DUMM?", x - 560 - 200 * f, y - 190 + 1100 * f, dumm - .06, None, "grau", 130, -9 - 50 * f)
            if t > merk: R = 372 * back((t - merk) / .5, 1.3); X, Y, z = Q.xy(x, y - 70); w = t * 40; [cv2.ellipse(P.img, (int(X), int(Y)), (int(R * z), int(R * z)), w, a, a + 58, c, th, cv2.LINE_AA) for c, th in (((20, 70, 130), 22), ((70, 200, 255), 13)) for a in (0, 90, 180, 270)]
            Q.word("MERKEN!", 90, 450, 150, H("dir") - .05, None, "gold", .03, "pop"); Q.burst(x, y - 60, H("dir"), 40, "spark", 900, .8, 8)
        Q = P.teil(X1, None, "rechts")
        if Q:      # klein, leicht, rot: drei Haken
            kl, le, ro, pe = H("klein"), H("leicht"), H("rot"), H("Perfekt")
            for i, (tt, w, st) in enumerate(((kl, "KLEIN", "cream"), (le, "LEICHT", "blau"), (ro, "ROT", "rot"))): y = 455 + 215 * i; Q.halo(1060, y, 300, (255, 180, 120), .25 * cl((t - tt) / .2)); Q.p("haken", 760, y, .34, tt + .02, inn="pop", frame=0); Q.word(w, 1130, y, 170, tt - .05, None, st, .03, "drop", maxw=560)
            Q.p("feder", 590, 720, .46, le + .2, rot=20 * sn(t * 2), frame=0, float_=16); Q.burst(880, 700, pe, 60, "confetti", 800, 1.1, 4)
        if t > D1 + .05: PT.ballon(P, 1, 1. if t < X1 else .92, a=ss(D1 + .25, D1 + .45, t)) if t > X1 - .15 else None
        oxi()

    # ================================================= Was auf dem Spiel steht
    ohn, bevor, geb, ab_, warm_, somm, lufd, leben, wel, su, lf = TE("ohnmächtig"), TE("bevor"), TE("gebunden"), TE("Aber"), TE("warm"), TE("Sommertag"), TE("Luftdruck"), TE("Leben"), TE("Welcher"), TE("Stoppuhr"), TE("läuft"); B2, C2 = ab_ - .25, wel - .25; SUB = (TE("Planeten") - .3, ohn + .30)
    def teaser(P, t, oxi):
        Q = P.teil(TE.a, B2, None, "links")
        if Q:      # Schuhbaendel gegen Stoppuhr
            himmel_(Q); sterne_(Q); Q.planet("mars", 1375, 440, 84, lon=t * 12, lat=8, sun=(-46, 20), glow=(255, 130, 80)); land(Q, "moonfloor", 760, 1.5, 540, (.80, .84, 1.04)); Q.halo(760, 980, 700, (255, 150, 90), .35); st = SUB[1]
            fr = 33 * ss(TE("Auf") , st + .1, t) if t < bevor + .3 else 33 + 2 * sn(t * 14) if t < geb + .12 else 33 * (1 - ein((t - geb - .12) / .28)); ru = 8 * math.exp(-max(0, t - st) * 5) * sn((t - st) * 50) * (t > st); tp(Q, "schuh_offen", 830 + ru, 800, 1.02, frame=int(round(fr)), sh=.45)
            uhr_gross(Q, 80, 765, 1.22, SUB[0], SUB[1], 12, SUB[1], TE.a + .18); staub(Q, 80, 1080, TE.a + .48, (.7, .68, .8), 10, .7, 240); Q.word("OHNMÄCHTIG!", 570, 400, 175, st - .04, None, "rot", .02, "pop", maxw=1250); Q.burst(80, 760, st, 40, "spark", 640, .7, 6, col=((70, 70, 255), (190, 190, 255))); t > geb + .3 and staub(Q, 900, 1130, geb + .36, (.7, .68, .8), 8, .6, 300)
        Q = P.teil(B2, C2, "rechts", "rechts")
        if Q:      # ein Sommertag im Nebel: nur der Umriss eines Liegestuhls
            hell = ss(somm - .3, somm + .6, t); verlauf(Q, NEBEL_BG, 1.); Q.halo(560, 560, 760, (255, 236, 170), .55 + .35 * hell); Q.strahlen(560, 560, 760, (255, 236, 180), 14, .28 * hell, 7); k = ss(B2, B2 + 1.6, t); dk = lerp(.14, .34, hell); tp(Q, "sonnenschirm", 720, 1120 + 8 * sn(t), 1.35, (dk, dk * .9, dk * 1.6), 8, frame=0, foot=True, a=.85 * k, sh=0); tp(Q, "liegestuhl", 520, 1120 + 8 * sn(t), .92, (dk, dk * .9, dk * 1.6), frame=0, foot=True, a=.92 * k, sh=0)
            abs(schieb(Q)[0]) < 900 and nebel_(Q, lerp(.95, .66, ss(B2, warm_, t)) * (1 - min(1, abs(schieb(Q)[0]) / 900)), (214, 168, 222), 200, 1300, 60)
            Q.p("fragezeichen", 545, 560 + 12 * sn(t * 2), .62, TE("Ort") - .1, frame=int(t * 24))
            d = fall(t, warm_ - .35)
            if d is not None: Q.halo(1180, 760, 360, (255, 150, 80), .4); tp(Q, "thermometer", 1180, 1120 - d, 1.25, rot=4, frame=TF(.29 * ss(warm_ - .05, somm + .2, t)), foot=True); Q.tag("wie im Sommer", 1180, 400, 62, "orange", somm - .05)
            d = fall(t, lufd - .30)
            if d is not None: druckuhr(Q, 35, 725 - d, .66, lerp(.95, -.14, back((t - lufd) / .7, 1.2))); Q.tag("reicht zum Leben", 35, 1105, 62, "gruen", leben - .12); Q.burst(35, 700, leben, 30, "spark", 640, .7, 3)
        Q = P.teil(C2, None, "links")
        if Q:      # Gluecksrad mit sieben Planeten und einem Fragezeichen
            HA = TE.z - .55; x, y, s = 690, 775, .735; u = cl((t - HA + 2.6) / 2.6); w = -560 * max(0, HA - 2.6 - t) + -560 * 2.6 / 2.6 * (1 - u) ** 2.6; Q.halo(x, y, 760, (255, 190, 90), .5); Q.strahlen(x, y, 800, (255, 210, 120), 16, .35, 10); tp(Q, "gluecksrad", x, y, s, rot=w, sh=.5)
            F_ = ["mercury", "mars", "jupiter", "uranus", None, "saturn", "venus", "neptune"]; r = 1.34 * 262 * s
            for i, n in enumerate(F_):
                a = math.radians(45 * i + w); px, py = x + r * sn(a), y - r * cs(a); g = 1 + (.15 * sn(pi * cl((t - HA) / .3)) if n == "mercury" and u >= 1 else 0)
                if n: Q.planet(n, px, py, {"jupiter": 84, "saturn": 50, "mercury": 62}.get(n, 70) * g * s / .735 * .88, lon=t * 20 + i * 40, lat=8, sun=(-40, 22))
                else: Q.p("fragezeichen", px, py, .24, None, rot=0, frame=0)
            for i in range(16): a = math.radians(22.5 * i + 11.25 + w); int(t * 8 + i) % 2 or Q.halo(x + 2.02 * 262 * s * sn(a), y - 2.02 * 262 * s * cs(a), 46, (255, 236, 170), .8)
            kl = 18 * abs(sn(w * pi / 45)) if u < 1 else 0; tp(Q, "gluecksrad_zeiger", x, y - 2.16 * 262 * s + 6, .42, rot=kl); Q.burst(1300, 760, lf, 40, "spark", 620, .7, 4)
            uhr_gross(Q, 1290, 760, 1.05 + .07 * sn(pi * cl((t - lf) / .25)), lf, TE.z, 4, t0=su - .2)
        PT.ballon(P); oxi()

    # ================================================= Merkur
    mk, tag_, g430, nacht_, k180, verb, erfr, nein, zeit, kl2, luft_, ldr, zehn, sek, schl = M("Merkur"), M("Tag"), M("430"), M("Nacht"), M("-180"), M("verbrennen"), M("erfrieren"), M("Nein"), M("Zeit"), M("keine"), M("Luft"), M("Luftdruck"), M("10"), M("Sekunden"), M("Schluss"); A3, D3 = M("Am") - .25, M[2] - .25; E3 = ldr + .30; LAUF = (ldr + .42, schl + .04, 12); stopp = LAUF[1]
    def boden_(Q, warm=0.): land(Q, "moonfloor", 815, 1.5, 540, GRAU)
    def merkur(P, t, oxi):
        Q = P.teil(M.a, A3, None, "links")
        if Q: k = ss(-.2, A3 - M.a, t - M.a); R = lerp(170, 370, k ** 1.2); x, y = lerp(1120, 990, k), lerp(600, 715, k); Q.halo(x - R, y - R * .6, R * 1.5, (255, 190, 110), .5); Q.planet("mercury", x, y, R, lon=20 + 14 * t, lat=6, sun=(-46, 20), glow=(255, 190, 130)); Q.tag("1. HALT", 130, 400, 66, "orange", M("Halt") - .05); Q.word("MERKUR", 200, 560, 200, mk - .06, None, "gold", .03, maxw=800)
        S_ = P.teil(A3, D3, "rechts", "oben"); tn = None
        if S_:      # Oxi steht genau auf der Grenze: links Tag, rechts Nacht
            Q = S_; himmel_(Q); sterne_(Q, 1., 5); kt, kn = ss(tag_ - .1, tag_ + .5, t), ss(nacht_ - .15, nacht_ + .4, t); Q.sonne(-190, 500, 150); Q.halo(-190, 500, 620, (255, 220, 150), .7); boden_(Q); tn = (kt, kn)
            Q.halo(-250, 1130, 330, (255, 80, 20), .9 * kt); tp(Q, "pfanne_ei", -215, 1118, .80, foot=True, frame=int(t * 30), rot=3 * sn(t * 15) * kt); t > A3 + .1 and tp(Q, "ente_eis", 1235, 1125, .68 * back(cl((t - nacht_) / .4), 1.5) if t > nacht_ else .001, foot=True, frame=0)
            th = TF(.06 + .90 * ss(g430 - .8, g430 + .2, t)); tp(Q, "thermometer", 105, 1120, 1.18, rot=-4, frame=th, foot=True); dn = fall(t, nacht_ - .05)
            if dn is not None: tp(Q, "thermometer", 975, 1120 - dn, 1.18, rot=4, frame=TF(.25 - .23 * ss(k180 - .5, k180 + .5, t)), foot=True)
            if t > M[1] - .05:      # du rennst hin und her
                xs = track([(0, (760,)), (M[1], (300,), .45), (erfr - .15, (850,), .45)], t)[0]; lf_ = t < M[1] + .45 or erfr - .15 < t < erfr + .3; e = t - M[1] + .05; zi = 6 * sn(t * 55) if erfr + .3 < t < nein else 0
                fig(Q, "du_walk" if lf_ else "du_shock", xs + zi, 1172 - 500 * (1 - back(e / .3, 1.2)) * (e < .3), .60, flip=t < M[1] + .5)
                Q.p("schneeflocke", 640, 800, .26, erfr + .25, nein + .1, rot=t * 50, frame=0); Q.p("schneeflocke", 960, 640, .22, erfr + .35, nein + .1, rot=-t * 60, frame=0)
        Q = P.teil(D3, E3, "unten", "links")
        if Q:      # Luft im Wuerfel: Erde gegen Merkur
            himmel_(Q); sterne_(Q, 1., 5); boden_(Q); Q.planet("earth", 130, 420, 84, lon=t * 20 + 10, lat=14, sun=(-40, 22), glow=(120, 180, 255)); Q.planet("mercury", 690, 420, 62, lon=t * 20, lat=6, sun=(-40, 22)); wuerfel(Q, 130, 800, .82, 90, (120, 205, 255), 10, 1.5); wuerfel(Q, 690, 800, .82, 2, (120, 205, 255), 10, 1.5, 4); Q.tag("Luft bei uns", 130, 1085, 50, "blau", D3 + .1); Q.tag("Luft auf Merkur", 690, 1085, 50, "grau", kl2 - .3); druckuhr(Q, 1235, 740, .66, lerp(0, -1, ss(kl2, luft_ + .35, t)) + (.02 * sn(t * 40) if t > luft_ + .3 else 0), D3 + .05); Q.word("FAST 0", 1235, 1085, 110, luft_ + .1, None, "rot", .02, "pop", maxw=480)
        Q = P.teil(E3, None, "rechts")
        if Q:      # Stoppuhr im Merkurstaub
            himmel_(Q); sterne_(Q, 1., 7); boden_(Q); Q.sonne(1330, 440, 92); Q.halo(1330, 440, 420, (255, 220, 150), .55); uhr_gross(Q, 560, 760, 1.28, LAUF[0], LAUF[1], 12, stopp, E3 - .1, 60, 90, zehn - .1); staub(Q, 560, 1080, E3 + .22, (.72, .74, .86), 12, .8, 320); Q.count("10–15 s", 1130, 690, 165, zehn - .05, None, "rot" if t > stopp else "gold"); Q.tag("dann wirst du ohnmächtig", 1130, 840, 46, "rot", schl - .05); Q.burst(560, 760, stopp, 44, "spark", 720, .7, 6, col=((70, 70, 255), (190, 190, 255)))
        sz = A3 - .1 < t < M[1] + 2.2
        gu = E3 < t; PT.ballon(P, 1, 1 if t > D3 else .92); gu and gummiseil(P, stopp - .62, stopp + .06); oxi(); gu and gummiseil(P, stopp - .62, stopp + .06, vorn=True)
        if tn and S_: f = (1 - ss(D3 - .26, D3 - .02, t)) * ss(A3 - .1, A3 + .1, t); tagnacht(S_ if abs(schieb(S_)[1]) < 30 else P, tn[0] * f, tn[1] * f)
        if S_:      # Schrift erst nach der Faerbung
            Q = S_; kz = 1 - ss(D3 - .3, D3, t); xg = Q.xy(540, 760)[0] / S3.W; 0 < xg < 1 and abs(schieb(Q)[1]) < 30 and (flirren(Q, ss(tag_, tag_ + .6, t) * kz, (255, 130, 40), 80, (30, -330), 3, 0, xg, 1.5), flirren(Q, ss(nacht_, nacht_ + .6, t) * kz, (150, 200, 255), 80, (-40, 210), 4, xg, 1, 1.5)); weg = ein((t - M[1] + .1) / .3) if t > M[1] - .1 else 0
            if weg < 1: dy = -420 * weg; t > g430 - .8 and Q.count(f"{int(430 * ss(g430 - .8, g430 + .06, t))} °C", 260, 420 + dy, 180, g430 - .8, None, "rot"); t > k180 - .6 and Q.count(f"–{int(180 * ss(k180 - .6, k180 + .1, t))} °C", 1060, 420 + dy, 180, k180 - .5, None, "eis"); Q.tag("am Tag", 330, 560 + dy * 1.4, 50, "orange", tag_ - .05); Q.tag("in der Nacht", 1190, 560 + dy * 1.4, 50, "blau", nacht_ - .05)
            if M[1] + .45 < t < erfr - .1:      # Schweisstropfen
                for j in range(3):
                    for q in (-1, 1): u_ = (t * 1.5 + j / 3 + .15 * q) % 1; X, Y, z = Q.xy(300 + q * (150 + 120 * u_), 700 - 130 * u_ + 330 * u_ * u_); R = 13 * (1 - u_ ** 3); w = math.atan2(-130 + 660 * u_, q * 120); pts = [(X - cs(w) * R * 2.3, Y - sn(w) * R * 2.3)] + [(X + cs(w + b) * R, Y + sn(w + b) * R) for b in np.linspace(-1.9, 1.9, 14)]; cv2.fillPoly(P.img, [np.int32(np.array(pts) * 8)], (255, 222, 130), cv2.LINE_AA, 3); cv2.circle(P.img, (int((X - R * .2) * 8), int((Y - R * .3) * 8)), int(R * .28 * 8), (255, 255, 250), -1, cv2.LINE_AA, 3)
            Q.tag("VERBRENNEN?", 190, 420, 84, "rot", verb - .08, zeit - .35, -4); Q.tag("ERFRIEREN?", 950, 420, 84, "blau", erfr - .08, zeit - .35, 4); [Q.strike(x_, 420, 560, r_, nein - .02 + .12 * i, zeit - .35) for i, (x_, r_) in enumerate(((190, -10), (950, 9)))]
        if zeit - .34 < t < D3 + .1: dz = fall(t, zeit - .28); dz is not None and uhr_gross(P.teil(A3, D3, "rechts", "oben") or P.fixed, 520, 745 - dz, 1.10, zeit, zeit + 2, 5); P.burst(540, 1040, zeit + .04, 30, "spark", 560, .6, 2)
        nachhall(P)

    # ================================================= Der Unfall
    unf, sech, nasa_, ra, vk, plo, loest, schla, vier, tech, ohn2, das, spu, zun, koch = L("Unfall"), L("Sechzigerjahren"), L("NASA"), L("Raumanzug"), L("Vakuumkammer"), L("Plötzlich"), L("löst"), L("Schlauch"), L("14"), L("Techniker"), L("ohnmächtig"), L("Das", 2), L("Spucke"), L("Zunge"), L("kochen"); B4 = L("In") + .36; C4 = das - .22; D4 = L[2] - .28; E4 = L[3] - .28; F4 = L("Sie") - .04; G4 = L[4] - .26; X4 = L[5] - .34; LAUF4 = (loest + .1, ohn2 + .10, 14); st4 = LAUF4[1]; ueb = L("überlebt"); reg, kein, fall_, anh, aus_, zer = L("Regel"), L("keinen"), L("Fall"), L("anhalten"), L("aus", 2), L("zerreisst"); pop = zer + .16; drei, plan, weit, geg = L("3"), L("Planeten"), L("weiter"), L("Gegenteil"); AU = [L("Ausatmen", i) for i in (1, 2, 3)]
    PX = 575; rs_ = L("jetzt") + .22
    def leblanc(P, t, oxi):
        Q = P.teil(L.a, B4, None, "links")
        if Q: Q.rangliste(L.a + .02, PT.STAND["k1"], "Merkur", None, [], 540, 530, 1.06, wechsel=L.a + .15); Q.tag("Woher weiss man das?", 540, 800, 76, "blau", L("Woher") - .05); Q.word("EIN UNFALL!", 540, 1010, 190, L("Aus") - .04, None, "rot", .025, "pop", maxw=1100)
        drin = B4 - .35 < t < C4 + .1 or D4 - .35 < t < E4 + .1
        if drin:
            a2 = t > D4 - .4; Q = P.teil(B4, C4, "rechts", "zoom") if not a2 else P.teil(D4, E4, "rechts", "links"); alt = P.img.copy() if Q and not a2 and t > C4 - .24 else None
            if Q:
                los = t > loest + .02 and not a2; al = los * (1 - ss(st4 + .4, st4 + 1., t) * 0); puls = .5 + .5 * sn(t * 11); rt = al * (.35 + .65 * puls); bl = ss(L("strömt") - .2, L("Luft") + .5, t) if a2 else 0
                def innen(P_):
                    fx, fy = PX, 1085; hell = lerp(.42, 1.0, ss(L("Luft"), ueb - .1, t)) if a2 else .42; ti = (hell * 1.12, hell * 1.04, hell)
                    if a2 and t > ueb - .15: w = prop("astronaut_visier_wave"); s_ = .60 * 293 / 146.5; X, Y, z = P_.xy(fx, fy - 1.61 * 293 * .60); blit(P.img, w["spr"][int(t * 30) % w["n"]], X, Y, s_ * z, 0, 1., tint=ti)
                    else: fig(P_, "anzug_voll", fx + (5 * sn(t * 34) * math.exp(-max(0, t - loest) * 1.2) if los else 0), fy, .60, tint=ti, sh=.5)
                    bx, by = fx - 26, fy - 242
                    if not los and not a2: schlauch(P_, [(150, 700), (225, 800 + 10 * sn(t * 2)), (330, 925), (450, 930), (bx, by)], 15)
                    elif los:      # Schlauch peitscht, Luft zischt aus dem Anzug
                        q = math.exp(-(t - loest) * .55); w = [sn(t * 21 + .9 * i) * 62 * q * i / 3 for i in range(5)]; E = [(150, 700), (215, 770 + w[1]), (290, 800 + w[2]), (350 + w[2] * .3, 760 + w[3]), (400 + w[3] * .5, 700 + w[4])]; schlauch(P_, E, 15)
                        for i in range(26): u = (t * 2.6 + i / 26) % 1; an = 2.5 + .9 * sn(i * 7.7); X, Y, z = P_.xy(bx + cs(an) * 330 * u, by - sn(an) * 230 * u); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int((4 + 13 * u) * 8), tuple(v * q + 30 for v in (230 * (1 - .6 * u), 205 * (1 - .6 * u), 170 * (1 - .6 * u))), -1, cv2.LINE_AA, 3)
                    if bl > .02:      # Luft stroemt zurueck
                        r = np.random.default_rng(4)
                        for i in range(int(150 * bl)): u = (t * r.uniform(.5, .9) + r.random()) % 1; yy = 820 + r.uniform(-290, 290); x = KX - LR + 2 * LR * u; y = lerp(820, yy, min(1, u * 2.2)) + 18 * sn(t * 4 + i); X, Y, z = P_.xy(x, y); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(r.uniform(5, 10) * 8), (255, 206, 110), -1, cv2.LINE_AA, 3); cv2.circle(P.img, (int((X - 2) * 8), int((Y - 3) * 8)), 20, (255, 250, 236), -1, cv2.LINE_AA, 3)
                kammer(Q, innen, 1. if not al else .8 + .2 * puls, rt * .9, .72 * ss(tech, st4 + .5, t) if not a2 else .72 * (1 - ss(L("strömt"), L("Kammer"), t)), bl)
                if not a2: flirren(Q, .8 * ss(B4 + .1, B4 + .6, t) * (1 - ss(C4 - .5, C4 - .25, t)), (190, 215, 255), 90, (90, -160), 7, gr=1.3)
                if not los and int(t * 2.4) % 2: [Q.halo(x, yy, 90, c, .9) for x, yy, c in ((-95, 640, (90, 255, 140)), (985, 400, (255, 190, 70)))]
                if not a2 and t < loest: rauch(Q, 60, 980, B4 + .5, 10, (.75, .82, .95), .55, 2.2, 3, 200, 420); rauch(Q, 60, 980, B4 + 2.2, 10, (.75, .82, .95), .55, 2.2, 4, 200, 420)
                if rt > .05: [Q.halo(x, 400, 420, (255, 40, 30), .75 * rt) for x in (-330, 1410)]
                if not a2:
                    v = lerp(0, -1, ss(loest + .15, schla + .55, t)) + .02 * sn(t * 30) * los; up = ein((t - L[1] + .15) / .35) if t > L[1] - .15 else 0
                    if up < 1: druckuhr(Q, 1225, 735 - 900 * up, .56, v, B4 + .35); Q.tag("Luft im Anzug", 1225, 1050 - 900 * up, 46, "dunkel", B4 + .45)
                    Q.tag("1960er-Jahre", -140, 575, 50, "weiss", sech + .25, loest - .1); Q.stempel("SCHLAUCH AB!", 560, 520, schla - .2, L[1] - .1, "rot", 96, -5)
                    if t > L[1] - .1: uhr_gross(Q, 1235, 700, 1.0, LAUF4[0], LAUF4[1], 14, st4, L[1] - .12); t > vier and Q.count(f"{min(14, int(14 * cl((t - LAUF4[0]) / (st4 - LAUF4[0])) + 1e-6))} s", 1235, 1055, 150, vier, None, "rot" if t > st4 else "gold"); Q.burst(1235, 700, st4, 40, "spark", 620, .7, 6, col=((70, 70, 255), (190, 190, 255)))
                else: druckuhr(Q, 1225, 735, .56, lerp(-1, 0, ss(L("strömt") + .1, L("Kammer") + .3, t)), None); Q.tag("Luft in der Kammer", 1215, 1050, 42, "blau", D4 + .2); Q.word("ÜBERLEBT!", 560, 430, 170, ueb - .06, None, "gruen", .025, "pop"); Q.burst(PX, 700, ueb, 11, "heart", 620, 1., 4, size=.9)
            if Q and alt is not None: k = ss(C4 - .24, C4 - .03, t); P.img[:] = cv2.addWeighted(alt, k, P.img, 1 - k, 0)
        Q = P.teil(C4, D4, "zoom", "links")
        if Q:      # Spucke kocht
            k = ss(L("fängt") - .2, koch + .1, t); x, y = 740, 760; Q.strahlen(x, y, 880, (255, 130, 150), 14, .25, 8); wb = 1 + .012 * sn(t * 24) * k; s = .80 * lerp(.90, 1.10, cl((t - C4) / (D4 - C4))) * (wb + .012 * sn(t * 7)); tp(Q, "zunge_kocht", x, y, s, frame=int((t - C4) * lerp(14, 30, k)), sh=.45); Q.tag("ganz ohne Hitze", 1235, 540, 46, "dunkel", koch + .1); Q.tag("Spucke", 250, 905, 60, "blau", spu - .08); ss(0, .2, t - spu) > .5 and Q.pfeil(365, 905, 520, 905, spu) if 0 else None
            for i in range(14): u = (t * .8 + i / 14) % 1; X, Y, z = Q.xy(x - 260 + 40 * (i * 5 % 14) + 20 * sn(t * 3 + i), y - 130 - 420 * u); kk = k * sn(pi * u); kk > .05 and S3.halo(P.img, X, Y, 90 * z, (225, 235, 255), .30 * kk)
            Q.word("KOCHT!", 740, 400, 200, koch - .10, None, "rot", .03, "pop")
        Q = P.teil(E4, F4, "rechts", "oben")
        if Q:      # wichtigste Regel
            flirren(Q, .9 * ss(E4, E4 + .5, t) * (1 - ss(F4 - .4, F4 - .1, t)), (255, 190, 220), 90, (60, -230), 5, gr=1.4)
            d = fall(t, rs_ - .32); Q.halo(640, 640, 800, (255, 190, 90), .35)
            if d is not None: schrift_schild(Q, 520, 822 - d, .98, [("NIE", 200, L("Im") - .25, "rot"), ("LUFT ANHALTEN", 130, L("Luft", 2) - .15, "rot")]); staub(Q, 520, 1160, rs_, (.9, .72, .86), 10, .7, 260); Q.tag("WICHTIGSTE REGEL", 520, 388, 64, "gold", L("wichtigste") - .05)
            e = t - L("wichtigste") + .1
            if e > 0: fig(Q, "du_backen", 1215, 1172 + 700 * (1 - back(e / .4, 1.2)), .74 * (1 + .012 * sn(t * 9)), 3 * sn(t * 5.5), sh=.35)
            Q.p("kreuz", 1370, 620, .34, anh, frame=0)
        Q = P.teil(F4, G4, "unten", "zoom")
        if Q:      # die Lunge: zwei Ballons, die zu gross werden
            x, y = 600, 905; u = ss(L("dehnt") - .15, zer + .05, t); k = t < pop; dr = 7 * u * sn(t * 52) * k; Q.halo(x, 760, 760, (120, 120, 255), .35)
            fig(Q, "du_backen" if k else "du_shock", x + dr, 1205, 1.12); roentgen(Q, x + dr, y, u, t, pop); Q.tag("Luft dehnt sich aus", 1215, 560, 46, "blau", aus_ - .3, pop - .05); Q.word("RISS!", 1210, 620, 200, pop - .02, None, "rot", .02, "pop", maxw=480); Q.burst(x, y, pop, 50, "spark", 900, .8, 3, col=((255, 210, 150), (255, 255, 255)))
        kh = ss(G4 - .1, G4 + .3, t) * (1 - ss(X4 - .2, X4 + .15, t)); himmel_(P.fixed, round(kh, 2)); kh > .02 and (sterne_(P.fixed, kh, 11, 130, 900), flirren(P.fixed, kh * .8, (200, 210, 255), 90, (-260, 20), 6, gr=1.2))
        Q = P.teil(G4, X4, "zoom", "oben")
        if Q:
            Q.tag("UNSERE REISE", 590, 400, 62, "gold", G4 + .15)      # drei Planeten weiter
            PL_ = [("mercury", "Merkur", -35, 850, 62), ("mars", "Mars", 265, 860, 74), ("venus", "Venus", 640, 850, 112), ("jupiter", "Jupiter", 1185, 835, 205)]; ho = [drei - .1, plan + .05, weit - .05]; pts = []
            for i, (n, nm, x, y, R) in enumerate(PL_):
                g = (1 + .10 * sn(pi * cl((t - ho[i - 1] - .3) / .3)) if i else 1) * back(cl((t - G4 - .12 * i) / .45), 1.5); y += 7 * sn(t * 2.2 + i * 1.4)
                if g < .03: continue
                Q.planet(n, x, y, R * g, lon=t * 16 + 60 * i, lat=7, sun=(-40, 22), glow=(255, 200, 150)); Q.label(nm, x, y + R + 46, 44); i and Q.tag(str(i), x, y - R - 52 if i < 3 else y + 20, 62 if i < 3 else 92, "orange", ho[i - 1] + .28)
            for i, a in enumerate(ho):
                (x0, y0, r0), (x1, y1, r1) = [(p[2], p[3] - p[4] - (8 if j else 8), p[4]) for j, p in enumerate(PL_[i:i + 2])]; k = cl((t - a) / .34); m = int(14 * k)
                for j in range(m + 1): u = j / 14; X, Y, z = Q.xy(lerp(x0, x1, u), lerp(y0, y1, u) - 190 * sn(pi * u)); t > a and cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(8 * 8), (90, 210, 255), -1, cv2.LINE_AA, 3)
            e = t - L("diese") + .1
            if e > 0: k = back(e / .35, 1.6); wob = 4 * sn(t * 3); schrift_schild(Q, -35, 575, .34 * k, [("NIE", 200, -9, "rot"), ("LUFT ANHALTEN", 130, -9, "rot")], rot=0)
            e = t - L("gilt") + .1
            if e > 0: k = back(e / .35, 1.5); dreh = cl((t - geg + .12) / .42); sx = cs(pi * dreh); schrift_schild(Q, 1185, 545, .42 * k, [("?", 330, L("gilt") if dreh < .5 else 1e9, "rot")] if dreh < .5 else [("?!", 330, geg + .1, "gruen")], sx=max(.05, abs(sx))); Q.burst(1185, 470, geg + .12, 40, "spark", 560, .7, 7)
        if t > X4 - .3:      # Oxi atmet aus, dreimal staerker
            fx, fy, fs = PT._oxi_ort(P); en = 1 - ss(T - 1.0, T - .55, t)
            for i, a in enumerate(AU):
                e = t - a - .05
                if 0 < e < 1.15 and en > 0:
                    for j in range(16): u = e * 1.5 - j * .035; r_ = np.random.default_rng(j + 20 * i); 0 < u < 1 and S3.blit(P.img, prop("wolke")["spr"][0], *P.xy(fx + 170 * fs + (260 + 200 * i) * eout(u, 2) * r_.uniform(1.2, 2.2), fy - 500 * fs + r_.uniform(-1, 1) * 130 * u - 40 * u)[:2], (.10 + .34 * u) * r_.uniform(.7, 1.1), 30 * (r_.random() - .5), .85 * (1 - u) ** .8 * en, tint=(1.05, 1.02, 1.))
                P.word("AUSATMEN!", 900, (425, 560, 870)[i], (112, 138, 190)[i], a, T - .95 + .04 * i, ("cream", "gold", "rot")[i], .02, "pop", maxw=1020)
        if t > T - 1.05: k = ss(T - 1.05, T, t); P.fixed.planet("mars", lerp(1750, 1180, k), lerp(480, 600, k), lerp(40, 120, k), lon=-60 + 16 * (t - T), lat=6, sun=(-42, 20), glow=(255, 150, 90))
        PT.ballon(P, lerp(1, -1, ss(X4 - .1, X4 + .3, t)) if t < T - 1.1 else lerp(-1, 1, ss(T - 1.1, T - .6, t)), .92); oxi()

    lauf = PT.stoppuhr([LAUF, LAUF4])
    def uhr(t): return None if t < su - .1 or t > st4 + .9 and t < L[2] - 9 or t > C4 - .2 or M.a - .05 < t < zeit - .2 or L.a - .05 <= t < B4 + .3 else lauf(t) if E3 < t < L.a or t > LAUF4[0] else "0:00"
    return dict(
        mood="suspense", counter=None, theme=dict(hook="space", teaser="gold", merkur="deep", leblanc="rose"), trans=dict(teaser="left", merkur="zoom", leblanc="left"),
        scenes=dict(hook=hook, teaser=teaser, merkur=merkur, leblanc=leblanc), uhr=uhr, uhr_titel="STOPPUHR", uhr_rot=[(stopp, L.a), (st4, C4)],
        cam=[(0, (40, 10, 1.05)), (W1, (0, 0, 1.0), .5), (lang_, (0, 0, 1.0)), (O1, (0, 10, 1.05), 1.3), (R1 + .2, (0, 0, 1.0), .5), (D1 + .2, (0, 0, 1.03), 2.5), (X1, (0, 0, 1.0), .5), (A3 + .3, (0, 0, 1.04), 4.), (D3, (0, 0, 1.0), .4), (B4 + .1, (0, 0, 1.0), .4), (plo - .1, (45, 0, 1.07), 3.6), (loest - .05, (45, 30, 1.11), .6), (L[1] - .45, (0, 0, 1.0), .5), (D4 + .3, (0, 4, 1.02), 2.5), (E4, (0, 0, 1.0), .4), (F4 - .35, (50, 0, 1.06), F4 - E4 - .5), (F4 + .05, (0, 0, 1.0), .35), (G4 + .1, (-25, 0, 1.0), .3), (X4 - .3, (40, 0, 1.05), X4 - G4 - .5), (X4 + .05, (0, 0, 1.0), .35)],
        shake=[(RISS, 30), (HELM, 18), (lang_ + .04, 26), (lb + .1, 12), (SUB[1], 24), (zeit + .04, 24), (stopp, 22), (loest, 30), (st4, 22), (rs_, 18), (pop, 36)], rumble=[(RISS - .4, RISS, 7), (W1, lang_ - .3, 6), (loest, L[1], 5), (L("dehnt"), pop, 6)], blur=[(RISS, RISS + .28), (HELM, HELM + .5), (W1, W1 + 1.1)], warp=[(W1, 1.4), (T - .5, .55)], flash=[(RISS, .14), (SUB[1], .3), (stopp, .3), (st4, .3), (pop, .55)],
        oxi=oxi_plan(V, [(0.0, (-700, 1500, .5), "fly", "wow"), (O1 + .05, (-20, 1080, .50), "fly", "joy", dict(zu=(-200, 620))), (H("testet") + .05, (540, 1125, .64), "point", "wow", dict(zu=(540, 400), huepf=True)), (H("alle") + .05, (1060, 1100, .52), "up", "joy", dict(zu=(1290, 600))), (R1 - .1, (-300, 1150, .46), "side", "think", dict(zu=(700, 800))), (ding1, None, "think", "think", dict(zu=(700, 700))), (nimmt + .3, None, "point", "wow", dict(zu=(1000, 600))), (lb + .1, None, "up", "joy", dict(zu=(560, 700), huepf=True)),
                         (D1 + .05, (-150, 1150, .50), "side", "meh", dict(zu=(830, 700))), (merk, None, "point", "happy", dict(zu=(830, 700))), (X1 + .02, (40, 1160, .68), "talk", "joy", dict(zu=(300, 500), huepf=True)), (H("leicht"), None, "up", "joy", dict(zu=(300, 400))), (H("Perfekt"), None, "thumbs", "joy", dict(zu=(900, 700), huepf=True)),
                         (TE.a + .05, (1330, 1140, .37), "sideL", "think", dict(zu=(700, 900))), (SUB[1], None, "shock", "wow", dict(zu=(100, 750), huepf=True)), (geb + .2, None, "shrug", "sad", dict(zu=(830, 1000))), (B2 + .1, (1390, 1150, .30), "sideL", "think", dict(zu=(520, 900))), (somm, None, "love" if 0 else "hug", "love", dict(zu=(520, 900))), (lufd, None, "pointL", "wow", dict(zu=(35, 720))), (C2 + .05, (-130, 1140, .48), "point", "wow", dict(zu=(735, 500))), (lf + .1, None, "up", "joy", dict(zu=(735, 400), huepf=True)),
                         (TE[3] - .25, (-60, 1155, .60), "talk", "joy", dict(zu=(735, 500), huepf=True)), (M.a + .05, (-140, 1130, .42), "point", "wow", dict(zu=(960, 760))), (A3 + .05, (540, 1150, .50), "down", "wow", dict(zu=(100, 700))), (g430 - .3, None, "shock", "wow", dict(zu=(60, 700))), (nacht_ - .1, None, "hug", "sad", dict(zu=(1000, 700))), (M[1] - .1, (540, 1085, .36), "think", "think", dict(zu=(300, 900))), (erfr, None, "side", "wow", dict(zu=(800, 900))), (nein - .05, None, "shrug", "meh", dict(zu=(540, 700))), (zeit - .32, (160, 1140, .40), "shock", "wow", dict(zu=(540, 700), huepf=True)),
                         (D3 + .05, (-330, 1140, .38), "point", "think", dict(zu=(130, 800))), (kl2, None, "shock", "wow", dict(zu=(690, 800))), (E3 + .05, (40, 1140, .44), "side", "think", dict(zu=(600, 760))), (zehn, None, "shock", "wow", dict(zu=(600, 760))), (stopp + .07, (40, -620, .44), "up", "wow", dict(zu=(40, 200))),
                         (L.a + .1, (-250, 2200, .42), None, None), (L.a + .6, (-240, 1140, .42), "think", "think", dict(zu=(540, 800))), (unf, None, "shock", "wow", dict(zu=(540, 950), huepf=True)), (B4 + .1, (-285, 1150, .38), "side", "think", dict(zu=(575, 800))), (vk, None, "point", "happy", dict(zu=(575, 800))), (loest, None, "shock", "wow", dict(zu=(575, 800), huepf=True)), (L[1], None, "hug", "sad", dict(zu=(1235, 700))),
                         (C4 + .05, (-190, 1145, .46), "side", "wow", dict(zu=(740, 800))), (koch, None, "shock", "sad", dict(zu=(740, 800), huepf=True)), (D4 + .05, (-285, 1150, .38), "point", "wow", dict(zu=(575, 800))), (ueb, None, "thumbs", "joy", dict(zu=(575, 800), huepf=True)), (E4 + .05, (-210, 1145, .46), "point", "talk", dict(zu=(520, 650))), (anh, None, "salute" if 0 else "shock", "wow", dict(zu=(520, 650))), (F4 + .05, (-190, 1145, .46), "side", "wow", dict(zu=(640, 800))), (zer, None, "shock", "wow", dict(zu=(640, 800), huepf=True)), (pop + .4, None, "sad", "sad", dict(zu=(640, 900))),
                         (G4 + .05, (-330, 1150, .36), "point", "think", dict(zu=(1165, 600))), (geg, None, "shrug", "wow", dict(zu=(1165, 500))), (X4 + .02, (20, 1155, .68), "talk", "wow", dict(zu=(900, 600), huepf=True)), (T - .98, "links", "wave", "happy", dict(zu=(900, 600)))], start="da",
                     hops=[a + .05 for a in AU[1:]], spins=[]),
        sfx=ton("planeten-k1", dazu=[(.02, "whoosh", .25)]))
