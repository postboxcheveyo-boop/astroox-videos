"""schwarz-3d: Warum ist der Himmel nachts schwarz? Sterne bilden ein Fragezeichen, Wald und Sternenhimmel auf derselben Karte, Himmel aus lauter Sonnen, Steckbrief «Vermisst: Licht», Gruseldichter mit Rabe,
Lichtgrenze, gedehnte Welle, Spezialbrille zeigt das Nachgluehen, am Schluss wird aus dem Fragezeichen ein Ausrufezeichen. Bausteine: scenes/README.md"""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from PIL import Image, ImageDraw
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop, Spr, F, W, H
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
_c = {}; _z = dict(t=0., brille=[])
_gesicht = S3.draw_face
def _mitbrille(b, grid, *a, **k):      # traegt Oxi die Brille vor dem Visier, wird vom Gesicht nur der Mund gezeichnet (sonst lagen die Augen auf den Glaesern)
    v = b.copy() if any(p <= _z["t"] < q for p, q in _z["brille"]) else None; o = _gesicht(b, grid, *a, **k)
    if v is not None: g = np.array(grid, float).reshape(7, 9, -1)[..., :2]; p, q = g[4, 0] * .7 + g[3, 0] * .3, g[4, 8] * .7 + g[3, 8] * .3; yy, xx = np.mgrid[0:b.shape[0], 0:b.shape[1]]; m = yy < p[1] + (xx - p[0]) * (q[1] - p[1]) / (q[0] - p[0]); b[m] = v[m]
    return o
S3.draw_face = _mitbrille

# ------------------------------------------------------------------ Helfer
def tp(P, name, x, y, s, tint=(1, 1, 1), rot=0., frame=None, a=1., fps=30, flip=False, foot=False, phase=0., sh=0., sx=1.):      # tint = BGR
    q = prop(name); sp = q["spr"][int((P.t + phase) * fps) % q["n"] if frame is None else int(frame) % q["n"]]; X, Y, z = P.xy(x, y); ay = sp.h * .985 if foot else None
    if sh: S = sp.shadow(); S3.blit(P.img, S, X + 14 * s * z, Y + 26 * s * z, s * z * 4, rot, sh * a, None if ay is None else S.w / 2, None if ay is None else (ay + 60) / 4, sx)
    S3.blit(P.img, sp, X, Y, s * z, rot, a, None, ay, (-1 if flip else 1) * sx, tint=tint)
def linie(P, a, b, th, col, al=1.):
    (x0, y0, z), (x1, y1, _) = P.xy(*a), P.xy(*b)
    if al >= .99: cv2.line(P.img, (int(x0 * 8), int(y0 * 8)), (int(x1 * 8), int(y1 * 8)), tuple(col[::-1]), max(1, int(th * z)), cv2.LINE_AA, 3); return
    l, r, o, u = int(min(x0, x1) - th - 2), int(max(x0, x1) + th + 2), int(min(y0, y1) - th - 2), int(max(y0, y1) + th + 2); l, o, r, u = max(0, l), max(0, o), min(W, r), min(H, u)
    if r > l and u > o and al > .01: z_ = P.img[o:u, l:r]; k = z_.copy(); cv2.line(k, (int((x0 - l) * 8), int((y0 - o) * 8)), (int((x1 - l) * 8), int((y1 - o) * 8)), tuple(col[::-1]), max(1, int(th * z)), cv2.LINE_AA, 3); cv2.addWeighted(k, al, z_, 1 - al, 0, z_)
def himmel(P, oben, unten, a=1., y0=-100, y1=1300):
    """Farbverlauf ueber das ganze Bild, faehrt mit dem Abschnitt mit"""
    x0, o_, _ = P.xy(-120, -700); x1, u_, _ = P.xy(1200, 2600); l, r, o, u = max(0, int(x0)), min(W, int(x1)), max(0, int(o_)), min(H, int(u_))
    if r <= l or u <= o or a < .01: return
    A, B = P.xy(0, y0)[1], P.xy(0, y1)[1]; g = np.clip((np.arange(o, u) - A) / (B - A), 0, 1)[:, None]; f = (np.array(oben[::-1]) * (1 - g) + np.array(unten[::-1]) * g)[:, None]; z = P.img[o:u, l:r]
    z[:] = np.broadcast_to(f, z.shape).astype(np.uint8) if a > .99 else (z * (1 - a) + f * a).astype(np.uint8)
def ruhig(P, k=.62, a=1120):
    g = 1 - (1 - k) * np.clip((np.arange(a, H) - a) / 240, 0, 1); z = P.img[a:H]; z[:] = cv2.multiply(z, np.broadcast_to((g * 255).astype(np.uint8)[:, None, None], z.shape), scale=1 / 255)
def nachhall(P):
    for c in P.st.cap:
        e = (P.t - c["t1"]) / .16
        if 0 <= e < 1: sp = P.st.cap_img(c, len(c["w"]) - 1); S3.blit(P.img, sp, 540, 1165 + sp.h / 2, 1., 0, 1 - e)
def funkel():
    if "fu" not in _c:
        yy, xx = np.mgrid[-48:48, -48:48].astype(np.float32); d = np.hypot(xx, yy); v = np.exp(-(d / 5.2) ** 2) * 1.5 + np.exp(-d / 9) * .42 + .5 * (np.exp(-np.abs(xx) / 1.3 - np.abs(yy) / 11) + np.exp(-np.abs(yy) / 1.3 - np.abs(xx) / 11)); v = np.clip(v * np.clip(1.2 - d / 44, 0, 1), 0, 1) * 255; _c["fu"] = Spr(np.dstack([v, v, v, np.zeros_like(v)]).astype(np.uint8), True)
    return _c["fu"]
def stern(P, x, y, s, a=1., col=(255, 244, 220)): X, Y, z = P.xy(x, y); S3.blit(P.img, funkel(), X, Y, s * z, 0, a, tint=(col[2] / 255, col[1] / 255, col[0] / 255), add=1)
_R = np.random.default_rng(12); NS = 240; SX, SY, SZ, SF = _R.uniform(-60, 1140, NS), _R.uniform(40, 900, NS), _R.uniform(.32, 1.0, NS) ** 1.5, _R.uniform(0, 6.28, NS)
def frage(n=20):      # Punkte eines Fragezeichens um (540, 500)
    A = [(540 + 118 * cs(rad(w)), 400 + 112 * sn(rad(w))) for w in np.linspace(-185, 62, 13)]; return A + [(566, 536), (543, 576), (540, 622)] + [(526, 712), (554, 712), (540, 700), (540, 726)]
def ausruf(): return [(540 + (34 if i % 2 else -34) * (1 - i / 21), lerp(290, 622, i / 15)) for i in range(16)] + [(526, 712), (554, 712), (540, 700), (540, 726)]
FR, AU = frage(), ausruf(); ZU = sorted(range(NS), key=lambda i: -SZ[i])[:20]; ZU.sort(key=lambda i: SY[i] + SX[i] * .2)
def sterne(P, a=1., f=0., r=0., an=None, linien=1., tief=False):
    """Sternenhimmel; f = 0..1 zwanzig Sterne wandern zum Fragezeichen, r = 0..1 vom Frage- zum Ausrufezeichen; an(i) = 0..1 Stern ist an"""
    t = P.t; pt = {}
    for i in range(NS):
        x, y, s, q = SX[i], SY[i], SZ[i], 1.
        if i in ZU: k = ZU.index(i); e = ss(0, 1, cl(f * 1.7 - k * .035)); u = ss(0, 1, cl(r * 1.5 - k * .025)); zx, zy = lerp(FR[k][0], AU[k][0], u), lerp(FR[k][1], AU[k][1], u); x, y = lerp(x, zx, e), lerp(y, zy, e) - 60 * sn(pi * e); s = lerp(s, .92, e); pt[k] = (x, y)
        elif f > 0: q = 1 - .45 * f * (330 < x < 750 and 230 < y < 800)
        o = 1. if an is None else an(i)
        o > .01 and stern(P, x, y, s * (.75 + .25 * sn(t * 2.6 + SF[i])) * back(o, 3) * (1.35 if i in ZU and f > .5 else 1), a * q * min(1, o * 2), ((255, 244, 220), (205, 224, 255), (255, 214, 170))[i % 3])
    if tief: [stern(P, SX[-i - 1], SY[i] + 900, SZ[i] * .9, a * .8) for i in range(NS)]
    lk = ss(.75, 1, f) * linien * (1 - ss(.02, .25, r) + ss(.8, 1, r)) * a
    if lk > .02: [linie(P, pt[k], pt[k + 1], 3, (150, 190, 255), .55 * lk) for k in range(15)] if r < .5 else [linie(P, pt[k], pt[k + 2], 3, (150, 190, 255), .55 * lk) for k in range(14)] + [linie(P, pt[a], pt[b], 3, (150, 190, 255), .55 * lk) for a, b in ((0, 1), (14, 15))]
def alp(P, tint=(1, 1, 1), dx=-330, y=1945, s=1.20):
    """Alp bei Nacht mit Huette, Boden laeuft nach unten aus"""
    sp = prop("almnacht")["spr"][0]; X, Y, z = P.xy(540 + dx, y); u = int(Y - 5); l, r = max(0, int(P.xy(-120, 0)[0])), min(W, int(P.xy(1200, 0)[0])); g = max(0, int(P.xy(0, 1410)[1]))
    if g < H and r > l: P.img[g:, l:r] = tuple(int(c * k) for c, k in zip((52, 30, 20), tint))
    S3.blit(P.img, sp, X, Y, s * z, 0, 1, None, sp.h, tint=tint)
    if 0 < u < H and r > l: P.img[u:, l:r] = P.img[u - 3:u, l:r].mean((0, 1)).astype(np.uint8)
def nachthimmel(P, hell=0.): himmel(P, (3, 4, 14), (14, 20, 48), 1., 0, 1000)

# Himmel aus lauter Sonnen: grosse (nahe) zuerst, dann fuellen kleinere (fernere) jede Luecke
def _wand():
    if "wa" not in _c:
        r = np.random.default_rng(4); q = 4; m = np.zeros((2080 // q, 1240 // q), np.uint8); A = []
        for R, n in ((96, 17), (66, 45), (46, 93), (32, 172), (23, 280), (16, 400)):
            for _ in range(n):
                fy, fx = np.nonzero(m == 0)
                if len(fy) < 60: break
                j = r.integers(len(fy)); x, y = fx[j] * q - 80, fy[j] * q - 60; A.append((x, y, R * r.uniform(.9, 1.1))); cv2.circle(m, (int(fx[j]), int(fy[j])), int(R / q * .96), 255, -1)
        _c["wa"] = A
    return _c["wa"]
def sonnenwand(P, k, a=1.):
    """k = 0 schwarz .. 1 lueckenlos hell; jede Sonne gleich hell, egal wie weit weg"""
    A = _wand(); N = len(A); g = ss(.45, 1., k); himmel(P, (255, 214, 110), (255, 196, 84), g * a); im = S3.planet_img("sun", 118, 20, 5); n = 0
    for i in range(N - 1, -1, -1):
        x, y, R = A[i]; e = cl((k - .86 * (i / N) ** .62) / .10)
        if e <= 0: continue
        X, Y, z = P.xy(x, y); R > 40 and e < 1 and S3.halo(P.img, X, Y, R * 2.6 * z, (255, 190, 90), .5 * (1 - e)); S3.blit(P.img, im, X, Y, R * z * back(e, 1.6) / im.R, (i * 47) % 360, a, tint=(1.25, .97, 1.06))
    g > .02 and himmel(P, (255, 246, 214), (255, 238, 190), .24 * g * a)
    g > .02 and [P.halo(540 + 300 * sn(P.t * .7 + i * 2), 480 + 260 * cs(P.t * .6 + i), 620, (255, 236, 180), .22 * g * a) for i in range(3)]

# Wald und Sterne: dieselben Plaetze
_B = np.random.default_rng(31); BAUM = []
for i in range(64):
    x = _B.uniform(-5.2, 5.2); x += (.95 if x >= 0 else -.95) * (abs(x) < .95); BAUM.append((x, 16. * i / 64 + _B.uniform(0, .2), "waldstamm_b" if i % 3 == 1 else "waldstamm_a", _B.random() < .5, _B.uniform(.85, 1.15), _B.uniform(-640, 560)))
def waldflug(P, w, zu=0., hor=800):
    """Kamerafahrt durch den Wald; w = Weg, zu = 0..1 aus jedem Stamm wird an derselben Stelle eine Sonne"""
    A = []
    for i, (x, z0, n, fl, s, hy) in enumerate(BAUM): z = (z0 - w) % 16 + .55; A.append((z, x, n, fl, s, hy, i))
    for z, x, n, fl, s, hy, i in sorted(A, key=lambda q: -q[0]):
        X = 540 + 640 * x / z; sc = 1.02 * s / z; q = cl(zu * 1.6 - .6 * ((i * .618) % 1)) if zu > 0 else 0.; q = ss(0, 1, q); nebel = cl((z - 1.2) / 11); a = cl((16.5 - z) / 2.5) * cl((z - .55) / .35)
        if abs(X - 540) > 760 + 260 * sc * 3 or a < .02: continue
        if q < 1: d = lerp(1, .55, nebel); tp(P, n, X, hor + 520 / z, sc, (lerp(1., 1.45, nebel) * d * 1.05, lerp(1., 1.20, nebel) * d, lerp(1.06, .62, nebel) * d), flip=fl, foot=True, a=a * (1 - q), sx=1 - .6 * q); yo = hor + 520 / z - prop(n)["spr"][0].h * .97 * sc; yo > -260 and [tp(P, "laubdach", X + kx * sc, yo + ky * sc, sc * ks, (lerp(.9, 1.5, nebel) * d, lerp(1., 1.18, nebel) * d, lerp(.95, .70, nebel) * d), flip=(i + j) % 2 == 0, rot=wr, a=a * (1 - q)) for j, (kx, ky, ks, wr) in enumerate(((0, -330, .95, 180), (-330, -60, .75, 20), (330, -90, .75, -16), (0, 60, .95, 0)))]
        if q > .02: R = min(150, 150 / z * s * 1.25) * q; X = lerp(X, 540 + 640 * x / z ** .62, q); y = lerp(hor + 140 / z ** .8, 640 + hy / z ** .45, q); P.halo(X, y, R * 2.7, (255, 180, 80), .7 * a * q); P.planet("sun", X, y, R, lon=i % 4 * 80, lat=5, a=a)
def waldboden(P, k, hor=800):
    sp = prop("waldboden")["spr"][0]; s = 1.24 * (1 + .18 * k); X, Y, z = P.xy(540, hor); S3.blit(P.img, sp, X, Y, s * z, 0, 1, None, sp.h * .222, tint=(1.0, .92, .82)); u = int(Y + sp.h * .778 * s * z - 4); l, r = max(0, int(P.xy(-120, 0)[0])), min(W, int(P.xy(1200, 0)[0]))
    if 0 < u < H and r > l: P.img[u:, l:r] = P.img[u - 3:u, l:r].mean((0, 1)).astype(np.uint8)
def _karte():      # Blick von oben: 1 = Blickstrahl trifft immer etwas (echt gerechnet)
    if "ka" not in _c:
        r = np.random.default_rng(8); K = []; mx, my = 540, 700
        for _ in range(9000):
            x, y = r.uniform(-330, 1410), r.uniform(-250, 1990); d = math.hypot(x - mx, y - my)
            if d > 135 and all(math.hypot(x - a, y - b) > 108 for a, b, _ in K): K.append((x, y, r.uniform(38, 52)))
        S = []
        for w in np.linspace(-90, 270, 97)[:-1]:
            c, s = cs(rad(w)), sn(rad(w)); best = (900, None)
            for j, (x, y, R) in enumerate(K):
                u = (x - mx) * c + (y - my) * s; h = abs((x - mx) * s - (y - my) * c)
                if u > 0 and h < R: e = u - math.sqrt(R * R - h * h); best = min(best, (e, j), key=lambda q: q[0])
            S.append((w, *best))
        _c["ka"] = (K, S)
    return _c["ka"]
def karte(P, k, was=0.):
    """Karte von oben: k = 0..1 so viele Blicke sind schon gemacht; was = 0 Baeume .. 1 Sterne"""
    K, S = _karte(); mx, my = 540, 700; n = int(k * len(S) + .999); tr = {}
    for i, (w, e, j) in enumerate(S[:n]):
        q = eout(cl((k * len(S) - i) / 5)); c, s = cs(rad(w)), sn(rad(w)); linie(P, (mx + 34 * c, my + 34 * s), (mx + e * q * c, my + e * q * s), 9, (255, 226, 110), .62)
        if j is not None and q > .9: tr[j] = max(tr.get(j, 0), 1 - .75 * cl((k * len(S) - i - 5) / 26))
    for j, (x, y, R) in enumerate(K):
        if not (-90 < x < 1170 and 60 < y < 1980): continue
        g = tr.get(j); h_ = back(1.) if g is None else 1 + .16 * g; hell = .62 if g is None else 1.12
        if was < 1: g is not None and P.halo(x, y, R * 2.4, (255, 210, 90), .75 * (1 - was)); tp(P, "baumscheibe", x, y, R * 2.1 / prop("baumscheibe")["spr"][0].w * h_ * (1 - .5 * was), (hell, hell, hell), rot=j * 37, frame=0, a=1 - was, sh=.45)
        if was > 0: P.halo(x, y, R * 2.6 * was, (255, 180, 80), (.35 if g is None else .95) * was); P.planet("sun", x, y, R * .92 * h_ * back(was), lon=j % 4 * 80, lat=5, a=was * (.75 if g is None else 1))
    P.halo(mx, my, 90, (140, 210, 255), .8)

def photon(P, x, y, r, mood="happy", a=1., look=(0, 0), col=(255, 216, 92)):
    P.halo(x, y, r * 4., (255, 215, 110) if col[1] > 150 else (255, 90, 50), .8 * a); P.halo(x, y, r * 2.1, (255, 250, 220) if col[1] > 150 else (255, 130, 90), .6 * a); X, Y, z = P.xy(x, y); sp = prop("kugel")["spr"][0]; S3.blit(P.img, sp, X, Y, r * z / (sp.w / 2.1), 0, a, tint=(col[2] / 255, col[1] / 255, col[0] / 255)); r > 12 and P.eyes(x, y, r * 1.18, mood, P.t, look, a)
def wolk(P, x, y, s, col, a): q = prop("wolke"); X, Y, z = P.xy(x, y); S3.blit(P.img, q["spr"][int(P.t * 20) % q["n"]], X, Y, s * z, 0, a, tint=(col[2] / 255, col[1] / 255, col[0] / 255))
def plakat():
    if "pl" not in _c:
        w, h, q = 560, 700, 2; im = Image.new("RGBA", (w * q, h * q)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w * q - 1, h * q - 1], 16 * q, fill=(246, 230, 196, 255)); d.rounded_rectangle([18 * q, 18 * q, (w - 18) * q, (h - 18) * q], 8 * q, outline=(150, 96, 56, 255), width=5 * q); T = lambda s, y, z, c: d.text((w * q / 2, y * q), s, font=F(z * q), anchor="mm", fill=c)
        T("VERMISST", 84, 92, (196, 34, 40, 255)); d.rounded_rectangle([70 * q, 150 * q, (w - 70) * q, 500 * q], 10 * q, fill=(34, 30, 66, 255)); T("Das Sternenlicht", 548, 50, (60, 34, 28, 255)); T("zuletzt gesehen: noch nie", 622, 38, (110, 72, 52, 255)); a = np.array(im); r = np.random.default_rng(3); n = cv2.GaussianBlur(r.normal(0, 1, a.shape[:2]).astype(np.float32), (0, 0), 14); a[..., :3] = np.clip(a[..., :3] * (1 + .5 * n[..., None]), 0, 255); _c["pl"] = Spr(a[..., [2, 1, 0, 3]].copy())
    return _c["pl"]
def cmb(P, x0, a=1., fleck=0., puls=0., R=None, mitte=(540, 700)):
    """Nachgluehen: zuerst ueberall gleich hell (echt), fleck = 0..1 blendet die verstaerkten Unterschiede ein; x0 = ab hier nach rechts, R = nur im Kreis"""
    if "cm" not in _c:
        h, w = 1100, 640; r = np.random.default_rng(17); f = np.fft.rfft2(r.normal(0, 1, (h, w))); ky, kx = np.fft.fftfreq(h)[:, None], np.fft.rfftfreq(w)[None]; k = np.hypot(kx, ky); k[0, 0] = 1; g = np.fft.irfft2(f * (np.exp(-((k - .020) / .010) ** 2) * 1.0 + .20 * np.exp(-((k - .052) / .012) ** 2) + .25 * (k < .012)) / k ** .35, (h, w)); g = (g - g.mean()) / g.std()
        C = np.array([(20, 40, 150), (50, 120, 220), (150, 210, 235), (255, 226, 150), (255, 160, 60), (214, 60, 34), (120, 14, 24)], np.float32)[:, ::-1]; u = np.clip((g + 2.3) / 4.6, 0, 1) * 5.999; i = u.astype(int); d = (u - i)[..., None]; _c["cm"] = cv2.resize((C[i] * (1 - d) + C[i + 1] * d).astype(np.uint8), (1280, 2200), interpolation=cv2.INTER_CUBIC)
    l, r = max(0, int(P.xy(x0, 0)[0])), min(W, int(P.xy(1200, 0)[0])); o, u = max(0, int(P.xy(0, -700)[1])), min(H, int(P.xy(0, 2600)[1]))
    if r <= l or u <= o or a < .01: return
    dx, dy = int(60 + 40 * sn(P.t * .25)), int(80 + 14 * P.t % 100); g = np.array((190, 120, 255), np.float32) * (1 + .05 * sn(P.t * 3) + puls); z = P.img[o:u, l:r]; f = np.broadcast_to(g.clip(0, 255).astype(np.uint8), z.shape) if fleck < .01 else cv2.addWeighted(_c["cm"][o + dy:u + dy, l + dx:r + dx], fleck, np.full_like(z, g.clip(0, 255).astype(np.uint8)), 1 - fleck, 0)
    if R is None: cv2.addWeighted(f, a, z, 1 - a, 0, z); return
    X, Y, _ = P.xy(*mitte); m = np.zeros((H // 4, W // 4), np.float32); cv2.circle(m, (int(X / 4 * 8), int(Y / 4 * 8)), int(R / 4 * 8), 1., -1, cv2.LINE_AA, 3); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 4), (W, H))[o:u, l:r, None] * a; z[:] = (z * (1 - m) + f * m).astype(np.uint8)
def welle(P, xa, xe, y, L, A, col, th=13, a=1., ph=0.):
    n = max(8, int((xe - xa) / 7)); q = [(xa + (xe - xa) * i / n, y + A * sn(2 * pi * ((xa + (xe - xa) * i / n) / L) - ph) * min(1, i / 6, (n - i) / 3 + .3)) for i in range(n + 1)]; pt = np.int32([[c * 8 for c in P.xy(*p)[:2]] for p in q]); z = P.xy(0, 0)[2]
    x0, y0 = np.maximum(pt.min(0) // 8 - 40, 0); x1, y1 = np.minimum(pt.max(0) // 8 + 40, (W, H))
    if x1 <= x0 or y1 <= y0 or a < .01: return
    G = np.zeros((y1 - y0, x1 - x0, 3), np.uint8); p2 = pt - np.array([x0, y0]) * 8; cv2.polylines(G, [p2], False, tuple(int(c * a) for c in col[::-1]), int(th * z), cv2.LINE_AA, 3); g2 = cv2.GaussianBlur(G, (0, 0), th * .9); cv2.polylines(G, [p2], False, tuple(int((c * .45 + 140) * a) for c in col[::-1]), max(1, int(th * z * .35)), cv2.LINE_AA, 3); r = P.img[y0:y1, x0:x1]; r[:] = cv2.add(cv2.add(r, g2), G)
def farbe(u):      # Farbe des Lichts beim Dehnen
    K = ((130, 180, 255), (120, 235, 170), (255, 226, 90), (255, 150, 50), (255, 50, 40), (150, 10, 20)); u = cl(u) * (len(K) - 1.001); i = int(u); return tuple(lerp(p, q, u - i) for p, q in zip(K[i], K[i + 1]))
def spektrum(P, x, y, w, h, k):
    if "sp" not in _c:
        n = 800; L = np.linspace(0, 1, n); I = np.zeros((90, n, 4), np.uint8)
        for i, u in enumerate(L): c = farbe(u / .62 * .8) if u < .62 else tuple(v * (1 - ss(.62, .72, u)) + 34 * ss(.62, .72, u) for v in farbe(.8 + .2 * ss(.62, .70, u))); I[:, i, :3] = c[::-1]; I[:, i, 3] = 255
        m = Image.new("L", (n, 90)); ImageDraw.Draw(m).rounded_rectangle([0, 0, n - 1, 89], 44, fill=255); I[..., 3] = np.array(m); _c["sp"] = Spr(I)
    X, Y, z = P.xy(x, y); S3.blit(P.img, _c["sp"], X, Y, w / 800 * z * k)

def direct(V):
    Z = worte(V); T = V.dur; _z["brille"] = [(Z["hell"]("Brille") - .05, Z["dichter"].a), (Z["glut"]("richtige") - .02, Z["ende"].a - .05)]

    def hook(P, t, oxi):     # 0.00 - 8.08   Himmel voller Sterne -> Fragezeichen -> alles gleissend hell
        _z["t"] = t; h = Z["hook"]; q = h("hell") - .30; k = ss(q, q + .95, t); nachthimmel(P); R_ = lambda i: 1. if i < 130 else cl((t - .08 - (i - 130) * .013) / .3)
        k < .95 and sterne(P, 1 - .5 * k, ss(h("Warum") - .15, h("Himmel") + .55, t) * (1 - ss(h[1] - .25, h[1] + .35, t)), 0, R_)
        for a_, xa, ya, xe, ye in ((-.05, 1000, 60, 300, 660), (.42, 60, 130, 700, 760), (.85, 1040, 380, 420, 860), (1.35, 130, 120, 620, 560)):      # Sternschnuppen
            u = (t - a_) / .55; 0 < u < 1.3 and P.trail([(lerp(xa, xe, q_), lerp(ya, ye, q_)) for q_ in np.linspace(max(0, u - .38), min(1, u), 10)], (255, 236, 200), 17, 1 - ss(.9, 1.3, u))
        if k > 0: sonnenwand(P, lerp(.0, 1, k))
        hl = lerp(1., 3.1, k); alp(P, (hl * lerp(1, .80, k), hl, hl * lerp(1, 1.35, k)))
        if t < h("Warum") - .05: P.word("MILLIARDEN STERNE", 540, 320, 96, -9, h("Warum") - .35, "gold", 0, "pop")
        P.word("SCHWARZ?", 640, 890, 136, h("schwarz") - .12, h[1] - .1, "cream", .03, "pop")
        # du: steht neben Oxi, wird im Licht zu Staub
        w = h("nicht") - .12; d0 = h[1] - .05
        if t > d0:
            if t < w + .05: P.figur("junge_wave" if t < q + .1 else "junge_shock", 600, 1165, .95, d0, None, a=1 - .5 * ss(h("gäbe"), h("dich"), t)); P.tag("DU", 600, 590, 66, "blau", d0 + .25, w - .05)
            if t > q + .3 and t < w: [P.halo(600 + 70 * sn(i * 2.4 + t * 3), 1120 - 420 * ((t * .9 + i / 9) % 1), 44, (255, 250, 235), .5 * sn(pi * ((t * .9 + i / 9) % 1))) for i in range(9)]
            e = t - w
            if e > 0:
                for i in range(16): a_ = i * 2.4; g = eout(e / 1.1, 2); wolk(P, 600 + 200 * g * cs(a_) * (.4 + .6 * sn(i * 1.3) ** 2), 940 - 190 * g + 170 * g * sn(a_), .16 + .22 * g, (120, 96, 90), .8 * (1 - cl(e / 1.0)))
                P.burst(600, 920, w, 40, "spark", 430)
        k > .3 and ruhig(P, .60); nachhall(P); oxi()

    def wald(P, t, oxi):     # 8.08 - 16.29
        _z["t"] = t; h = Z["wald"]; c1, c2 = h[1] - .12, h[2] - .14
        A = P.teil(h.a, c1, None, "oben")
        if A:
            himmel(A, (12, 44, 58), (120, 176, 140), 1., 0, 900); [A.halo(200 + 330 * i, 380 + 90 * sn(i * 2 + t * .5), 420, (150, 210, 160), .30) for i in range(3)]; w = (t - h.a) * 1.9 + 1.2 * ss(h("riesigen"), h("Wald") + .5, t); waldboden(A, (t - h.a) / 2.5); waldflug(A, w)
            for i in range(9): u = (t * .22 + i / 9) % 1; A.halo(120 + 110 * i + 40 * sn(t + i), 1000 - 700 * u, 16, (255, 236, 150), .8 * sn(pi * u))
            A.word("RIESIGER WALD", 540, 330, 124, h("riesigen") - .1, None, "cream", .03, "pop")
        B = P.teil(c1, c2, "unten", "links")
        if B:      # von oben: jeder Blick endet an einem Stamm
            himmel(B, (20, 62, 44), (30, 84, 52)); k = ss(h("schaust") - .5, h("Baum") + .1, t) ; karte(B, k); B.p("sign_oxi", 540, 700, .01) if False else None; pt = B.xy(540, 700); cv2.circle(B.img, (int(pt[0]), int(pt[1])), int(30 * pt[2]), (255, 170, 60), -1, cv2.LINE_AA); cv2.circle(B.img, (int(pt[0]), int(pt[1])), int(30 * pt[2]), (255, 255, 255), 6, cv2.LINE_AA)
            B.tag("Du, von oben gesehen", 540, 610, 44, "blau", c1 + .25, h("irgendwann")); B.tag("Jeder Blick: ein Baum!", 540, 300, 66, "orange", h("triffst") - .1)
        C = P.teil(c2, None, "rechts")
        if C:      # Oxi laeuft in den Stamm
            himmel(C, (12, 44, 58), (120, 176, 140), 1., 0, 900); waldboden(C, .3); waldflug(C, 5.2); s_ = h("Autsch") - .02; e = t - s_; wk = 3.2 * math.exp(-e * 3.2) * sn(e * 26) if e > 0 else 0; tp(C, "waldstamm_a", 300, 1190, 1.02, (1.05, 1.03, 1.02), rot=wk, foot=True, sh=.4)
            C.burst(430, 640, s_, 14, "star", 330, 1.2, 4); C.burst(430, 640, s_, 40, "spark", 420)
            for i in range(16):      # Blaetter fallen
                u = (e - .05 * i) / 2.1; 0 < u < 1 and tp(C, "kugel", 60 + 63 * i + 50 * sn(t * 2.6 + i), 120 + 960 * u, .05 + .014 * (i % 3), ((.18, .52, .95), (.16, .36, .80), (.24, .70, .92))[i % 3], rot=t * 160 + i * 50, sx=.45 + .4 * abs(sn(t * 3 + i)), sh=.2)
            C.word("BUMM!", 700, 330, 170, s_, None, "gold", .03, "pop")
        ruhig(P); nachhall(P); oxi()

    def hell(P, t, oxi):     # 16.29 - 29.23
        _z["t"] = t; h = Z["hell"]; c0, c1, c2, c3 = h("mit") - .30, h[1] - .12, h[3] - .12, h("Sogar") - .10
        A = P.teil(h.a, c0, None, "zoom")
        if A:      # aus jedem Stamm wird ein Stern, endlos
            m = ss(h("Weltall") - .55, h("Weltall") + .45, t); himmel(A, tuple(lerp(p, q, m) for p, q in zip((12, 44, 58), (4, 5, 18))), tuple(lerp(p, q, m) for p, q in zip((120, 176, 140), (16, 14, 44))), 1., 0, 900)
            if m < 1: waldboden(A, .3 + .3 * m); himmel(A, (4, 5, 18), (16, 14, 44), m, 0, 900)
            waldflug(A, 6 + (t - h.a) * 2.6, m); A.word("UNENDLICH", 540, 300, 140, h("unendlich") - .1, None, "cream", .03, "pop"); A.word("UND EWIG", 540, 430, 110, h("ewig") - .1, None, "gold", .03, "pop")
        B = P.teil(c0, c1, "zoom", "links")
        if B:      # dieselbe Karte, jetzt Sterne
            himmel(B, (5, 6, 20), (14, 12, 40)); karte(B, .30 + .70 * ss(h("Sternen") - .2, h("genauso") + .45, t), ss(c0 - .1, h("Sternen") + .15, t)); pt = B.xy(540, 700); cv2.circle(B.img, (int(pt[0]), int(pt[1])), int(30 * pt[2]), (255, 170, 60), -1, cv2.LINE_AA); cv2.circle(B.img, (int(pt[0]), int(pt[1])), int(30 * pt[2]), (255, 255, 255), 6, cv2.LINE_AA)
            B.tag("Jeder Blick: ein Stern!", 540, 300, 66, "orange", h("Sternen") + .05)
        C = P.teil(c1, c2, "rechts", "oben")
        if C:      # der Himmel fuellt sich lueckenlos
            k = ss(h[1] - .1, h("hell") + .45, t) ** 1.15; nachthimmel(C); k < .6 and sterne(C, 1 - k); sonnenwand(C, k); hl = lerp(1., 3.1, k); alp(C, (hl * lerp(1, .80, k), hl, hl * lerp(1, 1.35, k)))
            C.word("ÜBERALL HELL", 540, 300, 128, h("überall") - .1, None, "blau", .03, "pop")
        D = P.teil(c2, c3, "unten", "links")
        if D:      # die Brille nuetzt nichts
            sonnenwand(D, 1); g = ss(c2, c3, t); D.halo(540, 700, 700, (120, 40, 10), .0); tp(D, "mwbrille", 540, 690 + 10 * sn(t * 40) * g, .92, (.75, .9, 1.25), sh=.5); [wolk(D, 540 + (i % 2 * 2 - 1) * 210 + 40 * sn(i + t * 3), 600 - 330 * ((t * .8 + i / 8) % 1), .18 + .22 * ((t * .8 + i / 8) % 1), (70, 60, 66), .75 * sn(pi * ((t * .8 + i / 8) % 1))) for i in range(8)]
            D.stempel("NÜTZT NICHTS", 540, 960, h("nichts") - .12)
        E = P.teil(c3, None, "rechts")
        if E:      # die Erde verdampft
            sonnenwand(E, 1); v = h("verdampfen") - .05; hz = ss(c3 + .15, v, t); d = ss(v, h.z - .15, t); R = lerp(250, 96, d); x, y = 540 + 7 * hz * sn(t * 47), 700
            for q_ in range(2): E.halo(x, y, R * 1.9, (120, 30, 0), .0)
            X, Y, z = E.xy(x, y); cv2.circle(E.img, (int(X), int(Y)), int(R * 1.10 * z), (30, 60, 150), -1, cv2.LINE_AA) if d < .9 else None
            E.planet("earth", x, y, R, lon=20 + t * 14, a=1.); hz > .1 and E.planet("erde_verbrannt", x, y, R, lon=20 + t * 14, a=.62 * hz); E.halo(x, y, R * 1.5, (255, 90, 20), .55 * hz); E.eyes(x, y, R * .92, "wow", t, (0, 0), 1 - ss(.75, 1, d))
            for i in range(30):      # Dampf stroemt in alle Richtungen weg
                u = (t * (.7 + .5 * d) + i * .618) % 1; a_ = i * 2.399; st_ = ss(h("Erde") - .2, v, t); rr = R * .8 + (130 + 420 * d) * u; wolk(E, x + rr * cs(a_), y + rr * sn(a_) * .95, (.12 + .30 * u) * (1 + .6 * d), ((255, 250, 245), (255, 214, 180), (200, 150, 140))[i % 3], .85 * st_ * sn(pi * u))
            E.tag("rund 5500 °C", 540, 310, 74, "rot", h("Erde") - .15)
        P.t > c1 and ruhig(P, .58); nachhall(P); oxi()

    def dichter(P, t, oxi):     # 29.23 - 39.83
        _z["t"] = t; h = Z["dichter"]; c0, c1 = h("Wo") - .14, h[1] - .14
        A = P.teil(h.a, c0, None, "links")
        if A:
            himmel(A, (3, 4, 14), (20, 16, 54)); sterne(A, tief=True); q = spring(t - h("sie") + .15, 1.9, 5) if t > h("sie") - .15 else 0; q > 0 and (A.halo(540, 680, 520 * q, (70, 130, 255), .5), A.planet("earth", 540, 680, max(2, 240 * q), lon=20 + t * 14), A.eyes(540, 680, 220 * q, "happy", t)); A.burst(540, 680, h("sie") - .1, 34, "star", 520, 1., 4); A.word("NOCH DA!", 540, 320, 150, h("noch") - .1, None, "gruen", .03, "pop")
        B = P.teil(c0, c1, "rechts", "oben")
        if B:      # Steckbrief
            himmel(B, (22, 14, 48), (70, 34, 84)); B.halo(540, 640, 720, (255, 190, 120), .35); w = 4.5 * sn((t - c0) * 4.2) * math.exp(-max(0, t - c0) * .9) - 2; sp = plakat(); X, Y, z = B.xy(540, 285); S_ = sp.shadow(); S3.blit(B.img, S_, X + 22, Y + 34, z * .5 * 1.13 * 4, w, .5, S_.w / 2, 15 + 10); S3.blit(B.img, sp, X, Y, z * .5 * 1.13, w, 1., sp.w / 2, 40); r = rad(w); dx, dy = -sn(r) * 345, cs(r) * 345
            photon(B, 540 + dx, 285 + dy, 92, "sad" if t < h("Licht") else "wow"); B.halo(540, 290, 30, (255, 90, 70), .9); tp(B, "kugel", 540, 290, .13, (.25, .28, 1.), sh=.4); B.p("lupe", 735 + 70 * sn(t * 2.2), 560 + 60 * cs(t * 1.7), .62, h("bleibt"), None, sh=.35)
        C = P.teil(c1, None, "unten")
        if C:      # Dichterstube, Gewitternacht
            bl = [h("Gruseldichter") - .08]; f = .72 * max([ss(b, b + .13, t) * math.exp(-max(0, t - b - .13) * 7) for b in bl]); himmel(C, tuple(lerp(p, q, f) for p, q in zip((8, 10, 34), (190, 200, 255))), tuple(lerp(p, q, f) for p, q in zip((36, 34, 84), (150, 160, 240)))); C.halo(400, 410, 200, (230, 236, 255), .5); C.planet("moon", 400, 410, 56, lon=10)
            if f > .05: p_ = [(660, 60), (700, 170), (670, 250), (740, 360), (700, 450), (760, 590)]; [linie(C, a, b, 12, (240, 244, 255), min(1, f * 1.5)) for a, b in zip(p_, p_[1:])]
            fl = .5 + .06 * sn(t * 11) + .04 * sn(t * 17); g = .42 + .5 * f; tp(C, "zimmerfenster", 540, 900, 1.12, (g * 1.35, g * .82, g * .86), frame=0); C.halo(890, 740, 620, (255, 160, 70), fl * .9)
            fg = "dichter_think" if t < h("ausgerechnet") else "dichter_point" if t < h("Gruseldichter") - .05 else "dichter_shock" if t < h("Edgar") - .15 else "dichter_point"; tp(C, fg, 560, 1190, 1.36, (.94 + f * .3, .95 + f * .2, 1.0), foot=True)
            tp(C, "dichterpult", 540, 985, .92, (.86, .92, 1.0), sh=.35); C.halo(860, 800, 260, (255, 190, 90), .55 + .1 * sn(t * 13)); kr = h("Gruseldichter") - .05; fr = 26 + int(((t - kr) * 24) % 8) if kr < t < kr + 1.1 else int(((t * 12) % 22)); tp(C, "rabe", 292, 872, .56, (1.05, 1.0, 1.0), frame=fr, foot=True, sh=.3)
            C.count("1848", 540, 285, 190, h("1848") - .1, h("ausgerechnet") - .1, "gold"); C.word("KRAAH!", 235, 545, 92, kr, h("Edgar") - .15, "cream", .02, "pop"); C.tag("Edgar Allan Poe, Dichter", 540, 270, 62, "lila", h("Edgar") - .1); e = ss(h("Edgar") - .1, h("Edgar") + .3, t)
            if e > 0: C.p("gedankenwolke", 812, 470, .34, h("Edgar") + .05, None, frame=0, sh=.3); e > .9 and (photon(C, 746 + 90 * cl((t - h("Allan")) / 1.3), 468, 26, "happy"), [C.halo(746 + 26 * i, 502, 9, (255, 226, 130), .8 * ((t * 3 - i) % 6 < 3)) for i in range(6)])
            ruhig(P, .60)
        nachhall(P); oxi()

    def alter(P, t, oxi):     # 39.83 - 48.26
        _z["t"] = t; h = Z["alter"]; c1 = h[1] - .14
        A = P.teil(h.a, c1, None, "links")
        if A:      # Geburtstag des Weltalls
            A.strahlen(540, 640, 760, (120, 190, 255), 16, .30, 8); z0 = h("13") - .12; v = 13.8 * eout((t - z0) / 1.15, 2); g = back((t - h("Weltall") + .15) / .6, 1.4) if t > h("Weltall") - .15 else 0
            if g > 0: A.halo(540, 610, 420 * g, (110, 90, 255), .6); A.galaxie("galaxie", 540, 590, 330 * g, 52, 14, 26); A.halo(540, 590, 150, (255, 226, 170), .5 * g); A.eyes(540, 590, 180 * g, "happy", t)
            A.p("torte", 540, 1000, .52, h("Lösung") - .1, None, sh=.4, inn="drop"); t < h("Weltall") and A.p("gluehbirne", 540, 560, 1.0, h("Lösung") - .1, h("Weltall") - .3, sh=.3)
            t > z0 and A.count(f"{v:.1f}".replace(".", ","), 540, 290, 210, z0, None, "gold"); A.word("MILLIARDEN JAHRE", 540, 410, 92, h("Milliarden") - .08, None, "cream", .02, "pop"); A.burst(540, 700, h("alt") - .1, 70, "confetti", 720, 1.5, 5)
        B = P.teil(c1, None, "rechts")
        if B:      # Lichtgrenze: nur was innerhalb liegt, ist schon da
            himmel(B, (4, 6, 22), (12, 24, 60)); mx, my = 540, 690; R = lerp(190, 262, eout((t - c1) / 1.2)) + 5 * (t - c1); r = np.random.default_rng(5); B.halo(mx, my, R * 1.55, (90, 150, 255), .55)
            for i in range(33):
                w_ = i * 2.399; q = R * .30 + 660 * ((i + .5) / 33) ** .62 if i > 5 else 110 + 24 * i; x, y = mx + q * cs(w_), my + q * sn(w_) * .92; inn = q < R - 14
                if abs(q - R) < 26 or not (-20 < x < 1100 and 200 < y < 1160): continue
                if inn: linie(B, (x, y), (mx + 50 * cs(w_), my + 46 * sn(w_)), 4, (255, 226, 130), .5); B.halo(x, y, 60, (255, 210, 120), .8); B.planet("sun", x, y, 22, lon=i % 4 * 80)
                else:
                    B.planet("sun", x, y, 20 + i % 3 * 5, lon=i % 4 * 80, a=.85); u = .10 + .13 * (t - c1); u = min(u, (q - R - 26) / q); px, py = lerp(x, mx, u), lerp(y, my, u); linie(B, (x, y), (px, py), 3, (255, 226, 130), .55)
                    if i in (12, 17, 18, 21, 24) and q > R + 90: u = min(.07 + .05 * (t - c1), (q - R - 60) / q); px, py = lerp(x, mx, u), lerp(y, my, u); photon(B, px, py + 5 * abs(sn(t * 9 + i)), 36, "happy", 1., (0, 0), (250, 250, 255)); tp(B, "koffer", px + 36, py + 26 + 5 * abs(sn(t * 9 + i)), .115, sh=.2)
                    else: B.halo(px, py, 26, (255, 236, 160), .95)
            X, Y, z = B.xy(mx, my); cv2.ellipse(B.img, (int(X * 8), int(Y * 8)), (int(R * z * 8), int(R * .92 * z * 8)), 0, 0, 360, (255, 196, 120), 6, cv2.LINE_AA, 3); B.planet("earth", mx, my, 46, lon=20 + t * 14, glow=(80, 150, 255)); B.tag("So weit sehen wir", mx, my + R * .92 + 34, 42, "blau", c1 + .35); B.tag("Licht noch unterwegs", 540, 290, 64, "orange", h("noch") - .25)
        nachhall(P); oxi()

    def dehn(P, t, oxi):     # 48.26 - 54.76
        _z["t"] = t; h = Z["dehn"]; c1 = h[1] - .14
        A = P.teil(h.a, c1, None, "oben")
        if A:      # das Netz dehnt sich, die Galaxien bleiben gleich gross
            k = lerp(.62, 1.18, ss(h("Universum") - .3, h[1] + .1, t)); mx, my = 540, 610; himmel(A, (8, 8, 34), (34, 18, 74))
            for i in range(-5, 6):
                for a_, b_ in (((i * 150, -760), (i * 150, 760)), ((-760, i * 150), (760, i * 150))):
                    p_ = [(mx + k * lerp(a_[0], b_[0], j / 14), my + k * lerp(a_[1], b_[1], j / 14) + 12 * sn(j + t * 2)) for j in range(15)]; [linie(A, u, v, 3, (110, 120, 220), .5) for u, v in zip(p_, p_[1:]) if -80 < u[0] < 1160 and 80 < u[1] < 1500]
            for i, (gx, gy) in enumerate(((0, 0), (-300, -150), (300, -150), (-300, 300), (290, 130), (0, -215), (-150, 150), (130, -110), (450, -205), (-450, 0), (450, 0), (-450, -200))): A.galaxie(("galaxie", "galaxie_gold", "galaxie_blau", "galaxie_andromeda")[i % 4], mx + k * gx, my + k * gy, 98, 55, 20 + 40 * i, 20)
            for q in range(4): w_ = pi / 4 + q * pi / 2; u = ss(h("dehnt") - .1, h("dehnt") + .5, t); u > 0 and A.pfeil(mx + 150 * cs(w_), my + 150 * sn(w_), mx + (150 + 190 * u) * cs(w_), my + (150 + 190 * u) * sn(w_), 15, (120, 210, 255), .95)
            A.word("DEHNT SICH AUS", 540, 290, 116, h("Universum") - .1, None, "cream", .02, "pop"); A.folge_schild(610, 925, h.a + .32, 2.2)
        B = P.teil(c1, None, "unten")
        if B:      # Welle wird lang, rot, unsichtbar
            k = ss(h("fernes") - .1, h("nicht") + .1, t); weg = ss(h("nicht") - .15, h("sehen") + .2, t); himmel(B, (6, 6, 26), (30, 14, 56)); xa, xe = lerp(290, 150, k), lerp(790, 930, k); y = 600; col = farbe(.10 + .84 * k); L = lerp(46, 300, k ** 1.3); hd = lerp(xa + 90, xe - 95, .35 + .65 * k)
            for i in range(-1, 9): gx = 540 + (i - 3.5) * lerp(118, 178, k); linie(B, (gx, 400), (gx, 800), 3, (110, 120, 220), .4)
            B.galaxie("galaxie_gold", xa - 20, y, 105, 58, 24, 14); B.planet("earth", xe + 20, y, 62, lon=20 + t * 14, glow=(80, 150, 255)); B.eyes(xe + 20, y, 58, "happy" if weg < .5 else "sad", t); a_ = 1 - .86 * weg; welle(B, xa + 70, hd - 26, y, L, lerp(48, 74, k), col, 13, a_, t * 9); photon(B, hd, y, 44, "happy" if k < .5 else "wow", a_, (.5, 0), col); weg > .3 and B.p("fragezeichen", hd, y - 8, .30, h("sehen") - .15, sh=.3)
            B.word("GESTRECKT", 540, 300, lerp(110, 150, ss(h("gestreckt"), h("gestreckt") + .6, t)), h("gestreckt") - .1, h("nicht") - .1, "cream", .03, "pop"); B.word("UNSICHTBAR", 540, 300, 140, h("nicht"), None, "rot", .02, "pop")
            spektrum(B, 465, 930, 700, 84, back((t - c1) / .5, 1.3)); mx = 115 + 700 * (.05 + .56 * k ** .6 + .29 * weg); B.tag("sichtbar", 290, 1020, 42, "weiss", c1 + .3); B.tag("unsichtbar", 690, 1020, 42, "dunkel", c1 + .4); X, Y, z = B.xy(mx, 930); cv2.circle(B.img, (int(X), int(Y)), int(50 * z), (255, 255, 255), 9, cv2.LINE_AA); B.halo(mx, 930, 90, (255, 255, 255), .5)
        nachhall(P); oxi()

    def glut(P, t, oxi):     # 54.76 - 66.56
        _z["t"] = t; h = Z["glut"]; br = h("richtige") + .10; c2 = h[2] - .10; c3 = h("Älter") - .12
        A = P.teil(h.a, c3, None, "links")
        if A:
            nachthimmel(A); sterne(A, .9); u = eout((t - h("leuchtet") + .1) / .8, 3) if t > h("leuchtet") - .1 else 0; zu = ss(h("Auge") - .1, h("nicht") + .5, t); x0 = lerp(1240, 540, u) if t < h[1] - .3 else lerp(540, 1240, ss(h[1] - .3, h[1] + .1, t)); t < h[1] + .15 and u > 0 and cmb(A, x0, 1., .38)
            rr = 1750 * ein(cl((t - br) / 1.0), 2); dk = .40 * ss(c2, c2 + .5, t); fk = ss(h("Nachglühen") + .2, h("Urknalls") + .5, t); ox = (320, 640)
            if t > br: cmb(A, -120, 1., .38 + fk * .47, 0., None if rr > 1650 else rr, ox); himmel(A, (34, 14, 64), (60, 20, 40), dk)
            if 0 < u and t < h[1] + .1: linie(A, (x0, -200), (x0, 2300), 10, (255, 250, 235)); A.halo(x0, 500, 260, (255, 190, 230), .45)
            g = cl(max(u * .5 * (t < h[1]), rr / 1700)); alp(A, (lerp(1, .85, g), lerp(1, 1.12, g), lerp(1, 1.75, g)))
            A.tag("Dein Auge", 270, 330, 58, "blau", h("leuchtet") + .25, h[1] - .35); A.tag("Mikrowellen", 805, 330, 58, "orange", h("Mikrowellen") - .1, h[1] - .35); A.p("parabolantenne", 805, 620, .80, h("Mikrowellen") - .05, h[1] - .35, sh=.4)
            if h("dein") - .1 < t < h[1] - .1: e_ = back((t - h("dein") + .1) / .4, 1.8) * (1 - ss(h[1] - .35, h[1] - .1, t)); X, Y, z = A.xy(270, 540); [cv2.ellipse(A.img, (int(X), int(Y)), (int(a_ * e_ * z), int(b_ * e_ * z)), 0, 0, 360, c_, -1, cv2.LINE_AA) for a_, b_, c_ in ((132, 84, (250, 246, 244)), (62, 62, (190, 120, 40)), (30, 30, (30, 18, 20)))]; cv2.circle(A.img, (int(X - 18 * e_), int(Y - 20 * e_)), max(1, int(12 * e_)), (255, 255, 255), -1, cv2.LINE_AA); A.p("kreuz", 270, 540, .62, h("nicht") - .1, h[1] - .35, sh=.3)
            t > c2 and (A.word("NACHGLÜHEN", 540, 330, 138, h("Nachglühen") - .1, None, "cream", .02, "pop"), A.word("DES URKNALLS", 540, 460, 118, h("Urknalls") - .15, None, "gold", .02, "pop"), A.tag("Unterschiede stark verstärkt, Falschfarben", 540, 590, 34, "dunkel", h("Urknalls") + .25))
        B = P.teil(c3, None, "rechts")
        if B:      # das aelteste Licht neben Baby-Sternen
            cmb(B, -120, 1., .85); himmel(B, (30, 14, 60), (60, 20, 40), .42); B.halo(370, 720, 560, (255, 130, 190), .75); B.p("lichtopa", 370, 740, .70, None, None, sh=.4); B.tag("Licht vom Urknall", 370, 1030, 50, "lila", c3 + .3); B.word("ÄLTER ALS JEDER STERN", 540, 320, 104, h("Älter") - .1, None, "cream", .012, "pop")
            for i, (x, y, r_) in enumerate(((800, 560, 82), (920, 800, 66), (700, 900, 58))): q = back((t - h("jeder") + .15 - i * .16) / .45, 1.8) if t > h("jeder") - .15 + i * .16 else 0; q > .05 and (B.halo(x, y, r_ * 2.8 * q, (255, 190, 80), .7), B.planet("sun", x, y + 6 * sn(t * 3 + i), r_ * q, lon=i * 80), B.eyes(x, y - r_ * .08 + 6 * sn(t * 3 + i), r_ * 1.1 * q, "wow", t + i, (-.8, .2)), B.p("nuggi", x, y + r_ * .42 + 6 * sn(t * 3 + i), .0042 * r_ * q * .75, None, sh=.25, rot=5 * sn(t * 9 + i)))
        P.t > br + .5 and ruhig(P, .60); nachhall(P); oxi()

    def ende(P, t, oxi):     # 66.56 - 72.20   aus dem Fragezeichen wird ein Ausrufezeichen
        _z["t"] = t; h = Z["ende"]; nachthimmel(P); an_ = h("Anfang") - .15; g = ss(an_ - .2, an_ + .45, t) * (1 - ss(T - .95, T - .1, t)); g > .01 and cmb(P, -120, .78 * g, .14); fr = 1 - ss(T - .8, T - .1, t)
        sterne(P, 1., fr, ss(h("verrät") - .1, h("also") + .5, t)); g > .1 and P.halo(540, 500, 620, (255, 226, 160), .35 * g); alp(P, (lerp(1, .9, g), lerp(1, 1.1, g), lerp(1, 1.6, g)))
        for a_, xa, ya, xe, ye in ((h("dunkle"), 1000, 60, 300, 660), (h("verrät") - .1, 60, 130, 640, 760), (h("Weltall") - .1, 1040, 300, 420, 860), (h("hatte") - .2, 100, 90, 620, 560)):
            u = (t - a_) / .55; 0 < u < 1.3 and P.trail([(lerp(xa, xe, q_), lerp(ya, ye, q_)) for q_ in np.linspace(max(0, u - .38), min(1, u), 10)], (255, 236, 200), 17, 1 - ss(.9, 1.3, u))
        P.strahlen(540, 480, 620, (150, 180, 255), 14, .45 * ss(h("also"), h("also") + .3, t) * (1 - g), 16); P.burst(540, 690, h("also") + .1, 34, "spark", 460); P.word("EIN ANFANG!", 650, 890, 106, an_, T - .75, "cream", .025, "pop"); nachhall(P); oxi()

    return dict(
        mood="mysterious_2", counter=None, theme=dict(hook="space", wald="teal", hell="deep", dichter="space", alter="deep", dehn="deep", glut="space", ende="space"), trans=dict(wald="left", hell="left", dichter="right", alter="right", dehn="left", glut="right", ende="left"),
        scenes=dict(hook=hook, wald=wald, hell=hell, dichter=dichter, alter=alter, dehn=dehn, glut=glut, ende=ende),
        cam=[(0, (0, 0, 1.0)), (.01, (0, -34, 1.08), 2.3, "out"), (2.4, (0, 0, 1.05), 2.6), (Z["wald"].a - .02, (0, 0, 1.0), .02), (Z["hell"][1], (0, -10, 1.06), 3), (Z["hell"][3] - .1, (0, 0, 1.0), .3), (Z["dichter"][1] + .3, (0, 0, 1.06), 5), (Z["alter"].a - .02, (0, 0, 1.0), .02), (Z["ende"].a, (0, -34, 1.09), 3.2), (T - 1.1, (0, 0, 1.0), 1.0)], shake=[(Z["wald"]("Autsch"), .5)], blur=[], warp=[], flash=[(Z["hook"]("hell") - .1, .5)],
        oxi=oxi_plan(V, [(Z["hook"].a, "links", "up", "joy", dict(zu=(540, 300))),
                         (Z["hook"]("Warum") - .1, None, "think", "think", dict(zu=(540, 450))),
                         (Z["hook"]("hell") - .15, None, "shock", "wow", dict(zu=(560, 700))),
                         (Z["wald"].a, "rechts", "side", "happy", dict(zu=(540, 500))),
                         (Z["wald"][1], "klein_rechts", "pointL", "think", dict(zu=(540, 700))),
                         (Z["wald"].ende(2) + .1, "links", "sad", "meh"),
                         (Z["hell"]("Weltall"), None, "up", "wow", dict(zu=(700, 400))),
                         (Z["hell"]("mit") - .2, "klein_links", "point", "wow", dict(zu=(540, 700))),
                         (Z["hell"][1], "links", "shock", "wow", dict(zu=(540, 300))),
                         (Z["hell"][3] - .1, "links", "shrug", "meh", dict(zu=(540, 690))),
                         (Z["hell"]("Sogar"), None, "shock", "sad", dict(zu=(540, 660))),
                         (Z["dichter"].a, "rechts", "thumbs", "joy", dict(zu=(540, 660))),
                         (Z["dichter"]("Wo") - .1, None, "shrug", "think", dict(zu=(540, 600))),
                         (Z["dichter"][1], "klein_rechts", "sideL", "happy", dict(zu=(540, 700))),
                         (Z["dichter"]("Gruseldichter") - .05, None, "shock", "wow", dict(zu=(270, 600))),
                         (Z["alter"].a, "links", "up", "joy", dict(zu=(540, 560), huepf=True)),
                         (Z["alter"][1], "klein_links", "point", "think", dict(zu=(540, 640))),
                         (Z["dehn"].a, "rechts", "sideL", "happy", dict(zu=(600, 930))),
                         (Z["dehn"][1], "klein_rechts", "think", "think", dict(zu=(540, 620))),
                         (Z["dehn"]("nicht"), None, "shrug", "sad", dict(zu=(700, 620))),
                         (Z["glut"].a, "links", "point", "wow", dict(zu=(700, 400))),
                         (Z["glut"][2] - .05, "links", "up", "joy", dict(zu=(540, 400))),
                         (Z["glut"]("Älter"), "klein_rechts", "sideL", "love", dict(zu=(400, 700))),
                         (Z["ende"].a, "links", "point", "happy", dict(zu=(540, 450))),
                         (Z["ende"]("Anfang") - .1, None, "up", "joy", dict(zu=(540, 450), huepf=True))],
                     start="da", hops=[], spins=[], props=[("mwbrille_hoch", -1, Z["hell"]("Brille") + .1), ("mwbrille", Z["hell"]("Brille") - .15, Z["dichter"].a + .1), ("mwbrille_hoch", Z["dichter"].a - .1, Z["glut"]("richtige") + .1), ("mwbrille", Z["glut"]("richtige") - .1, Z["ende"].a), ("mwbrille_hoch", Z["ende"].a - .25, T + 1)]),
        sfx=ton("schwarz-3d", dazu=[(.02, "whoosh", .22), (Z["hook"]("hell") - .75, "riser", .16, .9), (Z["hell"]("überall") - .5, "riser", .14, .9), (Z["dichter"]("Gruseldichter") - .02, "explosion", .20), (Z["glut"]("richtige") + .15, "sparkle", .34), (Z["ende"]("Anfang") - .9, "riser", .15, .9)]))
