"""vulkan-spawn: Regie im 3D-Look v2. Oxi spawnt in einem Lavasee: Warum geht man nicht unter, und hat das je jemand ueberlebt? (George Ulrich, Kilauea 1985)
Helfer zum Wiederverwenden: see() (Lavasee im Krater), lava() (fliessende Lava in jeder Form), fleck() (Lavaloch um ein Ding), bis() (Ding steckt bis hierher drin), fontaene(), spawn() (Spiel-Lichtsaeule), herzen() (Lebensanzeige), gas()
Gegenstand: Stiefel, gezeigt ab Bild 1 im Lavasee, eingeloest im letzten Satz."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
from gewicht_3d import tp, himmel
from heissester_planet import dampf, glutregen, ruhig, blasen, linie
from sonnenfahrt_3d import oxi_an
from teeloeffel_3d import wippe
sn, cs, pi = math.sin, math.cos, math.pi
S3.THEMES.update(v_glut=((40, 12, 22), (112, 34, 22), (204, 82, 32), (146, 40, 54), (186, 80, 38)), v_gas=((24, 26, 14), (70, 78, 24), (150, 140, 40), (96, 88, 30), (120, 130, 40)), v_tag=((30, 74, 130), (70, 140, 200), (190, 214, 226), (90, 150, 200), (150, 200, 226)))
W, H = S3.W, S3.H; _c = {}
_RA = np.array([(0, 206, 40, 4), (.24, 240, 78, 6), (.42, 255, 122, 14), (.62, 255, 176, 44), (.85, 255, 232, 130), (1, 255, 244, 190)], np.float32)
# ------------------------------------------------------------------ Lava
def lavatex(t, v=26.):
    """240 x 320 fliessende Lava (BGR)"""
    k = round(t * 60)
    if _c.get("tk") != (k, v):
        yy, xx = np.mgrid[0:320, 0:240].astype(np.float32); a = cv2.remap(S3.N2, (xx * 1.9 + t * 7) % 418, (yy * 1.9 - t * 9) % 836, cv2.INTER_LINEAR); b = cv2.remap(S3.N1, (xx * 2.6 + 60 * a + t * v) % 418, (yy * 3.4 + 50 * a + 90) % 836, cv2.INTER_LINEAR); q = b * .7 + a * .4; q = np.clip(.46 + (q - q.mean()) / (q.std() + 1e-3) * .17, 0, 1); _c["t"] = np.stack([np.interp(q, _RA[:, 0], _RA[:, j]) for j in (3, 2, 1)], -1).astype(np.uint8); _c["tk"] = (k, v)
    return _c["t"]
def lava(P, pts, a=1., rand=6, hell=1.):
    """Vieleck in Szenen-Koordinaten mit fliessender Lava fuellen"""
    q = np.array([P.xy(*p)[:2] for p in pts]); x0, y0 = np.maximum(0, np.floor(q.min(0)).astype(int) - 2); x1, y1 = min(W, int(q[:, 0].max()) + 3), min(H, int(q[:, 1].max()) + 3)
    if x1 - x0 < 3 or y1 - y0 < 3 or a < .02: return
    m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(m, [np.int32((q - [x0, y0]) * 16)], int(255 * a), cv2.LINE_AA, 4); T = cv2.resize(lavatex(P.t), (W, H), interpolation=cv2.INTER_LINEAR); ys = np.arange(y0, y1) % T.shape[0]; T = T[ys][:, x0:x1]
    if hell != 1: T = cv2.convertScaleAbs(T, alpha=hell)
    m3 = cv2.merge([m] * 3); z = P.img[y0:y1, x0:x1]; z[:] = cv2.add(cv2.multiply(z, cv2.bitwise_not(m3), scale=1 / 255), cv2.multiply(T, m3, scale=1 / 255))
    if rand: cv2.polylines(P.img, [np.int32(q * 16)], True, (150, 232, 255), rand, cv2.LINE_AA, 4)
def fleck(P, x, y, rx, ry, a=1., vorn=False, seed=0):
    """Lavaloch rund um (x, y): hinten ganz, vorn=True nur die vordere Haelfte (liegt vor dem Ding)"""
    if rx < 4: return
    n = 44; w = lambda b: 1 + .07 * sn(3 * b + P.t * 2.2 + seed) + .05 * sn(5 * b - P.t * 3 + seed * 2); A = np.linspace(0, pi, n) if vorn else np.linspace(0, 2 * pi, n * 2, endpoint=False); pts = [(x + rx * w(b) * cs(b), y + ry * w(b) * sn(b)) for b in A]
    if vorn: pts += [(x + rx * .96 * cs(b), y + ry * .10 * sn(b) + 3 * sn(b * 9 + P.t * 7)) for b in np.linspace(pi, 0, 20)]
    else: P.halo(x, y, rx * 1.7, (255, 110, 30), .55 * a)
    lava(P, pts, a, 5)
def bis(P, y, fn):
    """alles unter y bleibt verdeckt (Ding steckt in der Lava)"""
    Y = int(cl(P.xy(0, y)[1], 0, H)); alt = P.img[Y:].copy(); fn(); P.img[Y:] = alt
def see(P, hub=0., wand=True, dunkel=1., k=1.):
    """im Krater: Himmel, Felswand, Lavasee bis zum Horizont"""
    himmel(P, (34, 16, 34), (190, 66, 26), y0=100, y1=1000); P.halo(540, 830 + hub, 760, (255, 110, 40), .55, d=.6)
    if wand: q = prop("kraterwand")["spr"][0]; tp(P, "kraterwand", 540, 640 + hub * .7, 1.02)
    P.halo(540, 900 + hub, 620, (255, 120, 40), .5); tp(P, "lavasee", 540, 1385 + hub, 1.10); glutregen(P, .9 * k, 40, v=260)
def stiefel(P, x, y, s, rot=-14, tief=.30):
    h_ = 820 * s; yl = y; fleck(P, x, yl, 250 * s * 1.5, 70 * s * 1.5, seed=3); bis(P, yl + 26 * s, lambda: tp(P, "feldstiefel", x, yl - h_ * (.5 - tief) + 5 * sn(P.t * 2), s, rot=rot + 3 * sn(P.t * 1.6), frame=0)); fleck(P, x, yl + 8 * s, 235 * s * 1.45, 62 * s * 1.45, vorn=True, seed=3)
def oxi_lava(P, x, y, s, tief=70, breit=1.):
    """Oxi treibt: Fuesse und Schienbeine in der Lava"""
    yl = y - tief * s; fleck(P, x, yl, 330 * s * breit, 88 * s * breit, seed=1); bis(P, yl + 34 * s, lambda: oxi_an(P, x, y, s)); fleck(P, x, yl + 6 * s, 300 * s * breit, 80 * s * breit, vorn=True, seed=1)
def figur_lava(P, name, x, yl, s, tief=.27, rot=0., rx=150, tint=(1, 1, 1), frame=None):
    """Figur steckt bis zum Anteil tief (0 = Fuesse, .27 = Oberschenkel) in der Lava, yl = Oberflaeche"""
    h_ = prop(name)["spr"][0].h * s; fleck(P, x, yl, rx * s, rx * .30 * s, seed=2); bis(P, yl + 14 * s, lambda: tp(P, name, x, yl + h_ * tief, s, tint, rot, frame, foot=True)); fleck(P, x, yl + 4 * s, rx * .93 * s, rx * .27 * s, vorn=True, seed=2)
def fontaene(P, x, y, t0, bis_, hoch=620, n=46, breit=330, seed=5, gr=1.):
    """Lava schiesst hoch: Saeule aus Glut und fliegende Brocken"""
    t = P.t
    if t < t0: return
    r = np.random.default_rng(seed); k = eout((t - t0) / .35) * (1 - ein((t - bis_) / .5))
    if k > .02:
        P.halo(x, y - hoch * .3, 560 * k, (255, 120, 30), .8 * k)
        for j, (b, h_) in enumerate(((92, .60), (58, .82), (28, .96))): S_ = [(x + 26 * sn(t * 17 + u * 6 + j) * u, y - hoch * h_ * k * u) for u in np.linspace(1, 0, 14)]; pts = [(p[0] - b * (1.25 - .55 * i / 13), p[1]) for i, p in enumerate(S_)] + [(p[0] + b * (1.25 - .55 * i / 13), p[1]) for i, p in reversed(list(enumerate(S_)))]; lava(P, pts, .95, 0, 1 + .22 * j)
    for i in range(n):
        per = r.uniform(1.0, 1.5); ph = r.random() * per; dx, h_, s_ = r.normal(0, .6) * breit, r.uniform(.55, 1.2) * hoch, r.uniform(.16, .46) * gr; e = t - t0 - ph * .55; m = math.floor(e / per); b0 = t - (e - m * per)
        if e < 0 or b0 > bis_: continue
        u = e / per - m; px, py = x + dx * u, y - h_ * 4 * u * (1 - u); i % 3 == 0 and P.trail([(x + dx * w_, y - h_ * 4 * w_ * (1 - w_)) for w_ in np.linspace(max(0, u - .16), u, 6)], (30, 120, 255), 46 * s_ / .3, .9); P.halo(px, py, 150 * s_, (255, 130, 40), .7); tp(P, "lavabrocken", px, py, s_, (.30, .95, 1.12), rot=u * 400, phase=i * .3)
def spawn(P, x, y, t0, d=1.1, h=1100, b=210):
    """Lichtsaeule wie im Spiel, mit Pixel-Wuerfeln"""
    e = P.t - t0; k = (1 if e < d - .35 else 1 - ein((e - d + .35) / .35))
    if k < .02: return
    X, Y, z = P.xy(x, y); w = int(b * z); a = np.zeros((H, W), np.float32); xs = np.arange(W); g = np.clip(1 - np.abs(xs - X) / w, 0, 1) ** .7; yy = np.arange(H); v = np.clip((yy - (Y - h * z)) / 500, 0, 1) * (yy < Y); a = (v[:, None] * g[None]) * k * (.62 + .08 * sn(P.t * 40)); P.img[:] = np.clip(P.img + a[..., None] * np.array([255, 226, 90]), 0, 255).astype(np.uint8)
    for i in range(3): u = (e * 1.4 + i / 3) % 1; yy_ = y - 760 * u; r_ = b * (1.1 - .3 * u); q = np.array([P.xy(x + r_ * cs(c), yy_ + r_ * .28 * sn(c))[:2] for c in (pi / 4 + pi / 2 * j + e for j in range(4))]); cv2.polylines(P.img, [np.int32(q * 16)], True, (255, 250, 190), 7, cv2.LINE_AA, 4)
    r = np.random.default_rng(3)
    for i in range(34): u = (e * r.uniform(.7, 1.5) + r.random()) % 1; px, py, _ = P.xy(x + r.uniform(-1, 1) * b * 1.25, y - 900 * u); q = int(r.uniform(7, 19) * (1 - u) * k) + 2; cv2.rectangle(P.img, (int(px - q), int(py - q)), (int(px + q), int(py + q)), ((255, 240, 140), (255, 255, 255), (230, 190, 60))[i % 3], -1)
def herzen(P, voll, t0=-9, weg=None):
    """fuenf Herzen oben: Leben; voll = Zahl (auch halb), weg = Zeit, zu der gerade eines verschwindet"""
    Q = P.fixed
    for i in range(5):
        x = 540 + (i - 2) * 92; a = cl(voll - i); w_ = 1 + (.10 * abs(sn(Q.t * (4 + 5 * (voll < 2)) + i)) if a else 0); tp(Q, "heart", x, 186, .20 * w_, (.18, .16, .20) if a < .5 else (1, 1, 1), frame=0, a=1 if a > .5 else .75)
    if weg and 0 < Q.t - weg < 1: Q.burst(540 + (math.ceil(voll) - 2) * 92, 186, weg, 14, "heart", 170, .6, 4, size=.5)
def farb(P, name, x, y, s, bgr):
    """Figur einfarbig (nur Licht und Schatten bleiben), z. B. ganz aus Wasser"""
    k = ("fa", name, bgr)
    if k not in _c: m = prop(name)["spr"][0].m[0].astype(np.float32); al = m[..., 3:] / 255; g = m[..., :3].max(-1, keepdims=True) * .55 + 105 * al; _c[k] = S3.Spr(np.dstack([np.clip(g * np.array(bgr, np.float32) / 215, 0, 255 * al), m[..., 3]]).astype(np.uint8), True)
    sp = _c[k]; X, Y, z = P.xy(x, y); S3.blit(P.img, sp, X, Y, s * z, 0, 1., None, sp.h * .985)
def gas(P, t0, n=16, a=1.):
    """giftige gelbgruene Schwaden steigen aus der Lava"""
    dampf(P, 540, 1130, t0, n, (.28, .95, .86), 1.7, 2.6, 8, 520, 760, bis=t0 + 99)

def direct(V):
    Z = worte(V); T = V.dur; K, D, S, I, A, M, E = (Z[k] for k in ("hook", "da", "schwimm", "hitze", "paket", "mann", "ende"))
    AUF = K("Vulkan") + .12      # Oxi landet
    def hook(P, t, oxi):
        see(P); stiefel(P, 905, 1010, .27); f = ein(t / AUF, 1.7) if t < AUF else 1; y = lerp(880, 1190, f); e = t - AUF; y += (70 * math.exp(-e * 3.2) * sn(e * 11) + 8 * sn(t * 2.6)) if e > 0 else 0
        if e < 0: oxi_an(P, 470, y, .62)
        else: oxi_lava(P, 470, y, .62)
        spawn(P, 470, 1130, 0, AUF + .1)
        if e > 0:
            for q in range(18): u = e / .75; a_ = -pi * (.12 + .76 * q / 17); u < 1 and tp(P, "lavabrocken", 470 + 430 * cs(a_) * u, 1130 + 420 * sn(a_) * u + 620 * u * u, .22 * (1 - u * .5), rot=300 * u, phase=q * .2)
        herzen(P, 5); P.word("DU SPAWNST", 540, 322, 142, -9, K("Und") - .1, "eis", 0, maxw=900); P.word("IN EINEM VULKAN", 540, 450, 116, -9, K("Und") - .1, "gold", 0, maxw=900)
        P.word("DU GEHST", 540, 322, 130, K("Und") + .02, K[1] - .15, "cream", .02, "pop"); P.word("NICHT UNTER!", 540, 456, 160, K("nicht") - .03, K[1] - .15, "gold", .02, "pop", maxw=960); P.word("WARUM?!", 510, 380, 190, K("warum") - .05, None, "rot", .025, "pop")
    def da(P, t, oxi):
        Q = P.teil(D.a, D[1] - .1, None, "links")
        if Q:
            see(Q); v = int(1100 * ss(D("flüssiges"), D("1100") + .75, t)) // 10 * 10; Q.halo(620, 700, 420, (255, 140, 50), .4); Q.p("thermometer", 860, 760, .94, D.a + .05, None, inn="drop", rot=5 * sn(t * 3)); Q.count(f"{v} °C", 520, 372, 200, D("flüssiges"), None, "rot" if v > 800 else "gold", maxw=880)
            tg = D("Gestein") + .1; e = t - tg - .3; fleck(Q, 420, 1010, 235, 62, seed=5)
            if t > tg: tf = ein((t - D("Grad") + .1) / 1.1, 1.4); yb = -300 + 1230 * cl((t - tg) / .3) ** 1.6 + 260 * tf; bis(Q, 1018, lambda: tp(Q, "goldbarren", 420, yb, .56, (.55 + .45 * (1 - tf), .8 + .2 * (1 - tf), 1.15), frame=0, rot=9 * sn(t * 7) * tf)); fleck(Q, 420, 1014, 228, 58, vorn=True, seed=5); dampf(Q, 420, 980, tg + .3, 14, (.5, .75, 1.), .8, 1.2, 3, 170, 260)
            Q.tag("Gold schmilzt bei 1064 °C", 430, 545, 46, "gold", D("über") - .05); herzen(P, 5 if t < D("Grad") else 4, weg=D("Grad"))
        Q = P.teil(D[1] - .1, None, "rechts", None)
        if Q:
            see(Q); tw = D("lebend"); q = ss(D("Kam") - .15, D("Kam") + .2, t); Q.strahlen(540, 730, 520, (255, 190, 90), 14, .55); figur_lava(Q, "geologe_shock", 540, 1010, 1.16, .27, rot=3 * sn(t * 7), tint=(.09, .05, .07)); stiefel(Q, 900, 1075, .24)
            [Q.p("fragezeichen", 540 + 330 * k, 640 + 20 * sn(t * 3 + k), .26, D("Mann") + .15 * i, None, rot=10 * sn(t * 2 + k)) for i, k in enumerate((-1, 1))]; Q.word("EIN MANN WAR DRIN", 540, 330, 120, D("Mann") - .05, D("Kam") - .15, "cream", .022, "pop", maxw=960); Q.word("KAM ER", 540, 312, 130, D("Kam") - .03, None, "cream", .02, "pop"); Q.word("LEBEND RAUS?", 540, 446, 150, D("lebend") - .05, None, "gold", .02, "pop", maxw=960)
        oxi()
    def schwimm(P, t, oxi):
        t2, t3, t4 = S[1] - .12, S[2] - .12, S[3] - .16; Q = P.teil(S.a, t2, None, "links")
        if Q:
            Q.word("IM FILM", 540, 300, 150, S.a + .12, None, "cream", .03, "pop"); st = ss(S("versinkst") - .1, S("Wasser") + .5, t)
            def film(R):
                himmel(R, (40, 14, 30), (170, 50, 24), y0=400, y1=900); R.halo(540, 800, 520, (255, 110, 40), .7); yl = 800; bis(R, yl + 10, lambda: tp(R, "mann_shock", 540, yl + 60 + 480 * st, .88, foot=True)); lava(R, [(0, 1100), (0, yl)] + [(x, yl + 8 * sn(x * .02 + t * 5)) for x in range(20, 1080, 20)] + [(1080, yl), (1080, 1100)], 1., 6); blasen(R, 540, yl + 40, 130, 20, ss(.55, .8, st), n=14)
            Q.bildschirm(S.a - .5, 540, 700, 860, 560, film); Q.p("popcorn", 880, 1080, .46, S.a + .2, None, inn="drop", rot=4 * sn(t * 9)); Q.stempel("FALSCH!", 560, 690, S("Falsch"), None, "rot", 130, -11)
        Q = P.teil(t2, t3, "rechts", "links")
        if Q:
            himmel(Q, (28, 60, 120), (126, 186, 224)); Q.halo(540, 760, 620, (255, 236, 200), .35); td = S("wiegt"); k = spring((t - td) / 1., 1.5, 4.) if t > td else 0; w = -15 * k + .6 * sn(t * 3); an = wippe(Q, 540, 1000, w, .92)
            for nm, u, t0, x_ in (("eimer_lava", -335, t2 + .05, 0), ("eimer_wasser", 335, S("Eimer", 2) - 1.2, 1)):
                X, Y = an(u, 0); e = t - t0
                if e > 0: Q.halo(X, Y - 180, 240, (255, 130, 40) if not x_ else (110, 190, 255), .5); tp(Q, nm, X, Y - 700 * (1 - cl(e / .3)) ** 2 + 12, .46, rot=w * .8, foot=True, sh=.3)
            Q.word("MEHR ALS DOPPELT", 540, 300, 128, S("mehr") - .05, None, "cream", .02, "pop", maxw=960); Q.word("SO SCHWER!", 540, 436, 160, S("doppelt") - .05, None, "rot", .02, "pop"); X, Y = an(-335, 0); Q.tag("LAVA", X, Y + 62, 54, "rot", t2 + .3); X, Y = an(335, 0); Q.tag("WASSER", X, Y + 62, 54, "blau", S("Eimer", 2) - .7)
        Q = P.teil(t3, t4, "rechts", "links")
        if Q:
            himmel(Q, (30, 14, 32), (170, 60, 30)); yl = 860; th = S("Holz") - .25; k = eout((t - th) / .5); xm = lerp(1180, 545, k); Q.halo(xm * .5, yl, 560, (255, 120, 40), .6)
            welle = lambda a, b, f: [(x, yl + 9 * sn(x * .018 + t * f)) for x in np.arange(a, b + 1, 20)]
            xo = lerp(540, 275, k); lava(Q, [(-80, 1990)] + welle(-80, xm, 3) + [(xm, 1990)], 1., 0, .62); oxi_an(Q, xo, yl + 158 + 10 * sn(t * 2.4), .72); lava(Q, [(-80, 1990)] + welle(-80, xm, 3) + [(xm, 1990)], .55, 0); linie(Q, welle(-80, xm, 3), 9, (255, 226, 140))
            if k > 0:
                X = Q.xy(xm, 0)[0]; al = Q.img.copy(); himmel(Q, (70, 150, 220), (190, 226, 240), y1=900); q = lambda a: [(-80 + xm, 1990)] ; n = [(x, yl + 9 * sn(x * .018 + t * 3)) for x in np.arange(xm, 1181, 20)]; yb = yl + 8 + 9 * sn(t * 2.1); tp(Q, "baumstamm", lerp(1300, 815, k), yb, .43, rot=2.5 * sn(t * 1.7)); ov = Q.img.copy(); pts = np.int32([[v * 16 for v in Q.xy(*p)[:2]] for p in [(xm, 1990)] + n + [(1181, 1990)]]); cv2.fillPoly(ov, [pts], (214, 140, 40), cv2.LINE_AA, 4); cv2.addWeighted(ov, .72, Q.img, .28, 0, Q.img); linie(Q, n, 9, (225, 246, 255)); Xi = int(cl(X, 0, W)); Q.img[:, :Xi] = al[:, :Xi]; cv2.line(Q.img, (Xi, int(Q.xy(0, 250)[1])), (Xi, H), (255, 255, 255), 10); Q.tag("Holz auf Wasser", 815, 560, 46, "blau", th + .3)
            Q.tag("Du auf Lava", xo, 1030, 46, "rot", S("Körper") - .1); Q.word("DU BLEIBST OBEN", 540, 330, 130, S("bleibt") - .05, None, "gold", .022, "pop", maxw=960); [Q.pfeil(xo + q * 190, yl + 200, xo + q * 190, yl + 60, 15, (255, 255, 255), t0=S("bleibt")) for q in (-1, 1)]; ruhig(Q, .60)
        if t > t4 - .3:
            Q = P.teil(t4, None, "rechts", None)
            if Q: see(Q); surf(Q, t, t4)
        herzen(P, 4)
        if t < t3 - .1: oxi()
    def surf(Q, t, t0, brand=0.):
        x, y = 540 + 40 * sn(t * 2.3), 1060 + 16 * sn(t * 4); Q.wind(560, 1000, 8, 1900, .5, (120, 190, 255), -1); w = 5 * sn(t * 2.3 + 1)
        for j in range(14): u = (t * 1.6 + j / 14) % 1; tp(Q, "lavabrocken", x - 330 - 330 * u, y + 40 - 300 * u * (1 - u) * (1 + j % 3), .20 * (1 - u), rot=u * 300, phase=j * .2)
        fleck(Q, x, y + 26, 480, 74, seed=6); oxi_an(Q, x, y + 6, .64) if False else None; X, Y, z = Q.xy(x, y); S3.blit(Q.img, prop("surfbrett")["spr"][0], X, Y, .92 * z, 90 + w, 1., sx=.62, tint=(1 - .6 * brand, 1 - .6 * brand, 1 - .45 * brand)); oxi_an(Q, x, y - 4, .62); fleck(Q, x, y + 44, 450, 42, vorn=True, seed=6)
        if brand > 0: [tp(Q, "feuer", x + q * 105, y - 40 - 16 * abs(sn(t * 13 + q)), (.24 + .13 * (q % 2)) * brand, (.45, 1.0, 1.1), rot=8 * sn(t * 11 + q), a=.96, foot=False) for q in (-3, -2, -1, 1, 2, 3)]
    def hitze(P, t, oxi):
        tg = I("Und") - .1; Q = P.teil(I.a, tg, None, "links"); n = 4 - 3.0 * ss(I("Hitze"), I("Sekunden") + .4, t) - ss(I("giftiger"), I("Gase") + .3, t)
        if Q:
            see(Q); surf(Q, t, I.a, ss(I("Vergiss"), I("Hitze"), t)); dampf(Q, 540, 1000, I("Vergiss"), 16, (.45, .45, .5), 1.1, 1.3, 5, 330, 520, bis=tg); Q.extrem("hitze", ss(I("es"), I("Sekunden"), t)); Q.word("VERGISS ES!", 540, 350, 165, I("Vergiss") - .05, I("Hitze") - .1, "rot", .02, "pop", maxw=960); Q.p("stoppuhr", 860, 480, .40, I("in") - .25, None, rot=8 * sn(t * 24)); Q.word("SEKUNDEN!", 430, 400, 140, I("Sekunden") - .05, None, "gold", .02, "pop", maxw=700)
        Q = P.teil(tg, None, "rechts", None)
        if Q:
            see(Q, k=.3); ov = Q.img.copy(); ov[:] = (24, 92, 84); cv2.addWeighted(ov, .30, Q.img, .70, 0, Q.img); gas(Q, tg - 2.4, 26); oxi_lava(Q, 330, 1185, .64); dampf(Q, 420, 1080, tg - 1, 8, (.22, .9, .8), 1.3, 2.2, 4, 460, 480, bis=T)
            Q.p("atemmaske", 790, 800, .66, I("Luft") - .05, None, inn="drop", rot=5 * sn(t * 3)); Q.strike(790, 800, 470, -38, I("giftiger") + .1); Q.word("GIFTIGE GASE", 540, 350, 150, I("giftiger") - .05, None, "gruen", .02, "pop", maxw=960); Q.tag("Schwefeldioxid", 790, 1050, 46, "gruen", I("giftiger") + .25)
        herzen(P, round(n), weg=I("Gase") + .28 if t > I("Gase") else None)
    def paket(P, t, oxi):
        t1, t2, t3, t4, t5, t6 = A("In") - .12, A("Forscher") - .1, A[1] - .1, A[2] - .1, A("Und", 3) - .1, A[3] - .16
        Q = P.teil(A.a, t1, None, "links")
        if Q:
            f = (t - A.a); himmel(Q, (70, 130, 190), (220, 120, 60), y0=0, y1=1200)
            for i in range(12): r = (i * 137) % 100 / 100; yy = 1500 - ((t * 1500 + i * 260) % 1900); s_ = -1 if i % 2 else 1; Q.trail([(540 + s_ * (330 + 180 * r), yy + 40 * j) for j in range(6)][::-1], (170, 215, 255), 9, .7)
            for s_ in (-1, 1):
                for j in range(4): yy = 2300 - ((t * 700 + j * 790) % 3160); X, Y, z = Q.xy(540 + s_ * 590, yy); S3.blit(Q.img, prop("kraterwand")["spr"][0], X, Y, .60 * z, -90 * s_, 1., tint=(.75, .62, .60))
            Q.halo(540, 1500, 700, (255, 120, 40), .8); oxi_an(Q, 540 + 30 * sn(t * 3), 1090 + 24 * sn(t * 4.4), .70); spawn(Q, 540, 1100, A.a - .3, 1.0); Q.word("VON GANZ OBEN?", 540, 360, 140, A("ganz") - .1, None, "cream", .02, "pop", maxw=960); herzen(P, 5); Q.tag("RESPAWN", 540, 330, 64, "blau", A.a + .05, A("ganz") - .15)
        Q = P.teil(t1, t2, "rechts", "links")
        if Q: Q.steckbrief(t1 - .1, "Äthiopien", "", 40.7, 13.6, y=720, R=360)
        Q = P.teil(t2, t3, "rechts", "links")
        if Q:
            see(Q, 60); tf = A("aus") + .05; f = cl((t - tf) / (t3 - tf + .15)); yk = lerp(800, 1015, f ** 1.9) if t > tf else 800 + 10 * sn(t * 3); s_ = lerp(.80, .30, f ** .8) if t > tf else .80 * back((t - A("30") + .28) / .35); Q.strahlen(540, 790, 430 * (1 - f), (255, 220, 150), 14, .5 * (1 - f)); s_ > .02 and tp(Q, "essenspaket", 540, yk, s_, rot=0 + 200 * f, sh=.3); [Q.p(n_, x, 1165, .80, t2 + .05 + .15 * i, tf + .1, anchor="foot", inn="drop", flip=fl) for i, (n_, x, fl) in enumerate((("kollege_point", 160, False), ("forscherin_point", 925, True)))]
            Q.word("30 KILO", 540, 340, 180, A("30") - .05, tf - .1, "gold", .02, "pop"); Q.tag("Essensreste", 540, 480, 58, "orange", A("Essensreste") - .05, tf - .1)
            if t > tf: Q.word("80 METER", 540, 340, 180, A("80") - .05, None, "eis", .02, "pop"); Q.pfeil(840, 470, 840, lerp(480, 960, ss(tf, tf + .7, t)), 16, (255, 226, 150))
        Q = P.teil(t3, t4, "rechts", "links")
        if Q:
            th, tp_ = A("durchschlug") + .1, A("spuckte") - .05; see(Q); f = cl((t - t3) / (th - t3)); yk = lerp(-260, 1000, f ** 1.5); fleck(Q, 540, 1030, 300 * eout((t - th) / .3), 84 * eout((t - th) / .3), seed=8)
            if t < th + .22: bis(Q, 1040, lambda: tp(Q, "essenspaket", 540, yk + (300 * cl((t - th) / .22) if t > th else 0), .52, rot=170 * (1 - f)))
            for i in range(9): e = t - th; an = 2 * pi * i / 9; u = e / .8; 0 < u < 1 and tp(Q, "brocken_ganz" if False else "lavabrocken", 540 + 420 * cs(an) * u, 1030 + 110 * sn(an) * u - 480 * u * (1 - u), .30 * (1 - .5 * u), (.55, .5, .55), rot=u * 360)
            Q.burst(540, 1020, th, 34, "spark", 420, .7, 5); blasen(Q, 540, 1030, 230, 50, ss(th + .3, tp_, t), n=18); fontaene(Q, 540, 1040, tp_, T, 700, 60, 430); t > tp_ and fleck(Q, 540, 1050, 320, 84, vorn=True, seed=8)
            Q.word("DURCH DIE KRUSTE", 540, 330, 124, th - .02, tp_ - .15, "cream", .02, "pop", maxw=960); Q.word("LAVA-FONTÄNE!", 540, 330, 150, tp_ + .1, None, "gold", .02, "pop", maxw=960)
        Q = P.teil(t4, t5, "rechts", "links")
        if Q:
            himmel(Q, (36, 18, 44), (170, 60, 34)); td = A("schlagartig") - .05; e = t - td; Q.halo(540, 1120, 640, (255, 120, 40), .7); lava(Q, [(-80, 1960), (-80, 1090)] + [(x, 1090 + 9 * sn(x * .02 + t * 5)) for x in range(-60, 1161, 20)] + [(1160, 1090), (1160, 1960)], 1., 0)
            gr = 1 + 5.5 * eout(e / .7) if e > 0 else 1
            if e < .12: Q.p("wasserkugel", 540, 800 + 10 * sn(t * 4), .50 * (1 + .05 * sn(t * 30) * ss(td - .6, td, t)), t4 + .02, None, inn="pop"); Q.tag("Wasser", 540, 1000, 56, "blau", A("Wasser") - .1, td - .1)
            if e > 0: dampf(Q, 540, 900, td - .02, 40, (.96, .97, 1.), 2.0, 2.4, 7, 520, 620); dampf(Q, 540, 860, td + .25, 26, (.9, .94, 1.), 2.2, 2.6, 17, 480, 520); Q.burst(540, 800, td, 46, "spark", 640, .8, 5, ((255, 240, 220), (255, 255, 255)))
            Q.word("DAMPF!", 540, 400, 230, A("Dampf") - .06, None, "cream", .02, "pop")
        Q = P.teil(t5, t6, "rechts", "links")
        if Q:
            himmel(Q, (24, 44, 104), (90, 140, 210)); Q.strahlen(540, 720, 560, (150, 200, 255), 14, .4); nm = "mann_idle"; farb(Q, nm, 540, 1140, 1.30, (150, 118, 104)); k = .60 * ss(A("mehr") - .2, A("Wasser", 2) + .1, t); sp = prop(nm)["spr"][0]; h_ = sp.h * 1.30; yl = 1130 - h_ * .97 * k; al = Q.img.copy(); farb(Q, nm, 540, 1140, 1.30, (255, 176, 52)); ys = [Q.xy(x, yl + 9 * sn(x * .035 + t * 7)) for x in range(-20, 1101, 20)]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(p[0], p[1]) for p in ys] + [(W + 50, H), (-50, H)])], 255); Q.img[m == 0] = al[m == 0]
            Q.word("ÜBER DIE HÄLFTE", 540, 310, 124, A("mehr") - .05, None, "eis", .02, "pop", maxw=960); Q.word("WASSER", 540, 432, 150, A("Wasser", 2) - .05, None, "blau", .02, "pop"); k > .05 and Q.pfeil(810, 1090, 810, yl, 14, (255, 220, 120))
        if t > t6 - .3:
            Q = P.teil(t6, None, "rechts", None)
            if Q: see(Q); kb = A("Dampfbombe"); oxi_lava(Q, 540, 1195, .82); [dampf(Q, 540 + q * 170, 640, t6 - .4, 12, (.98, .98, 1.), .55, .8, 5 + q, 60, 220, bis=T) for q in (-1, 1)]; Q.word("DAMPFBOMBE", 540, 350, 140, kb - .04, None, "rot", .02, "pop", maxw=860)
    def mann(P, t, oxi):
        t1, t2, t3, t4, t5, t6 = M("Hawaii") - .14, M("Der", 2) - .12, M[1] - .1, M[2] - .1, M("Schwere") - .12, M("Aber") - .1; tb = M("bricht")
        Q = P.teil(M.a, t1, None, "zoom")
        if Q: see(Q); Q.strahlen(540, 730, 520, (255, 190, 90), 14, .55); figur_lava(Q, "geologe_shock", 540, 1010, 1.16, .27, rot=3 * sn(t * 7), tint=(.09, .05, .07)); Q.word("UND DER MANN?", 540, 340, 140, M("der") - .05, None, "gold", .02, "pop", maxw=960)
        Q = P.teil(t1, t2, "zoom", "links")
        if Q: Q.steckbrief(t1 - .1, "Hawaii", "1985", -155.3, 19.4, t_jahr=M("1985") - .05, y=770, R=350)
        Q = P.teil(t2, t3, "rechts", "links")
        if Q:
            see(Q); k = ss(tb + .05, M("Kruste") + .1, t); zi = 5 * sn(t * 37) * ss(M("Da"), tb, t) * (1 - k); yl = 1040; name = "geologe_wave" if t < M("holt") - .1 else "geologe_hold" if t < tb else "geologe_shock"
            r = np.random.default_rng(2); q = ss(M("Da") - .1, tb + .1, t) * (1 - k * .4)
            for i in range(7):
                an = 2 * pi * i / 7 + .3; X, Y = 540 + 60 * cs(an), yl + 14 + 20 * sn(an); pts = [(X, Y)]
                for j in range(4): X += 62 * cs(an) + r.uniform(-22, 22); Y += 17 * sn(an) + r.uniform(-9, 9); pts.append((X, Y))
                n_ = max(2, int(5 * q)); q > .15 and (linie(Q, pts[:n_], 15, (255, 96, 14)), linie(Q, pts[:n_], 6, (255, 226, 130)))
            if k > 0: figur_lava(Q, name, 540, yl + 8, 1.20, .27 * k, rx=150 * (.5 + .5 * k))
            else: Q.halo(540, yl, 260, (255, 130, 40), .4 + .4 * ss(M("Da"), tb, t)); tp(Q, name, 540 + zi, yl + 12, 1.20, foot=True, sh=.35)
            if M("holt") - .1 < t < tb: tp(Q, "eimer_lava", 800, 1010, .27, frame=0, sh=.3)
            Q.burst(540, yl, tb + .1, 40, "spark", 460, .8, 6); Q.tag("George Ulrich, Geologe", 540, 330, 58, "orange", M("Geologe") - .05, tb - .3); Q.word("KRACKS!", 540, 350, 180, tb - .03, None, "rot", .02, "pop", maxw=820)
        Q = P.teil(t3, t4, "rechts", None)
        dr = t4
        if Q:
            see(Q); zap = 7 * sn(t * 13) * ss(M("Allein") - .1, M("Allein") + .2, t); figur_lava(Q, "geologe_shock", 540 + zap, 1000, 1.44, .27, rot=zap * .8); Q.tag("bis hier!", 850, 985, 52, "rot", M("Oberschenkeln") + .1); Q.pfeil(760, 985, 690, 985, 12, (90, 120, 255), t0=M("Oberschenkeln") + .15); blasen(Q, 540, 1030, 220, 34, 1., n=16); Q.word("ER STECKT FEST", 540, 340, 140, M("steckt") - .05, t4 - .36, "cream", .02, "pop", maxw=960)
        Q = P.teil(dr, t5, None, "links") if t >= dr else None
        if Q:
            see(Q); tz, tr_ = M("zieht") - .05, M("heraus") + .1; k = back((t - tz) / (tr_ - tz + .15), 1.3) if t > tz else 0; xk = lerp(1240, 800, eout((t - dr) / .35)); ug = eout((t - tz) / .6) if t > tz else 0; xg, yg = lerp(400, 395, k), 1000; tp(Q, "kollege_shock" if t < tz or t > M("höchstens") else "kollege_point", xk + 60 * ug, 1090, 1.12, foot=True, sh=.35, flip=t < M("höchstens"))
            if k < .12: qa = ss(0, .42, t - dr); figur_lava(Q, "geologe_shock", lerp(540, 400, qa), 1000, lerp(1.44, 1.20, qa), .27)
            else: xg = lerp(400, 540, cl(k)); yg = 1000 + 168 * (1 - cl(k)) + 90 * cl(k) - 190 * 4 * cl(k) * (1 - cl(k)) * .6; fleck(Q, 400, 1005, 170, 48, seed=2); tp(Q, "geologe_shock", xg, yg, 1.20, rot=22 * (1 - cl(k)) * k, foot=True, sh=.3); Q.burst(400, 1000, tz + .1, 30, "spark", 380, .7, 4); [tp(Q, "lavabrocken", 400 + 60 * j + 200 * j * (t - tz), 1000 - 500 * (t - tz) + 900 * (t - tz) ** 2, .16, rot=j * 60) for j in (-2, -1, 1, 2) if 0 < t - tz < .75]
            stiefel(Q, 215, 1095, .21) if k > .3 else None; Q.word("RAUS!", 540, 330, 170, tr_ - .05, M("nach") - .05, "gruen", .02, "pop"); Q.p("stoppuhr", 830, 420, .38, M("nach") - .05, None, rot=5 * sn(t * 20)); Q.word("MAX. 5 S", 400, 400, 170, M("höchstens") - .05, None, "gold", .02, "pop", maxw=620)
        Q = P.teil(t5, t6, "rechts", "links")
        if Q:
            himmel(Q, (60, 110, 170), (216, 180, 160)); Q.wolken(150, 420, 900, 6, .7); Q.p("hubschrauber", 520 + 70 * sn(t * .8), 640 + 14 * sn(t * 2.4), 1.05, t5 - .3, None, rot=-4 + 2 * sn(t * 2)); [Q.p("pflaster", 400 + 280 * i, 1000, .40, M("beiden") - .1 + .22 * i, None, rot=(-16, 14)[i], inn="drop") for i in (0, 1)]; Q.tag("2 Monate Spital", 540, 340, 62, "dunkel", M("Verbrennungen"))
        Q = P.teil(t6, None, "rechts", None)
        if Q:
            himmel(Q, (30, 90, 170), (250, 190, 120)); Q.strahlen(540, 760, 640, (255, 226, 150), 16, .55); Q.p("boden_wiese", 540, 1130, 1.0, None, None, sh=.3); tp(Q, "geologe_wave" if t < M("überlebt") else "geologe_cheer", 540, 1130, 1.40, foot=True, sh=.35); Q.p("palme", 185, 1120, .80, None, None, anchor="foot"); Q.word("ER ÜBERLEBT!", 540, 350, 165, M("überlebt") - .06, None, "gold", .02, "pop", maxw=960); Q.burst(540, 620, M("überlebt"), 44, "confetti", 620, 1.3, 4)
        if not t4 + 99 < t: oxi()
    def ende(P, t, oxi):
        t1, t2 = E("Nur") - .12, E[1] - .2; Q = P.teil(E.a, t1, None, "links")
        if Q:
            himmel(Q, (36, 90, 170), (250, 170, 100)); Q.halo(540, 640, 520, (255, 170, 90), .5); Q.p("vulkan", 600, 1040, 1.42, None, None, anchor="foot"); tp(Q, "boden_lava", 540, 1120, 1.02); fontaene(Q, 598, 600, E.a - 1, T, 230, 16, 210, gr=.5); tp(Q, "geologe_cheer", 400, 1110, .92, foot=True, sh=.35); tp(Q, "kollege_cheer", 735, 1110, .88, foot=True, sh=.35, phase=.5); Q.word("ZURÜCK AM VULKAN", 540, 320, 122, E("wieder") - .05, None, "gold", .02, "pop", maxw=960)
        Q = P.teil(t1, t2, "rechts", "links")
        if Q: see(Q); Q.strahlen(540, 720, 560, (255, 210, 120), 14, .5); stiefel(Q, 540, 1050, .78, rot=-10); Q.word("NUR SEIN STIEFEL", 540, 330, 130, E("Stiefel") - .06, None, "cream", .02, "pop", maxw=960)
        if t > t2 - .3:
            Q = P.teil(t2, None, "rechts", None)
            if Q: see(Q); e = t - E[1]; oxi_lava(Q, 470, 1190 + 8 * sn(t * 2.6), .62); k = back((t - E("Ach") - .05) / .45); fleck(Q, 905, 1010, 120, 32, seed=3); tp(Q, "feldstiefel", lerp(905, 668, k), lerp(960, 712, k), lerp(.27, .36, k), rot=-14 + 18 * k + 3 * sn(t * 6), sh=.3); Q.burst(668, 700, E("DEM"), 20, "star", 260, .8, 3); Q.word("DEM GEHÖRT DER!", 540, 380, 130, E("DEM") - .05, None, "gold", .02, "pop", maxw=960); herzen(P, 5)
        else: oxi()
    L_, R_ = "links", "rechts"; wo = lambda *a: a
    return dict(
        mood="suspense_2", counter=None, theme=dict(hook="v_glut", da="v_glut", schwimm="deep", hitze="v_glut", paket="v_glut", mann="v_glut", ende="v_glut"), trans=dict(da="zoom", schwimm="left", hitze="none", paket="up", mann="left", ende="right"),
        scenes=dict(hook=hook, da=da, schwimm=schwimm, hitze=hitze, paket=paket, mann=mann, ende=ende),
        cam=[(0, (0, -8, 1.05)), (AUF, (0, 0, 1.0), .5), (K("nicht"), (-20, 10, 1.07), .5), (K[1] - .1, (-30, -10, 1.09), .35), (D.a, (0, 0, 1.0), .01), (D("Grad"), (0, 0, 1.05), 1.), (D[1] - .3, (0, 0, 1.0), .3), (D("lebend"), (0, 10, 1.07), .5), (S.a, (0, 0, 1.0), .01), (S("Falsch"), (0, 0, 1.05), .3), (S[1] - .2, (0, 0, 1.0), .3), (I.a, (0, 0, 1.0), .01), (I("Sekunden"), (0, 0, 1.06), .5), (I("Und") - .2, (0, 0, 1.), .3), (A.a, (0, 0, 1.0), .01), (A("aus"), (0, 0, 1.0), .1), (A("spuckte"), (0, -30, 1.0), .2), (A[2] - .2, (0, 0, 1.0), .3), (A[3], (0, -20, 1.08), .5), (M.a, (0, 0, 1.0), .01), (M("bricht"), (0, 20, 1.09), .25), (M[1] - .2, (0, 0, 1.0), .3), (M("Allein"), (0, 10, 1.07), .6), (M[2] - .1, (0, 0, 1.0), .2), (M("überlebt"), (0, 0, 1.05), .4), (E.a, (0, 0, 1.0), .01), (E("Stiefel"), (0, 0, 1.06), .5), (E[1] - .2, (0, 0, 1.0), .2)],
        shake=[(AUF, 18), (D("Gestein") + .4, 9), (S("Falsch") + .05, 14), (S("wiegt") + .15, 9), (A("durchschlug") + .1, 16), (A("spuckte"), 20), (A("schlagartig"), 16), (M("bricht"), 18), (M("zieht") + .1, 10), (M("überlebt"), 8)], rumble=[(A("spuckte"), A[2] - .1, 5), (M("Da"), M("bricht"), 4), (I("Hitze"), I("Sekunden") + .4, 3), (A[3], T if False else M.a, 3)], blur=[], warp=[], flash=[(A("schlagartig"), .10), (A("spuckte"), .07)],
        oxi=oxi_plan(V, [(0.0, (470, 1165, .62), "fly", "wow", dict(zu=(540, 1300))), (AUF, None, "shock", "wow", dict(zu=(540, 700))), (K("Und"), None, "side", "wow", dict(zu=(500, 1300))), (K("unter"), None, "up", "joy", dict(zu=(540, 500))), (K[1] - .05, None, "shrug", "talk", dict(zu=(540, 560))),
                         (D.a, (150, 1165, .46), "point", "wow", dict(zu=(420, 940))), (D("Grad"), None, "shock", "wow", dict(zu=(420, 900), huepf=True)), (D[1] - .1, (150, 1165, .46), "think", "think", dict(zu=(540, 700))), (D("lebend"), None, "point", "sad", dict(zu=(540, 700))),
                         (S.a, (180, 1175, .46), "side", "happy", dict(zu=(540, 700))), (S("Falsch"), None, "shock", "wow", dict(zu=(560, 690), huepf=True)), (S[1] - .1, (540, 1175, .30), "up", "happy", dict(zu=(300, 800))), (S("doppelt"), None, "shock", "wow", dict(zu=(300, 900), huepf=True)), (S[2] - .1, None, "down", "happy", dict(zu=(540, 600))), (S("oben"), None, "wave", "joy", dict(zu=(700, 600))), (S[3] - .12, (540, 1165, .6), "side", "joy", dict(zu=(800, 700))),
                         (I("Vergiss"), None, "shock", "wow", dict(zu=(540, 1100))), (I("Hitze"), None, "up", "sad", dict(zu=(540, 900))), (I("Und") - .05, None, "sad", "sad", dict(zu=(700, 700))), (I("giftiger"), None, "shock", "sad", dict(zu=(760, 800))),
                         (A.a, (540, 1165, .6), "fly", "wow", dict(zu=(540, 1400))), (A("ganz"), None, "up", "wow", dict(zu=(540, 300))), (A("In") - .1, (150, 1165, .42), "point", "happy", dict(zu=(560, 700))), (A("warfen"), (540, 1175, .30), "up", "wow", dict(zu=(540, 800))), (A("aus"), None, "shock", "wow", dict(zu=(540, 900))), (A[1], (150, 1165, .42), "point", "wow", dict(zu=(540, 900))), (A("spuckte"), None, "shock", "wow", dict(zu=(540, 700), huepf=True)), (A[2], (150, 1165, .42), "think", "think", dict(zu=(540, 800))), (A("schlagartig"), None, "shock", "wow", dict(zu=(540, 800), huepf=True)), (A("Und", 3), (170, 1165, .44), "point", "think", dict(zu=(540, 850))), (A("Hälfte"), None, "shock", "wow", dict(zu=(540, 800))), (A[3] - .1, (540, 1165, .8), "shock", "wow", dict(zu=(540, 640))),
                         (M.a, (930, 1165, .42), "think", "think", dict(zu=(540, 700))), (M("Hawaii"), (160, 1165, .42), "point", "happy", dict(zu=(540, 700))), (M("Der", 2), (140, 1165, .38), "wave", "happy", dict(zu=(540, 700))), (M("Da"), None, "shock", "wow", dict(zu=(540, 1000))), (M[1], None, "hug", "sad", dict(zu=(540, 900))), (M("Allein"), None, "sad", "sad", dict(zu=(540, 900))), (M[2], (540, 1175, .24), "up", "wow", dict(zu=(600, 700))), (M("Schwere"), (930, 1165, .40), "sad", "sad", dict(zu=(520, 700))), (M("überlebt"), (900, 1165, .46), "up", "joy", dict(zu=(540, 700), huepf=True)),
                         (E.a, (130, 1165, .38), "up", "joy", dict(zu=(560, 700))), (E("Nur"), (150, 1165, .42), "point", "think", dict(zu=(540, 800))), (E[1] - .1, (470, 1165, .62), "hold", "joy", dict(zu=(770, 700))), (E("DEM"), None, "point", "joy", dict(zu=(770, 700)))], hops=[], spins=[], start="da"),
        sfx=ton("vulkan-spawn", dazu=[(.02, "whoosh", .30), (AUF, "impact", .5), (A("durchschlug") + .1, "impact", .5), (A("spuckte"), "impact", .55), (M("bricht"), "impact", .5)]))
