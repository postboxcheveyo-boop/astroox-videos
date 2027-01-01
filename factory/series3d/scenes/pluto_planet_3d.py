"""pluto-planet-3d: Pluto vor Gericht, Anwalt Oxi verteidigt ihn (1.1.2027, Umbau von pluto-planet).
Zum Wiederverwenden: saal() Gerichtssaal mit offenen Fenstern · richter() Richter hinter dem Pult · stuhl() Ehrenstuhl mit Nummer · pluto() mit Gesicht, Hut, Besen · waage() Balkenwaage, kippt (k = -1 links unten .. 1 rechts unten) · brief() Brief auf/zu · wueste() Arizona bei Tag oder Abend · koepfe() genau 424 von 10'000 Punkten."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, W, H
from gewicht_3d import tp, himmel, ruhig, nachhall, linie, flirren, schnuppe, sterne
from sonnenfahrt_3d import oxi_an, poly
from neptun_3d import okular
from sonne_820_3d import kurve, ell, erde
from sonne_planeten_3d import rand, schein, kreis
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
GOLD, GRUEN, ROTZ = (255, 206, 92), (110, 240, 140), (255, 96, 80)
S3.THEMES.update(pp_saal=((20, 12, 44), (70, 34, 50), (110, 60, 90), (60, 40, 120), (150, 90, 80)), pp_az=((60, 130, 214), (240, 190, 140), (250, 210, 170), (200, 130, 110), (250, 210, 170)))

# ------------------------------------------------------------------ Helfer
def pop(t, t0, d=.36, c=1.7): return back((t - t0) / d, c) if t > t0 else 0.
def pluto(P, x, y, R, mood="happy", look=(0, 0), hut=0., lon=None, rot=0., hell=1.):
    if R < 3: return
    P.halo(x, y, R * 1.7, (255, 190, 150), .36 * hell); P.planet("pluto", x, y, R, lon=(-6 + 7 * sn(P.t * 1.1)) if lon is None else lon, lat=8, sun=(-38, 24)); mood and P.eyes(x, y, R, mood, P.t, look)
    if hut > .03: tp(P, "cowboyhut", x + R * .05, y - R * (1.02 + 1.2 * (1 - min(1, hut))), R / 205 * .80 * min(1.1, hut), rot=-4 + 3 * sn(P.t * 3), sh=.25)
FENSTER = ((179, "L"), (901, "R"))
@rand
def saal(P, tint=(.66, .60, .60), gaeste=True, x=540, y=760, s=.80, mood="happy", dunkel=0.):
    """Saal fuellt das Bild; draussen schauen Planeten durch die Fenster"""
    k = 1 - dunkel; himmel(P, (8, 8, 34), (48, 34, 104), 1., 100, 900); sterne(P, k, 120, 800, 13); t = P.t
    if gaeste:
        for i, (n, px, py, R) in enumerate((("jupiter", 130, 560, 92), ("venus", 236, 300, 44), ("mars", 232, 690, 38), ("saturn", 920, 440, 62), ("neptune", 850, 650, 50), ("mercury", 960, 640, 24), ("uranus", 860, 270, 46))):
            yy = py + 7 * sn(t * 1.6 + i * 1.3); P.planet(n, px, yy, R, lon=t * 8 + i * 40, sun=(-40, 24)); R > 30 and P.eyes(px, yy, R, mood if isinstance(mood, str) else mood[i], t, ((540 - px) / 60, 4))
    f = tuple(c * (1 - .55 * dunkel) for c in tint); tp(P, "gerichtssaal", x, y, s, f); sp = prop("gerichtssaal")["spr"][0]; X, Y, z = P.xy(x, y); u = int(Y + (sp.h / 2 - 5) * s * z); x0, x1 = max(0, int(X - sp.w / 2 * s * z)), min(W, int(X + sp.w / 2 * s * z))
    if 0 < u < H and x1 > x0 + 4: c = P.img[u - 3:u, x0:x1].astype(np.float32).mean(0); P.img[u - 1:, x0:x1] = (c[None] * np.linspace(1, .5, H - u + 1)[:, None, None]).astype(np.uint8)
def richter(P, pose="talk", x=540, y=850, s=.56, tint=(.94, .92, .95), fs=1.0):      # Pult: Oberkante bei y - 222 * s / .56
    tp(P, f"richter_{pose}", x, y + 62 * s / .56, fs * s / .56, foot=True, sh=.3); tp(P, "richterpult", x, y, s, tint, sh=.4)
def stuhl(P, x, y, s, nr="9", tint=(1, 1, 1), rot=0., glut=0.):
    glut > .02 and P.halo(x, y - 40 * s, 620 * s, (255, 214, 120), .75 * glut); tp(P, "ehrenstuhl", x, y, s, tint, rot, sh=.45); a = rad(rot); d = 349 * s; P.label(nr, x + d * sn(a), y - d * cs(a), int(128 * s), (150, 30, 50))
def bank(P, x, y, s=1., mood="sad", R=104, look=(0, 0), dy=0.):      # Pluto auf der Anklagebank
    pluto(P, x, y - 168 * s - dy, R * s, mood, look); tp(P, "anklagebank", x, y, .84 * s, (.92, .9, .94), sh=.45)
def brief(P, x, y, s, auf=0., rot=0., glanz=0.):      # Umschlagmitte liegt bei (x, y)
    glanz > .02 and P.halo(x, y, 640 * s, (255, 210, 130), glanz); a = rad(rot); q = 158 * s; tp(P, "brief_kaktus", x + q * sn(a), y - q * cs(a), s, rot=rot, frame=int(38 * cl(auf)) // 2 * 2, sh=.45)
def waage(P, x, y, s, k, links, rechts):
    """(x, y) = Drehpunkt; links/rechts(px, py) zeichnen die Last, (px, py) = Schalenboden"""
    px = 273 * s; fu = 1200 / 4.4; tp(P, "balkenwaage_fuss", x, y + 1.75 * fu * s * .996, s, sh=.4); w = 17 * k; a = rad(w); L = 2.2 * 1400 / 5.2 * s
    for q, last in ((-1, links), (1, rechts)):
        hx, hy = x + q * L * cs(a), y + q * L * sn(a); sc = s * 1.02; u = 900 / 2.9 * sc; cy = hy + .18 * 269 * s + 1.10 * u; tp(P, "balkenwaage_schale", hx, cy, sc, sh=.3); last(hx, cy + .70 * u)
    tp(P, "balkenwaage_balken", x, y, s, rot=w, sh=.3)
def eis(P, x, y, s, i=0, rot=0., tint=(1.05, 1.0, .95)): tp(P, "ringeis", x, y, s, tint, rot, phase=i * .37, sh=.25)
_RE = np.random.default_rng(17); _EP = _RE.uniform(0, 1, (64, 5))
def eisstrom(P, cx, cy, rx, ry, n, vorn, tempo=.10, gr=1., breit=.16, frei=None):
    """Eisbrocken laufen auf Plutos Bahn mit; vorn = True nur die vordere Haelfte"""
    for i in range(n):
        q, r, g, w, _ = _EP[i]; a = 2 * pi * (q + P.t * tempo * (.8 + .4 * w)); k = 1 + breit * (r * 2 - 1); x, y = cx + rx * k * cs(a), cy + ry * k * sn(a)
        if frei and math.hypot(x - frei[0], y - frei[1]) < frei[2]: continue
        if (sn(a) > 0) == vorn: eis(P, x, y, (.10 + .17 * g) * gr * (1 + .30 * sn(a)), i, P.t * 40 * (w - .5))
_KO = None
def koepfe(P, x0, y0, br, k, t0):
    """10'000 Punkte (125 x 80), genau 424 davon werden gelb; k = Anteil schon sichtbar, t0 = ab hier gehen die 424 an"""
    global _KO
    if _KO is None: o = np.random.default_rng(5).permutation(10000); m = np.zeros(10000, int); m[o[:424]] = np.arange(1, 425); _KO = m.reshape(80, 125)
    d = br / 125; X, Y, z = P.xy(x0, y0); D = d * z; q = eout((P.t - t0) / .75) * 424 if P.t > t0 else 0
    for j in range(80):
        yy = Y + (j + .5) * D
        if not 0 <= yy < H: continue
        for i in range(int(125 * k)):
            n = _KO[j, i]; an = 0 < n <= q; xx = X + (i + .5) * D
            if 0 <= xx < W and not an: cv2.circle(P.img, (int(xx * 8), int(yy * 8)), int(D * .30 * 8), (150, 112, 92), -1, cv2.LINE_AA, 3)
    for j, i in zip(*np.nonzero(_KO)):
        if _KO[j, i] <= q and i < 125 * k: c = (int((X + (i + .5) * D) * 8), int((Y + (j + .5) * D) * 8)); cv2.circle(P.img, c, int(D * (.62 + .16 * sn(P.t * 7 + i * .09 + j * .07)) * 8), (40, 205, 255), -1, cv2.LINE_AA, 3)
@rand
def wueste(P, y=1080, s=.82, abend=0., tint=None):
    o = (70, 142, 226), (255, 214, 160); q = (22, 16, 66), (226, 104, 84); m = lambda a, b: tuple(lerp(u, v, abend) for u, v in zip(a, b)); himmel(P, m(o[0], q[0]), m(o[1], q[1]), 1., -50, 900); abend > .3 and (sterne(P, abend, 130, 620, 21), flirren(P, .7 * abend, (255, 190, 170), 420, 1000))
    f = tint or (lerp(1., .78, abend), lerp(1., .62, abend), lerp(1., .70, abend)); tp(P, "arizona", 540, y, s, f); sp = prop("arizona")["spr"][0]; X, Y, z = P.xy(540, y); u = int(Y + (sp.h / 2 - 5) * s * z); x0, x1 = max(0, int(X - sp.w / 2 * s * z)), min(W, int(X + sp.w / 2 * s * z))
    if 0 < u < H and x1 > x0 + 4: c = P.img[u - 3:u, x0:x1].astype(np.float32).mean(0); P.img[u - 1:, x0:x1] = (c[None] * np.linspace(1, .6, H - u + 1)[:, None, None]).astype(np.uint8)
REGEL = ("Um die Sonne", "Rund", "Bahn frei")
def tafel(P, x, y, s, zeiten, stand=(), titel="3 REGELN"):
    """zeiten[i] = Zeile i erscheint; stand[i] = (zeit, 'haken'|'kreuz')"""
    tp(P, "wachtafel", x, y, s, sh=.45); P.label(titel, x, y - 285 * s, int(92 * s), GOLD)
    for i, q in enumerate(REGEL):
        yy = y + (-120 + 175 * i) * s; 
        if P.t < zeiten[i]: continue
        kx = x - 215 * s; kurve(P, [(kx - 42 * s, yy - 42 * s), (kx + 42 * s, yy - 42 * s), (kx + 42 * s, yy + 42 * s), (kx - 42 * s, yy + 42 * s), (kx - 42 * s, yy - 42 * s)], (255, 255, 255), 9 * s + 1); sz = int(58 * s); P.label(q, x - 145 * s + S3.F(sz).getlength(q) / 2, yy, sz, (255, 255, 255), zeiten[i])
        if i < len(stand) and P.t > stand[i][0]: e = pop(P.t, stand[i][0], .3, 2.4); tp(P, stand[i][1], kx + 6 * s, yy - 8 * s, .30 * s * e, sh=.3)
def blitzlicht(P, t, zeiten):
    for i, (q, x, y) in enumerate(zeiten):
        e = (t - q) / .30
        if 0 <= e < 1: P.halo(x, y, 330, (255, 255, 255), (1 - e) * .9); [linie(P, (x - 110 * cs(b), y - 110 * sn(b)), (x + 110 * cs(b), y + 110 * sn(b)), 5, (255, 255, 255), (1 - e)) for b in (.3, 1.87)]
def asteroiden(P, cx, cy, rx, ry, n, tempo, vorn, s=.10):
    for i in range(n): q, r, g, w, _ = _EP[i + 20]; a = 2 * pi * (q + P.t * tempo); k = 1 + .05 * (r * 2 - 1); (sn(a) > 0) == vorn and tp(P, "asteroid", cx + rx * k * cs(a), cy + ry * k * sn(a), s * (.6 + .8 * g), (1.25, 1.2, 1.2), phase=i * .4, sh=.2)
def urkunde(P, x, y, s, t, t1, t2, t3):
    """Gesetzblatt mit Siegel"""
    a, b = 380 * s, 300 * s; poly(P, [(x - a + 14, y - b + 24), (x + a + 14, y - b + 24), (x + a + 14, y + b + 24), (x - a + 14, y + b + 24)], (40, 20, 20), .35); poly(P, [(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)], (255, 246, 224)); [kurve(P, [(x - a + d, y - b + d), (x + a - d, y - b + d), (x + a - d, y + b - d), (x - a + d, y + b - d), (x - a + d, y - b + d)], (200, 150, 50), w) for d, w in ((18, 7), (32, 3))]
    def z_(txt, yy, sz, col, q):
        if t > q: P.label(txt, x, yy, sz, col, q)
    def d_(txt, yy, sz, col, q):      # dunkle Schrift ohne Rand
        if t > q: F_ = S3.F(int(sz)); from PIL import Image, ImageDraw; w = int(F_.getlength(txt)) + 20; im = Image.new("RGBA", (w, int(sz * 1.6)), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, int(sz * 1.25)), txt, font=F_, fill=(*col, 255), anchor="ls"); A = np.array(im)[..., [2, 1, 0, 3]].copy(); X, Y, z = P.xy(x, yy); S3.blit(P.img, S3.Spr(A), X, Y, z, 0, ss(q, q + .2, t))
    d_("GESETZ", y - 205 * s, 92 * s, (150, 34, 44), -9); d_("Staat Arizona, 2024", y - 128 * s, 44 * s, (110, 90, 80), t1); d_("Pluto ist der", y - 42 * s, 66 * s, (44, 34, 70), t2); d_("offizielle Planet", y + 38 * s, 74 * s, (44, 34, 70), t3); d_("von Arizona", y + 118 * s, 66 * s, (44, 34, 70), t3 + .45)
    kreis(P, x + 280 * s, y + 212 * s, 78 * s, (214, 44, 54)); kreis(P, x + 280 * s, y + 212 * s, 60 * s, (240, 80, 80)); tp(P, "kaktus", x + 280 * s, y + 210 * s, .10 * s, (.5, .8, 1.1), frame=0)

# ------------------------------------------------------------------ Regie
def direct(V):
    Z = worte(V); T = V.dur; HK, KL, RE, KO, UR, EN = (Z[k] for k in ("hook", "klage", "regeln", "konter", "urteil", "ende"))
    tB1, tB2 = RE("Bestanden") - .02, RE("Bestanden", 2) - .02; tX = RE("Eisbrocken") + .05; tEL = KO("Elefant") - .02; tWZ = KO("Würfelzucker") - .02; tHA = UR("Urteil") + .30; tZW = UR("Zwergplanet") + .05; tAUF = EN("öffnet") + .05

    tWB = KO("zusammen") + .22
    def hook(P, t, oxi):
        h = HK; c1, c2, c3 = h[1] - .14, h("Platz") - .16, h[2] - .16; Q = P.teil(0, c1, None, "links")
        if Q:      # Pressekonferenz
            himmel(Q, (18, 20, 74), (64, 60, 170), 1., -100, 1300); Q.strahlen(700, 620, 1000, (150, 170, 255), 16, .22, 9); blitzlicht(Q, t, ((.10, 110, 420), (.62, 960, 330), (1.25, 90, 700), (1.9, 980, 900), (2.5, 160, 380)))
            hp = 34 * abs(sn(t * 5.2)); pluto(Q, 745, 735 - hp, 200, "happy" if t < h("Planeten") else "love", (-6, 1)); tp(Q, "chef_talk", 300, 965, 1.18, foot=True, sh=.35); tp(Q, "rednerpult", 300, 905, .50, sh=.45); Q.tag("NASA-Chef", 300, 1098, 50, "blau", -9)
            tk = h("Planeten") - .12; k = pop(t, tk, .4, 1.6); k > .02 and tp(Q, "krone", 750, 735 - hp * .4 - 290 - 330 * (1 - min(1, k)), .46, rot=5 * sn(t * 5), sh=.3); Q.burst(745, 470, tk + .25, 12, "star", 360, .8, 3)
            Q.word("PLUTO ZURÜCK?", 540, 268, 150, -.7, h("wieder") + .1, "gold", .01, "pop"); Q.word("WIEDER PLANET?", 540, 268, 142, h("wieder") + .25, None, "cream", .012, "pop"); oxi_an(Q, 560, 1178, .50)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # der Gerichtssaal
            saal(Q, mood="wow"); richter(Q, "talk"); hm = h("Gericht") + .10; r_ = -38 * (1 - eout((t - hm + .12) / .12)) if t > hm - .12 else -38 - 6 * sn(t * 6); tp(Q, "hammer_richter", 770, 592, .42, rot=-r_ * .9, sh=.35); Q.burst(700, 615, hm, 20, "spark", 260, .5, 6)
            bank(Q, 875, 1040, .88, "sad", look=(-6, -2)); Q.word("VOR GERICHT!", 540, 268, 150, h("vor") - .05, None, "gold", .014, "pop"); oxi_an(Q, 225, 1175, .76); Q.tag("Anwalt Oxi", 250, 610, 50, "orange", h("Oxi") - .05)
        Q = P.teil(c2, c3, "rechts", "links")
        if Q:      # der leere Stuhl
            saal(Q, (.40, .34, .36), False, dunkel=.35); schein(Q, (600, -60), (600, 1080), 60, 330, (255, 230, 160), .55); stuhl(Q, 620, 760, .86, "9", glut=.9); pluto(Q, 190, 930 - 14 * abs(sn(t * 5)), 100, "love", (6, -5)); Q.word("PLATZ 9", 540, 262, 170, h("Platz") - .02, None, "gold", .018, "pop"); flirren(Q, .8, (255, 224, 150)); Q.tag("frei", 285, 690, 60, "gruen", h("neun")); oxi_an(Q, 905, 1168, .42)
        Q = P.teil(c3, None, "rechts")
        if Q:      # Beweise und ein Brief
            saal(Q, (.50, .44, .48), True, dunkel=.15); tb, tl = h("Beweise") - .08, h("Brief") - .12; Q.strahlen(740, 660, 800, (255, 220, 140), 14, .22 * ss(tl, tl + .2, t), 16)
            for i, (x, y, r, n) in enumerate(((610, 660, -9, "handbuch"), (790, 700, 6, "buch"), (945, 650, 12, "handbuch"))): k = pop(t, tb + .12 * i, .34, 2.2); g = ss(tl - .1, tl + .1, t); k > .02 and tp(Q, n, x, lerp(y, 1060, g), .74 * k * (1 - .50 * g), (1, 1, 1) if i != 2 else (.55, .8, 1.2), r, 0, sh=.4)
            k = pop(t, tl, .42, 2.0); k > .02 and brief(Q, 735, 660 + 10 * sn(t * 3), .58 * k, 0., -7 + 4 * sn(t * 4), .5); Q.word("BEWEISE!", 540, 262, 165, tb, h("Und") - .08, "cream", .014, "pop"); Q.word("UND EIN BRIEF?", 540, 262, 138, h("Und") + .02, None, "gold", .012, "pop"); oxi_an(Q, 275, 1180, .88)
        ruhig(P, .74); nachhall(P)

    def klage(P, t, oxi):
        h = KL; c1, c2 = h[1] - .14, h("Die") - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # der Anklaeger misst nach: Pluto und Mond im echten Verhaeltnis (2377 : 3475 km)
            saal(Q, (.46, .40, .46), False, dunkel=.25); tm = h("sogar") - .15; k = pop(t, tm, .5, 1.3); w = h("winzig"); q = 1 - .10 * math.exp(-max(0, t - w) * 5) * (t > w); RM = 190; RP = RM * 2377 / 3475; py = 745
            tp(Q, "forscher_point", 150, 1085, 1.15, foot=True, flip=False, sh=.4); Q.tag("Ankläger", 165, 530, 48, "rot", h.a + .15)
            xp = lerp(600, 455, ss(tm - .1, tm + .35, t)); pluto(Q, xp, py - RP, RP * q, "wow" if w < t < tm else "sad", (-5, 1)); Q.dim(xp - RP, xp + RP, py + 48, w - .05); Q.label("2377 km", xp, py + 105, 50, (255, 255, 255), w + .1)
            if k > .02: Q.halo(815, py - RM, RM * 1.6, (190, 206, 255), .4); Q.planet("moon", 815 + 500 * (1 - min(1, k)), py - RM, RM, lon=8 * sn(t), lat=5, sun=(-38, 24)); Q.eyes(815 + 500 * (1 - min(1, k)), py - RM, RM, "happy", t, (-6, 2)); Q.dim(815 - RM, 815 + RM, py + 48, tm + .35); Q.label("3475 km", 815, py + 105, 50, (255, 255, 255), tm + .4)
            Q.word("WINZIG!", 540, 262, 175, w - .05, h("Er") - .05, "rot", .016, "pop"); Q.word("KLEINER ALS DER MOND", 540, 262, 120, h("kleiner") - .08, None, "cream", .010, "pop"); brief(Q, 790, 1085, .20, 0., -6); oxi_an(Q, 940, 1172, .38)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # drei Regeln
            saal(Q, mood="wow"); tp(Q, "richter_point", 190, 1100, 1.35, foot=True, sh=.4); z = h("drei") - .05; tafel(Q, 670, 745, .86, (z, z + .22, z + .44)); Q.word("EGAL!", 540, 262, 185, h("Egal") - .04, h("Es") + .1, "rot", .016, "pop"); Q.word("NUR 3 REGELN!", 540, 250, 145, h("nur") - .05, None, "gold", .012, "pop"); brief(Q, 385, 1110, .20, 0., 5); oxi_an(Q, 935, 1172, .48)
        Q = P.teil(c2, None, "rechts")
        if Q:      # Merkur und Jupiter im echten Verhaeltnis: beide Planeten
            himmel(Q, (30, 16, 74), (128, 60, 110), 1., -100, 1300); sterne(Q, .9, 130, 1200, 6); Q.strahlen(660, 640, 950, (255, 206, 150), 14, .18, 8); R = 285; rm = R * 4879 / 139820; x = 690; y = 690
            Q.halo(x, y, R * 1.5, (255, 200, 140), .4); Q.planet("jupiter", x, y, R, lon=t * 12, lat=6, sun=(-38, 24)); Q.eyes(x, y, R, "happy", t, (-6, 2)); mx, my = 210, 700; Q.halo(mx, my, 70, (255, 230, 200), .6); Q.planet("mercury", mx, my, rm, lon=t * 20); kurve(Q, ell(mx, my, 40, 40), (255, 255, 255), 5, .8); Q.pfeil(210, 590, 210, 645, 12, (255, 255, 255), 1., c2 + .2)
            Q.tag("Merkur", 210, 545, 50, "grau", c2 + .15); Q.tag("Jupiter", 690, 1020, 50, "orange", c2 + .15); tg = h("Grösse") - .05; [(k := pop(t, tg + .25 + .18 * i, .32, 2.4)) > .02 and tp(Q, "haken", a, b, .34 * k, rot=4 * sn(t * 4 + i), sh=.35) for i, (a, b) in enumerate(((215, 820), (965, 440)))]
            Q.word("GRÖSSE? EGAL!", 540, 262, 145, tg, None, "gold", .012, "pop"); Q.tag("Beide sind Planeten", 540, 392, 48, "gruen", h("ist") - .05); oxi_an(Q, 340, 1174, .48)
        ruhig(P, .74); nachhall(P)

    def regeln(P, t, oxi):
        h = RE; c1, c2, c3, c4 = h[1] - .14, h[2] - .16, h[3] - .16, h[4] - .14
        Q = P.teil(h.a, c1, None, "links")
        if Q:      # Regel 1: er kreist um die Sonne
            himmel(Q, (10, 12, 46), (40, 50, 130), 1., -100, 1300); sterne(Q, 1., 150, 1250, 31); cx, cy, rx, ry = 560, 660, 400, 180; w = -2.2 + (t - h.a) * 1.55; px, py = cx + rx * cs(w), cy + ry * sn(w); kurve(Q, ell(cx, cy, rx, ry), (130, 150, 230), 7, .7, .4)
            def sonne(): Q.halo(cx + 60, cy, 270, (255, 190, 80), .8); Q.planet("sun", cx + 60, cy, 98, lon=t * 14); Q.eyes(cx + 60, cy, 98, "happy", t)
            def plu(): Q.trail([(cx + rx * cs(w - .9 + .09 * i), cy + ry * sn(w - .9 + .09 * i)) for i in range(11)], (255, 190, 140), 24, .8); pluto(Q, px, py, 66 * (1 + .25 * sn(w)), "happy", (4 if sn(w) < 0 else -4, 0))
            (plu(), sonne()) if sn(w) < 0 else (sonne(), plu()); Q.tag("Regel 1", 540, 385, 52, "blau", h.a + .1); Q.word("UM DIE SONNE", 540, 262, 150, h("um") - .1, None, "cream", .012, "pop"); Q.stempel("BESTANDEN", 560, 1030, tB1, farbe="gruen", sz=96, rot=-7); oxi_an(Q, 165, 1172, .52)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # Regel 2: passt genau durch das runde Loch
            saal(Q, (.50, .44, .50), False, dunkel=.15); X, Y, s = 560, 760, .86; RL = .98 * 297 * s; ly = Y - .25 * 297 * s; ta = c1 + .25; tp0 = h("rund") - .15; k = ss(tp0, tp0 + .62, t)
            if tp0 - .12 < t < tp0 + .40: pluto(Q, X + 250 * (1 - k), ly, lerp(120, RL * .86, k), "happy")
            tp(Q, "lochwand", X, Y, s, sh=.5)
            if t >= tp0 + .40: pluto(Q, X, ly + 6 * sn(t * 3), lerp(RL * .80, RL * 1.02, ss(tp0 + .40, tp0 + .75, t)), "happy")
            if t < tp0 + .5: e = cl((t - ta) / .28); g = ss(tp0 - .05, tp0 + .25, t); tp(Q, "asteroid", X + (-420 * (1 - eout(e))) + (16 * sn(t * 38) if e >= 1 and g < .1 else 0) - 760 * g, ly + 260 * g, 1.16, (1.2, 1.15, 1.15), 60 * g, 8, sh=.4)
            t < tp0 and Q.tag("nicht rund", X, ly + 10, 54, "rot", ta + .25); Q.tag("Regel 2", 540, 385, 52, "blau", c1 + .05); Q.word("RUND SEIN", 540, 262, 165, h("rund") - .1, None, "cream", .014, "pop"); Q.burst(X, ly, tp0 + .45, 30, "star", 480, .9, 4); Q.stempel("BESTANDEN", 470, 1000, tB2, farbe="gruen", sz=92, rot=-7); oxi_an(Q, 975, 1174, .38)
        Q = P.teil(c2, c3, "rechts", "links")
        if Q:      # zwei von drei, der Stuhl ist fast da
            saal(Q, mood="happy"); tafel(Q, 775, 690, .74, (-9, -9, -9), ((-9, "haken"), (-9, "haken"))); Q.word("2 VON 3!", 540, 262, 170, h("eine") - .15, None, "gold", .014, "pop"); brief(Q, 590, 1110, .20, 0., -5); q = h("Noch") + .1; pluto(Q, 800, 1085 - 26 * abs(sn(t * 7)), 84, "love", (-4, -3)); Q.burst(800, 560, q, 30, "confetti", 420, 1.2, 9); oxi_an(Q, 290, 1180, .88)
        Q = P.teil(c3, c4, "rechts", "links")
        if Q:      # Regel 3: mit dem Besen
            himmel(Q, (12, 30, 66), (30, 96, 130), 1., -100, 1300); sterne(Q, .9, 130, 1200, 41); [kurve(Q, [(-80, 830 + d - 60 * sn(0)), (300, 800 + d), (700, 800 + d), (1160, 840 + d)], (120, 190, 240), 7, .55) for d in (-150, 130)]; f = h("freiräumen"); x = lerp(230, 560, ss(c3, f + .6, t)); wi = 16 * sn(t * 9)
            for i in range(11): q, r, g, w, _ = _EP[i]; bx = x + 230 + 70 * (i % 4) + 50 * q + 26 * sn(t * 5 + i); by = 700 + 80 * (i // 4) + 50 * r; fl = ss(f - .1 + .05 * i, f + .7 + .05 * i, t) * (i % 3 == 0); eis(Q, bx + 300 * fl, by - 420 * fl, .16 + .15 * g, i, t * 50)
            pluto(Q, x, 740, 150, "wow", (6, 2)); tp(Q, "besen", x + 190, 800, .62, rot=-26 + wi, frame=0, sh=.4); Q.tag("Regel 3", 540, 385, 52, "blau", c3 + .05); Q.word("BAHN FREIRÄUMEN", 540, 262, 130, h("eigene") - .1, None, "cream", .012, "pop"); oxi_an(Q, 170, 1174, .50)
        Q = P.teil(c4, None, "rechts")
        if Q:      # ueberall Eis
            himmel(Q, (8, 16, 52), (26, 70, 124), 1., -100, 1300); sterne(Q, .8, 120, 1200, 44); cx, cy, rx, ry = 540, 700, 420, 250; w = 1.25 + .25 * (t - c4); kurve(Q, ell(cx, cy, rx, ry), (140, 180, 240), 6, .5); Q.halo(cx, cy, 120, (255, 200, 110), .8); Q.planet("sun", cx, cy, 34, lon=t * 12); eisstrom(Q, cx, cy, rx, ry, 64, False, .05, 1.25, .30); px, py = cx + rx * cs(w), cy + ry * sn(w)
            pluto(Q, px, py, 118, "sad" if t > h("vielen") else "wow", (3, -3)); eisstrom(Q, cx, cy, rx, ry, 64, True, .05, 1.25, .30, (px, py, 105)); k = pop(t, tX, .3, 2.6); k > .02 and tp(Q, "kreuz", 860, 905, .56 * k, rot=5 * sn(t * 5), sh=.45); Q.word("VOLLER EISBROCKEN!", 540, 262, 124, h("vielen") - .05, None, "eis", .010, "pop"); oxi_an(Q, 165, 1174, .50)
        ruhig(P, .74); nachhall(P)

    def konter(P, t, oxi):
        h = KO; c1, c2, c3, c4 = h("Ist") - .16, h[1] - .14, h("wären") + .22, h[2] + .06
        Q = P.teil(h.a, c1, None, "links")
        if Q:      # Einspruch
            saal(Q, (.56, .50, .56), True, mood="wow", dunkel=.10); ta = h("Asteroiden") - .2; ex, ey = 745, 720
            Q.bildschirm(h.a - 1, ex, ey, 560, 560, lambda R_: (himmel(R_, (8, 10, 40), (30, 50, 110), 1., -100, 1300), sterne(R_, 1., 120, 1100, 51), kurve(R_, ell(ex, ey + 40, 225, 120), (120, 190, 255), 6, .8), asteroiden(R_, ex, ey + 40, 225, 120, int(9 * ss(ta - .6, ta + .2, t)), .09, False, .075), R_.halo(ex, ey + 40, 130, (255, 200, 90), .9), R_.planet("sun", ex, ey + 40, 46, lon=t * 14), (lambda w: erde(R_, ex + 225 * cs(w), ey + 40 + 120 * sn(w), 78, "happy", 1., t * 30))(.6 + .55 * (t - h.a)), asteroiden(R_, ex, ey + 40, 225, 120, int(9 * ss(ta - .6, ta + .2, t)), .09, True, .075)))
            Q.word("EINSPRUCH!", 540, 262, 165, h.a + .12, ta - .1, "rot", .014, "pop"); Q.word("AUCH ASTEROIDEN!", 540, 262, 128, ta, None, "gold", .012, "pop"); Q.tag("Erdbahn", ex, 1055, 48, "blau", h("Erdbahn") - .05); oxi_an(Q, 265, 1180, .88)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # die Erde wackelt auf ihrem Stuhl
            saal(Q, mood="wow"); tw = h("kein") - .1; r_ = 9 * sn(t * 15) * ss(tw - .3, tw + .1, t); brief(Q, 455, 1120, .18, 0., 6); stuhl(Q, 715, 760, .88, "3", rot=r_); a = rad(r_); erde(Q, 715 + 60 * sn(a), 700, 150, "happy" if t < h("dann") else "wow", 1., t * 10, (-40, 20), (-4, 1)); Q.word("KEIN PLANET?", 540, 262, 150, tw, None, "rot", .012, "pop"); Q.word("UND DIE ERDE?", 540, 262, 142, h("Ist") + .02, tw - .1, "cream", .012, "pop"); oxi_an(Q, 265, 1180, .84)
        Q = P.teil(c2, c3, "rechts", "links")
        if Q:      # Erde wird Elefant
            himmel(Q, (18, 40, 110), (60, 130, 210), 1., -100, 1300); Q.strahlen(560, 690, 1100, (190, 226, 255), 18, .24, 12); k = pop(t, tEL, .42, 1.6); d = cl((t - tEL + .18) / .18)
            if t < tEL: erde(Q, 560, 700, 210 * (1 + .10 * sn(t * 30) * d + .12 * d), "happy" if t < h("Wäre") else "wow", 1., t * 12 + 500 * d * d, (-40, 20))
            else: tp(Q, "erdelefant", 560, 735, 1.02 * k, sh=.45)
            Q.burst(560, 700, tEL - .03, 40, "spark", 760, .6, 3); Q.word("DOCH!", 540, 262, 190, h("Doch") - .05, h("Wäre") + .1, "gruen", .018, "pop"); Q.word("EIN ELEFANT!", 540, 262, 138, tEL, None, "gold", .012, "pop"); Q.word("WÄRE DIE ERDE …", 540, 262, 130, h("Wäre") + .25, tEL - .3, "cream", .010, "pop"); oxi_an(Q, 920, 1172, .48)
        Q = P.teil(c3, c4, "rechts", "links")
        if Q:      # Waage: Elefant gegen Wuerfelzucker
            saal(Q, (.46, .40, .48), False, dunkel=.15); ta = h("Asteroiden", 2) - .1; kk = -1. * spring_(t - c3 - .2) 
            zs = [0, 0]
            def li(x, y): tp(Q, "erdelefant", x, y - 112, .42, sh=.3)
            def re_(x, y):
                zs[:] = [x, y]; g = ss(h("zusammen"), tWB, t)
                if g < 1: [tp(Q, "asteroid", x + (70 * sn(i * 2.4) + 20 * sn(t * 3 + i)) * (1 - g), y - 30 - (26 * (i % 4) + 10) * (1 - g), (.10 + .03 * (i % 3)) * (1 - .6 * g), (1.25, 1.2, 1.2), phase=i * .3, sh=.2) for i in range(12) if t > ta + .03 * i]
                if t > tWB: tp(Q, "zuckerwuerfel", x, y - 12, .052, frame=0, sh=.3)
            waage(Q, 540, 555, .53, kk, li, re_); q = pop(t, tWB + .12, .4, 1.5)
            if q > .05:
                gx, gy = 810, 925; linie(Q, (zs[0], zs[1]), (gx, gy - 100), 7, (255, 214, 120)); kurve(Q, ell(zs[0], zs[1] - 12, 30, 30), (255, 214, 120), 6); okular(Q, gx, gy, 140 * q, lambda R_: (himmel(R_, (40, 60, 130), (90, 130, 200), 1., 700, 1100), tp(R_, "zuckerwuerfel", gx, gy + 6, .36, frame=int(t * 30) % 60, sh=.3)))
            t > tWB and Q.tag("Asteroiden der Erdbahn", 852, 1120, 33, "grau", tWB + .2); Q.tag("Erde", 228, 1095, 52, "blau", c3 + .15); Q.word("AUF DER ERDBAHN", 540, 262, 128, ta, tWB - .12, "cream", .010, "pop"); Q.word("1 WÜRFELZUCKER!", 540, 262, 130, tWB, None, "gold", .012, "pop"); oxi_an(Q, 520, 1176, .42)
        Q = P.teil(c4, None, "rechts")
        if Q:      # Pluto gegen das Eis
            himmel(Q, (14, 22, 66), (40, 96, 150), 1., -100, 1300); sterne(Q, .9, 130, 1200, 61); Q.strahlen(700, 640, 1000, (150, 200, 255), 16, .16, 7); tv = h("viel") - .05; m = h("Plutos"); kk = lerp(-.25 + .06 * sn(t * 3), 1., 0) if t < tv else -.25 + 1.25 * spring_(t - tv); n = int(20 * ss(h("Eisbrocken") - .2, h("zusammen", 2) + .3, t))
            def li(x, y): pluto(Q, x, y - 72, 76, "happy" if t < tv else "sad", (5, 1))
            def re_(x, y):
                for i in range(n): r = i // 7; j = i % 7 - (3 if r < 1 else 2.5 if r < 2 else 2); q = t - (h("Eisbrocken") - .2 + .07 * i); eis(Q, x + j * 37 * (1 - .08 * r), y - 24 - 48 * r - 420 * (1 - eout(q / .25)), .18 + .04 * (i % 3), i, 20 * i)
            waage(Q, 540, 555, .53, kk, li, re_); Q.tag("Pluto", 228, 1095, 52, "orange", c4 + .15); Q.tag("Eis auf seiner Bahn", 815, 1095, 42, "blau", h("Eisbrocken")); Q.word("PLUTOS BAHN", 540, 262, 150, m - .1, tv - .1, "cream", .012, "pop"); Q.word("VIEL MEHR EIS!", 540, 262, 145, tv, None, "eis", .012, "pop"); oxi_an(Q, 490, 1178, .40)
        ruhig(P, .74); nachhall(P)

    def urteil(P, t, oxi):
        h = UR; c0, c1, c2, c3 = h("Zwergplanet") - .18, h[1] - .14, h("nur") - .14, h[2] - .14
        Q = P.teil(h.a, c0, None, "links")
        if Q:      # der Hammer faellt
            saal(Q, mood="wow"); richter(Q, "hold", 540, 850, .68); brief(Q, 745, 548, .17, 0., 4); e = (t - tHA + .16) / .16; r_ = 52 * (1 - cl(e) ** 2) if t < tHA else 8 * math.exp(-(t - tHA) * 7) * abs(sn((t - tHA) * 16)); s = 1.05; tp(Q, "hammer_richter", 690 + 90 * r_ / 52, 900 - 190 * r_ / 52, s, rot=r_ * .8, frame=0, sh=.5); Q.burst(560, 1000, tHA, 46, "spark", 620, .7, 5); staubring(Q, 560, 1000, tHA)
            Q.word("DAS URTEIL", 540, 262, 160, h("Urteil") - .1, None, "gold", .014, "pop"); oxi_an(Q, 165, 1174, .50)
        Q = P.teil(c0, c1, "rechts", "links")
        if Q:      # Zwergplanet; der Stuhl wird weggetragen
            saal(Q, mood="sad", dunkel=.1); g = ss(tZW + .15, c1, t); stuhl(Q, 885 + 420 * g, 690 - 12 * abs(sn(t * 11)) * (g > 0), .58, "9"); bank(Q, 480, 1000, 1.28, "sad", 118, (6, 2), 34); brief(Q, 735, 815, .19, 0., 5); Q.stempel("ZWERGPLANET", 462, 1010, tZW, sz=98, rot=-7); Q.word("ABGELEHNT!", 540, 262, 160, tZW - .1, None, "rot", .014, "pop"); oxi_an(Q, 960, 1176, .42)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # 2006: gelbe Karten
            himmel(Q, (16, 46, 72), (40, 120, 130), 1., -100, 1300); Q.strahlen(540, 500, 1100, (150, 220, 220), 16, .18, 8)
            for i, (x, s, d) in enumerate(((120, .62, .30), (330, .74, .05), (555, .86, .18), (770, .74, .0), (970, .62, .24))): k = back((t - h("Abgestimmt") + .1 - d) / .4, 1.4) if t > h("Abgestimmt") - .1 + d else 0; tp(Q, "stimmhand", x, 940 + 760 * (1 - k) + 12 * sn(t * 4 + i), s * 1.05, flip=i % 2 == 1, phase=i * .4, sh=.4)
            Q.word("ABSTIMMUNG", 540, 262, 150, h("Abgestimmt") - .08, None, "gold", .012, "pop"); Q.word("2006", 540, 430, 170, h("2006") - .05, None, "cream", .02, "pop"); oxi_an(Q, 540, 1180, .46)
        Q = P.teil(c2, c3, "rechts", "links")
        if Q:      # 424 von 10'000
            himmel(Q, (14, 24, 58), (26, 58, 96), 1., -100, 1300); t4 = h("424") + .05; tz = h("10'000"); koepfe(Q, 90, 440, 900, ss(c2 - .2, c2 + .5, t), t4); v = int(424 * eout((t - t4) / .75)) if t > t4 else 0; Q.count(f"{v}", 540, 262, 190, t4, tz - .25, "gold"); Q.word("VON 10'000", 540, 262, 165, tz - .1, None, "cream", .012, "pop"); Q.tag("1 Punkt = 1 Astronom", 540, 388, 42, "dunkel", c2 + .1); k = pop(t, tz, .35, 2.); k > .02 and (Q.halo(800, 1060, 230, (255, 200, 60), .5), Q.tag("nur 424 stimmten ab", 680, 1085, 54, "gold", tz)); oxi_an(Q, 190, 1176, .52)
        Q = P.teil(c3, None, "rechts")
        if Q:      # Warten auf eine neue Abstimmung
            saal(Q, (.38, .32, .40), False, dunkel=.45); schein(Q, (430, -60), (430, 1020), 50, 300, (190, 210, 255), .40); tp(Q, "parkbank", 430, 905, 1.05, sh=.45); pluto(Q, 430, 742 + 5 * sn(t * 2), 118, "sad", (6, -2)); ta = h("Bisher") - .05
            for i in range(3): u = ((t - c3) * .55 + i / 3) % 1; tp(Q, "kalenderblatt_leer", 830 - 120 * u + 40 * sn(u * 9 + i), 520 + 560 * u, .46 * (1 - .2 * u), (.95, .97, 1.), -12 + 70 * u * (1 if i % 2 else -1), frame=int(t * 24 + 9 * i) % 40, a=ss(0, .12, u) * (1 - ss(.82, 1, u)), sh=.3)
            Q.word("?", 830, 520, 190 * (1 + .05 * sn(t * 5)), c3 + .1, None, "rot", 0, "pop"); Q.word("NEUE ABSTIMMUNG?", 540, 262, 122, h("Eine") - .02, ta - .08, "cream", .010, "pop"); Q.word("NICHTS ANGEKÜNDIGT", 540, 262, 122, ta, None, "rot", .012, "pop"); flirren(Q, .6, (190, 210, 255)); oxi_an(Q, 905, 1176, .48)
        ruhig(P, .74); nachhall(P)

    def ende(P, t, oxi):
        h = EN; c1, c2, c3, c4 = h("Da") - .14, h[1] - .14, h[2] - .14, h[3] - .16
        Q = P.teil(h.a, c1, None, "links")
        if Q:      # Fall verloren?
            saal(Q, (.50, .44, .52), False, dunkel=.35); tp(Q, "richterpult", 840, 930, .46, (.94, .92, .95), sh=.45); brief(Q, 815, 695, .27, 0, 5 * sn(t * 6), .35 + .2 * sn(t * 6)); pluto(Q, 480, 800, 150, "sad", (-3, 4)); Q.word("VERLOREN?", 540, 262, 165, h("Fall") - .02, None, "rot", .014, "pop"); oxi_an(Q, 190, 1178, .66)
        Q = P.teil(c1, c2, "rechts", "zoom")
        if Q:      # der Brief geht auf
            saal(Q, (.44, .38, .46), True, mood="wow", dunkel=.15); au = ss(tAUF, tAUF + .75, t); Q.strahlen(620, 560, 1000, (255, 214, 130), 18, .40 * au, 18); Q.halo(620, 520, 620, (255, 200, 110), .8 * au); brief(Q, 630, 880, .84 * (1 + .02 * sn(t * 5)), au, 2.5 * sn(t * 3)); Q.burst(620, 560, tAUF + .35, 40, "star", 620, 1.2, 8); Q.word("DER BRIEF!", 540, 262, 165, h("öffnet") - .05, None, "gold", .014, "pop"); oxi_an(Q, 165, 1178, .62)
        Q = P.teil(c2, c3, "zoom", "links")
        if Q:      # Abend in Arizona, die Sternwarte
            wueste(Q, 1080, .82, .9); te = h("entdeckt") - .1; tp(Q, "observatory", 330, 790, 1.02, (.90, .80, .84), frame=0, sh=.4); px, py = 800, 540; k = pop(t, te - .35, .5, 1.5); vx, vy = lerp(300, px, ss(c2, te - .1, t)), lerp(330, py, ss(c2, te - .1, t)) - 60 * sn(3.1 * ss(c2, te - .1, t)); schein(Q, (275, 600), (vx, vy), 10, 60, (200, 220, 255), .34); k > .02 and pluto(Q, px, py, 104 * k, "happy", (-5, 3)); tp(Q, "kaktus", 955, 905, .50, (.66, .62, .66), sh=.35); brief(Q, 590, 1095, .24, 1., -6)
            Q.word("ARIZONA", 540, 262, 185, h("Arizona") - .06, te - .12, "gold", .016, "pop"); Q.word("HIER ENTDECKT!", 540, 262, 140, te, None, "cream", .012, "pop"); Q.tag("1930", px, py + 155, 62, "orange", te + .25); [schnuppe(Q, q_, x_, 360 + 30 * i_, 340, 120) for i_, (q_, x_) in enumerate(((c2 + .15, 120), (c2 + .75, 480), (c2 + 1.25, 200), (h("wo") + .3, 560)))]; oxi_an(Q, 800, 1178, .44)
        Q = P.teil(c3, c4, "rechts", "links")
        if Q:      # das Gesetz
            wueste(Q, 1110, .82, 0.); tp(Q, "kaktus", 85, 930, .46, sh=.35); to = h("offizielle"); pu = 1 + .03 * math.exp(-max(0, t - to) * 4) * (t > to); Q.wolken(190, 330, 620, 6, .80, .85, 3); flirren(Q, .9, (255, 236, 200), 560, 1190); urkunde(Q, 575 + 9 * sn(t * 2.1), 690 + 10 * sn(t * 2.9), 1.10 * pu * lerp(.94, 1.03, ss(c3, c4, t)), t, h("2024") + .1, h("Pluto", 2) - .05, to - .05); t < h("Pluto", 2) + .1 and Q.tag("§", 575, 765, 118 * (1 + .06 * sn(t * 6)), "gold", h("steht") - .9, h("Pluto", 2) - .25, 8 * sn(t * 3.4)); hp = 40 * abs(sn((t - to) * 6)) * (t > to); pluto(Q, 640, 1092 - hp, 78, "happy" if t < to else "love", (-4, -4)); Q.burst(560, 560, to + .1, 60, "confetti", 760, 1.6, 7); Q.word("SEIT 2024", 540, 245, 145, h("2024") - .05, h("Pluto", 2) + .1, "gold", .014, "pop"); Q.word("PLANET VON ARIZONA!", 540, 245, 118, to - .05, None, "gold", .012, "pop"); oxi_an(Q, 110, 1180, .42)
        Q = P.teil(c4, None, "rechts")
        if Q:      # Umzug
            wueste(Q, 1110, .82, 0.); Q.sonne(165, 420, 62); tp(Q, "kaktus", 1000, 760, .58, sh=.35); stuhl(Q, 745, 800, .84, "9", glut=.35); th = h("Pluto", 3) - .1; pluto(Q, 745, 775 - 20 * abs(sn(t * 6)), 124, "happy" if t < th else "love", (-4, 2), pop(t, th, .45, 1.5)); k1 = pop(t, h("Koffer") - .1, .36, 2.0); [tp(Q, "koffer", x, y, s_ * k1, tt, r, 0, sh=.45) for x, y, s_, tt, r in ((930, 1085, .44, (1, 1, 1), 4), (600, 1110, .36, (1.5, .95, .55), -5))] if k1 > .02 else None
            Q.word("PACK DIE KOFFER!", 540, 250, 128, h("Pack") - .05, h("Wir") - .12, "cream", .010, "pop"); Q.word("HALLO ARIZONA!", 540, 250, 128, h("Wir") - .02, None, "gold", .010, "pop"); Q.burst(700, 560, h("Wir"), 50, "confetti", 700, 1.7, 11); oxi_an(Q, 290, 1182, .88)
        ruhig(P, .74); nachhall(P)

    return dict(
        mood="epic", counter=None, theme=dict(hook="space", klage="pp_saal", regeln="cold", konter="pp_saal", urteil="teal", ende="pp_az"), trans=dict(klage="left", regeln="left", konter="left", urteil="left", ende="left"),
        scenes=dict(hook=hook, klage=klage, regeln=regeln, konter=konter, urteil=urteil, ende=ende),
        cam=[(0, (0, 0, 1.0)), (HK[2] - .3, (0, 0, 1.02)), (HK[2], (0, 0, 1.0)), (UR[2] - .2, (0, 0, 1.0)), (EN.a - .4, (0, 0, 1.04)), (EN.a, (0, 0, 1.0)), (T, (0, 0, 1.03))], shake=[(HK("Gericht") + .10, 8), (tB1, 8), (tB2, 8), (tX, 9), (tEL, 10), (tHA, 18), (tZW, 12)], blur=[], warp=[], flash=[(tHA, .12), (tEL, .10)],
        oxi=oxi_plan(V, [(0, (560, 1178, .50), "up", "joy", dict(zu=(745, 640), huepf=True)), (HK("machen"), None, "thumbs", "happy", dict(zu=(745, 640))), (HK[1] - .1, (225, 1175, .76), "hips", "happy", dict(zu=(560, 700))), (HK("vor") - .1, None, "point", "think", dict(zu=(540, 620))), (HK("Platz") - .1, (905, 1168, .42), "pointL", "wow", dict(zu=(620, 700))), (HK[2] - .1, (275, 1180, .88), "up", "joy", dict(zu=(640, 760), huepf=True)), (HK("Und") - .05, None, "side", "wow", dict(zu=(740, 660))),
                         (KL.a, (940, 1172, .38), "sideL", "meh", dict(zu=(500, 700))), (KL("winzig"), None, "shrug", "wow", dict(zu=(560, 700))), (KL("kleiner"), None, "think", "think", dict(zu=(700, 640))), (KL[1] - .1, (935, 1172, .48), "sideL", "wow", dict(zu=(660, 720))), (KL("drei"), None, "up", "joy", dict(zu=(660, 720))), (KL("Die") - .1, (340, 1174, .48), "point", "happy", dict(zu=(680, 660))), (KL("nicht"), None, "thumbs", "joy", dict(zu=(600, 660), huepf=True)),
                         (RE.a, (165, 1172, .52), "point", "think", dict(zu=(560, 690))), (tB1, None, "up", "joy", dict(zu=(560, 800), huepf=True)), (RE[1] - .1, (975, 1174, .38), "sideL", "think", dict(zu=(560, 700))), (tB2, None, "up", "joy", dict(zu=(560, 800), huepf=True)), (RE[2] - .1, (290, 1180, .88), "point", "joy", dict(zu=(780, 720), huepf=True)), (RE("drin") - .1, None, "up", "love", dict(zu=(800, 900))), (RE[3] - .1, (170, 1174, .50), "point", "happy", dict(zu=(560, 740))), (RE[4] - .1, None, "think", "wow", dict(zu=(560, 760))), (tX, None, "shock", "wow", dict(zu=(700, 800), huepf=True)),
                         (KO.a, (265, 1180, .88), "up", "wow", dict(zu=(700, 700), huepf=True)), (KO("fliegen") - .1, None, "point", "joy", dict(zu=(740, 720))), (KO("Ist") - .1, (265, 1180, .84), "side", "think", dict(zu=(715, 700))), (KO("kein") - .1, None, "hips", "joy", dict(zu=(715, 700))), (KO[1] - .1, (920, 1172, .48), "sideL", "happy", dict(zu=(560, 700))), (tEL, None, "shock", "wow", dict(zu=(560, 700), huepf=True)), (KO("wären") - .1, (540, 1176, .44), "up", "wow", dict(zu=(540, 700))), (tWZ, None, "shock", "wow", dict(zu=(800, 860), huepf=True)), (KO[2] - .1, (490, 1178, .40), "think", "think", dict(zu=(700, 800))), (KO("viel"), None, "sad", "sad", dict(zu=(700, 860))),
                         (UR.a, (165, 1174, .50), "hug", "wow", dict(zu=(600, 700))), (tHA, None, "shock", "wow", dict(zu=(600, 860), huepf=True)), (UR("Zwergplanet") - .15, (960, 1176, .42), "sad", "sad", dict(zu=(480, 860))), (UR[1] - .1, (540, 1180, .46), "up", "think", dict(zu=(540, 700))), (UR("nur") - .1, (190, 1176, .52), "point", "wow", dict(zu=(600, 700))), (UR("10"), None, "shrug", "meh", dict(zu=(640, 760))), (UR[2] - .1, (905, 1176, .48), "think", "think", dict(zu=(560, 680))), (UR("Bisher"), None, "shrug", "sad", dict(zu=(520, 740))),
                         (EN.a, (190, 1178, .66), "sad", "sad", dict(zu=(480, 820))), (EN("verloren") + .25, None, "think", "think", dict(zu=(795, 680))), (EN("Da") - .1, (165, 1178, .62), "point", "wow", dict(zu=(620, 720))), (tAUF + .3, None, "up", "joy", dict(zu=(620, 600), huepf=True)), (EN[1] - .1, (800, 1178, .44), "pointL", "wow", dict(zu=(560, 620))), (EN("entdeckt"), None, "up", "joy", dict(zu=(780, 480))), (EN[2] - .1, (110, 1180, .42), "point", "think", dict(zu=(560, 690))), (EN("offizielle"), None, "up", "joy", dict(zu=(560, 690), huepf=True)), (EN[3] - .1, (290, 1182, .88), "up", "joy", dict(zu=(720, 760), huepf=True)), (EN("Wir") - .05, None, "point", "love", dict(zu=(740, 760), huepf=True)), (EN("um") + .3, None, "wave", "joy", dict(zu=(600, 700)))],
                     hops=[], spins=[], props=[["robe", HK[1] - .36, EN[3] - .15], ["cowboyhut", EN[3] - .10, T + 1]]),
        sfx=ton("pluto-planet-3d", dazu=[(HK("Gericht") + .08, "hit", .45), (tHA, "impact", .7), (tHA + .02, "hit", .6), (tEL - .5, "riser", .3)]))
def spring_(x): return 0. if x <= 0 else 1 - math.exp(-4.2 * x) * cs(2 * pi * 1.25 * x)
def staubring(P, x, y, t0):
    e = (P.t - t0) / .6
    if 0 < e < 1: kurve(P, ell(x, y, 60 + 420 * eout(e), 18 + 110 * eout(e)), (255, 226, 190), 14 * (1 - e) + 1, .7 * (1 - e))
