"""dino-spawn: «Du spawnst bei den Dinos. In 10 Minuten kommt der Asteroid.» Drei Verstecke im Test, Serie «Du spawnst in …» (Folge 2)
Gegenstand: das winzige Saeugetier, sichtbar ab Bild 1, eingeloest im letzten Satz («Oma?!»).
Ort: Tanis (North Dakota), rund 3000 km vom Einschlag. Abstand 12'000 km = 10 Minuten bei 20 km/s, im Bild massstaeblich (1 Erddurchmesser)."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop, blit
import dino_asteroid_3d as DA
from dino_asteroid_3d import tp, feuerball
from gewicht_3d import himmel
from heissester_planet import dampf, glutregen, ruhig, linie
from sonnenfahrt_3d import oxi_an
from vulkan_spawn import spawn, herzen
sn, cs, pi = math.sin, math.cos, math.pi
S3.THEMES.update(d_tag=((60, 120, 190), (110, 176, 220), (200, 226, 236), (120, 180, 220), (170, 214, 236)), d_glut=((60, 14, 14), (150, 40, 20), (230, 110, 40), (170, 50, 40), (210, 100, 40)))
W, H = S3.W, S3.H
mix = lambda a, b, k: tuple(x + (y - x) * k for x, y in zip(a, b))
def land(P, glut=0., dunkel=0., baum=True, tint=None, kahl=0.):
    """Urzeitwiese; glut 0..1 faerbt Himmel und Licht rot, dunkel 0..1 = Staubnacht"""
    o, u = mix((62, 140, 214), (70, 8, 10), glut), mix((206, 232, 240), (255, 120, 30), glut); himmel(P, mix(o, (14, 12, 20), dunkel), mix(u, (52, 42, 46), dunkel), y0=0, y1=1050)
    T = tint or mix(mix((1, 1, 1), (.34, .52, 1.10), glut), (.30, .28, .30), dunkel)
    if glut < .3 and dunkel < .3: P.halo(190, 300, 420, (255, 246, 210), .55)
    if baum: [tp(P, "baumfarn", x, y, s, tuple(v * .92 for v in T), rot=1.6 * sn(P.t * 1.1 + x), fuss=True) for x, y, s in ((90, 1010, .62), (985, 1000, .70), (790, 960, .40), (300, 955, .36))]
    kahl < 1 and tp(P, "urwiese", 540, 1440, 1.10, T); kahl > 0 and tp(P, "urwiese_kahl", 540, 1440, 1.10, T, a=kahl)
def stern(P, x, y, r=1.):
    q = 1 + .12 * sn(P.t * 9); P.halo(x, y, 260 * r * q, (255, 226, 170), .9); P.halo(x, y, 90 * r, (255, 255, 245), 1.); X, Y, z = P.xy(x, y)
    for a, l in ((0, 120), (pi / 2, 120), (pi / 4, 60), (-pi / 4, 60)):
        l *= r * q * z; cv2.line(P.img, (int(X - l * cs(a)), int(Y - l * sn(a))), (int(X + l * cs(a)), int(Y + l * sn(a))), (236, 250, 255), max(2, int(5 * r)), cv2.LINE_AA)
    cv2.circle(P.img, (int(X), int(Y)), int(22 * r * z), (255, 255, 255), -1, cv2.LINE_AA)
def uhr(P, s, farbe="gold"): P.fixed.count(f"{int(max(0, s)) // 60}:{int(max(0, s)) % 60:02d}", 540, 196, 120, -9, None, farbe, maxw=420)
def perlen(P, t0, n=70, boden=1120, gr=1., seed=3):
    """gluehende Glaskuegelchen regnen schraeg vom Himmel"""
    r = np.random.default_rng(seed); t = P.t - t0
    for i in range(n):
        x0, v, ph, s, yb = r.uniform(-60, 1300), r.uniform(1500, 2300), r.random(), r.uniform(.10, .26) * gr, boden + r.uniform(-130, 90); per = (yb + 200) / v + .55; e = t - ph * per
        if e < 0: continue
        e %= per; y = -200 + v * e; x = x0 - .16 * v * e
        if y < yb: P.trail([(x + .16 * 190 * k / 5, y - 190 * k / 5) for k in range(5, -1, -1)], (40, 140, 255), 60 * s, .9); tp(P, "glasperle", x, y, s, (.55, 1.0, 1.5))
        else: u = (y - yb) / v; h = 300 * u * (1 - u / .55) * 2; tp(P, "glasperle", x0 - .16 * (yb + 200) + 90 * u * (-1) ** i, yb - max(0, h) * .6, s, (.6, .95, 1.2))
def maus(P, x, y, s, flip=False, sh=.3, **k): tp(P, "urmaus", x, y, s, fuss=True, flip=flip, sh=sh, **k)
def brille(P, x, y, s):
    X, Y, z = P.xy(x, y); r = int(62 * s * z)
    for dx in (-66, 66): cv2.circle(P.img, (int(X + dx * s * z), int(Y)), r, (40, 40, 52), max(3, int(13 * s)), cv2.LINE_AA)
    cv2.line(P.img, (int(X - 8 * s), int(Y)), (int(X + 8 * s), int(Y)), (40, 40, 52), max(3, int(12 * s)), cv2.LINE_AA)
def bau(P, glut=1., y=805):
    himmel(P, (74, 8, 10), (255, 126, 34), y0=0, y1=330); P.halo(540, 120, 700, (255, 150, 60), .6 * glut); [tp(P, "feuer", x, 322, .26 + .05 * sn(P.t * 9 + x), (.5, 1, 1.1), rot=5 * sn(P.t * 8 + x), fuss=True) for x in (90, 250, 520, 690, 1010)]
    X0, Y0, _ = P.xy(0, y + 900); Y0 = int(cl(Y0, 0, H)); Xa, Xb = int(cl(P.xy(-170, 0)[0], 0, W)), int(cl(P.xy(1250, 0)[0], 0, W)); P.img[Y0:, Xa:Xb] = (18, 30, 50); tp(P, "erdbau", 540, y, 1.0); g_ = np.clip((np.arange(H) - (Y0 - 330)) / 260., 0, 1)[:, None, None]; P.img[:, Xa:Xb] = (P.img[:, Xa:Xb] * (1 - g_) + np.array([18, 30, 50]) * g_).astype(np.uint8)

def direct(V):
    Z = worte(V); T = V.dur; K, D, N, B, F, G, L, U, E = (Z[k] for k in ("hook", "da", "stern", "baum", "fluss", "glas", "glut", "bau", "ende")); AUF = K("Dinos") + .10
    def hook(P, t, oxi):
        land(P); stern(P, 905, 560, .55); w = ss(AUF, AUF + .3, t); tp(P, "trex_gross", lerp(1420, 745, eout((t + .25) / .55)), 1120, .66 + .07 * ss(AUF, V.S("hook")["end"], t), fuss=True, sh=.35); maus(P, 965, 1168, .20)
        f = ein(t / AUF, 1.7) if t < AUF else 1; oxi_an(P, 235, lerp(860, 1165, f) + (26 * math.exp(-(t - AUF) * 5) * sn((t - AUF) * 14) if t > AUF else 0), .56); spawn(P, 235, 1130, 0, AUF + .1, b=180)
        P.word("DU SPAWNST", 540, 340, 138, -9, K("In") - .1, "cream", 0, maxw=900); P.word("BEI DEN DINOS", 540, 462, 122, -9, K("In") - .1, "gold", 0, maxw=900); uhr(P, 600 - max(0, t - K("In")) * 1., "cream" if t < K("In") else "rot")
        P.word("10 MINUTEN", 540, 340, 140, K("10") - .04, None, "rot", .02, "pop", maxw=900); P.word("BIS ZUM EINSCHLAG", 540, 456, 98, K("Asteroid") - .05, None, "cream", .02, "pop", maxw=900)
    def da(P, t, oxi):
        t1 = D[1] - .12; Q = P.teil(D.a, t1, None, "links")
        if Q:
            land(Q); Q.halo(560, 760, 520, (255, 240, 190), .3); k = eout((t - D.a) / .5); tp(Q, "trex_gross", 770, 1400, lerp(.95, 1.22, k), fuss=True); Q.word("T-REX!", 540, 372, 190, D("T-Rex") - .04, D("Aber") - .05, "gruen", .03, "pop"); Q.word("NICHT DEIN", 540, 330, 130, D("nicht") - .05, None, "cream", .02, "pop", maxw=900); Q.word("PROBLEM", 540, 450, 150, D("Problem") - .05, None, "gold", .02, "pop", maxw=900)
        Q = P.teil(t1, None, "rechts", None)
        if Q:
            land(Q, baum=False); Q.word("NUR 1 VERSTECK", 540, 330, 120, D("ein", 2) - .05 if False else D[1] + .15, None, "cream", .02, "pop", maxw=900); Q.word("RETTET DICH", 540, 446, 130, D("rettet") - .05, None, "gold", .02, "pop", maxw=900)
            for i, (x, nm, c) in enumerate(((285, "BAUM", "gruen"), (580, "FLUSS", "blau"), (880, "ERDE", "orange"))):
                e = t - D[1] - .35 - .22 * i
                if e > 0:
                    s = back(e / .4); Q.halo(x, 730, 210 * s, (255, 250, 220), .5)
                    if i == 0: tp(Q, "baumfarn", x, 880, .44 * s, fuss=True, sh=.3)
                    elif i == 1: tp(Q, "riesenwelle", x, 870, .30 * s, fuss=True, sh=.3)
                    else:
                        im = prop("erdbau")["spr"][0]; X, Y, z = Q.xy(x, 720); r = int(150 * s * z); q = Q.img.copy(); blit(q, im, X, Y - 62 * s, .29 * s * z); m = np.zeros((H, W), np.uint8); cv2.circle(m, (int(X), int(Y)), r, 255, -1, cv2.LINE_AA); Q.img[m > 127] = q[m > 127]; cv2.circle(Q.img, (int(X), int(Y)), r, (236, 250, 255), 9, cv2.LINE_AA)
                    Q.tag(nm, x, 940, 50, c, D[1] + .45 + .22 * i)
            maus(Q, lerp(1300, 690, eout((t - D("winziges") + .3) / .8)) if t > D("winziges") - .3 else 1400, 1165, .42)
        uhr(P, 585 - (t - D.a) * 2); oxi()
    def stern_(P, t, oxi):
        t1, t2 = N("Noch") - .15, N[1] - .12; Q = P.teil(N.a, t1, None, "links")
        if Q: himmel(Q, (30, 88, 176), (150, 206, 236), y0=0, y1=1500); [tp(Q, "baumfarn", x, 1260, s, (.5, .55, .5), fuss=True) for x, s in ((60, .9), (1010, 1.0))]; stern(Q, 640, 760, 1.5 * back((t - N.a - .1) / .5)); Q.word("SIEHST DU", 540, 330, 120, N.a + .15, None, "cream", .02, "pop"); Q.word("DEN STERN?", 540, 446, 130, N("Stern") - .05, None, "gold", .02, "pop", maxw=900)
        Q = P.teil(t1, t2, "rechts", "links")
        if Q:
            himmel(Q, (4, 6, 22), (16, 20, 52), y0=0, y1=1900); r = np.random.default_rng(4); [cv2.circle(Q.img, tuple(int(v) for v in Q.xy((r.uniform(0, 1080) - 46 * (t - t1)) % 1080, r.uniform(120, 1900))[:2]), int(r.integers(1, 4)), (220, 220, 230), -1) for _ in range(90)]
            ex, ey, R = 320, 880, 200; w = math.radians(-36); ax, ay = ex + 3 * R * cs(w), ey + 3 * R * sn(w); Q.planet("earth", ex, ey, R, lon=-92 + 5 * (t - t1), lat=24, sun=(30, 20), glow=(110, 170, 255)); k = ss(N("12"), N("Kilometer") + .2, t); p = [(ex + (R + 14 + (2 * R - 40) * u * k) * cs(w), ey + (R + 14 + (2 * R - 40) * u * k) * sn(w)) for u in np.linspace(0, 1, 15)]
            [linie(Q, p[i:i + 2], 9, (255, 214, 120)) for i in range(0, 14, 2)]; feuerball(Q, ax, ay, 30, -36 + 180 if False else 144, 1.) if False else (Q.halo(ax, ay, 150, (255, 190, 110), .9), tp(Q, "asteroid", ax, ay, .17, (1.9, 1.7, 1.5), rot=t * 20)); Q.tag("12'000 km", 590, 560 if False else 600, 60, "gold", N("12") + .1); Q.tag("1 Erdbreite", ex, ey + 250, 50, "blau", N("Erdbreite") - .1); Q.word("NOCH 10 MINUTEN", 540, 340, 112, N("Noch") - .02, None, "rot", .02, "pop", maxw=900)
        Q = P.teil(t2, None, "rechts", None)
        if Q:
            himmel(Q, (4, 6, 22), (16, 20, 52), y0=0, y1=1900); R = 385 + 13 * (t - t2); x, y, lo, la = 540, 800, -99 + 1.3 * (t - t2), 33; Q.planet("earth", x, y, R, lon=lo, lat=la, sun=(-20, 24), glow=(110, 170, 255)); a = ort(-89.5, 21.3, x, y, R, lo, la); b = ort(-103.5, 46, x, y, R, lo, la); k = ss(N("3000") - .1, N("3000") + .6, t); m = ((a[0] + b[0]) / 2 - 60, (a[1] + b[1]) / 2); p = [((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * m[0] + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * m[1] + u * u * b[1]) for u in np.linspace(0, k, 16)]
            k > .05 and linie(Q, p, 10, (255, 214, 120)); [linie(Q, [(a[0] + 190 * u_ * cs(w_), a[1] + 120 * u_ * sn(w_)) for w_ in np.linspace(0, 2 * pi, 30)], max(1, int(9 * (1 - u_))), (255, 140, 70)) for u_ in ((t * .8) % 1, (t * .8 + .5) % 1)]; Q.halo(a[0], a[1], 150 * (1 + .2 * sn(t * 8)), (255, 120, 40), .95); tp(Q, "asteroid_glut", a[0], a[1] - 6, .13); Q.tag("EINSCHLAG", a[0] + 150, a[1] + 74, 48, "rot", N("Mexiko") - .05)
            if k > .6: Q.p("pin", b[0], b[1], 110 / prop("pin")["spr"][0].h, N("3000") + .35, None, anchor="foot", inn="drop"); Q.tag("DU", b[0], b[1] - 160, 54, "blau", N("3000") + .6)
            k > .3 and Q.tag("3000 km", m[0] - 90, m[1] + 6, 54, "gold", N("3000") + .2); Q.word("KLINGT SICHER?", 540, 320, 118, N("Klingt") - .05, None, "gold", .02, "pop", maxw=900)
        t < t1 - .25 and uhr(P, 570 - (t - N.a) * 2); oxi()
    def titel(Q, nr, wort, t0, t1, farbe): Q.word(f"VERSTECK {nr}", 540, 316, 96, t0, t1, "cream", .02, "pop", maxw=900); Q.word(wort, 540, 430, 150, t0 + .25, t1, farbe, .02, "pop", maxw=900)
    def baum(P, t, oxi):
        tb = B("Beben"); g = .55 * ss(tb - .8, tb, t); land(P, g); q = ss(tb - .2, tb + .1, t); k = ein((t - tb - .1) / .7, 2) if t > tb + .1 else 0; zt = 7 * sn(t * 41) * q; w = -58 * k + 2.4 * sn(t * 30) * q; h_ = prop("baumfarn")["spr"][0].h * .62; fx, fy = 520, 1130; tp(P, "trike", 905 + zt, 1120, .46, fuss=True, sh=.3, flip=False); tp(P, "baumfarn", fx, fy, .62, rot=w, fuss=True, sh=.25); a = math.radians(w); tx, ty = fx + h_ * .80 * sn(a), fy - h_ * .80 * cs(a)
        P.figur_rot = w; oxi_an(P, tx, ty + 44, .34)
        if q: [linie(P, [(x0 + 60 * j + 14 * sn(j * 2.3 + x0), 1010 + 26 * j + 10 * cs(j * 1.9)) for j in range(5)], 12, (52, 30, 22)) for x0 in (120, 690)]; dampf(P, 540, 1130, tb, 14, (.55, .62, .72), 1.5, 1.6, 4, 620, 220, bis=T)
        titel(P, 1, "DER BAUM", B.a + .1, B("Nach") - .1, "gruen"); P.word("ERDBEBEN!", 540, 360, 160, tb - .04, B("Falsch") - .1, "rot", .02, "pop", maxw=900); P.stempel("FALSCH!", 540, 440, B("Falsch"), None, "rot", 150, -10); herzen(P, 5 if t < B("Falsch") else 4, weg=B("Falsch"))
    def fluss(P, t, oxi):
        land(P, .55); tw = F("schaukelt"); k = eout((t - tw) / .9) if t > tw else 0; yw = 1000
        X, Y, z = P.xy(0, yw); y0 = int(Y); g_ = np.linspace(0, 1, H - y0)[:, None, None]; f = np.array([176, 112, 62]) * (1 - g_) + np.array([70, 40, 26]) * g_; P.img[y0:] = np.repeat(f, W, 1).astype(np.uint8)
        for i in range(9): yy = yw + 14 + i * i * 8; linie(P, [(x, yy + (4 + 2 * i) * (1 + 2 * k) * sn(x * .016 - t * (3 - i * .1) + i * 1.7)) for x in range(-20, 1101, 24)], 4 + i // 3, (150, 206, 240))
        k > 0 and tp(P, "riesenwelle", lerp(1500, 750, k), 1215, .74, (.95, .86, .95), fuss=True); oxi_an(P, 235 + 14 * sn(t * 5), 1150 + 16 * sn(t * 3.4) - 20 * k, .50); tp(P, "baumstamm", 235 + 14 * sn(t * 5), 1150 + 16 * sn(t * 3.4) - 20 * k, .30, rot=6 * sn(t * 3.4))
        yv = np.array([1186 + 9 * sn(x * .018 - t * 3.4) for x in range(W)]); Yv = np.array([P.xy(0, v)[1] for v in yv]); a_ = int(Yv.min()); gy = np.arange(a_, H)[:, None]; m = np.clip(gy - Yv[None], 0, 1)[..., None]; c = np.array([138, 78, 42]) * (1 - (gy - a_) / (H - a_))[..., None] + np.array([66, 38, 24]) * ((gy - a_) / (H - a_))[..., None]; P.img[a_:] = (P.img[a_:] * (1 - m) + c * m).astype(np.uint8); [linie(P, [(x, yy + 9 * sn(x * .016 - t * 3.2 + yy)) for x in range(-20, 1101, 24)], 6, (120, 180, 226)) for yy in (1230, 1330, 1450, 1590, 1750)]
        titel(P, 2, "DER FLUSS", F.a + .1, F("Das") - .1, "blau"); P.word("10 METER", 540, 340, 170, F("10") - .05, F("Auch") - .1, "eis", .02, "pop", maxw=900); t > F("10") and t < F("Auch") and P.pfeil(150, 1000, 150, 560, 16, (255, 240, 180), t0=F("10")); P.stempel("AUCH FALSCH!", 540, 420, F("Auch") + .2, None, "rot", 118, -9); herzen(P, 4 if t < F("Auch") + .2 else 3, weg=F("Auch") + .2)
    def glas(P, t, oxi):
        t1 = G[1] - .2; Q = P.teil(G.a, t1, None, "links")
        if Q:
            land(Q, .62); tp(Q, "trike", 690, 1130, .56, (.5, .7, 1.05), fuss=True, sh=.3); perlen(Q, G.a - 3, 80); Q.word("ES REGNET", 540, 320, 120, G("regnet") - .05, None, "cream", .02, "pop", maxw=900); Q.word("GLAS!", 540, 446, 190, G("Glas") - .05, None, "gold", .02, "pop"); k = back((t - G("geschmolzenes") + .1) / .4)
            if k > .02: X, Y, z = Q.xy(300, 760); r = int(190 * k); Q.halo(300, 760, 330 * k, (255, 170, 80), .8); cv2.circle(Q.img, (int(X), int(Y)), r, (28, 16, 34), -1, cv2.LINE_AA); [tp(Q, "glasperle", 300 + x * k, 760 + y * k, s * k, (.7, 1.1, 1.35)) for x, y, s in ((-62, -30, .52), (70, -60, .36), (48, 70, .46), (-60, 92, .28))]; cv2.circle(Q.img, (int(X), int(Y)), r, (236, 250, 255), 10, cv2.LINE_AA); Q.tag("geschmolzenes Gestein", 318, 985, 42, "orange", G("geschmolzenes") + .2)
        Q = P.teil(t1, None, "rechts", None)
        if Q: land(Q, .7); perlen(Q, t1 - 3, 90, seed=6); tp(Q, "sonnenschirm", 560, 1150, 1.0, (.7, .85, 1.1), fuss=True) if False else None; oxi_an(Q, 540, 1180, .84); [Q.burst(540 + x, y, G[1] + .05 + .38 * i, 16, "star", 200, .5, 3) for i, (x, y) in enumerate(((-120, 640), (140, 700), (-40, 610)))]; Q.word("AUA!", 540, 370, 250, G[1] - .03, None, "rot", .02, "pop")
        herzen(P, 3 if t < t1 else 2, weg=t1); t < t1 - .1 and oxi()
    def glut(P, t, oxi):
        land(P, 1., kahl=.8); P.halo(540, 260, 900, (255, 160, 60), .75); [tp(P, "feuer", x, y, s + .05 * sn(t * 9 + x), (.45, 1., 1.1), rot=6 * sn(t * 8 + x), fuss=True) for x, y, s in ((95, 700, .40), (980, 660, .46), (790, 770, .28), (300, 785, .26), (640, 1010, .30), (420, 1040, .24))]; tp(P, "trex_gross", lerp(820, 640, (t - L.a) / 6), 1130, .62, (.16, .20, .34), fuss=True, phase=.3); perlen(P, L.a - 3, 26, seed=8); glutregen(P, 1.2, 50, v=300)
        P.extrem("hitze", ss(L("glüht"), L("heiss"), t)); P.word("DER HIMMEL GLÜHT", 540, 340, 116, L("glüht") - .05, L("heiss") - .15, "gold", .02, "pop", maxw=900); P.word("WIE IM", 540, 320, 120, L("heiss") - .05, None, "cream", .02, "pop"); P.word("BACKOFEN!", 540, 446, 160, L("Backofengrill") - .05, None, "rot", .02, "pop", maxw=900); herzen(P, 1); oxi()
    def hoehle(P, t, oxi):
        bau(P); tu = U("Unter"); e = t - tu; kx = track([(tu, (880, 200)), (tu + .35, (870, 620), .35), (tu + .7, (520, 1215), .35)], t) if e > 0 else (880, 268); perlen(P, U.a - 3, 24, 300, .8, 5); P.halo(480, 1040, 420, (255, 214, 150), .35); oxi_an(P, kx[0], kx[1], .30 if e < 0 else lerp(.30, .46, cl(e / .7))); z_ = U[1]
        k = eout((t - z_ + .1) / .6) if t > z_ - .1 else 0; k > 0 and (P.halo(300, 1120, 260, (255, 230, 170), .6 * k), maus(P, lerp(60, 300, k), 1222, .46, flip=True))
        P.word("UNTER DIE ERDE!", 540, 400, 128, tu - .04, U("Schon") - .1, "gruen", .02, "pop", maxw=900); P.tag("HIER OBEN: GLUTHEISS", 400, 205, 46, "rot", U("Schon") - .05); P.tag("hier unten: auszuhalten", 480, 690, 46, "blau", U("Boden") - .1); P.word("DAS WINZIGE TIER", 540, 480, 116, U("winzige") - .05, None, "gold", .02, "pop", maxw=900); herzen(P, 1) if False else None
    def ende(P, t, oxi):
        t1, t2 = E("Kleine") - .12, E[1] - .2; t3 = E("Und") - .1; Q = P.teil(E.a, t1, None, "links")
        if Q: land(Q, .25, .85, kahl=1.); DA.staub(Q, 1.); tp(Q, "trex_gross", 560, 1130, .84, (.10, .09, .12), fuss=True, frame=10); Q.word("T-REX", 540, 330, 170, E("T-Rex") - .05, None, "cream", .02, "pop"); Q.stempel("AUSGESTORBEN", 665, 985, E("stirbt") + .1, None, "rot", 84, -9)
        Q = P.teil(t1, t3, "rechts", "links")
        if Q: land(Q, .0, .25, baum=False, kahl=.6); Q.strahlen(540, 800, 560, (255, 236, 180), 14, .55); maus(Q, 540, 1130, .92); Q.word("DIE KLEINEN", 540, 330, 125, E("Kleine") - .02, None, "cream", .02, "pop", maxw=900); Q.word("ÜBERLEBEN", 540, 450, 155, E("überleben") - .05, None, "gruen", .02, "pop", maxw=900)
        Q = P.teil(t3, t2, "rechts", "links")
        if Q:
            himmel(Q, (40, 96, 176), (236, 206, 160), y0=0, y1=1400); tp(Q, "urwiese", 540, 1440, 1.10); maus(Q, 260, 1120, .46); k = ss(E("ihnen"), E("du") + .1, t); Q.pfeil(400, 850, lerp(410, 680, k), 850, 20, (255, 255, 255)); [Q.p(nm, 840, 1130, .95, E("stammst") - .15, None, anchor="foot", sh=.3) for nm in ("mann_idle",)]; Q.word("66 MILLIONEN JAHRE", 540, 330, 104, E("ihnen") - .05, None, "gold", .02, "pop", maxw=900); Q.tag("DU", 840, 560, 64, "blau", E("auch") - .05)
        if t > t2 - .3:
            Q = P.teil(t2, None, "rechts", None)
            if Q: bau(Q); Q.halo(540, 1000, 600, (255, 214, 150), .55); oxi_an(Q, 330, 1222, .60); maus(Q, 760, 1222, .74); Q.word("OMA?!", 540, 420, 260, E[1] - .03, None, "gold", .03, "pop"); brille(Q, 660, 992, .46)
        t < t2 - .42 and oxi()
    sc = dict(hook=hook, da=da, stern=stern_, baum=baum, fluss=fluss, glas=glas, glut=glut, bau=hoehle, ende=ende)
    return dict(three=[dict(clip="dino_anfang", t0=0., t1=round(V.S("da")["end"] * 30) / 30, worte={"spawn": ["DU SPAWNST", "cream"], "dinos": ["BEI DEN DINOS", "gold"], "zehn": ["10 MINUTEN", "rot"], "ein": ["BIS ZUM EINSCHLAG", "cream"], "trex": ["T-REX!", "gruen"], "nicht": ["NICHT DEIN", "cream"], "prob": ["PROBLEM", "gold"], "nur": ["NUR 1 VERSTECK", "cream"], "rett": ["RETTET DICH", "gold"], "baum": ["BAUM", "weiss", "gruen"], "fluss": ["FLUSS", "weiss", "blau"], "erde": ["ERDE", "weiss", "orange"], "zd": [":", "cream"], "z0": ["0", "cream"], "z1": ["1", "cream"], "z2": ["2", "cream"], "z3": ["3", "cream"], "z4": ["4", "cream"], "z5": ["5", "cream"], "z6": ["6", "cream"], "z7": ["7", "cream"], "z8": ["8", "cream"], "z9": ["9", "cream"]}, teile=["trex_gross", "trike", "baumfarn", "urmaus"]), dict(clip="dino_glasregen", t0=round(V.S("glas")["start"] * 30) / 30, t1=round(V.S("glas")["end"] * 30) / 30, worte={"glas": ["GLAS!", "gold"], "aua": ["AUA!", "rot"]}, teile=["trex_gross", "trike", "baumfarn"])], mood="suspense_2", counter=None, theme={k: "d_tag" if k in ("hook", "da", "baum", "ende") else "d_glut" for k in sc}, trans=dict(da="none", stern="none", baum="left", fluss="left", glas="none", glut="none", bau="up", ende="left"), scenes=sc,
        cam=[(0, (0, 0, 1.03)), (AUF, (0, 0, 1.0), .4), (K("Asteroid"), (0, 0, 1.04), .5), (D.a, (0, 0, 1.0), .01), (B.a, (0, 0, 1.0), .01), (G.a, (0, 0, 1.0), .01)],
        shake=[(AUF, 14), (B("Falsch"), 14), (F("Auch") + .2, 14), (E("stirbt") + .1, 10)], rumble=[(B("Beben") - .2, B("Falsch") + .5, 10), (F("schaukelt"), F("Auch"), 4)], blur=[], warp=[], flash=[],
        oxi=oxi_plan(V, [(0.0, (235, 1165, .56), "fly", "wow", dict(zu=(700, 700))), (AUF, None, "shock", "wow", dict(zu=(760, 800))), (K("In"), None, "up", "wow", dict(zu=(900, 560))), (K[1] - .05, None, "shock", "talk", dict(zu=(540, 800))),
                         (D.a, (150, 1175, .46), "shock", "wow", dict(zu=(500, 700))), (D("Problem"), None, "shrug", "think", dict(zu=(540, 800))), (D[1], (105, 1175, .38), "think", "think", dict(zu=(540, 750))), (D("winziges"), None, "point", "happy", dict(zu=(700, 1100))),
                         (N.a, (230, 1185, .50), "up", "wow", dict(zu=(620, 500))), (N("Noch") - .45, (900, 1185, .42), "point", "wow", dict(zu=(600, 700))), (N[1], (150, 1185, .40), "point", "think", dict(zu=(560, 850))), (N("Klingt"), None, "thumbs", "joy", dict(zu=(540, 800))),
                         (B.a, (540, 600, .44), "wave", "joy", dict(zu=(540, 900))), (B("Beben"), None, "shock", "wow", dict(zu=(300, 1000))), (F.a, (235, 1150, .50), "thumbs", "happy", dict(zu=(600, 900))), (F("schaukelt"), None, "shock", "wow", dict(zu=(900, 700))),
                         (G.a, (930, 1180, .42), "up", "wow", dict(zu=(700, 300))), (G("geschmolzenes"), None, "point", "think", dict(zu=(300, 760))), (G[1] - .1, (540, 1180, .84), "shock", "sad", dict(zu=(540, 300))), (L.a, (160, 1180, .44), "shock", "wow", dict(zu=(540, 300))), (L("heiss"), None, "sad", "sad", dict(zu=(640, 800))),
                         (U.a, (880, 268, .30), "think", "think", dict(zu=(700, 400))), (U("Unter"), None, "fly", "wow", dict(zu=(600, 1200))), (U("Schon"), None, "thumbs", "joy", dict(zu=(540, 700))), (U[1], None, "point", "wow", dict(zu=(250, 1150))),
                         (E.a, (150, 1180, .42), "sad", "sad", dict(zu=(560, 800))), (E("Kleine"), (930, 1180, .42), "up", "joy", dict(zu=(540, 900))), (E("Und"), (540, 1185, .36), "think", "think", dict(zu=(300, 1000))), (E[1] - .1, (330, 1200, .60), "point", "wow", dict(zu=(760, 1050)))], hops=[], spins=[], start="da"),
        sfx=[(.03, "sparkle", .30), (AUF, "impact", .36), (D("T-Rex") - .05, "impact", .46), (D[1] - .45, "whoosh", .32), (D("Und") - .02, "whoosh", .34), (G.a + .02, "whoosh", .30), (F_ := V.wt("glas", 1, 0)) and (F_ + .06, "impact", .36), (V.wt("glas", 1, 1) + .06, "hit", .36), (V.wt("glas", 1, 2) + .06, "hit", .36)])
