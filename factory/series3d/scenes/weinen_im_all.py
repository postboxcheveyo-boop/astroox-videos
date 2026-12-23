"""weinen-im-all (STS-100, Chris Hadfield, 22.4.2001): wahre Geschichte im 3D-Look, 23.12.2026.
Zum Wiederverwenden: kopf() = grosser Kopf mit wachsender Traenenkugel (Bild 0..58), auge() = riesiges Auge fuellt das Bild (0 klar, 38 rot), rund() = runder Durchblick,
wabbel() = wabbelnde Wasserkugel, unscharf() = Blick durch Wasser, duese() = Gasstrahl, seife() / held() = Boesewicht und Traenen-Held."""
import math, cv2, numpy as np, bausteine, ablaeufe
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
sn, cs, pi = math.sin, math.cos, math.pi
_c = {}; SCHALT = .55

def _weich(name, f):     # Schultern laufen unten weich ins Dunkle aus, statt abgeschnitten zu sein
    k = (name, f)
    if k not in _c:
        im = prop(name)["spr"][f].m[0].astype(np.float32); n = im.shape[0]; g = 1 - np.clip((np.arange(n) - n * .84) / (n * .155), 0, 1) ** 1.4; _c[k] = S3.Spr(im * g[:, None, None], True)
    return _c[k]
def kopf(P, name, x, y, s, f, rot=0., a=1., tint=(1, 1, 1), sh=.3):     # Hadfields linkes Auge zuerst (Missionsbericht): alle Astronauten-Koepfe gespiegelt
    sx = -1 if name.startswith("wein_astro") else 1
    n = prop(name)["n"]; sp = _weich(name, int(f) % 20 if n == 20 else int(cl(f, 0, n - 2))); X, Y, z = P.xy(x, y)
    if sh: S = sp.shadow(); S3.blit(P.img, S, X + 16 * s * z, Y + 26 * s * z, s * z * 4, rot, sh * a)
    S3.blit(P.img, sp, X, Y, s * z, rot, a, sx=sx, tint=tint)
def wackel(t, f, b=.8): return f + b * sn(t * 5.2) + .4 * sn(t * 8.7)     # Kugel lebt auch, wenn sie nicht waechst
def tp(P, name, x, y, s, tint=(1, 1, 1), rot=0., a=1., sx=1., f=None):
    q = prop(name); X, Y, z = P.xy(x, y); S3.blit(P.img, q["spr"][(int(P.t * 30) if f is None else int(f)) % q["n"]], X, Y, s * z, rot, a, sx=sx, tint=tint)
def himmel(P, name, k=1.):
    if k < .01: return
    key = ("h", name)
    if key not in _c: a, b = (np.array(S3.THEMES[name][i][::-1], np.float32) for i in (0, 1)); g = np.linspace(0, 1, 1920)[:, None, None]; _c[key] = np.repeat((a * (1 - g) + b * g).astype(np.uint8), 1080, 1)
    cv2.addWeighted(_c[key], k, P.img, 1 - k, 0, P.img)
def _braun(im):     # Iris braun wie die dunklen Augen der Figur (Modell ist blau)
    h, w = im.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; B, R = im[..., 0], im[..., 2]; m = np.clip((B - R - 18) / 30, 0, 1) * (np.hypot(xx - w / 2, yy - h * .5) < w * .19); m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8)[..., None]
    im[..., :3] = im[..., :3] * (1 - m) + B[..., None] * np.array((.20, .40, .68), np.float32) * m
def auge(P, f, x=540, y=725, s=1.25, a=1.):
    X, Y, z = P.xy(x, y); f = int(cl(f, 0, 38)); k = ("auge", f)
    if k not in _c: im = prop("auge_makro")["spr"][f].m[0].astype(np.float32); n = im.shape[0]; _braun(im); _c[k] = S3.Spr(im * (1 - ss_(n * .70, n * .93, np.arange(n)))[:, None, None], True)
    S3.blit(P.img, _c[k], X, Y, s * z, 0, a)
def ss_(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def oben(P, k=.62):     # oben abdunkeln, damit die Schrift auf hellen Flaechen lesbar bleibt
    n = 470; g = (1 - k * (1 - ss_(250, n, np.arange(n)))); P.img[:n] = (P.img[:n] * g[:, None, None]).astype(np.uint8)
def rund(P, x, y, R, fn, rand=(255, 244, 232)):
    """runder Durchblick: fn(P) zeichnet frei, sichtbar bleibt nur der Kreis"""
    X, Y, z = P.xy(x, y); r = R * z
    if r < 6: return
    alt = P.img.copy(); fn(P); m = np.zeros(P.img.shape[:2], np.uint8); cv2.circle(m, (int(X * 8), int(Y * 8)), int(r * 8), 255, -1, cv2.LINE_AA, 3); m = (m / 255.)[..., None].astype(np.float32); P.img[:] = (P.img * m + alt * (1 - m)).astype(np.uint8)
    cv2.circle(P.img, (int(X * 8), int((Y + 9) * 8)), int((r + 7) * 8), (52, 26, 40), max(2, int(16 * z)), cv2.LINE_AA, 3); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int((r + 6) * 8), rand[::-1], max(2, int(14 * z)), cv2.LINE_AA, 3)
def wabbel(P, x, y, s, k=1., tint=(1, 1, 1), t0=0., a=1.):
    """wabbelnde Wasserkugel; k = Staerke"""
    w = .10 * k * sn((P.t - t0) * 9.5); P.halo(x, y, 330 * s, (90, 190, 255), .45); tp(P, "wasserkugel", x, y, s * (1 - w * .5), tint, 6 * sn(P.t * 2.3), a, 1 + w)
def unscharf(P, k, zeit=1.):
    """Blick durch Wasser: k 0 klar .. 1 blind (verschwommen, verzerrt, blaue Raender)"""
    if k < .02: return
    H, W = P.img.shape[:2]; h, w = H // 3, W // 3; q = cv2.resize(P.img, (w, h), interpolation=cv2.INTER_AREA); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); A = 15 * k; t = P.t * zeit
    A = np.float32(A); t = np.float32(t % 1000); q = cv2.remap(q, (xx + A * np.sin(yy / 31 + t * 3.1) + A * .6 * np.sin(xx / 23 - t * 2.3)).astype(np.float32), (yy + A * np.cos(xx / 27 + t * 2.7) + A * .5 * np.sin(yy / 19 + t * 1.9)).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); q = cv2.GaussianBlur(q, (0, 0), .4 + 15 * k ** 1.4)
    m = np.zeros((h, w), np.float32)
    for i, (cx, cy, r) in enumerate(((.24, .40, .30), (.78, .42, .30))): cv2.circle(m, (int((cx + .02 * sn(t * 1.7 + i)) * w), int((cy + .012 * cs(t * 2 + i)) * h)), int(r * w * (1.15 + .06 * sn(t * 3 + i))), 1., -1)
    m = cv2.GaussianBlur(m, (0, 0), 14)[..., None]; q = q * (1 - .42 * k) + np.array((255, 170, 70), np.float32) * (.16 + .26 * (1 - m)) * k; q = cv2.resize(np.clip(q, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_CUBIC); a = min(1, k * 4); cv2.addWeighted(q, a, P.img, 1 - a, 0, P.img)
def dunkel(P, k): k > .005 and cv2.convertScaleAbs(P.img, P.img, 1 - k)
def duese(P, x, y, grad, L, t0, breit=.20, n=26, col=(225, 240, 255), t1=99):
    """Gasstrahl: weisse Woelkchen schiessen weg und zerstreuen sich"""
    r = np.random.default_rng(int(abs(x)) + 3); g = math.radians(grad)
    for i in range(n):
        u = ((P.t - t0) * r.uniform(1.0, 1.5) + r.random()); w = g + breit * r.uniform(-1, 1); v = u % 1
        if P.t < t0 or (P.t - t0) < v / 1.6 or P.t - v / 1.4 > t1: continue
        d = L * eout(v, 2); P.halo(x + d * cs(w), y + d * sn(w), 36 + 150 * v, col, .62 * (1 - v) ** 1.1)
def seife(P, x, y, s, a=1., tint=(1, 1, 1), rot=0.): tp(P, "seife_boese", x, y, s, tint, rot + 4 * sn(P.t * 3), a, f=(P.t * 26) % 38)
def held(P, x, y, s, rot=0., flip=1, ph=0.): tp(P, "traene_held", x, y, s, (1, 1, 1), rot, 1., flip, f=((P.t + ph) * 28) % 38)
def durch(P, x, y, w, t0): P.strike(x, y, w, -28, t0); P.strike(x, y, w, 28, t0 + .09)

def direct(V):
    Z = worte(V); T = V.dur; HK, TR, OR, VE, KU, BL, WE, EN = (Z[k] for k in ("hook", "traene", "ort", "ventil", "kugel", "blind", "wende", "ende"))
    def erde(P, y, R, lon=-60, **k): P.planet("earth", 540, y, R, lon=lon + P.t * 1.6, lat=30, sun=(-36, 30), glow=(110, 170, 255), **k)

    # ------------------------------------------------ Hook: Maedchen in der Raumstation, Traene klebt; Astronaut sieht nichts; drei Schatten: wer rettet ihn?
    def hook(P, t, oxi):
        h = HK; t1, t2 = h[1] - .14, h("Was") - .10
        Q = P.teil(h.a, t1, None, "links")
        if Q:
            Q.planet("earth", 560, 400, 520, lon=20 + t * 3, lat=20, sun=(-36, 30)); Q.p("issmodul", 540, 778, 1.20, None, sh=0); f = track([(0, (3.,)), (.45, (12.,), 1.2), (h("fallen") - .1, (20.,), 1.0)], t)[0]; z = track([(0, (1.04,)), (h("fallen"), (1.20,), 1.4)], t)[0]
            y = 790 + 9 * sn(t * 1.9); kopf(Q, "wein_maedchen", 575, y, z, wackel(t, f, .7), 3 * sn(t * 1.3)); oben(P); Q.word("WEINEN IM ALL", 540, 275, 128, -.7, None, "gold", .02, shine=.45)
            fa = h("fallen") - .05; ni = h("nicht") - .06; bx, by = 575 - 92 * z, y + 20 * z
            Q.tag("fällt nicht!", 815, 1075, 66, "rot", ni, rot=-5); Q.burst(bx, by, ni, 22, "spark", 330, .6, 3, col=((255, 200, 110), (255, 245, 225)))
        Q = P.teil(t1, t2, "rechts", "oben")
        if Q:
            ra, si = h("raubten"), h("Sicht"); erde(Q, 1680, 760, -80); k = eout((t - t1) / 3.0, 2); f = track([(0, (6.,)), (t1 + .3, (20.,), .9), (ra - .15, (57.,), 1.5)], t)[0]; z = lerp(.80, 1.06, k)
            kopf(Q, "wein_astro", 560, 720 + 8 * sn(t * 2), z, wackel(t, f, .6), 5 * sn(t * 1.1)); Q.word("SICHT WEG!", 540, 262, 150, si - .1, None, "rot", .025); Q.burst(560, 690, si, 24, "spark", 480, .7, 4, col=((255, 200, 110), (255, 245, 225)))
        Q = P.teil(t2, None, "unten")
        if Q:
            Q.word("WER RETTET IHN?", 540, 290, 124, t2 - .05, None, "gold", .02)
            for i, (nm, x, s, fr) in enumerate((("abbruchknopf", 195, .37, 0), ("aerztin_idle", 540, .98, 5), ("traene_held", 885, .50, 4))): u = t - (t2 + .02 + .15 * i); schatten(Q, nm, x, 700, s, fr, u, i)
        oxi()
    def schatten(P, nm, x, y, s, fr, u, i, auf=0.):
        if u < 0: return
        k = back(u / .35, 1.8); P.halo(x, y, 260 * k, (150, 140, 255), .75); P.strahlen(x, y, 250 * k, (150, 140, 255), 10, .35); tp(P, nm, x, y, s * k, (.035, .02, .035), f=fr); auf < .5 and P.word("?", x, y - 270 + 8 * sn(P.t * 5 + i), 150, P.t - u + .12, None, "gold", 0, "pop")

    # ------------------------------------------------ Traene: Erde gegen All, Kugel waechst, Kaugummi, Oxi stupst
    def traene(P, t, oxi):
        h = TR; t1, t2 = h[1] - .14, h("Wie") - .12
        Q = P.teil(h.a, t1, None, "links")
        if Q:
            ku, al, bl, kl = h("kullert"), h("All"), h("bleibt"), h("kleben"); X = int(cl(Q.xy(540, 0)[0], 0, 1080)); X0 = int(cl(Q.xy(-4, 0)[0], 0, 1080)) if t < h.a + .5 else 0; re = ss(h("Im") - .25, h("Im") + .1, t); bild = P.img.copy(); himmel(Q, "tag", 1.); [tp(Q, "wolke", (i * 330 + t * 170) % 900 - 180, 560 + 70 * (i % 2) - 40 * (i == 2), .34 + .08 * (i % 2)) for i in range(3)]
            Q.p("boden_wiese", 262, 1150, .66, None, sh=0); kopf(Q, "wein_maedchen", 268, 760 + 14 * abs(sn(t * 6.5)), .60, 0, 6 * sn(t * 6.5))
            for i in range(8):     # Traenen kullern die Wange hinunter und fallen
                u = (t - ku + .95) / .80 - i * .50
                if 0 < u < 1: yy = 770 + 80 * min(u, .45) / .45 + 330 * max(0, (u - .45) / .55) ** 2; Q.p("tropfen", 206 - 14 * sn(min(u, .45) * 3), yy, .12 + .05 * min(1, u * 3), sh=0); 
                if 1 <= u < 1.4: Q.burst(196, 1130, ku - .95 + .80 * (1 + i * .50), 14, "spark", 90, .35, i, col=((255, 210, 140), (255, 240, 220)))
            Q.pfeil(62, 660, 62, 660 + 270 * eout((t - ku) / .6), 18, (60, 150, 255), 1.) if t > ku else None; P.img[:, X:] = bild[:, X:]; P.img[:, :X0] = bild[:, :X0]; f = 1 + 11 * ss(al, kl, t) + 2 * ss(kl, t1, t)
            kopf(Q, "wein_maedchen", 812, 750 + 34 * sn(t * 2.6), .60, wackel(t, f, .6) if t > al else 0, 11 * sn(t * 2.2)); cv2.line(P.img, (X, 0), (X, 1920), (255, 255, 255), 12); Q.tag("Erde", 270, 400, 64, "gruen", h.a + .05); Q.tag("Weltall", 812, 400, 64, "lila", h.a + .15); Q.tag("klebt!", 880, 1080, 60, "blau", kl - .1, rot=-5); [Q.halo(560 + (i * 173) % 520, 520 + (i * 211 + t * 30) % 600, 14, (160, 230, 255), .8) for i in range(9)]; Q.halo(757, 772, 150 * re, (110, 200, 255), .5 * ss(bl, bl + .3, t))
        Q = P.teil(t1, t2, "rechts", "links")
        if Q:
            wa, kg, ws = h("wächst"), h("Kugel"), h("Wasser"); f = track([(0, (5.,)), (wa - .1, (13.,), .6), (kg - .05, (20.,), .7)], t)[0]; z = track([(0, (1.35,)), (wa, (1.75,), 1.8)], t)[0]; x, y = 540 + 92 * z * .75, 690; Q.halo(500, 690, 640, (60, 170, 220), .4); kopf(Q, "wein_maedchen", x, y, z, wackel(t, f, .9), 2 * sn(t * 1.5))
            for i in range(5):     # neue Traenen stroemen in die Kugel
                u = ((t - t1) * 1.5 + i * .21) % 1; w = 2.2 + i * 1.05; r = 430 * (1 - u) + 60; Q.p("tropfen", x - 88 * z + r * cs(w), y + 14 * z + r * .8 * sn(w), .13 * min(1, u * 5), rot=math.degrees(w) + 90, sh=0, a=1 - ss(.85, 1, u))
            Q.tag("Kugel aus Wasser", 540, 300, 68, "blau", kg - .12)
        Q = P.teil(t2, h[2] - .22, "rechts", "oben")
        if Q:
            ka, au = h("Kaugummiballon"), h("Auge"); pl = au + .30; k = cl((t - ka + .25) / (au - ka + .35)); Q.halo(270, 760, 380, (255, 110, 180), .35); Q.halo(810, 760, 380, (80, 180, 255), .35); f = 38 * k if t < pl else 0
            kopf(Q, "gum_junge", 268, 770, .66, f, -3 + 3 * sn(t * 2)); kopf(Q, "wein_maedchen", 815, 770, .66, wackel(t, 5 + 15 * k, .7), 3 * sn(t * 1.6)); Q.word("=", 540, 760, 210, ka - .1, None, "cream", 0, "pop"); Q.burst(300, 900, pl, 34, "spark", 360, .7, 5, col=((170, 100, 255), (210, 170, 255))); Q.tag("Kaugummi", 268, 400, 62, "rot", ka - .05); Q.tag("Träne", 815, 400, 62, "blau", au - .1)
        Q = P.teil(h[2] - .22, None, "unten")
        if Q:
            st_ = h("wabbelt"); e = t - st_; k = .55 + 1.5 * math.exp(-max(0, e) * 1.5) * (e > 0); wabbel(Q, 320, 640, 1.02, k, t0=st_); [Q.p("tropfen", 320 + (330 + 60 * i % 90) * cs(i * 1.9 + t * .5), 640 + 330 * sn(i * 1.9 + t * .5), .10 + .03 * (i % 3), rot=i * 60 + t * 40, sh=0) for i in range(6)]; Q.burst(520, 690, st_, 20, "spark", 330, .6, 9, col=((255, 200, 110), (255, 245, 225))); Q.word("WABBEL", 540, 290, 170, st_ - .05, None, "eis", .04, "pop", wave=22)
        oxi()

    # ------------------------------------------------ Ort: Roboterarm entfaltet sich, Auge brennt, Shampoo, Reiben geht nicht
    def ort_(P, t, oxi):
        h = OR; t1, t2, t3, t4 = h[1] - .14, h("Vermutlich") - .12, h[2] - .14, h("Nur") - .12
        Q = P.teil(h.a, t1, None, "links")
        if Q:
            ba, ro, ra = h("baut"), h("Roboterarm"), h("Raumstation"); z = lerp(1., 1.07, ss(h.a, t1, t)); erde(Q, 1830, 880, -90); ix, iy = 430, 850 + 7 * sn(t * 1.2); Q.p("iss", ix, iy, 1.24 * z, None, sh=0, fps=8, frame=0); s = .47; f = 38 * ss(ba - .1, ra + .1, t)
            Q.p("roboterarm", ix + 12 + 500 * s, iy - 75 - 517 * s, s, h.a + .02, None, sh=.25, frame=f); Q.p("ev1_float", 850 + 8 * sn(t * 1.6), 800 + 10 * sn(t * 2), .74, h("Chris") - .25, None, sh=.25, rot=-8 + 6 * sn(t * 1.2))
            Q.trail([(ix + 60, iy + 20), (ix + 150, iy + 130), (720, iy + 120), (820, 860 + 10 * sn(t * 2))], (150, 210, 255), 7, .8 * ss(h("Chris"), h("Chris") + .3, t)); Q.word("APRIL 2001", 540, 275, 150, h("April") - .1, None, "gold", .02); Q.tag("Chris Hadfield", 800, 1060, 50, "orange", h("Hadfield") - .15); Q.tag("Roboterarm", 235, 480, 54, "blau", ro + .1, rot=-3); Q.burst(870, 500, ra + .1, 18, "spark", 240, .6, 5)
        Q = P.teil(t1, t2, "rechts", "links")
        if Q:
            br = h("brennt"); tf = br - .16; f = track([(0, (0.,)), (tf + .02, (36.,), .9, "out")], t)[0]; auge(Q, f + (1.6 * sn(t * 19) if t > br + .5 else 0), s=1.28 + .06 * ss(t1, t2, t)); e = t - tf
            if e < 0: u = cl(1 + e / .42); tp(Q, "tropfen", 560, 770 - 840 * (1 - u) ** 1.3, .46, (.35, 1.25, .75), 180 * 0, f=0)
            Q.burst(560, 780, tf, 40, "spark", 560, .8, 3, col=((60, 230, 150), (200, 255, 225))); oben(P, .5 * ss(t1 - .1, t1 + .3, t) * (1 - ss(t2 - .35, t2 - .02, t))); Q.word("BRENNT!", 540, 225, 170, br - .02, None, "weiss", .02); [Q.halo(330 + 105 * i, 690 - 80 * ((t * 1.6 + i * .3) % 1), 60 * (1 - (t * 1.6 + i * .3) % 1), (255, 90, 40), .5) for i in range(5) if t > br]
        Q = P.teil(t2, t3, "rechts", "unten")
        if Q:
            pu, sc = h("Putzmittel"), h("Helmscheibe"); hx, hy = 540, 740; Q.halo(hx, hy, 620, (120, 230, 120), .3); kopf(Q, "wein_astro_brennt", hx, hy, 1.22, (t * 20) % 20); ex, ey = hx + 128, hy - 62
            for i, (dx, dy, r) in enumerate(((-120, -265, .10), (40, -285, .13), (175, -240, .11), (-235, -150, .09), (-60, -225, .07), (262, -110, .08), (110, -210, .07))):      # Schlieren und Tropfen innen an der Scheibe
                q = back((t - t2 - .10 - .07 * i) / .3); yy = 26 * max(0, t - t2 - .4) * (1 + .5 * (i % 3)); q > 0 and (Q.trail([(hx + dx, hy + dy + yy * k) for k in (0, .5, 1)], (120, 235, 150), 9, .35), tp(Q, "wasserkugel", hx + dx, hy + dy + yy, r * q, (.35, 1.25, .70)))
            u = ein((t - sc + .05) / .50, 2); bx, by = lerp(hx - 95, ex, u), lerp(hy - 190, ey, u) - 60 * sn(pi * u); t > pu - .15 and seife(Q, bx, by, lerp(.34, .13, u) * back((t - pu + .15) / .35) * (1 - ss(.95, 1, u)), rot=-200 * u * (1 - u)); Q.burst(ex, ey, sc + .45, 22, "spark", 280, .5, 8, col=((60, 230, 150), (200, 255, 225))); Q.tag("Putzmittel", 540, 290, 66, "gruen", pu - .1, rot=-3)
        Q = P.teil(t3, t4, "oben", "links")
        if Q:
            sh_ = h("Shampoo"); himmel(Q, "tag", .85 * ss(t3 - .30, t3 + .10, t) * (1 - ss(t4 - .34, t4 - .02, t))); Q.p("dusch_mann", 560, 730, .84, None, frame=(t * 24) % 38, sh=.2); Q.p("badewanne", 560, 1085, 1.30, None, sh=.3, frame=0); Q.p("shampoo", 185, 640, .78, sh_ - .1, inn="drop", rot=-10 + 5 * sn(t * 3))
            for i in range(9): u = (t * .5 + i * .137) % 1; tp(Q, "wasserkugel", 180 + 105 * i + 26 * sn(t * 2 + i), 1000 - 720 * u, .045 + .022 * (i % 3), (1.3, 1.3, 1.3), a=.8 * sn(pi * u))
            Q.word("SHAMPOO!", 540, 262, 150, sh_ - .1, None, "gold", .02)
        Q = P.teil(t4, None, "rechts")
        if Q:
            re, ge = h("Reiben"), h("geht"); d = .36; f0 = (t - re) / d * 10 if t > re - .18 else -5; Q.halo(540, 700, 640, (255, 120, 110), .3); e = ((t - re) % d) if t > re else 9; n = int((t - re) / d) if t > re else -1; Q.p("astro_klopft", 540 + 7 * sn(t * 80) * math.exp(-e * 14), 745, 1.0, None, frame=f0 % 20, sh=.35, flip=True); kx, ky = 540 + 160, 600
            for i in range(5): Q.burst(kx, ky, re + d * i, 18, "spark", 330, .4, 20 + i, col=((255, 220, 140), (255, 250, 235)))
            if n >= 0: q = e / d; [Q.trail([(kx + (60 + 190 * q) * (1 + .25 * j) * cs(a), ky + (60 + 190 * q) * (1 + .25 * j) * sn(a)) for a in np.linspace(0, 6.3, 30)], (255, 235, 200), 8, (1 - q) * .8) for j in range(2)]; Q.word("TOCK!", 885, 505 + 14 * n, 88 * (1 + .25 * math.exp(-e * 12)), re - .02, None, "weiss", 0, "pop", maxw=330)
            Q.word("REIBEN?", 540, 262, 150, h("Nur") - .05, ge - .15, "gold", .02); Q.word("GEHT NICHT!", 540, 262, 146, ge - .02, None, "rot", .02)
        oxi()

    # ------------------------------------------------ Ventil: Idee, Gas zischt, Auge brennt weiter
    def ventil(P, t, oxi):
        h = VE; t1, t2 = h[1] - .14, h("Doch") - .12
        Q = P.teil(h.a, t1, None, "oben")
        if Q:
            idee, ve, oe, dr, hi = h("Idee"), h("Ventil"), h("öffnen"), h("Dreck"), h("hinausblasen"); f = track([(0, (0,)), (oe - .25, (38,), .95)], t)[0]; vx, vy, s = track([(0, (745, 2300, .5)), (ve - .35, (745, 800, .53), .45, "back")], t)
            Q.p("gluehbirne", 540 - 270 * ss(ve - .4, ve, t), 700 - 210 * ss(ve - .4, ve, t), 1.05 - .55 * ss(ve - .4, ve, t), idee - .35, dr - .25, sh=.3); t < ve and Q.strahlen(540, 700, 430, (255, 210, 90), 12, .5); Q.word("IDEE 1", 540, 275, 150, h.a + .2, None, "gold", .02)
            vk = ss(ve - .35, ve + .05, t)
            if vk > .02: kopf(Q, "wein_astro_brennt", 235 - 500 * (1 - vk), 900, .56, (t * 20) % 20); ax, ay = 235 + 176, 900 - 60; vk > .9 and ([Q.trail([(ax, ay), (vx - 240, vy + q * 225)], (255, 235, 200), 8, .8) for q in (-1, 1)], Q.halo(ax, ay, 60, (255, 220, 120), .8))
            Q.p("ventil_gross", vx, vy, s, None, frame=f, sh=.4); t > oe + .55 and [duese(Q, vx + 175 * cs(a), vy + 175 * sn(a), math.degrees(a), 400, oe + .55, .25, 9) for a in (.4, 1.45, 2.6, 3.8, 5.0, 5.9)]; Q.tag("Ventil", vx - 75, 1075, 60, "orange", ve - .05); Q.burst(vx, vy, oe + .55, 26, "spark", 420, .6, 4)
            if t > dr - .3:      # so war es gedacht: der Dreck fliegt hinaus
                k = back((t - dr + .3) / .35, 1.5); Q.p("gedankenwolke", 285, 500, .42 * k, None, sh=.3); u = ein((t - hi - .05) / .6, 2); u < 1 and seife(Q, 275 + 260 * u, 505 - 90 * u, .20 * k * (1 - .5 * u), 1 - ss(.7, 1, u), rot=160 * u); t > hi - .15 and [Q.trail([(170 + 60 * j + 220 * ((t * 2.2 + i * .33) % 1), 465 + 40 * i) for j in range(3)], (255, 235, 210), 7, .7) for i in range(3)]
        Q = P.teil(t1, t2, "unten", "links")
        if Q:
            zi, al = h("zischt"), h("All"); e = max(0, t - zi); erde(Q, 1750, 800, -40); x, y = 420 - 70 * eout(e / 1.2), 730 + 8 * sn(t * 2); kopf(Q, "wein_astro_brennt", x, y, .92, (t * 20) % 20, -7 * eout(e / .8)); t > zi - .1 and (duese(Q, x + 330, y - 40, -14, 560, zi - .1, .20, 44), duese(Q, x + 330, y - 40, -14, 420, zi - .1, .08, 20)); Q.word("ZISCH!", 640, 275, 170, zi - .05, None, "eis", .03); Q.tag("Sauerstoff", 820, 450, 58, "blau", h("Sauerstoff") - .1, rot=-4)
            [Q.p("wasserkugel", x + 380 + 520 * ((e * 1.3 + i * .2) % 1), y - 60 - 150 * ((e * 1.3 + i * .2) % 1) + 50 * sn(i * 2.), .05 + .02 * (i % 2), sh=0, a=1 - (e * 1.3 + i * .2) % 1) for i in range(5) if e > .1]
        Q = P.teil(t2, None, "rechts")
        if Q: nochrot(Q, t, h)
        oxi()
    def nochrot(Q, t, h):      # Auge brennt weiter; geht ohne Schnitt in die naechste Szene ueber
        br, we = VE("brennt"), VE("weiter"); auge(Q, 35 + 2.4 * sn(t * 17), s=1.30); [Q.halo(300 + 120 * i, 680 - 90 * ((t * 1.6 + i * .3) % 1), 66 * (1 - (t * 1.6 + i * .3) % 1), (255, 90, 40), .5) for i in range(5)]
        oben(Q, .5 * ss(VE("Doch") - .2, VE("Doch") + .2, t) * (1 - ss(KU("Die") - .5, KU("Die") - .16, t))); aus = ss(KU.a + .1, KU.a + .5, t); seife(Q, 830 + 500 * aus, 960 + 14 * abs(sn(t * 7)), .40 * back((t - br + .2) / .35), rot=6) if t > br - .2 and aus < 1 else None; Q.word("BRENNT WEITER!", 540, 225, 122, we - .25, KU.a + .12, "weiss", .02)

    # ------------------------------------------------ Kugel: traent und traent, kriecht ueber die Nase, schwappt hinueber
    def kugel(P, t, oxi):
        h = KU; ta, tb = h("tränt"), h("tränt", 2); t1, t2 = h("Die") - .14, h("Und", 2) - .12
        Q = P.teil(h.a, t1, None, "oben")
        if Q:
            nochrot(Q, t, VE); k = track([(0, (.0,)), (ta - .1, (.55,), .55), (tb - .1, (1.0,), .7)], t)[0]; g = 1.75 * k; k > .02 and (Q.halo(560, 780, 520 * k, (90, 190, 255), .35), tp(Q, "wasserkugel", 560, 780, g * (1 - .03 * sn(t * 9)), (1.1, 1.1, 1.1), 5 * sn(t * 3), .62, 1 + .05 * sn(t * 9)))
            for i in range(10):
                q = ta - .15 + .13 * i; u = (t - q) / .5
                if 0 < u < 1: w = -2.6 + i * .57; Q.p("tropfen", 560 + 430 * (1 - u) * cs(w), 780 + 330 * (1 - u) * sn(w), .20, rot=math.degrees(w) + 90, sh=0, a=min(1, u * 4))
        Q = P.teil(t1, t2, "unten", "links")
        if Q:
            kr, na = h("kriecht"), h("Nasenrücken"); f = track([(0, (19.,)), (kr - .2, (30.,), 1.7)], t)[0]; z = 1.62; kopf(Q, "wein_astro", 540, 760, z, wackel(t, f, .5)); Q.tag("Nasenrücken", 540, 300, 68, "orange", na - .1); u = ss(kr, kr + 1.3, t); A = [(730 - 330 * v, 470 - 80 * sn(pi * v)) for v in np.linspace(0, max(.02, u), 14)]; t > kr and (Q.trail(A, (60, 220, 255), 20, 1.), Q.pfeil(*A[-2], *A[-1], 1, (60, 220, 255), 0))
            t > kr + .1 and Q.pfeil(A[-1][0] + 60, A[-1][1] - 18, A[-1][0] - 26, A[-1][1] + 14, 20, (60, 220, 255), 1.)
        Q = P.teil(t2, None, "rechts")
        if Q:
            sw, au = h("schwappt"), h("Auge"); f = track([(0, (30.,)), (sw - .1, (57.,), .75, "out")], t)[0]; e = max(0, t - sw - .15); kopf(Q, "wein_astro", 560, 750, 1.38, wackel(t, f, .5 + 1.2 * math.exp(-e * 2)), 6 * math.exp(-e * 3) * sn(e * 16) * (e > 0)); Q.word("PLATSCH!", 540, 262, 176, sw + .02, None, "eis", .03, "pop"); Q.burst(420, 680, sw + .2, 44, "spark", 560, .8, 6, col=((255, 200, 110), (255, 245, 225)))
            [Q.p("tropfen", 420 + 430 * eout(e / .9) * cs(w), 680 + 380 * eout(e / .9) * sn(w) + 160 * e * e, .15, rot=math.degrees(w) + 90, sh=0, a=1 - ss(.6, 1.0, e)) for w in (-2.6, -1.9, -1.2, -.6, .1, .6) if 0 < e < 1]
        oxi()

    # ------------------------------------------------ Blind: Blick aus seinen Augen, dann Licht aus
    def blind(P, t, oxi):
        h = BL; be, bl, er, o = h("beide"), h("blind"), h("erzählt"), h[1]; k = track([(0, (.10,)), (h.a + .15, (.45,), .5), (be - .1, (.80,), .7), (bl - .1, (1.0,), .5)], t)[0]; nacht = ss(o - .75, o - .10, t)
        erde(P, 1500, 640, -70); P.p("iss", 560 + 14 * sn(t), 560, 1.10, None, sh=0, frame=0); P.p("roboterarm", 560 + 12 + 225, 560 - 66 - 232, .45, None, sh=0, frame=38); P.p("glove", 210 + 16 * sn(t * 2.4), 950 + 14 * cs(t * 2), .72, None, rot=-18, sh=.2); P.p("glove", 890 - 16 * sn(t * 2.1), 960 + 14 * sn(t * 2), .72, None, rot=18, flip=True, sh=.2)
        unscharf(P, k); H, W = P.img.shape[:2]
        if "vis" not in _c: yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot((xx - 540) / 560, (yy - 700) / 760); _c["vis"] = np.repeat((np.clip(1 - (d - .82) / .26, .08, 1) * 255).astype(np.uint8)[..., None], 3, 2)
        vv = ss(h.a - .02, h.a + .45, t); cv2.multiply(P.img, cv2.addWeighted(_c["vis"], vv, np.full_like(_c["vis"], 255), 1 - vv, 0), P.img, 1 / 255)      # Rand der Helmscheibe
        P.word("BLIND", 540, 275, 200, bl - .08, o - .55, "weiss", .03); P.tag("erzählt er später", 540, 430, 64, "dunkel", er - .1, o - .55); dunkel(P, .965 * nacht)
        if t > o - .3:      # Oxis Taschenlampe sucht im Dunkeln und erwischt den Uebeltaeter am Lichtschalter
            a = ss(o - .3, o, t); fu = o + .62; w = math.radians(track([(0, (-88.,)), (o - .1, (-22.,), .5), (fu - .25, (-51.,), .3, "out")], t)[0] + 2.5 * sn(t * 5)); lx, ly = 470, 900; m = np.zeros((480, 270), np.float32); L = 1500; cv2.fillPoly(m, [np.array([[lx / 4, ly / 4]] + [[(lx + L * cs(w + q)) / 4, (ly + L * sn(w + q)) / 4] for q in np.linspace(-.43, .43, 9)], np.float32).astype(np.int32)], 1.); yy, xx = np.mgrid[0:480, 0:270].astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), 5) * np.clip(1 - np.hypot(xx - lx / 4, yy - ly / 4) / (L / 4), 0, 1) ** .5
            m = cv2.resize(m, (W, H))[..., None] * a; dk_ = P.img.copy(); P.img[:] = (70, 100, 125); hu = 40 * abs(sn((t - fu) * 9)) * math.exp(-max(0, t - fu) * 1.6) if t > fu else 0; Pf = P.fixed; Pf.p("sonnenschalter", 845, 590, SCHALT, None, frame=18, sh=.4); seife(Pf, 650, 560 - hu, .50); P.img[:] = np.clip(dk_ + P.img * m * 1.05, 0, 255).astype(np.uint8); P.halo(320, 760, 420, (255, 225, 170), .30 * a)
            P.word("ERWISCHT!", 540, 275, 150, fu + .02, None, "gold", .02)
        oxi()
        if t > o - .3: P.fixed.p("taschenlampe", 420, 940 + 500 * (1 - eout((t - o + .3) / .35)), .62, None, rot=math.degrees(w), sh=0)

    # ------------------------------------------------ Wende: Knopf? Arzt? Weiterweinen! Traenen verduennen das Mittel
    def wende(P, t, oxi):
        h = WE; kn, ar, ww = h("Knopf"), h("Arzt"), h("Weiterweinen"); t1, t2 = h[1] - .14, h("Nach") - .12
        Q = P.teil(h.a, t1, None, "oben")
        if Q:
            g = ss(ww - .15, ww + .30, t); weg_ = 620 * ein((t - ww + .1) / .4, 2)
            for nm, x, s, fr, ta in (("abbruchknopf", 195, .37, 0, kn), ("aerztin_idle", 540, .98, 5, ar)):
                y = 700; xx = x - weg_ * (1 if x < 300 else 1.6)
                if xx < -300: continue
                if t < ta - .18: schatten(Q, nm, xx, y, s, fr, 9, 0)
                else: Q.p(nm if nm != "aerztin_idle" else "aerztin_wave", xx, y, s * (1 + .1 * math.exp(-(t - ta + .18) * 6)), None, sh=.35, frame=0 if nm == "abbruchknopf" else None); Q.burst(xx, y, ta - .18, 16, "spark", 260, .5, 4); weg_ < 5 and durch(Q, xx, y, 330, ta + .22)
            hx, hy, hs = lerp(885, 540, g), lerp(700, 690, g), lerp(.50, 1.12, g)
            if t < ww - .15: schatten(Q, "traene_held", hx, hy, hs, 4, 9, 2)
            else: Q.strahlen(hx, hy, 560 * g, (120, 210, 255), 14, .6, 20); Q.halo(hx, hy, 480 * g, (120, 200, 255), .6); held(Q, hx, hy, hs, 4 * sn(t * 3)); Q.burst(hx, hy, ww, 50, "confetti", 620, 1.1, 5); Q.word("WEITERWEINEN!", 540, 262, 132, ww - .05, None, "gold", .02)
            t < ww - .1 and Q.word("WER RETTET IHN?", 540, 290, 124, h.a - .3, ww - .3, "gold", .0, shine=-9)
        Q = P.teil(t1, t2, "unten", "links")
        if Q:
            nt, vd, mi = h("Tränen"), h("verdünnen"), h("Mittel"); k = ss(vd - .1, mi + .35, t); s = lerp(.95, 1.35, ss(nt - .3, mi + .2, t)); Q.halo(540, 720, 560, (90, 190, 255), .4); c = tuple(lerp(a, b, k) for a, b in zip((.35, 1.25, .60), (1.08, 1.08, 1.08))); wabbel(Q, 540, 720, s, .5, c, a=.80); seife(Q, 540, 720, lerp(.66, .12, k), .92 * (1 - ss(.75, 1, k)))
            for i in range(12):      # Traenen-Helden springen von allen Seiten hinein
                q = t1 + .12 + .17 * i; u = (t - q) / .62; w = i * 2.4 + .5
                if 0 < u < 1: r = 640 * (1 - u ** 1.5); held(Q, 540 + r * cs(w), 720 + r * (.55 if sn(w) > 0 else .95) * sn(w), .30 * (1 - .4 * u), 20 * sn(i + t * 4), 1 if cs(w) < 0 else -1, i * .1)
                if u >= 1: Q.burst(540 + 200 * cs(w), 720 + 190 * sn(w), q + .62, 9, "spark", 170, .4, i, col=((255, 200, 110), (255, 245, 225)))
            Q.tag("Putzmittel", 300, 300, 58, "gruen", t1 + .1, mi + .2); Q.tag("Tränen", 790, 300, 58, "blau", nt - .1)
        Q = P.teil(t2, None, "rechts")
        if Q:
            mn, wi, bs = h("30"), h("wird"), h("besser"); v = eout((t - t2 - .05) / (h("Minuten") - t2), 2); f = 37 * (1 - ss(wi - .25, bs + .15, t)); rund(Q, 655, 760, 345, lambda P_: auge(P_, f + (1.5 * sn(t * 17) if f > 20 else 0), 655, 770, .72)); Q.p("stoppuhr", 180, 560, .66 * (1 + .03 * sn(t * 19) * (v < .99)), t2 + .05, inn="drop", frame=int(30 * v)); Q.count(f"{int(round(30 * v))}", 420, 268, 190, t2 + .05); Q.label("Minuten", 735, 284, 84, (255, 240, 215), t2 + .05)
            Q.burst(655, 760, bs + .05, 30, "star", 460, .8, 6, size=.7); Q.tag("besser!", 800, 1075, 62, "gruen", bs - .1, rot=-5)
        t < h.a + .6 and dunkel(P, .965 * (1 - ss(h.a, h.a + .50, t)))      # das Licht geht wieder an
        oxi()

    # ------------------------------------------------ Ende: Kugel zieht sich zurueck, Augen frei; Oxi weint mit
    def ende(P, t, oxi):
        h = EN; er, si, da, ws, au, fr = h("Tränen"), h("Sicht"), h("Dann"), h("wuschen"), h("Augen"), h("frei"); t1 = h[1] - .04
        Q = P.teil(h.a, t1, None, "links")
        if Q:
            erde(Q, 1680, 760, -30); f = track([(0, (57.,)), (ws - .25, (1.,), .70, "in")], t)[0]; y = 730 + 8 * sn(t * 2); auf = ws + .45; Q.halo(550, y, 620, (110, 190, 255), .35)
            if t < auf: kopf(Q, "wein_astro", 550, y, 1.08, wackel(t, f, .6) if f > 5 else f)
            else: Q.strahlen(550, y - 40, 620 * eout((t - auf) / .4), (255, 215, 120), 14, .45, 14); kopf(Q, "wein_astro_froh", 550, y, 1.08 * (1 + .05 * math.exp(-(t - auf) * 5)), 6 + 24 * cl((t - auf) / .9))
            Q.burst(550, y - 40, auf, 46, "spark", 640, .9, 6, col=((255, 200, 110), (255, 245, 225))); Q.burst(550, y - 40, fr, 22, "star", 520, .9, 7, size=.7); Q.word("SICHT WEG", 540, 262, 140, h("nahmen") - .05, da - .15, "rot", .02); Q.word("AUGEN FREI!", 540, 262, 142, ws + .32, None, "gruen", .02)
            for i in range(3):
                u = cl((t - si - .25 - .14 * i) / .8)
                if 0 < u < 1: held(Q, lerp(-150, 330 + 190 * i, u), y - 60 - 240 * sn(pi * u) + 40 * i, .34, 20 * (1 - u))
        Q = P.teil(t1, None, "rechts")
        if Q:
            hi = h("hilft"); Q.planet("earth", 560, 400, 520, lon=40 + t * 3, lat=20, sun=(-36, 30)); Q.p("issmodul", 540, 778, 1.20, None, sh=0); held(Q, 750, 720 - 46 * abs(sn((t - hi) * 7)) * math.exp(-max(0, t - hi) * 1.2), .86, 5 * sn(t * 4)); Q.halo(780, 720, 380, (120, 200, 255), .3)
            oben(P, .62 * ss(t1 - .1, t1 + .25, t)); Q.word("HEULEN HILFT!", 540, 275, 138, h("Heulen") - .05, None, "gold", .02); Q.burst(780, 640, hi, 34, "confetti", 560, 1.1, 8); Q.burst(420, 700, hi + .12, 9, "heart", 330, 1.2, 9, size=.7); [Q.p("wasserkugel", 200 + 170 * i + 14 * sn(t * 1.6 + i), 420 + 130 * (i % 2) + 40 * sn(t * 1.1 + i * 2), .06 + .03 * (i % 3), sh=.1) for i in range(5)]
        oxi()

    L_, R_ = (150, 1165, .42), (930, 1165, .42)
    O = oxi_plan(V, [(HK.a, (165, 1165, .42), "wave", "wow", dict(zu=(520, 760))), (HK("fallen"), None, "point", "think", dict(zu=(480, 780))), (HK("nicht"), None, "shock", "wow", dict(zu=(480, 780), huepf=True)), (HK[1] - .1, None, "side", "wow", dict(zu=(560, 700))), (HK("Sicht"), None, "sad", "sad", dict(zu=(560, 700))), (HK("Was") - .1, (368, 1165, .32), "shrug", "think", dict(zu=(540, 600))),
                     (TR.a, (540, 1175, .34), "sideL", "happy", dict(zu=(250, 800))), (TR("All"), None, "side", "wow", dict(zu=(810, 800))), (TR[1] - .1, (930, 1165, .44), "pointL", "wow", dict(zu=(420, 700))), (TR("Kugel"), None, "shock", "wow", dict(zu=(420, 700), huepf=True)), (TR("Wie"), (540, 1175, .36), "sideL", "happy", dict(zu=(270, 850))), (TR("Auge"), None, "up", "joy", dict(zu=(815, 700))),
                     (TR[2] - .28, (770, 1185, .80), "pointL", "wow", dict(zu=(320, 640), huepf=True)), (TR("wabbelt"), None, "shock", "joy", dict(zu=(320, 640), huepf=True)),
                     (OR.a, (150, 1165, .40), "up", "happy", dict(zu=(600, 600))), (OR("Roboterarm"), None, "point", "wow", dict(zu=(800, 500))), (OR[1], (910, 1165, .44), "think", "think", dict(zu=(560, 700))), (OR("brennt"), None, "shock", "wow", dict(zu=(560, 700), huepf=True)), (OR("Putzmittel"), (150, 1165, .40), "point", "meh", dict(zu=(320, 620))), (OR[2] - .05, (920, 1165, .44), "hug", "sad", dict(zu=(520, 700))), (OR("Nur") - .05, (930, 1165, .44), "think", "think", dict(zu=(480, 600))), (OR("geht"), None, "wave", "meh", dict(zu=(480, 600))),
                     (VE.a, (150, 1165, .42), "point", "joy", dict(zu=(540, 700))), (VE("Ventil"), (965, 1175, .34), "pointL", "wow", dict(zu=(690, 850))), (VE("Dreck"), None, "thumbs", "joy", dict(zu=(300, 560))), (VE[1] - .1, (920, 1165, .42), "pointL", "wow", dict(zu=(700, 700))), (VE("zischt"), None, "shock", "wow", dict(zu=(760, 650), huepf=True)), (VE("Doch"), (160, 1165, .44), "sad", "sad", dict(zu=(560, 700))),
                     (KU("tränt"), None, "shock", "wow", dict(zu=(560, 700))), (KU("Die"), (930, 1165, .40), "pointL", "wow", dict(zu=(500, 600))), (KU("schwappt"), (150, 1165, .42), "shock", "wow", dict(zu=(600, 700), huepf=True)),
                     (BL.a, (150, 1165, .42), "think", "sad", dict(zu=(540, 600))), (BL("blind"), None, "hug", "sad", dict(zu=(540, 500))), (BL[1] - .28, (270, 1185, .74), "side", "wow", dict(zu=(760, 500), huepf=True)),
                     (WE.a, (368, 1165, .32), "shrug", "think", dict(zu=(540, 600))), (WE("Knopf"), None, "sideL", "meh", dict(zu=(200, 760))), (WE("Arzt"), None, "wave", "meh", dict(zu=(540, 600))), (WE("Weiterweinen") - .1, (160, 1165, .44), "up", "joy", dict(zu=(540, 700), huepf=True)), (WE[1], None, "point", "wow", dict(zu=(540, 720))), (WE("Nach") - .1, (165, 1165, .42), "think", "happy", dict(zu=(420, 600))), (WE("besser"), None, "thumbs", "joy", dict(zu=(655, 760))),
                     (EN.a, (150, 1165, .42), "sad", "sad", dict(zu=(550, 700))), (EN("wuschen"), None, "up", "wow", dict(zu=(550, 700))), (EN("frei"), None, "thumbs", "joy", dict(zu=(550, 700), huepf=True)), (EN[1] - .28, (330, 1185, .80), "fly", "joy", dict(zu=(700, 640), huepf=True))],
                 hops=[], spins=[(EN("hilft") + .45, .8)])
    return dict(
        mood="suspense", counter=None, theme=dict(hook="space", traene="teal", ort="space", ventil="rose", kugel="cold", blind="deep", wende="gold", ende="dusk"), trans=dict(traene="left", ort="left", ventil="right", kugel="none", blind="up", wende="none", ende="left"),
        scenes=dict(hook=hook, traene=traene, ort=ort_, ventil=ventil, kugel=kugel, blind=blind, wende=wende, ende=ende),
        cam=[(0, (0, 0, 1.0)), (TR.a + .1, (0, 0, 1.05), 2.2), (TR[1] - .2, (0, 0, 1.0), .3), (KU("Und", 2) - .1, (0, 0, 1.0), .01), (KU("Und", 2), (0, 0, 1.05), 1.6), (BL.a, (0, 0, 1.0), .01), (WE("Weiterweinen"), (0, 0, 1.04), 1.0), (WE[1] - .1, (0, 0, 1.0), .3)],
        shake=[(BL[1] + .62, 6), (HK("nicht"), 8), (HK("Sicht"), 9), (TR("Auge") + .30, 9), (OR("brennt") - .14, 14), (OR("Helmscheibe") + .45, 6)] + [(OR("Reiben") + .36 * i, 8) for i in range(4)] + [(VE("öffnen") + .55, 9), (KU("schwappt") + .2, 14), (WE("Knopf") + .22, 7), (WE("Arzt") + .22, 7), (WE("Weiterweinen"), 11), (EN("wuschen") + .45, 7)],
        rumble=[(VE("zischt"), VE("Doch") - .1, 4)], blur=[], warp=[(.05, .5)], flash=[(KU("schwappt") + .2, .10)],
        oxi=O, sfx=ton("weinen-im-all", dazu=[(.02, "whoosh", .30)]))
