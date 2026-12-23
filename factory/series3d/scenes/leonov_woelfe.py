"""leonov-woelfe: Woschod 2, wahre Geschichte im 3D-Look, 23.12.2026.
Zum Wiederverwenden: roehre() (Figur rutscht in eine offene Roehre), leine(), forst() (verschneiter Wald, Tag bis Nacht), augen() (Augenpaare im Dunkeln), tp() (Requisite eingefaerbt), himmel2()."""
import math, cv2, numpy as np, bausteine, ablaeufe
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop
sn, cs, pi = math.sin, math.cos, math.pi
TAG, NACHT, ABEND = (1, 1, 1), (.62, .36, .30), (.86, .80, .99)     # Einfaerbung BGR

def tp(P, name, x, y, s, tint=(1, 1, 1), rot=0., flip=False, frame=None, foot=False, a=1., sh=.3, phase=0.):
    """Requisite eingefaerbt (Nacht, Abend, Schattenriss); foot = steht auf (x, y)"""
    q = prop(name); i = int((P.t + phase) * 30) % q["n"] if frame is None else int(frame) % q["n"]; sp = q["spr"][i]; X, Y, z = P.xy(x, y); ay = sp.h * .985 if foot else None
    if sh: S = sp.shadow(); S3.blit(P.img, S, X + 14 * s * z, Y + 22 * s * z, s * z * 4, rot, sh * a, None if ay is None else S.w / 2, None if ay is None else (ay + 60) / 4)
    S3.blit(P.img, sp, X, Y, s * z, rot, a, None, ay, -1 if flip else 1, tint=tint)
def mix(a, b, k): return tuple(lerp(p, q, cl(k)) for p, q in zip(a, b))
def himmel2(P, oben, unten, a=1.):
    """Farbverlauf-Himmel, faehrt mit dem Abschnitt mit"""
    x0, y0, _ = P.xy(-60, -500); x1, y1, _ = P.xy(1140, 2400); H, W = P.img.shape[:2]; l, r, o, u = max(0, int(x0)), min(W, int(x1)), max(0, int(y0)), min(H, int(y1))
    if r <= l or u <= o or a < .02: return
    g = np.clip(np.linspace(0, 1.45, H), 0, 1)[:, None] ** .9; f = (np.array(oben[::-1]) * (1 - g) + np.array(unten[::-1]) * g)[o:u, None].astype(np.uint8); z = P.img[o:u, l:r]; f = np.broadcast_to(f, z.shape)
    P.img[o:u, l:r] = f if a > .99 else cv2.addWeighted(f, a, z, 1 - a, 0)
def stern(P, n=60, a=1., seed=3):
    r = np.random.default_rng(seed)
    for i in range(n): x, y, q = r.uniform(0, 1080), r.uniform(60, 900), r.uniform(.4, 1); X, Y, z = P.xy(x, y); c = a * q * (.6 + .4 * sn(P.t * 2.2 + i)); c > .05 and 0 < X < S3.W and 0 < Y < S3.H and cv2.circle(P.img, (int(X * 8), int(Y * 8)), int((1.4 + 2.2 * q) * 8), tuple(int(v * c + float(w) * (1 - c)) for v, w in zip((255, 240, 225), P.img[int(Y), int(X)])), -1, cv2.LINE_AA, 3)
def linie(P, W_, th, rgb): q = np.array([[P.xy(x, y)[0] * 8, P.xy(x, y)[1] * 8] for x, y in W_], np.int32); cv2.polylines(P.img, [q], False, rgb[::-1], max(1, int(th * P.cam[2])), cv2.LINE_AA, 3)
def leine(P, a, b, durch, t):      # Sicherungsleine mit Schwung
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + durch; U = np.linspace(0, 1, 34); W_ = [((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * mx + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * my + u * u * b[1] + 13 * sn(u * 11 - t * 3.2) * sn(pi * u)) for u in U]
    linie(P, [(x + 5, y + 12) for x, y in W_], 13, (16, 12, 40)); linie(P, W_, 13, (210, 90, 30)); linie(P, W_, 7, (255, 176, 84)); return W_
def roehre(P, x, y, s, fig, fx, fy, fs, frame=None, rot=0., a=1.):
    """offene Schleuse, Oeffnung bei (x, y); die Figur (Mitte fx, fy) steckt vorne hinter dem Rand"""
    m = y + 281 * s; P.p("schleuse_h", x, m, s, None, sh=.35)
    if fig: P.p(fig, fx, fy, fs, None, rot=rot, frame=frame, a=a, sh=.25)
    P.p("schleuse_v", x, m, s, None, sh=0)
def forst(P, tint=TAG, y=1296, vorn=True, dx=0., weg=()):
    """verschneiter Wald: Hang und zwei Reihen Tannen; dx = seitlich verschoben, weg = x-Bereiche ohne Baum"""
    T2 = mix(tint, (tint[0] * 1.05, tint[1] * .86, tint[2] * .78), 1)
    for i, x in enumerate(range(-160, 1300, 116)):
        X = (x + dx * .5 + 1500) % 1500 - 200; any(a < X < b for a, b in weg) or tp(P, "tanne_schmal" if i % 2 else "tanne_gross", X, 940 + 26 * sn(i * 2.3), .40 + .09 * sn(i * 1.7), T2, foot=True, sh=0, flip=i % 3 == 0)
    tp(P, "schneefeld", 540, y, 1.12, tint, sh=0)
    if vorn:
        for i, (x, yy, s_) in enumerate(((40, 1130, .62), (1040, 1150, .66), (-260, 1120, .6), (1330, 1130, .6))): X = (x + dx + 1900) % 1900 - 380; any(a < X < b for a, b in weg) or tp(P, "tanne_gross" if i % 2 else "tanne_schmal", X, yy, s_, tint, foot=True, sh=.3)
def flocken(P, n=40, k=1., seed=12, v=1.):
    r = np.random.default_rng(seed); t = P.t
    for i in range(n):
        q, x0, y0 = r.uniform(.5, 1.5), r.uniform(0, 1180), r.uniform(0, 1500); y = (y0 + t * 230 * q * v) % 1420 - 90; x = (x0 + 38 * sn(t * 1.4 * q + i) - t * 60 * q) % 1180 - 50; X, Y, z = P.xy(x, y); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int((3 + 5 * q) * k * 16), (255, 250, 244), -1, cv2.LINE_AA, 4)
def augen(P, x, y, s, t0, col=(255, 214, 70), i=0):      # leuchtendes Augenpaar
    e = P.t - t0
    if e < 0: return
    k = back(e / .22, 1.8); bl = .10 if (P.t * .55 + i * .37) % 1 > .93 else 1
    for q in (-1, 1): X, Y, z = P.xy(x + q * 21 * s, y); P.halo(x + q * 21 * s, y, 52 * s * k, col, .55); cv2.ellipse(P.img, (int(X * 16), int(Y * 16)), (int(12 * s * k * 16), int(15 * s * k * bl * 16)), 14 * q, 0, 360, col[::-1], -1, cv2.LINE_AA, 4); bl == 1 and cv2.ellipse(P.img, (int(X * 16), int(Y * 16)), (int(3.4 * s * k * 16), int(11 * s * k * 16)), 0, 0, 360, (20, 14, 30), -1, cv2.LINE_AA, 4)
def ruhig(P, k=.70):      # Bild unter dem Untertitel sanft abdunkeln (Schnee und Erde blenden sonst)
    H = P.img.shape[0]; a = 1130; g = 1 - (1 - np.array([k + .16, k + .05, k])[None]) * np.clip((np.arange(a, H) - a) / 260, 0, 1)[:, None]; g = (g * 255).astype(np.uint8)[:, None]; z = P.img[a:H]; z[:] = cv2.multiply(z, np.broadcast_to(g, z.shape), scale=1 / 255)
def nachhall(P):      # alter Untertitel blendet kurz aus, statt mit einem Schlag zu verschwinden (heller Hintergrund)
    for c in P.st.cap:
        e = (P.t - c["t1"]) / .16
        if 0 <= e < 1: sp = P.st.cap_img(c, len(c["w"]) - 1); S3.blit(P.img, sp, 540, 1165 + sp.h / 2, 1., 0, 1 - e)
def puff(P, x, y, t0, n=9, r=150, col=(225, 240, 255), d=1.1, a=.6):      # Dampf, Schnee, Atem
    e = (P.t - t0) / d
    if 0 < e < 1: [P.halo(x + r * eout(e) * cs(i * 2.4) * (.6 + .4 * sn(i)), y + r * .55 * eout(e) * sn(i * 2.4) - 30 * e, r * (.35 + .5 * e), col, a * (1 - e)) for i in range(n)]

def direct(V):
    Z = worte(V); T = V.dur

    # ------------------------------------------------ Hook: praller Kosmonaut prallt an der Schleuse ab
    def hook(P, t, oxi):
        h = Z["hook"]; pa, zu, ra = h("passt"), h("zurück"), h("Raumschiff")
        P.planet("earth", 860, 1390, 720, lon=20 + t * 3, lat=42, sun=(-36, 30), glow=(110, 170, 255))
        y = track([(0, (500,)), (.05, (545,), 1.5), (pa - .22, (782,), .26, "in"), (pa + .06, (640,), .42, "out"), (zu - .16, (786,), .30, "in"), (zu + .16, (630,), .5, "out"), (ra - .10, (782,), .3, "in"), (ra + .22, (742,), .5, "out")], t)[0]
        st_ = sum(math.exp(-max(0, t - q) * 7) * (t > q) for q in (pa + .04, zu + .14, ra + .2)); ro = track([(0, (-18,)), (pa - .5, (-52,), .5), (zu - .4, (-38,), .4), (ra - .3, (-58,), .4)], t)[0] + 4 * sn(t * 1.6) + 9 * st_ * sn(t * 26)
        roehre(P, 560, 925, .56 * (1 + .03 * st_), "leo_prall_zappelt", 540 + 10 * sn(t * 1.3), y, 1.0 * (1 + .03 * st_), rot=ro)
        for q in (pa + .04, zu + .14, ra + .2): P.burst(560, 900, q, 20, "star", 600, .7, int(q * 10), size=.6)
        P.tag("1. Mensch im freien All", 590, 1085, 60, "gold", -.5, pa - .12); P.stempel("PASST NICHT!", 600, 1090, pa - .02, None, "rot", 92, -4)
        ruhig(P); nachhall(P); oxi()

    # ------------------------------------------------ Ort: Raumschiff faehrt Schleuse aus, Leonow an der Leine, Kommandant am Fenster
    def ort_(P, t, oxi):
        h = Z["ort"]; al, le, sw, zw, mi, nu, lei, dr, kom = h("Alexej"), h("Leonow"), h("schwebt"), h("zwölf"), h("Minuten"), h("nur"), h("Leine"), h[1], h("Kommandant")
        Q = P.teil(h.a, dr - .06, None, "zoom")
        if Q:
            Q.planet("earth", 330, 1560, 860, lon=30 + t * 3, lat=48, sun=(-36, 30), glow=(110, 170, 255))
            x, y, s, ro = 300 + 8 * sn(t * .9), 770 + 10 * sn(t * .7), .92, 22 + 1.5 * sn(t * .8); r = math.radians(ro); f = 38 * ss(h("1965") + .1, h("1965") + 1.5, t); L = (.28 + 1.62 * (lambda q: q * q * (3 - 2 * q))(min(1, f / 40 * 1.04)) + .31) * 204 * s; tx, ty = x + L * sn(r), y - L * cs(r)
            Q.p("woschod2", x, y, s, None, rot=ro, frame=f, sh=.35)
            if t > al - .25:
                k = eout((t - al + .25) / 2.2, 3); lx, ly = lerp(tx + 10, 800, k) + 16 * sn(t * 1.1), lerp(ty, 640, k) + 20 * sn(t * .8 + 1); ls = lerp(.25, 1.0, k); W_ = leine(Q, (tx, ty), (lx - 62 * ls, ly + 60 * ls), 190 * k, t)
                if t > nu - .1: u = ((t - nu + .1) * .9) % 1; j = int(u * 28); Q.trail(W_[j:j + 6], (150, 225, 255), 20, .95)
                Q.p("leonow_float", lx, ly, ls, None, rot=10 * sn(t * .9), sh=.35); Q.tag("Alexej Leonow", 770, 1015, 56, "orange", le - .1, lei - .35)
            Q.word("MÄRZ 1965", 540, 262, 160, h("März") - .1, al - .25, "gold", .03)
            if t > zw - .3: m = min(12, 12 * ss(zw - .55, zw + .12, t)); Q.p("stoppuhr", 175, 330, .44, zw - .60, None, rot=5 * sn(t * 9)); Q.count(f"{int(m + .001)} MIN", 600, 270, 190, zw - .55, None, "gold")
            Q.tag("rund 5 m Leine", 770, 1015, 56, "blau", lei - .15, None)
        Q = P.teil(dr - .06, None, "zoom", "links")
        if Q:
            s = 1.04; cy = 960 - 295 * s; X, Y, z = Q.xy(540, cy); cv2.circle(Q.img, (int(X), int(Y)), int(322 * s * z), (54, 30, 26), -1); Q.halo(540, cy - 40, 420, (255, 190, 110), .55)
            [Q.halo(540 - 230 + 92 * i, cy - 215 + 20 * sn(i * 2), 26, ((255, 90, 80), (120, 255, 150), (255, 210, 90))[i % 3], .7 + .3 * sn(t * 5 + i * 2)) for i in range(6)]
            k = eout((t - dr - .05) / .5); Q.p("beljajew_wave", 540, cy + lerp(520, 190, k), 1.60, None, sh=.4); Q.p("fensterwand_rund", 540, 960, s, None, sh=0); Q.tag("Pawel Beljajew", 520, 1070, 60, "blau", kom - .25, None)
        ruhig(P); nachhall(P); oxi()

    # ------------------------------------------------ Anzug blaeht sich auf
    def anzug(P, t, oxi):
        h = Z["anzug"]; dk, ke, lu, da, se, bl, au, sf = h("drückt"), h("keine"), h("Luft"), h("dagegen"), h("Sein"), h("bläht"), h("auf"), h("steif"); k = ss(bl - .1, au + .25, t); cx, cy = 560, 700
        P.halo(cx, cy, 560, (120, 190, 255), .35 + .25 * k)
        r = np.random.default_rng(5)
        for i in range(54):      # Luftteilchen draussen: bei «keine Luft» sind sie weg
            b, R0, q = r.uniform(0, 6.28), r.uniform(270, 560), r.uniform(.7, 1.3); e = max(0, t - ke + .10 * q); a = 1 - ss(.35, .8, e); rr = R0 + 1500 * e * e * q
            if a > .03: X, Y, z = P.xy(cx + rr * cs(b) + 26 * sn(t * 5 * q + i), cy + .95 * rr * sn(b) + 26 * cs(t * 4 * q + i)); P.halo(cx + rr * cs(b) + 26 * sn(t * 5 * q + i), cy + .95 * rr * sn(b) + 26 * cs(t * 4 * q + i), 34, (120, 200, 255), .6 * a); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(9 * q * a * 16), (255, 226, 170), -1, cv2.LINE_AA, 4)
        for i in range(14):      # danach: Sterne ziehen vorbei, er dreht sich im Leeren
            q = (t * .22 + i * .37) % 1; a = ss(ke, ke + .5, t) * sn(pi * q) * (1 - k); a > .03 and P.halo(1180 - 1280 * q, 330 + (i * 173) % 780, 20 + 9 * (i % 3), (210, 225, 255), a)
        for i in range(12):      # Druck von innen
            b = 2 * pi * i / 12; q = (t * 1.3 + i * .3) % 1; a = k * sn(pi * q); a > .05 and P.pfeil(cx + (300 + 40 * q) * cs(b), cy + (290 + 40 * q) * sn(b), cx + (400 + 70 * q) * cs(b), cy + (380 + 60 * q) * sn(b), 17, (80, 120, 255), a)
        zi = math.exp(-max(0, t - sf) * 6) * (t > sf); s = 1.12 * (1 + .05 * sn((t - bl) * 20) * math.exp(-max(0, t - bl) * 3) * (t > bl)); P.p("leo_prall", cx + 9 * zi * sn(t * 60), cy + (8 + 22 * (1 - k)) * sn(t * 2.3), s, None, frame=46 * k, rot=15 * sn(t * 2.1) * (1 - k), sh=.4)
        P.word("LUFTDRUCK", 540, 262, 160, h.a + .05, se - .1, "eis", .012); t > ke - .05 and P.strike(540, 266, 900, -5, ke - .05, se - .1); P.tag("draussen: null", 540, 395, 58, "rot", lu - .05, se - .1); P.word("ER WIRD DICKER!", 540, 262, 150, bl - .05, sf - .22, "gold", .05, "pop"); P.word("UNBEWEGLICH!", 540, 262, 160, sf - .10, None, "rot", .02, "pop"); P.burst(cx, cy, sf, 30, "star", 640, .8, 8, size=.6)
        ruhig(P); nachhall(P); oxi()

    # ------------------------------------------------ Luke: Luftmatratze, Fehlversuch, Ventil, Fuesse voran
    def luke(P, t, oxi):
        h = Z["luke"]; pr, lm, vo, ha, de, vs, mi_, al, sa, an, ri, dn, fu, vr, dr = h("pralle"), h("Luftmatratze"), h("vor"), h("Haustür"), h("Der", 2), h("Versuch"), h("misslingt"), h[1], h("Sauerstoff"), h("Anzug"), h("Riskant"), h("Dann"), h("Füssen"), h("voran"), h("drin")
        Q = P.teil(h.a, de - .04, None, "links")
        if Q:
            himmel2(Q, (90, 170, 235), (225, 240, 250)); [tp(Q, "wolke", (150 + 420 * i + t * 26) % 1300 - 100, 330 + 90 * (i % 2), .55, a=.8, sh=0) for i in range(3)]; Q.p("boden_wiese", 540, 1290, 2.1, None, sh=0); Q.p("boden_wiese", 540, 1640, 2.3, None, sh=0); Q.p("hauseingang", 600, 700, .92, None, sh=.35)
            f = 38 * ss(pr - .35, lm + .1, t); hi = ha - .02; x = track([(0, (270,)), (vo - .15, (596,), .42, "in"), (vo + .29, (552,), .28, "out"), (hi + .32, (600,), .30, "in")], t)[0]; sq = sum(math.exp(-max(0, t - q) * 8) * (t > q) for q in (vo + .27, hi + .62)); y = 795 - 60 * abs(sn((t - vo) * 7)) * (vo - .15 < t < hi)
            Q.p("luftmatratze", x, y, .92 * (1 + .04 * sq * sn(t * 40)), h.a + .05, None, frame=f, rot=-7 + 5 * sn(t * 2) + 12 * sq * sn(t * 22), sh=.45); Q.burst(620, 700, vo + .27, 24, "star", 520, .7, 3, size=.6); Q.burst(620, 700, hi + .62, 24, "star", 520, .7, 5, size=.6); Q.word("ZU DICK!", 540, 262, 190, ha - .1, None, "rot", .02, "pop")
        Q = P.teil(de - .04, al - .12, "rechts", "links")
        if Q:
            Q.planet("earth", 180, 1420, 640, lon=60 + t * 3, lat=40, sun=(-36, 30), glow=(110, 170, 255)); im = mi_ + .02; y = track([(0, (560,)), (im - .24, (764,), .26, "in"), (im + .04, (640,), .6, "out")], t)[0]; e = math.exp(-max(0, t - im) * 5) * (t > im); roehre(Q, 540, 905, .56, "leo_prall_zappelt", 560 + 40 * ss(im, im + .6, t), y, 1.0, rot=5 * sn(t * 2) + lerp(20, 62, ss(im - .6, im - .1, t)) + 8 * e * sn(t * 30))
            Q.burst(540, 880, im, 22, "star", 640, .8, 2, size=.6); Q.tag("Versuch 1", 215, 300, 62, "blau", de + .05, None); Q.stempel("MISSLUNGEN", 560, 1050, im + .04, None, "rot", 92, -8)
        Q = P.teil(al - .12, dn - .02, "rechts", "oben")
        if Q:
            v = ss(sa - .1, an + .35, t); W_ = lerp(63, 8.4, v); g = ss(ri - .05, ri + .2, t); Q.halo(300, 620, 420, (120, 190, 255), .4); g and Q.halo(540, 760, 900, (255, 60, 50), .22 * g * (.6 + .4 * sn(t * 14)))
            Q.p("anzug_ventil", 300, 670, .74, None, frame=(t - sa) * 26 if sa < t < an + .4 else 0, sh=.4)
            if sa - .05 < t: [Q.halo(455 + 420 * u, 560 - 150 * u + 60 * sn(i * 2.1) * u, 26 + 90 * u, (225, 242, 255), .75 * (1 - u) * (1 if t < an + .5 else 1 - ss(an + .5, an + .9, t))) for i in range(12) for u in [((t - sa) * 1.3 + i / 12) % 1]]
            Q.p("druckmesser", 800, 650, .62, al - .05, None, sh=.4); t > al + .1 and Q.p("co2_zeiger", 800, 650, .62, None, rot=W_ + 1.4 * sn(t * 21), sh=.25); Q.tag("Druck im Anzug", 795, 872, 46, "dunkel", al + .15, None); Q.tag("0,4", 985, 505, 46, "gruen", al + .1, None); Q.tag("0,27", 830, 392, 46, "rot", an - .1, None)
            Q.p("leo_prall", 545, 1010, .60, al - .02, None, frame=46 - 30 * v, rot=5 * sn(t * 3), sh=.4); Q.word("SAUERSTOFF RAUS", 540, 235, 120, sa - .08, ri - .18, "eis", .015); Q.word("RISKANT!", 540, 235, 180, ri - .06, None, "rot", .02, "pop")
        Q = P.teil(dn - .02, None, "unten")
        if Q:
            Q.planet("earth", 900, 1420, 640, lon=80 + t * 3, lat=40, sun=(-36, 30), glow=(110, 170, 255)); q = track([(0, (0,)), (fu - .1, (.42,), .55), (vr + .05, (.80,), .5), (dr - .12, (1,), .22, "in"), (dr + .55, (.60,), .5, "back")], t)[0]; y = lerp(420, 1210, q); s = .60; fr = ss(dr + .7, dr + 1.1, t); sx = 540 + 34 * sn((t - dr) * 4.2) * fr; y += 46 * sn((t - dr) * 8.4) * fr; Q.burst(540, 830, h[2] + .1, 46, "confetti", 820, 1.3, 9); roehre(Q, sx, 850, s, "leonow_cheer" if t > vr else "leonow_float", sx, y, .92, rot=7 * sn(t * 2.2) * (1 - q))
            Q.tag("schlanker, Füsse voran", 450, 1055, 52, "blau", fu - .1, dr - .15); fu - .1 < t < dr - .2 and [Q.pfeil(x, 470, x, 640 + 30 * sn(t * 9), 20, (90, 230, 255), .95, fu - .05) for x in (290, 790)]; Q.word("DRIN!", 540, 330, 240, dr - .05, None, "gruen", .03, "pop"); Q.burst(540, 830, dr, 50, "confetti", 760, 1.2, 6)
        ruhig(P); nachhall(P); oxi()

    # ------------------------------------------------ Landung: Pult streikt, von Hand bremsen, Karte, Wald
    def landung(P, t, oxi):
        h = Z["landung"]; au, sk, zw, vh, br, ls, hu, km, db, mt, vsn, wa = h("Automatik"), h("streikt"), h("zwei"), h("von"), h("bremsen"), h[1], h("Hunderte"), h("Kilometer"), h("daneben"), h("mitten"), h("verschneiten"), h("Wald")
        Q = P.teil(h.a, br + .24, None, "links")
        if Q:
            e = t - sk - .06; Q.halo(540, 560, 800, (255, 60, 50) if e > 0 else (120, 255, 170), (.35 + .2 * sn(t * 13)) if e > 0 else .3); Q.p("pult_auto" if e < 0 else "pult_streik", 540 + (12 * sn(e * 70) * math.exp(-e * 5) if e > 0 else 0), 645, .93, None, rot=(2.4 * eout(e / .3) if e > 0 else 0), sh=.4)
            if e > 0: Q.burst(720, 540, sk + .06, 44, "spark", 700, 1.0, 3, g=500); Q.burst(420, 640, sk + .35, 26, "spark", 480, .9, 5, g=500); puff(Q, 720, 460, sk + .06, 10, 230, (150, 140, 160), 1.6)
            Q.word("AUTOMATIK", 540, 262, 160, au - .08, sk - .16, "gruen", .02); Q.word("STREIK!", 540, 262, 210, sk - .04, vh - .16, "rot", .02, "pop"); Q.word("SELBER STEUERN!", 540, 262, 150, vh - .06, None, "gold", .02, "pop")
            for i, (n, x) in enumerate((("leonow", 345), ("beljajew", 735))): Q.p(f"{n}_{'shock' if t < vh - .05 else 'point' if i == 0 else 'hold'}", x + (4 * sn(t * 31 + i) if t > vh else 0), 1010, .80, sk + .18 + .1 * i, None, inn="pop", sh=.4, phase=i * .4)
            t > vh - .15 and Q.p("steuerhebel", 548, 1020, .74, vh - .15, None, sh=.35, fps=50)
        Q = P.teil(br + .24, ls + .22, "rechts", "links")
        if Q:
            Q.planet("earth", 540, 1640, 900, lon=60 + t * 6, lat=45, sun=(-36, 30), glow=(110, 170, 255)); x = lerp(250, 330, eout((t - br - .05) / .9)); y = 690; f = back((t - br - .22) / .2, 1.6) if t > br + .22 else 0
            if f > .02: Q.halo(x + 430, y, 420 * f, (255, 150, 60), .9); [Q.p("flamme", x + 470 + q * 70, y + 12 * sn(t * 40 + q), (1.25 - .25 * q) * f, None, rot=-90, sh=0, fps=60) for q in (1, 0)]
            Q.p("woschod2_ohne", x + 4 * sn(t * 50) * f, y + 4 * sn(t * 43) * f, .92, None, rot=-90, sh=.35); Q.word("BREMSEN!", 540, 262, 190, br + .12, None, "gold", .02, "pop"); [Q.trail([(20 + j * 34, y - 180 + 90 * i) for j in range(5)], (255, 220, 190), 7, .5 * (1 - f * .6)) for i in range(5)]
        Q = P.teil(ls + .22, mt - .06, "rechts", "links")
        if Q:
            Q.p("karte_taiga", 540, 720, .90, None, sh=.45); zx, zy, lx, ly = 335, 800, 822, 560; k = ss(hu - .1, db + .05, t); zz = back((t - ls - .15) / .3, 2)
            for r_, c in ((92, (240, 60, 50)), (66, (255, 250, 240)), (40, (240, 60, 50)), (15, (255, 250, 240))): X, Y, z = Q.xy(zx, zy); cv2.ellipse(Q.img, (int(X * 16), int(Y * 16)), (int(r_ * zz * z * 16), int(r_ * .80 * zz * z * 16)), 0, 0, 360, c[::-1], -1, cv2.LINE_AA, 4)
            fl = ss(ls + .15, db + .02, t); F_ = [(lerp(-60, lx, u), lerp(690, ly, u) - 330 * sn(pi * u ** .85)) for u in np.linspace(0, 1, 40)]; n = int(39 * fl); n > 2 and Q.trail(F_[max(0, n - 16):n + 1], (110, 190, 255), 20, .8 * (1 - ss(db, db + .3, t)))
            if t > db: m = eout((t - db) / .3); [linie(Q, [(lerp(zx, lx, u * m), lerp(zy, ly, u * m)), (lerp(zx, lx, (u + .05) * m), lerp(zy, ly, (u + .05) * m))], 13, (255, 90, 40)) for u in np.arange(.14, .90, .10)]
            Q.p("kapsel_zu", *F_[n], .17, None, rot=t * 200 * (fl < 1), sh=.4)
            Q.tag("Ziel", zx, zy + 112, 58, "gruen", ls + .2, None); t > db and (Q.halo(lx, ly, 110, (255, 160, 80), .7), Q.burst(lx, ly, db + .05, 26, "spark", 420, .8, 4)); Q.word("DANEBEN!", 540, 262, 190, db - .08, None, "rot", .02, "pop"); Q.tag("Hunderte Kilometer", 470, 1040, 58, "orange", hu - .1, None)
        Q = P.teil(mt - .06, None, "rechts")
        if Q:
            himmel2(Q, (120, 160, 214), (226, 234, 246)); fa = wa - .02; q = eout((t - mt + .2) / (fa - mt + .2), 1.5) if t < fa else 1; y = lerp(420, 985, q); x = 540 + 26 * sn(t * 2.2) * (1 - q); forst(Q, TAG, vorn=False)
            if t < fa + .9: tp(Q, "fallschirm", x + 10 * sn(t * 2), y - 330 + 150 * ss(fa, fa + .8, t), 1.10, rot=7 * sn(t * 2.2) + 40 * ss(fa, fa + .8, t), a=1 - ss(fa + .4, fa + .85, t), frame=0)
            Q.p("kapsel_zu", x, y, .40, None, rot=8 * sn(t * 2.2) * (1 - q), sh=.35); puff(Q, x, 1070, fa, 14, 330, (255, 255, 255), 1.0, .4); Q.burst(x, 1050, fa, 40, "ice", 620, 1., 5)
            [tp(Q, n, a, b, s, foot=True) for n, a, b, s in (("tanne_gross", 130, 1175, .82), ("tanne_schmal", 960, 1185, .86), ("tanne_schmal", 300, 1090, .55), ("tanne_gross", 800, 1095, .55))]; flocken(Q, 34)
        ruhig(P); nachhall(P); oxi()

    # ------------------------------------------------ Nacht im Wald: Kaelte, Augen, Wolf, Baer, Tuer weg
    def nachtwald(Q, t, k=0.):      # k = 0 Nacht .. 1 Tag
        himmel2(Q, mix((10, 14, 44), (120, 160, 214), k), mix((44, 58, 118), (226, 234, 246), k)); k < .98 and stern(Q, 70, 1 - k); k < .98 and Q.planet("moon", 650, 470 - 900 * k, 112, lon=8, sun=(-24, 20), glow=(170, 190, 255)); k < .98 and Q.polarlicht(480, 210 - 500 * k, 1300, 620, .30 * (1 - k)); forst(Q, mix(NACHT, TAG, k), vorn=False)
    def wald(P, t, oxi):
        h = Z["wald"]; fa, mi_, dr, gr, un, le, wo, ba, ox, we, tu, di, ab = h("fast"), h("minus"), h("30"), h("Grad"), h("Und"), h("leben"), h("Wölfe"), h("Bären"), h[1], h[2], h("Tür", 2), h("Die"), h("abgesprengt")
        Q = P.teil(h.a, we - .10, None, "links")
        if Q:
            nachtwald(Q, t); an = ss(wo - .15, wo + .1, t); ab_ = ss(wo - .30, wo, t)
            for i, (x, y, s) in enumerate(((110, 900, 1.9), (960, 920, 2.0), (400, 850, 1.4), (690, 870, 1.6), (1010, 760, 1.2), (215, 770, 1.2), (545, 800, 1.1))): augen(Q, x, y, s, un + .05 + .11 * i, i=i)
            t > wo - .2 and tp(Q, "wolf_heult", 960, 1000 + 420 * (1 - eout((t - wo - .1) / .3)), .55, (1.12, 1.0, .92), foot=True, flip=True); t > wo - .2 and tp(Q, "wolf_heult", 735, 990 + 420 * (1 - eout((t - wo + .2) / .3)), .76, (1.22, 1.12, 1.04), foot=True, flip=False)
            t > ba - .2 and tp(Q, "baer_wild", 480, 925 + 300 * (1 - back((t - ba + .2) / .35, 1.3)), .58, (.72, .60, .62), foot=True)
            tp(Q, "kapsel_auf", 235, 1020, .38, (.72, .58, .56)); [tp(Q, n, a, b, s, NACHT, foot=True) for n, a, b, s in (("tanne_schmal", 70, 1190, .80), ("tanne_gross", 1020, 1190, .80))]
            v = -29 * ss(h.a + .05, dr + .02, t); ze = 1 - ss(un - .05, un + .2, t)
            if ze > .02: Q.p("thermometer", 250, 600, 1.0 * ze, h.a + .02, None, frame=0, sh=.4); Q.count(f"–{abs(int(v))} °C", 620, 262, 200, h.a + .1, un - .05, "eis")
            Q.word("AUUUUUH!", 520, 262, 170, wo - .06, ox - .1, "blau", .02); flocken(Q, 44, 1, v=1.3); Q.extrem("kaelte", .55 * ss(h.a, gr, t))
        Q = P.teil(we - .10, None, "rechts", "links")
        if Q:
            rk = ss(di - .22, di + .16, t); nachtwald(Q, t, rk); TI, TK = mix(NACHT, TAG, rk), mix((.90, .80, .84), TAG, rk); bum = ab + .10; zu = di - .06 < t < bum; cx, cy, s = 560, 735, .80; Q.halo(cx, cy, 480, (255, 180, 110), .25); [tp(Q, n, a, b, s_, TI, foot=True) for n, a, b, s_ in (("tanne_schmal", 60, 1120, .85), ("tanne_gross", 1040, 1130, .85))]
            tp(Q, "kapsel_zu" if zu else "kapsel_auf", cx + (5 * sn(t * 90) if zu and t > ab - .2 else 0), cy, s, TK); px, py = cx - 48, cy - 14
            if t < di: Q.word("?", px, py + 10, 330, tu - .12, di - .14, "gold", 0, "pop")
            if t > di: Q.tag("Rückblende: nach der Landung", 540, 225, 52, "dunkel", di - .02, bum + .1)
            if t > bum:
                e = t - bum; u = cl(e / .62); x, y = lerp(px, 250, u), lerp(py, 1075, u) - 420 * sn(pi * u) * (1 - .3 * u); Q.halo(px, py, 520, (255, 180, 90), 1.4 * math.exp(-e * 6)); Q.burst(px, py, bum, 70, "spark", 900, 1., 6); tp(Q, "kapsel_tuer", x, y, lerp(.62, .52, u), TK, frame=(e * 44) if u < 1 else 27, rot=lerp(0, -28, u)); puff(Q, 250, 1100, bum + .60, 12, 260, (210, 225, 255), .9, .35); Q.word("WUMMS!", 540, 262, 210, bum - .04, None, "rot", .02, "pop")
            flocken(Q, 34, 1, v=1.2)
        ruhig(P); nachhall(P); oxi()

    # ------------------------------------------------ Hilfe: Hubschrauber, Kleider in den Baeumen, Fallschirm-Decken
    def hilfe(P, t, oxi):
        h = Z["hilfe"]; hu, fi, ka, ni, la, er, wi, wm, kl, vi, bl, ba, hg, dz, wk, fs = h("Hubschrauber"), h("findet"), h("kann"), h("nicht"), h("landen"), h("Er"), h("wirft"), h("warme"), h("Kleider"), h("Vieles"), h("bleibt"), h("Bäumen"), h("hängen"), h[1], h("wickeln"), h("Fallschirm")
        Q = P.teil(h.a, dz - .10, None, "links")
        if Q:
            himmel2(Q, (96, 160, 226), (232, 240, 248)); [tp(Q, "wolke", (120 + 460 * i - t * 30) % 1400 - 150, 300 + 80 * (i % 2), .6, a=.75, sh=0) for i in range(3)]; forst(Q, TAG, vorn=False)
            hx = track([(0, (1500,)), (hu - .25, (600,), 1.3, "out"), (er - .1, (520,), .5)], t)[0] + 12 * sn(t * 1.4); hy = track([(0, (420,)), (ka - .05, (545,), .62), (la + .12, (430,), .45, "back")], t)[0] + 9 * sn(t * 2.3); en = la + .10
            B2 = ((430, 985, .47, "tanne_schmal"), (668, 985, .49, "tanne_schmal"), (548, 1000, .53, "tanne_gross"), (285, 1085, .66, "tanne_schmal"), (805, 1085, .66, "tanne_schmal")); [tp(Q, n, x, y, s, foot=True, rot=.8 * sn(t * 1.2 + x)) for x, y, s, n in B2]; tp(Q, "kapsel_auf", 540, 990, .27); [Q.p(f"{n}_{'cheer' if t > fi - .1 and t < la else 'sad' if t > la else 'wave'}", x, 1150, .50, None, anchor="foot", sh=.3, phase=i * .3) for i, (n, x) in enumerate((("leonow", 425), ("beljajew", 655)))]
            B_ = ((135, 1195, 1.0, "tanne_gross"), (945, 1200, 1.02, "tanne_gross")); wk_ = 5 * sn(t * 30) * math.exp(-max(0, t - en) * 4) * (t > en); [tp(Q, n, x, y, s, foot=True, rot=wk_ * (.4 + .3 * i) + .8 * sn(t * 1.3 + i)) for i, (x, y, s, n) in enumerate(B_)]
            KL = (("jacke_warm", .46, 150, 600, wi), ("hose_warm", .44, 935, 620, wm), ("fellstiefel", .38, 290, 770, wm + .28), ("jacke_warm", .42, 800, 800, kl), ("hose_warm", .38, 985, 900, kl + .25), ("fellstiefel", .36, 100, 880, kl + .5))
            for i, (n, s, x, y, t0) in enumerate(KL):
                e = (t - t0) / .75
                if e > 0: u = cl(e); q = back(cl((e - 1) / .3), 2) if e > 1 else 0; X, Y = lerp(hx, x, eout(u, 1.6)), lerp(hy + 90, y, u * u); Q.p(n, X, Y, s, None, rot=(1 - u) * 260 * (-1) ** i + 13 * sn(t * 2.4 + i) * (u >= 1), frame=0 if u >= 1 else None, sh=.4); puff(Q, x, y + 30, t0 + .75, 7, 110, (255, 255, 255), .7, .35)
            Q.p("hubschrauber", hx, hy, .74, None, rot=-3 + 3 * sn(t * 1.7) + (7 if t < ka else 0) * (1 - ss(hu + .3, ka, t)), sh=.3); t > en - .05 and [Q.burst(q, 640, en, 14, "star", 420, .7, 4 + q % 5, size=.6) for q in (430, 548, 668)]
            Q.tag("gefunden!", 540, 190, 70, "gruen", fi - .08, ka - .05); Q.word("GEHT NICHT!", 540, 205, 150, ni - .06, er - .1, "rot", .02, "pop"); Q.tag("warme Kleider", 540, 190, 66, "blau", wm - .1, vi - .1); Q.word("HÄNGT FEST!", 540, 205, 145, ba - .1, None, "gold", .02, "pop"); flocken(Q, 22)
        Q = P.teil(dz - .10, None, "rechts", "rechts")
        if Q:
            himmel2(Q, (58, 44, 110), (240, 150, 110)); stern(Q, 30, .5); forst(Q, ABEND, vorn=True); um = fs + .12; zi = lambda i: 5 * sn(t * 58 + i * 2) * (.4 + .6 * (sn(t * 5 + i) > 0)); y = lerp(100, 890, cl((t - dz) / (um - dz)) ** 1.15)
            for i, x in enumerate((330, 750)):
                n = ("leonow_sad", "beljajew_sad")[i] if t < um else ("leo_wickel", "bel_wickel")[i]; k = 1 + .14 * math.exp(-max(0, t - um) * 6) * sn((t - um) * 24) if t > um else 1; Q.p(n, x + zi(i), 1125, .92 * k, None, anchor="foot", sh=.4, phase=i * .4); u = (t * .8 + i * .5) % 1; Q.halo(x + 50 + 90 * u, 800 - 60 * u, 24 + 60 * u, (235, 240, 255), .5 * (1 - u))
            if t < um + .1: Q.p("schirm_tuch", 540 + 26 * sn(t * 3), y, 1.12, None, rot=7 * sn(t * 3), sh=.4, a=1 - ss(um - .04, um + .1, t))
            puff(Q, 540, 880, um, 10, 380, (255, 200, 150), .6, .3); Q.word("BRRRRR!", 540, 262, 190, um + .02, None, "eis", .03); flocken(Q, 40)
        ruhig(P); nachhall(P); oxi()

    # ------------------------------------------------ Ende: zwei Naechte im Zeitraffer, Ski, Skitour, Skilift
    def ende(P, t, oxi):
        h = Z["ende"]; er, zw, na, kom, ra, uw, wi, au, sk, so, en, ws, ge, mt, to, ox = h("Erst"), h("zwei"), h("Nächten"), h("kommen"), h("raus"), h("Und"), h("wie"), h("Auf"), h("Ski"), h[1], h("endet"), h("Weltraumspaziergang"), h("Geschichte"), h("mit"), h("Skitour"), h[2]
        Q = P.teil(h.a, so - .06, None, "links")
        if Q:
            u = cl((t - h.a) / 2.6) * 2; n = ss(.12, .62, .5 - .5 * cs(2 * pi * u)) if u < 2 else 0; ti = mix(TAG, NACHT, n); himmel2(Q, [lerp(a, b, n) for a, b in zip((96, 160, 226), (10, 14, 44))], [lerp(a, b, n) for a, b in zip((236, 240, 246), (44, 58, 118))]); stern(Q, 60, n * .95) if n > .1 else None
            for q in range(3):      # Sonne und Mond ziehen vorbei
                b = (u - q) * pi; x, y = (540 - 620 * cs(b + pi / 2), 900 - 420 * sn(b + pi / 2)) if q < 2 else (lerp(1340, 940, cl((u - 1.5) * 2)), 480); y < 900 and (Q.halo(x, y, 260, (255, 220, 130), .8), Q.p("sonne_comic", x, y, .30, None, sh=0)) if abs(u - q) < .5 else None
            for q in range(2):
                v = u - q - .5
                if abs(v) < .5: x, y = 540 + 620 * sn(v * pi), 900 - 400 * cs(v * pi); Q.planet("moon", x, y, 84, lon=8, sun=(-24, 20), glow=(170, 190, 255))
            forst(Q, ti); tp(Q, "kapsel_auf", 540, 1010, .36, ti)
            Q.tag("1 Nacht", 540, 262, 84, "lila", h.a + .15, h.a + 1.22); Q.tag("2 Nächte!", 540, 262, 84, "blau", h.a + 1.45, h.a + 2.55)
            Q.word("UND WIE?", 540, 262, 180, uw - .05, au - .34, "cream", .03, "pop")
            if t > au - .25:
                k = (t - au + .25) / (so - .06 - au + .25); x = lerp(-320, 760, eout(k, 1.6)); y = 1165 - 90 * abs(sn(k * 5)) * (k < .35); Q.p("bel_ski", x - 400, y - 60, .98, None, anchor="foot", sh=.4, rot=3 * sn(t * 6 + 1), phase=.6); Q.p("leo_ski", x, y, 1.08, None, anchor="foot", sh=.4, rot=3 * sn(t * 6)); [Q.halo(x - 160 - 200 * v, 1130 - 90 * v * (1 + .4 * sn(i)), 26 + 60 * v, (255, 255, 255), .8 * (1 - v)) for i in range(9) for v in [(t * 1.8 + i / 9) % 1]]
                Q.word("AUF SKI!", 540, 262, 230, au - .05, None, "gold", .025, "pop"); Q.burst(540, 420, sk, 44, "confetti", 760, 1.1, 5)
            flocken(Q, 26)
        Q = P.teil(so - .06, None, "rechts")
        if Q:
            himmel2(Q, (80, 144, 220), (244, 226, 206)); v = (t - so) * 330; Q.halo(940, 470, 330, (255, 224, 150), .6); Q.p("sonne_comic", 940, 470, .26, None, sh=0); gl = ss(to - .5, to + .1, t); o = ss(ox - .35, ox, t); forst(Q, TAG, dx=-v)
            lx = lerp(1500, 830, eout((t - mt + .1) / 1.1)) + 900 * ein(o); t > mt - .1 and tp(Q, "hubschrauber", lx + 40, 735, .52, foot=False, frame=int(t * 30) % 10)
            k = ss(ws - .15, ws + .15, t) * (1 - ss(mt - .1, mt + .15, t))
            if k > .02: Q.p("gedankenwolke", 600, 470, .62 * k, None, sh=.35); Q.p("leonow_float", 640, 465 + 8 * sn(t * 2), .46 * k, None, rot=10 * sn(t * 1.5), sh=.3); leine(Q, (370, 540), (612, 490), 40, t) if k > .9 else None
            Q.trail([(-40 + 90 * j, 1155 + 3 * j) for j in range(9)], (200, 180, 150), 9, .35)
            [(Q.p(n, x + 26 * sn(t * 1.6 + i * 2) - 1500 * ein(o), y, .92, None, anchor="foot", sh=.4, phase=i * .55), [Q.halo(x - 130 - 170 * q - 1500 * ein(o), y - 20 - 60 * q, 20 + 46 * q, (255, 255, 255), .7 * (1 - q)) for j in range(6) for q in [(t * 1.7 + j / 6 + i * .3) % 1]]) for i, (n, x, y) in enumerate((("bel_ski", 300, 1120), ("leo_ski", 660, 1165)))]
            Q.word("SKITOUR!", 540, 262, 210, to - .10, ox - .2, "gold", .025, "pop"); flocken(Q, 22)
            if o > .02: Q.p("gedankenwolke", 725, 480, .66, ox + .15, None, sh=.35); Q.p("sessellift", 725, 470 + 6 * sn(t * 2), .66, ox + .30, None, sh=.35); Q.p("ski_paar", 345, 1172, .62, ox - .18, None, rot=-4 + 3 * sn(t * 3), sh=.4)
        ruhig(P); nachhall(P); oxi()

    H, O, A, L, G, W_, I, N = (Z[k] for k in ("hook", "ort", "anzug", "luke", "landung", "wald", "hilfe", "ende")); BU = W_("abgesprengt") + .10; FA = G("Wald") - .02
    return dict(
        mood="suspense", counter=None, theme=dict(hook="space", ort="deep", anzug="cold", luke="rose", landung="dusk", wald="deep", hilfe="schnee", ende="tag"),
        trans=dict(ort="zoom", anzug="left", luke="up", landung="right", wald="left", hilfe="right", ende="left"),
        scenes=dict(hook=hook, ort=ort_, anzug=anzug, luke=luke, landung=landung, wald=wald, hilfe=hilfe, ende=ende),
        cam=[(0, (0, 0, 1.06)), (H("passt") - .2, (0, 20, 1.0), .5), (O.a, (0, 0, 1.0), .01), (A.a, (0, 0, .98), .01), (A.a + .1, (0, -10, 1.06), 2.4), (A("bläht"), (10, -20, 1.07), 1.2), (L.a, (0, 0, 1.0), .01), (G.a, (0, 0, 1.0), .01), (W_.a, (0, 0, 1.0), .01), (W_("Und"), (0, 30, 1.08), 1.4), (W_[2] - .3, (0, 0, 1.0), .3), (I.a, (0, 0, 1.0), .01), (N.a, (0, 0, 1.0), .01)],
        shake=[(H("passt") + .04, 20), (H("zurück") + .14, 14), (H("Raumschiff") + .2, 12), (A("steif"), 14), (L("vor") + .27, 14), (L("Haustür") + .68, 10), (L("misslingt") + .02, 18), (L("Riskant"), 10), (L("drin"), 13), (G("streikt") + .06, 22), (G("daneben"), 10), (FA, 22), (BU, 28), (BU + .60, 12), (I("landen") + .10, 14), (I("Fallschirm") + .12, 9), (N("Ski") - .05, 13)],
        rumble=[(G("bremsen"), G[1] + .1, 7)], blur=[(q - .4, q + .1) for q in (O[1], L("Der", 2), L[1], L("Dann"), G("bremsen") + .24, G[1] + .22, G("mitten"), I[1], N[1])], warp=[(.05, .5), (O.a, 1.6)], flash=[(G("streikt") + .06, .22), (W_("Die") - .06, .18), (BU, .30)],
        oxi=oxi_plan(V, [(H.a, "klein_links", "shock", "wow", dict(zu=(540, 560))), (H("Raumschiff") + .1, None, "think", "wow", dict(zu=(540, 600))), (H[1] - .28, (205, 1190, .72), "talk", "wow", dict(zu=(560, 560), huepf=True)),
                         (O.a, "klein_rechts", "sideL", "happy", dict(zu=(300, 700))), (O("Alexej") - .1, "klein_links", "point", "wow", dict(zu=(800, 600))), (O[1], "klein_rechts", "wave", "joy", dict(zu=(540, 700))),
                         (A.a, "klein_links", "side", "think", dict(zu=(560, 700))), (A("bläht") - .1, None, "shock", "wow", dict(zu=(560, 700), huepf=True)), (A("steif"), None, "point", "wow", dict(zu=(560, 700))),
                         (L.a, "klein_rechts", "sideL", "happy", dict(zu=(500, 700))), (L("Haustür"), None, "shrug", "meh", dict(zu=(500, 700))), (L("Der", 2), "klein_links", "up", "joy", dict(zu=(540, 600))), (L("misslingt"), None, "shock", "sad", dict(zu=(540, 700), huepf=True)), (L[1], "klein_links", "hold", "think", dict(zu=(540, 600))), (L("Riskant") - .05, None, "shock", "wow", dict(zu=(700, 560))), (L("Dann"), "klein_rechts", "sideL", "think", dict(zu=(540, 600))), (L("drin") - .05, None, "up", "joy", dict(zu=(540, 600), huepf=True)), (L[2] - .28, (905, 1185, .72), "talk", "joy", dict(zu=(540, 800), huepf=True)),
                         (G.a, "klein_links", "shrug", "meh", dict(zu=(540, 600))), (G("streikt"), None, "shock", "wow", dict(zu=(700, 560), huepf=True)), (G("bremsen"), "klein_links", "hug", "wow", dict(zu=(600, 700))), (G[1] + .1, "klein_rechts", "sideL", "think", dict(zu=(400, 700))), (G("daneben"), None, "shock", "wow", dict(zu=(780, 600))), (G("mitten") + .1, "klein_rechts", "shock", "wow", dict(zu=(540, 800))),
                         (W_.a, "klein_rechts", "hug", "sad", dict(zu=(400, 600))), (W_("Und"), None, "hug", "wow", dict(zu=(300, 900))), (W_("Wölfe") + .05, None, "shock", "wow", dict(zu=(760, 800), huepf=True)), (W_[1] - .28, (225, 1185, .80), "shock", "wow", dict(zu=(700, 640), huepf=True)), (W_[2] - .1, "klein_rechts", "think", "think", dict(zu=(520, 700))), (BU, None, "shock", "wow", dict(zu=(400, 800), huepf=True)),
                         (I.a, "klein_rechts", "up", "joy", dict(zu=(600, 450))), (I("nicht"), None, "shock", "sad", dict(zu=(540, 600))), (I("Er"), "klein_links", "up", "happy", dict(zu=(540, 450))), (I("Vieles"), None, "shrug", "meh", dict(zu=(300, 700))), (I[1], (540, 1165, .37), "hug", "sad", dict(zu=(540, 700))),
                         (N.a, "klein_links", "think", "think", dict(zu=(540, 400))), (N("Auf") - .1, "klein_rechts", "up", "joy", dict(zu=(500, 800), huepf=True)), (N[1], "klein_rechts", "thumbs", "joy", dict(zu=(500, 900))), (N[2] - .28, "gross_links", "talk", "think", dict(zu=(700, 500), huepf=True)), (N("Skilift") + .1, None, "shrug", "happy", dict(zu=(700, 480), huepf=True))],
                     hops=[], spins=[], props=[["schal", W_.a - .1, T + 1]]),
        sfx=ton("leonov-woelfe", dazu=[(.02, "whoosh", .30)]))
