"""lichtreise-k2 «8 Minuten» + «4 Stunden»: echte Planetenstellung, Sonne wird zur Uhr, Mars nah und fern im echten Massstab, Rover landet, Sonne riesig,
Lichtteilchen reist 8:19 bis auf Oxis Gesicht, Licht als Kette von Sofortbildern, Schalter fuer die Sonne, Fernrohr als Zeitmaschine, Jupiter, Flug durch die Saturnringe, Fussballmatch im All, Neptun."""
import math, numpy as np, cv2, bausteine, ablaeufe as AB, stage3d as S3, planets as PL
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, blit
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians

# ------------------------------------------------ kleine Werkzeuge
def leuchten(P, stuecke, col=(255, 214, 120), th=9, a=1.):
    """viele gleichmaessig helle Lichtlinien auf einmal (col RGB); stuecke = [[(x, y), ...], ...]"""
    Q = [np.array([P.xy(*p)[:2] for p in s]) for s in stuecke if len(s) > 1]
    if not Q or a < .02: return
    L = np.zeros((S3.H // 2, S3.W // 2, 3), np.uint8); [cv2.polylines(L, [np.int32(q / 2 * 16)], False, tuple(float(c * a) for c in col[::-1]), max(1, th // 2), cv2.LINE_AA, 4) for q in Q]
    G = cv2.GaussianBlur(L, (0, 0), 7); cv2.add(P.img, cv2.resize(cv2.add(G, L), (S3.W, S3.H), interpolation=cv2.INTER_LINEAR), P.img)
def schleier(P, col, a):
    if a > .01: ov = np.empty_like(P.img); ov[:] = col[::-1]; cv2.addWeighted(ov, min(1, a), P.img, 1 - min(1, a), 0, P.img)
def himmel(P, oben, unten, a=1.):      # eigener Himmel (Farbverlauf) fuer Szenen am Boden
    if a < .01: return
    k = np.linspace(0, 1, S3.H, dtype=np.float32)[:, None, None]; g = (np.array(oben[::-1], np.float32) * (1 - k) + np.array(unten[::-1], np.float32) * k); g = np.broadcast_to(g, (S3.H, S3.W, 3)).astype(np.uint8); cv2.addWeighted(g, min(1, a), P.img, 1 - min(1, a), 0, P.img)
def photon(P, x, y, r, mood="happy", a=1.):      # das Licht als kleine Figur
    P.halo(x, y, r * 4.2, (255, 215, 110), .85 * a); P.halo(x, y, r * 2.2, (255, 250, 220), .7 * a); X, Y, z = P.xy(x, y); sp = prop("kugel")["spr"][0]; blit(P.img, sp, X, Y, r * z / (sp.w / 2.1), 0, a, tint=(92 / 255, 216 / 255, 1)); P.eyes(x, y, r * 1.18, mood, P.t, (0, 0), a)
def spur(P, x0, x1, y0, y1=None, col=(255, 214, 120), th=20, a=1.): y1 = y0 if y1 is None else y1; P.trail([(lerp(x0, x1, i / 9), lerp(y0, y1, i / 9)) for i in range(10)], col[::-1], th, a)
def zahl(v, n=1): return f"{v:.{n}f}".replace(".", ",")
def mmss(s): return f"{int(s) // 60} min {int(s) % 60:02d} s"
def dunkle_sonne(P, x, y, R, k):      # erloschene Sonne: Scheibe wird dunkel
    if k < .02: return
    X, Y, z = P.xy(x, y); ov = P.img.copy(); cv2.circle(ov, (int(X * 16), int(Y * 16)), int((R + 3) * z * 16), (44, 26, 34), -1, cv2.LINE_AA, 4); cv2.addWeighted(ov, .88 * k, P.img, 1 - .88 * k, 0, P.img)
def foto_sonne(P, x, y, s, mood, rot=0., lon=0., a=1.):      # Sofortbild der Sonne
    c = rad(rot); d = 79 * s; P.p("sofortbild", x - d * sn(c) * -1, y + d * cs(c), s, None, rot=rot, a=a, sh=.4); P.halo(x, y, 300 * s, (255, 180, 80), .5 * a); P.planet("sun", x, y, 235 * s, lon=lon); P.eyes(x, y, 235 * s, mood, P.t, (0, 0), a)

# echte Laengen der Planeten von der Sonne aus gesehen, 22.12.2026 (aus Bahnelementen gerechnet)
PLAN = [("mercury", 250.8, 118, 15), ("venus", 125.3, 188, 24), ("earth", 89.8, 262, 27), ("mars", 123.8, 340, 20), ("jupiter", 137.6, 470, 62), ("saturn", 13.3, 610, 48), ("uranus", 64.5, 730, 36), ("neptune", 2.5, 850, 36)]
SX, SY, TI = 590, 745, .43
def platz(i): _, l, R, _ = PLAN[i]; b = rad(l); return SX + R * cs(b), SY - R * TI * sn(b)

def flug(P, name, pos, ziel, fov, roll=0., sun=(-70, 14), a=1., expo=1.):
    """echter Kameraflug an einem Planeten vorbei (Planetenradius 1 im Ursprung), fuellt das ganze Bild"""
    w, h = 1280, 720; im = PL.render_planet(name, pos=pos, target=ziel, roll=roll, fov=fov, size=(w, h), stars=0, sun_lon=sun[0], sun_lat=sun[1], expo=expo); f, r, u = PL.look(np.asarray(pos, float), ziel, roll); q = math.tan(rad(fov / 2)); yy, xx = np.mgrid[0:360, 0:640].astype(np.float32); fl = PL.PLANETS[name].get("flat", 1.); best = None
    X = ((xx + .5) / 640 * 2 - 1)[..., None]; Y = (1 - (yy + .5) / 360 * 2)[..., None]; asp = w / h; D = f + r * X * q * AX[0] * (asp if AX[1] else 1) + u * Y * q * AX[0] * (1 if AX[1] else 1 / asp); m3 = np.array([1, 1, 1 / fl]); D = D * m3; o = np.asarray(pos, float) * m3; A = (D * D).sum(-1); B = (D * o).sum(-1); C = (o * o).sum() - 1; di = B * B - A * C; m = np.clip(di * 160, 0, 1) * (B < 0); m = cv2.resize((m * 255).astype(np.uint8), (w, h), interpolation=cv2.INTER_CUBIC)
    al = np.maximum(m, np.clip(im.max(2).astype(np.int32) * 4, 0, 255).astype(np.uint8)); im = cv2.resize(im, (S3.W, S3.H), interpolation=cv2.INTER_CUBIC); al = cv2.resize(al, (S3.W, S3.H), interpolation=cv2.INTER_LINEAR); al3 = cv2.merge([al] * 3); neu = cv2.add(cv2.multiply(P.img, cv2.bitwise_not(al3), scale=1 / 255), im); P.img[:] = neu if a > .99 else cv2.addWeighted(neu, a, P.img, 1 - a, 0)
AX = (1., True)      # fov gilt senkrecht

def direct(V):
    Z = worte(V); T = V.dur; SO, ZE, RI = Z["sonne"], Z["zeit"], Z["riesen"]
    # ================================================= 8 Minuten
    nie, reihe, darum, uhr_, wie = SO("nie"), SO("Reihe"), SO("Darum"), SO("Uhr"), SO("Wie"); drei, zwz, mars, jen, steht = SO("3"), SO("22"), SO("Mars"), SO("Je"), SO("steht"); per, sieb, mon = SO("Perseverance"), SO("7"), SO("Monate"); neunz, sek, weit, sonW, erdW = SO("19"), SO("Sekunden"), SO("weit", 2), SO("Sonne"), SO("Erde")
    A1 = SO[1] - .1; A2 = SO[2] + .04; A3 = SO[3] - .14; los = nie - .06
    AU = 400; MX, MY, MT = 440, 735, .46      # Mars-Bild: 1 AE = 400
    mb = lambda w: 1.5237 * (1 - .0934 ** 2) / (1 + .0934 * cs(w))      # echte Ellipse, Sonnenabstand in AE
    mw = lambda t: float(track([(0, 0.12), (zwz - .16, 0.12), (zwz + .42, pi - .02, .58, "io"), (jen + .1, pi - .02), (steht + .1, 2 * pi + .55, steht - jen, "io")], t))
    def mpos(w): r = mb(w); return r * cs(w), r * sn(w)
    def sonne(P, t, oxi):
        # 1: Postkarten-Reihe unter dem Titel, dann fliegen alle auf ihre echten Plaetze; die Sonne wird zur Uhr
        Q = P.teil(SO.a, A1, None, "links")
        if Q:
            f = [eout((t - los - i * .035) / .75, 3) for i in range(8)]; g = min(1, max(0, (t - los) / .6)); wk = 1 - .0 * g
            for i, (n, l, R, r) in enumerate(PLAN): g > 0 and Q.bahn(SX, SY, R * eout((t - los - i * .03) / .7), TI, (130, 150, 235), .5 * g)
            uk = ss(uhr_ - .16, uhr_ + .10, t); Rs = 66 * eout((t - los) / .4)
            if g > 0 and uk < 1: Q.sonne(SX, SY, max(2, Rs * (1 - uk)))
            reihe_x = np.cumsum([0, 78, 96, 96, 150, 250, 220, 160]); reihe_x = reihe_x * 1.02 - 1071 / 2 + 860; od = sorted(range(8), key=lambda i: platz(i)[1])
            for i in od:
                n, l, R, r = PLAN[i]; k = back((t - .10 - i * .05) / .4, 1.8)
                if k < .02: continue
                x1, y1 = platz(i); x, y = lerp(reihe_x[i], x1, f[i]), lerp(985, y1, f[i]) - 190 * sn(pi * f[i]) * (.6 + .05 * i); rr = r * k * lerp(1.25, 1., f[i]); Q.planet(n, x, y, rr, lon=t * 25 + i * 40, lat=14, sun=(-38, 22) if f[i] < .5 else ((-55 if x1 > SX else 55), 14))
                if n in ("earth", "jupiter") : Q.eyes(x, y, rr, "wow" if los < t < los + 1.3 else "happy", t)
            Q.stempel("NIE!", 1230, 950, nie + .02, darum - .35, "rot", 120, -9); Q.tag("Echte Stellung im Dezember 2026, Abstände nicht massstäblich", 700, 1112, 34, "dunkel", darum + .25, A1 - .35)
            if uk > 0:      # die Sonne kippt um und ist eine Uhr
                kp = back((t - uhr_ + .10) / .5, 1.5); X, Y, z = Q.xy(SX, SY - 8); sp = prop("stoppuhr")["spr"]; Q.halo(SX, SY, 460, (255, 190, 90), .75 * uk); Q.strahlen(SX, SY, 620, (255, 200, 110), 14, .35 * uk, 26); d_ = abs(cs(min(1, (t - uhr_ + .10) / .55) * pi * 2)); blit(P.img, sp[int(t * 60) % len(sp)], X, Y, (430 / sp[0].h) * z * max(.02, kp), 0, 1., sx=max(.08, d_)); Q.burst(SX, SY, uhr_ + .38, 36, "spark", 560, .9, 4)
            u = (t - wie + .05) / 1.25
            if u > 0:      # Lichtwelle laeuft von der Erde los: so weit bist du
                ex, ey = platz(2)
                for q in (0, .22, .44): v = u - q; 0 < v < 1 and leuchten(Q, [[(ex + 760 * v * cs(b), ey + 760 * TI * v * sn(b)) for b in np.linspace(0, 2 * pi, 60)]], (120, 220, 255), 9, .9 * (1 - v))
                Q.halo(ex, ey, 120, (120, 220, 255), .8); Q.blase("Wie weit?", ex + 190, ey - 120, 52, wie, A1 - .3, -1)
            P.kapitel(SO.a + .12, "8 MINUTEN", max(.9, los - SO.a - .35))
        # 2: Mars nah und fern, echte Bahnen im Massstab
        Q = P.teil(A1, A2, "rechts", "oben")
        if Q:
            bb = lambda fn, k=1.: [(MX + AU * fn(w)[0], MY - AU * MT * fn(w)[1]) for w in np.linspace(0, 2 * pi * k, 90)]; leuchten(Q, [bb(lambda w: (cs(w), sn(w)))], (90, 150, 255), 6, .6); leuchten(Q, [bb(mpos)], (255, 120, 70), 6, .6)
            w = mw(t); mx_, my_ = mpos(w); d = math.hypot(mx_ - 1, my_); mi = d * 8.3167; X0, Y0 = MX + AU, MY; X1, Y1 = MX + AU * mx_, MY - AU * MT * my_
            da = [(1, lambda: Q.sonne(MX, MY, 74)), (2, lambda: (Q.halo(X0, Y0, 150, (90, 160, 255), .8), Q.planet("earth", X0, Y0, 44, lon=t * 20, lat=16, sun=(-60, 12)))), (1 + (Y1 - MY) / 90, lambda: (Q.halo(X1, Y1, 170, (255, 120, 70), .8), Q.planet("mars", X1, Y1, 40 * (1 + .12 * (Y1 - MY) / 180) * (1 + .25 * math.exp(-max(0, t - mars) * 5) * (t > mars)), lon=t * 24, lat=8, sun=(-62 if X1 > MX else 62, 10)), Q.eyes(X1, Y1, 42, "happy", t)))]
            pu = (t * 1.5) % 1; leuchten(Q, [[(X0, Y0), (X1, Y1)]], (255, 220, 130), 7, .55)
            for q, fn in sorted(da, key=lambda q: q[0]): fn()
            for j in range(3): p_ = (pu + j / 3) % 1; Q.halo(lerp(X0, X1, p_), lerp(Y0, Y1, p_), 58, (255, 244, 200), .95 * sn(p_ * pi))
            Q.label("Erde", X0, Y0 + 82, 40, (214, 230, 255), A1 + .1); Q.label("Mars", X1 + 10, Y1 + 82, 40, (255, 214, 196), A1 + .15)
            z_ = f"{mi:.0f}"; Q.count(z_, 1235, 455, 300, drei - .12, None, "gold", maxw=430); Q.tag("Lichtminuten", 1235, 630, 50, "orange", drei + .05); Q.tag("ganz nah" if mi < 6 else "ganz fern" if mi > 20 else "unterwegs", 1235, 725, 44, "gruen" if mi < 6 else "rot" if mi > 20 else "blau", drei + .1); Q.tag("Abstände im echten Massstab", 330, 1105, 38, "dunkel", mars + .1)
        # 3: Perseverance landet auf dem Mars, sieben Kalenderblaetter
        Q = P.teil(A2, A3, "unten", "links")
        if Q:
            himmel(P, (150, 84, 58), (236, 168, 118), min(1, max(0, (t - A2 + .30) / .3)) * (1 - ss(A3 - .30, A3, t))); Q.halo(230, 470, 300, (255, 236, 214), .55); Q.halo(230, 470, 66, (255, 250, 240), 1.)
            Q.wolken(26, 330, 560, 5, .30, 1.2, 4, (.62, .78, 1.)); Q.boden("marsebene", 1190, .72) if False else [Q.p("marsebene", 540 + q * 1240, 1255, .84, None, sh=0, flip=bool(q)) for q in (-1, 1, 0)]
            k = 1 - (1 - cl((t - A2 + .1) / (per - A2 + .15))) ** 2; ry = lerp(150, 905, k) - 14 * abs(sn((t - per) * 9)) * math.exp(-max(0, t - per) * 5) * (t > per); fahr = 150 * ss(per + .5, A3, t); rx = 700 + fahr; seil = 1 - ss(per + .05, per + .4, t)
            if seil > .02:
                for q in (-1, 1): a_, b_ = Q.xy(rx + q * 90, ry - 110 - 900 * (1 - seil)), Q.xy(rx + q * 40, ry - 1300 - 900 * (1 - seil)); cv2.line(P.img, (int(a_[0]), int(a_[1])), (int(b_[0]), int(b_[1])), (236, 232, 240), 5, cv2.LINE_AA)
            for i in range(14):      # Staub beim Aufsetzen und hinter den Raedern
                e = t - per - .02 - (0 if i < 8 else .5 + (i - 8) * .28)
                if 0 < e < 1.1: b = (i % 8) / 8 * pi; x_ = (700 if i < 8 else 600 + 150 * ss(per + .5, A3, t - e)) + (cs(b) * 330 * eout(e / 1.1) if i < 8 else -120 * e); X, Y, z = Q.xy(x_, 1035 - 60 * e); sp = prop("wolke")["spr"][0]; blit(P.img, sp, X, Y, (.25 + .55 * e) * (1 if i < 8 else .6) * z, 0, .5 * (1 - e / 1.1), tint=(.45, .66, .95))
            Q.p("marsrover", rx, ry, .98, None, rot=1.6 * sn(t * 21) * (t > per + .5), sh=.35)
            MO = ["AUG", "SEP", "OKT", "NOV", "DEZ", "JAN", "FEB"]; tk = [lerp(SO("brauchte") - .1, sieb + .1, i / 6) for i in range(7)]; n = max(0, sum(q < t for q in tk) - 1)
            for i in range(1, 7):
                e = t - tk[i]
                if 0 < e < .9: Q.p("kalenderblatt_leer", 90 - 420 * e, 640 - 300 * e + 620 * e * e, .52, None, rot=-130 * e, a=1 - ss(.55, .9, e), phase=i * .2, sh=.2)
            Q.p("abreisskalender_tag", 90, 640, .74, A2 + .05, None, inn="drop"); Q.count(MO[n], 90, 684, 120, A2 + .3, None, "rot", maxw=300); Q.tag("2020" if n < 5 else "2021", 92, 500, 46, "rot"); Q.tag(f"Monat {n + 1}" if n else "Start: 30. Juli", 90, 912, 44, "blau", A2 + .35); Q.word("7 MONATE", 900, 430, 200, sieb - .08, None, "gold", .025, "pop", maxw=1000); Q.tag("Licht: 3 bis 22 Minuten", 900, 580, 48, "dunkel", mon + .1)
        # 4: die riesige Sonne
        Q = P.teil(A3, None, "zoom", None)
        if Q:
            k = eout((t - A3) / 4.6, 1.6); R = lerp(330, 560, k); x = lerp(1330, 1400, k); Q.halo(x, 740, R * 2.6, (255, 150, 50), .8); Q.sonne(x, 740, R); 
            for i in range(9):      # Bogen aus Gluehgas am Rand, Sonnenwind nach links
                b = pi * (.62 + .095 * i); a0 = (t * .55 + i * .37) % 1; h = R * (.10 + .16 * sn(a0 * pi)); w_ = .10; leuchten(Q, [[(x + (R * .985 + h * sn(pi * j / 12)) * cs(b + w_ * (j / 6 - 1)), 740 + (R * .985 + h * sn(pi * j / 12)) * sn(b + w_ * (j / 6 - 1))) for j in range(13)]], (255, 150, 60), 11, .75 * sn(a0 * pi)) if i % 2 == 0 else None
            for i in range(16): u = (t * .5 + i * .618) % 1; b = pi + (i / 15 - .5) * 1.5; r0 = R * 1.04 + 900 * u; Q.halo(x + r0 * cs(b), 740 + r0 * sn(b) * .8, 26, (255, 210, 130), .7 * (1 - u))
            Q.planet("earth", -270, 690, 78, lon=t * 14, lat=18, sun=(62, 12), glow=(90, 160, 255)); Q.label("Erde", -270, 815, 42, (214, 230, 255), A3 + .1)
            v = 499 * ss(SO("8") - .1, sek - .02, t); Q.count(f"{int(v) // 60}:{int(v) % 60:02d}", 300, 420, 220, A3 + .02, None, "gold", maxw=620); Q.tag("Minuten", 680, 440, 50, "orange", A3 + .2)
            u = ss(A3 + .1, sek + .1, t); xk = lerp(-160, 640, u)
            Q.dim(-180, x - R - 14, 915, weit - .1, None, 1.1); Q.tag("149,6 Millionen Kilometer", 330, 985, 50, "gold", weit + .15); P.extrem("hitze", .34 * ss(sonW - .2, erdW + .3, t))
        oxi()

    # ================================================= Zeitmaschine Sonnenlicht
    verr, genau, licht, unt, geh = ZE("verrückt"), ZE("Genau"), ZE("Sonnenlicht"), ZE("unterwegs"), ZE.ende(0) - .55; du, nie2, nur, acht, war2 = ZE[1], ZE("nie"), ZE("Nur"), ZE("8"), ZE("war", 2); erl, merk = ZE("erlöschen"), ZE("merken"); jed, all_, zur, und2, reicht, alsd = ZE[3], ZE("All"), ZE("zurück"), ZE("Und", 2), ZE("reicht"), ZE("als", 2)
    B0 = genau - .28; B1 = unt + .30; B2 = du - .12; B3 = ZE[2] + .06; B4 = jed - .12; B5 = ZE[4] - .32; an = merk + .72
    LX = lambda au: -120 + 1420 * au      # echte Abstaende: Sonne - Merkur - Venus - Erde
    def zeit(P, t, oxi):
        # 1: ein Lichtteilchen macht sich auf den Weg
        Q = P.teil(ZE.a, B0, None, "links")
        if Q:
            Q.sonne(540, 1420, 720); k = back((t - verr + .32) / .55, 1.5); hh = 1010 - 380 * max(0, k); Q.halo(540, 760, 700, (255, 170, 80), .35)
            for i in range(7): b = -pi / 2 + (i - 3) * .34; leuchten(Q, [[(540 + r_ * cs(b), 1420 + r_ * sn(b)) for r_ in (770 + 40 * ((t * 1.4 + i * .3) % 1), 860 + 60 * ((t * 1.4 + i * .3) % 1))]], (255, 200, 100), 16, .8 * (1 - (t * 1.4 + i * .3) % 1))
            if k > .02: photon(Q, 540 + 12 * sn(t * 3), hh + 10 * sn(t * 5), 118, "wow" if t < verr + .35 else "happy"); Q.burst(540, 700, verr - .05, 40, "spark", 620, .9, 3)
            Q.word("VERRÜCKT!", 540, 420, 190, verr - .05, None, "gold", .02, "pop", maxw=1100)
        # 2: seine Reise, Merkur und Venus an der richtigen Stelle
        Q = P.teil(B0, B1, "rechts", "zoom")
        if Q:
            u = ss(B0 + .25, unt + .12, t); y0 = 640; xp = LX(u); Q.sonne(LX(0) - 190, y0, 190); leuchten(Q, [[(LX(0), y0 + 90), (LX(1), y0 + 90)]], (110, 110, 190), 6, .7); u > .01 and leuchten(Q, [[(LX(0), y0 + 90), (xp, y0 + 90)]], (255, 200, 90), 10, .95)
            for n, au, r, dy, tx, nm in (("mercury", .387, 30, 215, "3 min 13 s", "Merkur"), ("venus", .723, 48, -165, "6 min 1 s", "Venus"), ("earth", 1., 88, 0, "8 min 19 s", "Erde")):
                x, y = LX(au) + (92 if n == "earth" else 0), y0 + dy; hit = math.exp(-max(0, u - au) * 9) * (u > au - .002); Q.halo(x, y, r * 3, (255, 210, 130), .25 + .7 * hit); Q.planet(n, x, y, r * (1 + .14 * hit), lon=t * 22, lat=10, sun=(-64, 8)); u > au - .012 and Q.tag(tx, min(x, 1330), y - r - 64 if dy <= 0 else y + r + 62, 44, "gold", None); Q.label(nm, x + (0 if n == "earth" else r + 78), y + (r + 40 if n == "earth" else 0), 38, (226, 232, 255), B0 + .1)
            spur(Q, max(LX(0) - 60, xp - 420), xp, y0, None, (255, 214, 120), 46); photon(Q, xp, y0 - 8 * abs(sn(t * 9)), 58, "happy"); v = 499 * u; Q.count(f"{int(v) // 60}:{int(v) % 60:02d}", 480, 430, 230, B0 + .1, None, "gold", maxw=620)
        # 3: Landung mitten im Gesicht
        Q = P.teil(B1, B2, "zoom", "oben")
        if Q:
            himmel(P, (60, 140, 236), (255, 214, 150), .92 * min(1, max(0, (t - B1 + .3) / .3)) * (1 - ss(B2 - .3, B2, t))); sx_, sy_ = 1250, 440; Q.wolken(40, 380, 760, 5, .8, 1.1, 5); Q.sonne(sx_, sy_, 104); Q.eyes(sx_, sy_, 104, "happy", t)
            for q in (-1, 1): Q.p("boden_wiese", 540 + q * 900, 1210, 1.9, None, sh=0, flip=q > 0)
            Q.p("boden_wiese", 540, 1235, 2.1, None, sh=0); Q.p("baum", 1310, 1130, .95, None, anchor="foot"); Q.figur("maedchen_cheer" if t > geh else "maedchen_idle", 1010, 1160, 1.12)
            fx, fy = OGX, OGY; u = ein((t - B1 - .05) / (geh - B1 - .05), 1.2); 
            for i in range(12): v = (t * 1.3 + i * .618) % 1; tx_ = -300 + 1500 * ((i * .37) % 1); x, y = lerp(sx_ - 80, tx_, v), lerp(sy_ + 60, 1080, v); leuchten(Q, [[(x, y), (lerp(sx_ - 80, tx_, max(0, v - .07)), lerp(sy_ + 60, 1080, max(0, v - .07)))]], (255, 236, 160), 7, .7 * sn(v * pi))
            LAND[0] = (Q, u, sx_, sy_)
        # 4: das Licht ist eine Kette von Fotos
        Q = P.teil(B2, B3, "rechts", "links")
        if Q:
            y0 = 700; R = 235; xs = -250; Q.sonne(xs, y0, R); G = ["love", "wow", "sad", "happy", "wow", "love", "happy", "sad", "happy"]; per_ = 1.05; i0 = int((t - B2) / per_); Q.eyes(xs + 60, y0, R, G[(i0 + 4) % 9], t); leuchten(Q, [[(xs + R, y0 + 175), (1330, y0 + 175)]], (255, 200, 90), 6, .45)
            Q.planet("earth", 1385, y0, 120, lon=t * 14, lat=18, sun=(-64, 10), glow=(90, 160, 255)); 
            for j in range(-4, 6):      # Foto j verlaesst die Sonne zur Zeit B2 + j * per_, Reise 4 Schritte
                q = ((t - B2) / per_ - j) / 4.
                if 0 < q < 1.: x = lerp(xs + R - 20, 1330, q); foto_sonne(Q, x, y0 + 8 * sn(t * 3 + j), .30 * min(1, .3 + q * 6) * (1 - ss(.93, 1, q)), G[(j + 4) % 9], 5 * sn(j * 2.1), j * 40)
            Q.tag("JETZT", xs + 60, 1010, 54, "orange", ZE("siehst") - .1); Q.stempel("NIE!", 200, 440, nie2 - .02, nur - .2, "rot", 120, -8); Q.tag("Das siehst du", 1255, 505, 50, "blau", nur - .1)
            Q.tag("8 min alt", 1290, 895, 56, "rot", acht - .05, None, -4)
            for i, q in enumerate((.25, .5, .75)): Q.tag(f"{2 * (i + 1)} min alt", lerp(xs + R - 20, 1330, q), 893, 38, "dunkel", nur + .1 + i * .22)
            Q.burst(1290, 700, acht, 24, "spark", 420, .8, 5)
        # 5: Schalter: Sonne aus
        Q = P.teil(B3, B4, "unten", "links")
        if Q:
            aus = ss(erl - .04, erl + .10, t) * (1 - ss(an, an + .08, t)); u = 0 if t < erl or t > an else ss(erl, merk - .02, t) if t < merk + .05 else 1.; x0, y0, R = 470, 610, 165; xe, ye = 1200, 1035; 
            Q.halo(x0, y0, R * 3.4, (255, 170, 60), .8 * (1 - aus)); Q.sonne(x0, y0, R) if aus < .5 else Q.planet("sun", x0, y0, R, lon=t * 8); dunkle_sonne(Q, x0, y0, R, aus); Q.eyes(x0, y0, R, "happy" if aus < .5 else "sleep", t) if aus < .5 else leuchten(Q, [[(x0 + q * 50 + 26 * cs(b), y0 + 4 + 10 * sn(b)) for b in np.linspace(.2, pi - .2, 10)] for q in (-1, 1)], (230, 190, 170), 7, .9)
            p = lambda q: (lerp(x0 + R, xe - 60, q), lerp(y0 + 20, ye - 190, q)); da_ = u < 1.
            Q.halo(xe, 850, 520, (120, 200, 255), .55 * da_); Q.p("boden_wiese", xe, ye + 62, 1.12, None, sh=.3); Q.p("baum", xe + 185, ye + 10, .62, None, anchor="foot"); Q.p("haus", xe + 20, ye - 20, .58, None, anchor="foot"); Q.figur("junge_shock" if u >= 1. or t > merk and t < an + .4 else "junge_cheer", xe - 165, ye + 28, .74)
            if da_: leuchten(Q, [[p(lerp(u, 1, i / 8)) for i in range(9)]], (255, 220, 120), 46, .55); leuchten(Q, [[p(lerp(u, 1, i / 8)) for i in range(9)]], (255, 246, 210), 16, .8)
            if da_ and u > 0: x, y = p(u); photon(Q, x, y, 44, "sad"); Q.tag("letztes Licht", x + 10, y - 105, 42, "gold", erl + .12, merk - .3)
            fr = int(round(19 * aus)); Q.p("sonnenschalter", 70, 660, .50, None, frame=fr); Q.tag("AUS" if aus > .5 else "AN", 70, 925, 50, "rot" if aus > .5 else "gruen", B3 + .15)
            v = 499 * u; Q.count(f"{int(v) // 60}:{int(v) % 60:02d}", 1010, 450, 200, erl - .05, an - .3, "gold", maxw=520); Q.tag("Minuten später", 1010, 575, 44, "orange", ZE("gut", 2) - .1, an - .3)
            if u >= 1. and t < an: schleier(P, (3, 2, 12), .80 * ss(merk - .03, merk + .06, t)); Q.halo(xe + 22, ye - 95, 120, (255, 190, 90), .8); Q.blase("Hä?!", xe - 40, 690, 62, merk + .12, an, -1)
        # 6: das Fernrohr als Zeitmaschine
        Q = P.teil(B4, B5, "rechts", "links")
        if Q:
            fx, fy, s = 170, 850, .78; ox, oy = fx + 385 * s, fy - 205 * s; k = ss(jed + .1, jed + .7, t); ST_ = [("moon", 680, 660, 46, "Mond", "1,3 s", ZE("Blick") + .15), ("sun", 860, 455, 62, "Sonne", "8 min", all_ + .05), ("stern_blau", 1060, 775, 40, "Sirius", "8,6 Jahre", und2 + .02), ("galaxie", 1215, 465, 160, "Andromeda", "2,5 Mio. Jahre", ZE("noch") + .02)]
            if k > 0:
                pt = np.array([Q.xy(*q)[:2] for q in ((ox - 14, oy - 40), (ox + 26, oy + 62), (lerp(ox, 2000, k), lerp(oy, 1010, k)), (lerp(ox, 1750, k), lerp(oy, 60, k)))]); ov = np.zeros((S3.H // 4, S3.W // 4, 3), np.uint8); cv2.fillPoly(ov, [np.int32(pt / 4 * 16)], (235, 190, 120), cv2.LINE_AA, 4); ov = cv2.GaussianBlur(ov, (0, 0), 7); cv2.add(P.img, cv2.resize(cv2.convertScaleAbs(ov, alpha=.26 + .04 * sn(t * 5)), (S3.W, S3.H), interpolation=cv2.INTER_LINEAR), P.img)
                for i in range(26): v = 1 - (t * .62 + i * .618) % 1; w_ = ((i * .37) % 1 - .5); Q.halo(ox + 1500 * v, oy - 170 * v + w_ * 640 * v, 34, (200, 236, 255), .8 * v)
            for i, (n, x, y, r, nm, al_, a0) in enumerate(ST_):
                e = back((t - a0) / .45, 1.7)
                if t < a0: continue
                y += 11 * sn(t * 2.6 + i * 1.7); e *= 1 + .05 * sn(t * 4 + i)
                if n == "galaxie": Q.halo(x, y, 200, (170, 170, 255), .5); Q.galaxie("galaxie_andromeda", x, y, r * e, 62, 24, 10)
                elif n == "moon": Q.halo(x, y, 110, (200, 210, 255), .7); Q.planet(n, x, y, r * e, lon=0, lat=4, sun=(-30, 10))
                else: Q.sonne(x, y, max(2, r * e), n)
                yy = y + (r if n != "galaxie" else 92); Q.label(nm, x, yy + 36, 38, (236, 240, 255), a0 + .05); Q.tag(al_ + " alt", x, yy + 108, 42, "gold", a0 + .12)
            Q.tag("So alt ist das Licht:", 520, 420, 44, "dunkel", ZE("Blick") + .1); Q.p("zeitfernrohr", fx, fy, s, None, frame=int(t * 34) % 30); Q.word("ZURÜCK", 780, 1010, 170, zur - .1, und2 - .12, "blau", .02, "pop", maxw=700); 
            for i in range(3): e = t - zur - i * .10; 0 < e < 1.0 and leuchten(Q, [[(330 - i * 50 - 60 * e + 34, 960), (330 - i * 50 - 60 * e, 1010), (330 - i * 50 - 60 * e + 34, 1060)]], (110, 190, 255), 13, 1 - e)
            Q.p("fragezeichen", 1400, 830, .46 * (1 + .06 * sn(t * 5)), alsd, None, rot=8 * sn(t * 3)); Q.p("fragezeichen", 1265, 950, .34, alsd + .3, None, rot=-8 * sn(t * 3.4))
        # 7: Blick durchs Fernrohr, die Zeit laeuft rueckwaerts
        Q = P.teil(B5, None, "zoom", None)
        if Q:
            x, y, R = 960, 690, 330; X, Y, z = Q.xy(x, y); alt = P.img.copy(); P.img[:] = (34, 10, 14); Q.nebel("nebel_rosa", x - 60, y + 60, 420, .35); Q.galaxie("galaxie_andromeda", x, y - 10, 330, 60, 26, -14); r_ = np.random.default_rng(3)
            for i in range(40): Q.halo(x + r_.uniform(-330, 330), y + r_.uniform(-330, 330), r_.uniform(6, 16), (230, 236, 255), .5 + .4 * sn(t * 4 + i))
            m = np.zeros(P.img.shape[:2], np.uint8); cv2.circle(m, (int(X * 16), int(Y * 16)), int(R * z * 16), 255, -1, cv2.LINE_AA, 4); m3 = cv2.merge([m] * 3); P.img[:] = cv2.add(cv2.multiply(P.img, m3, scale=1 / 255), cv2.multiply(alt, cv2.bitwise_not(m3), scale=1 / 255))
            for c, b, q in (((26, 74, 196), 50, 22), ((52, 132, 255), 34, 22), ((190, 220, 255), 5, 38)): cv2.circle(P.img, (int(X * 16), int(Y * 16)), int((R + q) * z * 16), c, int(b * z), cv2.LINE_AA, 4)
            leuchten(Q, [[(x + (R - 22) * cs(b), y + (R - 22) * sn(b)), (x + (R - 52) * cs(b), y + (R - 52) * sn(b))] for b in [i * pi / 6 for i in range(12)]], (255, 230, 170), 8, .8); [leuchten(Q, [[(x, y), (x + L_ * cs(-pi / 2 - v), y + L_ * sn(-pi / 2 - v))]], c, th, .85) for L_, v, c, th in ((230, (t - B5) * 7, (255, 200, 110), 12), (150, (t - B5) * .9, (255, 150, 90), 16))]
            Q.tag("2,5 Mio. Jahre alt", x, y + R + 70, 54, "gold", ZE("Vergangenheit") - .6); Q.burst(x, y, ZE("Vergangenheit"), 26, "star", 620, .9, 8, size=.7)
        oxi()
        if LAND[0] and B1 - .3 < t < B2:      # das Lichtteilchen landet auf Oxis Gesicht (vor der Kapsel)
            Q, u, sx_, sy_ = LAND[0]; pt = lambda q: (lerp(sx_ - 90, OGX, q), lerp(sy_ + 50, OGY, q) - 150 * sn(pi * q))
            if u < 1: x, y = pt(u); P.trail([pt(max(0, u - .3 + .03 * i)) for i in range(11)], (120, 214, 255), 30, .9); photon(Q, x, y, 46, "happy")
            e = t - geh
            if e > 0: Q.halo(OGX, OGY, 560, (255, 226, 130), .34 * math.exp(-e * 2.2) + .14); Q.burst(OGX, OGY, geh, 34, "spark", 760, .9, 6)
        LAND[0] = None
    LAND = [None]; OGX, OGY = 300, 770

    # ================================================= 4 Stunden
    weiter, dv, jup, vorb = RI("weiter"), RI("Dreiviertelstunde"), RI("Jupiter"), RI("vorbei"); achtz, sat, ring, juno, cass, fuenf, siebn, jahre, du2, fm, lang = RI("80"), RI("Saturn"), RI("Ringen"), RI("Juno"), RI("Cassini"), RI("5"), RI("7"), RI("Jahre"), RI("Du", 3), RI("Fussballmatch"), RI("lang"); vier, nep, aeus, plan_ = RI("4"), RI("Neptun"), RI("äussersten"), RI("Planeten")
    C1 = weiter + .62; C2 = RI[1] - .12; C3 = juno + .06; C4 = du2 - .10; C5 = RI[2] - .12; C6 = RI[3] - .22; CI = sat + .55
    def riesen(P, t, oxi):
        P.kapitel(RI.a + .18, "4 STUNDEN", C1 - RI.a - .62)
        # 1: Jupiter waechst und zieht ganz nah vorbei
        if C1 - .3 < t < C2 + .02:
            k = (t - C1 + .3) / (C2 - C1 + .32); q = ss(0, 1, k); b = rad(lerp(-150, -76, ein(k, 1.5))); r = lerp(15., 2.05, eout(k, 1.7)); flug(P, "jupiter", (r * cs(b), r * sn(b), .32), (-.95 * q * sn(b) * -1, .95 * q * cs(b) * -1, .02), 40, 3 * q, (-128, 8), min(1, k * 6) * (1 - ss(C2 - .22, C2, t)), 1.0)
            Q = P.teil(C1, C2, "weich", "links")
            if Q: Q.word("JUPITER", 330, 440, 210, jup - .12, None, "gold", .02, "pop", maxw=900); Q.tag("rund 45 Minuten", 330, 600, 52, "orange", dv - .05); re = 1483 / math.sqrt(max(.5, r * r - 1)) / 11.2; ke = ss(jup - .25, jup + .15, t); Q.halo(330, 780, 2.6 * re, (90, 160, 255), .8 * ke); ke > .05 and Q.planet("earth", 330, 780, re * ke, lon=t * 20, lat=16, sun=(-50, 12)); Q.label("Erde im Vergleich", 330, 780 + re + 40, 38, (222, 232, 255), jup)
        # 2: Flug ueber die Ringe von Saturn, dann mitten durch
        if C2 - .02 < t < C3:
            K_ = [(-6.4, -5.2, 1.7, 0., 0., 0., 40, 0), (-2.9, -2.9, .50, .5, .7, 0., 46, 5), (-1.95, -1.35, .17, .7, 1.2, .02, 56, 10), (-1.88, -.55, .055, .2, 2.0, .08, 60, 7), (-1.72, .25, .035, .4, 2.6, .10, 62, 2)]; TK = [C2 - .1, sat - .25, sat + .75, ring + .35, C3]; i = max(0, min(3, sum(q <= t for q in TK) - 1)); u = cl((t - TK[i]) / (TK[i + 1] - TK[i])); kr = lambda a, b, c, d, u: .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3); G_ = [K_[max(0, min(4, i + q))] for q in (-1, 0, 1, 2)]; v = [kr(*[g[j] for g in G_], u) for j in range(8)]
            flug(P, "saturn", tuple(v[:3]), tuple(v[3:6]), v[6], v[7], (-70, 14), min(1, (t - C2 + .02) / .22) * (1 - ss(C3 - .16, C3, t)), 1.05); r = np.random.default_rng(12)
            for i in range(34):      # Eisbrocken der Ringe sausen vorbei
                a0 = lerp(CI, C3 - .1, i / 34); L_ = r.uniform(.55, .85); b, s, ph, w_ = r.uniform(-.25, 1.15) * pi, r.uniform(.5, 1.5), r.uniform(0, 1), r.uniform(-90, 90); e = (t - a0) / L_
                if 0 < e < 1: d = 1 / (1.06 - e); q = (d - .94) * 95; x, y = 620 + q * cs(b) * 1.5, 800 + q * sn(b) * .75; sc = .045 * d * s; sc < 2.6 and P.p("ringeis", x, y, sc, None, rot=w_ * e, phase=ph, sh=0, a=min(1, e * 6), d=0)
            Q = P.teil(C2, C3, "weich", "oben")
            if Q: Q.word("SATURN", 760, 420, 200, sat - .12, ring - .15, "gold", .02, "pop", maxw=900); Q.tag("rund 80 Minuten", 760, 575, 52, "orange", RI("Minuten") - .05, ring - .1); Q.tag("Ringe aus Eis und Gestein", 760, 420, 52, "blau", ring + .0)
        # 3: Juno 5 Jahre, Cassini 7 Jahre: jedes Jahr eine Torte
        Q = P.teil(C3 + .2, C4, "rechts", "oben")
        if Q:
            ex, x5, x7 = -270, 860, 1290; Q.halo(ex, 700, 300, (90, 160, 255), .6)
            for nm, y, xz, n, t0_, t1_, pl, R, col, sc, ro in (("juno", 545, x5, 5, juno, fuenf + .12, "jupiter", 124, (255, 170, 90), .30, 0), ("cassini", 900, x7, 7, cass, siebn + .16, "saturn", 82, (255, 220, 150), .29, -42)):
                q = ss(t0_ - .1, t1_, t); xa = -140; xe = xz - (170 if pl == "jupiter" else 190); xp = lerp(xa, xe, q); f = lambda x: y - 60 * sn(pi * cl((x - xa) / (xe - xa))); leuchten(Q, [[(xa + (xe - xa) * i / 40, f(xa + (xe - xa) * i / 40) + 40) for i in range(41)]], (110, 110, 190), 6, .7); q > .01 and leuchten(Q, [[(xa + (xp - xa) * i / 30, f(xa + (xp - xa) * i / 30) + 40) for i in range(31)]], col, 9, .9)
                Q.halo(xz, y, R * 2.2, col, .45); Q.planet(pl, xz, y, R, lon=t * 14, lat=10, sun=(-46, 14))
                for i in range(n):
                    xi = lerp(xa, xe, (i + .55) / n); a0 = t0_ - .1 + (t1_ - t0_ + .1) * (.5 - math.sin(math.asin(1 - 2 * (i + .55) / n) / 3)); Q.p("torte", xi, f(xi) + 96, .20 if n == 5 else .175, a0, None, sh=.3); Q.label(str(i + 1), xi, f(xi) + 190, 38, (255, 236, 200), a0 + .05)
                Q.p(nm, xp, f(xp) + 22 + 5 * sn(t * 3 + y), sc * (1 + .25 * math.exp(-max(0, t - t0_) * 5) * (t > t0_)), None, rot=ro + 4 * sn(t * 2), sh=.3)
            Q.planet("earth", ex, 720, 104, lon=t * 14, lat=18, sun=(-38, 22), glow=(90, 160, 255)); Q.tag("Juno", 210, 400, 48, "blau", juno - .05); Q.tag("Cassini", 20, 800, 48, "blau", cass - .05); Q.word("5 JAHRE", 1235, 520, 130, fuenf - .1, None, "gold", .02, "pop", maxw=420); Q.word("7 JAHRE", 1300, 1080, 130, siebn - .1, None, "gold", .02, "pop", maxw=340)
        # 4: nicht einmal ein Fussballmatch
        Q = P.teil(C4, C5, "unten", "rechts")
        if Q:
            ks = .80; gx, gy = 620, 850; Q.halo(gx, 760, 900, (90, 150, 255), .45); Q.planet("saturn", -225, 660, 74, lon=t * 10, lat=14, sun=(-40, 16)); Q.p("sternenstadion", gx, gy, ks, None, sh=.3); b0 = fm - .05; u = cl((t - b0) / .55); bx, by = lerp(gx - 60, gx + 625, u), lerp(1000, 900, u) - 250 * sn(pi * u); 
            for q in (-1, 1): Q.halo(gx + q * 640, 445, 330, (255, 244, 200), .5 + .1 * sn(t * 9 + q))
            if t > b0: P.trail([Q.fixed.xy(0, 0) and (lerp(gx - 60, gx + 625, max(0, u - .3 + .03 * i)), lerp(1000, 900, max(0, u - .3 + .03 * i)) - 250 * sn(pi * max(0, u - .3 + .03 * i))) for i in range(11)], (255, 255, 255), 14, .7 * (1 - ss(.9, 1, u)))
            Q.p("fussball", bx, by - 60 * abs(sn((t - C4) * 6)) * (t < b0), .13, None, rot=(t - b0) * 620 if t > b0 else 0); Q.burst(gx + 600, 860, b0 + .55, 60, "confetti", 620, 1.4, 5, g=260)
            v = int(90 * cl((t - C4 - .1) / (lang + .25 - C4 - .1))); Q.p("anzeigetafel", gx, 478, .56, C4 + .02, None, inn="drop"); Q.count(f"{v}:00", gx, 485, 150, C4 + .3, None, "gold", maxw=460); Q.tag("Ein Spiel: 90 Minuten", gx, 1112, 46, "dunkel", RI("einmal") - .1); Q.tag("Licht: 80 Min.", -215, 775, 50, "orange", C4 + .15); Q.blase("Tor!", 1290, 640, 62, b0 + .58, None, -1)
        # 5: Neptun, der aeusserste Planet; weit hinten die Sonne mit allen Bahnen
        Q = P.teil(C5, None, "zoom", None)
        if Q:
            weg = ein((t - C6) / 2.6, 1.6); k = eout((t - C5) / (nep - C5 + .3), 1.6); nx, ny, R = lerp(700, 1080, k), lerp(640, 720, k), lerp(16, 318, k); sx_, sy_ = 60, 690; kb = ss(aeus - .35, plan_ + .1, t)
            if kb > 0:
                NR = math.hypot(nx - sx_, (ny - sy_) / .30)
                for i, ae in enumerate((.39, .72, 1., 1.52, 5.2, 9.58, 19.2, 30.1)): kk = ss(aeus - .35 + i * .06, aeus + .15 + i * .06, t); rr = NR * ae / 30.1; leuchten(Q, [[(sx_ + rr * cs(b), sy_ + rr * .30 * sn(b)) for b in np.linspace(-1.2, -1.2 + 2 * pi * kk, 100)]], (110, 190, 255) if i == 7 else (120, 120, 200), 9 if i == 7 else 5, .95 if i == 7 else .6)
            Q.halo(sx_, sy_, 150 + 12 * sn(t * 5), (255, 236, 190), .95); Q.halo(sx_, sy_, 34, (255, 255, 250), 1.); Q.label("Sonne", sx_, sy_ - 74, 40, (255, 240, 214), aeus - .2, C6)
            for i in range(9): v = (t * .55 + i / 9) % 1; Q.halo(lerp(sx_ + 40, nx - R, v), lerp(sy_, ny, v) + 10 * sn(i * 2.4), 40, (255, 236, 170), .95 * sn(v * pi))      # Sonnenlicht unterwegs zu Neptun
            Q.halo(nx, ny, R * 1.9, (70, 130, 255), .55); Q.planet("neptune", nx, ny, R, lon=t * 9, lat=10, sun=(-46, 10)); R > 200 and Q.eyes(nx, ny, R, "happy" if t < C6 or t > C6 + 1.6 else "wow", t, (-.4, .2), ss(200, 290, R))
            Q.word("NEPTUN", 470, 420, 220, nep - .12, C6 - .05, "blau", .02, "pop", maxw=900) if False else Q.word("NEPTUN", 500, 420, 200, nep - .12, C6 - .05, "cream", .02, "pop", maxw=900); Q.tag("4 Stunden 10 Minuten", 470, 990, 52, "orange", vier - .05, C6 - .1)
            if t > C6 - .1:      # Saturn bleibt zurueck und winkt mit den Ringen
                e = t - C6 + .1; g = back(e / .5, 1.5); xs, ys, rs = lerp(625, 670, weg), lerp(520, 440, weg), 105 * g * (1 - .6 * weg); Q.halo(xs, ys, rs * 2.6, (255, 210, 130), .5); Q.planet("saturn", xs, ys, max(2, rs), lon=t * 9, lat=16, sun=(-40, 16)); Q.eyes(xs, ys + 0, rs * .98, "sad", t, (-.6, .4)); Q.blase("Tschüss!", xs + 60 + rs * .8, ys - rs - 50, 46, RI("Ringe", 2) - .3, None, -1)
        oxi()

    # ------------------------------------------------ Uhr und Oxi
    def uhr(t):
        if t < drei: return mmss(lerp(7.5, 180, ss(uhr_ - .1, drei - .1, t)))if t > uhr_ - .1 else "7,5 s"
        if t < A2: return "3 bis 22 min"
        if t < sek - .05: return None
        if t < B2: return "8 min 19 s"
        if t < RI.a + .1: return None      # Zeitmaschine: die Uhr ruht
        if t < C2: return f"{lerp(8.3, 45, ss(C1 - .2, dv, t)):.0f} min"
        if t < C5: v = lerp(45, 80, ss(C2, RI("Minuten"), t)); return f"{int(v) // 60} h {int(v) % 60:02d} min" if v >= 60 else f"{v:.0f} min"
        v = lerp(80, 250, ss(C5, vier + .1, t)); return f"{int(v) // 60} h {int(v) % 60:02d} min"
    plan = [(0, "links", "wave", "joy", dict(zu=(540, 640))), (nie - .05, None, "shock", "wow", dict(zu=(600, 740))), (darum, "klein_links", "think", "think", dict(zu=(590, 740))), (uhr_, None, "point", "joy", dict(zu=(590, 740))), (wie, None, "shrug", "happy", dict(zu=(600, 640))),
            (A1 - .05, "klein_rechts", "sideL", "happy", dict(zu=(900, 735))), (zwz, None, "shock", "wow", dict(zu=(100, 735))), (jen, None, "think", "think", dict(zu=(440, 735))), (steht - .3, None, "shrug", "happy", dict(zu=(1000, 700))),
            (A2 - .05, (1325, 1140, .34), "up", "happy", dict(zu=(780, 500))), (per + .1, None, "hug", "joy", dict(zu=(780, 900))), (sieb - .1, None, "shock", "wow", dict(zu=(900, 430))), (mon + .3, None, "thumbs", "joy", dict(zu=(900, 700))),
            (A3 - .34, (-60, 865, .31), "fly", "happy", dict(zu=(900, 740))), (SO("Minuten", 2), None, "fly", "joy", dict(zu=(1100, 740))), (sek + .1, None, "shock", "wow", dict(zu=(1300, 740))), (sonW, None, "hold", "wow", dict(zu=(1300, 740))),
            (ZE.a, "links", "side", "happy", dict(zu=(540, 700))), (verr - .1, None, "shock", "wow", dict(zu=(540, 640))), (B0 - .02, (60, 1010, .24), "fly", "happy", dict(zu=(500, 735))), (licht, (640, 1010, .24), "fly", "joy", dict(zu=(900, 735))), (unt - .2, (1010, 1010, .24), "up", "wow", dict(zu=(1290, 735))),
            (B1 - .1, (300, 1150, .62), "hold", "happy", dict(zu=(900, 480))), (geh - .02, None, "hug", "love", dict(zu=(700, 560))), (B2 - .05, (560, 1190, .24), "side", "think", dict(zu=(-200, 700))), (nie2, None, "shock", "wow", dict(zu=(-200, 700))), (nur, (1010, 1190, .24), "point", "think", dict(zu=(1300, 700))), (acht + .1, None, "shock", "wow", dict(zu=(1300, 700))),
            (B3 - .05, "klein_links", "side", "happy", dict(zu=(70, 660))), (erl - .22, None, "point", "joy", dict(zu=(70, 660))), (erl + .5, None, "think", "think", dict(zu=(900, 760))), (merk, None, "shock", "wow", dict(zu=(1200, 900))), (an - .16, None, "point", "joy", dict(zu=(70, 660))),
            (B4 - .02, (-215, 1140, .33), "hold", "think", dict(zu=(0, 880))), (zur, None, "shock", "wow", dict(zu=(700, 700))), (reicht, None, "point", "wow", dict(zu=(1200, 480))), (alsd, None, "think", "think", dict(zu=(1400, 700))),
            (ZE.z - .1, "links", "side", "joy", dict(zu=(540, 640))), (C1 - .1, (-190, 1150, .34), "side", "wow", dict(zu=(900, 700))), (jup, (-60, 1010, .27), "fly", "joy", dict(zu=(1100, 700))), (C2 - .05, (-140, 1120, .36), "fly", "happy", dict(zu=(600, 700))), (sat, None, "sideL", "happy", dict(zu=(-900, 700))), (ring + .02, (2100, 1010, .36), "fly", "happy", dict(zu=(2600, 700))),
            (C3 - .2, (-700, 1165, .27), None, None), (C3 + .15, (-250, 1165, .27), "think", "think", dict(zu=(400, 700))), (fuenf, None, "shock", "wow", dict(zu=(900, 600))), (C4 - .02, (-240, 1150, .34), "side", "joy", dict(zu=(600, 850))), (fm + .5, None, "up", "joy", dict(zu=(1200, 850), huepf=True)), (C5 - .05, (-220, 1140, .33), "fly", "happy", dict(zu=(700, 640))), (nep, None, "shock", "wow", dict(zu=(1080, 720))), (aeus, None, "point", "joy", dict(zu=(700, 700))),
            (RI[3] - .28, "gross_links", "talk", "sad", dict(huepf=True, zu=(660, 520))), (RI("Ringe", 2), None, "hug", "sad", dict(zu=(660, 460))), (T - .52, "links", "wave", "sad", dict(zu=(640, 560)))]
    O = oxi_plan(V, plan, start="da"); O["pos"] = sorted(O["pos"] + [(SO("8") - .05, (640, 865, .31), sek - SO("8"), "io")], key=lambda q: q[0])      # die Kapsel fliegt genau mit der Zahl
    O["pos"] = [(p[0], p[1], .002) if p[1][0] < -540 else p for p in O["pos"]]      # Sprung ausserhalb des Bildes ohne Fahrt
    return dict(
        mood="upbeat", counter=None, uhr=uhr, theme=dict(sonne="deep", zeit="dusk", riesen="cold"), trans=dict(zeit="left", riesen="left"),
        scenes=dict(sonne=sonne, zeit=zeit, riesen=riesen), kapsel=[(0, T + 1)],
        cam=[(0, (0, 0, 1.0)), (uhr_, (0, 0, 1.0)), (A1 - .3, (0, 0, 1.05), 1.4), (A1, (0, 0, 1.), .3), (A3 - .1, (0, 0, 1.)), (ZE.a - .2, (0, 0, 1.03), 4.5), (ZE.a + .1, (0, 0, 1.), .3), (B2 - .2, (0, 0, 1.)), (B3 - .3, (0, 0, 1.03), 4.), (B3, (0, 0, 1.), .3), (B4 + .3, (0, 0, 1.06), 5.8), (B5, (0, 0, 1.), .3), (C5 + .2, (0, 0, 1.05), 4.), (C6 - .1, (0, 0, 1.), .5)],
        shake=[(nie + .1, 14), (uhr_ + .3, 8), (per, 14), (verr, 12), (geh, 7), (nie2 + .08, 10), (erl, 14), (merk, 12), (ring + .1, 10), (fm, 8)], rumble=[(A2 - .2, per, 3), (sonW - .3, SO.z, 2.5), (jup - .4, C2, 5), (ring - .2, C3 - .1, 5)],
        blur=[(jup, C2 + .1), (los, los + .5)], warp=[(.05, .5), (SO("Minuten", 2) - .3, 1.4), (RI.a + .1, max(1.2, C1 - RI.a + .4)), (C5 - .2, 1.6), (C6 + .3, max(1.2, T - C6 - .3)), (T - .3, .5)], flash=[(uhr_ + .02, .25), (geh, .14), (erl, .22), (an + .02, .35), (C2 + .02, .22)],
        oxi=O, sfx=ton("lichtreise-k2", dazu=[(los, "whoosh", .45), (nie + .08, "impact", .42), (per, "impact", .45), (geh, "sparkle", .5), (erl, "hit", .5), (merk, "impact", .4), (an, "hit", .45), (jup - .1, "whoosh", .5), (CI + .1, "whoosh", .45), (fm, "hit", .4), (fm + .55, "sparkle", .4)]))
