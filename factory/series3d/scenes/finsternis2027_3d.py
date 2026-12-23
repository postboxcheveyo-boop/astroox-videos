"""Sonnenfinsternis 2.8.2027 (Umbau in 3D, 22.12.2026), Geschichte ohne Zaehler. Klammer: Abreisskalender mit dem 2. August am Anfang und am Schluss.
Echt gerechnet (astronomy-engine): Mondbahn vor der Sonne ueber Zuerich (10:04 bis 11:07), Schattenbahn samt Halbschatten auf dem Globus, Zonenlage der Sonne, 400 Monde nebeneinander im Massstab, Abstand der Venus zur Sonne."""
import math, cv2, numpy as np, os
import bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, prop, Spr
from PIL import Image, ImageDraw, ImageFont
sn, cs, pi = math.sin, math.cos, math.pi
W, H = 1080, 1920
# Minuten nach 8:00 Weltzeit: Breite, Laenge der Schattenmitte, Laenge des Sonnenhoechststands (Breite 17.8)
BAHN = np.array([(26, 30.54, -35.97, 55.1), (30, 33.09, -25.78, 54.1), (34, 34.28, -19.5, 53.1), (38, 34.99, -14.56, 52.1), (42, 35.42, -10.36, 51.1), (46, 35.64, -6.66, 50.1), (50, 35.73, -3.32, 49.1), (54, 35.69, -.28, 48.1), (58, 35.55, 2.54, 47.1), (62, 35.34, 5.15, 46.1), (66, 35.05, 7.6, 45.1), (70, 34.7, 9.9, 44.1), (78, 33.84, 14.13, 42.1), (86, 32.8, 17.94, 40.1), (94, 31.6, 21.41, 38.1), (102, 30.27, 24.61, 36.1), (110, 28.82, 27.58, 34.1), (118, 27.27, 30.37, 32.1), (126, 25.61, 33.0, 30.1), (134, 23.86, 35.53, 28.1), (142, 22.02, 37.98, 26.1), (150, 20.07, 40.39, 24.1), (158, 18.03, 42.8, 22.1), (166, 15.88, 45.24, 20.1)])
def schatten(m): return [float(np.interp(m, BAHN[:, 0], BAHN[:, i])) for i in (1, 2, 3)]
# Mondmitte minus Sonnenmitte ueber Zuerich in Sonnenradien, alle 10 Minuten ab 10:00 Sommerzeit; Mondradius 1.075
ZH = np.array([(1.589, 1.503), (1.469, 1.213), (1.348, .925), (1.224, .639), (1.097, .357), (.964, .077), (.825, -.198), (.676, -.468), (.518, -.732)])
def zh(m): return float(np.interp(m, np.arange(9) * 10, ZH[:, 0])), float(np.interp(m, np.arange(9) * 10, ZH[:, 1]))
def bedeckt(d, r=1.075):      # Anteil der Sonnenflaeche
    if d >= 1 + r: return 0.
    if d <= r - 1: return 1.
    a, b = math.acos((d * d + 1 - r * r) / (2 * d)), math.acos((d * d + r * r - 1) / (2 * d * r)); return (a + r * r * b - .5 * math.sqrt(max(0, (-d + 1 + r) * (d + 1 - r) * (d - 1 + r) * (d + 1 + r)))) / pi

# ---------------------------------------------------------------- Himmel: Nacht am Tag
_gr = {}
def nacht(P, k, glut=1.):
    """verdunkelt alles bisher Gezeichnete wie in der Totalitaet; am Horizont ringsum Daemmerung"""
    if k < .01: return
    f = [lerp(1, v, k) for v in (.34, .17, .17)]; L = np.clip(np.arange(256)[:, None] * np.array(f)[None] + np.array([12, 3, 3]) * k, 0, 255).astype(np.uint8).reshape(256, 1, 3); P.img[:] = cv2.LUT(P.img, L)
    if glut:
        if "g" not in _gr: y = np.arange(H, dtype=np.float32); g = np.exp(-((y - 1000) / 230) ** 2); _gr["g"] = (g[:, None, None] * np.array([46, 74, 150], np.float32)[None, None])
        P.img[:] = cv2.add(P.img, np.broadcast_to(_gr["g"] * k * glut, P.img.shape).astype(np.uint8))
_R = np.random.default_rng(5); STN = [(x, y, s, p) for x, y, s, p in zip(_R.uniform(0, 1080, 90), _R.uniform(150, 900, 90), _R.uniform(1.2, 3.8, 90), _R.uniform(0, 6, 90))]
def sterne(P, k, y1=900):
    if k < .05: return
    for x, y, s, p in STN:
        if y < y1:
            a = min(1, k * (.55 + .45 * sn(P.t * 3 + p)) * (1 - (y / y1) ** 3)); q = P.img[int(y), int(x)].astype(float)
            if a > .05: cv2.circle(P.img, (int(x * 16), int(y * 16)), int(s * 16), tuple(float(v * (1 - a) + 250 * a) for v in q), -1, cv2.LINE_AA, 4)
def pn(P, name, x, y, sc, k, foot=False, sh=0., flip=False, a=1.):
    """Requisite im Licht der Finsternis: k = 0 Tag, 1 Totalitaet (dunkel, Hintergrund bleibt frei)"""
    if k < .01: return P.p(name, x, y, sc, None, anchor="foot" if foot else None, sh=sh, flip=flip, a=a)
    q = prop(name); sp = q["spr"][int(P.t * 30) % q["n"]]; X, Y, z = P.xy(x, y); S3.blit(P.img, sp, X, Y, sc * z, 0, a, None, sp.h * .985 if foot else None, -1 if flip else 1, tint=(lerp(1, .66, k), lerp(1, .42, k), lerp(1, .45, k)))
def _korona():
    n = 720; y, x = (np.mgrid[0:n, 0:n].astype(np.float32) - n / 2 + .5) / (n / 8); r = np.hypot(x, y); th = np.arctan2(y, x); g = np.random.default_rng(9); q = np.zeros_like(r)
    for k_, a in ((3, .5), (5, .42), (9, .34), (17, .22), (31, .14), (57, .08)): q += a * np.cos(k_ * th + g.uniform(0, 6.28) + .22 * k_ ** .5 * np.log(np.maximum(r, .5)))
    e = 1 + .30 * np.cos(2 * (th - .35)) + .55 * q; I = np.where(r > 1, np.exp(-(r - 1) / (.46 * np.clip(e, .28, 3))) * .95 + .55 * np.exp(-(r - 1) / .09), 1) * np.clip((4 - r) / 1.2, 0, 1); C = np.stack([I * 1.0, I * .96, I * .92], -1); pr = sum(np.exp(-((np.angle(np.exp(1j * (th - a)))) / .07) ** 2) * np.exp(-((r - 1.03) / .05) ** 2) for a in (.7, 2.3, -1.9, -.4)); C += pr[..., None] * np.array([.55, .18, 1.0]); C = 1 - np.exp(-1.5 * C); return Spr(np.dstack([C * 255, np.zeros((n, n))]), True)
def korona(P, x, y, R, a=1.):
    """schwarze Sonne mit Strahlenkranz; R = Radius der Mondscheibe"""
    if a < .02 or R < 2: return
    if "k" not in _gr: _gr["k"] = _korona()
    X, Y, z = P.xy(x, y); P.halo(x, y, R * 5.2, (150, 175, 255), .38 * a); S3.blit(P.img, _gr["k"], X, Y, R * z * (1 + .012 * sn(P.t * 2.3)) / 90, 0, a, add=1.); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(R * z * 16), (22, 10, 12), -1, cv2.LINE_AA, 4) if a > .5 else None
def neumond(P, x, y, R, a=1., hell=.42, lon=20):
    """Mond vor der Sonne: dunkle Seite zu uns"""
    if R < 2: return
    s = S3.planet_img("moon", R * P.cam[2], lon, 8, (-30, 24)); X, Y, z = P.xy(x, y); S3.blit(P.img, s, X, Y, R * z / s.R, 0, a, tint=(hell * 1.25, hell, hell * .95))
def ring_blitz(P, x, y, R, wi, a):      # Diamantring
    if a < .02: return
    X, Y = x + R * cs(wi), y + R * sn(wi); P.halo(X, Y, R * 1.7 * a, (255, 250, 235), a); P.halo(X, Y, R * .6, (255, 255, 255), a); [P.trail([(X - cs(w) * R * L * a, Y - sn(w) * R * L * a), (X, Y), (X + cs(w) * R * L * a * .02, Y)], (255, 245, 235), 9, a) for w, L in ((0, 1.4), (pi, 1.4), (pi / 2, 1.1), (-pi / 2, 1.1))]
def lichter(P, name, x, y, sc, k):
    """Fenster des Nachtbildes leuchten lassen (Unterschied Nacht minus Tag)"""
    if k < .02: return
    if name not in _gr:
        a, b = prop(name + "_nacht")["spr"][0].m[0].astype(np.float32), prop(name)["spr"][0].m[0].astype(np.float32); d = a - b; m = np.clip((np.abs(d[..., :3]).max(-1) - 26) / 30, 0, 1) * (a[..., 2] > 150) * (a[..., 2] > a[..., 0] + 12); m = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3))), (0, 0), 1.2); c = m[..., None] * np.array([26, 120, 215], np.float32); g = cv2.GaussianBlur(c, (0, 0), 16) * 1.1; _gr[name] = Spr(np.dstack([np.clip(c + g, 0, 255), np.zeros(m.shape)]), True)
    X, Y, z = P.xy(x, y); S3.blit(P.img, _gr[name], X, Y, sc * z, 0, k, add=1.)

# ---------------------------------------------------------------- Globus mit echtem Schatten
def globus(P, x, y, R, lo, la, m, k=1., halb=.62, rand=0.):
    """Erde im Sonnenlicht der Minute m, Halb- und Kernschatten auf der Kugel gerechnet; k = Staerke"""
    b, l, sl = schatten(m); X, Y, z = P.xy(x, y); r = R * z; P.planet("earth", x, y, R, lon=lo, lat=la, sun=(sl - lo if sl - lo < 80 else 80, 17.8), glow=(110, 170, 255))
    if k < .02: return
    n = 360; v, u = np.mgrid[0:n, 0:n].astype(np.float32); u = (u + .5) / n * 2 - 1; v = 1 - (v + .5) / n * 2; q = u * u + v * v; w = np.sqrt(np.clip(1 - q, 0, 1)); f = math.radians; vek = lambda bb, ll: np.array([cs(f(bb)) * sn(f(ll - lo)), sn(f(bb)) * cs(f(la)) - cs(f(bb)) * cs(f(ll - lo)) * sn(f(la)), sn(f(bb)) * sn(f(la)) + cs(f(bb)) * cs(f(ll - lo)) * cs(f(la))])
    p0, s = vek(b, l), vek(17.8, sl); D = [u - p0[0], v - p0[1], w - p0[2]]; h = D[0] * s[0] + D[1] * s[1] + D[2] * s[2]; d = np.sqrt(np.maximum(0, D[0] ** 2 + D[1] ** 2 + D[2] ** 2 - h * h)) * 6371; tag = u * s[0] + v * s[1] + w * s[2]
    A = np.clip(1 - d / 3450, 0, 1) ** 1.1 * halb * .86 + np.clip((175 - d) / 60, 0, 1) * .95; A = np.clip(A, 0, .97) * np.clip(tag * 8, 0, 1) * np.clip((1 - np.sqrt(q)) * r / 2, 0, 1) * k; B_ = np.exp(-((d - 3300) / 60) ** 2) * np.clip(tag * 8, 0, 1) * (q < .985) * rand; rand and S3.blit(P.img, Spr(np.dstack([B_ * 120, B_ * 200, B_ * 255, B_ * 0]), True), X, Y, 2 * r / n, add=1.); S3.blit(P.img, Spr(np.dstack([np.zeros((n, n, 3), np.float32) + np.array([18, 6, 6], np.float32) * A[..., None], A * 255]), True), X, Y, 2 * r / n)
def gort(P, lo_, la_, G, h=1.): return ort(lo_, la_, G[0], G[1], G[2], G[3], G[4], h)

# ---------------------------------------------------------------- Abreisskalender
_K = {}
def _F(sz): return ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", sz)
def _kal(monat, tag, wt):
    k = (monat, tag, wt)
    if k not in _K:
        b = prop("abreisskalender")["spr"][0]; a = b.m[0].copy(); im = Image.new("RGBA", (b.w, b.h)); d = ImageDraw.Draw(im); d.text((403, 200), monat, font=_F(96 if len(monat) < 8 else 84), anchor="mm", fill=(255, 255, 255, 255)); d.text((403, 393), wt, font=_F(84), anchor="mm", fill=(120, 104, 116, 255)); d.text((403, 610), tag, font=_F(370), anchor="mm", fill=(44, 26, 48, 255)); d.text((403, 855), "2027", font=_F(96), anchor="mm", fill=(226, 48, 58, 255)); t = np.array(im).astype(np.float32)[..., [2, 1, 0, 3]]; q = t[..., 3:] / 255; a = a.astype(np.float32); a[..., :3] = a[..., :3] * (1 - q) + t[..., :3] * q; _K[k] = Spr(a, True)
    return _K[k]
def kalender(P, x, y, s, monat, tag, wt, rot=0., kreis=0., heft=0.):
    if s < .02: return
    sp = _kal(monat, tag, wt); X, Y, z = P.xy(x, y); S = sp.shadow(); S3.blit(P.img, S, X + 20 * s, Y + 34 * s, s * z * 4, rot, .45, (sp.w / 2 + 60) / 4, (sp.h / 2 + 60) / 4); S3.blit(P.img, sp, X, Y, s * z, rot)
    if kreis > .01:      # roter Filzstift-Kreis
        q = []; r_ = math.radians(rot)
        for i in range(int(66 * kreis) + 2): b = -2.2 + i / 60 * 2 * pi; w = 1 + .07 * i / 60 + .02 * sn(3 * b); dx, dy = 205 * w * cs(b) * s, (110 + 172 * w * sn(b)) * s; q.append((X + (dx * cs(r_) - dy * sn(r_)) * z, Y + (dx * sn(r_) + dy * cs(r_)) * z))
        for c, th in (((20, 20, 120), 26), ((58, 52, 238), 19)): cv2.polylines(P.img, [np.int32(np.array(q) * 16)], False, c, max(1, int(th * s * z)), cv2.LINE_AA, 4)
def blatt(P, x, y, s, rot, sx, a=1.): X, Y, z = P.xy(x, y); S3.blit(P.img, prop("kalenderblatt")["spr"][0], X, Y, s * z, rot, a, sx=sx)
MON = ("JANUAR", "FEBRUAR", "MÄRZ", "APRIL", "MAI", "JUNI", "JULI", "AUGUST"); WT = ("Freitag", "Samstag", "Sonntag", "Montag", "Dienstag", "Mittwoch", "Donnerstag"); TAGE = (31, 28, 31, 30, 31, 30, 31, 31)
def datum(n):      # n = Tag des Jahres 2027 ab 0 (1. Januar 2027 = Freitag); 213 = 2. August
    q = n
    for i, l in enumerate(TAGE):
        if q < l: return MON[i], str(q + 1), WT[n % 7]
        q -= l
def oxibrille(P, k=1.):
    """Finsternis-Brille auf Oxis Visier (nach oxi() aufrufen)"""
    t = P.t; O = st.D["oxi"]
    if st.oxi is None or k < .02: return
    d = st.oxi.get(str(min(st.N - 1, int(t * S3.FPS))))
    if not d: return
    PO = P.fixed; x, y, sc = track(O["pos"], t); y += 9 * sn(t * 2.1) * (sc / .5)
    for h in O.get("hops", []): u = (t - h - .06) / .36; y -= 4 * u * (1 - u) * 120 * sc / .5 if 0 < u < 1 else 0
    X, Y, z = PO.xy(x, y, .35); sc *= z * 900 / st.oxi.get("h", 900); fx, fy = d["foot"]; g = np.array(d["grid"], float).reshape(7, 9, -1)[..., :2]; m = g[2, 4] * .75 + g[3, 4] * .25; e = g[3, 7] - g[3, 1]; b = float(np.hypot(*e)); rot = math.degrees(math.atan2(e[1], e[0])); sp = prop("finsternisbrille_front")["spr"][0]; hoch = float(np.hypot(*(g[5, 4] - g[1, 4]))); s = hoch * 1.02 / sp.h * sc
    S3.blit(P.img, sp, X + (m[0] - fx) * sc, Y + (m[1] - fy) * sc - 160 * (1 - k), s, rot, min(1, k * 2), sx=b * 1.42 * sc / (sp.w * s))

def S3_bl(C, sp, x, y, sc):      # Sprite in ein kleines Bild setzen
    im = cv2.resize(sp.m[0], None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA).astype(np.float32); h, w = im.shape[:2]; x0, y0 = int(x - w / 2), int(y - h / 2); a, b = max(0, x0), min(C.shape[1], x0 + w); c, d = max(0, y0), min(C.shape[0], y0 + h)
    if b > a and d > c: q = im[c - y0:d - y0, a - x0:b - x0]; C[c:d, a:b] = np.clip(C[c:d, a:b] * (1 - q[..., 3:] / 255) + q[..., :3], 0, 255).astype(np.uint8)
def direct(V):
    Z = worte(V); T = V.dur
    _st = st.stars; HELL = ("hook", "mond", "zeit", "sichel", "rekord", "venus", "warten", "ende"); st.stars = lambda img, t, cx, cy: None if V.at(t)["key"] in HELL else _st(img, t, cx, cy)

    def hook(P, t, oxi):
        h = Z["hook"]; na = h("Nacht"); au = h("Auch"); Q = P.teil(h.a, au - .05, None, "links")
        if Q:      # spanische Kueste: Mond schiebt sich vor die Sonne, es wird Nacht
            x, y, R = 540, 505, 128; q = ss(-1.2, na + .02, t); dx = lerp(2.5, 0, q) * R; dy = -lerp(.9, 0, q) * R; c = bedeckt(math.hypot(dx, dy) / R); k = ss(na - .42, na + .12, t); hell = 1 - .9 * k
            Q.sonne(x, y, R, a=1.) if k < .99 else None; ablaeufe.wolken(Q, 40, 640, 760, 5, .55); kk = .30 * ss(.4, .95, c) * (1 - k) + k; nacht(Q, kk, ss(.3, 1, k)); sterne(Q, k, 760); pn(Q, "kuestendorf", 540, 905, .84, kk); lichter(Q, "kuestendorf", 540, 905, .84, k)
            if k > .3:
                w = t * 1.6; X, Y = 540 + (1.52) * 200 * .84, 905 - (1.32 - .45) * 200 * .82; L = np.zeros((480, 270, 3), np.uint8); a_ = Q.xy(X, Y)
                for s_ in (0, pi): b = w + s_; e = cs(b); cv2.fillPoly(L, [np.int32([(a_[0] / 4 * 16, a_[1] / 4 * 16), ((a_[0] + 900 * e) / 4 * 16, (a_[1] - 40 - 90 * abs(e)) / 4 * 16), ((a_[0] + 900 * e) / 4 * 16, (a_[1] + 40 + 40 * abs(e)) / 4 * 16)])], (70, 120, 150), cv2.LINE_AA, 4)
                yy, xx = np.mgrid[0:480, 0:270]; f_ = np.clip(1 - np.hypot(xx - a_[0] / 4, yy - a_[1] / 4) / 205, 0, 1) ** 1.3; P.img[:] = cv2.add(P.img, (cv2.resize(cv2.GaussianBlur(L, (0, 0), 5) * f_[..., None].astype(np.float32), (W, H)) * float(.95 * k)).astype(np.uint8))
            if k > .5: korona(Q, x, y, R * 1.03, ss(.5, .85, k))
            else: neumond(Q, x + dx, y + dy, R * 1.075)
            ring_blitz(Q, x, y, R, 2.6, math.exp(-((t - na - .02) / .16) ** 2)); Q.burst(x, y, na + .02, 34, "spark", 700, .9, 3)
            Q.word("DIESES JAHR", 540, 262, 128, -.6, h("wird") - .1, "cream", .02, shine=.35); Q.word("DER TAG", 540, 262, 150, h("wird") + .02, na - .16, "gold", .02, "pop"); Q.word("WIRD NACHT", 540, 262, 140, na - .06, None, "eis", .015, "pop")
        Q = P.teil(au - .05, h[1] - .12, "rechts", "unten")
        if Q:      # auch bei uns?
            e = ss(au - .2, h[1], t); G = (540, 730, lerp(330, 400, e), lerp(16, 9, e), 43); t > au - .05 and nacht(Q, lerp(1, .55, ss(au - .05, au + .35, t)) if t < h[1] - .12 else 0, 0); Q.halo(540, 730, 760, (110, 160, 255), .6); globus(Q, *G, 60, .0); x, y = gort(Q, 8.2, 46.8, G); Q.halo(x, y, 130, (255, 210, 110), .9); Q.p("flagge_ch", x + 26, y + 6, .62, au + .05, anchor="foot", inn="drop"); Q.p("fragezeichen", x + 235, y - 170, .55, au + .32, rot=10 * sn(t * 5)); Q.word("AUCH BEI UNS?", 540, 262, 128, au - .02, None, "cream", .02, "pop"); Q.burst(x, y, au + .36, 22, "spark", 330, .7, 5)
        if t > h[1] - .40:      # Abreisskalender: von Januar bis zum 2. August
            Q = P.teil(h[1] - .12, None, "oben"); t0 = h[1] + .22; mo = h("Montag"); zw = h("2")
            if Q:
                u = cl((t - t0) / (zw - .12 - t0)); n = 213 if u >= 1 else int(213 * (.42 * u + .58 * u ** 3)); f = t > zw - .12; wa = 5 * sn(t * 30) * math.exp(-max(0, t - zw + .12) * 6) * f; t >= h[1] - .12 and nacht(Q, lerp(.55, .22, ss(h[1] - .12, h[1] + .4, t)), 0); Q.strahlen(540, 720, 900, (255, 190, 100), 14, .55, 12)
                for i in range(11):      # wegfliegende Blaetter
                    v = (t - t0 + .02 - i * .155); D_ = 1.0
                    while v > D_ * 1.7 and t < zw: v -= D_ * 1.7
                    if 0 < v < D_ and t0 < t - v < zw - .10: s_ = -1 if i % 2 else 1; blatt(Q, 540 + s_ * (60 + 700 * v), 770 - 480 * v + 900 * v * v, .62 * (1 - .25 * v), s_ * 160 * v, cs(5.5 * v) if abs(cs(5.5 * v)) > .06 else .06, 1 - ss(.7, 1, v))
                M_, T_, W_ = datum(n); kalender(Q, 540, 745, .80 * (1 + .10 * math.exp(-max(0, t - zw + .12) * 7) * f), M_, T_, W_, -3 + 2 * sn(t * 1.7) + wa, eout((t - h("2027") - .05) / .45) if t > h("2027") + .05 else 0)
                Q.word("EINTRAGEN!", 540, 262, 138, h("dir") - .05, None, "gold", .02, "pop"); Q.burst(540, 760, zw - .10, 60, "confetti", 820, 1.5, 4, g=520); Q.burst(540, 760, h("2027") + .5, 26, "star", 560, 1.1, 8)
        oxi(); oxibrille(P, 1 - ss(na - .15, na + .1, t))

    def mond(P, t, oxi):
        h = Z["mond"]; o1 = h[1]; m = ss(o1 - .35, o1 + .15, t); vor = h("vor"); x, y, R = lerp(430, 735, m), lerp(610, 470, m), lerp(225, 165, m); q = ss(h("schiebt") - .25, h("Sonne") + .15, t); dx = lerp(2.75, .62, q) * R; dy = -lerp(.75, .18, q) * R - 8 * abs(sn(t * 9)) * (0 < q < 1); c = bedeckt(math.hypot(dx, dy) / R)
        ablaeufe.wolken(P, 50, 330, 900, 6, .60, 1.1); P.p("boden_wiese", 540, 1190, 1.10, None, sh=0); P.p("kuh", 830, 1092, .44, None, anchor="foot", flip=True); P.p("haus", 610, 1078, .50, None, anchor="foot")
        P.sonne(x, y, R); P.eyes(x - R * .10, y, R, "happy" if t < vor else "wow", t, (.6, -.2)); nacht(P, .20 * c, 0); neumond(P, x + dx, y + dy, R * 1.075, 1, .62); P.eyes(x + dx, y + dy, R * 1.05, "happy" if t < h("Licht") else "wow", t, (-.8, .4 * m)); [P.trail([(x + dx + R * 1.2 + 60 + 50 * i, y + dy - 70 + 70 * i), (x + dx + R * 1.12 + 10, y + dy - 70 + 70 * i)], (255, 255, 255), 9, .7 * (0 < q < 1) * (t < o1)) for i in range(3)]
        [P.p(nm, 150, 345 + 6 * (nm != "uhr_erde"), .30, h.a + .25, t1=o1 - .3, rot=ro, sh=sh_) for nm, ro, sh_ in (("uhr_erde", 0, .35), ("zeiger_klein", 302 + (t - h.a) * .8, 0), ("zeiger_gross", 24 + (t - h.a) * 10, 0))]; P.word("VORMITTAG", 610, 285, 112, h("Vormittag") - .1, vor - .25, "cream", .02, "pop"); P.word("LICHT AUS?", 620, 285, 112, vor - .05, o1 - .3, "gold", .02, "pop"); P.burst(x + dx - R, y + dy, h("Sonne") + .1, 24, "spark", 460, .8, 6)
        if t > o1 - .2: P.blase("Ups!", 420, 330, 108, h("stehst"), None, 1)
        oxi(); oxibrille(P, ss(h("schiebt") - .3, h("schiebt"), t))

    def trick(P, t, oxi):
        h = Z["trick"]; ab = h("aber"); n1 = h("400"); n2 = h("400", 2)
        Q = P.teil(h.a, ab - .05, None, "links")
        if Q:      # 400 Monde nebeneinander, echter Massstab: Kamera faehrt zurueck
            v_ = cl((t - h.a + .25) / (n1 + .45 - h.a)); u = v_ ** 1.25; r = 120 * (.82 / 120) ** u; n = min(400, max(1, int(400 ** cl((t - h.a) / (n1 + .05 - h.a)) + .5))); xl, y0 = lerp(150, 212, u), lerp(690, 770, u); R = 400 * r; X, Y, z = Q.xy(xl + R, y0)
            if R > 545:
                yy, xx = np.mgrid[0:H:2, 0:W:2].astype(np.float32); d = R * z - np.hypot(xx - X, yy - Y); a = np.clip(d / 2 + .5, 0, 1); g = np.exp(-np.maximum(0, -d) / 90) * (1 - a) * .7; kern = np.clip(d / (R * z) * 5, 0, 1) ** .5; C = np.stack([20 + 46 * kern, 128 + 82 * kern, 250 + 5 * kern], -1); tex = .88 + .24 * cv2.resize(S3.N1, (W // 2, H // 2))[..., None]; q = P.img[::2, ::2] * (1 - a[..., None]) + C * tex * a[..., None] + g[..., None] * np.array([40, 120, 235]); q = cv2.resize(np.clip(q, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR); P.img[:] = q
            else: Q.sonne(xl + R, y0, R)
            for i in range(n):
                x = xl + r * (2 * i + 1)
                if x > 1180: break
                if r > 9: Q.planet("moon", x, y0, r * .98, lon=20, lat=8, sun=(-40, 24))
                else: a_ = Q.xy(x, y0); cv2.circle(P.img, (int(a_[0] * 16), int(a_[1] * 16)), max(20, int(r * a_[2] * 16)), (214, 206, 210) if i % 2 or r < 3 else (170, 160, 168), -1, cv2.LINE_AA, 4)
            if u > .9: ss_ = ss(.9, 1, u); Q.halo(540, y0, 520, (200, 220, 255), .15 * ss_); Q.dim(212, 868, y0 + 90, n1 + .5)
            Q.count(f"{n}-mal", 540, 262, 185, h("ist") - .1, None, "weiss" if R > 560 else "gold"); Q.word("SO BREIT", 540, 388, 104, h("breit") - .1, None, "cream", .02, "pop") if R < 420 else None; Q.tag("Sonne", 640, 1088, 52, "orange", h("Sonne")); Q.tag("Mond", 330, 870, 60, "weiss", h.a + .05, h("Sonne") + .3); Q.burst(540, y0, n1 + .42, 40, "spark", 760, .9, 9); lr = 108 * (back((t - n1 - .65) / .4, 1.5) if t > n1 + .65 else 0)
            if lr > 9:      # Lupe: jeder Punkt ist ein Mond
                x = lerp(330, 640, ss(n1 + .7, ab, t)); Q.p("lupe", x + 62 * lr / 124, y0 + 88 * lr / 124, lr / 124, None, frame=0); X, Y, z = Q.xy(x, y0); rr = lr * z; S_ = int(rr) + 2; x0, y1_ = int(X) - S_, int(Y) - S_; al = P.img[max(0, y1_):y1_ + 2 * S_, max(0, x0):x0 + 2 * S_].copy(); al[:] = (52, 176, 252)
                C = np.zeros((2 * S_, 2 * S_, 3), np.uint8); C[:] = (46, 168, 250); D_ = 70; o = -(x * 3.1) % D_
                for i in range(-3, 5): sp = S3.planet_img("moon", 40, 20, 8, (-40, 24)); S3_bl(C, sp, S_ + (i - .5) * D_ + o, S_, 36 / sp.R)
                M_ = np.zeros((2 * S_, 2 * S_), np.uint8); cv2.circle(M_, (S_, S_), int(rr), 255, -1, cv2.LINE_AA); rg = P.img[y1_:y1_ + 2 * S_, x0:x0 + 2 * S_]
                if rg.shape == C.shape: m_ = M_[..., None] / 255.; rg[:] = (rg * (1 - m_) + C * m_).astype(np.uint8)
        Q = P.teil(ab - .05, h[1] - .08, "rechts", "oben")
        if Q:      # 400 Mondabstaende
            u = ss(ab - .25, n2 + .42, t); D = 600 * (1.95 / 600) ** u; n = min(400, max(1, int(400 ** cl((t - ab) / (n2 + .05 - ab)) + .5))); xe, y0 = 130, 760; xs = xe + 400 * D; Q.trail([(xe + (min(1250, xs) - xe) * i / 20, y0) for i in range(21)], (235, 190, 120), 9, .8)
            if D > 5: [Q.trail([(xe + D * i, y0 - 26), (xe + D * i, y0 + 26)], (255, 255, 255), 7, .8 * ss(5, 12, D)) for i in range(1, int(1050 / D) + 1)]
            Re, Rm = lerp(105, 34, ss(0, .8, u)), lerp(46, 6, ss(0, .9, u)); xs < 1500 and Q.sonne(xs, y0, lerp(150, 116, ss(.8, 1, u))); Q.planet("earth", xe, y0, Re, lon=t * 14, lat=16, glow=(110, 170, 255)); Q.planet("moon", xe + max(D, Re + Rm * 1.3), y0, Rm, lon=20, lat=8)
            Q.count(f"{n}-mal", 540, 270, 200, ab + .05, None, "gold"); Q.word("SO WEIT WEG", 540, 410, 112, h("weit") - .1, None, "cream", .02, "pop"); Q.tag("Erde", xe + 15, y0 - 160, 46, "blau", ab + .1, n2 + .1); Q.tag("Erde und Mond", 215, y0 - 110, 44, "blau", n2 + .48); Q.tag("400 Mondabstände", 545, y0 + 90, 44, "dunkel", h("weit") - .05); Q.tag("Mond", max(xe + D, 0), y0 - 105, 44, "weiss", ab + .2, n2 - .1) if D > 150 else None; Q.tag("Sonne", 905, y0 + 190, 48, "orange", n2 + .3); Q.burst(910, y0, n2 + .4, 40, "spark", 560, .9, 10)
        Q = P.teil(h[1] - .08, None, "unten")
        if Q:      # Blick durch Mond und Sonne: gleicher Winkel -> verdeckt
            g = h("ganz") - .05; a = 1 - ss(g - .1, g + .15, t); q = ss(h[1] + .1, h("sie"), t); ax, ay = 540, 1065
            if a > .02:
                ym = 750; ys = 440; Rs = 150; Rm = Rs * (ay - ym) / (ay - ys) * 1.05; mx = 540 + lerp(330, 0, q); Q.sonne(540, ys, Rs, a=a); f = math.asin(Rs / (ay - ys)); L = Rs * 0 + (ay - ys) * cs(f)
                for s_ in (-1, 1): Q.trail([(ax + s_ * sn(f) * L * i / 12, ay - cs(f) * L * i / 12) for i in range(12, -1, -1)], (120, 220, 255), 8, .9 * a * ss(h[1], h[1] + .4, t))
                Q.planet("moon", mx, ym, Rm, lon=20, lat=8, sun=(-40, 24), a=a); Q.p("fb_junge_cheer", ax, 1188, .50 * max(.02, a), None, anchor="foot"); Q.tag("Mond: klein, nah", 300, ym + 95, 42, "weiss", h[1] + .25, g - .15); Q.tag("Sonne: gross, fern", 540, 262, 46, "orange", h[1] + .1, g - .15)
            if a < .98:
                k = back((t - g) / .45, 1.4); nacht(Q, .5 * (1 - a), 0); korona(Q, 540, 690, 205 * k, 1 - a); ring_blitz(Q, 540, 690, 205, -.7, math.exp(-((t - g - .12) / .16) ** 2)); Q.word("GANZ", 540, 285, 190, g, None, "gold", .02, "pop"); Q.word("VERDECKT", 610, 1080, 128, h("verdecken") - .1, None, "eis", .02, "pop"); Q.burst(540, 690, g + .05, 50, "spark", 860, 1., 11)
        oxi()

    def zeit(P, t, oxi):
        h = Z["zeit"]; nacht(P, .60 * (1 - ss(h[1] - .15, h[1] + .35, t)), 0); Q = P.teil(h.a, h[1] - .08, None, "oben")
        if Q:      # Halbschatten ueber Europa
            e = ss(h.a, h[1], t); G = (540, 745, lerp(330, 430, eout(e)), lerp(2, 10, e), 53); Q.halo(540, 745, 800, (110, 160, 255), .5); globus(Q, *G, lerp(40, 67, e), 1., 1.1, .8 * ss(h("Sonnenfinsternis"), h("Sonnenfinsternis") + .4, t)); x, y = gort(Q, 8.2, 46.8, G); s_ = h("Schweiz"); Q.halo(x, y, 150, (255, 210, 110), .9 * ss(h("Sonnenfinsternis") + .2, h("Sonnenfinsternis") + .5, t)); Q.p("flagge_ch", x + 30, y + 6, .74, h("Sonnenfinsternis") + .25, anchor="foot", inn="drop"); Q.p("haken", x + 270, y - 190, .52, h("sieht") - .05); Q.word("SCHWEIZ", 540, 262, 150, s_ - .1, None, "cream", .02, "pop"); Q.tag("Hier sieht man sie teilweise", 650, 1090, 42, "dunkel", h("Sonnenfinsternis")); Q.burst(x, y, s_ + .14, 26, "spark", 380, .8, 12)
        Q = P.teil(h[1] - .08, None, "unten")
        if Q:      # Zuerich: Blick durch den Filter, echte Bahn
            m = lerp(4.2, 67.5, ss(h[2] - .25, h("Hälfte") - .1, t)) if t > h[2] - .25 else lerp(-14, 4.2, ss(h[1] + .1, h("10"), t)); dx, dy = zh(m) if m > 0 else (1.589 - .012 * m, 1.503 - .029 * m); c = bedeckt(math.hypot(dx, dy)); x, y, R = 540, 610, 150; ablaeufe.wolken(Q, 40, 820, 960, 4, .5); Q.p("boden_wiese", 540, 1215, 1.12, None, sh=0); Q.p("grossmuenster", 262, 1140, .56, None, anchor="foot"); Q.p("haus", 455, 1130, .36, None, anchor="foot"); Q.p("fb_frau_cheer", 800, 1168, .46, None, anchor="foot"); Q.p("fb_mann_idle", 925, 1158, .46, None, anchor="foot"); nacht(Q, .16 * c / .55, 0)
            X, Y, z = Q.xy(x, y); k = back((t - h[1] + .05) / .5, 1.3); r_ = 268 * z * k; Q.halo(x, y, 430, (255, 180, 80), .5)
            for rr, co in ((r_ + 26, (20, 90, 200)), (r_ + 20, (40, 145, 255)), (r_ + 5, (24, 70, 150)), (r_, (14, 8, 12))): cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(max(1, rr) * 16), co, -1, cv2.LINE_AA, 4)
            if k > .8:
                Q.halo(x, y, R * 1.75, (255, 130, 30), .55); s = S3.planet_img("sun", R, t * 5, 5); S3.blit(P.img, s, X, Y, R * z / s.R, 0, 1, tint=(.42, .74, 1.0)); mx, my = X + dx * R * z, Y - dy * R * z; S_ = int(r_); N_ = P.img.copy(); cv2.circle(N_, (int(mx * 16), int(my * 16)), int(1.075 * R * z * 16), (14, 8, 12), -1, cv2.LINE_AA, 4); M_ = np.zeros((H, W), np.uint8); cv2.circle(M_, (int(X), int(Y)), S_ - 2, 255, -1, cv2.LINE_AA); y1_, y2_ = max(0, int(Y) - S_), min(H, int(Y) + S_)
                if y2_ > y1_: rg = P.img[y1_:y2_]; m_ = M_[y1_:y2_, :, None] / 255.; rg[:] = (rg * (1 - m_) + N_[y1_:y2_] * m_).astype(np.uint8)
                for i in range(40): b = i * pi / 20 + t * .5; px, py = dx * R + 1.075 * R * cs(b), -dy * R + 1.075 * R * sn(b); math.hypot(px, py) > R * 1.02 and math.hypot(px, py) < 258 and cv2.circle(P.img, (int((X + px * z) * 8), int((Y + py * z) * 8)), 22, (150, 120, 120), -1, cv2.LINE_AA, 3)
            hh, mm = 10 + int(m // 60), int(m % 60); Q.count(f"{hh}:{mm:02d}", 540, 232, 170, h[1] - .02, None, "cream"); Q.tag("Zürich", 440, 960, 50, "blau", h("Zürich") - .05); Q.tag("Start", 865, 440, 50, "gruen", h("10") - .15, h[2] - .1); t > h[2] - .1 and Q.tag(f"{int(round(100 * c))} % verdeckt", 805, 850, 54, "orange", h[2] - .1); Q.burst(x, y, h("Hälfte"), 40, "spark", 620, .9, 13); Q.p("ausrufezeichen", 875, 470, .50, h("mehr") - .05, rot=8 * sn(t * 6))
        oxi(); oxibrille(P, ss(h[1] - .1, h[1] + .2, t))

    # Lichtflecken unter dem Laub: Bilder der Sonne, seitenverkehrt wie in jeder Lochkamera
    _r = np.random.default_rng(11); FL = [(_r.uniform(-20, 1100), y_, _r.uniform(.75, 1.25), _r.uniform(0, 6.28)) for y_ in np.sort(_r.uniform(690, 1330, 74))]
    def fleck(L, x, y, a, q, dx, dy, k):      # auf Viertelgroesse
        n = 14; b = np.linspace(0, 2 * pi, 26); cv2.fillPoly(L, [np.int32([((x + a * cs(v)) * 4, (y + a * q * sn(v)) * 4) for v in b])], k, cv2.LINE_AA, 2); 
        if math.hypot(dx, dy) < 2.05: cv2.fillPoly(L, [np.int32([((x - dx * a + 1.075 * a * cs(v)) * 4, (y + dy * a * q + 1.075 * a * q * sn(v)) * 4) for v in b])], 0, cv2.LINE_AA, 2)
    def sichel(P, t, oxi):
        h = Z["sichel"]; u = ss(h("siehst") - .1, h("dann") + .35, t); dx, dy = zh(lerp(2, 67, u)); y0 = 640; X0, Y0, z = P.xy(0, y0); Y0 = int(max(0, min(H - 1, Y0)))
        al_ = P.img.copy() if t < h.a + .4 else None; G_ = np.linspace(0, 1, H - Y0, dtype=np.float32)[:, None, None]; P.img[Y0:] = np.clip(np.array([96, 132, 150]) * (1 - G_) + np.array([70, 104, 128]) * G_, 0, 255).astype(np.uint8); [cv2.line(P.img, (0, int(Y0 + (H - Y0) * (i / 9) ** 1.8)), (W, int(Y0 + (H - Y0) * (i / 9) ** 1.8)), (74, 104, 122), 3, cv2.LINE_AA) for i in range(1, 10)]; [cv2.line(P.img, (int(540 + (i - 6) * 120 + X0), Y0), (int(540 + (i - 6) * 330 + X0), H), (74, 104, 122), 3, cv2.LINE_AA) for i in range(13)]
        if al_ is not None: f_ = ss(h.a - .02, h.a + .32, t); P.img[:] = cv2.addWeighted(P.img, f_, al_, 1 - f_, 0)
        ablaeufe.wolken(P, 30, 500, 590, 4, .55, .7); P.p("baum", 150, 730, .62, None, anchor="foot"); P.p("baum", 960, 712, .54, None, anchor="foot")
        L = np.zeros((H // 2, W // 2), np.uint8)
        for i, (x, y, s_, p_) in enumerate(FL): a = (13 + 34 * (y - 690) / 640) * s_; fx, fy, z_ = P.xy(x + 7 * sn(t * 1.6 + p_), y + 3 * sn(t * 1.3 + p_)); fleck(L, fx / 2, fy / 2, a * z_ / 2, .62, dx, dy, int(215 + 40 * sn(t * 4 + p_)))
        g = cv2.GaussianBlur(L, (0, 0), 1.0); g2 = cv2.GaussianBlur(L, (0, 0), 9); M = cv2.resize(cv2.addWeighted(g, .80, g2, .42, 0), (W, H)); M[:Y0] = 0; P.img[:] = cv2.add(P.img, cv2.merge([(M * .55).astype(np.uint8), (M * .80).astype(np.uint8), (M * .92).astype(np.uint8)]))
        P.p("maedchen_point", 800, 1105, .62, None, anchor="foot", flip=False); P.p("hund", 610, 1035, .40, None, anchor="foot"); X, Y, z = P.xy(540, 330); S3.blit(P.img, prop("laubdach")["spr"][0], X + 10 * sn(t * 1.3), Y - 30, 1.0 * z, 1.0 * sn(t * 1.1), 1)
        k = h("kleine"); lr = 140 * (back((t - k + .12) / .4, 1.5) if t > k - .12 else 0)
        if lr > 8:      # Lupe: ein Fleck ganz gross
            x, y = 500, 850; X, Y, z = P.xy(x, y); P.p("lupe", x + 62 * lr / 124, y + 88 * lr / 124, lr / 124, None, frame=0); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(lr * z * 16), (62, 88, 106), -1, cv2.LINE_AA, 4); L = np.zeros((400, 400), np.uint8); fleck(L, 200, 200, 112, 1., dx, dy, 255); q = cv2.GaussianBlur(L, (0, 0), 3).astype(np.float32); g = cv2.GaussianBlur(q, (0, 0), 22) * .5; yy, xx = np.mgrid[0:400, 0:400]; k_ = np.clip((165 - np.hypot(xx - 200, yy - 200)) / 6, 0, 1); S3.blit(P.img, Spr(np.dstack([np.clip(q * .72 + g * .4, 0, 255) * k_, np.clip(q * .94 + g * .7, 0, 255) * k_, np.clip(q + g, 0, 255) * k_, q * 0]), True), X, Y, lr * z / 165, 0, 1, add=1.)
        P.word("SICHELN", 540, 300, 178, h("Sicheln") - .22, None, "gold", .025, "pop"); P.tag("jede Lücke im Laub: eine Lochkamera", 540, 505, 40, "dunkel", h("dann") + .1); P.burst(500, 850, k + .1, 22, "spark", 380, .7, 14)
        oxi()

    def total(P, t, oxi):
        h = Z["total"]; m = track([(0, 38), (h.a, 50, h("Nordafrika") - h.a - .1), (h("Nordafrika") - .1, 112, h.z - h("Nordafrika") - .1)], t); m = float(np.ravel(m)[0]); e = ss(h.a, h.z, t); G = (540, 735, 415, lerp(-2, 22, e), 27); globus(P, *G, m, 1., 1., .45); q = []
        for i in range(60):
            b, l, _ = schatten(26 + i * 2.4); (26 + i * 2.4 <= m and abs(l - G[3]) < 74) and q.append(gort(P, l, b, G))
        len(q) > 1 and P.trail(q, (70, 200, 255), 17, .85); b, l, _ = schatten(m); x, y = gort(P, l, b, G); X, Y, z = P.xy(x, y); cv2.ellipse(P.img, (int(X * 16), int(Y * 16)), (int((13 + 1.5 * sn(t * 9)) * 16), int(12 * 16)), 0, 0, 360, (12, 4, 6), -1, cv2.LINE_AA, 4); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int((30 + 10 * ((t * 1.6) % 1)) * 16), (120, 225, 255), 4, cv2.LINE_AA, 4)
        P.burst(x, y, h("dunkel"), 30, "spark", 420, .8, 15); sx, sy = gort(P, -4.5, 37.2, G); t > h("Südspanien") - .05 and P.trail([(sx - 200 + 200 * i / 8, sy - 95 + 95 * i / 8) for i in range(9)], (90, 90, 255), 9, .9); P.tag("Südspanien", max(205, sx - 230), sy - 110, 52, "rot", h("Südspanien") - .1); ax, ay = gort(P, 14, 24, G); P.tag("Nordafrika", ax, ay + 40, 54, "orange", h("Nordafrika") - .1); P.word("GANZ DUNKEL", 540, 270, 140, h("ganz") - .08, None, "eis", .02, "pop"); P.word("HIER WIRD ES", 540, 270, 120, h.a + .1, h("ganz") - .25, "cream", .02, "pop")
        oxi()

    def aegypten(P, t, k, sx, sy, R, zit=0., kn=None):
        kn = k if kn is None else kn; nacht(P, kn); sterne(P, kn, 760); pn(P, "tempel", 540, 925, .82, k); pn(P, "kamel_brille", 835 + 5 * zit * sn(t * 47), 1165, .60, k * .8, True); lichter(P, "tempel", 540, 925, .82, k)
        if k < .5: P.sonne(sx, sy, R)
        korona(P, sx, sy, R * 1.03, ss(.5, .85, k))
    def rekord(P, t, oxi):
        h = Z["rekord"]; k = ss(h.a + .15, h("Ägypten") + .25, t); aegypten(P, t, k, 585, 470, 74); ring_blitz(P, 585, 470, 74, 2.4, math.exp(-((t - h("Ägypten") - .05) / .15) ** 2)); o1 = h[1]
        u = ss(h("6") - .2, h("lang") - .05, t); s = int(383 * u); P.tag("Ägypten", 540, 1105, 52, "gold", h("Ägypten") - .05, h("6") - .15)
        P.burst(540, 290, h("lang"), 30, "spark", 620, .9, 16)
        P.count(f"{s // 60}:{s % 60:02d}", 540, 280, 230, h("6") - .25, o1 - .1, "gold"); P.p("stoppuhr", 180, 440, .50, h("bis") - .1, o1 - .1, frame=int(60 * ((383 * u / 60) % 1)))
        if t > o1 - .15:      # Augen im Dunkeln
            P.word("UNHEIMLICH", 560, 290, 128, h("Unheimlich") - .1, None, "lila", .02, "pop")
            for i, (x, y, r, d) in enumerate(((640, 640, 105, .1), (915, 690, 80, .35), (735, 775, 84, .6), (965, 545, 66, .85), (560, 770, 60, 1.05), (880, 830, 62, 1.25))):
                a = back((t - o1 - d) / .3, 2) if t > o1 + d else 0; b = 1 if (t * .9 + i * .37) % 1 > .07 else .1
                for s_ in (-1, 1):
                    if a > .05: X, Y, z = P.xy(x + s_ * r * .34 + 3 * sn(t * 3 + i), y + 3 * cs(t * 2 + i)); cv2.ellipse(P.img, (int(X * 16), int(Y * 16)), (int(r * .24 * a * 16), int(r * .30 * a * b * 16)), 0, 0, 360, (150, 236, 255), -1, cv2.LINE_AA, 4); b > .5 and cv2.circle(P.img, (int((X - r * .07) * 16), int((Y + r * .02) * 16)), int(r * .11 * a * 16), (30, 16, 24), -1, cv2.LINE_AA, 4)
        oxi()

    def balken_(P, t, oxi):
        h = Z["balken"]; ab_ = 1 - ss(h.a, h.a + .45, t); nacht(P, ab_); sterne(P, ab_, 760); lz = ss(h[1] - .1, h[1] + .4, t); P.strahlen(828, 760, 900, (255, 190, 100), 14, .45 * lz, 16); P.halo(828, 700, 620, (255, 190, 90), .5 * ss(h("jede"), h("Finsternis"), t)); L = ((268, 302, .0), (315, 565, .22), (383, 828, .44)); hoch = 450; P.balken(h.a + .18, [q[0] for q in L], ["4:28 min", "5:15 min", "6:23 min"], ["Mexiko", "Libyen", "Ägypten"], y=1030, hoehe=hoch, x0=170, x1=960, breite=160)
        for (w, x, d), j in zip(L, ("2024", "2060", "2027")): y = 1030 - hoch * w / 383 * back((t - h.a - .18 - d) / .8, 1.2) if t > h.a + .18 + d else 2000; P.tag(j, x, 985, 44, "dunkel", h.a + .5 + d); y < 1100 and korona(P, x + 18, y - 190, 40 * back((t - h.a - .5 - d) / .4, 1.8) if t > h.a + .5 + d else 0)
        P.word("REKORD", 375, 262, 150, h("Länger") - .05, None, "gold", .025, "pop"); P.p("pokal", 832, 800 - 22 * abs(sn((t - h[1]) * 5)) * lz, .46, h("Jahrhunderts") - .1, inn="drop", rot=5 * sn(t * 5) * lz); P.burst(828, 440, h("Land"), 40, "confetti", 560, 1.4, 19, g=480); P.tag("total, Höhepunkt über Land", 375, 375, 38, "gruen", h("Höhepunkt") - .05); P.burst(828, 430, h("Finsternis"), 44, "star", 520, 1.2, 17); P.burst(832, 780, h("Jahrhunderts") + .2, 34, "confetti", 420, 1.3, 18, g=480)
        oxi()

    def venus(P, t, oxi):
        h = Z["venus"]; sx, sy, R = 260, 560, 56; ku = h("kühler"); aegypten(P, t, 1., sx, sy, R, zit=ss(ku - .2, ku + .2, t), kn=ss(h.a, h.a + .40, t)); t < h("neben") + .3 and P.wind(720, 1050, 8, 1300, .30 * ss(ku - .3, ku, t) * (1 - ss(h("neben"), h("neben") + .3, t))); f = ss(ku - .35, ku + .55, t); vx, vy = sx + R * 10.6 * cs(-.42), sy + R * 10.6 * sn(-.42); ve = h("Venus"); a = back((t - h("leuchtet") + .1) / .5, 1.6) if t > h("leuchtet") - .1 else 0
        k = P.teil(h.a, h("neben") - .1, None, "links")
        if k: k.p("thermometer", 820, 560, .92, h.a + .1, frame=int(29 + 21 * f)); k.word("KÜHLER", 470, 285, 160, ku - .1, None, "eis", .025, "pop"); k.pfeil(945, 420, 945, 700, 20, (255, 190, 90), .95, h("wird")); k.tag("einige Grad", 470, 415, 46, "blau", ku + .15)
        [P.halo(815 - 120 - 46 * u, 1030 - 26 * u, 20 + 60 * u, (190, 215, 255), .55 * (1 - u) * f) for i in range(3) for u in [((t * .7 + i / 3) % 1)]]      # Atemwolken des Kamels
        if a > 0:
            fl = 1 + .12 * sn(t * 9); P.halo(vx, vy, 105 * a * fl, (225, 235, 255), .8); P.halo(vx, vy, 50 * a, (255, 255, 255), 1); [P.trail([(vx + cs(w) * L * a * fl, vy + sn(w) * L * a * fl), (vx, vy)][::-1][::-1], (255, 250, 240), 8, .9) for w, L in ((0, 60), (pi / 2, 50), (pi, 60), (-pi / 2, 50))]; X, Y, z = P.xy(vx, vy); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(8 * a * 16), (255, 255, 255), -1, cv2.LINE_AA, 4); P.word("VENUS", 730, 500, 140, ve - .12, None, "gold", .03, "pop"); P.burst(vx, vy, h("leuchtet"), 34, "spark", 420, .9, 20)
        q = ss(h("neben") - .1, h("Sonne") + .2, t); q *= 1 - ss(h("leuchtet"), h("leuchtet") + .4, t); q > .02 and P.trail([(lerp(sx + R * 1.5, vx - 60, q * i / 14), lerp(sy - 20, vy + 25, q * i / 14)) for i in range(15)], (200, 180, 120), 6, .65); oxi()

    def warten(P, t, oxi):
        h = Z["warten"]; g = h("Ganz"); e = h("2081"); u = ss(g - .05, e - .1, t); J = int(round(lerp(2027, 2081, u))); lauf = (t - g) * 1.9 if t > g else 0; k = ss(e - .22, e + .16, t); ta = (.5 + lauf) % 1 if t < e - .30 else .5; wi = pi * (1 - ta); x, y = 540 + 620 * cs(wi) * (1 if t < e - .3 else 0), 900 - 380 * sn(wi); x, y = (x, y) if t < e - .3 else (540, 520); R = 100
        ab_ = 1 - ss(h.a, h.a + .45, t); nacht(P, ab_); sterne(P, ab_, 760); k < .95 and P.sonne(x, y, R); ablaeufe.wolken(P, 60 + 900 * (g < t < e - .2), 640, 800, 5, .5); nacht(P, k); sterne(P, k, 760); pn(P, "boden_wiese", 540, 1200, 1.14, k); pn(P, "grossmuenster", 235, 1120, .62, k, True); pn(P, "baum", 960, 1105, .54, k, True); pn(P, "parkbank", 640, 1085, .74, k)
        A, B = g + (e - g) * .34, g + (e - g) * .74
        for nm, t0, t1, s_ in (("maedchen_wave", None, A, .52), ("frau_think", A, B, .58), ("fb_oma_cheer", B, e + .25, .55), ("oma_cheer", e + .25, None, .55)):
            if (t0 is None or t >= t0) and (t1 is None or t < t1): kk = 1 if t0 is None else .75 + .25 * back((t - t0) / .3, 2.4); pn(P, nm, 640, 1168, s_ * kk * 1.06, k * .8, True)
        for q in (A, B, ): P.burst(640, 960, q, 24, "spark", 330, .7, int(q * 7))
        k > .4 and korona(P, 540, 520, R * 1.03, ss(.4, .8, k)); ring_blitz(P, 540, 520, R, .6, math.exp(-((t - e + .02) / .15) ** 2))
        P.word("UND ZÜRICH?", 540, 280, 138, h("Zürich") - .15, g - .2, "cream", .02, "pop"); P.count(str(J), 540, 280, 240, g - .1, None, "gold" if t < e - .1 else "eis"); P.burst(540, 520, e, 44, "spark", 760, 1., 21); P.tag("3. September 2081", 540, 735, 50, "dunkel", e + .18); oxi()

    def ende(P, t, oxi):
        h = Z["ende"]; ab_ = 1 - ss(h.a, h.a + .45, t); nacht(P, ab_); sterne(P, ab_, 760); o1 = h[1]; Q = P.teil(h.a, o1 - .12, None, "links"); br = h("Sonnenfinsternis"); nu = h("nur")
        if Q:
            x, y, R = 800, 420, 120; Q.sonne(x, y, R); neumond(Q, x + .5 * R, y - .28 * R, R * 1.075); Q.p("boden_wiese", 540, 1225, 1.10, None, sh=0); Q.p("warnung", 235, 400, .60, h.a + .05, rot=5 * sn(t * 7));
            s_ = 1 if t < br - .2 else 1 - .56 * ss(br - .2, br + .1, t); q = ss(br - .2, br + .1, t); Q.p("sonnenbrille", lerp(540, 172, q), lerp(700, 640, q), .92 * s_, h("Schau") - .1); Q.p("kreuz", lerp(540, 172, q), lerp(700, 640, q), .72 * s_, nu - .05); Q.tag("Sonnenbrille reicht nicht", 540, 885, 44, "rot", nu + .05, br + .05)
            Q.p("finsternisbrille", 695, 735, .92, br - .05, inn="drop"); Q.p("haken", 960, 610, .46, br + .55); Q.burst(695, 735, br + .25, 40, "confetti", 620, 1.3, 22, g=480)
            for nm, x_, d in (("fb_maedchen_cheer", 340, 0), ("fb_junge_cheer", 560, .12), ("fb_oma_cheer", 780, .24)): Q.p(nm, x_, 1175, .46, h("Schau") - .1 + d, anchor="foot", inn="drop")
        Q = P.teil(o1 - .12, None, "rechts")
        if Q:
            ka = h("Kalender"); x, y, R = 235, 350, 88; Q.sonne(x, y, R); neumond(Q, x + .62 * R, y - .2 * R, R * 1.075); Q.p("boden_wiese", 540, 1235, 1.10, None, sh=0); [Q.p(nm, x_, 1188, .46, None, anchor="foot") for nm, x_ in (("fb_maedchen_cheer", 625), ("fb_junge_cheer", 790), ("fb_oma_cheer", 955))]; Q.strahlen(780, 640, 620, (255, 190, 100), 14, .5 * ss(ka - .3, ka, t), 12)
            e = t - (h("ich") + .05)
            if e > 0: yk = 625 - 900 * (1 - cl(e / .34)) ** 1.5 - 24 * math.exp(-max(0, e - .34) * 6) * abs(sn((e - .34) * 12)) * (e > .34); kalender(Q, 780, yk, .58, "AUGUST", "2", "Montag", 4 + 2 * sn(t * 2), eout((t - ka) / .4) if t > ka else 0)
            Q.burst(780, 625, ka + .05, 60, "confetti", 760, 1.5, 23, g=520); Q.burst(780, 625, ka + .35, 22, "star", 480, 1., 24)
        oxi(); oxibrille(P, ss(o1 - .12, o1 + .18, t) if t > o1 - .12 else 0)

    H_ = Z["hook"]; z = lambda k: Z[k]
    return dict(
        mood="mysterious", counter=None, theme=dict(hook="tag", mond="tag", trick="space", zeit="tag", sichel="tag", total="deep", rekord="tag", balken="dusk", venus="tag", warten="tag", ende="tag"),
        trans=dict(mond="left", trick="left", zeit="left", sichel="down", total="zoom", rekord="left", balken="right", venus="left", warten="right", ende="up"),
        scenes=dict(hook=hook, mond=mond, trick=trick, zeit=zeit, sichel=sichel, total=total, rekord=rekord, balken=balken_, venus=venus, warten=warten, ende=ende),
        cam=[(0, (0, 0, 1.0)), (H_("Nacht") - .3, (0, -10, 1.05), .7), (H_("Auch") - .2, (0, 0, 1.0), .4), (z("mond").a, (0, 0, 1.0), .3), (z("zeit")[1] + .4, (0, -12, 1.045), 1.8), (z("zeit").z - .3, (0, 0, 1.0), .3), (z("sichel").a + .3, (0, 10, 1.05), 3.), (z("total").a - .1, (0, 0, 1.), .3), (z("rekord").a + .2, (0, -8, 1.05), 3.5), (z("balken").a - .1, (0, 0, 1.), .3), (z("balken")[1] - .2, (8, -14, 1.045), 1.5), (z("venus").a - .1, (0, 0, 1.), .3), (z("venus")("neben"), (10, -10, 1.04), 2.), (z("warten").a - .1, (0, 0, 1.), .3)],
        shake=[(H_("2") - .10, 14), (z("mond")("Sonne") + .1, 10), (z("trick")("ganz"), 12), (z("rekord")("lang"), 9), (z("ende")("Sonnenfinsternis") + .25, 11), (z("ende")("Kalender"), 9)], blur=[], warp=[(.05, .5)], flash=[],
        oxi=oxi_plan(V, [(0, "rechts", "wave", "happy", dict(zu=(700, 900))), (H_("Nacht") - .1, None, "shock", "wow", dict(zu=(560, 480))), (H_("Auch"), "links", "shrug", "think", dict(zu=(600, 600))), (H_[1] + .1, "links", "point", "happy", dict(zu=(540, 700))), (H_("2"), None, "hug", "joy", dict(zu=(540, 700), huepf=True)),
                         (z("mond").a + .1, "links", "wave", "happy", dict(zu=(430, 560))), (z("mond")("schiebt"), None, "sideL", "wow", dict(zu=(600, 560))),
                         (z("trick").a, "klein_rechts", "think", "think", dict(zu=(400, 690))), (z("trick")("400"), None, "shock", "wow", dict(zu=(540, 690))), (z("trick")("aber"), "klein_links", "point", "think", dict(zu=(700, 760))), (z("trick")("400", 2), None, "up", "wow", dict(zu=(800, 760))), (z("trick")("ganz") - .1, "klein_links", "hug", "joy", dict(zu=(540, 690), huepf=True)),
                         (z("zeit").a, "links", "thumbs", "happy", dict(zu=(560, 640))), (z("zeit")[1], "klein_links", "point", "happy", dict(zu=(540, 600))), (z("zeit")("mehr"), None, "shock", "wow", dict(zu=(540, 600))),
                         (z("sichel").a, "links", "think", "think", dict(zu=(500, 900))), (z("sichel")("kleine"), None, "point", "joy", dict(zu=(500, 850), huepf=True)),
                         (z("total").a, "klein_links", "point", "wow", dict(zu=(540, 700))), (z("total")("ganz"), None, "shock", "wow", dict(zu=(540, 700))),
                         (z("rekord").a, "links", "up", "wow", dict(zu=(585, 470))),
                         (z("balken").a, "klein_links", "point", "wow", dict(zu=(790, 500))), (z("balken")("Jahrhunderts"), None, "hug", "joy", dict(zu=(400, 600), huepf=True)),
                         (z("venus").a, "links", "hug", "sad", dict(zu=(600, 560))), (z("venus")("leuchtet"), None, "point", "love", dict(zu=(820, 330), huepf=True)),
                         (z("warten").a, "klein_links", "shrug", "think", dict(zu=(640, 800))), (z("warten")("2081"), None, "up", "wow", dict(zu=(540, 520))),
                         (z("ende").a, "klein_links", "hold", "think", dict(zu=(540, 700))), (z("ende")("Sonnenfinsternis"), None, "thumbs", "joy", dict(zu=(610, 700)))],
                     hops=[z("ende")("Kalender")], spins=[]),
        sfx=ton("finsternis2027-3d", dazu=[(.02, "whoosh", .30)]))
