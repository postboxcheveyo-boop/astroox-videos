"""sonne-flug-3d: Die Erde als Zug ohne Bremse. Wo ist die Endstation? (2.1.2027, Umbau von sonne-flug)
Zum Wiederverwenden: erdzug() Erde auf dem Eisenbahnwagen · tafel() Klappentafel wie am Bahnhof · gleisring() Schienenkreis · sausen() Fahrtwind im All · abteil() Zugabteil mit offenem Fenster · sternbild() · traum() Gedankenwolke."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, W, H
from gewicht_3d import tp, himmel, ruhig, nachhall, linie, flirren, schnuppe, sterne
from sonnenfahrt_3d import oxi_an, poly
from sonne_820_3d import kurve, ell, leer, mix
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
GOLD, EIS, ROT, GRUEN = (255, 206, 92), (150, 200, 255), (255, 84, 70), (110, 240, 140)
RZ = np.random.default_rng(3).uniform(0, 1, (60, 5))

# ------------------------------------------------------------------ Helfer
import face as _F      # «sad» beim Sprechen: Sorgen-Brauen und Mund nach unten statt Lachmund (nur in diesem Video)
_alt_tex = _F.face_texture
def _sorge(expr="happy", mouth=0., blink=0., look=(0., 0.)):
    if expr != "sad" or mouth <= .18: return _alt_tex(expr, mouth, blink, look)
    m = _alt_tex("sad", 0., blink, look); TH, TW = m.shape; m[int(.60 * TH):] = 0; mx, my = .5 * TW, .62 * TH; o = min(1., mouth); w, d = 30 + 12 * o, 14 + 40 * o; p = [(mx - w * cs(pi * k / 24), my + 52 - d * sn(pi * k / 24)) for k in range(25)]; cv2.fillPoly(m, [np.int32(np.array(p) * 4)], 255, cv2.LINE_AA, 2)
    for cx, q in ((.293 * TW, 1), (.707 * TW, -1)): cv2.line(m, (int((cx - 30) * 4), int((.43 * TH - 50 + 9 * q) * 4)), (int((cx + 30) * 4), int((.43 * TH - 50 - 9 * q) * 4)), 255, 9, cv2.LINE_AA, 2)
    return m
_F.face_texture = _sorge
def sausen(P, wi=0., v=1., a=.6, n=34, col=(190, 215, 255), y0=-80, y1=1500):
    """Fahrtwind: Striche ziehen der Fahrt entgegen; wi = Fahrtrichtung in Grad (0 = nach rechts, positiv = hinauf)"""
    if a < .02: return
    c, s = cs(rad(wi)), -sn(rad(wi)); ov = np.zeros_like(P.img)
    for x, y, q, l, w in RZ[:n]:
        u = 1500 - (x * 1900 + P.t * v * (900 + 1500 * q)) % 1900 - 200; yy = lerp(y0, y1, y); L = (90 + 260 * l) * min(1.6, v); X, Y, _ = P.xy(540 + (u - 540) * c - (yy - 760) * s * .6, yy + (u - 540) * s); cv2.line(ov, (int(X * 8), int(Y * 8)), (int((X - L * c) * 8), int((Y - L * s) * 8)), tuple(int(k * (.35 + .65 * q) * a) for k in col[::-1]), 2 + int(4 * q * w), cv2.LINE_AA, 3)
    cv2.add(P.img, ov, P.img)
def erdkugel(P, x, y, R, mood=None, hell=1., look=(0, 0), lon=None, rot=0.):
    P.halo(x, y, R * 1.6, (90, 160, 255), .25 + .25 * hell); P.planet("earth", x, y, R, lon=P.t * 7 + 200 if lon is None else lon, sun=(-45, 24))
    if hell < .98: X, Y, z = P.xy(x, y); ov = P.img.copy(); cv2.circle(ov, (int(X * 16), int(Y * 16)), int(R * 1.01 * z * 16), (60, 32, 18), -1, cv2.LINE_AA, 4); cv2.addWeighted(ov, .60 * (1 - hell), P.img, 1 - .60 * (1 - hell), 0, P.img); kurve(P, ell(x, y, R * .985, R * .985), (110, 160, 255), 4, .6 * (1 - hell), .4)
    if mood: P.eyes(x, y, R, mood, P.t, look)
def erdzug(P, x, y, R, rot=0., mood="wow", v=1., hell=1., look=(6, 0), lampe=1., vorn=None):
    """x, y = Mitte der Erde, R = ihr Radius; rot in Grad (positiv = Nase hinauf); vorn(px, py) -> Bildpunkt auf dem Wagen (Einheit R) zum Anhaengen"""
    s = R / 452.; a = rad(rot); o = lambda u, w: (x + R * (u * cs(a) + w * sn(a)), y + R * (w * cs(a) - u * sn(a)))      # u nach rechts, w nach unten, mitgedreht
    erdkugel(P, x, y, R, mood, hell, look); wx, wy = o(0, 1.068); tp(P, "erdwagen", wx, wy, s, (1, 1, 1) if hell > .9 else (.75, .68, .68), rot * DREH, frame=P.t * 30 * v, sh=.0)
    if lampe: lx, ly = o(1.12, .90); P.halo(lx, ly, R * .34, (255, 236, 160), .8 * lampe)
    return o
DREH = -1      # Drehsinn von S3.blit
_glyph = {}
def zeichen(c, h):      # ein Buchstabe als weisse Maske
    if (c, h) not in _glyph:
        from PIL import Image, ImageDraw
        im = Image.new("L", (h, h)); ImageDraw.Draw(im).text((h / 2, h * .52), c, 255, S3.F(int(h * .84)), anchor="mm"); _glyph[c, h] = np.asarray(im)
    return _glyph[c, h]
ALPHA = "AKMSTERNBODLZUIH"
def klappen(P, x, y, txt, t0, cw=58, ch=84, col=(255, 246, 226), vor=None, n=None):
    """Zeile der Klappentafel, x = linker Rand. Vor t0 steht vor (oder leer), ab t0 rattern die Klappen Buchstabe fuer Buchstabe zu txt"""
    n = n or len(txt); txt = txt.ljust(n); vor = (vor or "").ljust(n); t = P.t
    for i in range(n):
        e = (t - t0 - .032 * i) / .36; e = 1. if txt[i] == vor[i] == " " else e; c = vor[i] if e < 0 else txt[i] if e >= 1 else ALPHA[int(t * 24 + i * 5) % len(ALPHA)]; k = 1. if e < 0 or e >= 1 else .35 + .65 * abs(cs(t * 38 + i)); X0, Y0, z = P.xy(x + i * cw + 2, y - ch / 2); w, h = int((cw - 5) * z), int(ch * z)
        poly(P, [(x + i * cw + 2, y - ch / 2), (x + i * cw + cw - 3, y - ch / 2), (x + i * cw + cw - 3, y + ch / 2), (x + i * cw + 2, y + ch / 2)], (44, 50, 78)); poly(P, [(x + i * cw + 2, y), (x + i * cw + cw - 3, y), (x + i * cw + cw - 3, y + ch / 2), (x + i * cw + 2, y + ch / 2)], (34, 39, 62))
        if c != " " and w > 6:
            g = zeichen(c, int(min(ch * .92, cw * 1.22))); gw = max(2, int(g.shape[1] * z)); gh = max(2, int(g.shape[0] * z * k)); g = cv2.resize(g, (gw, gh), interpolation=cv2.INTER_AREA); cx, cy = int(X0 + w / 2 - gw / 2), int(Y0 + h / 2 - gh / 2); x0, y0, x1, y1 = max(0, cx), max(0, cy), min(W, cx + gw), min(H, cy + gh)
            if x1 > x0 and y1 > y0: m = g[y0 - cy:y1 - cy, x0 - cx:x1 - cx, None].astype(np.float32) / 255; r = P.img[y0:y1, x0:x1]; r[:] = (r * (1 - m) + np.array(col[::-1], np.float32) * m).astype(np.uint8)
        poly(P, [(x + i * cw + 1, y - 1), (x + i * cw + cw - 2, y - 1), (x + i * cw + cw - 2, y + 1), (x + i * cw + 1, y + 1)], (10, 12, 24))
def tafel(P, x, y, s, zeilen, rot=0.):
    """Abfahrtstafel; zeilen = [(titel, text, t0, farbe, vorher), ...] (2 oder 3)"""
    tp(P, "abfahrtstafel", x, y, s, sh=.4); f = s * 269; n = len(zeilen); hh = 2.50 * f / n
    for i, (ti, tx, t0, col, vor) in enumerate(zeilen):
        yy = y + (.45 - 1.25) * f + hh * (i + .5) + .0 * f; yy += .0; P.label(ti, x - 2.18 * f + S3.F(int(.20 * f)).getlength(ti) / 2, yy - .30 * hh, int(.20 * f), (255, 206, 92)); nn = 12; klappen(P, x - 2.20 * f, yy + .14 * hh, tx, t0, 4.40 * f / nn, .54 * hh, col, vor, nn)
def gleisring(P, cx, cy, rx, ry, a0=0., a1=2 * pi, n=44, k=1.):
    """Schienenkreis, schraeg von oben; Stueck von a0 bis a1"""
    m = max(1, int(n * (a1 - a0) / (2 * pi)))
    for i in range(m):
        a = a0 + (i + .5) * (a1 - a0) / m; q = .75 + .35 * sn(a); p = [(cx + (rx + d) * cs(a + b), cy + (ry + d * ry / rx * 1.5) * sn(a + b)) for d, b in ((-34 * q, -.022), (34 * q, -.022), (34 * q, .022), (-34 * q, .022))]; poly(P, [(x, y + 7) for x, y in p], (70, 42, 30)); poly(P, p, (160, 104, 62))
    for d in (-20, 20): kurve(P, [(x, y + 4) for x, y in ell(cx, cy, rx + d, ry + d * ry / rx * 1.5, a0, a1, 90)], (60, 66, 92), 9 * k); kurve(P, ell(cx, cy, rx + d, ry + d * ry / rx * 1.5, a0, a1, 90), (220, 226, 242), 6 * k)
def schienen(P, x0, x1, y, t, th=1.):      # Gleis von der Seite
    for i in range(int((x1 - x0) / 74) + 1): x = x0 + i * 74; poly(P, [(x, y + 12), (x + 42, y + 12), (x + 46, y + 40), (x - 4, y + 40)], (150, 98, 58)); poly(P, [(x - 4, y + 40), (x + 46, y + 40), (x + 44, y + 50), (x - 2, y + 50)], (84, 52, 32))
    poly(P, [(x0, y - 4), (x1, y - 4), (x1, y + 14), (x0, y + 14)], (196, 204, 226)); poly(P, [(x0, y + 8), (x1, y + 8), (x1, y + 14), (x0, y + 14)], (112, 120, 150))
def sonnchen(P, x, y, R, an=1., mood="happy"):
    if an > .03: P.halo(x, y, R * 2.6, (255, 190, 80), .8 * an); P.planet("sun", x, y, R * (.55 + .45 * an), lon=P.t * 12); an > .5 and mood and P.eyes(x, y, R, mood, P.t)
    an < .9 and leer(P, x, y, R, 1 - an)
def aus(t, t0): return float(np.interp(t, (t0 - .30, t0 - .20, t0 - .10, t0 + .14), (1., .70, .95, 0.)))
def knall(P, x, y, R, t0, col=(255, 220, 160)):
    e = P.t - t0
    if 0 < e < .7: P.burst(x, y, t0, 26, "spark", R * 2.4 + 90, .6, 3); kurve(P, ell(x, y, R * (1 + .6 * eout(e / .6)), R * (1 + .6 * eout(e / .6))), col, 8 * (1 - e / .7) + 1, .8 * (1 - e / .7))
def traum(P, x, y, rx, ry, a=1.):      # Gedankenwolke
    for dx, dy, r in ((-.72, .10, .52), (-.38, -.42, .58), (.12, -.52, .60), (.60, -.30, .56), (.78, .22, .48), (.34, .46, .56), (-.22, .48, .58), (-.60, .42, .44)): X, Y, z = P.xy(x + dx * rx, y + dy * ry + 5 * sn(P.t * 1.6 + dx * 5)); cv2.circle(P.img, (int(X * 16), int(Y * 16)), max(1, int(r * ry * a * z * 16)), (255, 240, 232), -1, cv2.LINE_AA, 4)
    X, Y, z = P.xy(x, y); cv2.ellipse(P.img, (int(X), int(Y)), (max(1, int(rx * .95 * a * z)), max(1, int(ry * .80 * a * z))), 0, 0, 360, (255, 240, 232), -1, cv2.LINE_AA); cv2.ellipse(P.img, (int(X), int(Y)), (max(1, int(rx * .90 * a * z)), max(1, int(ry * .76 * a * z))), 0, 0, 360, (92, 40, 52), -1, cv2.LINE_AA)
WAAGE = ([(222.7, -16.0), (229.25, -9.4), (233.9, -14.8), (226.0, -25.3), (234.3, -28.1), (234.7, -29.8)], [(0, 1), (1, 2), (0, 2), (0, 3), (2, 4), (4, 5)])
WIDDER = ([(28.4, 19.3), (28.7, 20.8), (31.8, 23.5), (42.5, 27.3)], [(0, 1), (1, 2), (2, 3)])
def sternbild(P, daten, x, y, m, t0, col=(255, 226, 150), al=1.):
    """echtes Sternbild (Rektaszension, Deklination), Osten links; m = Bildpunkte pro Grad"""
    st, li = daten; ra, de = np.mean([q[0] for q in st]), np.mean([q[1] for q in st]); p = [(x - (a - ra) * m * cs(rad(de)), y - (d - de) * m) for a, d in st]; e = P.t - t0
    if e < 0: return
    P.halo(x, y, 190, col, .30 * al * cl(e / .3))
    for i, (a, b) in enumerate(li): k = cl((e - .06 * i) / .25); k > 0 and kurve(P, [p[a], (lerp(p[a][0], p[b][0], k), lerp(p[a][1], p[b][1], k))], col, 5, .85 * al)
    for i, (X, Y) in enumerate(p): P.halo(X, Y, 42 * (1 + .15 * sn(P.t * 6 + i)), (255, 244, 214), al * cl((e - .04 * i) / .2)); P.halo(X, Y, 14, (255, 255, 255), al * cl((e - .04 * i) / .2))
def spur(P, a, b, k, col=(120, 220, 255), th=12, spitze=True):      # Flugbahn mit Pfeilspitze
    if k <= .01: return
    q = (lerp(a[0], b[0], k), lerp(a[1], b[1], k)); kurve(P, [a, q], col, th, .95, .5)
    if spitze: w = math.atan2(b[1] - a[1], b[0] - a[0]); r = th * 3.2; poly(P, [(q[0] + r * cs(w), q[1] + r * sn(w)), (q[0] + r * .8 * cs(w + 2.3), q[1] + r * .8 * sn(w + 2.3)), (q[0] + r * .8 * cs(w - 2.3), q[1] + r * .8 * sn(w - 2.3))], col)
def strich(P, x, y, r, col=(150, 165, 235), a=.6, n=30, ry=None, off=0.):      # gestrichelter Kreis
    for i in range(n): kurve(P, ell(x, y, r, ry or r, off + i * 2 * pi / n, off + (i + .55) * 2 * pi / n, 5), col, 5, a)
def einsam(P, name, x, y, R, mood="sad", look=(0, 0), hell=.42, lon=0):      # Planet ohne Stern: dunkel, blauer Rand
    X, Y, z = P.xy(x, y); r = R * z
    if r < 2 or X + r * 2 < 0 or X - r * 2 > W: return
    P.halo(x, y, R * 1.5, (80, 110, 220), .35); sp = S3.planet_img(name, r, lon + P.t * 5, 8, (-50, 20)); S3.blit(P.img, sp, X, Y, r / sp.R, 0, 1., tint=(hell * 1.35, hell, hell * .95)); kurve(P, ell(x, y, R * .99, R * .99, pi * .75, pi * 1.75), (130, 170, 255), 5, .7, .4); mood and P.eyes(x, y, R, mood, P.t, look)
def fenster_sterne(P, x, y, w, h, v=1.):      # Ausblick aus dem Abteil: Sterne rasen nach links
    poly(P, [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], (14, 14, 48)); X0, Y0, z = P.xy(x - w / 2, y - h / 2); X1, Y1, _ = P.xy(x + w / 2, y + h / 2); a, b, c, d = max(0, int(X0)), min(W, int(X1)), max(0, int(Y0)), min(H, int(Y1))
    if b - a < 4 or d - c < 4: return
    sub = P.img[c:d, a:b]
    for q, yy, r, l, k in RZ: u = (q * 1400 - P.t * v * (700 + 1500 * r)) % 1400 - 200; L = 60 + 240 * l; Y = int(yy * h * z); cv2.line(sub, (int(u * z), Y), (int((u + L) * z), Y), tuple(int(e * (.35 + .6 * r)) for e in (255, 226, 200)), 2 + int(4 * k), cv2.LINE_AA)

# ------------------------------------------------------------------ Regie
def direct(V):
    Z = worte(V); T = V.dur; HK, LO, SP, MO, ZI, VO, PR, RO, EN = (Z[k] for k in ("hook", "los", "spueren", "mond", "ziel", "voyager", "proxima", "rogue", "ende"))
    tA = .80; tG = 1.12; tK = HK("kann") + .10      # Sonne aus, Gleis bricht, Griff bricht

    def hook(P, t, oxi):
        h = HK; c1 = h[1] - .12; c2 = h("Wo") - .10; Q = P.teil(0, c1, None, "rechts")
        if Q:      # die Erde faehrt auf dem Gleis, dann bricht es
            an = aus(t, tA); k = ss(tG, tG + .7, t); rot = 13 * k + (1.6 * sn(t * 31) * k); sausen(Q, 15 * k, .5 + 1.1 * k, .25 + .6 * k); Q.strahlen(600, 690, 980, (255, 150, 90), 14, .10 * k, 14)
            sx, sy = 150 - 420 * ein(cl((t - tG) / 1.2), 2), 520 + 260 * ein(cl((t - tG) / 1.2), 2); sonnchen(Q, sx, sy, 112, an); knall(Q, sx, sy, 110, tA)
            x, y = 600 + 6 * sn(t * 23) * k, 660 - 30 * k + 5 * sn(t * 27) * k; yg = 660 + 330 * 1.53
            if k < .999 or t < tG + 1.2:
                e = max(0, t - tG); weg = e * 900 + 500 * e * e
                schienen(Q, -140 - (t * 120) % 74 - weg, 1230 - (430 if e > 0 else 0) - weg, yg + 120 * e * e, t)
                if e > 0: [schienen_stueck(Q, 830 + 150 * i - weg * .6, yg - 220 * e * (1 + i * .4) + 900 * e * e, (70 + 60 * i) * e * (-1) ** i * 3, i) for i in range(3)]
            o = erdzug(Q, x, y, 330, rot, "happy" if t < tA else "wow", 1 + 1.4 * k, look=(8, -2)); knall(Q, 840, yg, 60, tG)
            bx, by = o(-.66, .58); tp(Q, "notbremse", bx, by, .40, rot=rot * DREH, frame=0 if t < tK else 1, sh=.3); ox, oy = o(-1.12, .90); oxi_an(Q, ox, oy + 10, .44)
            if t > tK: e = t - tK; tp(Q, "bremsgriff", bx + 40 + 250 * e, by - 120 - 620 * e + 900 * e * e, .34, rot=-420 * e) if 0 else None; knall(Q, bx, by - 95, 50, tK, (255, 120, 100)); Q.stempel("KNACK!", 800, 1010, tK + .04, sz=76, rot=9)
            Q.word("KEINE BREMSE!", 540, 288, 158, -.6, None, "gold", 0, "pop"); Q.tag("Gedankenexperiment", 540, 182, 36, "dunkel", -9)
        Q = P.teil(c1, c2, "links", "links")
        if Q:      # von oben: die Sonne fehlt
            leer(Q, 430, 700, 120, 1.); strich(Q, 430, 700, 330, a=.5); Q.halo(430, 700, 300, (120, 110, 220), .3); u = cl((t - c1 + .2) / 1.6); spur(Q, (760, 700), (760, 430), u * .95, EIS, 10, False); erdkugel(Q, 760, lerp(700, 430, u), 66, "wow"); Q.word("?", 430, 720, 230, h("Sonne") - .05, None, "rot", 0, "pop"); Q.word("SONNE WEG!", 540, 285, 150, h("Sonne") - .05, None, "cream", .012, "pop"); oxi_an(Q, 170, 1165, .40)
        Q = P.teil(c2, None, "rechts", "oben")
        if Q:      # Abfahrtstafel
            himmel(Q, (18, 22, 66), (70, 52, 130), 1., -100, 1300); Q.strahlen(540, 650, 1000, (150, 170, 255), 14, .12, 7); tafel(Q, 540, 610, .745, [("ZUG", "ERDE", -9, (255, 246, 226), ""), ("ABFAHRT", "JETZT", -9, GRUEN, ""), ("ZIEL", "???" if t > h("kommen") else ("MARS" if int(t * 5) % 2 else "MOND"), c2 + .05 if t < h("kommen") else h("kommen"), ROT, "")]); oxi_an(Q, 850, 1180, .50)
        ruhig(P, .72); nachhall(P)
    def schienen_stueck(Q, x, y, w, i):
        a = rad(w); L = 62; f = lambda u, v: (x + u * cs(a) - v * sn(a), y + u * sn(a) + v * cs(a)); poly(Q, [f(-16, -2), f(16, -2), f(18, 34), f(-18, 34)], (150, 98, 58)); poly(Q, [f(-L, -10), f(L, -14), f(L + 10, 2), f(-L - 6, 8)], (196, 204, 226))

    def los(P, t, oxi):
        h = LO; c1 = h("Mit") - .14; c2 = h[1] - .14; c3 = h("fliegt") + .22; Q = P.teil(h.a, c1, None, "links")
        if Q:      # von oben: Kreis, dann Tangente
            cx, cy, R = 400, 800, 270; tL = h("davonfliegen") - .05; w = 2.1; a = -.42 + (t - tL) * w * .55; an = aus(t, h("Sonne") + .1); strich(Q, cx, cy, R, EIS, .7, 34); sonnchen(Q, cx, cy, 92, an, "happy"); knall(Q, cx, cy, 90, h("Sonne") + .1)
            aL = -.42; pL = (cx + R * cs(aL), cy + R * sn(aL)); ta = (sn(aL), -cs(aL)); ta = (-ta[0], -ta[1]) if ta[1] > 0 else ta
            if t < tL: th = aL + (tL - t) * w * .55; x, y = cx + R * cs(th), cy + R * sn(th)
            else: d = 430 * (t - tL) * w * .55 * R / 270; x, y = pL[0] + ta[0] * d * .63, pL[1] + ta[1] * d * .63; spur(Q, pL, (x, y), 1, (120, 220, 255), 11, False)
            kurve(Q, [pL, (pL[0] + ta[0] * 760, pL[1] + ta[1] * 760)], EIS, 4, .30); erdkugel(Q, x, y, 84, "happy" if t < h("Sonne") else "wow"); Q.word("OHNE SONNE", 540, 285, 130, h("Ohne") - .1, tL - .1, "cream", .012, "pop"); Q.word("AB INS ALL!", 540, 285, 130, tL, None, "gold", .012, "pop"); oxi_an(Q, 905, 1165, .46)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # Tacho
            sausen(Q, 0, 2.2, .7); x, y, s = 540, 765, .71; k = eout(cl((t - h("über")) / 1.15), 3); tp(Q, "tacho", x, y, s, sh=.4); f = prop("tacho")["spr"][0].w * s / 520.; a = lerp(-225, 20, k) + (1.5 * sn(t * 40) if k > .9 else 0); L = 172 * f; Q.halo(x, y, 210, (255, 120, 60), .30 * k); [Q.label(l_, x + .68 * L * cs(rad(w_)), y + .68 * L * sn(rad(w_)), 32) for l_, w_ in (("0", -225), ("50'000", -110.5), ("100'000", 4))]; poly(Q, [(x + L * cs(rad(a)), y + L * sn(rad(a))), (x + 15 * cs(rad(a + 90)), y + 15 * sn(rad(a + 90))), (x - 40 * cs(rad(a)), y - 40 * sn(rad(a))), (x - 15 * cs(rad(a + 90)), y - 15 * sn(rad(a + 90)))], (255, 70, 50)); Q.halo(x, y, 34, (255, 255, 255), .9)
            v = int(107000 * k / 1000) * 1000; Q.count(f"{v:,}".replace(",", "'"), 540, 300, 170, c1 + .1, None, "gold"); Q.word("KM/H", 540, 408, 80, c1 + .2, None, "cream", 0, "pop"); Q.tag("Rund 120-mal so schnell wie ein Jet", 630, 1118, 40, "blau", h("Kilometern")); erdzug(Q, 935, 905, 84, 4 * sn(t * 9), "wow", 2); oxi_an(Q, 165, 1168, .44)
        Q = P.teil(c2, c3, "rechts", "zoom")
        if Q:      # Hammerwurf
            himmel(Q, (96, 190, 255), (220, 242, 255), 1., -100, 1000); Q.wolken(40, 300, 560, 4, .8); Q.boden("boden_wiese", 1230, 1.45); tR = h("los") + .05; t_ = t - c2; ph = (tR - t) * (1.1 + .0 * t_); fr = (.25 - (tR - t) * (1.15 if t > tR - 1.4 else 1.0)) * 24
            if t < tR: tp(Q, "hammerwerfer", 430, 760, 1.05, frame=fr % 24, sh=.3); [kurve(Q, ell(430, 790, 400, 120, a0 - t * 7, a0 + .8 - t * 7, 14), (255, 255, 255), 7, .55) for a0 in (0, 2.1, 4.2)]
            else: e = t - tR; tp(Q, "sportler_cheer", 430, 752, .98, sh=.3); x, y = 640 + 900 * e, 740 - 210 * e; spur(Q, (600, 752), (x, y), 1, (255, 255, 255), 12, False); tp(Q, "hammerkugel", x, y, .62, rot=13 * DREH, sh=.0)
            Q.word("HAMMERWURF", 540, 285, 130, h("Hammerwurf") - .1, h("los") - .05, "blau", .012, "pop"); Q.word("LOSGELASSEN!", 540, 285, 125, h("los"), None, "gold", .010, "pop"); oxi_an(Q, 920, 1168, .44)
        Q = P.teil(c3, None, "zoom", "oben")
        if Q:      # derselbe Flug: Hammer und Erde von oben
            tL = h("Hammer", 2) - .02 if False else h("geradeaus") - .35; w = 2.3; R = 130
            for cx, nm, col in ((235, "Hammer", "orange"), (655, "Erde", "blau")):
                cy = 860; aL = -.15; strich(Q, cx, cy, R, (200, 210, 255), .6, 22); pL = (cx + R * cs(aL), cy + R * sn(aL)); ta = (-sn(aL) * -1, -cs(aL)); th = aL + (tL - t) * w
                if t < tL: x, y = cx + R * cs(th), cy + R * sn(th)
                else: d = R * w * (t - tL) * .9; x, y = pL[0] + sn(aL) * d, pL[1] - cs(aL) * d; spur(Q, pL, (x, y), 1, (120, 220, 255), 10, False)
                if nm == "Hammer": kurve(Q, [(cx, cy), (x, y)], (210, 216, 235), 5) if t < tL else None; tp(Q, "sportler_cheer" if t > tL else "sportler_hold", cx, cy + 10, .34, sh=.2); Q.halo(x, y, 50, (255, 255, 255), .35); X, Y, z = Q.xy(x, y); cv2.circle(Q.img, (int(X), int(Y)), int(31 * z), (88, 64, 58), -1, cv2.LINE_AA); cv2.circle(Q.img, (int(X - 9 * z), int(Y - 10 * z)), int(8 * z), (220, 200, 190), -1, cv2.LINE_AA)
                else: sonnchen(Q, cx, cy, 44, 1. if t < tL else 0., None); erdkugel(Q, x, y, 48, "wow")
                Q.tag(nm, cx, cy + 200, 56, col, c3 + .05)
            Q.word("GERADEAUS!", 540, 285, 150, tL, None, "gold", .012, "pop"); oxi_an(Q, 945, 1168, .40)
        ruhig(P, .74); nachhall(P)

    def spueren(P, t, oxi):
        h = SP; c1 = h[1] - .14; c2 = h("So") - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Oxi sucht eine zweite Bremse
            sausen(Q, 12, 2.0, .8); Q.strahlen(420, 600, 1000, (255, 120, 90), 14, .16, 16); erdzug(Q, 905, 480, 185, 13 + 1.5 * sn(t * 30), "wow", 2.2)
            for i, (x, y) in enumerate(((655, 960), (925, 960))): t1 = h("Wo") + .15 + .38 * i; t > t1 and (tp(Q, "notbremse", x, y - 320 * (1 - eout(cl((t - t1) / .3))), .40, frame=1, sh=.4), Q.stempel("KAPUTT!", x, y + 15, t1 + .30, sz=42, rot=-12 + 20 * i))
            Q.word("HILFE!", 420, 285, 180, h("Hilfe") - .05, h("Bremse") - .1, "rot", .02, "pop"); Q.word("BREMSE?!", 540, 285, 170, h("Bremse"), None, "gold", .015, "pop"); oxi_an(Q, 330 + 10 * sn(t * 26), 1185, .84)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # im Abteil steht der Kaffee still
            fenster_sterne(Q, 540, 360 + 38, 860, 640, 1.5); poly(Q, [(-120, 1400), (1200, 1400), (1200, 2100), (-120, 2100)], (74, 40, 22)); tp(Q, "zugabteil", 540, 730, 1.02); tp(Q, "tasse", 500, 815, .30, sh=.35, frame=0); oxi_an(Q, 880, 1055, .50)
            [kurve(Q, [(470 + 34 * i + 9 * sn(t * 3 + i + v * .12), 735 - v) for v in range(0, 90, 10)], (255, 255, 255), 6, .55) for i in range(3)]; Q.tag("Kaffee: ganz ruhig", 440, 985, 46, "gruen", h("nichts") - .1); Q.word("NICHTS ZU SPÜREN", 540, 262, 112, h("nichts") - .05, None, "cream", .010, "pop")
        Q = P.teil(c2, None, "rechts", "oben")
        if Q:      # heute im Kreis, ohne Sonne geradeaus: gleiches Tempo
            R = 165; cx, cy = 275, 700; w = 1.9; a = -t * w * .62; strich(Q, cx, cy, R, GOLD, .7, 26); sonnchen(Q, cx, cy, 66); erdkugel(Q, cx + R * cs(a), cy + R * sn(a), 52, "happy"); u = ((t - c2) * w * R * .9) % 1100; linie(Q, (560, 870), (560, 390), 5, (200, 210, 255), .5)
            y = 1010 - u if u < 700 else 1010; ye = 925 - min(480, max(0, t - c2) * w * R * .62); linie(Q, (820, 940), (820, 370), 5, EIS, .45); spur(Q, (820, 940), (820, ye), 1, EIS, 10, False); erdkugel(Q, 820, ye, 52, "wow")
            Q.tag("Heute", 275, 445, 56, "orange", c2 + .1); Q.tag("Ohne Sonne", 820, 1005, 52, "blau", c2 + .2); Q.tag("107'000 km/h", 275, 940, 48, "dunkel", h("schnell")); Q.tag("107'000 km/h", 690, 700, 48, "dunkel", h("schnell") + .1, rot=0) if 0 else None; Q.word("GLEICH SCHNELL", 540, 275, 125, h("schnell") - .05, h("Kreis") - .15, "gold", .010, "pop"); Q.word("NUR IM KREIS", 540, 275, 130, h("Kreis") - .1, None, "cream", .010, "pop"); Q.tag("107'000 km/h", 820, 1100, 44, "dunkel", h("schnell") + .1); oxi_an(Q, 550, 1168, .42)
        ruhig(P, .74); nachhall(P)

    def mond(P, t, oxi):
        h = MO; c1 = h[1] - .16; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Mond kreist um den Erdzug
            sausen(Q, 8, 1.6, .6); x, y = 540, 640; R = 205; a = 2.6 + (t - h.a) * 1.55; mx, my = x + 395 * cs(a), y + 150 * sn(a) - 20; hin = sn(a) < 0; mo = lambda: (Q.halo(mx, my, 130, (220, 225, 255), .45), Q.planet("moon", mx, my, 58 + 8 * sn(a), lon=-10), Q.eyes(mx, my, 58 + 8 * sn(a), "happy", t))
            strich(Q, x, y - 20, 395, (225, 230, 255), .6, 40, 150, -t * .2); hin and mo(); erdzug(Q, x, y, R, 7 + sn(t * 21), "happy", 1.8, look=(14 * cs(a), 8 * sn(a))); hin or mo(); kurve(Q, ell(x, y - 20, 395, 150, .15, pi - .15, 40), (225, 230, 255), 4, .35)
            Q.word("DER MOND BLEIBT", 540, 285, 118, h("bleibt") - .1, h("fliegt") - .1, "eis", .010, "pop"); Q.word("ER FLIEGT MIT!", 540, 285, 130, h("fliegt"), None, "gold", .010, "pop"); Q.tag("Die Erde hält ihn fest", 540, 1010, 48, "blau", h("uns") - .05); oxi_an(Q, 130, 1168, .42)
        Q = P.teil(c1, None, "rechts", "links")
        if Q:      # Fahrkartenkontrolle
            sausen(Q, 8, 1.2, .4); Q.strahlen(770, 600, 900, (200, 190, 255), 14, .14, 8); x, y, R = 790, 560, 190; tk = h("bitte") + .12; Q.halo(x, y, 330, (220, 225, 255), .5); Q.planet("moon", x, y, R, lon=-10 + sn(t) * 6); Q.eyes(x, y, R, "wow" if t < h("Fahrkarte") + .1 else "happy", t, (-5, 4))
            e = back(cl((t - h("Fahrkarte")) / .35), 1.5) if t > h("Fahrkarte") else 0; kx, ky = 760, 905
            if e > .03: tp(Q, "fahrkarte", kx, ky + 90 * (1 - e), .62 * e, rot=5 * sn(t * 3), sh=.45)
            if t > h("Fahrkarte") + .1: zx = lerp(1280, 985, eout(cl((t - h("Fahrkarte") - .1) / .4))); tp(Q, "lochzange", zx, ky - 10, .50, frame=11 * ss(tk - .12, tk, t) * (1 - .9 * ss(tk + .15, tk + .35, t)), sh=.4)
            if t > tk: X, Y, z = Q.xy(kx + 120, ky + 12); cv2.circle(Q.img, (int(X), int(Y)), int(19 * z), (60, 24, 40), -1, cv2.LINE_AA); knall(Q, kx + 120, ky + 12, 24, tk)
            Q.word("FAHRKARTE!", 540, 275, 150, h("Fahrkarte") - .05, None, "gold", .012, "pop"); oxi_an(Q, 290, 1185, .84)
        ruhig(P, .74); nachhall(P)

    def ziel(P, t, oxi):
        h = ZI; c1 = h[1] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Traum: ein neuer Stern faengt uns auf
            sausen(Q, 6, 1.0, .35); k = back(cl((t - h("Fängt") + .25) / .4), 1.3) if t > h("Fängt") - .25 else 0; erdzug(Q, 700, 1010, 92, 6, "sad" if k < .5 else "love", 1.2, look=(-8, -18))
            if k > .05:
                for i, (x, y, r) in enumerate(((640, 905, 15), (605, 870, 24))): X, Y, z = Q.xy(x, y); cv2.circle(Q.img, (int(X), int(Y)), int(r * k * z), (255, 240, 232), -1, cv2.LINE_AA)
                traum(Q, 540, 590, 410 * k, 240 * k)
                if k > .8: a = -t * 1.5; strich(Q, 540, 590, 255, (255, 190, 170), .7, 28, 95); ex, ey = 540 + 255 * cs(a), 590 + 95 * sn(a); ke = lambda: erdkugel(Q, ex, ey, 46 + 6 * sn(a), "love"); sn(a) < 0 and ke(); Q.halo(540, 590, 210, (255, 90, 60), .8); Q.sonne(540, 590, 84, "stern_rot"); Q.eyes(540, 590, 84, "love", t); sn(a) >= 0 and ke(); Q.burst(540, 560, h("neuer"), 12, "heart", 300, 1.2, 2)
            Q.word("NEUE SONNE?", 540, 275, 145, h("neuer") - .1, None, "gold", .012, "pop"); oxi_an(Q, 190, 1172, .50)
        Q = P.teil(c1, None, "rechts", "links")
        if Q:      # die Richtung haengt vom Datum ab
            cx, cy, R = 490, 720, 172; u = ss(h("Ende", 2), h("Juli") + .35, t); w0 = ss(c1 - .2, h("Ende", 1) + .1, t); a = rad(lerp(61 - 75, 61, w0) + 180 * u); x, y = cx + R * cs(a), cy - R * sn(a); dr = (-sn(a), -cs(a)); strich(Q, cx, cy, R, (190, 200, 255), .7, 30); leer(Q, cx, cy, 58, 1.)
            L = 300; j = h("Richtung") - .1; g = h("Gegenrichtung") - .25
            if t > j: sternbild(Q, WAAGE, 205, 485, 10.5, j, GOLD, 1 - .75 * u); Q.tag("Waage", 205, 655, 50, "gold" if u < .5 else "grau", h("Waage") - .1)
            if t > g: sternbild(Q, WIDDER, 850, 1040, 21, g, (170, 220, 255)); Q.tag("Widder", 880, 905, 50, "blau", g + .1)
            kk = ss(h("fliegen") - .2, h("fliegen") + .2, t); p1 = (x + dr[0] * 75, y + dr[1] * 75); spur(Q, p1, (p1[0] + dr[0] * (105 + 75 * ss(j, j + .3, t)), p1[1] + dr[1] * (105 + 75 * ss(j, j + .3, t))), kk, (120, 255, 170) if u < .5 else (120, 220, 255), 13); erdkugel(Q, x, y, 66, "happy" if u < .02 or u > .98 else "wow", look=(10 * dr[0], 10 * dr[1]))
            n = int(round(lerp(0, 181, u))); M_ = [("JANUAR", 31), ("FEBRUAR", 28), ("MÄRZ", 31), ("APRIL", 30), ("MAI", 31), ("JUNI", 30), ("JULI", 31)]; d = 30 + n; i = 0
            while d > M_[i][1]: d -= M_[i][1]; i += 1
            kx, ky = 890, 510; tp(Q, "abreisskalender_tag", kx, ky, .54, sh=.4, frame=0); Q.count(str(d), kx, ky + 42, 118, c1 + .1, None, "rot"); Q.tag(M_[i][0].capitalize(), kx, ky + 165, 50, "rot", h("Datum") - .1)
            Q.word("WOHIN?", 540, 275, 150, h("Wohin") - .05, h("Datum") - .15, "cream", .015, "pop"); Q.word("DAS DATUM LENKT!", 540, 275, 112, h("Datum") - .05, None, "gold", .010, "pop"); oxi_an(Q, 170, 1172, .48)
        ruhig(P, .74); nachhall(P)

    def voyager(P, t, oxi):
        h = VO; c1 = h("die") - .16; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Abstand vom alten Platz der Sonne
            ox, oy = 165, 1010; J = 70 * ss(h("gut") - .25, h("draussen") - .05, t); m = 765 / 445.; rv, re = (172 + 3.57 * J) * m, 6.28 * J * m + 1; ae, av = rad(17), rad(66); pe, pv = (ox + re * cs(ae), oy - re * sn(ae)), (ox + rv * cs(av), oy - rv * sn(av)); leer(Q, ox, oy, 62, 1.)
            [strich(Q, ox, oy, r, (150, 165, 235), .22, 60) for r in (255, 510, 765)]; kurve(Q, ell(ox, oy, rv, rv, -pi / 2 - .1, -.2, 50), (255, 190, 120), 6, .75); kurve(Q, ell(ox, oy, re, re, -pi / 2 - .1, -.2, 50), (120, 220, 255), 6, .85, .4)
            kurve(Q, [(ox, oy), pv], (255, 190, 120), 6, .6); kurve(Q, [(ox, oy), pe], (120, 220, 255), 9, .9, .5); tp(Q, "voyager_gross", pv[0], pv[1], .20, sh=.3, frame=0); Q.tag("Voyager 1", pv[0] + 30, pv[1] - 95, 46, "orange", h.a + .1); erdkugel(Q, pe[0], pe[1], 60, "happy" if J < 62 else "joy" if False else "happy")
            Q.count(str(int(round(J if J < 62 else min(J, 70)))) , 820, 330, 170, h.a + .1, None, "gold"); Q.word("JAHRE", 820, 440, 80, h.a + .2, None, "cream", 0, "pop"); Q.stempel("ERDE IST WEITER!", 590, 1055, h("weiter") + .1, sz=54, rot=-5, farbe="blau"); oxi_an(Q, 980, 1172, .36)
        Q = P.teil(c1, None, "rechts", "oben")
        if Q:      # Gruss an Voyager 1
            sausen(Q, 4, .7, .3); x, y = 690 + 8 * sn(t * 1.3), 590 + 12 * sn(t * 1.7); Q.halo(x, y, 430, (120, 150, 255), .35); tp(Q, "voyager_winkt", x, y, .92, sh=.3) ; Q.word("VOYAGER 1", 540, 285, 150, c1 + .02, None, "gold", .012, "pop"); Q.tag("Fernste Sonde der Menschheit", 680, 1095, 42, "blau", h("fernste") - .05); Q.blase("Gute Fahrt!", 470, 850, 48, h("Sonde") - .1); oxi_an(Q, 160, 1180, .50)
        ruhig(P, .74); nachhall(P)

    def proxima(P, t, oxi):
        h = PR; c1 = h[1] - .16; c2 = h[2] - .22; Q = P.teil(h.a, c1, None, "links")
        if Q:      # 40'000 Jahre
            sausen(Q, 5, 1.5, .5); tj = h("etwa"); k = eout(cl((t - tj) / .95), 2); t > tj and [Q.regen("kalenderblatt", tj - .2, h("unterwegs") + .4, 16, .24, 4, 900)]
            if t < tj + .2: al = 1 - ss(tj - .15, tj + .15, t); Q.halo(870, 330, 190 * al, (255, 80, 60), .9); Q.sonne(870, 330, 46 * al + 1, "stern_rot"); Q.tag("Nächster Stern", 560, 330, 56, "rot", h("nächsten") - .1, tj - .15)
            erdzug(Q, 765, 640, 158, 5 + 1. * sn(t * 19), "happy" if k < .6 else "sad", 1.8, 1 - .55 * ss(h.a, h.a + 1, t), look=(10, 0))
            v = int(40000 * k / 1000) * 1000; t > tj and Q.count(f"{v:,}".replace(",", "'"), 540, 275, 180, tj, None, "gold"); Q.tag("Jahre", 540, 395, 66, "dunkel", h("Jahre") - .1)
            tl = h.a + 2.45; q = .04 + .78 * k
            if t > tl: al = ss(tl, tl + .25, t); kurve(Q, [(330, 1085), (330 + 690 * al, 1085)], (150, 165, 235), 7, .8); al > .9 and poly(Q, [(1050, 1085), (1016, 1066), (1016, 1104)], (150, 165, 235)); erdkugel(Q, 330 + 680 * q * al, 1085, 28 * al, None, lon=0); Q.halo(905, 955, 110 * al, (255, 80, 60), .9); Q.sonne(905, 955, 34 * al + 1, "stern_rot")
            oxi_an(Q, 175, 1172, .48)
            Q.folge_schild(*FS, h.a + .05)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # Haltestelle Proxima: wir rasen weit daneben vorbei
            Q.halo(860, 430, 360, (255, 80, 50), .75); Q.sonne(860, 412, 70, "stern_rot"); tv = h("einfach") - .05; e = (t - tv) / 1.0
            if -.1 < e < 1.5: x, y = lerp(-260, 1350, e), lerp(620, 560, e); [kurve(Q, [(x - 60 - 420 * i / 3, y + 65 * i / 3 * .8 + 12 * j), (x - 60, y + 12 * j)], (150, 210, 255), 7, .28) for i in (1, 2, 3) for j in (-3, 0, 3)]; erdzug(Q, x, y, 78, 9, "wow", 2.5)
            nach = t > tv + .75;  tp(Q, "haltestelle", 560, 890, .66, sh=.3); Q.tag("Proxima", 342, 782, 46, "weiss"); tp(Q, "alien_sad" if nach else "alien_wave", 520, 925, .46, sh=.25); tp(Q, "alien_blau_sad" if nach else "alien_blau_wave", 690, 930, .44, sh=.25, phase=.4); Q.word("VORBEI!", 540, 275, 170, h("vorbeifliegen") - .1, None, "rot", .015, "pop"); nach and Q.blase("Hä?", 640, 655, 50, tv + .8); oxi_an(Q, 950, 1172, .40)
        Q = P.teil(c2, None, "rechts", "oben")
        if Q:      # Oxi will aussteigen
            sausen(Q, 4, 2.0, .8); d = cl((t - c2) / 2.3); s = lerp(.34, .10, eout(d, 2)); x = lerp(700, 560, d) + 180; tp(Q, "haltestelle", x, 520 + 30 * d, s * 1.1, sh=.2); tp(Q, "alien_wave", x + 10, 520 + 30 * d + 45 * s, s * .8); Q.halo(x + 150, 400, 150, (255, 80, 50), .6); Q.sonne(x + 150, 400, 40 * (1 - .5 * d), "stern_rot"); erdzug(Q, 880, 860, 130, 4 + 1.5 * sn(t * 24), "wow", 2.2); Q.word("HALT!", 540, 275, 200, h("Halt") - .05, h("aussteigen") - .1, "rot", .02, "pop"); Q.word("AUSSTEIGEN!", 540, 275, 145, h("aussteigen"), None, "gold", .012, "pop"); oxi_an(Q, 330, 1185, .84)
        ruhig(P, .74); nachhall(P)
    FS = (440, 960)

    def rogue(P, t, oxi):
        h = RO; c1 = h("Von") - .16; c2 = h[1] - .14; Q = P.teil(h.a, c1, None, "rechts")
        if Q:      # die Erde als Wanderin
            himmel(Q, (4, 5, 20), (22, 22, 62), 1., -100, 1300); sterne(Q, 1., 190, 1250, 6); x, y = 560 + 10 * sn(t), 680 + 14 * sn(t * 1.4); tp(Q, "wanderbuendel", x + 215, y - 130, .80, rot=3 * sn(t * 2), sh=.3); einsam(Q, "earth", x, y, 235, "sad", (-6, 6), .50, 200); Q.word("EINZELGÄNGER", 540, 280, 128, h("Einzelgänger") - .1, None, "eis", .010, "pop"); Q.tag("Planet ohne Stern", 560, 1010, 52, "lila", h("Einzelgänger") + .3); schnuppe(Q, h("wäre"), 60, 420, 360, 110); schnuppe(Q, h("Planet") if False else h("Einzelgänger") + .7, 640, 470, 330, 120); oxi_an(Q, 170, 1172, .46)
        Q = P.teil(c1, c2, "links", "links")
        if Q:      # Milliarden davon
            himmel(Q, (6, 6, 26), (36, 22, 74), 1., -100, 1300); sterne(Q, 1., 200, 1250, 8); Q.galaxie("galaxie", 540, 700, 560, 68, 18, 5., .55)
            for i, (n, x, y, R, t1) in enumerate((("exo_eis", 210, 520, 92, 0), ("jupiter", 800, 560, 150, .12), ("earth", 500, 760, 104, 0), ("exo_lila", 240, 890, 110, .2), ("mars", 760, 900, 74, .3), ("neptune", 560, 1020, 72, .38), ("exo_wueste", 480, 480, 60, .45), ("pluto", 980, 740, 44, .5), ("mercury", 80, 700, 42, .55))):
                k = back(cl((t - c1 - t1) / .4), 1.4) if t > c1 + t1 else 0; k > .05 and einsam(Q, n, x + 14 * sn(t * .9 + i * 2) - 26 * (t - c1), y + 10 * sn(t * 1.3 + i), R * k, "happy" if i % 3 else "wow", (6 * sn(t + i), 0), .55, 40 * i)
            Q.word("MILLIARDEN?", 540, 280, 150, h("vielleicht") - .05, None, "gold", .012, "pop"); oxi_an(Q, 950, 1172, .40)
        Q = P.teil(c2, None, "rechts", "oben")
        if Q:      # Tafel: Endstation keine
            himmel(Q, (18, 22, 66), (70, 52, 130), 1., -100, 1300); Q.strahlen(540, 650, 1000, (150, 170, 255), 14, .12, 7); tg = h("nicht") - .42; tafel(Q, 540, 610, .745, [("ZUG", "ERDE", -9, (255, 246, 226), ""), ("ABFAHRT", "JETZT", -9, GRUEN, ""), ("ENDSTATION", "KEINE" if t >= tg else "SUCHE ...", tg if t >= tg else c2 + .05, ROT, "???")]); knall(Q, 330, 845, 90, tg + .5, (255, 140, 120)); oxi_an(Q, 850, 1180, .50)
        ruhig(P, .74); nachhall(P)

    def ende(P, t, oxi):
        h = EN; tS = h("Sonne") - .05; an = ss(tS - .1, tS + .25, t); dunkel = (10, 10, 36); himmel(P, mix(dunkel, (70, 40, 120), an), mix((30, 26, 70), (240, 130, 90), an), 1., -100, 1300); sterne(P, 1. - .5 * an, 120, 1200, 5); an > .05 and P.strahlen(540, 800, 1100, (255, 210, 130), 16, .22 * an, 9)
        cx, cy, rx, ry = 610, 985, 365, 108; zu = ss(h("noch") - .2, h("da") + .25, t); gleisring(P, cx, cy, rx, ry, -pi * .35, -pi * .35 + 2 * pi * (.62 + .38 * zu)); a = rad(165) - (t - h.a) * 1.25; x, y = cx + rx * cs(a), cy + ry * sn(a) - 62; R = 60 + 16 * sn(a); flip = sn(a) < 0
        def zug(): erdzug(P, x, y - 20, R, 4 * sn(a), "wow" if an < .5 else "joy" if False else "happy", 1.4, .55 + .45 * an, look=(0, 0), lampe=.5)
        flip and zug(); sonnchen(P, cx, cy - 75, 84, an); an > .02 and knall(P, cx, cy - 75, 130, tS); flip or zug()
        tb = h("Ziel") - .55; t < tb + .1 and P.word("SONNE IST DA!", 540, 285, 130, tS, tb - .15, "gold", .010, "pop")
        if t > tb: yb = 428 - 760 * (1 - back(cl((t - tb) / .5), 1.1)); tw = h("wieder") - .25; td = h("in") - .1; tafel(P, 540, yb, .57, [("ZIEL", "WIEDER HIER", tw, GRUEN, "???"), ("ANKUNFT", "IN 365 TAGEN", td, (255, 246, 226), "???")])
        t > h("Jahr") - .1 and P.burst(540, 560, h("Jahr") - .1, 40, "confetti", 700, 1.6, 4); oxi_an(P, 118, 1180, .42); ruhig(P, .74); nachhall(P)

    G = lambda x, y, s: (x, y, s)
    pl = [(0., G(170, 1060, .44), "up", "happy"), (tA, None, "shock", "wow", dict(zu=(150, 520))), (HK("niemand") - .15, None, "side", "sad", dict(zu=(420, 900))), (tK + .06, None, "shrug", "wow", dict(zu=(640, 700), huepf=True)), (HK[1] - .1, G(170, 1165, .40), "side", "think", dict(zu=(430, 700))), (HK("Wo") - .1, G(850, 1180, .50), "up", "think", dict(zu=(400, 760))),
          (LO.a, G(905, 1165, .46), "pointL", "wow", dict(zu=(400, 760))), (LO("davonfliegen"), None, "shrug", "wow", dict(zu=(600, 400), huepf=True)), (LO("Mit") - .1, G(165, 1168, .44), "side", "wow", dict(zu=(540, 640))), (LO[1] - .1, G(920, 1168, .44), "pointL", "happy", dict(zu=(430, 760))), (LO("los"), None, "up", "wow", dict(zu=(900, 560), huepf=True)), (LO("fliegt") + .25, G(945, 1168, .40), "pointL", "happy", dict(zu=(600, 700))),
          (SP[0] - .1, G(330, 1185, .84), "talk", "sad", dict(zu=(760, 900), huepf=True)), (SP("Wo"), None, "shrug", "sad", dict(zu=(800, 900))), (SP("die"), None, "side", "sad", dict(zu=(150, 700), yaw=-20)), (SP("Bremse") + .2, None, "side", "sad", dict(zu=(900, 900))), (SP[1] - .1, G(880, 1055, .50), "down", "think", dict(zu=(500, 800), legs="tuck")), (SP("nichts"), None, "shrug", "happy", dict(zu=(500, 800), legs="tuck")), (SP("So") - .1, G(550, 1168, .42), "up", "wow", dict(zu=(275, 700))), (SP("heute"), None, "pointL", "happy", dict(zu=(275, 700))),
          (MO.a, G(130, 1168, .42), "side", "happy", dict(zu=(540, 640))), (MO("fliegt"), None, "up", "joy", dict(zu=(560, 560), huepf=True)), (MO[1] - .1, G(290, 1185, .84), "talk", "happy", dict(zu=(790, 560), huepf=True)), (MO("Fahrkarte"), None, "side", "joy", dict(zu=(760, 800))),
          (ZI.a, G(190, 1172, .50), "think", "think", dict(zu=(540, 590))), (ZI("neuer"), None, "up", "love", dict(zu=(540, 590), huepf=True)), (ZI[1] - .1, G(170, 1172, .48), "think", "think", dict(zu=(840, 470))), (ZI("Januar"), None, "up", "happy", dict(zu=(205, 420))), (ZI("Juli"), None, "side", "wow", dict(zu=(865, 950))),
          (VO.a, G(980, 1172, .36), "pointL", "think", dict(zu=(500, 800))), (VO("draussen"), None, "up", "wow", dict(zu=(800, 800), huepf=True)), (VO("die") - .12, G(160, 1180, .50), "wave", "happy", dict(zu=(620, 610))),
          (PR.a, G(175, 1172, .48), "side", "happy", dict(zu=(440, 950))), (PR("etwa"), None, "think", "sad", dict(zu=(560, 300))), (PR("unterwegs") - .1, None, "shrug", "meh", dict(zu=(725, 620))), (PR[1] - .1, G(950, 1172, .40), "pointL", "happy", dict(zu=(560, 860))), (PR("einfach"), None, "shock", "wow", dict(zu=(600, 560), huepf=True)), (PR[2] - .1, G(330, 1185, .84), "up", "sad", dict(zu=(840, 520), huepf=True)), (PR("aussteigen"), None, "talk", "sad", dict(zu=(840, 520), huepf=True)),
          (RO.a, G(170, 1172, .46), "sad", "sad", dict(zu=(560, 680))), (RO("Von") - .1, G(950, 1172, .40), "up", "wow", dict(zu=(560, 640))), (RO("Milliarden"), None, "wave", "joy", dict(zu=(560, 640), huepf=True)), (RO[1] - .1, G(850, 1180, .50), "up", "think", dict(zu=(400, 780))), (RO("nicht"), None, "shock", "sad", dict(zu=(400, 780))),
          (EN.a, G(118, 1180, .42), "think", "sad", dict(zu=(540, 760))), (EN("Sonne"), None, "up", "joy", dict(zu=(540, 740), huepf=True)), (EN("Ziel"), None, "side", "wow", dict(zu=(540, 420))), (EN("hier"), None, "thumbs", "joy", dict(zu=(540, 420), huepf=True)), (EN("Jahr"), None, "wave", "joy", dict(zu=(540, 700), huepf=True))]
    return dict(mood="epic", counter=None, theme=dict(hook="space", los="deep", spueren="rose", mond="cold", ziel="teal", voyager="deep", proxima="dusk", rogue="space", ende="dusk"), trans=dict(los="up", spueren="left", mond="left", ziel="left", voyager="left", proxima="left", rogue="left", ende="up"),
        scenes=dict(hook=hook, los=los, spueren=spueren, mond=mond, ziel=ziel, voyager=voyager, proxima=proxima, rogue=rogue, ende=ende),
        cam=[(0, (0, 0, 1.0)), (tG, (0, 0, 1.0)), (tG + .5, (0, 0, 1.03))] + [(HK[1] - .3, (0, 0, 1.03)), (HK[1], (0, 0, 1.0))], shake=[(tG, 14), (tK, 12)], blur=[], warp=[], flash=[],
        oxi=oxi_plan(V, pl, start="da", props=[["schaffnermuetze", -1, T + 1], ["griffhand", tK, SP[1] - .25], ["bart", PR("40'000") + .3, PR[1] - .2]]),
        sfx=ton("sonne-flug-3d", dazu=[(.02, "whoosh", .30), (tA, "pop", .3), (tG, "impact", .5), (tK, "impact", .42)]))
