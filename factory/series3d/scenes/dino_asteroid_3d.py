"""dino-asteroid-3d: 7 Fakten ueber den Dino-Asteroiden, 3D-Look v2 (24.12.2026, Produktions-Agent 2, Umbau).
Klammer: Im Fenster steht am Anfang ein Dino-Schatten mit Fragezeichen, am Schluss sitzt dort der Spatz.
Echt gerechnet: Asteroid 10 km gegen Everest 8,85 km, Berlin-Muenchen auf der Karte (504 km), Krater 180 km = 3 Einheiten im Block, Wasserloecher auf dem Kraterrand, Welle 1500 m gegen 4 x 330 m Eiffelturm, Freiheitsstatue 93 m gegen 100 m.
Zum Wiederverwenden: himmel()/wiese() = Landschaft, die mit dem Abschnitt mitfaehrt, scan() = Roentgenstrahl faehrt ueber eine Figur, meerband(), staub() = Staubdecke, karte() = kippende Artenkarten, zimmer() = Fenster mit Garten"""
import math, cv2, numpy as np
from random import Random
import bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop, blit, Spr
sn, cs, pi = math.sin, math.cos, math.pi
W, H = S3.W, S3.H; _c = {}; st = None

# -------------------------------------------------------------------- Helfer
def schieb(P): A, B = P.xy(540, 760), getattr(P, "fixed", P).xy(540, 760); return A[0] - B[0], A[1] - B[1]
def himmel(P, oben, unten, y1=1150, a=1.):
    """Farbverlauf als eigener Himmel; faehrt mit dem Abschnitt mit"""
    dx, dy = schieb(P); dx = int(dx) * (abs(dx) > 26); dy = int(dy) * (abs(dy) > 26); x0, x1, y0, y2 = max(0, dx), min(W, W + dx), max(0, dy), min(H, H + dy)
    if x1 <= x0 or y2 <= y0: return
    g = np.clip((np.arange(y0, y2) - dy) / y1, 0, 1)[:, None, None]; f = np.array(oben[::-1], float) * (1 - g) + np.array(unten[::-1], float) * g; r = P.img[y0:y2, x0:x1]
    if a >= .99: r[:] = np.repeat(f, x1 - x0, 1).astype(np.uint8)
    else: r[:] = (r * (1 - a) + f * a).astype(np.uint8)
def tp(P, name, x, y, sc, tint=(1, 1, 1), rot=0., a=1., frame=None, fuss=False, flip=False, phase=0., fps=30, sh=0.):
    """Requisite einfaerben; tint = BGR-Faktor"""
    q = prop(name); s = q["spr"][int((P.t + phase) * fps) % q["n"] if frame is None else int(frame) % q["n"]]; X, Y, z = P.xy(x, y); ay = s.h * .985 if fuss else None
    if sh: S = s.shadow(); blit(P.img, S, X + 16 * sc, Y + 30 * sc, sc * z * 4, rot, sh * a, None if ay is None else S.w / 2, None if ay is None else (ay + 60) / 4)
    blit(P.img, s, X, Y, sc * z, rot, a, None, ay, -1 if flip else 1, tint=tint)
def wiese(P, tint=(1, 1, 1), y=1440): tp(P, "urwiese", 540, y, 1.10, tint)
def wiese_stirbt(P, k, tint=(1, 1, 1)):      # Blumen welken: Ueberblendung zur kahlen Wiese
    k < 1 and wiese(P, tint); k > 0 and tp(P, "urwiese_kahl", 540, 1440, 1.10, tint, a=k)
def ruhig(P, k=.72):      # Bild unter dem Untertitel sanft abdunkeln
    a = 1130; g = 1 - (1 - k) * np.clip((np.arange(a, H) - a) / 240, 0, 1); z = P.img[a:H]; z[:] = cv2.multiply(z, np.broadcast_to((g * 255).astype(np.uint8)[:, None, None], z.shape), scale=1 / 255)
def nachhall(P):      # alter Untertitel blendet kurz aus (heller Hintergrund)
    for c in P.st.cap:
        e = (P.t - c["t1"]) / .16
        if 0 <= e < 1: sp = P.st.cap_img(c, len(c["w"]) - 1); blit(P.img, sp, 540, 1165 + sp.h / 2, 1., 0, 1 - e)
def feuerball(P, x, y, R, wi=-40, a=1.):
    P.halo(x, y, R * 3.2, (255, 150, 60), .55 * a); P.komet(x, y, R, wi, a, eis=False, kern="asteroid_glut", L=8.)
def staub(P, k, y0=250, y1=760, farbe=(.42, .52, .66), seed=1, tempo=40):
    """Staubdecke: viele dunkle Wolken ziehen auf, k = 0..1"""
    r = np.random.default_rng(seed); s = prop("wolke")["spr"][0]
    for i in range(26):
        q, x0, y = r.uniform(.7, 1.4), r.uniform(0, 1700), r.uniform(y0, y1); b = cl(k * 1.5 - .5 * i / 26)
        if b > .01: x = (x0 + P.t * tempo * q) % 1700 - 310; X, Y, z = P.xy(x, y - 260 * (1 - eout(b))); f = .75 + .3 * r.uniform(); blit(P.img, s, X, Y, 1.05 * q * z, 0, .80 * b, tint=tuple(v * f for v in farbe))
        else: r.uniform()
def meerband(P, y0=1050, tint=1.):
    """Meer von y0 bis unten, mit wandernden Wellenlinien"""
    X, Y, z = P.xy(0, y0); dx, _ = schieb(P); dx = dx * (abs(dx) > 26); x0, x1 = int(max(0, dx)), int(min(W, W + dx)); y = int(max(0, Y))
    if y >= H or x1 <= x0: return
    g = np.linspace(0, 1, H - y)[:, None, None]; f = (np.array([214, 132, 30]) * (1 - g) + np.array([110, 48, 10]) * g) * tint; P.img[y:, x0:x1] = np.repeat(f, x1 - x0, 1).astype(np.uint8)
    for i in range(9):
        yy = y0 + 18 + i * i * 7.5; q = np.array([P.xy(x, yy + (3 + i) * sn(x * .018 - P.t * (2.2 - i * .1) + i * 1.7))[:2] for x in range(-20, 1110, 22)]); q = q[(q[:, 0] >= x0 - 30) & (q[:, 0] <= x1 + 30)]
        len(q) > 1 and cv2.polylines(P.img, [np.int32(q * 16)], False, tuple(int(v * tint) for v in (250, 196, 110)), 2 + i // 3, cv2.LINE_AA, 4)
def scan(P, x, y, sc, xs, a_dunkel=.62):
    """links von xs sieht man das Roentgenbild, rechts davon den Fisch"""
    X = int(cl(P.xy(xs, 0)[0], 0, W)); roh = P.img.copy(); P.p("loeffelstoer", x, y, sc, sh=.3)
    if X <= 0: return
    N = P.img.copy(); P.img[:] = (roh * (1 - a_dunkel) + np.array([70, 26, 6]) * a_dunkel).astype(np.uint8); [cv2.line(P.img, (gx, 0), (gx, H), (110, 58, 22), 1) for gx in range(0, W, 60)]; [cv2.line(P.img, (0, gy), (W, gy), (110, 58, 22), 1) for gy in range(0, H, 60)]; tp(P, "loeffelstoer_xray", x, y, sc); tp(P, "loeffelstoer_xray", x, y, sc, a=.55)
    P.img[:, X:] = N[:, X:]
    if X < W: P.trail([(xs, 330 + 40 * i) for i in range(20)], (255, 220, 120), 16, 1.); P.trail([(xs, 1090 - 40 * i) for i in range(20)], (255, 220, 120), 16, 1.)
def kf(a): return 1 + .10 * cs(2 * a + .5) + .05 * sn(3 * a)      # Form des Knochens wie im Modell
def ring(P, x, y, sc, r, col, th=9, a=1., k=1.):      # kraeftige Linie auf dem hellen Knochen
    if k < .02 or a < .03: return
    u = 620 / 2.6 * sc; q = np.int32(np.array([P.xy(x + u * r * kf(b) * cs(b), y - u * r * kf(b) * sn(b))[:2] for b in np.linspace(pi / 2, pi / 2 - 2 * pi * k, 90)]) * 16); o = P.img.copy() if a < .98 else P.img
    cv2.polylines(o, [q], False, tuple(int(v * .45) for v in col), int(th * 1.7), cv2.LINE_AA, 4); cv2.polylines(o, [q], False, col, int(th), cv2.LINE_AA, 4); a < .98 and cv2.addWeighted(o, a, P.img, 1 - a, 0, P.img)
def kasten(w, h, farbe, r=34):
    key = ("k", w, h, farbe)
    if key not in _c:
        from PIL import Image, ImageDraw; s = 2; im = Image.new("RGBA", ((w + 20) * s, (h + 34) * s)); d = ImageDraw.Draw(im); dk = tuple(int(v * .55) for v in farbe); d.rounded_rectangle([10 * s, 22 * s, (w + 10) * s, (h + 24) * s], r * s, fill=dk + (255,)); d.rounded_rectangle([10 * s, 8 * s, (w + 10) * s, (h + 8) * s], r * s, fill=farbe + (255,), outline=(255, 246, 228, 255), width=7 * s); _c[key] = Spr(np.array(im)[..., [2, 1, 0, 3]].copy())
    return _c[key]
def karte(P, name, x, y, w, h, farbe, t0, weg=None, tint=(1, 1, 1), g=.80, frame=None, dreh=1):
    """Artenkarte mit Figur; ab weg kippt sie grau um und faellt aus dem Bild"""
    e = P.t - t0
    if e < 0: return
    k = back(e / .36, 1.8); u = 0 if weg is None else max(0, P.t - weg); f = cl(u / .18); rot = dreh * (62 * u + 90 * u * u) + (3 * sn(P.t * 38) if weg and -.35 < P.t - weg < 0 else 0); y = y + 1500 * u * u - 160 * u; s = kasten(w, h, farbe); X, Y, z = P.xy(x, y)
    if Y > H + 400: return
    gr = tuple(1 - .5 * f for _ in range(3)); blit(P.img, s.shadow(), X + 8, Y + 22, k * z * 2, rot, .35); blit(P.img, s, X, Y, k * z / 2, rot, 1., tint=gr); q = prop(name)["spr"][int(P.t * 30) % prop(name)["n"] if weg is None or u <= 0 else 0]; m = g * min(w / q.w, h / q.h); blit(P.img, q, X, Y - 4, k * z * m, rot, 1., tint=tuple(c * (1 - .72 * f) for c in tint))
def zimmer(P, abend=0., tint=(1, 1, 1)):
    """Fensterwand; vorher wird der Garten im Fensterloch gezeichnet"""
    mi = lambda a, b: tuple(lerp(p, q, abend) for p, q in zip(a, b)); himmel(P, mi((96, 176, 244), (120, 70, 150)), mi((214, 238, 252), (255, 176, 96)), 1100); P.wolken(26, 430, 560, 3, .75, .5, 4, (1 - .15 * abend, 1 - .1 * abend, 1)); X, Y, z = P.xy(540, 1330); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(430 * z * 8), mi((92, 186, 112), (60, 92, 70)), -1, cv2.LINE_AA, 3)
def wand(P): P.p("zimmerfenster", 540, 960, 1.035, sh=0)
def dinoschatten(P, x, y, sc, a, col=(46, 22, 30)):      # schwarzer Umriss
    q = prop("dino"); s = q["spr"][int(P.t * 30) % q["n"]]; X, Y, z = P.xy(x, y); blit(P.img, s, X, Y, sc * z, 0, a, None, s.h * .985, tint=(.34, .24, .27))

# Wasserloecher wie im Modell (Random(3): Radius, Groesse)
_R = Random(3); LOCH = []
for i in range(15): a_ = math.radians(196 + 148 * i / 14); r_ = 1.47 + _R.uniform(-.05, .05); _R.uniform(.075, .11); LOCH.append((r_ * cs(a_), r_ * sn(a_)))
BK = .90; BX, BY = 540, 800
def bk(x, y, z_): s = 1080 / 6.2 * BK; c, d = cs(math.radians(34)), sn(math.radians(34)); return BX + s * x, BY - s * ((z_ - .36) * c + y * d)

def direct(V):
    Z = worte(V); T = V.dur; st_ = st.stars
    TAG = ("hook", "size", "wave", "species", "birds")
    def sterne(img, t, cx, cy):
        if V.at(t)["key"] not in ("hook", "wave", "species", "birds", "fisch"): st_(img, t, cx, cy)
    st.stars = sterne

    # ================================================================ HOOK: Fruehlingswiese, Feuerball; dann das Fenster
    def hook(P, t, oxi):
        h = Z["hook"]; fr = h("Frühling"); b = h[1] - .04; fe = h("Fenster")
        Q = P.teil(h.a, b, None, "links")
        if Q:
            k = ss(1.0, b, t); himmel(Q, (lerp(70, 190, k), lerp(156, 96, k), lerp(236, 110, k)), (lerp(205, 255, k), lerp(236, 196, k), lerp(252, 140, k)), 1000); Q.wolken(30, 420, 640, 4, .8, .6, 2); u = ein(t / (b + .5), 1.3); x, y, R = lerp(850, 650, u), lerp(505, 610, u), lerp(62, 150, u); feuerball(Q, x, y, R, -42); wiese(Q)
            zi = 3 * sn(t * 40) * ss(2.4, 3.2, t); Q.p("langhals", 350 + zi, 1112, .62, anchor="foot", sh=.3, phase=.4); Q.p("trike", 850 - zi, 1130, .60, anchor="foot", sh=.3); Q.p("dino", 612 + zi, 1150, .55, anchor="foot", sh=.3)
            Q.word("DINO-ASTEROID", 540, 300, 128, -3, fr - .62, "cream", 0, wave=3, shine=.8); Q.word("IM FRÜHLING!", 540, 310, 136, fr - .30, None, "gold", .02, "pop");
            r = np.random.default_rng(3)
            for i in range(26):      # Bluetenblaetter
                x0, v, s_ = r.uniform(0, 1150), r.uniform(.6, 1.3), r.uniform(5, 10); X, Y, z = Q.xy((x0 - t * 90 * v) % 1150 - 30, (r.uniform(300, 1150) + t * 70 * v) % 900 + 280); cv2.ellipse(Q.img, (int(X * 8), int(Y * 8)), (int(s_ * 1.5 * 8), int(s_ * (.4 + .5 * abs(sn(t * 3 + i))) * 8)), t * 80 * v + i * 40, 0, 360, [(214, 182, 255), (255, 255, 255), (190, 150, 255)][i % 3], -1, cv2.LINE_AA, 3)
        Q = P.teil(b, None, "rechts")
        if Q:
            zimmer(Q, .9); k = ss(h("letzte") - .1, h("letzte") + .35, t); Q.halo(560, 760, 460, (255, 190, 110), .8); lu = eout((t - h("Fakten") - .05) / .35) if t > h("Fakten") + .05 else 0; ho = eout((t - h("letzte") + .1) / .5) if t > h("letzte") - .1 else 0; dinoschatten(Q, 590 + 26 * sn(t * 5) * (1 - ho), lerp(lerp(1700, 1400 + 22 * sn(t * 9), lu), 1075, ho), 1.02 + .05 * sn(t * 3), 1.)      # erst lugt nur der Kopf hervor
            for i in range(14): v = .7 + .05 * i; X, Y, z = Q.xy((i * 97 + 300 - t * 210 * v) % 760 + 160, 430 + (i * 71 + t * 90 * v) % 640); cv2.ellipse(Q.img, (int(X * 8), int(Y * 8)), (13 * 8, int((4 + 5 * abs(sn(t * 3 + i))) * 8)), t * 90 + i * 40, 0, 360, [(214, 182, 255), (255, 255, 255), (190, 150, 255)][i % 3], -1, cv2.LINE_AA, 3)
            wand(Q); Q.word("7 FAKTEN", 540, 262, 170, h("7") - .05, h("letzte") - .05, "gold", .025, "pop"); Q.tag("Nr. 7 sitzt hier", 540, 262, 74, "orange", h("letzte") + .1); Q.word("?", 385, 690, 300, h("sitzt"), None, "gold", 0, "pop", wave=14); Q.word("?", 800, 620, 170, fe - .05, None, "cream", 0, "pop", wave=14)
        ruhig(P); oxi(); nachhall(P)

    # ================================================================ 1 FISCHE
    def fisch(P, t, oxi):
        h = Z["fisch"]; fi = h("Fische"); ki = h("Kiemen"); gl = h("Glas"); b = h[1] - .10; wi = h("wie"); bi = h("bis"); en = h.ende(1) - .75
        Q = P.teil(h.a, b, None, "oben")
        if Q:
            himmel(Q, (18, 92, 150), (6, 34, 78), 1300)
            B = np.zeros((H // 8, W // 8, 3), np.uint8)      # Lichtstrahlen klein rechnen, sonst kostet das Weichzeichnen Sekunden pro Bild
            for i in range(6): xx = Q.xy(60 + i * 200 + 40 * sn(t * .5 + i), 0)[0]; cv2.fillPoly(B, [np.int32([(xx / 8, 26), (xx / 8 + 8, 26), (xx / 8 - 34, 132), (xx / 8 - 48, 132)])], (44, 34, 14), cv2.LINE_AA)
            cv2.add(Q.img, cv2.resize(cv2.GaussianBlur(B, (0, 0), 3), (W, H), interpolation=cv2.INTER_LINEAR), Q.img)
            for i in range(16): u = (t * .22 + i * .137) % 1; X, Y, z = Q.xy(70 + (i * 233) % 960 + 14 * sn(t * 2 + i), 1150 - 900 * u); cv2.circle(Q.img, (int(X * 8), int(Y * 8)), int((5 + i % 4 * 3) * 8), (250, 220, 160), 2, cv2.LINE_AA, 3)
            zo = ss(gl - .35, gl + .35, t); e = eout((t - h.a + .15) / 1.3); x = lerp(lerp(1500, 540, e), 588, zo); y = lerp(725 + 12 * sn(t * 1.6), 735, zo); sc = lerp(1.0, 1.95, zo); xs = -80 + 1300 * ss(ki - .30, ki + .55, t); scan(Q, x, y, sc, xs)
            Q.word("FRÜHLING?", 540, 330, 168, h("Frühling") - .1, fi - .12, "gold", .02, "pop"); Q.word("FISCHE!", 540, 330, 178, fi - .06, ki - .25, "blau", .02, "pop"); Q.word("KIEMEN", 540, 330, 168, ki - .06, gl - .15, "cream", .02, "pop"); Q.word("GLASKÜGELCHEN", 540, 330, 124, gl - .05, None, "gold", .015, "pop")
            Q.tag("Löffelstör, 66 Mio. Jahre alt", 430, 1075, 48, "dunkel", fi + .15, gl - .3)
            if t > gl:
                r = np.random.default_rng(8); a = ss(gl, gl + .3, t)
                for i in range(13):
                    gx, gy, gr = 540 + r.uniform(-112, 96), 735 + r.uniform(-88, 78), r.uniform(10, 17) * back(cl((t - gl - .03 * i) / .3), 2); X, Y, z = Q.xy(gx, gy); Q.halo(gx, gy, 34, (255, 150, 40), (.4 + .3 * sn(t * 7 + i * 1.9)) * a)
                    if gr > 2: cv2.circle(Q.img, (int(X * 8), int(Y * 8)), int(gr * 8), (20, 90, 190), -1, cv2.LINE_AA, 3); cv2.circle(Q.img, (int(X * 8), int(Y * 8)), int(gr * .84 * 8), (50, 165, 255), -1, cv2.LINE_AA, 3); cv2.circle(Q.img, (int((X - gr * .3) * 8), int((Y - gr * .35) * 8)), int(gr * .28 * 8), (235, 250, 255), -1, cv2.LINE_AA, 3)
                Q.pfeil(850, 520, 640, 690, 14, (90, 200, 255), 1., gl + .15); Q.tag("vom Einschlag", 800, 480, 56, "orange", h("Einschlag") - .15)
        Q = P.teil(b, None, "unten")
        if Q:
            z_ = ss(bi - .20, bi + .25, t); zl = ss(wi - .28, wi + .05, t); x, y, sc = lerp(lerp(540, 300, zl), 540, z_), 700, lerp(lerp(1.02, .74, zl), 1.12, z_); Q.halo(x, y, 420, (255, 200, 130), .5); kn = h("Knochen"); wo = h("wuchsen"); k = back((t - b) / .4, 1.7) if t > b else 0; tp(Q, "knochenring", x, y, sc * k, frame=0, sh=.4)
            for i, r in enumerate((.37, .54, .71, .88)): t0 = wo + .10 * i; e = t - t0; 0 < e and t < bi and ring(Q, x, y, sc, r, (40, 130, 255), 9, 1 - .75 * ss(.5, 1.0, e), eout(e / .3))
            if t > wi - .1 and z_ < 1: xx = 780 + 700 * z_; Q.word("=", 540 + 700 * z_, 700, 150, wi - .02, None, "cream", 0, "pop"); kb = back((t - h("Baumringe") + .1) / .4, 1.7) if t > h("Baumringe") - .1 else 0; tp(Q, "baumscheibe", xx, 700, .78 * kb, frame=0, sh=.4); Q.tag("Baum", xx, 985, 54, "orange", h("Baumringe") + .1)
            z_ < .5 and Q.tag("Fischknochen", x, lerp(1040, 985, zl), 54, "blau", kn - .05, bi - .25); Q.word("JAHRESRINGE", 540, 330, 134, wo + .35, bi - .2, "cream", .02, "pop")
            if t > bi:      # Ringe zaehlen hoch, der letzte bleibt gruen stehen
                for i, r in enumerate((.37, .54, .71, .88, 1.055)):
                    t0 = bi + .12 * i; e = t - t0
                    if e > 0: ring(Q, x, y, sc, r, (70, 215, 60) if i == 4 else (40, 130, 255), 17 if i == 4 else 8, 1. if i == 4 else .75 * (1 - ss(.25, .6, e)), eout(e / .22))
                Q.word("TOD IM FRÜHLING", 540, 330, 116, h("letzten") + .02, None, "gruen", .015, "pop"); Q.pfeil(900, 470, 540 + 620 / 2.6 * 1.12 * kf(.75) * cs(.75) + 14, 700 - 620 / 2.6 * 1.12 * kf(.75) * sn(.75) - 10, 14, (120, 255, 150), 1., en - .15); Q.tag("letzter Ring: Frühling", 660, 1050, 56, "gruen", en - .05)
        oxi()

    # ================================================================ 2 GROESSE
    KM = 43.; GY = 1085
    def kmh(name):      # sichtbarer Kasten des Teils (Bildpunkte)
        k = ("bb", name)
        if k not in _c: a = prop(name)["spr"][0].m[0][..., 3]; ys, xs = np.nonzero(a > .4 * a.max()); _c[k] = (xs.min(), xs.max(), ys.min(), ys.max(), a.shape[1], a.shape[0])
        return _c[k]
    def masst(P, name, xm, ybase, hoehe, **k):      # Teil so gross, dass es genau hoehe Bildpunkte hoch ist und auf ybase steht
        x0, x1, y0, y1, w, h_ = kmh(name); s = hoehe / (y1 - y0); tp(P, name, xm - ((x0 + x1) / 2 - w / 2) * s, ybase - (y1 - h_ / 2) * s, s, frame=0, **k); return s
    def size(P, t, oxi):
        h = Z["size"]; b = h[1] - .10; zk = h("zehn"); be = h("Berg"); o = h[2] - .22
        Q = P.teil(h.a, b, None, "links")
        if Q:
            au = h("selbst") + .05; Q.silhouette("asteroid", 540, 740, 1.15 + .04 * sn(t * 3), 14 * sn(t * .9), (255, 170, 90), t_auf=au); Q.word("?", 540, 560, 260, h("der") - .05, au - .15, "gold", 0, "pop", wave=12); Q.word("DER ASTEROID", 540, 320, 138, h("Asteroid") - .06, None, "cream", .02, "pop"); t > au and Q.eyes(540, 760, 235, "happy", t, (.3, 0))
        Q = P.teil(b, o, "rechts", "oben")
        if Q:
            X, Y, z = Q.xy(0, GY); cv2.line(Q.img, (int(Q.xy(-40, GY)[0]), int(Y)), (int(Q.xy(1120, GY)[0]), int(Y)), (255, 226, 190), 8, cv2.LINE_AA); e = eout((t - b) / .7); xa = lerp(-300, 275, e); ho = 10 * KM; masst(Q, "asteroid", xa, GY - 4 - 60 * abs(sn((t - b) * 7)) * math.exp(-(t - b) * 3) - 7 * abs(sn(t * 4.2)), ho, rot=2.6 * sn(t * 4.2)); vk = ss(b + .15, zk + .12, t); Q.trail([(548, GY - ho * vk * i / 12) for i in range(13)], (90, 210, 255), 13, 1.); [Q.trail([(530, GY - KM * i), (568, GY - KM * i)], (120, 225, 255), 7, 1.) for i in range(1, 11) if i <= 10 * vk + .01]; [Q.halo(275 + 215 * sn(i * 1.7 + t * .8), GY - 30 - ((t * 130 + i * 61) % 480), 16, (255, 190, 120), .7) for i in range(9)]; t > b + .5 and Q.eyes(xa, GY - ho * .52, ho * .42, "happy", t, (.5, 0))
            Q.word(f"{10 * ss(b + .15, zk + .12, t):.0f} KM", 275, 530, 120, zk - .45, None, "gold", 0, "pop", 1., True, 2., shine=-9) if t > zk - .45 else None
            gr = h("grösser"); hb = h("höchste") - .12
            if t > hb:
                e = back((t - hb) / .5, 1.5); masst(Q, "everest", 775, GY + 6, max(4, 8.85 * KM * e), sh=0.); Q.tag("Mount Everest", 830, 1125, 50, "blau", be - .05); Q.word("8,85 KM", 800, 530, 112, be + .05, None, "eis", .02, "pop")
            if t > gr - .05: k = eout((t - gr) / .5); [Q.trail([(lerp(80, 80 + 940 * k, (i + .1) / 14), GY - ho), (lerp(80, 80 + 940 * k, (i + .7) / 14), GY - ho)], (90, 210, 255), 9, 1.) for i in range(14)]
            Q.word("GRÖSSER ALS DER EVEREST!", 540, 320, 90, gr + .1, None, "cream", .012, "pop")
        Q = P.teil(o, None, "unten")
        if Q:
            himmel(Q, (120, 60, 90), (255, 168, 96), 1050); u = (t - o) / (h.z - o); feuerball(Q, lerp(700, 640, u), lerp(330, 420, u), lerp(290, 350, u), -52); g = 1 - .35 * u; wiese(Q, (.72 * g, .70 * g, .88 * g)); w = 5 * sn(t * 46); [tp(Q, n, x, y, s_, (g, g, g), fuss=True, phase=ph) for n, x, y, s_, ph in (("langhals", 930 + w, 1085, .40, .4), ("trike", 800 - w, 1140, .44, 0), ("dino", 575 + w, 1150, .42, 0))]; Q.word("VIEL ZU GROSS!", 560, 330, 122, o + .45, None, "cream", .02, "pop"); ruhig(P)
            [Q.tag("!", x, y, 60, "rot", o + .9 + .15 * i) for i, (x, y) in enumerate(((490, 860), (1000, 800), (735, 905)))]
        oxi()
        if t > o: nachhall(P)

    # ================================================================ 3 TEMPO
    def speed(P, t, oxi):
        h = Z["speed"]; b = h[1] - .10; zw = h("20"); se = h("Sekunde"); au = h("auf")
        Q = P.teil(h.a, b, None, "rechts")
        if Q:
            hit = h("Erde") - .02; R = 300 + 40 * ss(h.a, hit, t); ex, ey = 700, 830; Q.planet("earth", ex, ey, R, lon=-62, lat=16, sun=(-34, 24), glow=(110, 170, 255)); ix, iy = ort(-89.5, 21.3, ex, ey, R, -62, 16); t < hit + .3 and Q.eyes(ex + 40, ey + 40, R * .8, "wow", t, (-1, -1), 1 - ss(hit - .05, hit + .1, t)); u = ein((t - h.a) / (hit - h.a), 1.35)
            if t < hit: x, y = lerp(-60, ix, u), lerp(620, iy, u); Q.wind(300, 1000, 12, 2900, .5, (150, 200, 255)); feuerball(Q, x, y, lerp(56, 14, u), 180 + math.degrees(math.atan2(iy - 620, ix + 60)))
            else: e = t - hit; Q.halo(ix, iy, 420 * eout(e / .3) + 60, (255, 210, 130), 1.); Q.halo(ix, iy, 160, (255, 250, 230), 1.); [Q.trail([(ix + r_ * cs(a), iy + r_ * .8 * sn(a)) for a in np.linspace(0, 2 * pi, 40)], (120, 210, 255), 12, max(0, 1 - e / .9)) for r_ in (380 * eout(e / .8), 250 * eout(e / .8)) if r_ > 5]; Q.burst(ix, iy, hit, 60, "spark", 620, .9, 4)
            Q.word(f"{20 * ss(h('raste'), zw + .25, t):.0f} KM", 330, 330, 190, h("raste"), None, "gold", 0, "pop", 1., True, 2., shine=-9); Q.word("PRO SEKUNDE", 330, 480, 84, h("raste") + .1, None, "cream", .015, "pop", maxw=560)
        Q = P.teil(b, None, "links")
        if Q:
            mx, my, U = 560, 735, 1100 / 4.6 * .80; pt = lambda x, z_: (mx + (x + .1) * U, my - (z_ - .02) * U); B_, M_ = pt(.96, .71 + .1), pt(.378, -1.48 + .02); Q.halo(mx, my, 520, (120, 200, 255), .45); Q.p("karte_de", mx, my, .80, b, sh=.4); f0, f1 = h("von") - .05, h("München") + .05; u = ss(f0 + .30, f1 + .30, t)
            L_ = lambda q: (lerp(B_[0], M_[0], q) - 150 * sn(pi * q), lerp(B_[1], M_[1], q)); Q.word("25 SEKUNDEN", 540, 300, 140, h("25") - .06, None, "gold", .02, "pop"); [Q.trail([L_(i / 16), L_((i + .55) / 16)], (200, 240, 255), 7, .9) for i in range(16)] if t > h("du") else None
            u > .01 and Q.trail([L_(u * i / 24) for i in range(25)], (60, 150, 255), 24, 1.); Q.tag("Berlin", 905, B_[1] - 82, 58, "blau", h("Berlin") - .08); Q.tag("München", 880, M_[1] - 30, 58, "orange", h("München") - .12); Q.p("stoppuhr", 205, 520, .62, h("25") - .15, sh=.35, frame=min(25, int(25 * cl((t - f0 - .1) / (f1 + .2 - f0))))); Q.tag("504 km", 210, 760, 50, "dunkel", h("Sekunden") - .05); Q.burst(M_[0], M_[1], f1 + .25, 34, "confetti", 420, 1., 5)
        oxi()

    # ================================================================ 4 KRATER
    def crater(P, t, oxi):
        h = Z["crater"]; kr = h("Krater") + .12; b = h("180") - .08; zu = h[1]; ks = h("Kalkstein"); wl = h("Wasser"); bo = h("Bogen")
        Q = P.teil(h.a, b, None, "oben")
        if Q:
            k = ss(h.a, b, t); R = lerp(300, 420, k); Q.halo(540, 740, R * 1.6, (110, 170, 255), .4); lon, lat = lerp(-60, -88, eout((t - h.a) / 1.)), 15; Q.planet("earth", 540, 740, R, lon=lon, lat=lat, sun=(-34, 24), glow=(110, 170, 255)); px, py = ort(-89.5, 21.3, 540, 740, R, lon, lat); s = 150 / prop("pin")["spr"][0].h; e = h("Krater") + .05
            if t > e: u = ((t - e) * 1.2) % 1; q = [Q.xy(px + (20 + 100 * u) * cs(a), py + (14 + 66 * u) * sn(a))[:2] for a in np.linspace(0, 6.3, 40)]; cv2.polylines(Q.img, [np.int32(np.array(q) * 8)], False, (70, 170, 255), 6, cv2.LINE_AA, 3)
            Q.p("pin", px, py, s * 1.25, e, anchor="foot", inn="drop"); Q.word("MEXIKO", 540, 330, 178, kr - .06, None, "gruen", .02, "pop")
        Q = P.teil(b, None, "unten")
        if Q:
            f = 38 * (1 - ss(zu - .05, zu + .85, t)) * 1.; f = 38 if t < zu - .05 else f; Q.halo(BX, BY, 620, (120, 220, 200), .35); tp(Q, "krater_block", BX, BY, BK, frame=int(round(f)), sh=.35)
            z8 = h("180"); uf = f / 40; kd = uf * uf * (3 - 2 * uf); lid = lambda x, y, z_=.28: bk(x, y + .15 * kd, z_ + 2.02 * kd)
            for i in range(17):      # Wellen auf dem Meer
                wx, wy = -2.35 + (i * .83) % 4.7, .55 + .32 * (i % 4); X_, Y_ = lid(wx + .06 * sn(t * 1.6 + i), wy); q = np.array([Q.xy(X_ + v, Y_ - 5 * abs(sn(v / 10.)))[:2] for v in range(-31, 32, 4)]); cv2.polylines(Q.img, [np.int32(q * 8)], False, (255, 226, 176), 3, cv2.LINE_AA, 3)
            Q.tag("Meer", *lid(-1.95, 1.05), 38, "blau", b + .5); Q.tag("Land", *lid(-2.05, -.75), 38, "gruen", b + .6)
            if t < zu + .1:
                xa, ya = bk(-1.5, 0, -.45); xb, _y = bk(1.5, 0, -.45); Q.dim(xa, xb, ya + 6, z8 + .25, zu - .15, 1.0); Q.word(f"{180 * ss(b + .10, z8 + .55, t):.0f} KM", 540, 292, 176, b + .15, zu - .1, "gold", 0, "pop", 1., True, 2., shine=-9)
            Q.word("UNSICHTBAR?", 540, 330, 138, h("Sehen") + .12, h("liegt") - .1, "cream", .02, "pop"); ka = h("kaum")
            if zu + .5 < t < h("liegt"):      # Lupe sucht das Land ab und vergroessert wirklich
                u = t - zu - .5; lx, ly = 300 + 470 * u, 800 + 34 * sn(u * 5); X_, Y_, z = Q.xy(lx, ly); X_, Y_ = int(X_), int(Y_); r_ = 92; roh = Q.img.copy(); Q.p("lupe", lx + 32, ly + 38, .62, zu + .5, h("liegt") - .25); n = int(r_ / 1.9)
                if zu + .72 < t < h("liegt") - .25 and r_ < X_ < W - r_: m = cv2.resize(roh[Y_ - n:Y_ + n, X_ - n:X_ + n], (2 * r_, 2 * r_), interpolation=cv2.INTER_CUBIC); mk = np.zeros((2 * r_, 2 * r_, 1), np.uint8); cv2.circle(mk, (r_, r_), r_ - 3, 255, -1); a_ = Q.img[Y_ - r_:Y_ + r_, X_ - r_:X_ + r_]; a_[:] = np.where(mk > 0, m, a_)
            if t > h("tief") - .1:
                Q.word("KALKSTEIN", 540, 330, 160, ks - .06, h[2] - .1, "cream", .02, "pop"); x1, y1 = bk(-2.6, -1.85, -.20); x2, y2 = bk(2.6, -1.85, .20); a = ss(h("tief") - .1, h("tief") + .2, t) * (1 - ss(h[2] - .1, h[2] + .1, t)); a > .02 and [Q.trail([(lerp(x1, x2, i / 20), yy) for i in range(21)], (90, 210, 255), 9, a * (.7 + .3 * sn(t * 8))) for yy in (y1 + 6, y2 - 4)]; Q.tag("bis 1 km dick", 540, 1090, 54, "orange", ks + .1, h[2] - .1)
            if t > bo - .2:
                for i, (x, y) in enumerate(LOCH):
                    e = t - (bo + .055 * i); X_, Y_ = bk(x, y, .315)
                    if e > 0: Q.halo(X_, Y_, 62, (60, 190, 255), (.65 + .35 * sn(t * 5 - i * .5)) * min(1, e * 5)); Q.burst(X_, Y_, bo + .055 * i, 7, "spark", 90, .4, i, ((255, 220, 120), (255, 255, 255))); q = np.array([Q.xy(X_ + 21 * cs(a), Y_ + 12 * sn(a))[:2] for a in np.linspace(0, 6.3, 24)]); cv2.polylines(Q.img, [np.int32(q * 8)], False, (255, 250, 235), 4, cv2.LINE_AA, 3)
                e = ss(h("verrät") - .1, h("verrät") + .5, t); n = 44
                if e > 0: [Q.trail([bk(1.5 * cs(a), 1.5 * sn(a), .32), bk(1.5 * cs(a + .08), 1.5 * sn(a + .08), .32)], (60, 150, 255), 9, 1.) for i, a in enumerate(np.linspace(math.radians(-16), math.radians(196), n)) if i < n * e and i % 2 == 0]
                Q.word("WASSERLÖCHER", 540, 330, 118, wl - .06, None, "blau", .015, "pop"); Q.tag("Kraterrand", 540, 560, 50, "orange", h("verrät") + .25)
        oxi()

    # ================================================================ 5 WELLE
    def wave(P, t, oxi):
        h = Z["wave"]; ei = h("Einschlag") + .02; ts = h("Tsunamis"); hu = h("100"); b = h[1] - .10; ek = h("eineinhalb"); o = h[2] - .25
        Q = P.teil(h.a, b, None, "links")
        if Q:
            himmel(Q, (70, 60, 110), (240, 150, 100), 1100); Q.wolken(50, 330, 560, 5, .55, .9, 6, (.6, .62, .85)); PM = 5.6; k = eout((t - ts + .10) / .9) if t > ts - .10 else 0
            if t < ei: u = (t - h.a + .1) / (ei - h.a + .1); feuerball(Q, lerp(1180, 800, u), lerp(260, 1040, u), 74, -62)
            if k > 0: hh = 118 * PM * k; s = hh / (4.55 * 216); tp(Q, "riesenwelle", lerp(900, 790, ss(ts, b, t)), GY + 14 - (4.55 / 2 + .05) * 216 * s, s, sh=0)
            meerband(Q, 1050); Q.halo(800, 1040, 420, (255, 220, 150), max(0, 1 - (t - ei) / .7) if t > ei else 0); Q.burst(800, 1040, ei, 60, "spark", 620, 1., 6, ((255, 230, 180), (255, 255, 255))); x0, x1, y0, y1, w, h_ = kmh("freiheit"); tf = h("aus") - .1
            if t > tf: e = back((t - tf) / .4, 1.5); masst(Q, "freiheit", 215, 1085, max(3, 93 * PM * e))
            Q.word("TSUNAMI", 540, 320, 178, ts - .06, h("über") - .1, "blau", .02, "pop"); Q.word("ÜBER 100 M", 540, 320, 160, h("über") - .04, None, "gold", .02, "pop"); Q.tag("Freiheitsstatue: 93 m", 280, 1120, 40, "dunkel", h("Meter") - .1)
            if t > hu: X, Y, z = Q.xy(0, 1085 - 100 * PM); kk = eout((t - hu) / .4); [Q.trail([(70 + 900 * kk * (i + .1) / 13, 1085 - 100 * PM), (70 + 900 * kk * (i + .7) / 13, 1085 - 100 * PM)], (90, 210, 255), 9, 1.) for i in range(13)]
        Q = P.teil(b, None, "rechts")
        if Q:
            himmel(Q, (38, 34, 84), (222, 112, 92), 1100); Q.wolken(70, 300, 520, 5, .5, .8, 9, (.5, .5, .75)); PM = .475; k = ss(b - .1, ek + .25, t); hh = lerp(118, 1500, k) * PM; s = hh / (4.55 * 216); xw = 805 - 50 * ss(h("Nichts"), h.z, t); tp(Q, "riesenwelle", xw, GY + 14 - (4.55 / 2 + .05) * 216 * s, s * (1 + .05 * ss(h("Nichts"), h.z, t)), sh=0); meerband(Q, 1050, .85)
            masst(Q, "freiheit", 545, 1062, 93 * PM); Q.tag("93 m", 545, 1100, 32, "dunkel", b + .5, h[2] - .1); Q.word(f"{lerp(.1, 1.5, k):.1f} KM".replace(".", ","), 540, 310, 190, h("Kurz") + .1, None, "gold", 0, "pop", 1., True, 2., shine=-9); Q.tag("Computermodell", 850, 1105, 40, "dunkel", h("wohl") - .1, o + .1); tw = 330 * PM; t0 = h("Vier") - .10; [Q.halo(440, 1000 - 150 * i, 200, (255, 236, 200), .85 * ss(t0, t0 + .4, t)) for i in range(4)]
            for i in range(4):
                ti = t0 + .20 * i
                if t > ti: e = t - ti; dy = -700 * (1 - eout(e / .25, 2)) if e < .25 else -14 * math.exp(-(e - .25) * 7) * abs(sn((e - .25) * 14)); masst(Q, "eiffelturm", 440 + 2.2 * i * sn(t * 9) * ss(h("Nichts"), h.z, t), 1078 - tw * i + dy, tw, tint=(.30, .32, .42)); Q.burst(440, 1078 - tw * i, ti + .24, 10, "spark", 130, .4, i)
            Q.tag("4 x Eiffelturm", 212, 470, 48, "orange", t0 + .85)
        ruhig(P, .8); oxi(); nachhall(P)

    # ================================================================ 6 DUNKELHEIT, ARTEN
    B1, B2, G1 = (92, 168, 246), (255, 190, 90), (255, 214, 120)      # (Teil, Karte, faellt als Nummer .. oder None = ueberlebt, Farbe)
    ART = [("dino", 0, 0, B1), ("trike", 1, 2, B1), ("ammonit", 2, 4, B2), ("vogel", 3, None, B1), ("baumfarn", 4, None, G1), ("palme", 5, 1, G1), ("baum", 6, 3, G1), ("langhals", 7, 5, (255, 190, 200))]
    def species(P, t, oxi):
        h = Z["species"]; dk = ss(h("verdunkelte") - .1, h("Sonne") + .55, t); b = h[1] - .10; wo = h("fast"); pf = h("Pflanzen"); lt = h("Licht")
        Q = P.teil(h.a, b, None, "links")
        if Q:
            mi = lambda a, c: tuple(lerp(p, q, dk) for p, q in zip(a, c)); himmel(Q, mi((236, 150, 96), (34, 26, 30)), mi((255, 214, 150), (92, 66, 56)), 1050); Q.sonne(540, 560, lerp(150, 128, dk), a=1 - .55 * dk); t < h("Sonne") + .1 and Q.eyes(540, 570, 150, "happy" if t < h("Staub") else "wow", t, (0, 0), 1 - dk); staub(Q, dk, 300, 760); g = lerp(.95, .30, dk); we = ss(pf - .35, lt + .3, t); wiese_stirbt(Q, ss(wo - .1, h("fehlte") + .5, t), (g * .95, g, g * lerp(1, 1.12, dk)))
            for i, (x, y, s, n) in enumerate(((190, 1090, .62, "baumfarn"), (880, 1100, .70, "baumfarn"), (700, 1125, .42, "palme"))): tp(Q, n, x, y, s, (g * lerp(1, .45, we), g * lerp(1, .62, we), g * lerp(1, 1.15, we)), rot=(26 if x > 540 else -26) * we + 2 * sn(t * 2 + i), fuss=True)
            Q.word("STAUB!", 540, 320, 190, h("Staub") - .06, wo - .15, "cream", .02, "pop"); Q.word(f"RUND {620 * ss(wo - .1, h('Jahre') + .15, t):.0f} TAGE", 540, 330, 138, wo - .06, None, "gold", 0, "pop", 1., True, 2., shine=-9); Q.word("ZU WENIG LICHT", 540, 480, 112, h("fehlte") - .04, None, "eis", .02, "pop"); ruhig(P, .8)
            r = np.random.default_rng(5)
            for i in range(int(60 * dk)): X, Y, z = Q.xy((r.uniform(0, 1100) + 30 * sn(t + i)) % 1100, (r.uniform(250, 1150) + t * r.uniform(40, 110)) % 920 + 240); cv2.circle(Q.img, (int(X * 8), int(Y * 8)), int(r.uniform(2, 5) * 8), (96, 120, 150), -1, cv2.LINE_AA, 3)
        Q = P.teil(b, None, "rechts")
        if Q:
            himmel(Q, (60, 40, 92), (26, 18, 52), 1300); Q.halo(540, 700, 640, (255, 150, 90), .30)
            for n, i, nr, f in sorted(ART, key=lambda q: -1 if q[2] is None else q[2]):
                x, y = 162 + 252 * (i % 4), 560 + 330 * (i // 4); weg = None if nr is None else h("aller") - .25 + .30 * nr; karte(Q, n, x, y, 226, 296, f, b - .1 + .05 * i, weg, (.45, .62, .95) if i == 3 else (1, 1, 1), .86, dreh=(-1) ** i)
            Q.word("3 VON 4 ARTEN", 540, 305, 138, h("drei") - .08, None, "rot", .02, "pop"); k = h("starben"); [Q.halo(162 + 252 * c, 560 + 330 * r_, 210, (120, 255, 160), .35 * ss(k, k + .3, t)) for c, r_ in ((3, 0), (0, 1))]; Q.tag("überlebt", 918, 730, 46, "gruen", k + .05); Q.tag("überlebt", 162, 1060, 46, "gruen", k + .15); Q.word("AUSGESTORBEN", 410, 640, 104, k + .10, None, "cream", .015, "pop", maxw=720)
        oxi(); nachhall(P)

    # ================================================================ 7 SPATZ
    def birds(P, t, oxi):
        h = Z["birds"]; b = h[1] - .10; ni = h("nicht"); au = h("ausgestorben"); sp = h("Spatz")
        Q = P.teil(h.a, b, None, "links")
        if Q:
            k = ss(h.a, ni, t); himmel(Q, (lerp(40, 90, k), lerp(32, 90, k), lerp(44, 130, k)), (lerp(110, 240, k), lerp(84, 170, k), lerp(76, 130, k)), 1050); staub(Q, 1 - .75 * k, 280, 620); wiese_stirbt(Q, 1, (.52, .54, .56)); f = 1 - ss(au, h("Dinosaurier"), t)
            for i, (n, x, s) in enumerate((("langhals", 270, .56), ("dino", 790, .60), ("trike", 560, .52))): e = ss(au + .12 * i, h("Dinosaurier") + .15 * i, t); e < 1 and tp(Q, n, x, 1105 - 190 * e, s, (1.05, .85, .72) if e else (.6, .6, .6), a=.85 * (1 - e), fuss=True, frame=0)
            Q.word("AUSGESTORBEN?", 540, 320, 128, au - .06, ni - .42, "cream", .015, "pop"); ey = 1000; eg = h("sind") - .1; wa = 9 * sn(t * 34) * ss(ni - .5, ni, t); X, Y, z = Q.xy(540, ey)
            if t > eg: Q.halo(540, ey - 30, 260 + 180 * ss(ni - .3, ni + .2, t), (255, 210, 120), .8); ks = 1.7 * eout((t - eg) / .4); Q.p("ei", 540, ey, .62, eg, rot=wa, sh=.4)
            if t > ni - .35:
                n = int(1 + 8 * cl((t - ni + .35) / .5)); pts = [(-88, -20), (-58, 14), (-34, -22), (-6, 16), (20, -20), (46, 14), (70, -14), (90, 10), (96, -6)][:n + 1]; r_ = math.radians(wa); q = np.array([Q.xy(540 + x * cs(r_) - y * sn(r_), ey + x * sn(r_) + y * cs(r_))[:2] for x, y in pts]); cv2.polylines(Q.img, [np.int32(q * 8)], False, (40, 40, 70), 9, cv2.LINE_AA, 3); Q.strahlen(540, ey, 420, (255, 214, 130), 12, .7 * ss(ni - .1, ni + .2, t)); Q.word("NICHT GANZ!", 540, 320, 156, ni - .06, None, "gold", .02, "pop"); Q.burst(540, ey - 40, ni, 30, "star", 420, .9, 4, size=.6)
        Q = P.teil(b, None, "rechts")
        if Q:
            hal = h[2]; g = ss(hal - .2, hal + .4, t); zimmer(Q, .25 + .65 * g); Q.halo(560, 740, 420, (255, 214, 150), .5 + .3 * g); a = ss(h("ist") - .1, h("ist") + .3, t); a > 0 and dinoschatten(Q, 455, 1085, (1.02 + .07 * spring(t - hal - .3)) * lerp(.9, 1, a), .55 * a); wand(Q)
            e = t - sp + .32; u = eout(e / .45) if e > 0 else 0; x, y = lerp(1100, 735, u), lerp(300, 1092, u) - 90 * sn(pi * u); gr = .68
            u >= .97 and a > 0 and Q.halo(735, 850, 330, (140, 255, 150), .75 * a)
            if 0 < u < .97: tp(Q, "vogel", x, y - 160, .55, (.45, .60, .95), rot=-14)
            elif u >= .97: tp(Q, "spatz", x, y, gr * (1 + .06 * math.exp(-max(0, e - .45) * 8) * cs(e * 30)), fuss=True, frame=int((t - sp) * 30) % 60, sh=.4)
            Q.word("DER SPATZ!", 540, 300, 150, sp - .05, h("ist") - .1, "gold", .02, "pop"); Q.word("AUCH EIN DINOSAURIER!", 540, 300, 100, h("ist") - .02, None, "gruen", .015, "pop"); Q.burst(740, 900, h("einer") + .05, 46, "confetti", 620, 1.2, 8); Q.pfeil(840, 400, 765, 575, 18, (110, 255, 140), 1., h("ist") + .15); Q.tag("verwandt", 385, 475, 44, "orange", h("einer") + .1); Q.p("heart", 905, 760 - 90 * ((t * .6) % 1), .22, hal + .5, a=1 - ((t * .6) % 1), sh=0)
        ruhig(P); oxi(); nachhall(P)

    HO, FI, SI, SP, CR, WA, AR, BI = (Z[k] for k in ("hook", "fisch", "size", "speed", "crater", "wave", "species", "birds")); D = lambda **k: k
    mx, my, U = 560, 735, 1100 / 4.6 * .80; pt = lambda x, z_: (mx + (x + .1) * U, my - (z_ - .02) * U); B_, M_ = pt(.96, .81), pt(.378, -1.46); f0, f1 = SP("von") - .05, SP("München") + .05; fl = lambda q: (lerp(B_[0], M_[0], q) - 150 * sn(pi * q), lerp(B_[1], M_[1], q) + 95, .24)
    return dict(
        mood="playful", counter="FAKT", theme=dict(hook="space", fisch="deep", size="cold", speed="space", crater="teal", wave="dusk", species="dusk", birds="space"), trans=dict(fisch="left", size="right", speed="left", crater="right", wave="left", species="right", birds="left"),
        scenes=dict(hook=hook, fisch=fisch, size=size, speed=speed, crater=crater, wave=wave, species=species, birds=birds),
        cam=[(0, (0, 0, 1.0))], shake=[(SP("Erde"), 30), (WA("Einschlag") + .02, 30), (WA("Vier") + .15, 10), (WA("Vier") + .75, 12), (CR[1] + .8, 10)], rumble=[(WA("Nichts"), WA.z, 7), (HO("kam"), HO[1] - .3, 5)], blur=[], warp=[(.05, .5)], flash=[(SP("Erde"), .75), (WA("Einschlag") + .02, .6)],
        oxi=oxi_plan(V, [
            (HO.a, (120, 1175, .40), "shock", "wow", D(zu=(850, 420))), (HO("Frühling"), None, "hug", "love", D(zu=(560, 500))), (HO[1] - .1, "klein_links", "think", "think", D(zu=(560, 700))), (HO("sitzt"), None, "point", "wow", D(zu=(600, 760), huepf=True)),
            (FI.a, "klein_rechts", "shrug", "think", D(zu=(560, 700))), (FI("Fische"), None, "wave", "joy", D(zu=(540, 700))), (FI("Kiemen"), None, "sideL", "wow", D(zu=(540, 720))), (FI("Glas"), None, "pointL", "wow", D(zu=(560, 720), huepf=True)), (FI[1] - .1, "klein_rechts", "sideL", "happy", D(zu=(540, 700))), (FI("wie") - .2, (545, 1180, .30), "up", "happy", D(zu=(300, 700))), (FI("Baumringe"), None, "side", "joy", D(zu=(780, 700))), (FI("letzten") - .1, "klein_links", "point", "wow", D(zu=(560, 700))),
            (SI.a, "links", "think", "think", D(zu=(540, 740))), (SI("selbst") + .1, None, "shock", "wow", D(zu=(540, 740), huepf=True)), (SI[1] - .1, (545, 1180, .30), "sideL", "happy", D(zu=(260, 800))), (SI("höchste"), None, "up", "wow", D(zu=(780, 700))), (SI[2] - .25, (270, 1185, .74), "talk", "wow", D(zu=(700, 450), huepf=True)), (SI("Oh") - .05, None, "hug", "sad", D(zu=(760, 900))),
            (SP.a, (130, 1175, .40), "up", "wow", D(zu=(400, 500))), (SP("auf"), None, "shock", "wow", D(zu=(700, 760), huepf=True)), (SP[1] - .1, "links", "hold", "joy", D(zu=(300, 540))), (f0 - .55, fl(0), "fly", "wow", D(legs="fly", roll=20)), *[(f0 + (f1 - f0) * q, fl(q), None, None) for q in (.2, .4, .6, .8, 1.)], (f1 + .1, None, "wave", "joy", D(huepf=True)),
            (CR.a, "klein_links", "side", "happy", D(zu=(540, 700))), (CR("180") - .1, None, "point", "wow", D(zu=(540, 800))), (CR[1] - .1, None, "think", "think", D(zu=(540, 760))), (CR("kaum") - .05, None, "shrug", "meh", D(zu=(540, 760))), (CR("tief") - .1, None, "point", "happy", D(zu=(540, 900))), (CR("Wasser") - .1, None, "up", "joy", D(zu=(540, 760), huepf=True)),
            (WA.a, "klein_links", "side", "think", D(zu=(800, 800))), (WA("Tsunamis"), (620, 1180, .32), "shock", "wow", D(zu=(800, 640), huepf=True)), (WA[1] - .1, (150, 1180, .40), "up", "wow", D(zu=(700, 600))), (WA[2] - .25, (165, 1185, .56), "talk", "wow", D(zu=(480, 700), huepf=True)), (WA("Nichts") - .05, None, "shock", "wow", D(zu=(760, 600), huepf=True)), (WA("weg") + .05, (-160, 1180, .56), "fly", "wow", D(legs="fly", roll=-16)),
            (AR.a, "links", "up", "happy", D(zu=(540, 560))), (AR("Staub"), None, "shock", "wow", D(zu=(540, 560))), (AR("fehlte") - .1, None, "hug", "sad", D(zu=(700, 900))), (AR[1] - .1, (545, 1185, .27), "up", "sad", D(zu=(540, 700))), (AR("aus") - .1, None, "sad", "sad", D(zu=(540, 700))),
            (BI.a, "klein_links", "sad", "sad", D(zu=(540, 800))), (BI("nicht") - .1, None, "shock", "joy", D(zu=(540, 980), huepf=True)), (BI[1] - .1, "links", "side", "think", D(zu=(640, 800))), (BI("ist") - .1, None, "shock", "wow", D(zu=(640, 800), huepf=True)), (BI[2] - .25, (215, 1185, .60), "wave", "joy", D(zu=(770, 850), huepf=True))],
            hops=[], spins=[(T - .85, .8)], start="da"),
        sfx=ton("dino-asteroid-3d", dazu=[(.02, "whoosh", .30)]))
