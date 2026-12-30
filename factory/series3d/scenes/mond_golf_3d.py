"""mond-golf-3d: Golf auf dem Mond (30.12.2026, Umbau von mond-golf). Meilenweit? 50 Jahre spaeter wird nachgemessen: 37 Meter.
Zum Wiederverwenden: golfer(P, x, y, s, t0) schlaegt genau bei t0 · gball() Golfball mit Gesicht · mond() Mondlandschaft · fenster() Inhalt in Fernseher/Monitor, auch schwarzweiss · band() Rollmassband mit laufender Skala · fluege() Wurf auf Erde und Mond mit echter Schwerkraft."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, W, H
from gewicht_3d import tp, himmel, ruhig, nachhall, linie, flirren, schnuppe, sterne, staub
from sonnenfahrt_3d import oxi_an, poly
from sonne_820_3d import kurve, ell, oxi_g, mix
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
S3.THEMES.update(mg_mond=((8, 9, 26), (26, 28, 62), (46, 50, 100), (20, 22, 52), (60, 66, 120)), mg_tag=((70, 150, 232), (176, 218, 248), (190, 226, 250), (110, 170, 230), (230, 240, 250)))
GOLD, WEISS = (255, 206, 92), (255, 255, 255)

# ------------------------------------------------------------------ Helfer
def bild(e, v=1.):      # e = Sekunden bis (-) oder nach (+) dem Treffer -> Bild im Schwung
    e *= v
    if e > 0: return min(47, 27 + e * 30)
    if e > -.17: return 27 + e * 30
    if e > -.38: return 21.4
    if e > -1.05: return lerp(6, 21, (e + 1.05) / .67)
    return 3 + 3 * sn(e * 4)
def golfer(P, x, y, s, t0, v=1., sh=.35, **k): tp(P, "golfer_mond", x, y, s, frame=int(round(max(0, bild(P.t - t0, v)))), sh=sh, **k)      # y = Mitte; Fuesse bei y + 315 s, Ball bei (x + 92 s, y + 338 s)
def tee(x, y, s): return x + 92 * s, y + 338 * s
def gball(P, x, y, r, mood=None, look=(0, 0), v=0., a=1., rot=0., sh=0., glut=.0):
    glut and P.halo(x, y, r * 3.2, (255, 240, 200), glut * a); tp(P, "golfball_neu", x, y, r / 318, frame=P.t * 30 * v, a=a, rot=rot, sh=sh); mood and P.eyes(x, y, r * 1.12, mood, P.t, look, a)
def mond(P, erde=(870, 430, 84), n=110, dy=0., tint=(1, 1, 1), boden=True):
    himmel(P, (4, 5, 18), (30, 31, 70), 1., -100, 1000); sterne(P, 1., n, 900 + dy, 7)
    if erde: P.halo(erde[0], erde[1], erde[2] * 2.2, (110, 170, 255), .5); P.planet("earth", *erde, lon=P.t * 5, sun=(-50, 14))
    if boden: tp(P, "moonfloor", 540, 1347 + dy, 1.08, tint)
def fenster(P, x, y, w, h, fn, farbe=(14, 16, 34), grau=0., zeilen=True):      # Inhalt im Rechteck, Rest abgeschnitten
    X, Y, z = P.xy(x, y); r = [int(v) for v in (X - w * z / 2, Y - h * z / 2, X + w * z / 2, Y + h * z / 2)]; a = max(0, r[1]), min(H, r[3]), max(0, r[0]), min(W, r[2])
    if a[1] - a[0] < 4 or a[3] - a[2] < 4: return
    alt = P.img.copy(); P.img[a[0]:a[1], a[2]:a[3]] = farbe[::-1]; fn(P); neu = P.img[a[0]:a[1], a[2]:a[3]].copy()
    if grau: g = cv2.cvtColor(neu, cv2.COLOR_BGR2GRAY).astype(np.float32); g = np.clip(g * 1.05 + np.random.default_rng(int(P.t * 15)).normal(0, 9, g.shape), 0, 255)[..., None]; neu = (neu * (1 - grau) + g * np.array((1.06, 1., .93)) * grau).clip(0, 255).astype(np.uint8)
    if zeilen: neu[::4] = (neu[::4] * .84).astype(np.uint8)
    P.img[:] = alt; P.img[a[0]:a[1], a[2]:a[3]] = neu
def spur(P, pts, *a): P.trail(list(pts)[::-1], *a)      # Punkte vom Ball weg nach hinten: vorn dick und hell, hinten duenn
def bogen(p0, p1, hoch, q): return lerp(p0[0], p1[0], q), lerp(p0[1], p1[1], q) - 4 * hoch * q * (1 - q)
def flug(P, p0, p1, hoch, q, r, col=(170, 232, 255), mood=None, n=14, l=.32, v=1.5, r1=None):      # Ball auf Wurfbahn mit Lichtspur
    if q <= 0: return p0
    q_ = min(1, q); x, y = bogen(p0, p1, hoch, q_); a = max(0, q_ - l) if q <= 1 else min(1, q_ - l + (q - 1)); r_ = lerp(r, r if r1 is None else r1, q_)
    if a < .995: spur(P, [bogen(p0, p1, hoch, lerp(q_, a, i / n)) for i in range(n)], col, max(5, r_ * .9), .8)
    gball(P, x, y, r_, mood, (3, -3), v if q < 1 else 0, glut=.35); return x, y
def treffer(P, x, y, t0, s=1.): staub(P, x, y, t0, (.86, .86, .95), 18, 230 * s, 130 * s, .42 * s, 1.1); P.burst(x, y, t0, 18, "spark", 300 * s, .5, 4)
def band(P, x0, y, x1, m1, hoehe=46, schritt=5, kasten=.24, a=1.):      # Massband von x0 (Haken) bis x1; m1 = Meter bei x1
    if abs(x1 - x0) < 8: return
    poly(P, [(x0, y - hoehe / 2 + 10), (x1, y - hoehe / 2 + 10), (x1, y + hoehe / 2 + 12), (x0, y + hoehe / 2 + 12)], (10, 10, 30), .45); poly(P, [(x0, y - hoehe / 2), (x1, y - hoehe / 2), (x1, y + hoehe / 2), (x0, y + hoehe / 2)], (255, 208, 52), a); poly(P, [(x0, y - hoehe / 2), (x1, y - hoehe / 2), (x1, y - hoehe / 2 + 7), (x0, y - hoehe / 2 + 7)], (255, 240, 168), a); px = (x1 - x0) / m1
    for i in range(int(m1) + 1): X = x0 + i * px; g = i % schritt == 0; linie(P, (X, y - hoehe / 2), (X, y - hoehe / 2 + (hoehe * .62 if g else hoehe * .34)), 5 if g else 3, (40, 34, 60))
    linie(P, (x0, y - hoehe * .75), (x0, y + hoehe * .75), 11, (222, 228, 240))
def fahne(P, x, y, s, txt, t0, k_=1., sz=46):      # Fahne steht mit dem Fuss bei (x, y); auf dem Mond weht nichts
    k = back((P.t - t0) / .4, 1.8) * k_
    if P.t < t0 or k < .05: return
    tp(P, "golffahne", x + 100 * s, y - 364 * s * k, s * k, frame=6, sh=.35); k > .6 and P.label(txt, x + 145 * s, y - (364 + 252) * s * k, sz, WEISS)
def fluege(t, g, h0, T0):      # Hoehe eines Balls, der immer wieder mit gleicher Kraft hochspringt; g = 1 Erde, 1/6 Mond; h0 = Hoehe auf der Erde
    T_ = T0 / g; u = (t / T_) % 1; return h0 / g * 4 * u * (1 - u)

def wort(P, *a, **k): k.setdefault("maxw", 930); P.word(*a, **k)
def luft(P, y0, y1, xb, r, t, n=70):      # Luftteilchen draengen sich vor dem Ball
    rr = np.random.default_rng(3)
    for i in range(n): x = (rr.uniform(0, 1300) - t * rr.uniform(150, 260)) % 1300 - 110; y = rr.uniform(y0, y1); d = math.hypot(x - xb, y - (y0 + y1) / 2); k = max(0, 1 - d / (r * 2.4)) if x > xb else 0; P.halo(x + 70 * k, y + (y - (y0 + y1) / 2) * k * .8, 26 + 14 * k, (255, 255, 255), .75)

# ------------------------------------------------------------------ Regie
def direct(V):
    Z = worte(V); T = V.dur; HK, SO, SC, AN, SW, SL, ME, MS, ER, BE, EN = (Z[k] for k in ("hook", "socke", "schlaeger", "anzug", "schwerkraft", "schlag", "meilen", "messung", "ergebnis", "becken", "ende"))
    T0 = HK("schlug") + .28; KLICK = SC("Kopf") + .22; T1 = AN("Hand") + .10; TV1 = SL("Fernsehen") + .55; PLOPP = SL("Krater") + .12; T2 = ME("trifft") + .22

    def hook(P, t, oxi):
        h = HK; c1 = h[1] - .16; Q = P.teil(0, c1, None, "links")
        if Q:      # Abschlag auf dem Mond
            mond(Q, (905, 560, 92)); gx, gy, s = 385, 745, .98; p0 = tee(gx, gy, s); tp(Q, "lander", 800, 935, .42, sh=.3); golfer(Q, gx, gy, s, T0); e = t - T0
            if e < 0: gball(Q, *p0, 24, sh=.4)
            else:
                treffer(Q, *p0, T0, .9); u = e / 2.1; q = 1 - (1 - cl(u)) ** 1.7; x, y = lerp(p0[0], 640, q), lerp(p0[1], 372, q) - 130 * sn(pi * q); r = lerp(30, 10, q)
                spur(Q, [(lerp(p0[0], 640, k), lerp(p0[1], 372, k) - 130 * sn(pi * k)) for k in np.linspace(q, max(0, q - .5) + .5 * ss(.9, 1.5, u), 16)], (150, 226, 255), 24, .8 * (1 - ss(.9, 1.5, u))); gball(Q, x, y, r, None, v=2, glut=.8); u > .92 and Q.halo(x, y, 90 + 30 * sn(t * 9), (255, 246, 214), .9)
            wort(Q, "GOLF AUF DEM MOND", 540, 262, 118, -.7, h("Angeblich") - .14, "cream", .0, "pop"); wort(Q, "MEILENWEIT?", 540, 258, 168, h("meilenweit") - .12, None, "gold", .022, "pop"); oxi_an(Q, 905, 1168, .56)
        Q = P.teil(c1, None, "rechts")
        if Q:      # das Massband rollt los, Oxi hinterher
            mond(Q, (955, 420, 52)); k = ss(h("Jahre"), h("nachgemessen") + .25, t); x0, x1 = 330, lerp(480, 850, k); y = 1010; band(Q, x0, y, x1, max(.5, (x1 - x0) / 27), 58, 5); tp(Q, "massband", x1 + 66, y - 50, .37 + .004 * sn(t * 40), frame=0, rot=3 * sn(t * 22) * (k < 1), sh=.45)
            gball(Q, 330, 932, 40, "wow", (6, -2), sh=.35); fahne(Q, 885, 850, .40, "?", h("jemand") - .1, 1, 70)
            wort(Q, "50 JAHRE SPÄTER", 540, 262, 128, h("50") - .06, None, "cream", .014, "pop"); wort(Q, "?? m", 500, 560, 250, h("Jahre"), None, "gold", .03, "pop"); oxi_an(Q, 165, 1168, .50)
        ruhig(P, .74); nachhall(P)

    def socke(P, t, oxi):
        h = SO; c1 = h("hat") - .12; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Landung, Kommandant winkt
            mond(Q, (400, 410, 54)); e = cl((t - h.a) / 1.1); ly = 700 - 260 * (1 - eout(e, 2)); tp(Q, "lander", 690, ly, .92, sh=.4); e < 1 and Q.halo(690, ly + 330, 170, (255, 200, 120), .8 * (1 - e)); staub(Q, 690, 1010, h.a + .55, (.86, .86, .95), 26, 420, 120, .6, 1.4)
            tp(Q, "ev1_wave", 285, 1105, 1.12, foot=True, sh=.35); Q.tag("Alan Shepard", 290, 1130, 50, "rot", h("Shepard") - .1); wort(Q, "APOLLO 14", 540, 262, 172, h("Apollo") - .08, None, "gold", .02, "pop"); oxi_an(Q, 925, 1168, .46)
        Q = P.teil(c1, None, "rechts")
        if Q:      # zwei Baelle huepfen in die Socke
            himmel(Q, (92, 32, 120), (246, 120, 130), 1., -100, 1300); Q.strahlen(540, 720, 1000, (255, 210, 190), 16, .20, 9); zb = h("Golfbälle") - .15; rein = h("Socke") - .12; sx, sy = 590, 810; wk = 5 * sn((t - rein) * 16) * math.exp(-max(0, t - rein) * 3.2) if t > rein else 0
            for i, x in enumerate((180, 865)):
                a = zb + i * .16; e = (t - rein - i * .20) / .42
                if t > a and e < 1:
                    X, Y = (x, 520 - 700 * (1 - eout((t - a) / .3, 2)) - 26 * abs(sn((t - a) * 6))) if e < 0 else bogen((x, 520), (sx - 58 + i * 8, sy - 270), 110, e); gball(Q, X, Y, lerp(104, 62, cl(e)), "happy", ((sx - x) / 60, 5), .6 if e > 0 else 0, sh=.3)
            dr = 1 - eout((t - c1) / .34, 2); q = 1 + .10 * math.exp(-max(0, t - rein - .42) * 6) * (t > rein + .42); tp(Q, "socke_gross", sx, sy - 700 * dr, .78 * q, frame=0, rot=wk, sh=.4)
            if t > rein + .62: [Q.halo(sx - 62 + d, sy - 40 + 130 * i, 60, (255, 255, 255), .22) for i, d in ((0, 0), (1, 14))]
            wort(Q, "2 GOLFBÄLLE", 540, 262, 150, zb, rein + .3, "cream", .018, "pop"); wort(Q, "IN EINER SOCKE!", 540, 262, 140, rein + .36, None, "gold", .014, "pop"); Q.burst(sx - 50, sy - 150, rein + .60, 22, "star", 330, 1., 5); oxi_an(Q, 955, 1168, .50)
        ruhig(P, .74); nachhall(P)

    def schlaeger(P, t, oxi):
        h = SC; c2 = h[1] - .20; Q = P.teil(h.a, c2, None, "links")
        if Q:      # aus dem Gesteinsgreifer wird ein Golfschlaeger
            himmel(Q, (14, 58, 96), (60, 170, 170), 1., -100, 1300); Q.strahlen(540, 700, 1000, (150, 240, 240), 16, .15, 7); z = ss(h("unten") - .25, h("unten") + .3, t); s = lerp(.80, 1.36, z); by = lerp(720, 450, z); bx = lerp(440, 370, z)
            gr = h("Werkzeugs"); gst = h("Mondgestein"); ab = h("unten") + .30; kipp = 9 * sn((t - gr) * 5) * ss(gr, gr + .3, t) * (1 - ss(gst + .8, gst + 1.1, t)); X = bx
            if z < .9: tp(Q, "boden_mond", 545, 1130, .92, a=1 - z, sh=0.); [tp(Q, "mondgestein", x, 1035 + y, .26, a=1 - z, rot=i * 40, sh=.3) for i, (x, y) in enumerate(((330, 10), (760, 24), (850, -30)))]
            e = t - ab
            if e < 0: tp(Q, "schaufelkopf", X, by, s, rot=kipp, sh=.3)
            else: tp(Q, "schaufelkopf", X - 900 * e, by - 500 * e + 1500 * e * e, s, rot=-260 * e, sh=.3)
            tp(Q, "mondstiel", X, by, s, rot=kipp, sh=.35); k = (t - KLICK + .32) / .32
            if k > 0: tp(Q, "eisenkopf", X + 620 * (1 - ein(k, 2)), by + 150 * (1 - ein(k, 2)), s, rot=50 * (1 - ein(k, 2)), sh=.35)
            Q.burst(X - 40, by + 340 * s, KLICK, 34, "spark", 480, .8, 4); Q.halo(X - 40, by + 340 * s, 420, (255, 246, 200), 1.1 * math.exp(-max(0, t - KLICK) * 5) * (t > KLICK))
            t < ab and (Q.tag("Stiel", 225, 560, 52, "dunkel", h("Stiel") - .05, ab - .2), Q.pfeil(305, 560, 392, 560, 13, WEISS, .9, h("Stiel")) if t < ab - .1 else None, Q.tag("Mondgestein-Schaufel", 730, 790, 46, "blau", gr - .05, ab - .2), t < ab - .1 and Q.pfeil(600, 838, 490, 965, 13, WEISS, .9, gr), t > gst and [tp(Q, "mondgestein", *bogen((760, 1040), (455, 985), 230, cl((t - gst - .12 * i) / .55)), .15, rot=t * 300) for i in range(1) if (t - gst) < .62])
            wort(Q, "SEIN SCHLÄGER", 540, 262, 138, h("Schläger") - .08, h("Eisen") - .25, "cream", .016, "pop"); wort(Q, "EISEN 6", 720, 500, 170, h("Eisen") - .08, None, "gold", .025, "pop"); oxi_an(Q, 905, 1168, .50)
        Q = P.teil(c2, None, "rechts")
        if Q:      # Oxi staunt
            himmel(Q, (120, 40, 20), (250, 160, 60), 1., -100, 1300); Q.strahlen(700, 640, 1000, (255, 230, 170), 14, .22, 16); r_ = 16 + 5 * sn(t * 2.4); [tp(Q, nm, 745, 765, .80, rot=r_, sh=.4) for nm in ("mondstiel", "eisenkopf")]; w1, w2 = h("Werkzeug") - .1, h("Golfschläger") - .1
            wort(Q, "WERKZEUG?", 540, 262, 160, w1, w2 - .1, "cream", .016, "pop"); wort(Q, "GOLFSCHLÄGER?!", 540, 262, 150, w2, None, "gold", .014, "pop"); Q.burst(745, 640, w2, 30, "star", 600, 1.1, 8); oxi_an(Q, 300, 1180, .86)
        ruhig(P, .74); nachhall(P)

    def anzug(P, t, oxi):
        h = AN; c1 = h("dass") - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # steif wie eine Puppe: er wackelt als Ganzes
            mond(Q, (880, 470, 76)); st = h("steif") - .08; w = 9 * sn((t - h.a) * 9) * (1 - .4 * ss(st, st + .4, t)); q = 1 + .06 * ss(st, st + .18, t); X, Y, S_ = 520, 640, 1.42; sp = prop("golfer_mond")["spr"][0]; gx, gy, z = Q.xy(X, Y + 315 * S_); S3.blit(Q.img, sp, gx, gy, S_ * z, w, 1., None, sp.h / 2 + 315, q)
            if t > st: [Q.pfeil(X + d * 215, Y + 40 + 120 * j, X + d * (300 + 18 * sn(t * 12)), Y + 40 + 120 * j, 15, (130, 220, 255), .95, st) for d in (-1, 1) for j in (-1, 0, 1)]
            wort(Q, "DER RAUMANZUG", 540, 262, 132, h("Raumanzug") - .1, st - .1, "cream", .014, "pop"); wort(Q, "SO STEIF!", 540, 262, 190, st, None, "eis", .024, "pop"); oxi_an(Q, 930, 1168, .48)
        Q = P.teil(c1, None, "rechts")
        if Q:      # nur eine Hand
            himmel(Q, (30, 20, 84), (150, 80, 200), 1., -100, 1300); Q.strahlen(520, 700, 1000, (210, 180, 255), 16, .18, 12); tp(Q, "boden_mond", 510, 1095, 1.12, sh=0); ei = h("einer") - .08; X, Y, s = 520, 735, 1.15; golfer(Q, X, Y, s, T1, .95); p0 = tee(X, Y, s); e = t - T1
            if e < 0: gball(Q, *p0, 26, sh=.4)
            else: treffer(Q, *p0, T1, .8); flug(Q, p0, (1250, 420), 160, e / .55, 26)
            if t < T1 + .1: Q.pfeil(865, 700, 762, 738, 13, WEISS, 1., c1 + .3); Q.tag("Zu steif", 925, 640, 50, "rot", c1 + .25)
            wort(Q, "NUR 1 HAND!", 540, 262, 180, ei, None, "gold", .02, "pop"); oxi_an(Q, 955, 1168, .42)
        ruhig(P, .74); nachhall(P)

    def schwerkraft(P, t, oxi):
        h = SW; c1 = h("und") - .10; Q = P.teil(h.a, c1, None, "links")
        if Q:      # gleicher Schwung nach oben: auf dem Mond genau sechsmal so hoch
            e = max(0, t - h("hilft") + .15); 
            def erde_(P): himmel(P, (60, 150, 240), (190, 230, 252), 1., -100, 1100); P.wolken(30, 420, 620, 4, .8, .7, 3); tp(P, "wiesenfeld", 270, 1347, 1.08)
            def mond_(P): himmel(P, (4, 5, 18), (30, 31, 70), 1., -100, 1000); sterne(P, 1., 110, 900, 7); tp(P, "moonfloor", 810, 1347, 1.08)
            fenster(Q, 270, 960, 540, 2100, erde_, zeilen=False); fenster(Q, 810, 960, 540, 2100, mond_, zeilen=False); linie(Q, (540, -80), (540, 2000), 12, WEISS); T_E = .56; hE = 98; yb = 1010
            for x, g, mo in ((270, 1., "sad"), (810, 1 / 6, "happy")):
                y = yb - fluege(e, g, hE, T_E); kurve(Q, ell(x, yb + 58, 60 * (1 - .5 * (yb - y) / 600), 12), (20, 24, 50), 10, .5); [linie(Q, (x - 95, yb + 58 - hE / g), (x + 95, yb + 58 - hE / g), 7, (255, 226, 130), .9)]; spur(Q, [(x, yb - fluege(max(0, e - .03 * i), g, hE, T_E)) for i in range(9)], (180, 236, 255), 40, .45) if g < 1 else None; gball(Q, x, y, 58, "wow" if g < 1 else "happy", (0, -5 if g < 1 else 3), 0)
            Q.tag("Erde", 270, 385, 60, "gruen", h.a + .1); Q.tag("Mond", 810, 1110, 60, "lila", h("Mond") - .1); Q.tag("1-mal", 270, 770, 50, "dunkel", h("6-mal") - .05); Q.tag("6-mal so hoch", 810, 292, 52, "gold", h("6-mal") - .05); oxi_an(Q, 540, 1168, .40)
        Q = P.teil(c1, None, "rechts")
        if Q:      # Luft bremst, im Vakuum fliegt der Ball weiter
            kl = h("keine") - .08; himmel(Q, (60, 150, 240), (170, 220, 250), 1., -100, 640); fenster(Q, 540, 1330, 1400, 1300, lambda P: (himmel(P, (4, 5, 18), (34, 35, 78), 1., 600, 1300), sterne(P, 1., 150, 1100, 7), tp(P, "moonfloor", 540, 1530, 1.08)), zeilen=False); linie(Q, (-90, 680), (1170, 680), 12, WEISS); Q.wolken(-60, 260, 330, 3, .6, .6, 3)
            e = t - c1; x1 = 160 + 420 * (1 - math.exp(-e * 1.5)); luft(Q, 330, 540, x1, 62, t); [Q.trail([(x1 + 80 + 26 * j, 435 + 30 * i) for j in range(4)], WEISS, 8, .8) for i in (-1, 0, 1)]; gball(Q, x1 + 5 * sn(t * 40) * math.exp(-e), 435, 62, "sad", (6, 0), .3); Q.tag("Erde: Luft bremst", 540, 590, 50, "blau", c1 + .15)
            e2 = t - kl
            if e2 > 0: xx = [-80 + (e2 * 900 + 560 * i) % 1680 for i in range(3)]; [(spur(Q, [(x - 26 * i, 890) for i in range(9)], (170, 232, 255), 50, .7), gball(Q, x, 890, 62, "happy", (6, 0), 1.5)) for x in xx]
            wort(Q, "KEINE LUFT", 540, 768, 130, kl, None, "gold", .02, "pop"); Q.tag("Mond: nichts bremst", 400, 1060, 50, "gruen", h("bremst") - .1); oxi_an(Q, 975, 1168, .35)
        ruhig(P, .74); nachhall(P)

    KX, KY, KS = 560, 790, .80      # Kraterinsel
    def schlag(P, t, oxi):
        h = SL; c1 = h("Der") - .12; Q = P.teil(h.a, c1, None, "links")
        if Q:      # live im Wohnzimmer
            himmel(Q, (120, 62, 44), (232, 158, 96), 1., -100, 1300); poly(Q, [(-120, 1010), (1200, 1010), (1200, 2100), (-120, 2100)], (112, 58, 44)); poly(Q, [(-120, 1000), (1200, 1000), (1200, 1022), (-120, 1022)], (250, 226, 190)); live = h("live") - .08; fl = .8 + .2 * sn(t * 17); Q.halo(560, 760, 620, (170, 196, 255), .5 * fl); X, Y, s = 560, 745, .82; tp(Q, "tv_gross", X, Y, s, sh=.45)
            def drin(P): himmel(P, (6, 6, 12), (30, 30, 44), 1., 400, 1000); sterne(P, .8, 90, 900, 5); tp(P, "moonfloor", 480, 1216, .62); golfer(P, 380, 812, .50, TV1, .9, sh=.3); p0 = tee(380, 812, .50); (gball(P, *p0, 12) if t < TV1 else flug(P, p0, (900, 640), 120, (t - TV1) / .6, 13))
            fenster(Q, X - 120 * s, Y + 99 * s, 672 * s, 510 * s, drin, grau=1.)
            for i in range(7):      # Kalenderblaetter fliegen vorbei
                e = t - h.a - .10 - i * .24
                if 0 < e < 1.5: x, y = 1180 - 900 * e, 400 + 90 * (i % 4) + 160 * e * e; tp(Q, "kalenderblatt_leer", x, y, .20, rot=-30 + 260 * e + 40 * i, sh=.3)
            t > live and (Q.tag("LIVE", 655, 672, 46, "rot", live)); wort(Q, "6. FEBRUAR 1971", 540, 262, 128, h("6") - .06, None, "cream", .014, "pop"); f = ("oma_cheer" if t > TV1 else "oma_idle"); tp(Q, f, 965, 1150, .92, foot=True, sh=.35); oxi_an(Q, 170, 1168, .56)
        c3 = h[1] - .30; Q = P.teil(c1, None, "rechts")
        if Q:      # Ball 1 landet im Krater
            mond(Q, (930, 440, 60), boden=False); z = ss(c3 - .05, c3 + .4, t); tp(Q, "kraterinsel", KX, KY + 60, KS * (1 + .16 * z), sh=0.); p1 = (KX + 5, KY + 26); t0 = c1 - .1; u = (t - t0) / (PLOPP - t0); golfer(Q, 195, 640, .34, c1 - .1, sh=.3); p0 = tee(195, 640, .34)
            e = t - PLOPP
            if e < 0: flug(Q, p0, p1, 330, u, 24, v=2, r1=44)
            else: b_ = 34 * abs(sn(e * 9)) * math.exp(-e * 4); staub(Q, p1[0], p1[1] + 14, PLOPP, (.88, .88, .96), 26, 330, 210, .55, 1.3); gball(Q, p1[0] + 46 * (1 - math.exp(-e * 3)), p1[1] - b_, 46, "sad" if e > .35 else "wow", (0, 4), .8 * math.exp(-e * 3), sh=.35)
            wort(Q, "BALL 1", 540, 262, 180, c1 + .1, h("Krater") - .15, "cream", .02, "pop")
            wort(Q, "AB IN DEN KRATER", 540, 262, 124, h("Krater") - .05, h[1] - .2, "cream", .012, "pop"); wort(Q, "OH NEIN!", 540, 262, 210, h("Oh") - .05, h("Ganz") - .12, "rot", .025, "pop"); wort(Q, "DANEBEN!", 540, 262, 215, h("Ganz") - .05, None, "gold", .02, "pop"); oxi_g(Q, (905, 1168, .46), (865, 1180, .84), h[1] - .05, 99)
        ruhig(P, .74); nachhall(P)

    def meilen(P, t, oxi):
        h = ME; c1 = h("Der") - .12; Q = P.teil(h.a, c1, None, "links")
        if Q:      # der zweite Schlag sitzt
            mond(Q, (900, 500, 88)); X, Y, s = 400, 700, 1.12; Q.tag("Ball 2", 230, 1118, 54, "blau", h.a + .1, T2); golfer(Q, X, Y, s, T2, .95); p0 = tee(X, Y, s); e = t - T2
            if e < 0: gball(Q, *p0, 28, "happy" if t > h("zweiten") else None, sh=.4)
            else: treffer(Q, *p0, T2, 1.2); flug(Q, p0, (1250, 330), 130, e / .62, 34, r1=30)
            wort(Q, "GETROFFEN!", 540, 262, 180, T2 + .02, None, "gold", .018, "pop"); Q.tag("Zweiter Versuch", 540, 285, 62, "dunkel", h.a + .1, T2 - .1); oxi_an(Q, 905, 1168, .52)
        Q = P.teil(c1, None, "rechts")
        if Q:      # Kamera fliegt mit, der Zaehler dreht durch
            e = t - c1; himmel(Q, (4, 5, 18), (34, 34, 78), 1., -100, 1000); sterne(Q, 1., 120, 950, 7); xb = 1230 - (e * 90); Q.halo(xb - 330, 760, 170, (110, 170, 255), .5); Q.planet("earth", xb - 330, 760, 66, lon=t * 9, sun=(-50, 14)); sp = prop("moonfloor")["spr"][0]; sh_ = (e * 1150) % 1560
            [tp(Q, "moonfloor", 540 + 1560 * j - sh_, 1440, 1.08, flip=(int(e * 1150 // 1560) + j) % 2 == 1) for j in (0, 1)]
            x, y = 730 + 60 * sn(t * 2.2), 490 + 34 * sn(t * 3.1); [spur(Q, [(x - 100 - 46 * i - 10 * abs(d), y + d) for i in range(10)], (140, 222, 255), 24, .55) for d in (-52, 0, 52)]; gball(Q, x, y, 104, "wow" if t < h("meilen") - .1 else "happy", (6, -2), 0, glut=.5)
            mz = h("meilen") - .12; wort(Q, "MEILENWEIT?", 540, 262, 170, mz, None, "gold", .02, "pop"); tp(Q, "ev1_cheer", 210, 1150, .88, foot=True, sh=.35); Q.blase("Meilen und\nMeilen und\nMeilen!", 335, 625, 50, mz, seite=-1); Q.tag("sagt Shepard", 215, 1130, 44, "rot", h("sagt") - .1); oxi_an(Q, 915, 1168, .50)
        ruhig(P, .74); nachhall(P)

    def messung(P, t, oxi):
        h = MS; c1 = h("und") - .12; Q = P.teil(h.a, c1, None, "links")
        if Q:      # der alte Film, Bild fuer Bild
            himmel(Q, (12, 40, 66), (30, 110, 130), 1., -100, 1300); fi = h("Film") - .3; X, Y, s = 625, 672, .80; k = back((t - h.a - .1) / .5, 1.2); Q.halo(X, Y, 640, (120, 220, 255), .30); tp(Q, "monitor", X, Y, s, sh=.45); f_ = int((t - h.a) * 9) % 48; tz = t - (bild(0) / 30)
            def drin(P): himmel(P, (6, 6, 12), (30, 30, 44), 1., 300, 760); sterne(P, .8, 90, 700, 5); tp(P, "moonfloor", 600, 1010, .62); tp(P, "golfer_mond", 560, 550, .47, frame=(f_ // 2) * 2, sh=.3); q = f_ / 47; r = tee(560, 550, .47); bp = r if f_ < 27 else bogen(r, (900, 560), 60, (f_ - 27) / 20); f_ > 28 and (linie(P, r, bp, 6, (255, 110, 90)), P.halo(*bp, 40, (255, 120, 90), .8)); gball(P, *bp, 11); [linie(P, (X - 330, yy), (X + 330, yy), 3, (120, 255, 200), .22) for yy in range(380, 760, 62)]; [linie(P, (xx, 330), (xx, 760), 3, (120, 255, 200), .22) for xx in range(290, 990, 66)]; sx = X - 330 + 660 * ((t * .55) % 1); linie(P, (sx, 320), (sx, 770), 9, (130, 255, 210)); P.halo(sx, 540, 130, (110, 255, 200), .5)
            fenster(Q, X, Y - 114 * s, 714 * s, 440 * s, drin, grau=.75)
            for i in range(8):      # Filmstreifen laeuft unten durch
                x = -130 + ((i * 180 - (t - h.a) * 190) % 1440); y = 972; poly(Q, [(x - 91, y - 92), (x + 91, y - 92), (x + 91, y + 92), (x - 91, y + 92)], (20, 18, 30)); [poly(Q, [(x + d - 13, y + g - 9), (x + d + 13, y + g - 9), (x + d + 13, y + g + 9), (x + d - 13, y + g + 9)], (236, 232, 224)) for d in (-60, -20, 20, 60) for g in (-76, 76)]
                fenster(Q, x, y, 160, 118, lambda P: (himmel(P, (22, 22, 34), (70, 70, 92), 1., 900, 1040), tp(P, "golfer_mond", x, y + 2, .125, frame=(i * 6 + 3) % 48)), grau=1., zeilen=False)
            tp(Q, "mann_point" if t > fi else "mann_think", 170, 1090, .92, foot=True, sh=.35, flip=False); Q.tag("Andy Saunders", 235, 1112, 46, "blau", h("Bildexperte") - .1); wort(Q, "2021", 540, 236, 185, h("2021") - .06, h("Andy") - .15, "gold", .03, "pop"); wort(Q, "DER ALTE FILM", 540, 262, 146, h("alten") - .1, None, "cream", .016, "pop"); oxi_an(Q, 930, 1168, .44)
        Q = P.teil(c1, None, "rechts")
        if Q:      # Fotos aus der Mondumlaufbahn
            himmel(Q, (4, 5, 18), (20, 22, 56), 1., -100, 1300); sterne(Q, 1., 150, 1000, 9); u = (t - c1) / 2.4; mx, my, R = 540, 1290, 560; a = rad(lerp(-122, -66, u)); x, y = mx + 780 * cs(a), my + 780 * sn(a); Q.planet("moon", mx, my, R, lon=t * 4, sun=(-30, 30)); fx, fy = mx + R * .80 * cs(a), my + R * .80 * sn(a); poly(Q, [(x - 14, y + 20), (x + 14, y + 20), (fx + 130, fy + 20), (fx - 130, fy + 20)], (130, 220, 255), .34, True); kurve(Q, ell(fx, fy + 16, 130, 34), (150, 230, 255), 7, .9)
            kurve(Q, ell(mx, my, 780, 780, rad(-150), rad(-30)), (150, 160, 235), 4, .55); tp(Q, "satellit", x, y, .80, rot=math.degrees(a) + 90, sh=.3); fo = h("Fotos") - .05
            for i in range(2):
                b = fo + i * .55; e = t - b
                if e > 0: Q.halo(x, y + 20, 300, WEISS, 1.4 * math.exp(-e * 12)); px, py, k = (225, 610)[i], 955 + (0, 16)[i], back(e / .4, 1.5); X_, Y_ = lerp(fx, px, k), lerp(fy, py, k); tp(Q, "sofortbild", X_, Y_, .42 * k + .001, rot=(-3, 3)[i]); k > .5 and fenster(Q, X_, Y_ - 33 * k, 214 * k + 1, 214 * k + 1, lambda P: (tp(P, "moonfloor", X_ + 60 * i - 30, Y_ - 40, .50), kurve(P, ell(X_ + 8, Y_ - 20, 46, 46), (255, 90, 70), 7), gball(P, X_ + 8, Y_ - 20, 19)), farbe=(60, 58, 72), zeilen=False); k > .9 and Q.tag(f"Ball {i + 1}", X_, Y_ + 122, 44, ("orange", "blau")[i], b + .3)
            wort(Q, "FOTOS AUS DER UMLAUFBAHN", 540, 262, 92, fo, None, "cream", .008, "pop"); oxi_an(Q, 925, 1168, .46)
        ruhig(P, .74); nachhall(P)

    PX = 19.6; X0 = 186; YB = 905; xm = lambda m: X0 + PX * m      # Massstab Ergebnis: Pixel pro Meter
    F1 = ER("Ball") - .1; L1 = ER("22") - .05; F2 = ER("Ball", 2) - .1; L2 = ER("37") - .05
    def ergebnis(P, t, oxi):
        h = ER; c1 = h[1] - .22; Q = P.teil(h.a, c1, None, "links")
        if Q:      # beide Schlaege von der Seite, Massband darunter, alles im Massstab
            mond(Q, (880, 440, 62), dy=-30); golfer(Q, X0 - 38, YB - 142, .40, F1 if t < F1 + .9 else F2, 1.); k = track([(0, 0.), (F1 + .1, 0.), (L1 + .1, 22.), (F2 + .1, 22.), (L2 + .1, 37.)], t); k = 22 * ss(F1 + .05, L1 + .12, t) + 15 * ss(F2 + .15, L2 + .12, t); k > .4 and band(Q, X0, YB + 60, xm(k), k, 50, 5); k > .4 and tp(Q, "massband", xm(k) + 46, YB + 22, .24, frame=0, sh=.4)
            for f0, l0, m, n, col, hh_ in ((F1, L1, 22, "Ball 1", "orange", 210), (F2, L2, 37, "Ball 2", "blau", 330)):
                if t > f0: u = (t - f0) / (l0 - f0); flug(Q, tee(X0 - 38, YB - 142, .40), (xm(m), YB - 8), hh_, u, 24, mood=None); t > l0 and (staub(Q, xm(m), YB, l0, (.88, .88, .96), 14, 170, 100, .34, .9), gball(Q, xm(m), YB - 8, 24))
                fahne(Q, xm(m) - 6, YB - 26, .40, f"{m} m", l0, 1, 44); Q.tag(n, xm(m) - (40 if m == 22 else 58), YB + 128, 46, col, l0 + .15)
            wort(Q, "ERGEBNIS", 540, 262, 180, h("Ergebnis") - .06, F1, "cream", .02, "pop"); wort(Q, "22 METER", 540, 262, 200, L1, F2 + .1, "cream", .024, "pop"); wort(Q, "37 METER", 540, 262, 220, L2, None, "gold", .024, "pop"); Q.burst(xm(37), YB - 60, L2, 34, "confetti", 420, 1.2, 5); oxi_an(Q, 330, 1174, .30)
        Q = P.teil(c1, None, "rechts")
        if Q:      # eine Meile im gleichen Massstab
            himmel(Q, (96, 22, 60), (246, 110, 84), 1., -100, 1300); Q.strahlen(640, 620, 1000, (255, 214, 170), 14, .20, 14); a = c1 + .02; k = eout((t - a) / .9, 2) if t > a else 0; x0, x1 = 110, 970; y = 560; ku = lambda y, x1, f, hh: (poly(Q, [(x0 + 6, y - hh + 12), (x1 + 6, y - hh + 12), (x1 + 6, y + hh + 12), (x0 + 6, y + hh + 12)], (50, 14, 40)), poly(Q, [(x0, y - hh), (x1, y - hh), (x1, y + hh), (x0, y + hh)], f)); k > .01 and ku(y, lerp(x0, x1, k), (255, 206, 80), 26); Q.tag("1 Meile = 1609 m", 540, 470, 58, "gold", a); b = h("Echt") - .15 - .55; t > b and (ku(710, x0 + (x1 - x0) * 37 / 1609, (255, 255, 255), 46), Q.halo(x0 + 10, 710, 90, WEISS, .5 + .3 * sn(t * 9)), Q.pfeil(270, 710, 160, 710, 15, WEISS, 1., b), Q.tag("37 m", 365, 710, 58, "blau", b)); gball(Q, 300, 985 - 60 * abs(sn(t * 4)), 100, "sad", (5, -2), sh=.35); wort(Q, "MEILENWEIT?!", 540, 262, 170, h("Meilenweit") - .06, h("Echt") - .12, "cream", .016, "pop"); wort(Q, "ECHT JETZT?!", 540, 262, 170, h("Echt") - .05, None, "rot", .016, "pop"); oxi_an(Q, 745, 1182, .74)
        ruhig(P, .74); nachhall(P)

    def becken(P, t, oxi):
        h = BE; Q = P.teil(h.a, None, None, "links")
        if Q:      # der Ball schafft es nicht ueber das Becken; Wasser = 50 m
            himmel(Q, (40, 140, 232), (196, 234, 252), 1., -100, 900); Q.wolken(26, 390, 560, 4, .8, .8, 3); poly(Q, [(-120, 800), (1200, 800), (1200, 2100), (-120, 2100)], (240, 206, 150)); poly(Q, [(-120, 792), (1200, 792), (1200, 806), (-120, 806)], (255, 240, 206)); tp(Q, "palme", 90, 640, .62, sh=.2); tp(Q, "palme", 1000, 650, .56, sh=.2, flip=True); tp(Q, "sonnenschirm", 800, 706, .42, sh=.3); tp(Q, "liegestuhl", 690, 770, .30, sh=.3)
            s = .72; X, Y = 540, 965; tp(Q, "becken50", X, Y, s, sh=.4); q = 1500 / 11.4 * s; wx = lambda m: X - 5 * q + 10 * q * m / 50; t0 = h("nicht") - .1; tl = h("Olympia") + .55; u = (t - t0) / (tl - t0); p0, p1 = tee(105, 700, .36), (wx(37), 965); golfer(Q, 105, 700, .36, t0, sh=.3); 
            if t < tl: flug(Q, p0, p1, 330, u, 24)
            else: e = t - tl; [Q.burst(p1[0], p1[1], tl, 30, "ice", 330, .9, 3)]; [kurve(Q, ell(p1[0], p1[1] + 4, 210 * v, 70 * v), WEISS, 6, .8 * (1 - v)) for v in [((e * .9 + j / 3) % 1) for j in range(3)] if e > v * .3]; gball(Q, p1[0], p1[1] - 6 + 5 * sn(t * 6), 24, None)
            Q.tag("37 m", p1[0] - 20, p1[1] - 92, 54, "blau", tl); la = h("Olympia") - .1; Q.dim(wx(0), wx(50), 1108, la); Q.tag("50 m", 540, 1108, 56, "orange", la + .1); wort(Q, "NICHT MAL EIN BECKEN!", 540, 262, 108, h("einmal") - .05, None, "gold", .010, "pop"); oxi_an(Q, 945, 1016, .34)
        ruhig(P, .74); nachhall(P)

    def ende(P, t, oxi):
        h = EN; c1 = h[1] - .20; Q = P.teil(h.a, c1, None, "links")
        if Q:      # sie liegen noch immer da
            mond(Q, (900, 560, 96)); tp(Q, "descent", 230, 850, .46, sh=.3); lg = h("liegen") - .1; gball(Q, 690, 905, 60, "happy", (-4, 2), sh=.45); gball(Q, 400, 1010, 128, "happy" if t > lg + .5 else "wow", (3, -5), sh=.5); [schnuppe(Q, h.a + a, x, y, 360, 120) for a, x, y in ((.3, 120, 420), (1.5, 420, 380))]; flirren(Q, .5, (200, 206, 255), 700, 1130)
            wort(Q, "IMMER NOCH DORT", 540, 262, 128, lg, None, "cream", .014, "pop"); j = int(round(lerp(1971, 2027, ss(lg + .1, h("Mond") + .2, t)))); Q.count(str(j), 540, 420, 130, lg, None, "gold"); oxi_an(Q, 900, 1168, .56)
        Q = P.teil(c1, None, "rechts")
        if Q:      # der Mond nimmt die Baelle mit auf seine Reise um die Erde
            himmel(Q, (5, 6, 24), (28, 22, 66), 1., -100, 1300); sterne(Q, 1., 170, 1250, 12); cx, cy, rx, ry = 540, 715, 365, 250; w = rad(-155) + (t - c1) * 1.35; mx, my = cx + rx * cs(w), cy + ry * sn(w); R = 104 * (1 + .28 * sn(w)); hin = sn(w) < 0
            kurve(Q, ell(cx, cy, rx, ry), (150, 160, 235), 5, .55); sp = [(cx + rx * cs(w - .07 * i), cy + ry * sn(w - .07 * i)) for i in range(18)]
            def m_(): spur(Q, sp, (140, 222, 255), 40, .7); Q.halo(mx, my, R * 2.3, (200, 200, 255), .45); Q.planet("moon", mx, my, R, lon=t * 5, sun=(-40, 20)); [gball(Q, mx + R * a, my + R * b, R * c, "happy", (0, 0), sh=.5) for a, b, c in ((-.34, -.40, .25), (.30, .30, .33))]
            hin and m_(); Q.halo(cx, cy, 350, (90, 160, 255), .55); Q.planet("earth", cx, cy, 138, lon=t * 22, sun=(-46, 16)); Q.eyes(cx, cy, 138, "wow" if t < h("rund") else "happy", t, ((mx - cx) / 60, (my - cy) / 50)); hin or m_()
            mw = h("meilenweit") - .1; wort(Q, "DOCH MEILENWEIT!", 540, 262, 134, mw, None, "gold", .014, "pop"); Q.burst(540, 420, mw + .1, 44, "confetti", 760, 1.5, 7); [schnuppe(Q, c1 + a, x, y, 380, 130) for a, x, y in ((.4, 80, 380), (2.6, 560, 360), (4.6, 200, 420))]; Q.tag("Die Bälle fliegen mit", 600, 1130, 50, "lila", h("mit") - .05); oxi_an(Q, 170, 1168, .52)
        ruhig(P, .74); nachhall(P)

    return dict(
        mood="upbeat", counter=None, theme=dict(hook="mg_mond", socke="mg_mond", schlaeger="teal", anzug="mg_mond", schwerkraft="mg_mond", schlag="gold", meilen="mg_mond", messung="cold", ergebnis="mg_mond", becken="mg_tag", ende="mg_mond"),
        trans=dict(socke="left", schlaeger="right", anzug="left", schwerkraft="right", schlag="left", meilen="right", messung="left", ergebnis="right", becken="left", ende="left"),
        scenes=dict(hook=hook, socke=socke, schlaeger=schlaeger, anzug=anzug, schwerkraft=schwerkraft, schlag=schlag, meilen=meilen, messung=messung, ergebnis=ergebnis, becken=becken, ende=ende),
        cam=[(0, (0, 0, 1.0)), (T0, (0, 0, 1.03)), (HK[1], (0, 0, 1.0)), (EN.a, (0, 0, 1.0)), (EN[1] - .2, (0, 0, 1.05)), (EN[1] + .2, (0, 0, 1.0)), (T, (0, 0, 1.06))], shake=[(T0, 10), (KLICK, 14), (T1, 8), (PLOPP, 14), (T2, 16), (L2, 8)], blur=[], warp=[], flash=[(KLICK, .22), (T2, .20)],
        oxi=oxi_plan(V, [(0, (905, 1168, .56), "pointL", "joy", dict(zu=(420, 760))), (T0 + .1, None, "up", "wow", dict(zu=(640, 480), huepf=True)), (HK("Angeblich") - .1, None, "up", "joy", dict(zu=(600, 420))), (HK[1] - .1, (165, 1168, .50), "point", "wow", dict(zu=(900, 900))), (HK("nachgemessen"), None, "think", "think", dict(zu=(900, 850))),
                         (SO.a, (925, 1168, .46), "sideL", "wow", dict(zu=(640, 700))), (SO("Kommandant"), None, "salute", "happy", dict(zu=(300, 800))), (SO("hat") - .1, (905, 1168, .56), "pointL", "joy", dict(zu=(560, 700))), (SO("Socke") + .2, None, "up", "joy", dict(zu=(520, 640), huepf=True)),
                         (SC.a, (905, 1168, .50), "sideL", "happy", dict(zu=(560, 760))), (SC("unten") - .1, None, "pointL", "wow", dict(zu=(520, 860))), (KLICK + .1, None, "shock", "wow", dict(zu=(520, 860), huepf=True)), (SC[1] - .1, (300, 1180, .86), "point", "wow", dict(zu=(740, 640), huepf=True)), (SC("Golfschläger") - .05, None, "shrug", "wow", dict(zu=(700, 700))),
                         (AN.a, (930, 1168, .48), "pointL", "joy", dict(zu=(520, 760))), (AN("dass") - .1, (955, 1168, .42), "think", "think", dict(zu=(520, 760))), (T1 + .1, None, "thumbs", "joy", dict(zu=(560, 700), huepf=True)),
                         (SW.a, (540, 1168, .40), "wave", "joy", dict(zu=(810, 700))), (SW("6-mal") - .1, None, "up", "wow", dict(zu=(810, 480))), (SW("und") - .1, (925, 1168, .40), "pointL", "wow", dict(zu=(500, 800))), (SW("bremst") - .1, None, "up", "joy", dict(zu=(700, 850), huepf=True)),
                         (SL.a, (170, 1168, .56), "side", "happy", dict(zu=(520, 760))), (TV1 + .1, None, "up", "joy", dict(zu=(520, 760), huepf=True)), (SL("Der") - .1, (905, 1168, .46), "sideL", "wow", dict(zu=(560, 760))), (PLOPP + .1, None, "shock", "wow", dict(zu=(560, 820))), (SL[1] - .1, (865, 1180, .84), "shock", "wow", dict(zu=(560, 800), huepf=True)), (SL("Ganz") - .1, None, "shrug", "wow", dict(zu=(560, 800))),
                         (ME.a, (905, 1168, .52), "hug", "happy", dict(zu=(480, 760))), (T2 + .08, None, "up", "joy", dict(zu=(700, 500), huepf=True)), (ME("Der") - .1, (915, 1168, .50), "pointL", "wow", dict(zu=(600, 700))), (ME("meilen") - .1, None, "shock", "wow", dict(zu=(600, 500))),
                         (MS.a, (930, 1168, .44), "sideL", "happy", dict(zu=(600, 620))), (MS("alten") - .1, None, "think", "think", dict(zu=(600, 620))), (MS("und") - .1, (925, 1168, .46), "pointL", "wow", dict(zu=(560, 640))),
                         (ER.a, (330, 1174, .30), "point", "happy", dict(zu=(600, 850))), (L1, None, "think", "think", dict(zu=(600, 850))), (L2 + .05, None, "shock", "wow", dict(zu=(900, 850), huepf=True)), (ER[1] - .1, (745, 1182, .74), "shock", "wow", dict(zu=(480, 620), huepf=True)), (ER("Echt") - .1, None, "shrug", "wow", dict(zu=(300, 720))),
                         (BE.a, (945, 1016, .34), "pointL", "joy", dict(zu=(600, 900))), (BE("lang") - .3, None, "up", "joy", dict(zu=(700, 900))),
                         (EN.a, (900, 1168, .56), "sideL", "happy", dict(zu=(480, 900))), (EN("noch"), None, "wave", "joy", dict(zu=(480, 900))), (EN[1] - .1, (170, 1168, .52), "point", "wow", dict(zu=(540, 720))), (EN("meilenweit") - .1, None, "up", "joy", dict(zu=(540, 640), huepf=True)), (EN("rund"), None, "wave", "joy", dict(zu=(560, 720), huepf=True))],
                     hops=[], spins=[], props=[["golfkappe", -1, T + 1], ["schwimmring", BE.a, EN.a - .02]]),
        sfx=ton("mond-golf-3d", dazu=[(.02, "whoosh", .30), (T0, "hit", .5), (KLICK, "impact", .45), (T1, "hit", .45), (TV1, "hit", .3), (PLOPP, "impact", .40), (T2, "impact", .5), (F1, "hit", .3), (F2, "hit", .35), (BE("Olympia") + .55, "pop", .4)]))
