"""lichtreise-k1 «Einstieg» + «1 Sekunde»: Oxi startet nachts aus dem Dorf, Rennen gegen das Licht, Koffer im All, Voyager als Schattenriss,
Tor am Rand des Universums, 7,5-mal um die Erde, Flugzeug mit Abreisskalender, Mond zischt vorbei, Apollo im echten Massstab, Mond als Foto, Lichtringe als Zeitmaschine."""
import math, numpy as np, cv2, bausteine, ablaeufe as AB, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, blit
sn, cs, pi = math.sin, math.cos, math.pi

# ------------------------------------------------ kleine Werkzeuge
def leuchten(P, stuecke, col=(255, 214, 120), th=9, a=1.):
    """viele gleichmaessig helle Lichtlinien auf einmal (col RGB); stuecke = [[(x, y), ...], ...]"""
    Q = [np.array([P.xy(*p)[:2] for p in s]) for s in stuecke if len(s) > 1]
    if not Q or a < .02: return
    L = np.zeros((S3.H // 2, S3.W // 2, 3), np.uint8); [cv2.polylines(L, [np.int32(q / 2 * 16)], False, tuple(float(c * a) for c in col[::-1]), max(1, th // 2), cv2.LINE_AA, 4) for q in Q]
    G = cv2.GaussianBlur(L, (0, 0), 7); cv2.add(P.img, cv2.resize(cv2.add(G, L), (S3.W, S3.H), interpolation=cv2.INTER_LINEAR), P.img)
def schleier(P, col, a):
    if a > .01: ov = np.empty_like(P.img); ov[:] = col[::-1]; cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)
def photon(P, x, y, r, mood="happy", a=1.):      # das Licht als kleine Figur
    P.halo(x, y, r * 4.2, (255, 215, 110), .85 * a); P.halo(x, y, r * 2.2, (255, 250, 220), .7 * a); X, Y, z = P.xy(x, y); sp = prop("kugel")["spr"][0]; blit(P.img, sp, X, Y, r * z / (sp.w / 2.1), 0, a, tint=(92 / 255, 216 / 255, 1)); P.eyes(x, y, r * 1.18, mood, P.t, (0, 0), a)
def leere_kapsel(P, x, y, sc, a=1.): X, Y, z = P.xy(x, y); AB.kapsel_hinten(P.img, X, Y, sc * z, P.t, a); AB.kapsel_vorn(P.img, X, Y, sc * z, P.t, a)
def dorf(P, dy=0., sc=.86, hell=1.):      # Dorf bei Nacht, fuellt die ganze Breite
    X, Y, z = P.xy(540, 1368 + dy); sp = prop("startdorf")["spr"][0]; blit(P.img, sp, X, Y, sc * z, 0, 1., None, sp.h, tint=(hell,) * 3)
    for x, y, r in ((-187, 1004, 80), (345, 1004, 80)): P.halo(540 + (x - 79) * sc / .86 + 187, y + dy, r, (255, 205, 120), .0)
@bausteine.add
def lichtspur(P, pts, col=(255, 214, 120), th=10, a=1.): P.trail(pts, col[::-1], th, a)      # wie trail, aber Farbe in RGB
def zahl(v, n=1): return f"{v:.{n}f}".replace(".", ",")

# Flug ums Dorf herum: Bahn des Lichts um die Erde (echt raeumlich: hinten verdeckt der Globus)
GX, GY, GR = 480, 742, 212
def runde(q):
    w = 2 * pi * q - .6; r = GR * (1.16 + .074 * q); nk = .75 + .30 * q; i = .42; x, y, z = r * cs(w), 0, r * sn(w); y, z = z * sn(i), z * cs(i); return GX + x * cs(nk * .5) - y * sn(nk * .5), GY - (x * sn(nk * .5) + y * cs(nk * .5)), -z
def runden(k, n=46):
    V, H_ = [], []; N = max(2, int(7.5 * k * n)); alt = None; s = []
    for j in range(N + 1):
        x, y, z = runde(7.5 * k * j / N); v = z > 0
        if v != alt and s: s.append((x, y)); (V if alt else H_).append(s); s = []
        s.append((x, y)); alt = v
    (V if alt else H_).append(s); return V, H_

def direct(V):
    TS = 760 / prop('tacho')['spr'][0].w
    Z = worte(V); T = V.dur; H, TE, SE, M = Z["hook"], Z["teaser"], Z["sekunde"], Z["mond"]
    los, licht, wo, frueh = H("los"), H("Licht"), H("Wo"), H("früh"); nichts, schn, z300, km, ined, sek = H("Nichts"), H("schneller"), H("300"), H("Kilometer"), H("In", 1), H("Sekunde")
    ech, rs, nie, aber, ged, jetzt, ein_ = H("echtes"), H("Raumschiff"), H("nie"), H("Aber"), H("Gedanken"), H("jetzt"), H("ein", 4) if False else H.ende(2) - .55; wart = H[3]; H2 = H[1] - .12; H3 = H[2] - .12; H3b = aber - .12; H4 = ein_ + .34

    # ================================================= Einstieg
    def hook(P, t, oxi):
        # 1: Start aus dem Dorf, die Erde faellt weg
        if t < wo + .2:
            f = max(0, t - los); fall = 1500 * ein(f / .62, 2.2)
            if t < los + .1: P.halo(540, 1060, 420, (90, 190, 255), .25 + .1 * sn(t * 9))
            if f > .28:
                k = eout((f - .28) / (wo - los - .28), 1.6); R = lerp(1250, 190, k); oben = lerp(1390, 800, min(1, k * 1.25)); P.planet("earth", 540, oben + R, R, lon=8 + 9 * k, lat=38, sun=(-46, 20), glow=(90, 160, 255))
            if fall < 1350: P.planet("moon", 1230, 420 + fall * .1, 62, lon=8, lat=4, sun=(-60, 10), glow=(200, 210, 255)); dorf(P, fall)
            r = np.random.default_rng(5); sp = prop("wolke")["spr"][0]
            for i in range(9):      # Wolken sausen vorbei
                u = (f - .10 - i * .045) / .42
                if 0 < u < 1: X, Y, z = P.xy(r.uniform(-300, 1380), 150 + 1350 * u); blit(P.img, sp, X, Y, r.uniform(.8, 1.5), 0, .55 * sn(u * pi))
                else: r.uniform(), r.uniform()
            if f > 0:
                L = 620 * ss(0, .35, f); OY_ = lerp(1060, 925, ss(licht, licht + .5, t)); P.lichtspur([(540 + 3 * sn(t * 60), OY_ + L * (1 - i / 9)) for i in range(10)], (255, 214, 120), 54, .9); P.lichtspur([(540, OY_ - 10 + L * .8 * (1 - i / 9)) for i in range(10)], (255, 250, 235), 24, 1); P.burst(540, 1090, los, 46, "spark", 700, .8, 3)
            for i in range(3):      # Startringe am Boden
                u = f * 1.7 - i * .18
                if 0 < u < 1 and fall < 900: X, Y, z = P.xy(540, 1120 + fall); q = P.img.copy(); cv2.ellipse(q, (int(X), int(Y)), (int(120 + 760 * u), int(26 + 150 * u)), 0, 0, 360, (255, 220, 150), 10, cv2.LINE_AA); cv2.addWeighted(q, (1 - u) * .8, P.img, 1 - (1 - u) * .8, 0, P.img)
            P.word("LICHTGESCHWINDIGKEIT", 540, 410, 170, licht - .08, wo - .22, "gold", .022, "pop", maxw=1500)
        # 2: Wo bist du morgen frueh? Wegweiser und Wecker
        Q = P.teil(wo - .05, H2, "rechts", "links")
        if Q:
            P.halo(1010, 720, 620, (150, 90, 255), .30); Q.p("wegweiser", 1080, 745, .98, wo + .02, None, inn="drop", sh=.3)
            for i, (x, y) in enumerate(((1330, 420), (800, 545), (1395, 690), (735, 850))): q = H("bist") + i * .27; Q.p("fragezeichen", x, y, .34 * (1 + .10 * sn(t * 7 + i)), q, None, rot=10 * sn(t * 4 + i * 2), sh=.3)
            kl = ss(frueh - .05, frueh + .05, t) * (1 - ss(frueh + .95, frueh + 1.15, t)); Q.halo(330, 690, 380, (255, 190, 90), .30 + .4 * kl); Q.p("wecker_sieben", 330 + 9 * kl * sn(t * 75), 690, .95, H("morgen") - .12, None, rot=7 * kl * sn(t * 58), sh=.3)
            for s in (-1, 1): kl > .3 and leuchten(Q, [[(330 + s * (215 + 26 * j) - s * 8, 470 - 14 * j), (330 + s * (246 + 26 * j), 434 - 20 * j)] for j in range(3)], (255, 200, 90), 12, kl)
        # 3: Rennen: nichts ist schneller
        Q = P.teil(H2, z300 - .22, "rechts", "oben")
        if Q:
            e = t - H2
            for i, y in enumerate((460, 680, 900)): leuchten(Q, [[(x, y + 92), (x + 74, y + 92)] for x in [(j * 170 - e * 420) % 2210 - 500 for j in range(13)]], (110, 120, 190), 6, .55)
            for nm, tx, y, v, sc, rot, fb, ab in (("flugzeug", "900 km/h", 460, 150, .62, 0, "blau", 340), ("rakete_flug", "28'000 km/h", 680, 250, .62, 90, "lila", 370), ("parker", "692'000 km/h", 900, 350, .42, 90, "orange", 350)): x = 330 + v * e; Q.p(nm, x, y, sc, None, rot=rot + 2 * sn(t * 9 + y)); Q.tag(tx, x + ab, y - 4, 40, fb, H2 + .22)
            k = (t - schn + .06) / .34
            if k > 0: x1 = lerp(-500, 1700, eout(k, 1.5)); a = 1 - ss(.9, 2.1, k); [Q.lichtspur([(lerp(-500, x1, i / 9), 800 + q) for i in range(10)], c, th, a) for q, c, th in ((0, (255, 214, 120), 60), (0, (255, 250, 236), 26), (-54, (120, 200, 255), 10), (58, (120, 200, 255), 10))]
        # 4: Tacho schlaegt an
        Q = P.teil(z300 - .22, H3, "unten", "links")
        if Q:
            k = ss(z300 - .15, km - .12, t); zit = (2.2 * sn(t * 47) + 1.4 * sn(t * 71)) * ss(km - .2, km, t); an = math.exp(-max(0, t - km + .1) * 5) if t > km - .1 else 0; dx = 10 * an * sn(t * 80)
            Q.halo(330 + dx, 745, 560, (255, 120, 60), .25 + .35 * ss(.6, 1, k)); Q.p("tacho", 330 + dx, 735, TS, None, sh=.4, frame=0); w = -135 + 270 * k + zit; Q.p("tacho_nadel", 330 + dx, 735, TS, None, rot=w, sh=.3, frame=0); Q.burst(330 + 250 * cs(math.radians(45)), 745 + 250 * sn(math.radians(45)), km - .1, 44, "spark", 520, .9, 4)
            n = int(round(300000 * k ** 1.6 / 100) * 100); Q.count(f"{n // 1000}'{n % 1000:03d}" if n >= 1000 else str(n), 1050, 480, 195, z300 - .1, None, "gold", maxw=800); Q.tag("Kilometer pro Sekunde", 1050, 660, 54, "orange", km - .1)
            for j, q in enumerate((ined, sek, sek + .5)):      # jede Sekunde ein Lichtstrich
                u = (t - q) / .5
                if 0 < u < 1: x = lerp(560, 1700, eout(u, 2)); Q.lichtspur([(x - 520 + 52 * i, 800 + 62 * j) for i in range(11)], (255, 226, 150), 20, 1 - u * .6)
        # 5: ein echtes Raumschiff schafft das nie
        Q = P.teil(H3, H3b, "rechts", "oben")
        if Q:
            x0, x1, y = -250, 1330, 800; Q.lichtspur([(x0, y), (x0 + 1, y)], (0, 0, 0), 4); X, Y, z = Q.xy(x0, y); X1 = Q.xy(x1, y)[0]
            for c, b in (((26, 16, 44), 46), ((96, 74, 120), 34)): cv2.line(P.img, (int(X), int(Y)), (int(X1), int(Y)), c, int(b * z), cv2.LINE_AA)
            g = eout((t - H3 - .1) / .7); cv2.line(P.img, (int(X), int(Y)), (int(X + 5 * g + 1), int(Y)), (40, 140, 255), int(34 * z), cv2.LINE_AA)
            for i in range(1, 10): xx = lerp(X, X1, i / 10); cv2.line(P.img, (int(xx), int(Y - 14)), (int(xx), int(Y + 14)), (160, 140, 190), 3, cv2.LINE_AA)
            photon(Q, x1, y - 120 - 10 * abs(sn(t * 6)), 62); Q.tag("Licht: 300'000 km/s", x1 - 190, y + 96, 46, "gold", H3 + .15); ru = 5 * sn(t * 53) * ss(rs, rs + .3, t); Q.halo(x0 + 40, 640, 260, (255, 130, 60), .5); Q.p("parker", x0 + 30 + ru, 645, .52, None, rot=90 + 1.5 * sn(t * 41)); Q.tag("Schnellste Sonde: 192 km/s", x0 + 300, y + 96, 46, "blau", rs - .05)
            for i in range(5): u = (t * 2.2 + i / 5) % 1; Q.lichtspur([(x0 - 150 - 150 * u + 12 * j, 595 + 22 * i) for j in range(6)], (150, 200, 255), 7, (1 - u) * .7)
            Q.count("0,06 %", 370, 560, 205, H("schafft") - .1, None, "cream"); Q.stempel("NIE!", 990, 600, nie, None, "rot", 130, -10)
        # 6: in Gedanken steigst du ein
        if H3b - .4 < t < ein_ + .5:
            k = back((t - H3b - .05) / .5, 1.4); u = ss(ein_ - .02, ein_ + .42, t); sc = (.02 + .86 * max(0, k)) * (1 + 2.2 * u * u); P.halo(760, 690, 760, (170, 150, 255), .35 * max(0, k) * (1 - u)); X, Y, z = P.xy(770, 690); blit(P.img, prop("gedankenwolke")["spr"][0], X, Y, sc * z, 1.2 * sn(t * 1.7), 1 - u)
            for i, (x, y, r) in enumerate(((60, 905, 26), (130, 850, 40), (212, 790, 56))):      # Gedankenblasen von Oxi zur Wolke
                q = back((t - H3b + .12 - i * .09) / .3, 2) * (1 - u)
                if q > .02: sp = prop("kugel")["spr"][0]; X, Y, z = P.xy(x, y + 5 * sn(t * 3 + i)); blit(P.img, sp, X, Y, r * q / (sp.w / 2.1), 0, .98)
            if k > .5 and u < .6:
                r = np.random.default_rng(9)
                for i in range(34): a, q = r.uniform(0, 6.28), r.uniform(.25, .92); P.halo(770 + 395 * q * cs(a), 690 + 235 * q * sn(a), r.uniform(6, 17), (235, 230, 255), (.5 + .5 * sn(t * 4 + i)) * (1 - u) * .9)
                if t < ein_ + .02: P.halo(770, 660, 330, (90, 180, 255), .5); leere_kapsel(P, 770, 975, .56 * min(1, k), min(1, k * 1.2 - .2))
                P.burst(770, 660, ged, 20, "star", 460, .9, 6, g=60, size=.7)
        # 7: Oxi hat noch nicht gepackt
        if t > H4 - .1:
            e = t - H4; K = back(e / .45, 1.7); P.halo(960, 800, 620, (255, 150, 80), .32 * min(1, max(0, K)))
            D = [("socke", 610, 530, .56, -30), ("teddy", 880, 530, .66, 14), ("zahnbuerste", 1150, 600, .80, 24), ("badeente", 1325, 790, .48, -12), ("tasse", 600, 840, .42, 26), ("uhr", 1330, 1040, .40, 12), ("handbuch", 1335, 495, .44, -18), ("socke", 425, 470, .44, 60)]
            hinten = [q for i, q in enumerate(D) if i % 2]; vorn = [q for i, q in enumerate(D) if not i % 2]
            def ding(q, i):
                nm, x, y, s, r = q; a0 = wart + .02 + i * .10; u = eout((t - a0) / .7, 3)
                if t > a0: w_ = (t - a0); P.p(nm, lerp(960, x, u) + 14 * sn(w_ * 1.5 + i), lerp(860, y, u) + 16 * cs(w_ * 1.3 + i) - 8 * w_, s * min(1, .3 + u), None, rot=r + (1 - u) * 220 + 17 * w_ * (-1) ** i, sh=.3, phase=i * .4)
            [ding(q, i * 2 + 1) for i, q in enumerate(hinten)]; ru = 4 * sn(t * 40) * math.exp(-max(0, t - wart) * 1.5) if t > wart else 0; P.p("koffer_offen", 960 + ru, 900 + 9 * sn(t * 1.8), 1.0 * max(0, K), None, rot=-4 + 2 * sn(t * 1.4)); [ding(q, i * 2) for i, q in enumerate(vorn)]; P.burst(960, 800, wart, 40, "confetti", 700, 1.4, 8, g=260)
        oxi()

    # ================================================= Vorschau: Voyager, 49 Jahre gegen 1 Tag, Tor am Rand
    ueb, sonde, mhei, si, j49, jah, du2, einT, tag_ = TE("überholst"), TE("Raumsonde"), TE("Menschheit"), TE("Sie"), TE("49"), TE("Jahren"), TE("Du", 2), TE("einen"), TE("Tag"); T1 = si - .14; T2 = TE[1] - .1; frage, jem, rand, ant, selt, denk, uhr_, null, losT = TE("Frage"), TE("jemals"), TE("Rand"), TE("Antwort"), TE("seltsamer"), TE("denkst"), TE("Uhr"), TE("null"), TE("Los"); T3 = uhr_ - .35
    def teaser(P, t, oxi):
        oxi_da = False
        Q = P.teil(TE.a, T1, None, "links")
        if Q:      # Schattenriss, die Kapsel zieht vorbei
            k = t - TE.a; x = 860 - 46 * k - 620 * ein((t - ueb) / 2.9, 1.7) if t > ueb else 860 - 46 * k; Q.silhouette("voyager", x, 640 + 10 * sn(t), 1.75 - .05 * k, -8 + 3 * k, (235, 120, 80), 1.); Q.tag("26 Milliarden Kilometer weit weg", 540, 1080, 50, "dunkel", sonde - .1); bl = max(0, sn(t * 5.2)) ** 8; Q.halo(x + 22, 480, 90, (255, 70, 60), bl)
            u = (t - ueb) / 1.0
            if 0 < u < 2.2: xx = lerp(-420, 1250, eout(u, 2.2)); Q.lichtspur([(lerp(-460, xx - 60, i / 9), 905 - 150 * ss(0, 1, eout(u, 2.2) * i / 9)) for i in range(10)], (255, 214, 120), 34, 1 - ss(1.1, 2.2, u))
        Q = P.teil(T1, T2, "rechts", "oben")
        if Q:      # gleiche Strecke: 49 Jahre gegen 1 Tag
            q = ss(si, jah + .35, t); xv = lerp(-110, 1130, q); ya, yb = 545, 880; Q.planet("earth", -290, 712, 118, lon=10 + t * 12, lat=18, sun=(-38, 22), glow=(90, 160, 255)); leuchten(Q, [[(-150, ya + 92), (1420, ya + 92)], [(-150, yb + 78), (1420, yb + 78)]], (120, 110, 190), 6, .8); leuchten(Q, [[(-150, ya + 92), (xv, ya + 92)]], (120, 180, 255), 10, .9)
            for i in range(14):      # Kalenderblaetter fallen hinter der Sonde herab
                a0 = si + .15 + i * .15; e = t - a0; x_ = lerp(-110, 1130, ss(si, jah + .35, a0))
                if 0 < e < 1.1: Q.p("kalenderblatt_leer", x_ - 40 - 60 * e, ya - 20 - 70 * e + 330 * e * e, .27, None, rot=70 * e * (-1) ** i, a=1 - ss(.75, 1.1, e), phase=i * .3, sh=.2)
            sp = prop("voyager")["spr"]; X, Y, z = Q.xy(xv, ya + 6 * sn(t * 2)); Q.halo(xv, ya, 170, (255, 160, 100), .75); blit(P.img, sp[int(t * 30) % len(sp)], X, Y, .62 * z, 0, 1., tint=(.12, .06, .08)); Q.tag(str(int(1977 + 49 * q)), xv + 6, ya - 128, 46, "blau", si - .05); Q.tag("Raumsonde", 60, 695, 38, "dunkel", T1 + .15); Q.tag("Du", 120, 1012, 38, "dunkel", T1 + .3); Q.word("49 JAHRE", 560, 740, 150, jah - .32, None, "weiss", .02, "pop"); 
            u = (t - einT + .05) / .30
            if u > 0: xx = lerp(-140, 1260, eout(u, 1.6)); Q.lichtspur([(lerp(-150, xx, i / 9), yb) for i in range(10)], (255, 226, 150), 44, 1 - .55 * ss(1, 4, u)); Q.word("1 TAG", 560, 1040, 190, einT + .18, None, "gold", .03, "pop"); Q.burst(1290, yb, einT + .22, 40, "spark", 480, .9, 5)
        # Tor am Rand des Universums
        if T2 - .3 < t < T3 + .2:
            Q = P.teil(T2, T3, "zoom", "links")
            if Q:
                gz = float(track([(0, .10), (T2 - .1, .30, 1.5, "io"), (frage - .35, .80, 1.1, "io"), (rand - .2, .88, 1.6)], t)); auf = float(track([(0, 0.), (ant + .02, 17., .9, "io"), (denk - .1, 23., .5), (denk + .42, 0., .16, "in")], t)); of = auf / 23; ry = 14 * math.exp(-max(0, t - denk - .56) * 7) * sn(t * 70) if t > denk + .56 else 0
                Q.nebel("nebel_rosa", 540, 700, 760, .30); Q.galaxie("galaxie_blau", -180, 560, 210, 60, -25, 9, .95); Q.galaxie("galaxie_gold", 1290, 500, 230, 66, 24, -8, .95); Q.galaxie("galaxie", 1180, 1000, 150, 58, 60, 12, .8); Q.galaxie("galaxie_andromeda", 180, 400, 90, 60, 10, 10, .7)
                for i in range(22):      # Sternenlicht stroemt spiralfoermig zum Tor
                    ph = (t * .42 + i * .381) % 1; b = i * 2.399 + 1.5 * ph; rr = lambda q: 1180 * (1 - q) ** 1.25 + 120; Q.lichtspur([(540 + 1.15 * rr(min(1, ph + .012 * j)) * cs(b + .02 * j), 730 + .72 * rr(min(1, ph + .012 * j)) * sn(b + .02 * j)) for j in range(9)], (255, 226, 190) if i % 3 else (190, 210, 255), 9, .85 * sn(pi * ph) * min(1, gz * 1.6))
                Q.halo(540, 730, 900 * gz, (190, 130, 255), .5 + .4 * of); of > .02 and Q.strahlen(540, 720, 1050 * of + 260, (225, 200, 255), 16, .75 * of, 22); Q.p("weltraumtor", 540 + ry, 742, gz * 1.0, None, sh=.4, frame=int(round(auf)))
                if gz > .5:
                    fr = eout((t - frage + .02) / .3); weg = 1 - ss(selt - .1, selt + .15, t); pu = 1 + .07 * sn(t * 5.5)
                    if fr > 0 and weg > .02: Q.halo(540, 760, 300 * pu, (255, 190, 80), .6 * weg); Q.p("fragezeichen", 540, 770, 1.12 * gz * pu * weg, frage - .02, None, rot=5 * sn(t * 2.2), sh=.5)
                    if t < ant + 2: Q.tag("RAND DES UNIVERSUMS", 540, 990, 50, "gold", rand - .12, selt + .1)
                if of > .05 or t > selt:      # Seltsames quillt heraus und wird wieder eingesogen
                    for i, (nm, dx, dy, s) in enumerate((("fragezeichen", -400, -270, .42), ("clock", 500, -120, .46), ("badeente", -420, -90, .40), ("fragezeichen", 640, 170, .40), ("wurmloch", 330, -290, .34), ("fragezeichen", -230, -330, .36), ("sanduhr", -640, -300, .42), ("fragezeichen", 180, 330, .30))):
                        a0 = selt + i * .10; g = eout((t - a0) / .8, 2.4) * (1 - ein((t - denk - .10) / .42, 2)); 
                        if t > a0 and g > .02: b = t * .9 + i; Q.p(nm, 540 + dx * g + 24 * sn(b), 720 + dy * g + 20 * cs(b), s * min(1, .2 + g), None, rot=(1 - g) * 300 + 22 * sn(b), sh=.25, frame=int(47 - t * 40) % 48 if nm == "clock" else None, phase=i * .3)
                Q.burst(540, 760, denk + .56, 46, "spark", 760, .8, 7)
        Q = P.teil(T3, None, "rechts", None)
        if Q:      # Uhr auf null, Startampel, los
            st = 3 if t > losT - .04 else 2 if t > null - .06 else 1 if t > uhr_ - .05 else 0; c = ((90, 80, 140), (255, 60, 40), (255, 180, 50), (70, 255, 130))[st]; Q.halo(540, 480, 620, c, .55 if st else .2); Q.p("startampel", 540, 470, .95, None, frame=st, sh=.4, rot=.8 * sn(t * 3))
            if t < losT - .02:
                k = ss(T3, null - .05, t); v = 86399 * (1 - k) ** 3 if t < null - .04 else 0; tx = f"{int(v // 3600):02d}:{int(v % 3600 // 60):02d}:{int(v % 60):02d}"; Q.count(tx, 690, 850, 230, T3 - .1, None, "cream", maxw=900); t > null - .04 and Q.halo(690, 850, 640, (255, 200, 120), .7 * math.exp(-(t - null + .04) * 5))
            else: Q.word("LOS!", 540, 850, 400, losT - .02, None, "gruen", .03, "pop"); Q.burst(540, 850, losT, 70, "confetti", 1000, 1.4, 9, g=300)
            u = (t - losT - .10) / .40
            if u > 0: xx = lerp(-120, 1900, ein(u, 1.6)); Q.lichtspur([(lerp(-420, xx, i / 9), 905) for i in range(10)], (255, 226, 150), 60, 1 - ss(1.6, 3, u)); Q.lichtspur([(lerp(-420, xx, i / 9), 905) for i in range(10)], (255, 252, 240), 24, 1 - ss(1.4, 2.6, u))
        oxi()

    # ================================================= 1 Sekunde
    eins, gesch, um, erde, reicht = SE("1"), SE("geschafft"), SE("um"), SE("Erde"), SE("reicht"); S1 = SE("hast") - .1; S2 = SE[1] - .1; linie_, zwei, woch, ohne, einz, zwi = SE("Linien"), SE("2"), SE("Wochen"), SE("Ohne"), SE("einzige"), SE("Zwischen"); S2b = ohne - .06; S3_ = SE[2] - .22; sieb = SE("7,5")
    fl0, fl1 = S1 + .30, sieb + .85      # 7,5 Runden
    def sekunde(P, t, oxi):
        Q = P.teil(S1, S2, "zoom", "links")
        if Q:
            k = eout((t - fl0) / (fl1 - fl0), 1.25); vo, hi = runden(max(.004, k)); Q.halo(GX, GY, 520, (80, 150, 255), .35); leuchten(Q, hi, (235, 130, 40), 7, .50); Q.planet("earth", GX, GY, GR, lon=-20 + 26 * (t - S1), lat=16, sun=(-40, 22), glow=(110, 170, 255)); leuchten(Q, vo, (255, 176, 60), 8, .75)
            x, y, z = runde(7.5 * k)
            if t > fl0 - .1 and (z > 0 or math.hypot(x - GX, y - GY) > GR): Q.halo(x, y, 150, (255, 240, 190), 1.); Q.halo(x, y, 60, (255, 255, 250), 1.)
            for j in range(5 if t > fl1 else 0):      # danach jagen Lichtpunkte weiter ueber die Spule
                x, y, z = runde(7.5 * ((t * .34 + j / 5) % 1)); (z > 0 or math.hypot(x - GX, y - GY) > GR) and (Q.halo(x, y, 95, (255, 236, 180), .9), Q.halo(x, y, 34, (255, 255, 250), 1.))
            Q.count(zahl(7.5 * k), 1095, 480, 330, fl0 - .1, None, "gold", maxw=620); Q.word("MAL UM DIE ERDE", 1100, 690, 110, um - .12, None, "cream", .015, "pop", maxw=620); Q.tag("7,5 x 40'000 km = 300'000 km", 1095, 850, 40, "orange", erde + .1); Q.label("So lang ist deine Strecke, aufgewickelt", 1085, 940, 33, (214, 226, 255), reicht); Q.burst(1095, 480, fl1, 34, "spark", 520, .9, 6)
        P.kapitel(SE.a + .30, "1 SEKUNDE", S1 - SE.a - .70)      # Schrift vor der Erde
        Q = P.teil(S2, S3_, "rechts", "oben")
        if Q:      # Linienflugzeug, Tage vergehen, keine Zwischenlandung
            k = ss(linie_, woch - .05, t); tg = 1 + 13 * k; ph = 2 * pi * 4 * k + 1.2 + .5 * (t - S2); hell = .5 + .5 * sn(ph); schleier(P, (96, 170, 240), .42 * hell * min(1, max(0, (t - S2 + .1) * 3)) * (1 - ss(S3_ - .3, S3_, t)))
            for b, nm in ((0, "sun"), (pi, "moon")):      # Sonne und Mond kreisen vorbei
                x, y = 480 - 640 * cs(ph + b), 960 - 590 * sn(ph + b)
                if y < 1330: (Q.halo(x, y, 260, (255, 200, 90), .8), Q.planet("sun", x, y, 78, lon=t * 8)) if nm == "sun" else Q.planet("moon", x, y, 62, lon=10, sun=(-60, 8), glow=(190, 200, 240))
            Q.wolken(-520, 420, 1120, 8, .62, 1.1, 2); R = P.teil(S2, S2b, None, "oben"); u = ss(ohne - .1, S3_, t); fx, fy = lerp(400, 560, ss(ohne - .2, ohne + .5, t)), lerp(690, 560, ss(ohne - .2, ohne + .5, t)) + 12 * sn(t * 2.3)
            if t > S2b - .1: Q.p("flughafen", lerp(1900, -760, (t - S2b) / (S3_ - S2b + .25)), 975, .66, None, sh=.3)
            Q.wind(480, 900, 8, 2300, .5, (255, 245, 225), -1); Q.p("flugzeug", fx, fy, 1.36, None, rot=3 * sn(t * 1.7) - 2, sh=.3)
            if R:
                for i in range(1, 14):      # abgerissene Blaetter
                    a0 = linie_ + (woch - .05 - linie_) * (.5 - math.sin(math.asin(1 - 2 * i / 13) / 3)); e = t - a0      # Umkehrung von ss()
                    if 0 < e < .8: R.p("kalenderblatt_leer", 1130 - 760 * e, 690 - 420 * e + 700 * e * e, .62, None, rot=-150 * e, a=1 - ss(.5, .8, e), phase=i * .21, sh=.2)
                R.p("abreisskalender_tag", 1130, 650, .86, S2 + .02, None, inn="drop"); R.count(str(int(tg + .02)), 1130, 700, 260, S2 + .2, None, "rot", maxw=380); R.tag("fast 2 Wochen", 1130, 1010, 62, "gold", zwei - .1)
            t > zwi - .35 and Q.blase("Keine Zeit!", fx + 420, fy - 190, 60, zwi - .3, None, -1)
        if t > S3_ - .1:      # Bus auf der Strasse durchs All: wird ueberholt
            e = t - S3_; Q = P.teil(S3_, None, "rechts", None)
            if Q:
                pt = np.array([Q.xy(x, y)[:2] for x, y in ((-900, 1040), (1900, 1040), (1900, 1180), (-900, 1180))]); cv2.fillPoly(P.img, [np.int32(pt * 16)], (74, 50, 44), cv2.LINE_AA, 4); leuchten(Q, [[(-900, 1040), (1900, 1040)]], (255, 160, 90), 9, .9)
                for i in range(12): x = (i * 230 - e * 2600) % 2760 - 700; a, b = Q.xy(x, 1112), Q.xy(x + 130, 1112); cv2.line(P.img, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), (226, 236, 250), 11, cv2.LINE_AA)
                Q.wind(330, 980, 14, 3600, .6, (255, 226, 170), -1); x = float(track([(0, 1950.), (S3_ + .1, 960., .9, "out"), (SE("Bus") + .25, -900., .9, "in")], t)); Q.halo(x + 380, 1000, 230, (255, 240, 180), .5); Q.p("reisebus", x, 885 - 7 * abs(sn(t * 15)), 1.12, None, rot=1.3 * sn(t * 17)); Q.blase("He!", x + 60, 540, 64, SE("jeder") - .1, None, -1)
        oxi()

    # ================================================= Mond
    z13, zis, mo, vorb = M("1,3"), M("zischt"), M("Mond"), M("vorbei"); M1 = M[1] - .12; M2 = M("jedes") + .12; M3 = M[3] - .08; M4 = M[4] - .3; tp = mo + .32; ap0, tage, drei = M("Astronauten"), M("Tage"), M("3"); mal, ansch, siehst, eine_, dS = M("Mal"), M("anschaust"), M("siehst"), M("einer"), M("Denn"); weit, desto, zm = M("weiter"), M("desto"), M("Zeitmaschine")
    def mond(P, t, oxi):
        Q = P.teil(M.a, M1, None, "links")
        if Q:      # der Mond waechst und zischt haarscharf vorbei
            if t < tp + .32:
                d = max(0, tp - t) * .95; R = 330 / (d + .27); f = max(0, t - tp); x = 560 + R * .82 + 7200 * f; y = 690 - R * .10; Q.planet("moon", x, y, R, lon=-30 + 9 * (t - M.a) + 46 * math.exp(-d * 2.2), lat=4, sun=(-50, 18), glow=(170, 180, 230) if R < 500 else None)
                for i in range(10):      # Fahrtwind aus Licht
                    b = i * .628 + .3; r0 = 260 + 700 * ((t * 1.9 + i * .37) % 1); Q.lichtspur([(540 + (r0 + 22 * j) * cs(b) * 1.5, 720 + (r0 + 22 * j) * sn(b)) for j in range(6)], (255, 220, 170), 8, .55 * ss(zis - .6, zis, t))
            Q.word("1,3 SEKUNDEN", 560, 425, 180, z13 - .1, zis + .02, "gold", .02, "pop", maxw=1100)
            if t > tp + .28: k = eout((t - tp - .28) / 1.0, 2); Q.planet("moon", lerp(1700, 1080, k), lerp(560, 600, k), lerp(420, 118, k), lon=160, lat=4, sun=(-40, 14), glow=(170, 180, 230)); Q.planet("earth", 660, 520, 20 * k + 2, lon=20, sun=(-40, 14)); Q.halo(660, 520, 70, (110, 170, 255), .7 * k)
        Q = P.teil(M1, M2, "rechts", "oben")
        if Q:      # Erde und Mond im echten Massstab (Abstand = 30 Erddurchmesser)
            xe, xm, y = -290, 1360, 820; D_ = xm - xe; re = D_ / 384400 * 6371; rm = D_ / 384400 * 1737; q = ss(ap0 - .1, tage + .1, t); b = lambda u: (lerp(xe + re, xm - rm - 6, u), y - 210 * 4 * u * (1 - u) * .8); leuchten(Q, [[b(i / 60) for i in range(61)]], (120, 110, 190), 5, .8); leuchten(Q, [[b(q * i / 40) for i in range(41)]], (255, 190, 100), 9, .9) if q > .02 else None
            Q.halo(xe, y, 110, (90, 160, 255), .9); Q.planet("earth", xe, y, re, lon=10, lat=20, sun=(-40, 20)); Q.halo(xm, y, 70, (220, 220, 255), .9); Q.planet("moon", xm, y, rm, lon=0, sun=(-40, 20)); Q.label("Erde", xe, y + 92, 42, (220, 232, 255), M1 + .1); Q.label("Mond", xm, y + 92, 42, (230, 230, 245), M1 + .2); Q.tag("Erde, Mond und Abstand im echten Massstab", 540, y + 78, 38, "dunkel", M1 + .25, drei - .15)
            x_, y_ = b(q); x2, y2 = b(min(1, q + .02)); wi = math.degrees(math.atan2(y2 - y_, x2 - x_)) if q < .97 else 40
            for i, u in enumerate((1 / 3, 2 / 3, 1.)):
                bx, by = b(u); a0 = ap0 - .1 + (tage + .2 - ap0) * (.5 - math.sin(math.asin(max(-1, min(1, 1 - 2 * u))) / 3)); Q.tag(f"Tag {i + 1}", bx + (20 if i == 2 else 0), by - (225 if i == 2 else 74), 42, "blau", a0 - (.12 if i == 2 else 0))
            s = .62 - .34 * ss(.80, 1, q); Q.halo(x_ - 60, y_ - 60, 210, (255, 180, 110), .5); Q.p("csm", lerp(x_, xm - 70, ss(.9, 1, q) * .3), y_ - 96 * s / .62 - 60 * ss(.8, 1, q), s, None, rot=wi, flip=True)
            Q.word("3 TAGE", 540, 440, 230, drei - .12, None, "blau", .03, "pop"); Q.tag("Du: 1,3 Sekunden!", 540, 1040, 66, "gold", tage + .50)
            u = (t - tage - .16) / .28
            if u > 0: Q.lichtspur([(lerp(xe, lerp(xe, xm, eout(u, 1.5)), i / 9), y) for i in range(10)], (255, 236, 170), 34, 1 - ss(1, 2.6, u)); Q.burst(xm, y, tage + .38, 18, "spark", 300, .7, 3)
        Q = P.teil(M2, M3, "unten", "links")
        if Q:      # der Mond am Nachthimmel ist ein Bild von vor 1,3 Sekunden
            mx, my, mr = 1090, 560, 132; Q.halo(mx, my, 430, (170, 185, 255), .55); dorf(Q, 150, .90); ax, ay = 540, 912; u = (t - mal) / 1.3      # echte 1,3 Sekunden
            k = eout((t - siehst + .04) / .24); s = .485 * (1 + .9 * (1 - k)); Q.planet("moon", mx, my, mr, lon=0, lat=4, sun=(-24, 10))
            Q.p("junge_point" if t < siehst else "junge_cheer", 507, 1194, .86, None, anchor="foot", sh=.35)
            if -.05 < u: q = cl(u); p0, p1 = (mx - 120, my + 60), (ax, ay); pt = lambda w: (lerp(p0[0], p1[0], w), lerp(p0[1], p1[1], w)); q > .01 and leuchten(Q, [[pt(q * i / 20) for i in range(21)]], (255, 222, 130), 8, .75 * (1 - ss(1.25, 1.7, u)))
            if -.05 < u < 1.08: x, y = pt(q); photon(Q, x, y, 40, "happy"); Q.tag(zahl(1.3 * q) + " s", x + 20, y + 92, 46, "gold", mal - .05)
            if u >= 1: Q.halo(ax, ay - 10, 230, (255, 226, 150), .9 * math.exp(-(u - 1) * 3)); Q.burst(ax, ay, mal + 1.3, 26, "star", 330, .8, 4, size=.6)
            if k > 0:      # Fotorahmen schnappt um den echten Mond
                c = math.radians(-5); dy = 79 * s; Q.p("sofortbild", mx + dy * -sn(c) * -1, my + dy * cs(c), s, None, rot=-5, a=min(1, k * 1.6), sh=.45); Q.planet("moon", mx, my, mr, lon=0, lat=4, sun=(-24, 10)); Q.halo(mx, my, 800, (255, 255, 255), .5 * math.exp(-max(0, t - siehst - .10) * 9) if t > siehst + .08 else 0); Q.tag("vor 1,3 Sekunden", mx, my + 262, 46, "rot", M("vor", 2) - .1, None, -5)
        Q = P.teil(M3, M4, "rechts", "links")
        if Q:      # Lichtringe: je weiter draussen, desto aelter das Bild der Erde
            ex, ey = -230, 760; g = t - M3; ST_ = [(330, "handy", .44, "heute", "", weit - .55), (680, "saturn5_start", .37, "1969", "57 Lichtjahre", weit + .35), (1005, "karavelle", .50, "1492", "534 Lichtjahre", desto + .05), (1300, "dino", .50, "Dinozeit", "66 Mio. Lichtjahre", M("diese", 2) - .15)]
            r = lambda q, n=40: [(ex + q * cs(b), ey + q * sn(b)) for b in np.linspace(-1.05, 1.05, n)]; leuchten(Q, [r(((g * 210 + i * 170) % 2040) + 130) for i in range(12)], (110, 130, 255), 5, .42); leuchten(Q, [r(x - ex) for x, *_, a0 in ST_ if t > a0], (255, 200, 110), 9, .55); Q.halo(ex, ey, 330, (90, 160, 255), .7); Q.planet("earth", ex, ey, 128, lon=10 + g * 9, lat=18, sun=(-30, 20), glow=(110, 170, 255))
            for i, (x, nm, s, j, d, a0) in enumerate(ST_): Q.halo(x, 615, 230, (255, 170, 90), .5 * ss(a0, a0 + .3, t)); Q.p(nm, x, 756, s, a0, None, anchor="foot", inn="drop", float_=5, phase=i); Q.tag(j, x, 812, 52, "gold", a0 + .10); [Q.label(z_, x, 888 + 40 * j_, 37, (236, 234, 255), a0 + .2) for j_, z_ in enumerate(d.rsplit(" ", 1) if d else ["direkt", "vor der Tür"])]
            Q.tag("Diese Erde siehst du von hier draussen", 640, 385, 46, "dunkel", weit - .1, zm - .28); Q.label("nicht massstäblich", ex + 60, 960, 37, (170, 176, 226), weit)
            Q.word("ZEITMASCHINE", 640, 385, 180, zm - .1, None, "gold", .02, "pop", maxw=1200)
            for i, (x, y) in enumerate(((-20, 520), (1400, 385))): Q.p("clock", x, y, .32, desto + .5 + i * .15, None, frame=int(-(t * (18 + 40 * ss(desto, zm, t)))) % 48, rot=9 * sn(t * 3 + i), sh=.3)
            Q.burst(640, 400, zm, 16, "star", 760, .8, 5, size=.7)
        if t > M4 - .1:      # Tschuess, Mond
            e = t - M4; k = eout(e / max(.5, T - M4), 1.4); x, y, R = lerp(900, 1260, k), lerp(700, 520, k), lerp(330, 46, k) * back((e + .1) / .4, 1.2); P.planet("earth", lerp(1380, 1330, k), lerp(420, 440, k), lerp(56, 22, k), lon=20, sun=(-36, 16), glow=(110, 170, 255)); P.halo(x, y, R * 2, (170, 185, 255), .5); P.planet("moon", x, y, R, lon=0, lat=4, sun=(-36, 16)); P.eyes(x, y, R, "wow" if t < M("Schon") else "sad", t, (-.5, 0))
            for i in range(12): b = i * .5236 + .2; r0 = 330 + 900 * ((t * 1.3 + i * .31) % 1); P.lichtspur([(1000 + (r0 - 26 * j) * cs(b) * 1.4, 620 + (r0 - 26 * j) * sn(b)) for j in range(6)], (255, 220, 170), 7, .5)
        oxi()

    # ------------------------------------------------ Oxi
    def uhr(t):
        if t < losT: return None      # die grosse Uhr in der Mitte zeigt die Null
        if t < eins: return zahl(min(.9, .9 * (t - losT) / max(.1, SE.a - losT))) + " s"
        if t < M("Nach"): return "1,0 s"
        if M2 - .05 < t < M4 - .05: return None      # Dorf und Zeitmaschine: Einschub, die Uhr ruht
        if t < M4: return zahl(1 + .3 * ss(M("Nach"), z13 + .15, t)) + " s"
        return zahl(1.3 + 6.2 * ((t - M4) / (T - M4)) ** 1.3) + " s"
    plan = [(0, (540, 1110, .50), "hold", "joy", dict(zu=(540, 700))), (los - .02, None, "up", "wow", dict(legs="tuck", zu=(540, 300))), (licht, (540, 975, .44), "fly", "wow", dict(zu=(540, 300))), (wo - .15, "links", "think", "think", dict(zu=(900, 600))), (frueh, None, "shrug", "wow", dict(zu=(330, 650))),
            (H2, "links", "side", "happy", dict(zu=(900, 700))), (schn - .12, (1980, 1000, .42), "fly", "joy", dict(zu=(1900, 760))), (z300 - .30, (1980, 1130, .42), None, None), (z300 - .02, (1190, 1140, .42), "shock", "wow", dict(zu=(400, 760))), (ined, None, "thumbs", "joy", dict(zu=(900, 500))), (H3 - .42, (1950, 1000, .42), "fly", "happy"),
            (H3 + .02, (-620, 1165, .40), None, None), (H3 + .06, (540, 1165, .38), "pointL", "think", dict(zu=(-200, 700))), (nie - .1, None, "shrug", "sad", dict(zu=(900, 600))), (H3b - .45, (-90, 1165, .40), "think", "think", dict(zu=(760, 600))), (ged, None, "think", "happy", dict(zu=(760, 600))), (jetzt - .06, (770, 877, .515), "up", "joy", dict(zu=(760, 400))), (ein_ + .02, (770, 975, .56), "hips", "joy", dict(zu=(760, 500))), (ein_ + .30, (90, 1165, .66), "hips", "joy"), (wart - .3, None, "shock", "wow", dict(huepf=True, zu=(960, 700))), (H("noch"), None, "shrug", "wow", dict(zu=(900, 600))),
            (TE.a - .1, (-560, 960, .40), "fly", "happy", dict(zu=(900, 700))), (ueb - .02, (1200, 975, .40), "fly", "joy", dict(zu=(1500, 700))), (sonde, None, "pointL", "wow", dict(zu=(600, 600))), (T1 - .42, (1950, 900, .4), None, None), (T1 + .02, (-600, 1010, .24), None, None), (T1 + .1, (-150, 1010, .24), "side", "happy", dict(zu=(700, 500))), (einT - .18, (1330, 1010, .24), "fly", "joy", dict(zu=(1500, 700))), (tag_ + .15, None, "thumbs", "joy"),
            (T2 - .1, (540, 1290, .20), "fly", "wow", dict(zu=(540, 500))), (T2 + .35, (540, 1085, .23), "fly", "wow", dict(zu=(540, 500))), (frage - .25, "links", "think", "think", dict(zu=(540, 640))), (jem, None, "point", "think", dict(zu=(540, 640))), (selt - .05, None, "shock", "wow", dict(zu=(540, 640))), (denk + .55, None, "shrug", "think", dict(zu=(540, 640))), (T3 + .1, None, "hold", "happy", dict(zu=(540, 500))), (null, None, "salute", "joy", dict(zu=(540, 600))), (losT + .06, (2050, 1130, .42), "fly", "joy", dict(zu=(1900, 700))),
            (SE.a - .1, (-620, 1130, .42), None, None), (SE.a + .12, "links", "wave", "joy", dict(zu=(540, 640))), (S1 + .1, (-170, 1140, .38), "side", "wow", dict(zu=(480, 740))), (sieb, None, "shock", "wow", dict(zu=(480, 740))), (um, None, "thumbs", "joy", dict(zu=(1140, 500))), (S2 + .05, "links", "side", "happy", dict(zu=(400, 690))), (zwei, None, "think", "think", dict(zu=(1130, 700))), (S2b + .1, None, "point", "happy", dict(zu=(540, 900))), (zwi, None, "shrug", "joy", dict(zu=(560, 560))),
            (SE[2] - .28, (60, 1150, .66), "fly", "joy", dict(huepf=True, zu=(700, 700))), (SE("jeder"), None, "wave", "joy", dict(zu=(900, 800))),
            (M.a - .05, "links", "side", "happy", dict(zu=(900, 650))), (zis - .1, None, "shock", "wow", dict(zu=(1100, 650))), (tp + .35, None, "wave", "joy", dict(zu=(1100, 600))), (M1 + .05, (-60, 1175, .28), "side", "happy", dict(zu=(700, 700))), (drei, None, "think", "think", dict(zu=(700, 500))), (tage + .12, (1170, 1175, .28), "thumbs", "joy", dict(zu=(540, 800))),
            (M2 - .02, (-170, 1010, .36), "up", "happy", dict(zu=(1090, 560))), (ansch, None, "point", "wow", dict(zu=(1090, 560))), (eine_, None, "shock", "wow", dict(zu=(1090, 560))), (M3 + .05, (60, 1178, .22), "fly", "happy", dict(zu=(900, 760))), (weit, (330, 1178, .22), "fly", "happy", dict(zu=(1100, 760))), (weit + .55, (690, 1178, .22), None, "wow"), (desto + .30, (1020, 1178, .22), None, None), (M("diese", 2) + .1, (1330, 1178, .22), "up", "wow", dict(zu=(900, 600))), (zm, None, "up", "joy", dict(zu=(640, 420))),
            (M4 + .02, (20, 1150, .62), "wave", "joy", dict(zu=(1000, 650))), (M("Schon"), None, "shrug", "sad", dict(zu=(1200, 540))), (T - .52, "links", "side", "happy", dict(zu=(700, 640)))]
    O = oxi_plan(V, plan, start="da", hops=[jetzt - .02, frage]); 
    O["pos"] = [(p[0], p[1], .002) if len(p) > 2 and abs(p[1][0]) > 540 and p[1][0] < 0 else p for p in O["pos"]]      # Spruenge ausserhalb des Bildes ohne Fahrt
    return dict(
        mood="epic", counter=None, uhr=uhr, theme=dict(hook="space", teaser="dusk", sekunde="cold", mond="deep"), trans=dict(teaser="zoom", sekunde="left", mond="up"),
        scenes=dict(hook=hook, teaser=teaser, sekunde=sekunde, mond=mond), kapsel=[(0, H3 + .01), (ein_ + .10, T + 1)],
        cam=[(0, (0, 0, 1.0)), (.2, (0, 0, 1.03), los), (los + .1, (0, 0, 1.0), .3), (z300, (0, 0, 1.03), 3), (H3 - .1, (0, 0, 1.), .3), (wart, (0, 0, 1.03), 2.6), (TE.a - .1, (0, 0, 1.), .3), (T2 + .3, (0, 0, 1.04), 5), (T3 - .2, (0, 0, 1.), .4), (fl1, (0, 0, 1.03), 2.5), (S2 - .1, (0, 0, 1.), .3), (M2 + .2, (0, 0, 1.03), 4.5), (M3 - .1, (0, 0, 1.), .3)],
        shake=[(los, 12), (km - .1, 16), (nie, 12), (wart, 9), (denk + .56, 18), (losT, 14), (fl1, 7), (tp, 26)], rumble=[(.35, los + .1, 3), (los, wo - .5, 6), (z300, km, 3), (TE("Uhr"), losT + .5, 3)],
        blur=[(los + .12, los + .75), (schn - .1, schn + .3), (einT - .16, einT + .28), (losT + .05, losT + .55), (fl0, fl1), (tp - .4, tp + .5), (tage + .12, tage + .48)],
        warp=[(.05, .5), (los + .15, max(1.2, wo - los - .1)), (schn, .4), (ueb, .4), (losT + .1, SE.a - losT + .3), (SE[2] - .1, max(1.2, SE.z - SE[2])), (zis - .3, 1.5), (M4, max(1.2, T - M4)), (T - .3, .5)], flash=[(schn + .1, .35), (ein_ + .10, .28), (losT, .35), (tp + .02, .45), (siehst + .10, .32)],
        oxi=O, sfx=ton("lichtreise-k1", dazu=[(.35, "rumble", .22, 1.2), (los, "whoosh", .5), (frueh, "ding", .32), (schn - .06, "whoosh", .45), (km - .1, "impact", .42), (losT, "whoosh", .5), (einT - .05, "whoosh", .4), (tp - .25, "whoosh", .5), (siehst + .08, "pop", .4), (denk + .56, "impact", .5)]))
