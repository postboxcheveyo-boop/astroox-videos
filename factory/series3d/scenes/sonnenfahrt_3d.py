"""sonnenfahrt-3d: Mit dem Auto zur Sonne. Oxi faehrt im offenen Cabrio mit; Strasse im All, Abfahrtstafel, Etappenleiste oben. Bausteine: scenes/README.md"""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop, W, H
sn, cs, pi = math.sin, math.cos, math.pi

# ------------------------------------------------------------------ Helfer
def poly(P, pts, col, a=1., add=False):      # Vieleck, col = RGB
    q = np.array([P.xy(x, y)[:2] for x, y in pts]); x0, y0 = np.floor(q.min(0)).astype(int) - 2; x1, y1 = np.ceil(q.max(0)).astype(int) + 3; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0: return
    c = tuple(int(v) for v in col[::-1]); r = P.img[y0:y1, x0:x1]; k = ((q - (x0, y0)) * 16).astype(np.int32)
    if a >= .995 and not add: cv2.fillPoly(r, [k], c, cv2.LINE_AA, 4); return
    o = np.zeros_like(r) if add else r.copy(); cv2.fillPoly(o, [k], c, cv2.LINE_AA, 4); r[:] = cv2.addWeighted(o, a, r, 1, 0) if add else cv2.addWeighted(o, a, r, 1 - a, 0)
def tp(P, name, x, y, s, tint=(1, 1, 1), rot=0., frame=None, a=1., fps=30, flip=False, foot=False, phase=0., sh=0.):
    q = prop(name); sp = q["spr"][int((P.t + phase) * fps) % q["n"] if frame is None else int(frame) % q["n"]]; X, Y, z = P.xy(x, y); ay = sp.h * .985 if foot else None
    if sh: S = sp.shadow(); S3.blit(P.img, S, X + 14 * s * z, Y + 26 * s * z, s * z * 4, rot, sh * a, None if ay is None else S.w / 2, None if ay is None else (ay + 60) / 4)
    S3.blit(P.img, sp, X, Y, s * z, rot, a, None, ay, -1 if flip else 1, tint=tint)
def oxi_an(P, x, y, s):      # Oxi genau hier (z. B. im Auto), faehrt mit dem Bild mit; y = Fuesse
    t = P.t; O = P.st.D["oxi"]; fc, tf = "happy", -9
    for a, e in O["face"]:
        if a <= t: fc, tf = e, a
    for h in O.get("hops", []):
        u = (t - h - .06) / .36
        if 0 < u < 1: y -= 4 * u * (1 - u) * 90 * s / .5
    X, Y, z = P.xy(x, y); P.st._oxi_bild(P.img, t, min(P.st.N - 1, int(t * 30)), X, Y, s * z, fc, tf)

class Weg:      # Strasse in den Raum: yh = Fluchtpunkt, z = Tiefe (1 = vorn)
    def __init__(s, xh, yh, xb=540, yb=1560, wb=620, kurve=0., ph=0.): s.__dict__.update(xh=xh, yh=yh, xb=xb, yb=yb, wb=wb, k=kurve, ph=ph)
    def an(s, z): q = 1 / z; return lerp(s.xh, s.xb, q) + s.k * sn(2.3 * (1 - q) * pi + s.ph) * q * (1 - q) * 2.2, s.yh + (s.yb - s.yh) * q, s.wb * q
def strasse(P, w, km, zmax=26., a=1.):
    """km = gefahrene Laenge (treibt die Striche); vorn dunkles Violett, hinten gluehend"""
    n = 34; zs = [1 / lerp(1.42, 1 / zmax, (i / n) ** .8) for i in range(n + 1)]; Q = [w.an(z) for z in zs]
    for (xa, ya, wa), (xb, yb, wb_), z in reversed(list(zip(Q, Q[1:], zs))):
        g = cl((z - 1) / 9) ** .7; rand = (lerp(255, 255, g), lerp(110, 226, g), lerp(190, 150, g)); fl = (lerp(52, 214, g), lerp(40, 120, g), lerp(92, 70, g))
        poly(P, [(xa - wa * 1.22, ya), (xb - wb_ * 1.22, yb), (xb + wb_ * 1.22, yb), (xa + wa * 1.22, ya)], rand, .16 * a, True)
        poly(P, [(xa - wa * 1.05, ya + .5), (xb - wb_ * 1.05, yb - .5), (xb + wb_ * 1.05, yb - .5), (xa + wa * 1.05, ya + .5)], rand, a); poly(P, [(xa - wa, ya + .5), (xb - wb_, yb - .5), (xb + wb_, yb - .5), (xa + wa, ya + .5)], fl, a)
    for i in range(18):      # Mittelstriche kommen entgegen
        z = 1.0 + ((i * 1.25 - km) % 22.5); z2 = z + .62
        if z < .95: continue
        (xa, ya, wa), (xb, yb, wb_) = w.an(z), w.an(z2); poly(P, [(xa - wa * .035, ya), (xb - wb_ * .035, yb), (xb + wb_ * .035, yb), (xa + wa * .035, ya)], (255, 246, 226), a * cl((20 - z) / 6))
def fahrbahn(P, y, km, hell=(66, 50, 116), kante=(255, 120, 190), x0=-60, x1=1140, h=104):
    """Strasse von der Seite: Oberflaeche y .. y+h, darunter leuchtende Kante"""
    poly(P, [(x0, y - 10), (x1, y - 10), (x1, y + h + 46), (x0, y + h + 46)], kante, .10, True); poly(P, [(x0, y), (x1, y), (x1, y + h), (x0, y + h)], hell); poly(P, [(x0, y), (x1, y), (x1, y + 7), (x0, y + 7)], (232, 222, 255)); poly(P, [(x0, y + h - 7), (x1, y + h - 7), (x1, y + h), (x0, y + h)], (232, 222, 255)); poly(P, [(x0, y + h), (x1, y + h), (x1, y + h + 34), (x0, y + h + 34)], tuple(v * .5 for v in hell)); poly(P, [(x0, y + h + 28), (x1, y + h + 28), (x1, y + h + 36), (x0, y + h + 36)], kante)
    for i in range(8): x = x0 - 160 + (i * 190 - km) % 1520; poly(P, [(x + 14, y + h * .46), (x + 104, y + h * .46), (x + 98, y + h * .58), (x + 4, y + h * .58)], (255, 246, 226))
def auto(P, x, y, s, fahrer="frau_hold", oxi=True, v=1., fs=None, hub=0., ox=None):
    """Cabrio mit Fahrerin und Oxi; (x, y) = Mitte, y = Raeder unten; s 1 = 1000 Punkte breit. v = Radtempo"""
    f = None if v else 0; yy = y - 232 * s; u = 232.5 * s; tp(P, "cabrio_h", x, yy, s, frame=f if f is not None else P.t * 30 * v, sh=.30); yo = 3 * s * sn(P.t * 21) if v else 0
    X0, Y0, Z0 = P.xy(x, yy + .46 * u); y0 = int(cl(Y0, 0, H)); unten = P.img[y0:].copy()
    if oxi: ax, ay, as_ = ox or (-.60, .60, .62); oxi_an(P, x + ax * u, yy + ay * u + yo, as_ * s)
    if fahrer: tp(P, fahrer, x + .20 * u, yy + .74 * u + yo - hub, (fs or .92) * s, foot=True, flip=False)
    P.img[y0:] = unten      # Fuesse ragen nicht unter dem Auto hervor
    tp(P, "cabrio_v", x, yy, s, frame=f if f is not None else P.t * 30 * v)
def heck(P, x, yy, s, frau="frau_idle"):      # von hinten: Frau am Steuer links, Oxi rechts
    X0, Y0, Z0 = P.xy(x, yy + 60 * s); tp(P, "heck_h", x, yy, s, sh=.35); y0 = int(cl(Y0, 0, H)); unten = P.img[y0:].copy(); tp(P, frau, x - 88 * s, yy + 72 * s, .74 * s, foot=True); oxi_an(P, x + 78 * s, yy + 84 * s, .56 * s); P.img[y0:] = unten; tp(P, "heck_v", x, yy, s)
def schild(P, x, y, s, zeilen, gross=80):      # blaues Autobahnschild mit Text
    X, Y, z = P.xy(x, y); tp(P, "autobahnschild", x, y, s); n = len(zeilen)
    for i, tx in enumerate(zeilen): S3.label(P.img, tx, X, Y + (-137 + (i - (n - 1) / 2) * gross * 1.18) * s * z, max(8, int(gross * s * z * (1 if i == 0 else .82))), (255, 255, 255), 1., 1.)
def etappe(P, k, wer="auto", von=0., t0=None, stopp=True):
    """Leiste oben: Erde links, Sonne rechts, Mond und Venus an der echten Stelle, k = Anteil der Strecke 0..1"""
    F = getattr(P, "fixed", P); e = 1. if t0 is None else back((P.t - t0) / .4, 1.6)
    if e < .02: return
    y = 176 - 260 * (1 - e); x0, x1 = 178, 896; X = lerp(x0, x1, k); poly(F, [(100 + 40 * cs(a), y + 40 * sn(a)) for a in np.linspace(pi / 2, 1.5 * pi, 14)] + [(980 + 40 * cs(a), y + 40 * sn(a)) for a in np.linspace(-pi / 2, pi / 2, 14)], (14, 9, 32), .80); poly(F, [(x0, y - 5), (x1, y - 5), (x1, y + 5), (x0, y + 5)], (120, 108, 170))
    if stopp: xv = lerp(x0, x1, .277); poly(F, [(xv - 4, y - 15), (xv + 4, y - 15), (xv + 4, y + 15), (xv - 4, y + 15)], (240, 214, 150))
    poly(F, [(x0, y - 5), (X, y - 5), (X, y + 5), (x0, y + 5)], (255, 190, 70)); F.planet("earth", 128, y, 32, lon=P.t * 20); F.halo(944, y, 92, (255, 180, 80), .7); F.planet("sun", 944, y, 34, lon=P.t * 8)
    if wer == "auto": tp(F, "auto", X + 2, y - 13 + 1.5 * sn(P.t * 25), .125)
    elif wer == "parker": F.halo(X, y, 60, (150, 210, 255), .8); tp(F, "parker_glut", X, y, .15, rot=90)
    elif wer == "licht": F.halo(X, y, 80, (255, 226, 140), .9); lichtlein(F, X, y, 17)
def lichtlein(P, x, y, r, mood="joy", a=1.): P.halo(x, y, r * 4.4, (255, 214, 110), .85 * a); P.halo(x, y, r * 2.2, (255, 248, 214), .7 * a); P.planet("kugel_licht", x, y, r) if False else tp(P, "kugel", x, y, 2 * r / prop("kugel")["spr"][0].w * 1.05, tint=(.55, 1.12, 1.45), a=a); r > 14 and P.eyes(x, y, r * 1.16, mood, P.t, (0, 0), a)
def tafel(P, x, y, s, ziffern, titel="ABFAHRT", gold=False, roll=0., t0=None):
    """Abfahrtstafel mit 4 Klappfeldern; roll 0..1 = Ziffern rattern"""
    k = 1. if t0 is None else back((P.t - t0) / .45, 1.6)
    if k < .02: return
    s *= k; q = prop("anzeigetafel")["spr"][0]; b = 980 / q.w; tp(P, "anzeigetafel", x, y, s * b, sh=.35); P.label(titel, x, y - 128 * s, int(74 * s), (255, 214, 120))
    for i, c in enumerate(ziffern):
        X = x + (i - 1.5) * 186 * s; Y = y + 52 * s; w, h = 82 * s, 112 * s; ph = (P.t * 15 + i * .37) % 1 if roll > .02 else 0; poly(P, [(X - w, Y - h), (X + w, Y - h), (X + w, Y + h), (X - w, Y + h)], (44, 38, 74)); poly(P, [(X - w + 5 * s, Y - h + 5 * s), (X + w - 5 * s, Y - h + 5 * s), (X + w - 5 * s, Y + h - 5 * s), (X - w + 5 * s, Y + h - 5 * s)], (24, 19, 46))
        z = c if not roll else str(int(P.t * 15 + i * 3) % 10); P.word(z, X, Y + 4 * s, 190 * s, -9, None, "gold" if gold else "cream", 0, "pop", 1., True, 0., 400, shine=-9)
        if ph: hh = h * abs(cs(ph * pi)); poly(P, [(X - w + 5 * s, Y - (hh if ph < .5 else 0)), (X + w - 5 * s, Y - (hh if ph < .5 else 0)), (X + w - 5 * s, Y + (0 if ph < .5 else hh)), (X - w + 5 * s, Y + (0 if ph < .5 else hh))], (70, 60, 110), .85)
        poly(P, [(X - w, Y - 3 * s), (X + w, Y - 3 * s), (X + w, Y + 3 * s), (X - w, Y + 3 * s)], (10, 7, 24))
def ruhig(P, k=.70):      # unter dem Untertitel sanft abdunkeln
    a = 1150; g = 1 - (1 - k) * np.clip((np.arange(a, H) - a) / 260, 0, 1); z = P.img[a:H]; z[:] = cv2.multiply(z, np.broadcast_to((g * 255).astype(np.uint8)[:, None, None], z.shape), scale=1 / 255)
def schnitt(st):      # Untertitel: «1857» erst zeigen, wenn es gesprochen wird
    for i, c in enumerate(st.cap):
        k = [j for j, w in enumerate(c["w"]) if w[0].startswith("1857")]
        if k and len(c["w"]) > 5: a, b = c["w"][:k[0]], c["w"][k[0]:]; st.cap[i:i + 1] = [dict(w=a, oxi=False, t0=c["t0"], t1=b[0][1]), dict(w=b, oxi=False, t0=b[0][1], t1=c["t1"])]; return
def LKW():      # 300 Tanklaster in Reihen bis zum Horizont, vorn gross; Liste (x, y Raeder, Groesse), die Mitte vorn zuerst
    if "lkw" not in _c:
        A, y, k = [], 1040., 0
        while len(A) < 300:
            s = .38 * .955 ** k; m = max(2, int(1120 / (925 * s))) + (k % 2 == 1 and s > .2); m = 3 if k == 0 else m; A += sorted([(540 + (i - (m - 1) / 2) * 925 * s, y, s) for i in range(m)], key=lambda c: abs(c[0] - 540)); y -= 132 * s; k += 1
        _c["lkw"] = A[:300]
    return list(_c["lkw"])
_c = {}
def tausend(v): return f"{int(v):,}".replace(",", "'")

def direct(V):
    Z = worte(V); T = V.dur

    def hook(P, t, oxi):     # 0.0 - 4.8  Strasse direkt in die Sonne, Cabrio von hinten
        h = Z["hook"]; w = Weg(540, 500, wb=560, kurve=150, ph=.4); los = h("fährst"); P.sonne(540, 365, 205 + 6 * sn(t * 2)); P.eyes(540, 365, 175, "happy" if t < los else "joy", t); strasse(P, w, t * 7.5 + 6 * ss(los, h.z, t))
        zs = ((los + 1.35) - t) * 7 + 1.05      # Schild kommt entgegen
        if .75 < zs < 8 and t > los - .15: x, y, b = w.an(zs); schild(P, x + b * 1.8, y - 430 / zs, 1.15 / zs, ("SONNE", "150 Mio. km"), 112)
        for i in range(4):      # Leitpfosten
            z = 1 + ((i * 5.5 - t * 9) % 22); x, y, b = w.an(z)
            for s in (-1, 1): xx = x + s * b * 1.24; poly(P, [(xx - 13 / z, y - 150 / z), (xx + 13 / z, y - 150 / z), (xx + 13 / z, y), (xx - 13 / z, y)], (248, 244, 255)); poly(P, [(xx - 13 / z, y - 128 / z), (xx + 13 / z, y - 128 / z), (xx + 13 / z, y - 92 / z), (xx - 13 / z, y - 92 / z)], (255, 90, 70))
        z = lerp(1.62, 4.6, ein((t - los) / (h.z - los), 1.6)); x, y, b = w.an(z); s = 1.62 / z * .58; yy = y - 300 * s + 5 * sn(t * 19) * s
        P.halo(x, y - 40 * s, 420 * s, (255, 120, 90), .35); heck(P, x, yy, s, "frau_cheer" if t > los else "frau_idle")
        P.word("170 JAHRE", 540, 610, 205, -.8, los - .1, "gold", .03, "pop"); P.word("ZUR SONNE", 540, 752, 112, h("Jahre") - .1, los - .1, "cream", .02, "pop"); P.word("LOS!", 540, 1030, 230, los + .1, None, "gold", .02, "pop")

    def start(P, t, oxi):     # 4.8 - 17.2
        h = Z["start"]; A = P.teil(h.a, h[1] - .1, None, "links")
        if A:      # Strecke Erde - Sonne mit Kilometerzaehler
            a = h("150") - .1; k = ss(h("Sonne"), h("entfernt") + .3, t); p = lambda q: (lerp(170, 850, q) + 90 * sn(q * pi * 2), lerp(1000, 560, q) - 60 * sn(q * pi)); pts = [p(i / 40) for i in range(41)]
            A.sonne(850, 540, 165); A.eyes(850, 540, 135, "happy", t); A.planet("earth", 170, 1010, 110, lon=t * 14, glow=(110, 170, 255))
            for (x0, y0), (x1, y1), i in zip(pts, pts[1:], range(40)):
                dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); nx, ny = -dy / L * 24, dx / L * 24; an = 1 if i / 40 < k else .25; poly(A, [(x0 - nx * 1.2, y0 - ny * 1.2), (x1 - nx * 1.2, y1 - ny * 1.2), (x1 + nx * 1.2, y1 + ny * 1.2), (x0 + nx * 1.2, y0 + ny * 1.2)], (255, 120, 190), an); poly(A, [(x0 - nx, y0 - ny), (x1 - nx, y1 - ny), (x1 + nx, y1 + ny), (x0 + nx, y0 + ny)], (58, 44, 104), an)
                if i % 2: poly(A, [(x0 - nx * .1, y0 - ny * .1), (x1 - nx * .1, y1 - ny * .1), (x1 + nx * .1, y1 + ny * .1), (x0 + nx * .1, y0 + ny * .1)], (255, 246, 226), an)
            x, y = p(cl(k * .97)); A.halo(x, y, 90, (255, 214, 120), .8); tp(A, "auto", x, y - 28, .30, rot=-34)
            if t > a: A.fixed.word(tausend(150e6 * ss(a, h("Millionen") + .5, t)) + " km", 540, 250, 118, a, h[1] - .35, "gold", 0, "pop", 1., True, 0., 960)
        B = P.teil(h[1] - .1, h[2] - .1, "rechts", "oben")
        if B:      # Seitenansicht mit Tacho, Rastplaetze fliegen vorbei
            km = t * 900; hd = h("Ohne"); B.halo(900, 420, 420, (255, 170, 80), .35)
            tc = 1 - ss(hd - .25, hd + .1, t); 
            if tc > .02: s = .66 * tc; tp(B, "tacho", 540, 485, s, sh=.4); v = 100 * eout((t - h("fährst")) / .9, 3) + 1.4 * sn(t * 17); tp(B, "tacho_nadel", 540, 485, s, rot=-135 + 270 * v / 240); B.word(str(int(min(100, v + 1.4))), 540, 607, 110 * tc, h("100") - .1, None, "gold", 0, "pop", 1., True); B.label("km/h", 540, 673, int(42 * tc), (255, 255, 255))
            for i, tx in enumerate(("WC", "KAFFEE", "MOTEL")):
                t0 = hd - .05 + i * .52; e = (t - t0) / 1.05
                if 0 < e < 1.1: x = lerp(1420, -420, e); schild(B, x, 660, .60, (tx,), 170)
            fahrbahn(B, 1010, km); auto(B, 540, 1098, .74)
            if t > hd - .1: B.word("KEIN HALT!", 540, 345, 150, h("einzigen") - .1, None, "rot", .03, "pop")
        C_ = P.teil(h[2] - .1, None, "unten", "links")
        if C_:     # die offene Frage: Abfahrtstafel rattert, bleibt auf ????
            r = 1 - ss(h("anzukommen") - .1, h("anzukommen"), t); C_.halo(540, 560, 620, (150, 110, 255), .4); tafel(C_, 540, 490, .88, "????", roll=1. if r > .5 else 0., t0=h[2] - .05); r < .5 and C_.burst(540, 600, h("anzukommen"), 30, "star", 480, .8); fahrbahn(C_, 1050, t * 500); auto(C_, 560, 1138, .58)
            C_.tag("Lösung am Schluss", 540, 772, 54, "orange", h("heute"), None, 2 * sn(t * 3))
        etappe(P, 0., t0=h[1] - .2)

    def mond(P, t, oxi):     # 17.2 - 21.9
        h = Z["mond"]; ox = h[1] - .25; A = P.teil(h.a, ox, None, "zoom")
        if A:
            k = (t - h.a) / (ox - h.a); A.planet("earth", lerp(210, 90, k), 560, lerp(150, 96, k), lon=t * 10, glow=(110, 170, 255)); xm = lerp(1240, 520, eout(k * 1.0, 1.6)); A.halo(xm, 700, 420, (200, 210, 255), .35); A.planet("moon", xm, 690, 250, lon=t * 5); t > h("Mond") and A.eyes(xm + 20, 610, 150, "happy", t); n = min(5, 1 + int(max(0, t - h("5") + .1) / .13))
            fahrbahn(A, 1010, t * 900); auto(A, 540, 1098, .70, "frau_hold")
            if t > h("5") - .15:
                for i in range(n): u = t - (h("5") + .13 * i); u > 0 and tp(A, "kalenderblatt_leer", 250 + i * 130 - 120 * u, 470 - 20 * (i % 2) + 60 * u * u, .30, rot=20 * i - 60 * u, a=cl(1.4 - u)); 0 < u < .9 and S3.label(A.img, str(i + 1), *A.xy(250 + i * 130 - 120 * u, 470 - 20 * (i % 2) + 60 * u * u)[:2], 60, (70, 40, 90))
                A.word(f"{n} MONATE", 540, 330, 170, h("5") - .1, None, "gold", 0, "pop", 1., True)
            A.tag("MOND", xm + 270, 545, 58, "blau", h("Mond") - .1)
        B = P.teil(ox, None, "zoom", None)
        if B: nah(B, t, "frau_shock" if t > h("da") - .05 else "frau_hold", (90, 60, 160)); B.blase("Nein.", 800, 560, 92, h("da") + .02)
        etappe(P, .0026 * ss(h.a, h("Mond"), t))
    def nah(P, t, fahrer, kante):      # Nahaufnahme im Auto
        P.halo(850, 420, 520, (255, 170, 80), .4); fahrbahn(P, 1090, t * 1300, kante=(255, 120, 190)); auto(P, 520, 1230, 1.22, fahrer, ox=(-.62, .66, .74))

    def venus(P, t, oxi):     # 21.9 - 26.5  Alter laeuft mit
        h = Z["venus"]; t1 = h("65"); k = ss(h("18") + .4, t1, t); alt = 18 + 47 * k; xv = lerp(1500, 850, ss(h("los"), h("Venus") + .3, t)); P.planet("earth", lerp(160, -260, ss(h("18"), h("Venus"), t)), 560, 130, lon=t * 12, glow=(110, 170, 255)); P.halo(xv, 560, 420, (255, 200, 110), .45); P.planet("venus", xv, 560, 235, lon=t * 7); t > h("Venus") and P.eyes(xv, 560, 190, "wow" if t > t1 else "happy", t, (-1, .5)); P.burst(555, 800, t1 - .02, 22, "star", 330, .8); P.tag("VENUS", xv, 846, 58, "orange", h("Venus") + .05)
        fahrbahn(P, 1010, t * 1000); neu = t > t1 - .02; f = "frau_hold" if t < t1 - .02 else "oma_shock"; auto(P, 500, 1098, .78, f, fs=.92 + (.14 * math.exp(-(t - t1) * 5) if neu else 0)); 
        P.word(str(int(round(alt))), 370, 430, 300 + 60 * (math.exp(-(t - t1) * 4) if neu else 0), h("18") - .1, None, "gold", 0, "pop", 1., True); P.word("JAHRE ALT", 370, 610, 80, h("18") + .1, None, "cream", .02, "pop"); etappe(P, lerp(.0026, .277, k))

    def benzin(P, t, oxi):     # 26.5 - 32.7
        h = Z["benzin"]; r = h("Rund") - .1; A = P.teil(h.a, r, None, "links"); a, b = h("schluckt"), h("Liter")
        if A:      # Zapfsaeule rattert
            q = ss(a - .3, b, t) ; v = 10e6 * ein(q, 2) if q < 1 else 10e6; wk = 1.2 * sn(t * 38) * (a < t < b); A.halo(300, 640, 460, (255, 150, 70), .4); A.p("zapfsaeule", 270, 728, .88, h.a - .3, rot=wk, sh=.4); X, Y, z = A.xy(242, 657)
            S3.label(A.img, tausend(v), X, Y - 12, 38, (120, 255, 170)); S3.label(A.img, "LITER", X, Y + 26, 24, (120, 255, 170)); fahrbahn(A, 1070, 0); auto(A, 735, 1150, .62, "oma_hold", v=0)
            c = lambda u: (lerp(352, 492, u) + 60 * sn(u * pi), lerp(760, 1010, u) + 150 * sn(u * pi) * u); pt = np.int32([[v_ * 16 for v_ in A.xy(*c(k_ / 24))[:2]] for k_ in range(25)]); cv2.polylines(A.img, [pt], False, (30, 20, 24), 26, cv2.LINE_AA, 4); cv2.polylines(A.img, [pt - 48], False, (86, 66, 74), 7, cv2.LINE_AA, 4)      # Schlauch bis zum Tank am Heck
            for i in range(5):
                x, y = c((t * 1.3 + i / 5) % 1); a < t < b + .2 and (A.halo(x, y, 46, (255, 170, 60), .7), tp(A, "kugel", x, y, 30 / prop("kugel")["spr"][0].w, tint=(.25, .72, 1.25)))
            A.word("10 MIO. LITER", 560, 290, 128, b - .05, None, "gold", .015, "pop", maxw=820)
        B = P.teil(r, None, "rechts", None)
        if B:      # ein Tanklaster, dann zieht die Kamera auf: 300
            ta, tb = h("300"), h("Tanklaster") + .05; q = ss(ta - .05, tb, t); n = int(1.01 + 299 * q ** 1.6); g = lerp(2.0, 1, ss(0, .55, q)); L = LKW(); L[0] = (540, 1040, .38)
            for x, y, s in sorted(L[:n], key=lambda c: c[1]): tp(B, "tanklaster", 540 + (x - 540) * g + 14 * s * sn(t * 5 + x), 1040 + (y - 1040) * g - 150 * (g - 1) - 164 * s * g, s * g, frame=int(t * 30 + x))
            B.fixed.tag(f"{n} Tanklaster", 540, 1125, 80, "orange", ta - .1)

    def pausen(P, t, oxi):     # 32.7 - 41.5
        h = Z["pausen"]; A = P.teil(h.a, h[1] - .1, None, "oben"); ox = h[2] - .25
        if A:      # Motel auf dem Asteroiden, dann tanken, Jahre springen auf 500
            sh_, tk = h("Schlafen"), h("Tanken"); A.halo(540, 640, 560, (110, 90, 220), .4); y = 745 + 10 * sn(t * 1.6); tp(A, "rasthof", 560, y, .76); q = h("500") - .1
            auto(A, 320, y + 292, .37, "oma_hold", v=0); A.p("zapfsaeule", 810, y + 150, .38, tk - .1, sh=.3)
            for i in range(4): u = ((t - sh_) * .55 + i / 4) % 1; t > sh_ and A.word("Z", 270 + 60 * u + 20 * sn(u * 9), y + 60 - 230 * u, 40 + 50 * u, -9, None, "eis", 0, "pop", shine=-9)
            v = lerp(170, 500, ss(q, q + .55, t)); A.word(f"{int(v)} JAHRE", 540, 290, 190, h("wären") - .15, None, "gold" if t < q + .5 else "rot", 0, "pop", 1., True); A.tag("bei 8 Stunden Fahrt pro Tag", 540, 1140, 50, "blau", h("wären"))
        B = P.teil(h[1] - .1, ox, "links", "zoom")
        if B:      # Lenkrad wandert von Generation zu Generation
            a, b = h("rund"), h("Generationen") + .35; q = 1 + 19 * cl((t - a) / (b - a)); dx = 250; m = int(q); u = q - m; F = [f"{x}_hold" for x in ("mann", "forscherin", "junge", "bauer", "maedchen", "pilot", "reporterin", "galilei", "aerztin", "professor", "oma", "chef", "ingenieurin", "richter", "ingenieur", "polizist", "praesident", "sportler", "koenig", "astronautin")]
            fahrbahn(B, 960, q * dx, h=90)
            for i in range(max(1, m - 3), min(20, m + 4) + 1): x = 540 + (i - q) * dx; hop = 46 * sn(pi * u) if i in (m, m + 1) and q < 20 else 0; tp(B, F[i - 1], x, 1030 - hop * .5, .92, foot=True, sh=.35)
            x = 540 + (m - q) * dx + dx * ss(0, 1, u); tp(B, "lenkrad", x, 862 - 26 * sn(pi * u), .20, rot=360 * u); B.fixed.word(str(int(q + .02)), 540, 325, 280, h("rund") - .1, None, "gold", 0, "pop", 1., True); B.fixed.tag("Generationen am Steuer", 540, 500, 56, "lila", h("Generationen") - .1)
        C_ = P.teil(ox, None, "zoom", None)
        if C_: nah(C_, t, "astronautin_shock" if t > h("jetzt") else "astronautin_hold", 0); C_.blase("NEIN!", 800, 560, 100, h("da", 2) + .12)

    def sonde(P, t, oxi):     # 41.5 - 51.8
        h = Z["sonde"]; A = P.teil(h.a, h[1] - .1, None, "rechts"); ox = h[2] - .2
        if A:      # Parker vor der Sonne, Tempo laeuft hoch
            k = eout((t - h("Parker") + .5) / 1.0, 3); A.sonne(930, 420, 250); x, y = lerp(-300, 480, k) + 14 * sn(t * 2.1), lerp(1300, 810, k) + 12 * sn(t * 2.7); wi = 42
            for i in range(9): u = (t * 2.6 + i * .31) % 1; q = 180 + 620 * u; d = (i - 4) * 46; X0 = x - q * sn(rad_(wi)) + d * cs(rad_(wi)); Y0 = y + q * cs(rad_(wi)) + d * sn(rad_(wi)); L = 150; A.trail([(X0, Y0), (X0 - L * sn(rad_(wi)), Y0 + L * cs(rad_(wi)))], (150, 200, 255), 7, .75 * (1 - u))
            A.halo(x, y, 330, (255, 150, 80), .4); tp(A, "parker_glut", x, y, 1.02, rot=wi + 2 * sn(t * 3)); A.word("PARKER", 350, 330, 150, h("Parker") - .1, h("schnellste") - .1, "cream", .03, "pop")
            a = h("schnellste"); t > a - .1 and A.fixed.word(tausend(692000 * ss(a, h("Menschen") + .2, t)), 340, 330, 180, a - .05, None, "gold", 0, "pop", 1., True, 0., 580); A.tag("km/h", 200, 450, 60, "orange", a + .1); A.stempel("REKORD!", 730, 1040, h("gebaut"), None, "gruen", 90, -8)
        B = P.teil(h[1] - .1, ox, "links", "links")
        if B:      # Ueberholt: Strasse zur Sonne, Auto kriecht, Parker schiesst vorbei
            w = Weg(540, 530, wb=520, kurve=-130, ph=.2); B.sonne(540, 395, 205); B.eyes(540, 395, 172, "wow" if t > h("Spitzentempo") else "happy", t); strasse(B, w, t * 2.2); z = 1.75; x, y, b_ = w.an(z); s = .54; yy = y - 300 * s; heck(B, x - 90, yy, s, "frau_shock" if t > h("Spitzentempo") else "frau_idle"); u = (t - h("Spitzentempo") + .25) / 1.5
            if 0 < u < 1: z = lerp(.8, 14, ein(u, 2)); x, y, b_ = w.an(max(.8, z)); x += 300 / z + 800 * (1 - ss(0, .16, u)); y -= 330 / z - 260 * (1 - ss(0, .16, u)); B.trail([(x, y), (lerp(x, 980, .5), lerp(y, 1300, .5)), (980, 1300)], (150, 210, 255), 26 / z + 5, .7); B.halo(x, y, 380 / z, (255, 170, 90), .7); tp(B, "parker_glut", x, y, 1.05 / z, rot=6)
            u >= 1 and B.burst(540, 395, h("Spitzentempo") + 1.25, 34, "star", 420, .9); d = min(9, 1 + int(max(0, t - h("9") + .12) / .05)); B.word(f"{d} TAGE", 540, 655, 175, h("9") - .12, None, "gold", 0, "pop", 1., True)
        C_ = P.teil(ox, None, "rechts", None)
        if C_:     # Oxi steht als Anhalter am Strassenrand
            fahrbahn(C_, 1040, t * 240); C_.halo(840, 420, 480, (255, 170, 80), .4); C_.p("koffer", 790, 1075, .44, ox + .1, anchor="foot", inn="drop"); schild(C_, 790, 760, .60, ("ZUR SONNE", "per Anhalter"), 104); u = (t - h("steig") - .1) / .85
            oxi_an(C_, 330, 1130, .80)
            if 0 < u < 1: x, y = lerp(1300, -300, u), 345 + 40 * u; C_.trail([(x, y), (x + 500, y - 40)], (150, 210, 255), 26, .8); C_.halo(x, y, 260, (255, 170, 90), .6); tp(C_, "parker_glut", x, y, .62, rot=-82)
        k = ss(h("Spitzentempo") - .1, h("dort"), t); etappe(P, k, "parker" if t > h.a + .1 else "auto", stopp=False)

    def licht(P, t, oxi):     # 51.8 - 60.1
        h = Z["licht"]; A = P.teil(h.a, h[1] - .1, None, "links"); a, b = h("Nur") - .1, h("Sekunden") + .3; k = cl((t - a) / (b - a))
        if A:      # ein Lichtteilchen reist von der Sonne zur Erde, Stoppuhr laeuft
            A.sonne(250, 420, 215); A.eyes(250, 420, 175, "joy", t); A.planet("earth", 850, 1010, 130, lon=t * 14, glow=(110, 170, 255)); A.eyes(850, 1010, 105, "wow" if k >= 1 else "happy", t, (-1.2, -.6)); p = lambda q: (lerp(330, 730, q), lerp(570, 960, q) + 34 * sn(q * pi * 2)); x, y = p(k); S = [p(k * i / 14) for i in range(15)]; k > .02 and A.trail(S, (120, 214, 255), 16, .8); t > h("Licht") - .3 and lichtlein(A, x, y, 52 * back((t - h("Licht") + .3) / .35))
            sek = int(500 * k); A.p("stoppuhr", 800, 400, .52, a - .15, frame=int((sek % 60) / 60 * prop("stoppuhr")["n"]), sh=.4); t > a and A.word(f"{sek // 60}:{sek % 60:02d}", 800, 610, 165, a, None, "gold", 0, "pop", 1., True); A.tag("Minuten", 800, 715, 44, "orange", a + .1); k >= 1 and A.burst(800, 950, b, 10, "star", 230, .9)
            if t > h("Licht") - .3 and t < a + .1: A.word("UND DAS LICHT?", 540, 790, 130, h("Licht") - .3, a, "cream", .015, "pop")
        B = P.teil(h[1] - .1, None, "rechts", None)
        if B:      # Strand: jedes Lichtteilchen ist 8 Minuten alt
            for k_ in range(24): u = k_ / 24; poly(B, [(-200, -60 + 44 * k_), (1280, -60 + 44 * k_), (1280, -14 + 44 * k_), (-200, -14 + 44 * k_)], (lerp(64, 176, u), lerp(140, 222, u), lerp(222, 250, u)))
            B.sonne(200, 390, 130); tp(B, "strand", 540, 1370, 1.0); tp(B, "sonnenschirm", 850, 800, .95, sh=.2); tp(B, "liegestuhl", 520, 960, .95, sh=.35); tp(B, "frau_idle" if t < h("gerade") else "frau_cheer", 650, 1030, .84, foot=True, rot=-52); n = 8; g8 = h("8", 2) - .1
            for i in range(n): u = ((t - h[1]) * .62 + i / n) % 1; lichtlein(B, lerp(250, 380, u) + 10 * sn(i * 2), lerp(480, 800, u), 12 + 5 * u, a=cl(u * 6) * cl((1 - u) * 8))
            e = back((t - h("gerade") + .1) / .4)
            if e > .02: u = ss(h("gerade") - .1, h("siehst") + .5, t); x, yy = lerp(250, 335, u), lerp(480, 690, u) + 10 * sn(t * 3); lichtlein(B, x, yy, 74 * e, "wow" if t > g8 else "joy"); t > g8 and B.burst(x, yy, g8, 24, "confetti", 380, 1.0); B.tag("8 Minuten alt", 680, 440, 82, "orange", g8, None, 2 * sn(t * 3))
            ruhig(B); oxi()
        etappe(P, 1 - k if t < h[1] - .1 else 0., "licht", stopp=False)

    def ende(P, t, oxi):     # 60.1 - 69.9
        h = Z["ende"]; A = P.teil(h.a, h[1] - .1, None, "links"); r0, r1 = h("Du", 2) - .1, h("1857") + .12
        schnitt(P.st)
        if A:      # Tafel vom Anfang rattert zurueck und bleibt auf 1857 stehen; Auto wird zur Kutsche
            roll = r0 < t < r1; A.halo(540, 560, 640, (255, 190, 90), .28); A.burst(540, 560, r1, 44, "star", 700, 1.); tafel(A, 540, 540, .92, "????" if t < r0 else "1857", gold=t >= r1, roll=1. if roll else 0.); po = h("losfahren") + .25; fahrbahn(A, 1010, t * 700 if t < po else po * 700 + (t - po) * 260)
            if t < po: auto(A, 540, 1098, .66, "frau_hold" if t < r1 else "frau_shock")
            else: A.p("pferdekutsche", 560, 948, .74, po, sh=.35, fps=30); A.burst(540, 900, po, 60, "spark", 560, .8)
        B = P.teil(h[1] - .1, None, "rechts", None)
        if B:      # 1857 Kutsche, 30 Jahre spaeter erst der Motorwagen
            m = e = h("30") - .1; B.word("30 JAHRE ZU FRÜH!", 540, 300, 116, e, None, "gold", .02, "pop"); fahrbahn(B, 640, t * 260, h=60); tp(B, "pferdekutsche", 390 + 8 * sn(t * 2), 548, .60, sh=.3); B.tag("1857", 880, 460, 88, "blau", h[1]); fahrbahn(B, 1066, t * 420, kante=(255, 190, 90), h=70)
            if t > m:      # Motorwagen tuckert herein, kleine Rauchwolken
                x = lerp(1500, 725, eout((t - m) / .8, 3)) + 10 * sn(t * 1.7)
                for i in range(4): u = (t * 1.1 + i / 4) % 1; tp(B, "wolke", x - 230 - 150 * u, 960 - 120 * u, (.05 + .12 * u), a=.7 * (1 - u))
                tp(B, "motorwagen", x, 994, .50, sh=.3); B.tag("1886: erstes Auto", 765, 800, 54, "orange", m + .5)
            oxi_an(B, 215, 1150, .47); w_ = h("sein") - .2
            if t > w_: B.p("lenkrad", 226, 992, .24, w_, rot=26 * sn(t * 6), sh=.3); B.word("?", 385, 800, 150, h("erfand") + .1, None, "cream", 0, "pop")
    rad_ = math.radians
    zi = lambda t: Z[t]
    return dict(
        mood="upbeat", counter=None, theme=dict(hook="dusk", start="space", mond="deep", venus="rose", benzin="teal", pausen="space", sonde="gold", licht="cold", ende="dusk"), trans=dict(start="zoom", mond="left", venus="left", benzin="right", pausen="up", sonde="left", licht="down", ende="left"),
        scenes=dict(hook=hook, start=start, mond=mond, venus=venus, benzin=benzin, pausen=pausen, sonde=sonde, licht=licht, ende=ende),
        cam=[(0, (0, 0, 1.0))], shake=[(Z["benzin"]("Tanklaster"), 14), (Z["venus"]("65"), 14), (Z["ende"]("losfahren") + .25, 16)], blur=[], warp=[(.05, 1.8), (Z["sonde"]("Spitzentempo") - .2, 1.6)], flash=[(Z["ende"]("losfahren") + .22, .5)],
        oxi=oxi_plan(V, [(0., "mitte", "wave", "joy"), (Z["hook"]("Auto"), None, "up", "wow"),
                         (Z["start"].a, "mitte", "down", "happy", dict(zu=(900, 500))), (Z["start"][1], None, "up", "joy", dict(zu=(900, 700))), (Z["start"]("Ohne"), None, "shock", "wow", dict(zu=(900, 700))), (Z["start"]("einzigen"), None, "sad", "sad", dict(zu=(700, 800))), (Z["start"][2], None, "think", "think", dict(zu=(560, 500))), (Z["start"]("anzukommen"), None, "shrug", "wow"),
                         (Z["mond"].a, "mitte", "point", "wow", dict(zu=(900, 640))), (Z["mond"][1] - .1, "mitte", "talk", "joy", dict(huepf=True, zu=(700, 700))), (Z["mond"].z - .55, None, "sad", "meh"),
                         (Z["venus"].a, "mitte", "down", "happy", dict(zu=(900, 600))), (Z["venus"]("65") - .1, None, "shock", "wow", dict(zu=(900, 700))),
                         (Z["benzin"].a, "mitte", "shock", "wow", dict(zu=(100, 700))), (Z["pausen"].a, "mitte", "think", "meh"), (Z["pausen"][2] - .1, "mitte", "talk", "wow", dict(huepf=True, zu=(700, 700))), (Z["pausen"].z - .5, None, "sad", "sad"),
                         (Z["sonde"].a, "mitte", "down", "wow"), (Z["sonde"][1], None, "wave", "wow"), (Z["sonde"][2] - .15, (380, 1130, .80), "thumbs", "joy", dict(huepf=True, zu=(900, 500))), (Z["sonde"]("steig"), None, "up", "wow", dict(zu=(700, 400))),
                         (Z["licht"].a, (930, 1165, .46), "point", "wow", dict(zu=(300, 700))), (Z["licht"][1], (900, 1165, .50), "pointL", "joy", dict(zu=(330, 640))), (Z["licht"]("8", 2), None, "wave", "wow", dict(zu=(330, 640))),
                         (Z["ende"].a, "links", "up", "think", dict(zu=(540, 500))), (Z["ende"]("losfahren"), None, "shock", "wow"), (Z["ende"][1], (215, 1150, .47), "shock", "wow", dict(zu=(600, 600))), (Z["ende"]("sein") - .2, None, "hold", "meh", dict(zu=(700, 900)))],
                     hops=[Z["sonde"]("Halt") + .2, Z["ende"].z - 1.2]),
        sfx=ton("sonnenfahrt-3d", dazu=[(.02, "whoosh", .30)]))
