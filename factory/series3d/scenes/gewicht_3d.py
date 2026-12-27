"""gewicht-3d: Oxis Wette mit der 100-Kilo-Hantel quer durchs Sonnensystem (27.12.2026, Umbau von gewicht).
Zum Wiederverwenden: wiegen(P, x, y, s, figur, kg) Digitalwaage mit Figur und Zahl · hantel(P, x, y, s, biegt) mit Kilo-Schild · deck() Schwebedeck ueber Wolken · erdhaufen() 95 Erden im echten Groessenverhaeltnis zu Saturn · hoch() Oxi haelt etwas ueber dem Kopf."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, W, H
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
S3.THEMES.update(gw_buehne=((14, 10, 44), (52, 26, 92), (90, 50, 170), (30, 60, 150), (120, 80, 180)), gw_tag=((60, 140, 226), (170, 214, 246), (190, 226, 250), (110, 170, 230), (230, 240, 250)), gw_saturn=((92, 66, 50), (214, 166, 104), (230, 190, 130), (150, 100, 80), (240, 200, 140)), gw_jupiter=((70, 34, 40), (190, 112, 78), (214, 140, 100), (120, 60, 60), (230, 170, 120)), gw_sonne=((120, 24, 6), (255, 150, 30), (255, 180, 70), (220, 70, 20), (255, 200, 90)))
GRUEN, GELB, ROTZ, CYAN = (130, 255, 170), (255, 214, 120), (255, 120, 96), (130, 225, 255)

# ------------------------------------------------------------------ Helfer
def tp(P, name, x, y, s, tint=(1, 1, 1), rot=0., frame=None, a=1., fps=30, flip=False, foot=False, phase=0., sh=0., sx=1.):      # tint = BGR
    q = prop(name); sp = q["spr"][int((P.t + phase) * fps) % q["n"] if frame is None else int(frame) % q["n"]]; X, Y, z = P.xy(x, y); ay = sp.h * .985 if foot else None
    if sh: S = sp.shadow(); S3.blit(P.img, S, X + 14 * s * z, Y + 26 * s * z, s * z * 4, rot, sh * a, None if ay is None else S.w / 2, None if ay is None else (ay + 60) / 4, sx)
    S3.blit(P.img, sp, X, Y, s * z, rot, a, None, ay, (-1 if flip else 1) * sx, tint=tint)
def himmel(P, oben, unten, a=1., y0=-100, y1=1300):
    x0, o_, _ = P.xy(-120, -700); x1, u_, _ = P.xy(1200, 2600); l, r, o, u = max(0, int(x0)), min(W, int(x1)), max(0, int(o_)), min(H, int(u_))
    if r <= l or u <= o or a < .01: return
    A, B = P.xy(0, y0)[1], P.xy(0, y1)[1]; g = np.clip((np.arange(o, u) - A) / (B - A), 0, 1)[:, None]; f = (np.array(oben[::-1]) * (1 - g) + np.array(unten[::-1]) * g)[:, None]; z = P.img[o:u, l:r]
    z[:] = np.broadcast_to(f, z.shape).astype(np.uint8) if a > .99 else (z * (1 - a) + f * a).astype(np.uint8)
def ruhig(P, k=.60, a=1130):      # unter dem Untertitel abdunkeln
    g = 1 - (1 - k) * np.clip((np.arange(a, H) - a) / 240, 0, 1); z = P.img[a:H]; z[:] = cv2.multiply(z, np.broadcast_to((g * 255).astype(np.uint8)[:, None, None], z.shape), scale=1 / 255)
def nachhall(P):
    for c in P.st.cap:
        e = (P.t - c["t1"]) / .16
        if 0 <= e < 1: sp = P.st.cap_img(c, len(c["w"]) - 1); S3.blit(P.img, sp, 540, 1165 + sp.h / 2, 1., 0, 1 - e)
def linie(P, a, b, th, col, al=1.):
    (x0, y0, z), (x1, y1, _) = P.xy(*a), P.xy(*b); ov = P.img.copy() if al < .99 else P.img; cv2.line(ov, (int(x0 * 8), int(y0 * 8)), (int(x1 * 8), int(y1 * 8)), tuple(col[::-1]), max(1, int(th * z)), cv2.LINE_AA, 3); al < .99 and cv2.addWeighted(ov, al, P.img, 1 - al, 0, P.img)
_fl = np.random.default_rng(9).uniform(0, 1, (46, 5))
def flirren(P, a=1., col=(255, 226, 190), y0=300, y1=1200):
    """Staubkoernchen treiben im Sonnenlicht ueber den Boden"""
    t = P.t
    for i, (x, y, v, r, w) in enumerate(_fl): u = (x * 1300 + t * (70 + 150 * v)) % 1300 - 110; P.halo(u, lerp(y0, y1, y) + 26 * sn(t * (1 + w) + i), 9 + 15 * r, col, a * (.40 + .35 * sn(t * (2 + 3 * w) + i)))
def schnuppe(P, t0, x, y, dx=360, dy=130):
    e = (P.t - t0) / .7
    if 0 < e < 1.25: k, q = cl(e), cl(e - .28); P.trail([(x + dx * lerp(q, k, i / 9), y + dy * lerp(q, k, i / 9)) for i in range(10)], (255, 236, 214), 9, 1 - ss(.95, 1.25, e))
def wm(P, y, s=1., dx=0., farbe=(1, 1, 1), a=1., flip=False):
    """Wolkendecke ueber die ganze Breite, y = Oberkante"""
    sp = prop("wolkenmeer")["spr"][0]; X, Y, z = P.xy(540 + dx, y + sp.h * s * .36); S3.blit(P.img, sp, X, Y, s * z, 0, a, sx=-1 if flip else 1, tint=farbe); k = int(Y + (sp.h / 2 - 6) * s * z)
    X0, Y0, z0 = P.fixed.xy(540 + dx, y + sp.h * s * .36); f = cl(1.15 - (abs(X - X0) + abs(Y - Y0)) / 260) * ss(.72, .97, z / z0) * cl((y + 100) / 500)      # Flaeche darunter; beim Wegfahren ausblenden, sonst harter Sprung
    if 0 < k < P.img.shape[0] and f > .02: P.img[k:] = (P.img[k:] * (1 - f) + P.img[k - 1:k].astype(np.float32).mean((0, 1), keepdims=True) * f).astype(np.uint8)
def see(P, y, t, farben=((.80, .93, 1.), (.90, .97, 1.), (1, 1, 1))):
    """drei Wolkenschichten hintereinander"""
    for i, f in enumerate(tuple(farben) + (farben[-2], farben[-1])): wm(P, y + (105 * i if i < len(farben) else 105 * len(farben) + 260 * (i - len(farben) + 1) - 60) + 7 * sn(t * .8 + i * 2), 1.05 + .10 * i, 60 * sn(t * .16 + i * 2.1), f, 1., i % 2 == 1)
def sterne(P, a=1., n=90, y1=1000, seed=4):
    r = np.random.default_rng(seed)
    for i in range(n):
        x, y, q, w = r.uniform(-40, 1120), r.uniform(-60, y1), r.uniform(.2, 1), r.uniform(0, 40); X, Y, _ = P.xy(x, y); xi, yi = int(X), int(Y)
        if 6 < xi < W - 6 and 6 < yi < H - 6: k = a * q * (.65 + .35 * sn(P.t * 3 + w)); c = P.img[yi, xi].astype(float); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int((1.2 + 2.4 * q) * 16), tuple(float(b_ + (e - b_) * k) for b_, e in zip(c, (255, 238, 224))), -1, cv2.LINE_AA, 4)
def zahl(v, e=" kg"): return f"{int(round(v))}" + e
def wiegen(P, x, y, s, fig, kg, col=GELB, fs=1.3, sh=.45, einheit=" kg", zit=0., vor="", **k):
    """Digitalwaage bei (x, y) mit Figur darauf; fig = Name oder (Name, Massstab)"""
    P.p("waage_digital", x, y, s, None, sh=sh); n, m = fig if isinstance(fig, tuple) else (fig, 1.)
    if n: tp(P, n, x + zit * sn(P.t * 50), y - 52 * s, m * s * fs, foot=True, sh=.35, **k)
    z_ = kg if isinstance(kg, str) else vor + zahl(kg, einheit); P.label(z_, x, y + 96 * s, int(74 * s * (1 if len(z_) < 7 else .84)), col)
def hantel(P, x, y, s, biegt=False, rot=0., schild=None, col="gold", sy=None, sh=.4, tint=(1, 1, 1)):
    tp(P, "hantel_biegt" if biegt else "hantel", x, y + (77 * s if biegt else 0), s, tint, rot, 0, sh=sh)
    if schild: P.tag(schild, x, y + (sy if sy is not None else 0), int(92 * s + 14), col)
def deck(P, x, y, s, dy=0.): P.halo(x, y + 120 * s, 700 * s, (110, 220, 255), .30); tp(P, "schwebedeck", x, y + 7 * sn(P.t * 1.7) + dy, s, fps=36, sh=.0)
def zug(P, x, y, L, th, col=(255, 226, 120), n=3, br=60, a=.9):      # Zugpfeile nach unten, sie pulsieren
    for i in range(n): q = (P.t * 1.6 + i * .33) % 1; P.pfeil(x + (i - (n - 1) / 2) * br, y + 14 * q, x + (i - (n - 1) / 2) * br, y + L + 14 * q, th, col, a)
def bruch(P, x, y, t0, s=1., n=9, seed=3, col=(40, 24, 34)):      # Risse im Boden
    k = eout((P.t - t0) / .22) if P.t > t0 else 0; r = np.random.default_rng(seed)
    if k > 0:
        for i in range(n):
            a = pi * (i + r.uniform(.2, .8)) / n * 2; p = [(x, y)]; l = r.uniform(120, 260) * s
            for j in range(4): q = (j + 1) / 4 * k; b = a + r.uniform(-.35, .35); p.append((x + cs(b) * l * q, y + sn(b) * l * q * .26))
            [linie(P, p[j], p[j + 1], (9 - 2 * j) * s, col, .85) for j in range(4)]
def staub(P, x, y, t0, farbe=(.8, .85, .95), n=16, breit=330, hoch=130, gr=.6, dauer=1.0, seed=2):
    r = np.random.default_rng(seed); sp = prop("wolke")["spr"][0]
    for i in range(n):
        u = (P.t - t0 - .008 * i) / (dauer * r.uniform(.6, 1.2)); w = r.uniform(-1, 1); hh = r.uniform(.2, 1); s = r.uniform(.12, .30) * gr
        if 0 < u < 1: X, Y, z = P.xy(x + w * breit * eout(u, 2), y - hh * hoch * eout(u, 2)); S3.blit(P.img, sp, X, Y, s * z * (.5 + u), 0, .8 * (1 - u) ** 1.3, tint=farbe)
def schweiss(P, x, y, a=1., n=5, r0=90):      # Schweisstropfen spritzen seitlich weg
    for i in range(n): u = (P.t * 1.5 + i / n) % 1; s = -1 if i % 2 else 1; X = x + s * (r0 + 90 * u); Y = y - 50 * sn(u * pi) + 90 * u * u - 30 * (i % 3); P.halo(X, Y, 26, (140, 220, 255), a * (1 - u)); c = P.xy(X, Y); cv2.circle(P.img, (int(c[0]), int(c[1])), int(6 * c[2]), (255, 230, 170), -1, cv2.LINE_AA)
def erdhaufen(P, x, y, r, t0, dt):
    """95 Erden als Dreieck-Haufen: Reihen 14, 13, ... 5; (x, y) = Mitte unten; gibt die Anzahl zurueck"""
    i = 0; n = 0
    for z in range(10):
        for j in range(14 - z):
            e = P.t - t0 - i * dt; i += 1
            if e > 0: n += 1; k = eout(e / .22, 2); P.planet("earth", x + (j - (13 - z) / 2) * 2 * r, y - r - z * 1.73 * r - 520 * (1 - k), r, lon=(i * 47) % 360 // 60 * 60)
    return n
def dunkelplanet(P, x, y, R, k=1., rand=(255, 170, 90)):      # schwarzer Planet mit Lichtrand (Raetsel)
    X, Y, z = P.xy(x, y); P.halo(x, y, R * 1.75, rand, .75 * k); ov = P.img.copy(); cv2.ellipse(ov, (int(X), int(Y)), (int(R * z), int(R * z * .935)), 0, 0, 360, (30, 12, 18), -1, cv2.LINE_AA); cv2.ellipse(ov, (int(X), int(Y)), (int(R * z), int(R * z * .935)), 0, 180, 320, tuple(rand[::-1]), 5, cv2.LINE_AA); cv2.addWeighted(ov, k, P.img, 1 - k, 0, P.img)
def huepf(P, x, yf, s, e, rot=0., name="astronautin_huepft"):      # e = Sekunden seit dem Ausholen, Absprung bei .36
    f = 0 if e < 0 else e * 30 if e < .62 else 16 + ((e - .5333) * 26) % 30; tp(P, name, x, yf - 337 * s, s, frame=int(f // 2 * 2), rot=rot, sh=.3)

def sring(P, x, y, R, seite, b=.085):      # Saturnringe fast von der Seite, scharf gezeichnet; seite -1 = hinten, 1 = vorn
    ov = P.img.copy()
    for r_, c, th in ((1.30, (150, 130, 105), 9), (1.42, (196, 172, 138), 12), (1.56, (222, 200, 164), 13), (1.72, (214, 190, 152), 12), (1.88, (190, 168, 134), 10), (2.10, (170, 150, 122), 9)):
        q = np.array([P.xy(x + R * r_ * cs(a), y + seite * R * r_ * b * sn(a))[:2] for a in np.linspace(0, pi, 60)]); cv2.polylines(ov, [np.int32(q * 8)], False, c[::-1], th, cv2.LINE_AA, 3)
    cv2.addWeighted(ov, .82, P.img, .18, 0, P.img)

# ------------------------------------------------------------------ Regie
def direct(V):
    Z = worte(V); T = V.dur; HK, ER, MA, SA, JU, SO, MO, EN = (Z[k] for k in ("hook", "erde", "mars", "saturn", "jupiter", "sonne", "mond", "ende")); PL = Plaetze = {}
    def buehne(P, y=1105, s=.70): tp(P, "hebebuehne", 540, y, s, sh=.4)
    def wiese(P): himmel(P, (54, 132, 224), (196, 228, 250), 1., -100, 900); P.wolken(26, 300, 620, 5, .85, .8, 2); tp(P, "wiesenfeld", 540, 1330, 1.08)

    def hook(P, t, oxi):
        h = HK; c1 = h[1] - .14; k177 = ss(h("Waage") - .1, h("177") + .95, t); Q = P.teil(0, c1, None, "links")
        if Q:
            sterne(Q); dunkelplanet(Q, 540, 610, 400); Q.word("?", 540, 475, 320, -.5, None, "gold", inn="pop"); see(Q, 1000, t, ((.40, .42, .62), (.48, .50, .72), (.55, .58, .82))); deck(Q, 600, 1085, .60); oxi()
            z = 1 + .06 * ss(h("177"), h("177") + .8, t); wiegen(Q, 610, 1050, .66 * z, "astronautin_idle" if k177 < .35 else "astronautin_shock" if k177 < .8 else ("astronautin_schwer", .68), lerp(70, 177, k177) if t > h("Waage") - .1 else 70, ROTZ if k177 > .99 else GELB, zit=2.5 * k177)
            if k177 > .3: zug(Q, 845, 760, 90 + 120 * k177, 12 + 8 * k177, (90, 130, 255), 2, 62)
            Q.word("WO WIEGST DU", 540, 235, 124, -.6, h("177") - .25, "cream", .02, "pop"); Q.word("177 KILO?", 540, 250, 176, h("177") - .10, None, "rot", .03, "pop")
        Q = P.teil(c1, None, "rechts")
        if Q:
            himmel(Q, (12, 8, 40), (62, 32, 104)); sterne(Q, .8); w0 = h("Irgendwo") - .1
            for i, (n, R, x, y) in enumerate((("mars", 66, 130, 610), ("saturn", 66, 175, 370), ("sun", 80, 540, 300), ("jupiter", 98, 895, 360), ("moon", 50, 960, 630))):
                tt = w0 + .16 * i; q = back((t - tt) / .4, 2) if t > tt else 0; hop = 24 * (n != "sun") * max(0, sn((t - h("Nur") + .1) * 9 - i * .9)) if t > h("Nur") - .1 else 0
                if q > .02: n == "sun" and Q.halo(x, y, 210, (255, 170, 60), .6); Q.planet(n, x, y - hop + 7 * sn(t * 2 + i), R * q, lon=t * 14 + 40 * i)
            schnuppe(Q, h("Weltall") + .1, 60, 700, 420, 90); schnuppe(Q, h("stemmt") + .1, 640, 480, 380, 120); schnuppe(Q, h("diese") + .25, 120, 480, 300, 100); flirren(Q, .8, (200, 180, 255), 260, 900)
            for i in (-1, 1): Q.trail([(540 + i * (520 + 60 * sn(t * 2.2 + i)) + (-i * 330) * j / 8, 260 + 760 * j / 8) for j in range(9)], (255, 214, 190), 60, .10)
            buehne(Q); oxi(); hz = h("100"); q = 1 + .10 * math.exp(-abs(t - hz) * 5); hantel(Q, 540, 1010 - 6 * abs(sn(t * 9)) * (h("stemmt") < t < h("diese")), .62 * q, schild="100 kg" if t > hz - .1 else None, sy=-4)
            Q.stempel("WETTE!", 540, 285, h("wettet") - .05, w0 + .05, "rot", 104, -6); Q.word("WO?", 540, 500, 180, h("Nur") - .05, None, "gold", .05, "pop")
        ruhig(P); nachhall(P)

    def erde(P, t, oxi):
        h = ER; c1, c2 = h[1] - .14, h[2] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:
            wiese(Q); buehne(Q, 1140, .74); oxi(); w = sn(t * 46) * 5 * (h[0] < t < h("Boden") + .4); hantel(Q, 540 + w, 1040, .74, rot=w * .12, schild="100 kg", sy=-4); schweiss(Q, 540, 620, 1., 6, 190); k0 = h("klebt") - .1
            Q.word("KLEBT!", 540, 270, 190, k0, None, "rot", .03, "pop"); k0 < t and [linie(Q, (540 + s * 330 + 34 * j, 1160), (540 + s * 330 + 26 * j, 1160 - 34 - 10 * abs(sn(t * 8 + j))), 13, (255, 190, 90), .9) for s in (-1, 1) for j in (-1, 0, 1)]
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:
            wiese(Q); k = ss(c1 + .15, h("Erde") - .05, t); wiegen(Q, 540, 1030, .88, "astronautin_wave" if t < h("wiegst") else "astronautin_idle", 70 * k, GRUEN if k > .99 else GELB); Q.word("70 KILO", 540, 240, 170, h("70") - .12, None, "gold", .02, "pop"); Q.word("ERDE", 540, 235, 150, c1 + .1, h("70") - .3, "cream", .03, "pop"); Q.tag("DU", 800, 640, 66, "blau", h("du") - .05, None, rot=6); Q.pfeil(760, 690, 660, 760, 12, (255, 200, 90), 1., h("du") + .1); Q.burst(540, 1130, h("70"), 20, "spark", 380, .7, 2); oxi()
        Q = P.teil(c2, None, "rechts")
        if Q:
            himmel(Q, (12, 12, 44), (40, 30, 96)); sterne(Q, .9); L = (("earth", 1.0), ("mars", .38), ("jupiter", 2.53), ("moon", .165)); n0 = h("Nur") + .05; i = 0 if t < n0 else min(3, 1 + int((t - n0) / .52)); e = cl((t - n0 - .52 * (i - 1)) / .26) if i else 1.; g = lerp(L[max(0, i - 1)][1], L[i][1], eout(e))
            for j, a in ((i - 1, -1300 * eout(e)), (i, 1300 * (1 - eout(e)))):
                if j >= 0 and (j == i or e < 1): Q.planet(L[j][0], 540 + a, 1360, 420, lon=t * 9 + 30 * j, lat=12)
            tp(Q, "astronautin_idle" if i != 2 else "astronautin_sad", 540, 958 + 5 * (g > 2) * sn(t * 50), .98, foot=True, sh=.4); q = h("gleich") - .1
            for s in (-1, 1): lx = 540 + s * 262; e >= 1 and Q.pfeil(lx, 560, lx, 560 + 70 + 118 * g, 12 + 13 * g, tuple(int(lerp(a, b, cl(g / 2.5))) for a, b in zip((255, 214, 110), (80, 90, 255))), 1.)
            [linie(Q, (540 + a * 172, 440 + b), (540 + a * 172 - a * 60, 440 + b), 10, GRUEN, .9) or linie(Q, (540 + a * 172, 440 + b), (540 + a * 172, 440 + b + (60 if b == 0 else -60)), 10, GRUEN, .9) for a in (-1, 1) for b in (0, 530)] if q < t < n0 + 9 else None
            Q.word("KÖRPER GLEICH", 540, 215, 108, h("Körper") - .05, None, "gruen", .015, "pop"); Q.word("KRAFT ANDERS", 540, 330, 122, n0 + .05, None, "gold", .02, "pop"); oxi()
        ruhig(P); nachhall(P)

    def mboden(P): himmel(P, (150, 84, 60), (232, 160, 112), 1., -100, 900); P.wolken(34, 330, 620, 4, .25, .9, 5, (.5, .62, .9)); tp(P, "marsebene", 540, 1347, 1.08)
    def mars(P, t, oxi):
        h = MA; c1, c2 = h[1] - .14, h[2] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:
            mboden(Q); flirren(Q, .5, (255, 200, 160)); k = ss(h("sind") - .1, h("27") + .55, t); wiegen(Q, 560, 1030, .86, "astronautin_idle" if k < .5 else "astronautin_cheer", lerp(70, 27, k), GRUEN if k > .99 else GELB); Q.word("MARS", 540, 235, 150, h.a + .1, h("27") - .25, "cream", .03, "pop"); Q.word("27 KILO", 540, 240, 170, h("27") - .05, None, "gold", .03, "pop"); Q.burst(560, 1130, h("27") + .5, 22, "spark", 380, .7, 2); oxi()
        Q = P.teil(c1, c2, "rechts", "oben")
        if Q:
            mboden(Q); s = .60; X0, Y0 = 600, 985; tp(Q, "treppe", X0, Y0, s, sh=.35); st = lambda i: (X0 + (-2.5 + i) * 225 * s, Y0 - (-1.9 + .72 * i - .28) * 224 * s) if i >= 0 else (X0 - 3.55 * 225 * s, 1190); j0 = h("Treppensteigen") - .35; D_ = .56; u = (t - j0) / D_; i = max(0, min(3, int(u))); w = cl(u - i) if u > 0 else 0; P_ = [-1, 1, 3, 5]
            if u < 3: a, b = st(P_[min(i, 3)]), st(P_[min(i + 1, 3)]); q = cl((w - .18) / .82); x, y = lerp(a[0], b[0], q), lerp(a[1], b[1], q) - 230 * 4 * q * (1 - q) * (u > 0); huepf(Q, x, y, .50, 0 if u < 0 else .20 + .12 * w / .18 if w < .18 else .62 + .1 * q, 6 * sn(q * pi)); u > 0 and Q.trail([(lerp(a[0], b[0], q * v), lerp(a[1], b[1], q * v) - 230 * 4 * q * v * (1 - q * v) - 90) for v in np.linspace(max(0, 1 - .5), 1, 8)], (140, 210, 255), 10, .5)
            else: x, y = st(5); tp(Q, "astronautin_cheer", x, y + 6, .76, foot=True, sh=.3); Q.burst(x, y - 330, j0 + 3 * D_, 30, "confetti", 420, 1.1, 4)
            [Q.burst(*st(q), j0 + (m + 1) * D_, 10, "spark", 160, .5, 5 + m) for m, q in enumerate((1, 3, 5))]; Q.word("WENIGER ALS", 540, 215, 92, c1 + .2, None, "cream", .015, "pop"); Q.word("DIE HÄLFTE", 540, 320, 128, h("Hälfte") - .15, None, "gold", .02, "pop"); oxi()
        Q = P.teil(c2, None, "unten")
        if Q:
            mboden(Q); buehne(Q, 1140, .74); tf = h("schwer") - .02; k = ss(h("38") + .2, h("Für") + .3, t) * (1 - ss(tf, tf + .12, t)); k3 = t > h("38") - .05; w = 5 * sn(t * 44) * (k > .05); oxi(); hantel(Q, 540 + w, 1040 - 62 * k, .74, rot=w * .5, schild="wie 38 kg" if k3 else "100 kg", col="orange" if k3 else "gold", sy=-4); k > .1 and schweiss(Q, 540, 640, k, 6, 190); bruch(Q, 540, 1165, tf + .1, 1.1); staub(Q, 540, 1165, tf + .1, (.50, .66, .95))
            Q.word("WIE 38 KILO", 540, 250, 138, h("38") - .1, h("noch") - .2, "gold", .02, "pop"); Q.word("ZU SCHWER!", 540, 250, 150, h("noch") - .05, None, "rot", .02, "pop")
        ruhig(P); nachhall(P)

    def sboden(P, f=.95): himmel(P, (120, 88, 70), (246, 206, 146), 1., -100, 1000); P.trail([(-150 + 1400 * j / 9, 330 - 26 * sn(j / 9 * pi)) for j in range(10)], (210, 236, 255), 7, .55); P.wolken(60, 420, 700, 6, .45, 1.1, 8, (.62, .84, 1.)); see(P, 1010, P.t, ((.60, .80, .98), (.66, .86, 1.), (.72, .90, 1.)))
    def saturn(P, t, oxi):
        h = SA; zq = h("Zerquetscht") - .16; c1, c2 = h[1] - .14, h[2] - .14; Q = P.teil(h.a, zq, None, "links")
        if Q:
            sterne(Q, .9, y1=1250); n0 = h("95") - .30; k = ss(n0 + .95, n0 + 1.5, t); wi = 13 * (1 - eout(k, 2)) + 1.1 * sn(t * 5) * math.exp(-max(0, t - n0 - 1.5) * 2) * (k >= 1); y0 = 1010; tp(Q, "wippe_fuss", 540, y0 + 88, .62, foot=False, sh=.3); tp(Q, "wippe_brett", 540, y0, .92, rot=-wi)
            a = rad(-wi); q = lambda d: (540 + d * cs(a), y0 - 22 + d * sn(a)); x, y = q(-330); e = back((t - h("Saturn") + .15) / .45, 1.4) if t > h("Saturn") - .15 else 0; e > .02 and Q.planet("saturn", x + 20, y - 146, 150 * e, lon=t * 14, lat=9); x, y = q(300); n = erdhaufen(Q, x, y - 2, 15.5, n0, .0125)
            t > n0 and Q.word(f"{n} ERDEN", 805, 470, 92, -9, None, "blau", 0, "pop", maxw=430); Q.word("SATURN", 250, 470, 92, h("Saturn") - .1, None, "gold", .02, "pop", maxw=420); Q.word("GLEICH SCHWER", 540, 250, 120, h("schwer") - .05, None, "gruen", .02, "pop"); oxi()
        Q = P.teil(zq, c1, "rechts", "links")
        if Q: himmel(Q, (30, 18, 40), (120, 70, 64)); k = eout((t - zq) / 1.3, 2); Q.planet("saturn", 540, 40 + 260 * k + 6 * sn(t * 40), 330, lon=t * 12, lat=9); tp(Q, "astronautin_shock", 540, 1165 + 3 * sn(t * 50), .92, foot=True, sh=.5); [Q.trail([(x, 640 + 30 * j + (t * 600 + x) % 60) for j in range(4)], (150, 200, 255), 9, .5) for x in (190, 300, 780, 890)]; Q.word("PLATT?", 540, 330, 230, h("Zerquetscht") + .15, None, "rot", .03, "pop"); oxi()
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:
            sboden(Q); deck(Q, 520, 1085, .82); k = ss(h("wiegst") - .1, h("viel") + .1, t); hz = h("wie") - .3
            tp(Q, "ballonhaus", 262, 1078, .42, foot=True, sh=.3)
            wiegen(Q, 660, 1050, .72, "astronautin_idle" if t < h("fast") else "astronautin_laugh", 70 + 9 * sn((t - h("wiegst")) * 16) * (1 - k) if k > 0 else "? kg", GRUEN if k > .99 else GELB, vor="≈ " if k > .99 else ""); Q.word("NEIN!", 540, 280, 220, h[1] - .08, h("wiegst") - .12, "gruen", .03, "pop"); Q.word("FAST WIE", 540, 225, 116, h("fast") - .1, None, "cream", .02, "pop"); Q.word("ZU HAUSE", 540, 340, 138, h("zu") - .1, None, "gold", .02, "pop"); oxi()
        Q = P.teil(c2, None, "rechts")
        if Q:
            sterne(Q, .9, y1=1300); RS, RE = 376, 40; xs, ys = 700, 990; xe, ye = 150, 1080; k = back((t - c2) / .5, 1.1); sring(Q, xs, ys, RS * cl(k), -1); Q.planet("saturn", xs, ys, RS * cl(k), lon=20 + t * 6, lat=4, rings=False); sring(Q, xs, ys, RS * cl(k), 1); Q.planet("earth", xe, ye, RE, lon=t * 10); m0, m1 = h("weit") - .25, h("Mitte") + .1; d = eout(cl((t - m0) / (m1 - m0)), 1.5); top = ys - RS * .902
            tp(Q, "astronautin_idle" if t < m1 else "astronautin_cheer", xs, top + 8, .52, foot=True, sh=.3); tp(Q, "astronautin_idle", xe, ye - RE + 5, .52, foot=True, sh=.3)
            for (x, y0, y1, col) in ((xe, ye - RE, ye, (90, 150, 255)), (xs, top, ys, (110, 220, 255))):
                yy = lerp(y0, y1, min(1, d * (y1 - y0 + 60) / (y1 - y0))) if x == xe else lerp(y0, y1, d)
                if t > m0: [linie(Q, (x, y0 + 26 * i), (x, min(yy, y0 + 26 * i + 15)), 9, (255, 255, 255), .95) for i in range(int((yy - y0) / 26) + 1)]; q = Q.xy(x, y1); cv2.circle(Q.img, (int(q[0]), int(q[1])), 13 if x == xs else 9, (60, 90, 255), -1, cv2.LINE_AA); cv2.circle(Q.img, (int(q[0]), int(q[1])), 13 if x == xs else 9, (255, 255, 255), 3, cv2.LINE_AA)
            Q.word("SO RIESIG", 540, 240, 140, h("riesig") - .15, h("weit") - .35, "gold", .02, "pop"); Q.word("WEIT WEG VON", 540, 215, 96, h("weit") - .1, None, "cream", .015, "pop"); Q.word("DER MITTE", 540, 320, 132, h("Mitte") - .25, None, "gold", .02, "pop"); Q.tag("Mitte", xs + 150, ys + 20, 48, "rot", h("Mitte") - .1); Q.tag("Erde", xe + 10, ye + 85, 44, "blau", c2 + .3); Q.tag("Saturn", xs + 170, ys + 170, 44, "orange", c2 + .3); oxi()
        ruhig(P); nachhall(P)

    def jboden(P, kopf=True): himmel(P, (84, 44, 50), (226, 148, 104), 1., -100, 1000); P.wolken(150, 400, 760, 7, .42, 1.2, 4, (.52, .68, .98)); see(P, 1015, P.t * 1.6, ((.46, .60, .90), (.54, .70, .98), (.62, .78, 1.)))
    def jupiter(P, t, oxi):
        h = JU; c1, c2 = h[1] - .14, h[2] - .16; tj = h("Jupiter") - .12; dk = h("Wolken") + .02; Q = P.teil(h.a, dk, None, "oben")
        if Q:
            sterne(Q, .9, y1=1250); k = ss(tj, tj + .3, t); Q.halo(540, 680, 760, (255, 170, 100), .4 * k); Q.burst(540, 700, tj + .05, 34, "star", 760, 1.1, 6); Q.planet("jupiter", 540, 680, 400, lon=t * 16, lat=6, a=1.) if k > 0 else None; k < 1 and dunkelplanet(Q, 540, 680, 402, 1 - k); k < .3 and Q.word("?", 540, 600, 360, -9, tj, "gold", inn="pop"); Q.word("JUPITER", 540, 240, 170, tj + .05, None, "gold", .02, "pop"); oxi()
        Q = P.teil(dk, c1, "unten", "links")
        if Q:
            jboden(Q); deck(Q, 560, 1085, .70, 10 * ss(h("177"), h("177") + .9, t)); k = ss(h("177") - .05, h("177") + 1.0, t); wiegen(Q, 580, 1050, .74, "astronautin_idle" if k < .25 else "astronautin_shock" if k < .7 else ("astronautin_schwer", .68), lerp(70, 177, k), ROTZ if k > .99 else GELB, zit=3 * k); zug(Q, 880, 700, 90 + 130 * k, 12 + 10 * k, (80, 110, 255), 2, 66); Q.word("177 KILO!", 540, 250, 176, h("177") + .1, None, "rot", .03, "pop"); k > .7 and schweiss(Q, 580, 660, 1., 5, 130); oxi()
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:
            jboden(Q); deck(Q, 700, 1105, .62); tp(Q, "huckepack", 745 + 2.5 * sn(t * 48), 1095, .60, foot=True, sh=.4); Q.tag("+107 kg", 925, 480, 50, "rot", h("mehr") - .1, None, rot=-5); Q.word("HUCKEPACK", 330, 250, 100, h("Als") + .1, None, "cream", .02, "pop", maxw=560); schweiss(Q, 745, 800, 1., 5, 150); oxi(); Q.folge_schild(330, 690, c1 + .30, 2.3, 44)
        Q = P.teil(c2, None, "unten")
        if Q:
            jboden(Q); deck(Q, 540, 1050, .86); tb = h[2] + .10; e = min(1, (t - c2) / (tb - c2)) if t < tb else 1; oxi(); hantel(Q, 540 + 3 * sn(t * 50), 972 - 520 * (1 - e ** 2), .74, True, schild="wie 253 kg" if t > tb + .25 else None, col="rot", sy=-235); staub(Q, 540, 1070, tb, (.6, .75, 1.)); Q.word("UFF!", 540, 330, 250, h[2] - .02, h("kleb") - .2, "rot", .03, "pop"); Q.word("ICH KLEBE!", 540, 300, 160, h("ICH") - .1, None, "gold", .02, "pop")
        ruhig(P); nachhall(P)

    def sonne(P, t, oxi):
        h = SO; himmel(P, (96, 16, 6), (255, 140, 30), 1., -100, 1100); P.halo(540, 1500, 1500, (255, 200, 90), .6); P.planet("sun", 540, 1690, 760, lon=t * 7, lat=5); r = np.random.default_rng(3)
        for i in range(5): x0 = 60 + 240 * i; hh = 200 + 110 * sn(i * 2.1 + t * .7); P.trail([(x0 + 130 * cs(pi - pi * j / 14), 1010 + 60 * abs(i - 2) - hh * sn(pi * j / 14)) for j in range(15)], (60, 140, 255), 26, .5); P.trail([(x0 + 130 * cs(pi - pi * j / 14), 1010 + 60 * abs(i - 2) - hh * sn(pi * j / 14)) for j in range(15)], (150, 220, 255), 9, .6)
        for i in range(26): u = (t * r.uniform(.4, .9) + r.uniform()) % 1; P.halo(r.uniform(0, 1080) + 30 * sn(t * 3 + i), 1200 - 950 * u, 16, (255, 220, 130), .8 * (1 - u))
        dd = 26 * ss(h("2") - .3, h("2") + .2, t) + 40 * ss(h("Tonnen") + .3, h.z, t); deck(P, 560, 1062 + dd, .72); k = ss(h("würdest") - .1, h("2") + .02, t); tm = h("Tonnen") + .28; v = lerp(177, 1955, k); f = cl((t - tm) / .95) * 38
        sf = .76; zz = 1045 - 18 + dd
        if t < tm: wiegen(P, 560, zz, sf, ("astronautin_schwer", .68), v, (255, 240, 200) if k > .99 else GELB, zit=4)
        else: s = sf * 1.294; tp(P, "waage_schmilzt", 560, zz + 43 * s, s, frame=min(38, int(f)), sh=.3); e = t - tm; P.halo(560, zz + 10, 420, (255, 200, 90), .45 * cl(e * 2)); tp(P, "astronautin_schwer", 560 + 4 * sn(t * 50), zz - 52 * sf + 74 * ss(.25, .8, e), .68 * sf * 1.3, foot=True, sh=.3)
        [zug(P, x, 560, 90 + 170 * k, 14 + 16 * k, (70, 90, 255), 2, 74) for x in (235, 890)] if k > .15 else None
        P.word("SONNE", 540, 235, 150, h.a + .1, h("fast") - .1, "cream", .03, "pop"); P.word("FAST 2 TONNEN", 540, 245, 122, h("fast") + .05, None, "gold", .02, "pop"); oxi(); ruhig(P); nachhall(P)

    def nboden(P, erde=(860, 400, 92)): himmel(P, (4, 5, 18), (24, 24, 56)); sterne(P, 1., 110, 860); erde and (P.halo(erde[0], erde[1], erde[2] * 2.1, (110, 170, 255), .45), P.planet("earth", *erde, lon=20 + P.t * 5, lat=15)); tp(P, "moonfloor", 540, 1347, 1.08)
    def mond(P, t, oxi):
        h = MO; c1, c2, c3 = h[1] - .14, h[2] - .14, h[3] - .22; Q = P.teil(h.a, c1, None, "links")
        if Q:
            nboden(Q, (180, 480, 84)); flirren(Q, .5, (190, 210, 255)); k = ss(h("zeigt") - .25, h("12") - .06, t); wiegen(Q, 560, 1030, .86, "astronautin_idle" if k < .8 else "astronautin_cheer", lerp(70, 12, k), GRUEN if k > .99 else GELB); Q.word("MOND", 540, 235, 150, h.a + .1, h("12") - .25, "cream", .03, "pop"); Q.word("12 KILO", 540, 240, 176, h("12") - .08, None, "gold", .03, "pop"); Q.burst(560, 1130, h("12"), 26, "spark", 400, .8, 2); schnuppe(Q, h.a + .7, 420, 330); oxi()
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:
            nboden(Q, (170, 430, 70)); y0, m = 1105, 178.; j0 = h("Du") + .05; e = max(0, t - j0); z_ = min(2.7, 2.96 * e - .5 * 1.62 * e * e) if e < 1.83 else 2.7 - .81 * (e - 1.83) ** 2; X = 600
            for i in range(4): linie(Q, (400, y0 - i * m), (430 if i else 460, y0 - i * m), 8, (255, 255, 255), .9); Q.label(f"{i} m", 345, y0 - i * m, 46)
            linie(Q, (415, y0), (415, y0 - 3 * m), 8, (255, 255, 255), .9); linie(Q, (450, y0 - .45 * m), (940, y0 - .45 * m), 7, (120, 200, 255), .75); Q.tag("Erde: 0,45 m", 850, y0 - .45 * m, 42, "blau", c1 + .25); huepf(Q, X, y0 - z_ * m, .50, t - j0 + .36, -5 * sn(e)); e > .1 and Q.trail([(X, y0 - 20 - z_ * m * v) for v in np.linspace(0, 1, 9)], (255, 220, 150), 12, .35); staub(Q, X, y0, j0, (.7, .7, .75), 10, 160, 60); Q.tag("2,7 m", 890, y0 - 2.7 * m, 60, "gold", h("meterhoch") + .35); Q.word("METERHOCH", 540, 235, 136, h("meterhoch") - .1, None, "gold", .02, "pop"); oxi()
        Q = P.teil(c2, c3, "rechts", None)
        if Q:
            nboden(Q, (150, 480, 80)); k3 = t > h("17") - .05; buehne(Q, 1140, .74); oxi(); q = 1 + .09 * math.exp(-abs(t - h("17")) * 6); lf = 26 * abs(sn(t * 7)) * (t > h("Kilo")); hantel(Q, 540, 1040 - lf, .74 * q, schild="wie 17 kg" if k3 else "100 kg", col="gruen" if k3 else "gold", sy=-4); Q.word("UND JETZT?", 540, 250, 140, h[2] + .1, h("wie") - .1, "cream", .02, "pop"); Q.word("NUR 17 KILO", 540, 250, 136, h("17") - .1, None, "gold", .02, "pop"); schnuppe(Q, h("Fühlt"), 480, 360)
        Q = P.teil(c3, None, None)
        if Q:
            nboden(Q, (150, 480, 80)); buehne(Q, 1140, .74); Q.strahlen(540, 560, 620, (255, 214, 130), 14, .35 * ss(c3, c3 + .5, t), 12); e = eout((t - c3) / .35, 2); x, y = PL["hand"](t); lean = 3 * sn(t * 3.2); hantel(Q, lerp(540, x, e), lerp(1040, y, e) + 5 * sn(t * 3), lerp(.74, .60, e), rot=lean, schild="wie 17 kg", col="gruen", sy=-118 * e); oxi(); tp(Q, "astronautin_cheer", 930, 1165, .62, foot=True, sh=.3); tp(Q, "pokal", 130, 1130 - 500 * (1 - eout((t - h[3] - .3) / .4, 2)) if t > h[3] + .3 else -900, .50, foot=True, sh=.3); Q.burst(540, 420, c3 + .3, 60, "confetti", 700, 1.9, 7); Q.burst(300, 500, h("Hand") - .1, 50, "confetti", 700, 1.8, 9)
        ruhig(P); nachhall(P)

    def leute(P, froh, t): [tp(P, f"{n}_{b if froh else c}", x, y, s, foot=True, sh=.3, phase=i * .3) for i, (n, b, c, x, y, s) in enumerate((("junge", "cheer", "laugh", 90, 960, .62), ("oma", "wave", "laugh", 245, 930, .62), ("bauer", "cheer", "shock", 835, 930, .62), ("maedchen", "cheer", "laugh", 990, 960, .62)))]
    def ende(P, t, oxi):
        h = EN; c1 = h("Doch") - .16; tk = h("klebt") - .02; wiese(P); leute(P, t < tk, t); buehne(P, 1140, .74)
        if t < c1 + .05: P.word("DER STÄRKSTE!", 540, 250, 124, h("will") - .1, c1 - .1, "gold", .02, "pop"); P.burst(540, 480, h("angeben") - .1, 46, "confetti", 700, 1.6, 4)
        w = 5 * sn(t * 46) * (t > tk); td = h("Doch") - .05
        oxi(); hantel(P, 540 + w, 1040, .74, rot=w * .12, schild="100 kg" if t > td else None, sy=-4)
        if t > tk: schweiss(P, 540, 620, 1., 6, 190); [linie(P, (540 + q * 330 + 34 * j, 1160), (540 + q * 330 + 26 * j, 1160 - 34 - 10 * abs(sn(t * 8 + j))), 13, (255, 190, 90), .9) for q in (-1, 1) for j in (-1, 0, 1)]
        P.word("KLEBT WIEDER!", 540, 260, 130, h("wieder") - .1, None, "rot", .02, "pop"); ruhig(P); nachhall(P)

    PL["hand"] = lambda t: (686, 528)
    J = JU[2] - .16; M3 = MO[3] - .22; tk = EN("klebt") - .02; tb = JU[2] + .10; HO = (540, 1110, .70); mitte = dict(zu=(540, 900))
    return dict(
        mood="upbeat", counter=None, theme=dict(hook="space", erde="gw_tag", mars="mars", saturn="space", jupiter="space", sonne="gw_sonne", mond="space", ende="gw_tag"), trans=dict(erde="left", mars="left", saturn="right", jupiter="left", sonne="left", mond="right", ende="left"),
        scenes=dict(hook=hook, erde=erde, mars=mars, saturn=saturn, jupiter=jupiter, sonne=sonne, mond=mond, ende=ende),
        cam=[(0, (0, 0, 1.0)), (1.6, (0, 0, 1.05), 2.4), (HK[1] - .3, (0, 0, 1.), .4), (HK[1] + .3, (0, 0, 1.04), 4.5), (ER.a - .2, (0, 0, 1.), .4), (ER.a + .3, (0, 0, 1.05), 2.2), (ER[1] - .3, (0, 0, 1.), .4), (MA[2], (0, 0, 1.05), 3.2), (SA.a - .3, (0, 0, 1.), .3), (SA[2] + .1, (0, 0, 1.03), 2.5), (JU.a - .3, (0, 0, 1.), .3), (JU("177"), (0, 0, 1.05), 1.2), (JU[1] - .3, (0, 0, 1.), .3), (SO.a + .3, (0, 0, 1.05), 2.5), (MO.a - .3, (0, 0, 1.), .3), (M3, (0, 0, 1.0), .2), (EN("Doch"), (0, 0, 1.0), .2), (tk + .3, (0, 0, 1.05), 1.6)],
        shake=[(MA("schwer") + .08, 16), (tb, 18), (tk, 14), (ER[0] + .2, 6)], rumble=[(SA("Zerquetscht"), SA[1] - .2, 4), (JU("177"), JU("177") + 1.1, 5), (SO("2"), SO.z - .2, 5)], blur=[], warp=[(.05, .4)], flash=[(JU("Jupiter") - .05, .35)],
        oxi=oxi_plan(V, [(HK.a, (150, 1165, .46), "point", "think", dict(zu=(600, 700))), (HK("177") - .05, None, "shock", "wow", dict(zu=(600, 700))),
                         (HK[1] - .12, HO, "hips", "joy", dict(zu=(540, 600))), (HK("Irgendwo") - .05, None, "up", "joy", dict(zu=(540, 350), huepf=True)), (HK("stemmt") - .05, None, "down", "happy", mitte), (HK("Nur") - .05, None, "shrug", "think", dict(zu=(540, 420))),
                         (ER[0] - .1, (540, 1125, .84), "down", "sad", dict(zu=(540, 900), tilt=6)), (ER[1] - .12, (930, 1165, .42), "pointL", "happy", dict(zu=(540, 760))), (ER("70"), None, "sideL", "joy", dict(zu=(540, 1100))), (ER[2] - .12, (935, 1165, .38), "think", "think", dict(zu=(540, 700))), (ER("Nur"), None, "shock", "wow", dict(zu=(540, 900))),
                         (MA.a, (140, 1165, .42), "side", "happy", dict(zu=(560, 800))), (MA("27"), None, "up", "joy", dict(zu=(560, 900), huepf=True)), (MA[1] - .12, (935, 1165, .36), "pointL", "wow", dict(zu=(500, 700))), (MA("wäre"), None, "up", "joy", dict(zu=(860, 400))), (MA[2] - .12, (540, 1125, .84), "down", "happy", mitte), (MA("38") + .1, None, "down", "sad", dict(zu=(540, 900), tilt=6)), (MA("Für") - .1, None, "down", "sad", dict(zu=(540, 800), tilt=-6)), (MA("schwer") - .02, None, "shock", "wow", mitte),
                         (SA.a, (540, 830, .34), "point", "think", dict(zu=(300, 800))), (SA("95"), None, "up", "wow", dict(zu=(840, 800))), (SA("Zerquetscht") - .46, (160, 1165, .44), "shock", "sad", dict(zu=(540, 300))), (SA[1] - .1, (255, 985, .30), "wave", "joy", dict(zu=(600, 800), legs="tuck")), (SA("zu") - .2, None, "up", "joy", dict(zu=(540, 700), legs="tuck", huepf=True)), (SA[2] - .1, (292, 1165, .30), "side", "wow", dict(zu=(700, 600))), (SA("weit"), None, "point", "think", dict(zu=(700, 900))),
                         (JU.a, (130, 1165, .42), "shock", "wow", dict(zu=(540, 680))), (JU("Jupiter"), None, "up", "wow", dict(zu=(540, 600), huepf=True)), (JU("Wolken") + .02, (140, 1165, .42), "side", "think", dict(zu=(580, 800))), (JU("177") + .3, None, "shock", "wow", dict(zu=(580, 900))), (JU[1] - .1, (130, 1165, .46), "side", "happy", dict(zu=(420, 760))), (JU("Menschen") + .3, None, "side", "wow", dict(zu=(745, 600))),
                         (J, (540, 1090, .74), "up", "wow", dict(zu=(540, 300))), (tb, (762, 1088, .58), "hug", "sad", dict(roll=-84, look=[0, 6], yaw=0)),
                         (SO.a, (140, 1165, .42), "shock", "wow", dict(zu=(560, 800))), (SO("Tonnen"), None, "up", "wow", dict(zu=(600, 600))),
                         (MO.a, (140, 1165, .42), "side", "happy", dict(zu=(560, 800))), (MO("12"), None, "up", "joy", dict(zu=(560, 900), huepf=True)), (MO[1] - .1, (140, 1165, .40), "point", "wow", dict(zu=(600, 500))), (MO[2] - .12, (540, 1125, .84), "down", "think", mitte), (MO("Kilo"), None, "hold", "joy", mitte), (M3, (480, 1140, .84), "stemm", "joy", dict(zu=(700, 480))),
                         (EN.a, (540, 1125, .84), "up", "joy", dict(zu=(540, 500), huepf=True)), (EN("Oxi"), None, "hips", "joy", dict(zu=(540, 700))), (EN("Doch") - .1, None, "down", "happy", mitte), (tk - .05, None, "down", "wow", dict(zu=(540, 900), tilt=6)), (tk + .7, None, "down", "sad", dict(zu=(540, 900), tilt=-5))],
                     props=[["stirnband", 0, T + 1]], start="da"),
        sfx=ton("gewicht-3d", dazu=[(.02, "whoosh", .28)]))
