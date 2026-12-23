"""venus-landung: Extremtest im 3D-Look (23.12.2026). Fall durch die Venus-Atmosphaere mit Hoehenmesser und Temperatur, zurueck auf 55 km.
Zum Wiederverwenden: hoehe() Hoehenmesser am Rand · fallw() Wolken fliegen vorbei · wm() Wolkendecke · loecher() Saeure frisst Loecher in ein Teil · luft() stroemende Luftteilchen · ballon() Wohnung im Ballon."""
import math, cv2, numpy as np, bausteine, ablaeufe
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, prop
sn, cs, pi = math.sin, math.cos, math.pi
S3.THEMES.update(v_wind=((60, 44, 70), (206, 150, 84), (232, 184, 110), (150, 96, 70), (230, 180, 110)), v_saeure=((78, 74, 26), (168, 150, 48), (206, 190, 70), (120, 124, 40), (214, 200, 90)), v_mild=((40, 116, 150), (236, 160, 96), (255, 200, 130), (90, 150, 170), (255, 206, 140)),
                 v_tief=((112, 58, 24), (204, 118, 44), (236, 150, 66), (150, 76, 34), (236, 150, 70)), v_heiss=((92, 26, 16), (206, 78, 26), (240, 110, 40), (140, 40, 26), (240, 110, 50)), v_boden=((84, 32, 14), (214, 112, 40), (236, 136, 54), (150, 66, 26), (230, 130, 60)))
_c = {}

def himmel(P, name, k=1.):
    """Farbverlauf ueber das ganze Bild legen (Name aus THEMES), k = Deckkraft"""
    if k < .01: return
    if name not in _c: a, b = (np.array(S3.THEMES[name][i][::-1], np.float32) for i in (0, 1)); g = np.linspace(0, 1, 1920)[:, None, None]; _c[name] = np.repeat((a * (1 - g) + b * g).astype(np.uint8), 1080, 1)
    G = _c[name]; H, W = P.img.shape[:2]; G = G if G.shape[:2] == (H, W) else cv2.resize(G, (W, H)); cv2.addWeighted(G, k, P.img, 1 - k, 0, P.img)
def fallw(P, tempo=900, n=7, a=.55, farbe=(.72, .92, 1.), gr=1.2, seed=0, y0=-300, H=2300):
    """Wolken fliegen nach oben vorbei (tempo > 0 = wir fallen, < 0 = wir steigen)"""
    r = np.random.default_rng(seed + 5); sp = prop("wolke")["spr"][0]
    for i in range(n): q, s, x, y = r.uniform(.7, 1.35), r.uniform(.8, 1.6) * gr, r.uniform(-80, 1160), r.uniform(0, H); X, Y, z = P.xy(x, (y - P.t * tempo * q) % H + y0); S3.blit(P.img, sp, X, Y, s * z, 0, a, tint=farbe)
def wm(P, y, s=1., dx=0., farbe=(1, 1, 1), a=1., flip=False):
    """Wolkendecke ueber die ganze Breite, y = Oberkante"""
    sp = prop("wolkenmeer")["spr"][0]; X, Y, z = P.xy(540 + dx, y + sp.h * s * .36); S3.blit(P.img, sp, X, Y, s * z, 0, a, sx=-1 if flip else 1, tint=farbe); k = int(Y + (sp.h / 2 - 6) * s * z)
    X0, Y0, z0 = P.fixed.xy(540 + dx, y + sp.h * s * .36); f = cl(1.15 - (abs(X - X0) + abs(Y - Y0)) / 260) * ss(.72, .97, z / z0) * cl((y + 100) / 500)      # Flaeche darunter; beim Wegfahren ausblenden, sonst harter Sprung
    if 0 < k < P.img.shape[0] and f > .02: P.img[k:] = (P.img[k:] * (1 - f) + P.img[k - 1:k].astype(np.float32).mean((0, 1), keepdims=True) * f).astype(np.uint8)
def tiefe(P, y0=1080, k=.36):
    """unteres Bild sanft abdunkeln (Untertitel, Ruhe)"""
    if ("tief", y0, k) not in _c: g = np.clip((np.arange(1920) - y0) / 420, 0, 1); g = g * g * (3 - 2 * g) * k; _c["tief", y0, k] = (1 - g[:, None, None] * np.array((1.15, .85, .62))).astype(np.float32)
    G = _c["tief", y0, k]; a = max(0, min(1920, y0)); P.img[a:1920] = (P.img[a:1920] * G[a:]).astype(np.uint8)
def see(P, y, t, farben=((.80, .93, 1.), (.90, .97, 1.), (1, 1, 1))):
    """drei Wolkenschichten hintereinander"""
    for i, f in enumerate(tuple(farben) + (farben[-2], farben[-1])): wm(P, y + (105 * i if i < len(farben) else 105 * len(farben) + 260 * (i - len(farben) + 1) - 60) + 7 * sn(t * .8 + i * 2), 1.05 + .10 * i, 60 * sn(t * .16 + i * 2.1), f, 1., i % 2 == 1)
def loecher(name, k, n=9, seed=3):
    """Saeure frisst Loecher: Bild 0 eines Teils mit wachsenden Loechern (k = 0..1), Rand gluetht gruen"""
    q = int(cl(k) * 24); key = (name, q)
    if key not in _c:
        prop(name); im = cv2.imread(f"{S3.PROPS}/{name}/0000.png", -1); h, w = im.shape[:2]; r = np.random.default_rng(seed); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); al = im[..., 3].astype(np.float32); pts = [p for p in ((r.uniform(.08, .92) * w, r.uniform(.05, .36) * h) for _ in range(90)) if al[int(p[1]), int(p[0])] > 250][:n]
        for i, (x, y) in enumerate(pts):
            R = w * r.uniform(.045, .085) * eout(cl(q / 24 * 1.7 - i * .075), 2); w_ = np.arctan2(yy - y, xx - x); d = np.hypot(xx - x, yy - y) / (1 + .16 * np.sin(w_ * 3 + i) + .08 * np.sin(w_ * 7 + i * 2))
            if R > 1: g = np.clip(1 - np.abs(d - R - 5) / 9, 0, 1)[..., None]; im[..., :3] = np.clip(im[..., :3] * (1 - g) + np.array((40, 235, 190)) * g, 0, 255); al *= np.clip((d - R) / 2 + .5, 0, 1)
        im[..., 3] = al.astype(np.uint8); _c[key] = S3.Spr(im)
    return _c[key]
def teil_(P, sp, x, y, s, rot=0., a=1., sh=.4, **k):
    X, Y, z = P.xy(x, y); S3.blit(P.img, sp.shadow(), X + 14 * s * z, Y + 26 * s * z, s * z * 4, rot, sh * a); S3.blit(P.img, sp, X, Y, s * z, rot, a, **k)
def rauch(P, x, y, t0, n=9, farbe=(.35, .36, .42), gr=1., dauer=1.5, seed=1, breit=170, hoch=330):
    r = np.random.default_rng(seed); sp = prop("wolke")["spr"][0]
    for i in range(n):
        u = (P.t - t0 - i * .035) / (dauer * r.uniform(.7, 1.2)); dx, dy, s = r.uniform(-1, 1) * breit, -r.uniform(.3, 1) * hoch, r.uniform(.22, .5) * gr
        if 0 < u < 1: X, Y, z = P.xy(x + dx * eout(u), y + dy * eout(u, 2)); S3.blit(P.img, sp, X, Y, s * z * (.35 + .9 * u), 40 * (r.random() - .5), .85 * (1 - u) ** 1.2, tint=farbe)
def pf(P, x, y, rot, s=.3, t0=None, t1=None): P.p("pfeil", x, y, s, t0, t1, rot=rot, frame=0, sh=.35)     # 3D-Pfeil, rot 0 = nach rechts, -90 = nach oben
def flamme(P, x, y, s, i=0): P.p("feuer", x, y + 6 * sn(P.t * 9 + i), s * (1 + .10 * sn(P.t * 13 + i * 2)), None, rot=6 * sn(P.t * 8 + i), anchor="foot", sh=0)
def luft(P, t, k, x=500, y=560, n=230):
    """Luftteilchen stroemen von unten an die Bremsscheibe und um sie herum; k = Dichte 0..1"""
    r = np.random.default_rng(8)
    for i in range(int(20 + (n - 20) * k)):
        x0, y0, q = r.uniform(-20, 1000), r.uniform(0, 1500), r.uniform(.8, 1.2); v = (y0 - t * lerp(900, 330, k) * q) % 1500 + 90; d = x0 - x; e = math.exp(-((v - y) / 210) ** 2) * math.exp(-(d / 210) ** 2); X = x0 + (1 if d > 0 else -1) * 185 * e; X, Y, z = P.xy(X, v); R = 5.5 + 5 * k
        if 0 < Y < 1500: cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(R * 8 * z), (150, 214, 255) if i % 3 else (110, 180, 246), -1, cv2.LINE_AA, 3); cv2.circle(P.img, (int((X - R * .3) * 8), int((Y - R * .3) * 8)), int(R * 2.4), (225, 245, 255), -1, cv2.LINE_AA, 3)
def hoehe(P, km, a=1.):
    """Hoehenmesser am rechten Rand: 0 bis 90 km, Wolkenschicht hell, Zeiger mit Zahl"""
    F = P.fixed; x, y0, y1 = 1022, 1010, 330; Y = lambda k: y0 + (y1 - y0) * k / 90
    if a < .02: return
    if "hm" not in _c:
        w, h, q = 60, 760, 2; m = np.zeros((h * q, w * q, 4), np.uint8); cv2.rectangle(m, (30 * q, 30 * q), (30 * q, (h - 30) * q), (52, 26, 24, 255), 54 * q, cv2.LINE_AA); im = m.copy(); g = lambda k: int((h / 2 + (Y(k) - 670)) * q)
        for i in range(90 * 4): k = i / 4; c = np.array([np.interp(k, [0, 20, 45, 50, 70, 78, 90], v) for v in ((26, 34, 60, 150, 170, 96, 70), (60, 100, 150, 226, 236, 70, 34), (190, 224, 240, 255, 250, 90, 40))]); cv2.rectangle(im, (15 * q, g(k + .25)), (45 * q, g(k)), tuple(int(v) for v in c) + (255,), -1)
        for k in range(0, 91, 10): cv2.line(im, (15 * q, g(k)), ((33 if k % 30 else 45) * q, g(k)), (255, 255, 255, 255), 2 * q, cv2.LINE_AA)
        _c["hm"] = S3.Spr(im)
    X, _, z = F.xy(x, 0, 0); X = x + S3.OX; S3.blit(P.img, _c["hm"], X, 670 + S3.OY, .5, 0, a); yy = Y(km) + S3.OY; tri = np.array([(X - 12, yy), (X - 44, yy - 19), (X - 44, yy + 19)]); cv2.fillPoly(P.img, [np.int32(tri * 8)], (255, 255, 255), cv2.LINE_AA, 3); cv2.fillPoly(P.img, [np.int32((tri * .62 + tri.mean(0) * .38) * 8)], (40, 110, 255), cv2.LINE_AA, 3)
    if km < .5: return
    s = bausteine._tafel(f"{km:.0f} km", "dunkel", 40); S3.blit(P.img, s, X - 44 - s.w / s.q / 2, yy, 1 / s.q, 0, a)
def ballon(P, x, y, s, t, oxi=None, licht=1.):
    """Wohnung im Ballon; oxi = Funktion, die ihn zwischen Zimmer und Huelle zeichnet"""
    P.halo(x, y, 720 * s, (255, 236, 190), .45 * licht); P.p("ballonhaus", x, y, s, None, sh=0); P.halo(x + 330 * s, y - 190 * s, 330 * s, (255, 206, 120), .30 * licht); oxi and oxi(); P.p("ballonhuelle", x, y, s, None, sh=0)
def balken_zeit(P, t, x0, x1, y, k32, k127, t32):
    """Zeitbalken 0-127 min mit Marke bei 32"""
    L = x1 - x0; q = lambda m: x0 + L * m / 127
    def st(a, b, th, c): A, B = P.xy(a, y), P.xy(b, y); cv2.line(P.img, (int(A[0] * 8), int(A[1] * 8)), (int(B[0] * 8), int(B[1] * 8)), c[::-1], int(th * A[2]), cv2.LINE_AA, 3)
    st(x0, x1, 62, (42, 20, 30)); st(x0, x1, 46, (92, 52, 50)); k127 > 0 and st(x0, q(127 * k127), 46, (255, 178, 46)); k32 > 0 and st(x0, q(32 * k32), 46, (80, 206, 120)); P.halo(q(127 * k127), y, 60, (255, 220, 140), .8 * (0 < k127 < 1))
    if t > t32: P.tag("gebaut für 32", max(q(32), x0 + 165), y - 88, 42, "gruen", t32, None)

def direct(V):
    Z = worte(V); T = V.dur; H, SP, SA, MI, SC, HI, BO, DR, RO, WE, BA, EN = (Z[k] for k in ("hook", "sprung", "saeure", "mild", "schirm", "hitze", "boden", "druck", "robo", "wende", "ballon", "ende"))
    alt = st.stars; st.stars = lambda img, t, cx, cy: alt(img, t, cx, cy) if H("Ausser") - .3 < t < SP("In") + .1 else None
    KM = [(0, (90,)), (SP("In") - .1, (70,), .9), (SA.a, (66,), 5.5), (MI("27") - .95, (55,), 1.5), (SC.a + .2, (48,), 2.4), (SC("Weiter") - .1, (30,), 2.2), (HI("20") - .4, (20,), 1.3), (BO.a, (0,), BO("Boden") - BO.a), (WE("Zurück") + .1, (55,), WE("27") + .2 - WE("Zurück"))]      # (Beginn, km, Dauer)
    TS1 = [SP("70") - .2, MI("27") + .55, SC("Fallschirm"), SC("Luft") - .1, HI.a + 1.2, BO("Boden")]; TS2 = [0, WE("27") + .3]      # Stufen-Punkte der Anzeige (Zeiten)
    grad = lambda km: int(round(np.interp(km, (0, 10, 20, 30, 40, 45, 50, 55, 60, 65, 70), (460, 385, 300, 222, 143, 110, 75, 27, -10, -30, -40))))      # Temperatur haengt immer an der Hoehe (Venus-Standardatmosphaere, gerundet)
    def mess(P, t):
        km = track(KM, t)[0]; P.fixed.anzeige([(a, grad(km)) for a in (TS1 if t < WE.a else TS2)], "°C", **({} if t < WE.a else dict(farben=((255, 70, 46), (60, 200, 170))))); hoehe(P, km, ss(SP("In") - .1, SP("70"), t))
    def grund(P, dy=0, **k): P.boden("venusboden", 1370 + dy, 1.08, **k)
    def dunst(P, y=905): P.halo(540, y, 900, (255, 150, 60), .34)

    # ------------------------------------------------ Hook: Tourist auf der Venus, in Sekunden Comic-schwarz; dann der ganze Planet: ein einziger Ort
    def hook(P, t, oxi):
        h = H; sti, sek, aus, ei, o_ = h("stirbst"), h("Sekunden"), h("Ausser"), h("einzigen"), h("Ort")
        Q = P.teil(h.a, aus - .02, None, "zoom")
        if Q:
            dunst(Q); grund(Q); k = ss(sti - .05, sti + .12, t); fx, fy = 500, 1090; Q.halo(fx, 780, 560, (255, 200, 120), .35 + .6 * math.exp(-max(0, t - sti) * 4) * (t > sti))
            sp = prop("sonnenschirm")["spr"][0]; q = lerp(1, .14, k); teil_(Q, sp, fx + 270, fy - 215, .95, 10 + 14 * k, 1, .3, tint=(q, q, q)); q2 = lerp(1, .16, k); teil_(Q, prop("koffer")["spr"][0], fx - 215, fy - 75, .42, -4, 1, .35, tint=(q2, q2, q2))
            po = sti + .34; bx = fx + 6 * sn(t * 2); by = fy - 412      # po = puff, weg ist er; nur die Sonnenbrille faellt herunter
            if t < sti: Q.p("mann_wave", fx, fy, 1.18, None, anchor="foot", sh=.35)
            elif t < po + .06: u = cl((t - sti) / .34); Q.halo(fx, fy - 260, 420, (255, 130, 40), .9 * u); Q.p("mann_shock", fx + 7 * sn(t * 75), fy, 1.18 * (1 - .9 * ss(po - .05, po + .06, t)), None, anchor="foot", sh=.35)
            if t < po: Q.p("sonnenbrille", bx, by, .36, None, frame=0, sh=.2)
            else: e = t - po; q3 = .36; y_ = by + (fy - 30 - by) * (e / q3) ** 2 if e < q3 else fy - 30 - 40 * math.exp(-(e - q3) * 6) * abs(sn((e - q3) * 12)); Q.p("sonnenbrille", fx, y_, .42, None, frame=0, rot=lerp(0, -12, min(1, e / q3)), sh=.35)
            if t > sti: [flamme(Q, fx + 270 + 60 * (i - 1), fy - 330 + 30 * abs(i - 1), .24 + .05 * (i == 1), i) for i in range(3)]; rauch(Q, fx, fy - 170, sti + .02, 26, (.62, .66, .74), gr=2.3, dauer=1.7, breit=190, hoch=300); rauch(Q, fx, fy - 60, po + .25, 8, (.5, .54, .62), gr=.7, dauer=1.3, seed=4, breit=110); Q.burst(fx, fy - 260, sti, 40, "spark", 560, .8, 3, col=((60, 170, 255), (140, 230, 255)))
            Q.word("AUF DER VENUS", 540, 330, 122, -.6, sek - .1, "cream", .02, shine=.35); Q.p("stoppuhr", 215, 470, .42, sek - .12, inn="drop", frame=int((t - sek + .12) * 14)); Q.word("SEKUNDEN!", 560, 330, 150, sek - .1, None, "rot", .025, "pop"); P.extrem("hitze", .25 + .35 * k)
        Q = P.teil(aus - .02, None, "zoom")
        if Q:
            himmel(P, "space", .96 * ss(aus - .34, aus + .16, t)); t > aus and alt(P.img, t, 0, 0); s = 1 + .05 * (t - aus); R = 335 * s; Q.planet("venus", 540, 770, R, lon=20 + 16 * t, lat=6, sun=(-40, 22), glow=(255, 206, 130))
            r = [(-.45, -.35), (.40, .38), (-.28, .45), (.45, -.28), (0, 0)]; d = (o_ - aus - .10) / 5; i = int(cl((t - aus - .05) / d, 0, 4)); u = t - aus - .05 - i * d; fest = i == 4; px, py = 540 + r[i][0] * R * 1.35, 770 + r[i][1] * R * 1.35
            if t > aus + .05: Q.halo(px, py, 200, (255, 214, 90), .9); teil_(Q, prop("pin")["spr"][0], px, py - 88 - 120 * (1 - eout(u / .16)), .55 if fest else .42); Q.word("?", px + 125, py - 130, 170 if fest else 130, aus + .05 + i * d, None, "gold", 0, "pop", wave=9)
            Q.word("AUSSER HIER", 540, 330, 138, aus, None, "gold", .02)
        oxi()

    # ------------------------------------------------ Sprung: aus dem All in den Sturm, so schnell wie ein Rennauto
    def sprung(P, t, oxi):
        h = SP; spr, inn, ra, wi, d3 = h("springen"), h("In"), h("rast"), h("Wind"), h("360")
        Q = P.teil(h.a, inn - .02, None, "oben")
        if Q:
            f = ein((t - spr) / (inn - spr), 2); Q.planet("venus", 540, 1850 - 260 * f, 900 + 180 * f, lon=60 + 3 * t, lat=20, sun=(-46, 30), glow=(255, 206, 130)); vx, vy = 690, 640 + 150 * f; [Q.trail([(vx + j - 40, vy - 700 + 90 * i) for i in range(6)], (190, 220, 255), 7, .5 * f) for j in (-70, 60, 150)]
            Q.halo(vx, vy, 420, (150, 180, 255), .4); Q.p("venera13", vx, vy, .62, None, rot=-14 + 10 * f, sh=.3); Q.word("SPRUNG!", 540, 330, 170, spr - .08, None, "gold", .03)
        Q = P.teil(inn - .02, None, "unten")
        if Q:
            himmel(P, "v_wind", ss(inn - .3, inn + .1, t)); k = ss(ra - .3, wi, t); fallw(Q, 500, 5, .45, (.62, .80, .96), 1.2); P.wolken(700 + 1500 * k, 380, 1150, 7, .60, 1.25, 2, (.70, .88, 1.)); P.wind(330, 1130, int(6 + 12 * k), 2400 + 900 * k, .35 + .4 * k, (190, 226, 255))
            vx = 480 + 40 * sn(t * 1.6) + 26 * sn(t * 31) * k * .3; Q.p("venera13", vx, 590 - 105 * ss(d3 - .3, d3, t), .60 - .12 * ss(d3 - .3, d3, t), None, rot=14 * k + 7 * sn(t * 5) * (.4 + k), sh=.25)
            for i, (n_, s_) in enumerate((("koffer", .34), ("regenschirm", .36), ("zeitung", .30))): u = (t - ra - .12 - i * .28) / .75; 0 < u < 1 and Q.p(n_, -150 + 1400 * u, 420 + 230 * i - 60 * sn(u * 5), s_, None, rot=520 * u * (i > 0), sh=.2)
            if t > d3 - .35:
                x = lerp(-420, 470, eout((t - d3 + .35) / .5)) + 14 * sn(t * 3); Q.p("rennwagen", x, 965 + 5 * sn(t * 38), .80, None, rot=1.5 * sn(t * 4), frame=int(t * 40), sh=.3); [Q.trail([(x - 380 - 260 + 52 * j, 930 + 40 * i + 5 * sn(t * 20 + i)) for j in range(6)], (180, 220, 255), 9, .6) for i in range(3)]
            v = int(360 * ss(d3 - .2, d3 + .75, t)); Q.count(f"{v}", 262, 800, 180, d3 - .2, None); Q.word("km/h", 600, 815, 104, d3 + .3, None, "cream", .02, "pop")
        mess(P, t); oxi()

    # ------------------------------------------------ Saeurewolken: boese Tropfen fressen den Schirm
    def saeure(P, t, oxi):
        h = SA; wo, tr, sw, o1, scm = h("Wolken"), h("Tröpfchen"), h("Schwefelsäure"), h[1], h("Schirm")
        fallw(P, 520, 9, .70, (.42, .86, .90), 1.5, 3); g = ss(o1 - .3, o1 + .1, t); sx, sy, sc = lerp(400, 345, g), lerp(735, 500, g), lerp(.86, .92, g); k = ss(sw - .2, scm + .3, t); ex = ss(h.a, wo, t); P.halo(sx, sy, 520, (220, 255, 120), .3)
        r = np.random.default_rng(12)
        for i in range(16):
            per = .85 + .3 * r.random(); ph = r.random(); x0 = r.uniform(-330, 330); u = (t / per + ph) % 1; ts = t - u * per; q = .30 + .16 * r.random(); yt = sy - 150 * sc + abs(x0) * .40
            if ts < tr - .75: continue
            if abs(x0) < 215 * sc: y = lerp(-140, yt, u / .72); u < .72 and P.p("saeuretropfen", sx + x0, y, q, None, sh=.2, phase=i * .3); u >= .72 and P.burst(sx + x0, yt, ts + .72 * per, 9, "spark", 150, .35, i, col=((60, 240, 190), (120, 255, 230)))
            else: P.p("saeuretropfen", sx + x0 * 1.6 + 60, lerp(-140, 1400, u), q, None, sh=.2, phase=i * .3)
        sp = loecher("regenschirm", k); teil_(P, sp, sx, sy, sc * ex, 5 * sn(t * 2.4) + 7 * (1 - g))
        if k > .05: rauch(P, sx, sy - 90, sw - .1 + int((t - sw + .1) / .7) * .7, 7, (.45, .92, .86), .7, 1.0, int(t / .7), 200, 190)
        P.p("saeuretropfen", 775, 720 + 14 * sn(t * 3), 1.18, sw - .2, o1 - .2, rot=8 * sn(t * 4), inn="drop"); P.tag("Schwefelsäure", 735, 1010, 52, "gruen", sw - .05, o1 - .2, rot=-4); P.p("warnung", 760, 640, .60, o1 + .15, rot=5 * sn(t * 5)); P.word("ÄTZEND!", 755, 890, 104, o1 + .5, None, "cream", .03, "pop", maxw=390)
        wm(P, 1190, 1.1, 40 * sn(t * .5), (.42, .80, .86)); wm(P, 1480, 1.25, 50 * sn(t * .4 + 2), (.50, .88, .92), 1., True); mess(P, t); oxi()

    # ------------------------------------------------ 55 km: ploetzlich Ferien
    def mild(P, t, oxi):
        h = MI; pl, z27, gr, stn, fa, we = h("plötzlich"), h("27"), h("Grad"), h("Strand"), h("fallen"), h("weiter"); f = 1700 * ein((t - fa + .02) / .62, 2)
        P.halo(840, 360, 620, (255, 236, 180), .55); P.sonne(850, 350 - f * .3, 80, a=.9) if f < 1500 else None; fallw(P, 60 + 0 * f, 4, .5, (.92, .97, 1.), .9, 7, 250, 900) if t < fa else fallw(P, 2600, 9, .75, (.86, .95, 1.), 1.5, 8)
        see(P, 905 - f, t); tiefe(P); y = 1000 - f + 6 * sn(t * 1.7)
        P.p("sonnenschirm", 645, y - 215, 1.0, stn - .55, inn="drop", rot=-5); P.p("liegestuhl", 545, y - 95, .66, pl - .25, inn="drop"); P.p("kokosdrink", 815, y - 40, .42, stn - .15, inn="drop"); P.p("badeente", 300, y + 60, .40, stn + .1, inn="drop", rot=5 * sn(t * 3))
        P.count("27 °C", 425, 400 - f, 210, z27 - .1, None); P.burst(480, 440, z27, 34, "star", 420, .8, 5, size=.6); P.word("WIE AM STRAND", 400, 560 - f, 96, stn - .55, None, "cream", .02, maxw=620)
        if t > fa: P.wind(300, 1200, 0); [P.trail([(x, 1700 - ((t - fa) * 3600 + 260 * i) % 1900 + 34 * j) for j in range(5, -1, -1)], (225, 245, 255), 8, .55) for i, x in enumerate((90, 250, 420, 640, 800, 930))]
        mess(P, t); oxi()

    # ------------------------------------------------ Fallschirm weg, dicke Luft bremst
    def schirm(P, t, oxi):
        h = SC; wi, fs, ab, we, br, di = h("wirft"), h("Fallschirm"), h("ab"), h("Weiter"), h("bremst"), h("dicke"); k = ss(we - .2, di + .3, t); himmel(P, "v_heiss", .65 * k); fallw(P, 330, 6, .5 * (1 - k), (.50, .76, .96), 1.3, 11)
        los = max(0, t - ab + .05); vx = 480 + 16 * sn(t * 1.3); vy = 800 + 60 * ein(min(1, los * 2.2), 2) * (1 - k) - 50 * k + 7 * sn(t * 2); rot = 6 * sn(t * 1.7) * (1 - k); luft(P, t, k, vx, vy - 60) if t > ab else None
        fx, fy, fr = vx + 260 * los + 30 * sn(los * 6), 470 - 900 * los * los - 160 * los, 24 * los; los < 1.4 and P.p("fallschirm", fx, fy, 1.18, None, rot=fr + rot * .6, sh=.3); P.halo(vx, vy, 520, (255, 190, 110), .35); P.p("venera13", vx, vy, .74, None, rot=rot, sh=.35)
        P.burst(vx, vy - 330, ab - .05, 26, "spark", 300, .5, 4, col=((90, 200, 255), (220, 245, 255))); P.word("TSCHÜSS, SCHIRM!", 480, 320, 100, ab - .12, br - .25, "cream", .015, maxw=820)
        for i, d in enumerate((-250, 0, 250)): q = br + .10 * i; w = 22 * sn(t * 7 + i); pf(P, vx + d, 1085 + w, -90, .30, q)
        P.word("DICKE LUFT", 480, 330, 142, di - .12, None, "gold", .025, maxw=840); mess(P, t); oxi()

    # ------------------------------------------------ 300 Grad gegen Backofen, dann Pizza-Oxi
    def hitze(P, t, oxi):
        h = HI; d3, gr, he, bk, o1, piz = h("300"), h("Grad"), h("Heisser"), h("Backofen"), h[1] - .10, h("Pizza")
        Q = P.teil(h.a, he - .12, None, "links")
        if Q:
            vx, vy = 480, 740 + 10 * sn(t * 2); Q.halo(vx, vy, 620, (255, 120, 40), .7); fallw(Q, 300, 5, .28, (.30, .52, .96), 1.2, 13); Q.p("venera13", vx, vy + 40, .72, None, rot=3 * sn(t * 1.6), sh=.35)
            for i in range(9): u = (t * .9 + i / 9) % 1; s = -1 if i % 2 else 1; Q.trail([(vx + s * (150 + 22 * (i % 4)) + 14 * sn((u * 9 + j * .5) + i), vy + 330 - 720 * u - 26 * j) for j in range(6, -1, -1)], (255, 170, 80), 10, .55 * sn(pi * u))
            Q.count("300 °C", 480, 335, 190, d3 - .1, None, "rot"); Q.burst(480, 340, d3, 26, "spark", 480, .6, 6, col=((40, 140, 255), (120, 220, 255)))
        Q = P.teil(he - .12, o1, "rechts", "links")
        if Q:
            Q.halo(280, 760, 420, (255, 90, 40), .7); Q.halo(690, 780, 400, (255, 190, 110), .4); b = 1 + .02 * sn(t * 20) * (t > bk); Q.p("kuechenofen", 630, 790, .60 * b, he, inn="drop", rot=1.6 * sn(t * 24) * ss(bk, bk + .2, t)); Q.p("thermometer", 280, 760, 1.12, None, sh=.4, frame=0); A, B = Q.xy(280, 930), Q.xy(280, 930 - 340 * ss(he, bk, t)); cv2.line(P.img, (int(A[0] * 8), int(A[1] * 8)), (int(B[0] * 8), int(B[1] * 8)), (62, 52, 232), 24, cv2.LINE_AA, 3); [flamme(Q, 200 + 80 * i, 1105, .34 + .06 * (i == 1), i) for i in range(3)]
            Q.tag("300 °C", 270, 400, 76, "rot", he - .1, None, rot=-3); Q.tag("250 °C", 650, 400, 66, "blau", bk - .1, None, rot=3); Q.word(">", 480, 400, 150, bk + .1, None, "gold", 0, "pop"); Q.tag("Backofen", 640, 1085, 46, "weiss", bk - .05, None)
        Q = P.teil(o1, None, "unten")
        if Q:
            Q.halo(420, 700, 620, (255, 170, 80), .8); s = 1.42 + .03 * sn(t * 6); Q.p("pizza", 430, 770, s, None, rot=4 * sn(t * 2.2), sh=.5, frame=0)
            for i in range(6): u = (t * .7 + i / 6) % 1; Q.trail([(170 + 110 * i + 16 * sn(u * 8 + j * .5 + i), 620 - 330 * u - 24 * j) for j in range(6, -1, -1)], (255, 236, 210), 12, .5 * sn(pi * u))
            [Q.p("tomate" if False else "feuer", x, 1130 + 6 * sn(t * 9 + x), .36, None, anchor="foot", sh=0, rot=5 * sn(t * 8 + x)) for x in (640, 740, 840)]; Q.word("MAMMA MIA!", 480, 330, 132, piz - .1, None, "gold", .02, "pop", maxw=830)
        P.extrem("hitze", .30 + .25 * ss(h.a, d3, t)); mess(P, t); oxi()

    # ------------------------------------------------ Landung, 460 Grad, Blei schmilzt
    def boden(P, t, oxi):
        h = BO; bo, v4, gr, hi, sm, bl = h("Boden"), h("460"), h("Grad"), h("Hier"), h("schmilzt"), h("Blei")
        Q = P.teil(h.a, hi - .1, None, "links")
        if Q:
            dunst(Q); grund(Q); y = lerp(300, 1120, cl((t - h.a) / (bo - h.a)) ** 1.15) if t < bo else 1120 + 12 * math.exp(-(t - bo) * 7) * sn((t - bo) * 26); Q.halo(480, 830, 520, (255, 170, 90), .4)
            Q.p("venera13_licht", 480, y, .80, None, anchor="foot", frame=0, sh=.45)
            for s in (-1, 1): rauch(Q, 480 + s * 190, 1130, bo, 13, (.32, .55, .82), .95, 1.7, 5 + s, 330, 150)
            Q.count("460 °C", 480, 335, 200, v4 - .1, None, "rot")
        Q = P.teil(hi - .1, None, "rechts")
        if Q:
            dunst(Q); grund(Q); f = 38 * ss(sm - .05, h.z - .25, t); Q.halo(540, 850, 480, (255, 130, 60), .5); Q.p("bleisoldat", 540 + 4 * sn(t * 50) * (0 < t - sm < .6), 1140, 1.0, None, anchor="foot", frame=f, sh=.45); rauch(Q, 540, 1000, sm + .1, 10, (.8, .84, .9), .7, 1.4, 9, 190, 330)
            Q.tag("Blei", 775, 560, 70, "grau", hi, None, rot=6); Q.word("SCHMILZT!", 480, 335, 142, sm - .05, None, "rot", .02, maxw=820); [flamme(Q, x, 1190, .26, x) for x in (290, 850)]
        P.extrem("hitze", .42); mess(P, t); oxi()

    # ------------------------------------------------ Druck: Dose, dann schwerer Mann auf dem Fingernagel
    def druck(P, t, oxi):
        h = DR; dr, n9, al, fi, sw, ma = h("drückt"), h("90-mal"), h("Als"), h("Fingernagel"), h("schwerer"), h("Mann")
        Q = P.teil(h.a, al - .12, None, "oben")
        if Q:
            dunst(Q); grund(Q); k = ss(dr - .05, dr + .95, t); b = 20 * abs(sn(t * 5)); Q.halo(540, 820, 430, (255, 180, 110), .4); Q.p("dose", 540 + 5 * sn(t * 70) * (0 < k < 1), 1130, 1.02, h.a + .02, anchor="foot", inn="drop", frame=29 * k, sh=.45)
            for i, w in enumerate((180, 0, 90, 215, 325)): R0 = lerp(400, 290, k) + b; a_ = math.radians(w); pf(Q, 540 + R0 * cs(a_), 850 - R0 * sn(a_) * .85, 180 - w, .30, dr - .30 + .06 * i)
            Q.word("90-MAL", 480, 335, 200, n9 - .1, None, "gold", .02, maxw=840); Q.burst(540, 840, dr + .5, 26, "spark", 380, .5, 7, col=((90, 190, 255), (230, 245, 255)))
        Q = P.teil(al - .12, None, "rechts")
        if Q:
            himmel(P, "v_tief", .55); ld = sw - .02; e = t - ld - .30; dip = (26 * (1 - math.exp(-e * 9) * cs(e * 20))) if e > 0 else 0; fx, fy = 720, 1040 + dip; Q.halo(320, 940, 420, (255, 210, 150), .45); Q.p("finger", fx, fy, .98, None, rot=-3 * min(1, dip / 26), sh=.4); nx, ny = fx - 392, fy - 62
            Q.p("schwerer_mann", nx, ny + (0 if e > 0 else 0), .92, ld, anchor="foot", inn="drop", sh=.35); e > 0 and [Q.burst(nx + s * 90, ny, ld + .3, 14, "star", 230, .6, 3 + s, size=.5) for s in (-1, 1)]
            if fi - .15 < t < ld + .15: pf(Q, nx, ny - 150 + 14 * sn(t * 9), 90, .36, fi - .15)
            Q.word("PRO FINGERNAGEL", 480, 335, 108, fi - .1, None, "cream", .015, maxw=830); Q.tag("94 kg", 670, 505, 92, "rot", ma - .12, None, rot=5)
        mess(P, t); oxi()

    # ------------------------------------------------ Rekord-Roboter: 127 statt 32 Minuten, Farbfoto, Lichter aus
    def bodenfoto(P, x, y, s, rot, dev):
        P.halo(x, y, 900 * s, (255, 236, 200), .55 * dev); P.p("sofortbild", x, y, s, None, rot=rot, sh=.5); n = 300
        if "foto" not in _c:
            im = np.zeros((1920, 1080, 3), np.uint8); g = np.linspace(0, 1, 1920)[:, None, None]; im[:] = (np.array((40, 130, 220)) * (1 - g) + np.array((60, 170, 246)) * g).astype(np.uint8); R = S3.Pen(None, im, 0., (0, 0, 1, 0, 0)); R.fixed = R; R.p("venusboden", 540, 1330, 1.08, None, sh=0, rot=-7)
            for q_ in range(-9, 10): a = -pi / 2 + q_ * .105; c = np.array((560 + 560 * cs(a), 1800 + 360 * sn(a))); u = np.array((cs(a), sn(a) * .64)); w = np.array((-sn(a), cs(a) * .64)); cv2.fillPoly(im, [np.int32([c - w * 26, c + w * 26, c + u * 62])], (120, 128, 140), cv2.LINE_AA)
            cv2.ellipse(im, (560, 1812), (560, 360), 0, 180, 360, (92, 100, 112), 64, cv2.LINE_AA); cv2.ellipse(im, (560, 1800), (560, 360), 0, 180, 360, (176, 190, 206), 34, cv2.LINE_AA); cv2.ellipse(im, (770, 1240), (58, 30), -8, 0, 360, (80, 92, 110), -1, cv2.LINE_AA); cv2.ellipse(im, (768, 1230), (58, 30), -8, 0, 360, (190, 202, 216), -1, cv2.LINE_AA); q = im[880:1480, 240:840]; _c["foto"] = cv2.resize(q, (n, n), interpolation=cv2.INTER_AREA)
        q = np.clip((_c["foto"].astype(np.float32) - 105) * 1.55 + np.array((120, 160, 175), np.float32), 0, 255); d = np.array((60, 52, 48), np.float32); q = d * (1 - dev) + q * dev; sp = S3.Spr(np.dstack([q, np.full((n, n), 255.)]).astype(np.uint8)); r = math.radians(rot); X, Y, z = P.xy(x + 79 * s * sn(r), y - 79 * s * cs(r)); S3.blit(P.img, sp, X, Y, 344 * 2.18 / n * s * z, rot)
    def robo(P, t, oxi):
        h = RO; re, ro, m1, mi, ge, z32, l2, fu, fo, da, sl = h("Rekord"), h("Roboter"), h("127"), h("Minuten"), h("Gebaut"), h("32"), h[1], h("funkte"), h("Farbfotos"), h("Dann"), h("Schluss")
        g = ss(l2 - .25, l2 + .2, t); tanz = ss(mi - .1, mi + .1, t) * (1 - ss(l2 - .5, l2 - .3, t)); aus = t > da + .12; vx, vy, vs = lerp(480, 280, g), lerp(1045, 1120, g), lerp(.62, .62, g); vx = lerp(vx, 480, ss(da - .35, da, t)); dunst(P); grund(P); P.halo(vx, 830, 470, (255, 200, 120), .45 * (not aus)); vy -= 26 * abs(sn(t * 8)) * tanz; P.p("venera13_licht", vx, vy, vs, None, anchor="foot", rot=3 * sn(t * 8) * tanz, frame=1 if aus else 0, sh=.45)
        if not aus: [P.halo(vx + s * 84 * vs, vy - 435 * vs, 110, (90, 200, 255), .55 + .2 * sn(t * 5)) for s in (-1, 1)]
        if not aus:
            for i in range(12): u = (t * .85 + i / 12) % 1; x = 60 + 78 * i; P.trail([(x + 16 * sn(u * 9 + j * .5 + i), 1150 - 760 * u - 26 * j) for j in range(6, -1, -1)], (255, 170, 80), 10, .42 * sn(pi * u))
        if t < l2:
            P.p("krone", vx - 14, vy - 915 * vs + 5, .32, re - .1, l2 - .35, inn="drop", rot=5 * sn(t * 3)); m = int(127 * ss(ro + .1, mi + .1, t)); P.count(f"{m}", 330, 318, 180, ro, l2 - .3); P.word("MIN", 650, 332, 108, ro + .1, l2 - .3, "cream", .02, "pop"); P.p("stoppuhr", 780, 640, .50, ro - .1, l2 - .3, frame=int((t - ro) * 26) if t < mi else 0, inn="drop")
        P.burst(480, 420, mi - .05, 44, "confetti", 620, 1.5, 9)
        Q = P.teil(ro - .1, l2 - .1, "unten", "unten")
        if Q: balken_zeit(Q, t, 130, 860, 1090, ss(ge - .1, z32, t), ss(ro + .1, mi + .1, t), z32 - .25); Q.word("4x", 752, 1000, 120, z32 + .35, None, "gold", .02, "pop")
        if t > fu - .15 and not aus:
            for i in range(4): u = ((t - fu) * .9 + i / 4) % 1; R = 60 + 420 * u; P.trail([(vx + R * cs(a), vy - 960 * vs + R * sn(a)) for a in np.linspace(-1.25, .35, 22)], (110, 220, 255), 12, .9 * (1 - u) * ss(fu - .15, fu, t))
        if t > fo - .35: e = eout((t - fo + .35) / .45); x = lerp(vx, 650, e); y = lerp(500, 690, e); f = ss(da + .05, da + .40, t); y -= 950 * ein(f, 2); y > -500 and bodenfoto(P, x, y, .52 * e + .02, 6 + 60 * (1 - e) + 2 * sn(t * 2), ss(fo - .25, fo + .30, t))
        P.word("FARBFOTO!", 480, 335, 140, fo - .1, da - .15, "gold", .02, maxw=820); P.extrem("dunkel", .62 * ss(da + .05, da + .35, t)); rauch(P, vx, vy - 520 * vs, da + .15, 12, (.30, .32, .38), .85, 1.6, 6, 120, 420); P.word("SCHLUSS.", 480, 335, 170, sl - .1, None, "rot", .025, maxw=820)
        P.extrem("hitze", .25 * (1 - ss(da, da + .3, t))); mess(P, t); oxi()

    # ------------------------------------------------ Zurueck auf 55 km: kein Druckanzug, nur Maske und Regenmantel
    def wende(P, t, oxi):
        h = WE; ei, o_, zu, z27, l2, ke, dr, lu, at, sch, sr = h("eine"), h("Ort"), h("Zurück"), h("27"), h[1] - .1, h("keinen"), h("Druckanzug"), h("Luft"), h("Atmen"), h("Schutz"), h("Säure"); k = ss(zu + .1, z27 + .5, t); himmel(P, "v_mild", k); nacht = .62 * (1 - ss(h.a + .05, h.a + .55, t))
        Q = P.teil(h.a, l2, None, "links")
        if Q:
            f = 1700 * ein((t - zu) / .5, 2); f < 1690 and (dunst(Q, 905 + f), grund(Q, f)); v = ss(zu + .1, zu + .5, t) * (1 - ss(z27 + .3, z27 + .75, t))
            if t > zu: fallw(Q, -2700 * v if False else -2400, 9, .75 * max(v, .0), (.80, .92, 1.), 1.5, 8); [Q.trail([(x, ((t - zu) * 3400 + 290 * i) % 1900 - 260 + 34 * j) for j in range(6)], (225, 245, 255), 8, .55 * v) for i, x in enumerate((80, 230, 400, 600, 780, 930))]
            c = ss(z27 + .1, z27 + .7, t); c > 0 and t < l2 and (see(Q, lerp(1500, 1010, eout(c)), t), tiefe(P, 1080, .36))
            if t < zu + .3: Q.p("landkarte" if False else "lupe", 480 + 150 * sn(t * 3.4), 760 - f * .6 + 60 * cs(t * 4.2), .85, ei - .2, rot=12 * sn(t * 3)); Q.word("DER EINE ORT?", 480, 335 - f, 124, ei - .1, None, "gold", .02, maxw=830)
            Q.p("pin", 480, 800 + 10 * sn(t * 2), 1.05, z27 + .2, inn="pop"); Q.halo(480, 760, 420, (255, 226, 130), .7 * ss(z27 + .2, z27 + .5, t)); Q.count("27 °C", 480, 380, 220, z27 - .1, None); Q.tag("55 km: HIER!", 545, 1075, 72, "orange", h("Grad") - .05, None, rot=5); Q.burst(480, 420, z27 + .1, 34, "confetti", 560, 1.1, 5)
        Q = P.teil(l2, None, "rechts")
        if Q:
            see(Q, 1010, t); tiefe(P, 1080, .36); g = ss(lu - .35, lu, t); ax, ay, s = lerp(480, 190, g), lerp(745, 620, g), lerp(1.02, .56, g); Q.halo(ax, ay, 560 * s, (200, 230, 120), .4); Q.p("druckanzug", ax, ay, s, h[1] - .05, inn="drop"); Q.p("verbot", ax, ay, s * 1.02, dr + .15, inn="pop"); Q.word("KEIN DRUCKANZUG", 480, 335, 108, ke - .05, lu - .25, "cream", .015, maxw=830)
            if t > lu - .2: Q.halo(490, 800, 300, (120, 200, 255), .5); Q.p("atemmaske", 490, 790, .56, lu - .15, inn="drop"); Q.tag("Atemluft", 450, 1000, 44, "blau", at - .1, None); Q.p("haken", 600, 625, .30, at + .1)
            if t > sch - .2:
                Q.halo(790, 810, 320, (255, 220, 90), .5); Q.p("regenmantel", 795, 815, .58, sch - .15, inn="drop"); Q.tag("Säureschutz", 785, 1050, 42, "gold", sr - .1, None); Q.p("haken", 905, 680, .30, sr + .1)
                for i in range(4): u = (t - sch - .12 * i) / .42; 0 < u < 1 and Q.p("saeuretropfen", 720 + 60 * i + (90 * (i - 1.5) * max(0, u - .6)), lerp(300, 660, u / .6) if u < .6 else 660 - 200 * sn((u - .6) / .4 * pi * .6), .26, None, sh=.2, rot=(i - 1.5) * 90 * max(0, u - .6), a=1 - ss(.85, 1, u))
            Q.word("DAS REICHT!", 480, 335, 128, lu - .1, None, "gruen", .02, maxw=830)
        P.extrem("dunkel", nacht)
        mess(P, t); oxi()

    # ------------------------------------------------ Ballon voll Atemluft schwebt von selbst
    MOL = np.random.default_rng(31).uniform(0, 1, (26, 5))
    def mole(P, t, bx, by, R, innen, n, a):
        for i in range(n):
            q = MOL[i + (12 if innen else 0)]; w = 6.283 * q[0] + t * (.35 + .3 * q[1]) * (1 if i % 2 else -1); r = R * (.28 + .58 * q[2]) if innen else R * (1.14 + .34 * q[2]); x, y = bx + r * cs(w), by - (R * .12 if innen else 0) + r * sn(w) * (.72 if innen else 1); innen or not 20 < x < 940 or y > 1260 or y < 280 or None
            if innen or (20 < x < 930 and 270 < y < 1230): P.p("stickstoff" if innen else "co2", x, y, .30 if innen else .24, None, rot=60 * t * (q[3] - .5) + 360 * q[4], sh=.15, a=a)
    def ballon_(P, t, oxi):
        h = BA; ba, at, sw, vo, du, wo = h("Ballon"), h("Atemluft"), h("schwebt"), h("selbst"), h("Du"), h("wohnen"); e = back((t - h.a) / .7, 1.1); bx, by, bs = 480, lerp(1500, 770, e) + 14 * sn(t * 1.6) - 40 * ss(sw - .1, vo, t), .72; R = 1.985 * 282 * bs; himmel(P, "v_mild", 1 - ss(h.a + .1, h.a + .8, t))
        fallw(P, 120, 5, .6, (.86, .95, 1.), 1.1, 17, 200, 1300); see(P, 1130, t, ((.80, .93, 1.), (.92, .98, 1.))); tiefe(P); mole(P, t, bx, by, R, False, 8, ss(at, at + .4, t)); ballon(P, bx, by, bs, t, oxi); mole(P, t, bx, by, R, True, 9, ss(at - .2, at + .2, t) * (1 - ss(du - .1, du + .3, t)))
        P.tag("Atemluft: leicht", 480, by - 235, 50, "blau", at - .1, du - .1); P.tag("Venusluft: schwer", 255, 1105, 46, "rot", at + .45, du - .1, rot=-3)
        [t > sw - .05 + .1 * i and t < du + .1 and pf(P, x, 930 - 26 * abs(sn(t * 5)), -90, .26, sw - .05 + .1 * i, du) for i, x in enumerate((75, 880))]
        P.word("SCHWEBT!", 480, 325, 140, sw - .1, du - .15, "gold", .02, maxw=820); P.word("ZUHAUSE", 480, 325, 160, wo - .15, None, "cream", .02, "pop", maxw=820); P.burst(bx, by, wo, 18, "heart", 420, 1.1, 6, size=.6); mess(P, t)

    # ------------------------------------------------ Ende: oben schwebt der Ballon, tief unten steht die Sonde
    def ende(P, t, oxi):
        h = EN; la, ve, ga, ke, o1 = h("Landung"), h("Venus"), h("Gar"), h("keine"), h[1] - .08
        Q = P.teil(h.a, o1, None, "zoom")
        if Q:
            himmel(P, "v_heiss", 0); g = np.linspace(0, 1, 6); k = ss(la - .3, la + .3, t); y = lerp(0, -60, k)
            if "ab" not in _c: a = np.zeros((1920, 1), np.float32); a[760:1010, 0] = np.linspace(0, 1, 250); a[1010:] = 1; _c["ab"] = a[..., None]
            G = np.array((26, 74, 190), np.float32); q = _c["ab"]; q = q if q.shape[0] == P.img.shape[0] else cv2.resize(q[..., 0], (1, P.img.shape[0]))[..., None]; P.img[:] = (P.img * (1 - .85 * q) + G * .85 * q).astype(np.uint8)
            Q.p("venusboden", 540, 1420, 1.08, None, sh=0); vx = 700; Q.halo(vx, 1060, 260, (255, 120, 50), .6 + .2 * sn(t * 4)); Q.p("venera13_licht", vx, 1160, .30, None, anchor="foot", frame=1, sh=.4); rauch(Q, vx, 1010, la + int(max(0, t - la) / .8) * .8, 6, (.3, .34, .42), .45, 1.1, 3, 40, 170)
            sp = prop("wolke")["spr"][0]; [S3.blit(P.img, sp, *Q.xy(-40 + 165 * i + 26 * sn(t * .5 + i * 2 + n_), 800 + 62 * n_ + 16 * sn(i * 2.7 + n_))[:2], (.72 + .14 * sn(i * 1.9 + n_)) * Q.cam[2], 0, 1., tint=((.62, .80, .97), (.80, .92, 1.))[1 - n_]) for n_ in (0, 1) for i in range(8)]
            bx, by = 290, 610 + 12 * sn(t * 1.7); ballon(Q, bx, by, .34, t); Q.word("LANDEN?", 480, 335, 140, la - .1, ga - .3, "cream", .02, maxw=830); Q.strike(vx, 1040, 330, -28, ga - .02); Q.strike(vx, 1040, 330, 28, ga + .10); Q.burst(bx, by, ke, 26, "star", 300, .8, 4, size=.5)
        Q = P.teil(o1, None, "zoom")
        if Q: see(Q, 1050, t); tiefe(P); bx, by = 470, 780 + 8 * sn(t * 1.6); ballon(Q, bx, by, .80, t); Q.p("kokosdrink", 745, 1010, .40, o1 + .15, inn="drop"); Q.burst(bx, by - 100, h("oben"), 22, "heart", 460, 1.0, 8, size=.6)
        P.word("GAR KEINE!", 480, 330, 146, ga - .1, h("hier"), "gold", .02, maxw=830); mess(P, t); oxi()

    L_ = (150, 1165, .42); R_ = (850, 1165, .40)
    return dict(
        mood="suspense", counter=None, theme=dict(hook="v_heiss", sprung="space", saeure="v_saeure", mild="v_mild", schirm="v_tief", hitze="v_heiss", boden="v_boden", druck="v_boden", robo="v_boden", wende="v_boden", ballon="v_mild", ende="v_mild"),
        trans=dict(sprung="zoom", saeure="up", mild="up", schirm="up", hitze="up", boden="up", druck="left", robo="left", wende="right", ballon="up", ende="zoom"),
        scenes=dict(hook=hook, sprung=sprung, saeure=saeure, mild=mild, schirm=schirm, hitze=hitze, boden=boden, druck=druck, robo=robo, wende=wende, ballon=ballon_, ende=ende),
        cam=[(0, (0, 0, 1.0)), (H("stirbst"), (0, -10, 1.05), .3), (H("Ausser"), (0, 0, 1.0), .3), (SP.a, (0, 0, 1.0), .01), (BO.a, (0, 0, 1.0), .01), (BO("Hier") - .1, (0, 0, 1.05), 2.), (DR.a, (0, 0, 1.0), .01), (RO.a, (0, 0, 1.0), .01), (RO("Roboter"), (0, 0, 1.05), 2.6), (RO[1] - .2, (0, 0, 1.0), .5), (RO.z - .1, (0, -10, 1.07), 1.4), (WE.a, (0, 0, 1.0), .01)],
        shake=[(H("stirbst"), 14), (SP("springen"), 7), (SA("Schwefelsäure"), 8), (SC("ab"), 9), (HI("300") + .4, 10), (BO("Boden"), 20), (DR("drückt"), 14), (DR("schwerer") + .28, 22), (RO("Dann"), 10), (EN("Gar"), 9)],
        rumble=[(SP("rast"), SP.z - .1, 4), (MI("fallen"), MI.z, 6), (WE("Zurück"), WE("27") + .4, 5)], blur=[(H("Ausser") - .3, H("Ausser") + .1), (MI("fallen"), MI.z), (WE("Zurück"), WE("27") + .2)],
        warp=[(.05, .5)], flash=[(H("stirbst"), .22), (WE("27") + .1, .05)],
        oxi=oxi_plan(V, [(H.a, L_, "wave", "happy", dict(zu=(500, 700))), (H("stirbst") - .02, None, "shock", "wow", dict(zu=(500, 700), huepf=True)), (H("Ausser"), None, "think", "think", dict(zu=(540, 700))), (H("Ort"), None, "point", "wow", dict(zu=(540, 700))),
                         (SP.a, (270, 1010, .52), "up", "joy", dict(zu=(600, 700))), (SP("In") - .15, (250, 1165, .46), "fly", "wow", dict(zu=(540, 640), tilt=-14)), (SP("360") - .3, (890, 1165, .38), "shock", "wow", dict(zu=(430, 900), huepf=True)),
                         (SA.a, (400, 1165, .52), "hold", "think", dict(zu=(500, 600))), (SA("Schwefelsäure"), None, "shock", "wow", dict(zu=(770, 700), huepf=True)), (SA[1] - .28, (320, 1185, .82), "shock", "wow", dict(zu=(345, 420), huepf=True)),
                         (MI.a, (200, 1165, .44), "sideL", "wow", dict(zu=(560, 800))), (MI("Strand") - .1, None, "up", "joy", dict(zu=(560, 800), huepf=True)), (MI("fallen") - .1, None, "shock", "wow", dict(zu=(400, 1100))),
                         (SC.a, (170, 1165, .42), "fly", "think", dict(zu=(480, 560))), (SC("ab") - .1, None, "wave", "sad", dict(zu=(600, 300))), (SC("bremst"), None, "point", "wow", dict(zu=(480, 760))),
                         (HI.a, (170, 1165, .42), "shock", "wow", dict(zu=(480, 640))), (HI("Heisser") - .1, (445, 1165, .30), "side", "think", dict(zu=(690, 760))), (HI("Backofen") + .1, None, "shrug", "meh", dict(zu=(690, 760))), (HI[1] - .22, (330, 1185, .82), "shock", "wow", dict(zu=(600, 760), huepf=True)),
                         (BO.a, (160, 1165, .42), "shock", "wow", dict(zu=(480, 760))), (BO("460"), None, "hug", "sad", dict(zu=(480, 700))), (BO("Hier") - .1, (125, 1165, .36), "think", "think", dict(zu=(480, 850))), (BO("schmilzt") + .2, None, "shock", "wow", dict(zu=(480, 950), huepf=True)),
                         (DR.a, (115, 1165, .36), "side", "think", dict(zu=(480, 820))), (DR("drückt"), None, "shock", "wow", dict(zu=(480, 850), huepf=True)), (DR("Als") - .1, (770, 925, .40), "sideL", "think", dict(zu=(330, 880))), (DR("schwerer") + .28, None, "shock", "wow", dict(zu=(330, 700), huepf=True)),
                         (RO.a, (890, 1035, .33), "pointL", "joy", dict(zu=(480, 700))), (RO("127"), None, "up", "joy", dict(zu=(480, 600), huepf=True)), (RO[1] - .2, (860, 1165, .36), "sideL", "happy", dict(zu=(420, 640))), (RO("Farbfotos"), None, "thumbs", "love", dict(zu=(640, 660))), (RO("Dann"), None, "sad", "sad", dict(zu=(480, 800))),
                         (WE.a, (170, 1165, .42), "think", "think", dict(zu=(480, 700))), (WE("Zurück"), None, "fly", "joy", dict(zu=(480, 300))), (WE("Grad"), None, "point", "joy", dict(zu=(480, 700), huepf=True)), (WE[1] - .1, (170, 1165, .38), "shrug", "think", dict(zu=(480, 700))), (WE("Luft"), None, "thumbs", "joy", dict(zu=(520, 760))),
                         (BA.a, (430, 975, .38), "wave", "joy", dict(zu=(540, 700))), (BA("schwebt"), None, "up", "joy", dict(zu=(540, 600), huepf=True)), (BA("wohnen") - .1, None, "hug", "love", dict(zu=(540, 640), huepf=True)),
                         (EN.a, (150, 1165, .36), "point", "happy", dict(zu=(330, 600))), (EN("Gar"), None, "thumbs", "joy", dict(zu=(330, 560), huepf=True)), (EN[1] - .26, (430, 1040, .62), "up", "joy", dict(zu=(540, 640), huepf=True))],
                     hops=[], spins=[(T - 1.0, .7)], props=[["schwimmring", MI("Strand") - .3, MI.z - .05], ["schwimmring", EN[1] - .5, T + 1]]),
        sfx=ton("venus-landung", dazu=[(.02, "whoosh", .30)]))
