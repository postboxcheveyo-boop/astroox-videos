"""funkeln-3d: Funkelt er? Dann ist es kein Planet (2.1.2027, Umbau von funkeln, Entwurf 4). Oxi muss vor dem Start den richtigen Punkt finden; das Fernrohr im Garten waere die Loesung und bleibt stehen.
Zum Wiederverwenden: garten() Nachtgarten ueber die ganze Breite · fernrohr() Rohr schwenkbar auf Stativ · rak() Oxis Rakete mit Oxi im Bullauge · punkt() Lichtpunkt, der ruhig leuchtet oder funkelt · luftfeld() wirbelnde warme und kalte Luft · wasser() Muenze im bewegten Schwimmbad · lampen() Planet aus vielen Laempchen · wuerfel() Luftschlange mit 38 Wuerfeln · kanzel() Blick aus der Rakete."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, W, H
from gewicht_3d import tp, himmel, ruhig, nachhall, linie, flirren, schnuppe, sterne
from sonnenfahrt_3d import oxi_an, poly
from neptun_3d import okular
from sonne_820_3d import kurve, ell
from sonne_planeten_3d import zeit, kreis, schein, rand, leer_
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
GOLD, EIS, WARM, KALT = (255, 206, 92), (150, 205, 255), (255, 128, 66), (72, 150, 255)
LI, RE = (255, 560), (812, 530)      # die zwei Punkte am Himmel
auf = lambda t, t0, d=.4, c=1.5: back((t - t0) / d, c) if t > t0 else 0.

# ------------------------------------------------------------------ Helfer
def flack(t, k=1.): return 1 + k * (.34 * sn(t * 31) + .26 * sn(t * 47 + 1.3) + .22 * sn(t * 19 + 4))      # unruhige Helligkeit
def punkt(P, x, y, r, f=0., col=(255, 238, 200)):
    """Lichtpunkt: f = 0 ruhig, 1 = funkelt stark und bunt (Stern)"""
    t = P.t; h = max(.35, flack(t, f)); x += f * r * (.20 * sn(t * 37) + .12 * sn(t * 53)); y += f * r * .16 * sn(t * 43 + 2)
    bunt = [(255, 250, 240), (255, 120, 120), (120, 200, 255), (150, 255, 190), (255, 210, 110)]; q = (t * 5.5) % 5; a, b = bunt[int(q)], bunt[(int(q) + 1) % 5]; u = q % 1; c = tuple(lerp(col[i], lerp(a[i], b[i], u), .75 * f) for i in range(3))
    P.halo(x, y, r * (4.6 + 1.6 * f) * h ** .5, c, min(1., .80 * h)); P.halo(x, y, r * 2.1, c, .9)
    if f > .03:
        for i in range(4): w = i * pi / 4 + .12 * sn(t * 9); L = r * (2.9 if i % 2 == 0 else 1.7) * f * (.55 + .75 * abs(sn(t * 23 + i * 2.1))); poly(P, [(x + L * cs(w), y + L * sn(w)), (x - r * .22 * sn(w), y + r * .22 * cs(w)), (x - L * cs(w), y - L * sn(w)), (x + r * .22 * sn(w), y - r * .22 * cs(w))], tuple(min(255, v + 30) for v in c), .9)
    kreis(P, x, y, r * (1 if f < .03 else .74 * h ** .4), tuple(min(255, int(v + 25)) for v in c))
@rand
def garten(P, y=925, s=.72, x=540, oben=(6, 8, 34), unten=(74, 58, 140), st=1.):
    himmel(P, oben, unten, 1., -100, y + 60); sterne(P, .62 * st, 110, y - 60, 7)
    sp = prop("funkelgarten")["spr"][0]; P.halo(x - 1.95 * 225 * s, y + 20, 420, (255, 180, 90), .30); tp(P, "funkelgarten", x, y, s, (1.16, 1.06, 1.04)); X, Y, z = P.xy(x, y); k = int(Y + (sp.h / 2 - 5) * s * z); x0, x1 = max(0, int(X - sp.w / 2 * s * z)), min(W, int(X + sp.w / 2 * s * z))
    if 0 < k < H and x1 > x0 + 4: c = P.img[k - 3:k, x0:x1].astype(np.float32).mean((0, 1)); P.img[k - 1:, x0:x1] = (c * np.linspace(1, .45, H - k + 1)[:, None, None]).astype(np.uint8)
def fernrohr(P, x, y, u, rot=-32., flip=False, hell=0.):
    """(x, y) = Drehpunkt, u = Punkte pro Einheit (Fuesse bei y + 2,6 u); rot = Neigung (negativ = nach oben)"""
    hell and P.halo(x, y, u * 4.2, (255, 214, 130), .6 * hell); tp(P, "funkelstativ", x, y + 1.25 * u, u / 316.67, sh=.4); tp(P, "funkelrohr", x, y, u / 302.3, (1.08, 1.06, 1.06), -rot if flip else rot, flip=flip, sh=.3)
def rak(P, x, y, s, rot=0., fl=0., oxi=0., tint=(1, 1, 1), sh=.4):
    """Oxis Rakete, (x, y) = Mitte, 1300 s hoch; fl = Flamme, oxi = er schaut aus dem Bullauge"""
    a = rad(rot); L = lambda dx, dy: (x + (dx * cs(a) - dy * sn(a)) * s, y + (dx * sn(a) + dy * cs(a)) * s)
    if fl > .02: q = fl * (.86 + .14 * sn(P.t * 47)); P.halo(*L(0, 720), 620 * s * q, (255, 160, 70), .85 * fl); P.p("flamme", *L(0, 500 + 330 * q), 1.5 * s * q, None, rot=rot, sh=0)
    tp(P, "oxirakete", x, y, s, tint, rot, sh=sh)
    if oxi:
        X, Y = L(0, -130); R = 126 * s
        def innen(q): q.halo(X, Y, R * 1.5, (90, 130, 230), .8); oxi_an(q, X, Y + R * 2.55, R * .00485 * oxi)
        okular(P, X, Y, R, innen, (20, 26, 70))
def dampf(P, x, y, t0, n=12, w=260, k=1.):
    sp = prop("wolke")["spr"][0]
    for i in range(n):
        u = ((P.t - t0) * .9 + i / n) % 1
        if P.t - t0 > u * .9: X, Y, z = P.xy(x + (1 if i % 2 else -1) * (30 + w * u) * (.5 + .5 * abs(sn(i * 5))), y - 46 * u - 10 * sn(i)); S3.blit(P.img, sp, X, Y, (.10 + .26 * u) * z * k, 0, .55 * (1 - u) * cl((P.t - t0) * 3), tint=(.95, .88, .92))
_gx, _gy = np.meshgrid(np.linspace(0, 1, 135, dtype=np.float32), np.linspace(0, 1.78, 240, dtype=np.float32))
def luftfeld(P, a, tempo=1., y0=-200, y1=1100):
    """warme (orange) und kalte (blaue) Luft wirbeln durcheinander, im Bereich y0-y1"""
    if a < .02: return
    t = P.t * tempo; x, y = _gx, _gy; u = np.sin(x * 4.2 + 1.9 * np.sin(y * 4.1 + t) + t * .7) + np.sin(y * 5.3 + 2.1 * np.sin(x * 4.6 - t * 1.2) - t * .5) + .6 * np.sin(9 * (x + y) + 2 * np.sin(x * 7 + t * 1.6)); m = 1 / (1 + np.exp(-2.6 * u)); k = .45 + .55 * np.abs(np.tanh(u)); Y0, Y1 = P.xy(0, y0)[1], P.xy(0, y1)[1]; yy = y / 1.78 * H; k = k * np.clip((yy - Y0) / 160, 0, 1) * np.clip((Y1 - yy) / 200, 0, 1)
    X0, X1 = P.xy(-120, 0)[0], P.xy(1200, 0)[0]; xx = x * W; k = k * ((xx > X0) & (xx < X1)); f = np.dstack([m * w_ + (1 - m) * c_ for w_, c_ in zip(WARM[::-1], KALT[::-1])]).astype(np.float32); f = cv2.resize(f, (W, H), interpolation=cv2.INTER_CUBIC); k = cv2.resize((k * a).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]; P.img[:] = np.clip(P.img * (1 - k) + f * k, 0, 255).astype(np.uint8)
def _becken():      # Kacheln von oben, unten der Beckenrand
    im = np.empty((1200, 1320, 3), np.float32); g = np.linspace(0, 1, 1200)[:, None]; im[:] = ((np.array((214, 176, 46)) * (1 - g) + np.array((236, 206, 96)) * g)[:, None]); R = np.random.default_rng(3); n = 110
    for j in range(12):
        for i in range(13): im[j * n:(j + 1) * n, i * n:(i + 1) * n] *= R.uniform(.93, 1.05)
    for q in range(0, 1321, n): cv2.line(im, (q, 0), (q, 1200), (250, 232, 176), 7, cv2.LINE_AA); cv2.line(im, (0, q), (1320, q), (250, 232, 176), 7, cv2.LINE_AA)
    return im.clip(0, 255).astype(np.uint8)
_bk = {}
def wasser(P, mx, my, ms, amp):
    """Schwimmbecken von oben, Muenze liegt bei (mx, my); amp = wie stark die Oberflaeche wackelt (Punkte)"""
    if "b" not in _bk: _bk["b"] = _becken()
    b = _bk["b"].copy(); t = P.t; cv2.circle(b, (int(mx + 120 + 20), int(my + 34)), int(250 * ms), (150, 112, 24), -1, cv2.LINE_AA); b = cv2.addWeighted(b, .55, _bk["b"], .45, 0); w0, h0 = S3.W, S3.H; S3.W, S3.H = 1320, 1200; S3.blit(b, prop("muenze")["spr"][0], mx + 120, my, ms); S3.W, S3.H = w0, h0
    gx, gy = np.meshgrid(np.arange(0, 1320, 8, dtype=np.float32), np.arange(0, 1200, 8, dtype=np.float32)); dx = amp * (np.sin(gy * .021 + t * 5.2) + .7 * np.sin(gx * .016 - t * 4.1 + gy * .009)); dy = amp * (np.sin(gx * .019 - t * 4.6) + .7 * np.sin(gy * .017 + t * 5.7)); b = cv2.remap(b, cv2.resize(gx + dx, (1320, 1200)), cv2.resize(gy + dy, (1320, 1200)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    li = np.abs(np.sin(gx * .012 + 1.6 * np.sin(gy * .013 + t * 1.5) + t) + np.sin(gy * .015 + 1.7 * np.sin(gx * .011 - t * 1.3))); li = cv2.resize(np.clip(1 - li * 3.2, 0, 1).astype(np.float32), (1320, 1200))[..., None]; b = np.clip(b + li * np.array((70, 66, 50), np.float32), 0, 255).astype(np.uint8)
    X, Y, z = P.xy(-120, 0); cv2.warpAffine(b, np.float32([[z, 0, X], [0, z, Y]]), (W, H), P.img, cv2.INTER_LINEAR, cv2.BORDER_TRANSPARENT)
    poly(P, [(-120, -900), (1200, -900), (1200, 8), (-120, 8)], (52, 178, 214)); poly(P, [(-120, 1060), (1200, 1060), (1200, 2700), (-120, 2700)], (222, 214, 236)); poly(P, [(-120, 1060), (1200, 1060), (1200, 1092), (-120, 1092)], (255, 250, 255)); poly(P, [(-120, 1092), (1200, 1092), (1200, 1106), (-120, 1106)], (176, 164, 200)); [poly(P, [(x, 1106), (x + 6, 1106), (x + 6, 2700), (x, 2700)], (196, 186, 216)) for x in range(-60, 1200, 220)]
_lp = [(i, j) for j in range(-7, 8) for i in range(-7, 8) if math.hypot(i + .5 * (j % 2), j * .87) < 6.3]
def lampen(P, x, y, R, k, t0):
    """Planet aus vielen Laempchen in Jupiterfarben; jedes flackert, zusammen bleibt es gleich hell; k = aufgebaut 0..1"""
    t = P.t; d = R / 6.9; P.halo(x, y, R * 1.9, (255, 196, 130), .55 * k); kreis(P, x, y, R * 1.07 * min(1, k), (38, 24, 60))
    for n, (i, j) in enumerate(_lp):
        q = cl(k * 1.6 - .6 * n / len(_lp)); r = d * .47 * q
        if r < 1: continue
        px, py = x + d * (i + .5 * (j % 2)), y + d * .87 * j; h = .5 + .5 * sn(t * (7 + 5 * sn(n * 3.1)) + n * 2.4); c = ((236, 190, 140), (255, 226, 184), (206, 130, 84), (255, 236, 206))[abs(j + 7) % 4] if not (1 < j < 4 and 1 < i < 5) else (226, 84, 56); e = lerp(.24, 1.12, h); kreis(P, px, py, r, tuple(min(255, int(v * e)) for v in c)); h > .72 and P.halo(px, py, r * 2.5, c, .8 * (h - .72) / .28)
def wuerfel(P, x0, y0, x1, y1, n, N=38, s0=.34):
    """Schlange aus n Luftwuerfeln vom Auge (x0, y0) zum Horizont (x1, y1); zoomt heraus, je mehr es werden"""
    d = math.hypot(x1 - x0, y1 - y0); ab = d / N; g = lerp(1, 130 / ab, 1 - ss(0, .9, n / N)); ux, uy = (x1 - x0) / d, (y1 - y0) / d
    for i in range(min(N, int(n) + 1))[::-1]:
        e = cl(n - i); X = x0 + ux * ab * g * (i + .5); Y = y0 + uy * ab * g * (i + .5)
        if X < 1180: tp(P, "luftwuerfel", X, Y + 5 * sn(P.t * 3 + i * .6), s0 * (.30 + .70 * (g - 1) / (130 / ab - 1)) * back(e, 1.6), a=.92)
def kanzel(P, dreh, zeig=0.):
    """Blick aus der Rakete: Sterne und die zwei Punkte drehen sich um die Fenstermitte; beide leuchten genau gleich ruhig"""
    def bild(q):
        R = np.random.default_rng(8)
        for i in range(150): a, r, w = R.uniform(0, 6.283), R.uniform(20, 640), R.uniform(.25, .9); a += dreh; kreis(q, 540 + r * cs(a), 610 + r * sn(a), 1.5 + 3 * w, tuple(int(v * w) for v in (226, 232, 255)))
        for (x, y) in ((322, 585), (758, 585)):
            a0, r = math.atan2(y - 610, x - 540), math.hypot(x - 540, y - 610); v = abs(dreh) > .02 and abs(dreh - 6 * pi) > .02
            if v: kurve(q, [(540 + r * cs(a0 + dreh - b), 610 + r * sn(a0 + dreh - b)) for b in np.linspace(0, .5, 10)], (255, 240, 210), 12, .35)
            punkt(q, 540 + r * cs(a0 + dreh), 610 + r * sn(a0 + dreh), 21, 0., (255, 246, 226))
    im = np.empty_like(P.img); im[:] = (34, 10, 8); Q = S3.Pen(P.st, im, P.t, P.cam); Q.fixed = Q; Q.halo(760, 420, 560, (70, 50, 160), .5); Q.halo(300, 840, 460, (30, 70, 150), .45); bild(Q); x0, x1 = max(0, int(P.xy(0, 0)[0]) - 60), min(W, int(P.xy(1080, 0)[0]) + 60)
    if x1 > x0: P.img[:, x0:x1] = im[:, x0:x1]
    tp(P, "raketencockpit", 540, 955, 1.03, (1.06, 1.02, 1.0))

# ------------------------------------------------------------------ Regie
def direct(V):
    Z = worte(V); T = V.dur; HK, LU, PU, RU, TI, RO, EN = (Z[k] for k in ("hook", "luft", "punkt", "ruhig", "tief", "rohr", "ende"))
    fBR, fHO = HK("Der") - .10, HK[1] - .14
    SCH = TI[1] + .12      # Folge-Schild

    def hook(P, t, oxi):
        h = HK; Q = P.teil(0, fBR, None, "links")
        if Q:      # Garten, zwei Punkte, Rakete, Fernrohr
            garten(Q); punkt(Q, *LI, 25, 1.); punkt(Q, *RE, 25, 0.); rak(Q, 868, 868, .43); tp(Q, "startampel", 560, 1010, .0001); fernrohr(Q, 268, 905, 92, -34); oxi_an(Q, 560, 1165, .62)
            Q.word("EINER DAVON", 540, 262, 128, -9, None, "cream", .0, "pop"); Q.word("VERBRENNT DICH!", 540, 384, 118, -9, None, "rot", 0, "pop"); [Q.tag("?", x + dx, y - 6, 62, "gold", h("dieser") - .1 + .12 * i) for i, (x, y, dx) in enumerate(((*LI, 105), (*RE, 105)))]; schnuppe(Q, .7, 420, 470, 200, 70)
        Q = P.teil(fBR, fHO, "rechts", "links")
        if Q:      # so endet der falsche Punkt
            himmel(Q, (40, 6, 14), (220, 70, 20), 1., -100, 1300); u = (t - fBR); R = 470 + 90 * u; Q.strahlen(540, 1180, 1250, (255, 150, 60), 18, .35, 24); Q.sonne(540, 1230, R, "sun"); Q.eyes(540, 1150, R * .62, "happy", t); k = eout(u / 1.5, 2)
            for i in range(26): a = pi + pi * ((i * .618 + .03 * t) % 1); r = R * (1.02 + .30 * ((t * .9 + i * .37) % 1)); Q.halo(540 + r * cs(a), 1230 + r * sn(a), 60, (255, 190, 70), .7 * (1 - ((t * .9 + i * .37) % 1)))
            x, y = lerp(900, 620, k), lerp(330, 560, k) + 8 * sn(t * 31); Q.halo(x, y, 330, (255, 90, 40), .8 * ss(.3, 1.0, u)); rak(Q, x, y, .36, 208, 1., 1., (lerp(1, .50, ss(.5, 1.5, u)), lerp(1, .62, ss(.5, 1.5, u)), 1.15)); [Q.halo(x - 60 * i * .8, y - 50 * i, 70 - 8 * i, (255, 200, 120), .3) for i in range(1, 5)]
            Q.word("AUTSCH!", 540, 275, 190, h("verbrennt") - .06, None, "gold", .02, "pop"); Q.burst(x, y + 90, h("verbrennt"), 40, "spark", 560, 1., 4, col=((60, 160, 255), (120, 220, 255)))
        Q = P.teil(fHO, None, "rechts")
        if Q:      # Start naht: Ampel, Dampf, welcher?
            garten(Q); w = h("Welcher") - .1; o = h[2] - .25; pl, pr = ss(w, w + .2, t) * (1 + .12 * sn(t * 9)), ss(w, w + .2, t) * (1 + .12 * sn(t * 9 + pi)); punkt(Q, *LI, 25 * (1 + .25 * pl), 1.); punkt(Q, *RE, 25 * (1 + .25 * pr), 0.); dampf(Q, 868, 1130, fHO); rak(Q, 868 + 2.5 * sn(t * 53), 868, .43); fernrohr(Q, 200, 925, 88, -34)
            a = 1 if t < h("startet") else 2; tp(Q, "startampel", 540, 300, .74 * auf(t, fHO + .1) * (1 - ss(w - .25, w, t)), frame=a, sh=.4); Q.word("START IN 10!", 540, 440, 104, h("startet") - .05, w - .1, "gold", .012, "pop")
            Q.word("WELCHER?", 540, 300, 180, w, None, "cream", .02, "pop"); Q.tag("links?", LI[0], LI[1] - 104, 54, "blau", w + .2); Q.tag("rechts?", RE[0] - 10, RE[1] - 104, 54, "orange", w + .4)
            k = back((t - o) / .45, 1.3) if t > o else 0; oxi_an(Q, lerp(560, 545, k), lerp(1165, 1180, k), lerp(.60, .86, k))
            t > o + .5 and Q.pfeil(420, 760, 305, 620, 20, (255, 210, 110), .95, o + .5)
        ruhig(P, .72); nachhall(P)

    def luft(P, t, oxi):
        h = LU; c1, c2 = h[1] - .14, h[2] - .14; Q = P.teil(h.a, c1, None, "oben")
        if Q:      # ganz nah: links funkelt, rechts nicht
            fu, lu = h("funkelt") - .15, h("unsere") - .05; garten(Q, 1240, 1.0, 540, (5, 7, 32), (52, 46, 120)); luftfeld(Q, .55 * ss(lu, lu + .5, t), 1., 250, 1150); k = ss(h.a, h.a + .5, t); r = lerp(25, 62, k); x1, x2, y = 290, 790, 620
            punkt(Q, x1, y, r, 1.); punkt(Q, x2, y, r, .0); g = auf(t, fu); g > .05 and [kurve(Q, ell(x1, y, 205 * g, 205 * g, t * 1.4 + i * pi / 5, t * 1.4 + (i + .6) * pi / 5, 8), GOLD, 11, .95) for i in range(10)]
            Q.tag("zappelt!", x1, 872, 56, "gold", fu + .1); Q.tag("ganz ruhig", x2, 872, 52, "blau", fu + .45); Q.word("SCHAU GENAU", 540, 290, 140, h.a + .05, fu - .1, "cream", .012, "pop"); Q.word("EINER FUNKELT!", 540, 290, 132, fu, lu - .1, "gold", .012, "pop"); Q.word("DIE LUFT IST SCHULD!", 540, 290, 110, lu, None, "eis", .010, "pop"); oxi_an(Q, 540, 1172, .56)
        Q = P.teil(c1, c2, "unten", "links")
        if Q:      # warme und kalte Luft wirbeln, das Licht huepft
            himmel(Q, (6, 8, 36), (48, 44, 120), 1., -100, 1100); sterne(Q, .5, 70, 900, 5); wi = ss(h("wirbelt") - .4, h("wirbelt") + .3, t); luftfeld(Q, .80, .6 + .0 * wi); garten_rand(Q)
            sx = 540; ab = ss(h("lenkt") - .3, h("lenkt") + .2, t); yy = np.linspace(400, 1085, 22); A = lerp(6, 62, ab); pts = [(sx + A * (i / 21) ** .7 * (sn(t * 5.2 + i * .75) + .8 * sn(t * 7.7 - i * .5)) + 0 * i, y) for i, y in enumerate(yy)]
            Q.trail(pts[::-1], (150, 235, 255), 20, .55); kurve(Q, pts, (255, 250, 226), 10, .95, .8); punkt(Q, sx, 385, 40, .55 + .45 * ab); fx, fy = pts[-1]; Q.halo(fx, fy + 12, 130, (255, 240, 190), .9); poly(Q, ell(fx, fy + 16, 74, 20), (255, 246, 210), .75)
            th = t * (1.5 + 2.2 * wi) if t < 0 else 1.5 * (t - c1) + 2.0 * max(0, t - h("wirbelt")); rx = lerp(300, 270, wi)
            for i, (c, m) in enumerate(((WARM, "happy"), (KALT, "wow"))):
                a = pi + th + i * pi; x, y = 540 + rx * cs(a), 720 + 165 * sn(a); g = auf(t, h("Warme") - .05 if i == 0 else h("kalte") - .1); g > .05 and (Q.halo(x, y, 210, c, .5), tp(Q, "wolke", x, y, .62 * g, tuple(v / 205 for v in c[::-1]), 8 * sn(t * 3 + i), sh=.3), Q.eyes(x, y + 12, 118 * g, m, t, (0, 0)))
                g > .9 and [kurve(Q, ell(540, 720, rx + 26 * j, 165 + 18 * j, a - .55 - .1 * j, a - 1.05 - .1 * j, 10), c, 9, .55) for j in (-1, 0, 1)]
            Q.word("WARM", 270, 290, 130, h("Warme") - .05, h("wirbelt") - .1, "gold", .012, "pop"); Q.word("KALT", 810, 290, 130, h("kalte") - .05, h("wirbelt") - .1, "eis", .012, "pop"); Q.word("DURCHEINANDER!", 540, 270, 124, h("wirbelt"), h("lenkt") - .1, "cream", .012, "pop"); Q.word("LICHT HÜPFT!", 540, 270, 150, h("lenkt"), None, "gold", .012, "pop"); oxi_an(Q, 235 + 60 * ab * sn(t * 5), 1172, .54)
        Q = P.teil(c2, None, "rechts")
        if Q:      # Muenze im Schwimmbad
            zi = ss(h("zittert") - .3, h("zittert") + .1, t); mx, my = 650, 640; st_ = h("liegt") - .05; wasser(Q, mx, my, .66, lerp(5.5, 15, zi)); tp(Q, "badeente", 210 + 26 * sn(t * .9), 470 + 10 * sn(t * 2), .36, rot=5 * sn(t * 2.2), sh=.3)
            g = auf(t, st_); g > .05 and [kurve(Q, ell(mx, my, 196 * g, 196 * g, i * pi / 7, (i + .58) * pi / 7, 6), (255, 255, 255), 9, .95) for i in range(14)]; Q.tag("liegt still", mx, 905, 54, "blau", st_ + .1, h("zittert") - .1); Q.tag("zittert trotzdem!", mx - 20, 905, 54, "orange", h("zittert"))
            Q.word("MÜNZE IM WASSER", 540, 262, 118, h("Münze") - .1, None, "cream", .010, "pop"); oxi_an(Q, 205, 1176, .64)
        ruhig(P, .74); nachhall(P)
    def garten_rand(Q):      # Wiesenstreifen unten
        garten_ = prop("funkelgarten")["spr"][0]; X, Y, z = Q.xy(540, 1160); poly(Q, [(-120, 1062), (200, 1046), (540, 1040), (880, 1046), (1200, 1062), (1200, 2700), (-120, 2700)], (30, 92, 66)); poly(Q, [(-120, 1062), (200, 1046), (540, 1040), (880, 1046), (1200, 1062), (1200, 1082), (880, 1066), (540, 1060), (200, 1066), (-120, 1082)], (52, 134, 88))

    def punkt_(P, t, oxi):
        h = PU; c1 = h[1] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Riesenstern fliegt davon, wird zum Punkt
            himmel(Q, (4, 6, 30), (22, 40, 96), 1., -100, 1300); sterne(Q, .8, 120, 1150, 12); w = h("weg") + .15; k = ss(h.a + .35, w, t); R = 330 * (1 - k) ** 1.7; x, y = lerp(540, 560, k), lerp(700, 520, k)
            if k > 0 and k < 1: [Q.trail([(540 + r0 * cs(a), 620 + r0 * .9 * sn(a)), (540 + r0 * 1.35 * cs(a), 620 + r0 * 1.2 * sn(a))], (255, 210, 170), 7, .7) for a, r0 in ((i * .7, 220 + 560 * ((t * 1.7 + i * .37) % 1)) for i in range(18))]
            if R > 20: Q.halo(x, y, R * 2.2, (150, 200, 255), .9); Q.sonne(x, y, R, "stern_blau"); R > 40 and Q.eyes(x, y, R, "happy" if t < h("so") else "wow", t)
            else: punkt(Q, x, y, 20, .8)
            n = h("nur") - .15; g = auf(t, n, .5)
            if g > .05:      # Lupe: bleibt ein Punkt
                lx, ly = lerp(980, 560, min(1, g)), lerp(820, 520, min(1, g)); 
                def blick(q): himmel(q, (10, 14, 56), (30, 50, 120), 1., -100, 1300); punkt(q, x, y, 26, .9)
                okular(Q, lx, ly, 190, blick); kurve(Q, [(lx + 150, ly + 150), (lx + 290, ly + 290)], (43, 35, 80), 46); kurve(Q, [(lx + 170, ly + 170), (lx + 280, ly + 280)], (255, 122, 38), 26)
            Q.word("SO WEIT WEG!", 540, 275, 150, h("so") - .05, n - .1, "eis", .014, "pop"); Q.word("NUR EIN PUNKT", 540, 265, 136, n, None, "cream", .012, "pop"); oxi_an(Q, 250, 1176, .66)
        Q = P.teil(c1, None, "rechts")
        if Q:      # Planet: nah und eine Scheibe
            himmel(Q, (20, 8, 44), (110, 44, 96), 1., -100, 1300); sterne(Q, .8, 120, 1100, 14); na, sc = h("näher") - .1, h("eigentlich") - .05; y = 985; k = ss(c1 + .2, na, t)
            for (x0, x1, c, nm) in ((250, 250 + 190 * k, GOLD, 0), (250, 250 + 1100 * k, EIS, 1)): kurve(Q, [(x0, y - 44 * nm), (x1, y - 44 * nm)], c, 12, .9, .5)
            punkt(Q, 250 + 190 * k, y, 17, 0.); Q.tag("Planet", 470, y + 66, 44, "gold", na); k > .5 and Q.pfeil(900, y - 44, 1030, y - 44, 14, EIS, .95, c1 + .3); Q.tag("Stern: viel weiter", 810, y - 112, 44, "blau", na + .25)
            g = auf(t, sc, .5); x, yy, R = 600, 600, 262
            if g > .05:
                schein(Q, (440, y), (x, yy), 8, R * .8 * g, (255, 220, 150), .30)
                def blick(q): himmel(q, (10, 8, 40), (40, 26, 90), 1., -100, 1300); sterne(q, .8, 90, 1100, 9); q.planet("jupiter", x, yy, 176 * g, lon=t * 16, lat=6, sun=(-30, 20), glow=(255, 200, 140)); q.eyes(x, yy, 176 * g, "happy", t)
                okular(Q, x, yy, R * g, blick)
            else: punkt(Q, 600, 600, 30, 0.)
            Q.word("VIEL NÄHER!", 540, 275, 150, na, sc - .1, "gold", .014, "pop"); Q.word("EINE KLEINE SCHEIBE", 540, 262, 112, sc, None, "gold", .010, "pop"); oxi_an(Q, 165, 1172, .56)
        ruhig(P, .74); nachhall(P)

    def ruhe(P, t, oxi):
        h = RU; c1, c2 = h[1] - .14, h[2] - .30; Q = P.teil(h.a, c1, None, "rechts")
        if Q:      # viele Laempchen gleichen sich aus
            himmel(Q, (26, 6, 38), (120, 30, 70), 1., -100, 1300); lampen(Q, 400, 620, 268, ss(h.a, h.a + .55, t) if t < h.a + .6 else 1., h.a); g = h("gleichen") - .1; Q.word("VIELE LICHTER", 540, 265, 142, h.a + .1, g - .1, "cream", .012, "pop"); Q.word("GLEICHT SICH AUS!", 540, 265, 124, g, None, "gold", .010, "pop")
            poly(Q, [(700, 400), (1010, 400), (1010, 930), (700, 930)], (22, 14, 44), .82)      # Messgeraet: Kurven in echter Rechnung
            for i, (y0, c, f, nm) in enumerate(((540, EIS, 1., "1 Stern"), (800, GOLD, .05, "1 Planet"))): Q.label(nm, 855, y0 - 104, 44, c); kurve(Q, [(716, y0 + 84), (994, y0 + 84)], (120, 110, 160), 4); q = [(716 + 278 * j / 60, y0 + 4 - 62 * (flack(t - (60 - j) * .022, f) - 1)) for j in range(61)]; kurve(Q, q, c, 9, 1., .6); kreis(Q, *q[-1], 13, (255, 255, 255))
            Q.tag("zuckt", 855, 656, 40, "blau", h.a + .5); Q.tag("gleich hell", 855, 912, 40, "gold", g + .1); oxi_an(Q, 880, 1180, .30) if 0 else oxi_an(Q, 540, 1176, .34) if 0 else oxi_an(Q, 905, 1182, .33)
        Q = P.teil(c1, None, "rechts")
        if Q:      # im Garten: der ruhige ist der Planet; einsteigen!
            ei = h("Einsteigen") - .1; garten(Q); g = auf(t, h("leuchtet") - .1); punkt(Q, *LI, 25, 1.); punkt(Q, *RE, 25 + 11 * max(0, g), 0.); g > .05 and (Q.halo(*RE, 260, (255, 214, 120), .5 * g), [kurve(Q, ell(*RE, 96 * g, 96 * g, t + i * pi / 4, t + (i + .6) * pi / 4, 8), GOLD, 9, .95) for i in range(8)])
            k = ss(ei + .15, ei + .75, t); drin = t > ei + .74; dampf(Q, 868, 1130, ei); rak(Q, 868 + (2.5 * sn(t * 53) if drin else 0), 868, .43, oxi=1. if drin else 0.); fernrohr(Q, 200, 925, 88, -34)
            Q.word("RUHIG = PLANET" if 0 else "RUHIG: PLANET!", 540, 290, 136, h("leuchtet") - .05, c2 + .2, "gold", .012, "pop"); Q.word("EINSTEIGEN!", 540, 290, 150, ei, None, "cream", .014, "pop"); drin and Q.burst(868, 812, ei + .74, 26, "star", 300, .8, 5, size=.7)
            if not drin: u = back((t - c2) / .45, 1.3) if t > c2 else 0; x, y, s = lerp(540, 520, u), lerp(1165, 1180, u), lerp(.62, .86, u); oxi_an(Q, lerp(x, 868, k), lerp(y, 905, k) - 300 * 4 * k * (1 - k) * .55, lerp(s, .24, k))
        ruhig(P, .72); nachhall(P)

    def tief(P, t, oxi):
        h = TI; c1 = h[1] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Zeitraffer: der Planet sinkt und funkelt auch
            a, b = h("sinkt") - .15, h("Horizont") + .25; k = ss(a, b, t); fu = h("Plötzlich") - .05; f = .55 * ss(fu, fu + .25, t); garten_himmel = lambda: garten(Q, 925, .72, 540, (8, 8, 34), (118, 62, 112)); garten_himmel()
            px, py = lerp(640, 800, k), lerp(430, 668, k); sx, sy = lerp(210, 370, k), lerp(330, 490, k); [kurve(Q, [(lerp(x0, x1, j / 8), lerp(y0, y1, j / 8)) for j in range(9)], c, 6, .35 * k * (1 - ss(b + .4, b + 1, t))) for x0, y0, x1, y1, c in ((640, 430, px, py, GOLD), (210, 330, sx, sy, EIS))]
            punkt(Q, sx, sy, 24, 1.); punkt(Q, px, py, 28 + 8 * ss(fu, fu + .2, t), f, (255, 214, 150)); fernrohr(Q, 905, 940, 84, -34, True); rak(Q, 250, 868, .43, oxi=1.)
            zeit(Q, 545, 905, 92 * max(.01, auf(t, h.a + .1)), 20.5 + 4.2 * k); Q.word("ER SINKT …", 540, 258, 0.1, 99); Q.word("ER GEHT UNTER", 560, 240, 128, h("sinkt") - .1, fu - .1, "cream", .012, "pop"); Q.word("FUNKELT AUCH!", 560, 240, 138, fu, None, "rot", .012, "pop"); g = auf(t, fu + .1); g > .05 and [kurve(Q, ell(px, py, 120 * g, 120 * g, t * 1.6 + i * pi / 4, t * 1.6 + (i + .6) * pi / 4, 8), (255, 110, 90), 9, .95) for i in range(8)]
        Q = P.teil(c1, None, "rechts")
        if Q:      # 1 Wuerfel Luft gegen fast 40
            himmel(Q, (4, 20, 46), (30, 110, 130), 1., -100, 1100); sterne(Q, .6, 80, 700, 21); garten_rand(Q); z_ = h("40-mal"); n = 38 * ss(h("liegt") - .2, z_ + .25, t); g = auf(t, h[1]); ho = h("hoch") - .15
            ex, ey = 232, 905; zx, zy = 1000, 672; punkt(Q, zx, zy, 30, .55, (255, 214, 150)); kurve(Q, [(ex, ey), (zx - 30, zy + 9)], (255, 226, 150), 8, .7, .5); wuerfel(Q, ex + 10, ey - 4, zx - 40, zy + 12, n * (g > 0))
            p = 1 + .18 * math.exp(-max(0, t - ho) * 4) * (t > ho); punkt(Q, 165, 300, 24, 0.); kurve(Q, [(165, 330), (165, 790)], (190, 230, 255), 8, .7, .5); tp(Q, "luftwuerfel", 165, 510, .40 * max(.01, g) * p, a=.95); Q.tag("1 x Luft", 180, 640, 46, "blau", h[1] + .15)
            Q.count(f"{min(40, int(round(n * 40 / 38)))} x", 680, 330, 210, h("liegt") - .1, None, "gold"); t > z_ - .1 and Q.word("FAST", 680, 208 if 0 else 205, 84, z_ - .1, None, "cream", .01, "pop"); Q.tag("am Horizont", 690, 470, 52, "orange", h("unten"))
            oxi_an(Q, 180, 1174, .50); Q.folge_schild(560, 930, SCH)
        ruhig(P, .74); nachhall(P)

    def rohr_(P, t, oxi):
        h = RO; c1 = h[1] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # ratlos im Garten
            garten(Q, 960, .80, 480, (8, 8, 34), (118, 62, 112)); punkt(Q, 300, 480, 30, 1.); punkt(Q, 800, 560, 32, .55, (255, 214, 150)); Q.word("BEIDE FUNKELN!", 540, 265, 130, h.a + .05, None, "rot", .012, "pop"); oxi_an(Q, 540, 1182, .92); [Q.tag("?", x, y, 70, "gold", h.a + .2 + .15 * i) for i, (x, y) in enumerate(((240, 760), (845, 790)))]
        Q = P.teil(c1, None, "rechts")
        if Q:      # Fernrohr gross, Blick hinein
            da = h("Darin") - .15; k = ss(da - .1, da + .35, t); garten(Q, 960, .80, 600, (8, 8, 34), (118, 62, 112)); x, y, u = lerp(560, 560, k), lerp(700, 935, k), lerp(185, 92, k); Q.strahlen(x, y, 620 * (1 - k) + 1, (255, 214, 130), 14, .35 * (1 - k), 20); fernrohr(Q, x, y, u, -22, False, 1 - .5 * k); Q.burst(x, y, h("Fernrohr"), 40, "star", 620, 1., 8, size=.8)
            Q.word("DAS FERNROHR!", 540, 275, 138, h("Das") - .02, da - .1, "gold", .012, "pop"); oxi_an(Q, lerp(215, 235, k), 1176, lerp(.66, .58, k)); R = 205
            for i, (cx, g) in enumerate(((285, auf(t, da)), (795, auf(t, h("Planet") - .1)))):
                if g < .05: continue
                def blick(q, i=i, cx=cx):
                    himmel(q, (6, 8, 34), (26, 28, 84), 1., -100, 1300); sterne(q, .7, 120, 1000, 31 + i)
                    if i == 0: punkt(q, cx, 545, 20, .9)
                    else: w = 2.5 * sn(t * 17); q.planet("jupiter", cx + w, 545, 88, lon=t * 14, lat=5, sun=(-30, 18), glow=(255, 200, 140)); [kreis(q, cx + w + d, 545 + d * .10, 7, (255, 246, 226)) for d in (-176, -128, 122, 170)]
                okular(Q, cx, 545, R * g, blick)
            Q.tag("Stern: Punkt", 285, 800, 48, "blau", da + .15); Q.tag("Planet: Scheibe!", 795, 800, 48, "gold", h("Scheibe") - .2); Q.word("DER TRICK!", 540, 250, 140, da + .1, None, "cream", .012, "pop")
        ruhig(P, .72); nachhall(P)

    def ende(P, t, oxi):
        h = EN; c1, c2, c3, c4 = h("gibt") - .10, h("Hier") - .14, h[1] - .14, h[2] - .30; Q = P.teil(h.a, c1, None, "unten")
        if Q:      # Start
            u = t - h.a; d = 900 * ein(u / 1.7, 2); garten(Q, 925 + d * .35); punkt(Q, *LI, 25, 1.); punkt(Q, *RE, 25, 0.); fernrohr(Q, 200, 925 + d * .35, 88, -34); dampf(Q, 640, 1120 + d * .3, h.a, 16, 420, 1.5); rak(Q, 640 + 4 * sn(t * 61), 840 - d * .30, .52, 0, 1., 1.); Q.word("UND START!", 540, 275, 150, h.a + .05, None, "gold", .012, "pop")
        Q = P.teil(c1, c2, "oben", "links")
        if Q:      # ueber der Luft
            himmel(Q, (2, 2, 14), (10, 10, 44), 1., -100, 1300); sterne(Q, 0.9, 150, 1000, 17); u = t - c1; R = 1500; Q.halo(540, 2260, 1.14 * R, (90, 190, 255), 0.); [kreis(Q, 540, 2380, R + 90 - 15 * i, tuple(int(lerp(a, b, i / 5)) for a, b in zip((10, 24, 70), (110, 205, 255)))) for i in range(6)]; Q.planet("earth", 540, 2380, R, lon=10 + t * 2, lat=35, sun=(-20, 40)); Q.tag("Luft", 190, 1010, 50, "blau", c1 + .1); rak(Q, 560, 650 - 60 * u, .42, 12 + 3 * sn(t * 2), .8, 1.); Q.word("KEINE LUFT!", 540, 275, 160, h("keine") - .05, None, "eis", .012, "pop")
        Q = P.teil(c2, c3, "rechts", "links")
        if Q:      # Kanzel: beide ruhig, dann dreht sich alles
            a, b = h("dreht") - .35, h("Welcher") - .05; dreh = 6 * pi * ss(a, b, t); kanzel(Q, dreh); Q.word("KEINER FUNKELT!", 540, 250, 126, h("funkelt") - .1, h("Die") - .05, "eis", .012, "pop"); Q.word("ALLES DREHT SICH!", 540, 250, 116, a + .1, b - .1, "gold", .010, "pop"); Q.word("WELCHER WAR ES?", 540, 250, 124, b, None, "rot", .012, "pop"); [Q.tag("?", x, 720, 72, "gold", b + .15 + .15 * i) for i, x in enumerate((322, 758))]; oxi_an(Q, 540, 1182, .66)
        Q = P.teil(c3, None, "rechts")
        if Q:      # das Fernrohr steht allein im Garten, Oxi fliegt zum falschen
            k = ss(c4 - .1, c4 + .35, t); garten(Q); hit = T - .55; punkt(Q, *LI, 25 + 7 * k * (1 + .3 * sn(t * 9)), 1.); punkt(Q, *RE, 25, 0.); fernrohr(Q, 268, 905, 92, -34, False, .9 * (1 - k)); Q.word("STEHT IM GARTEN!", 540, 290, 122, h("Steht") - .05, c4, "gold", .010, "pop"); Q.blase("Hallo?", 520, 800, 54, h("Garten") - .1, c4, -1)
            if t > c4 - .1:
                v = ss(c4, T + .6, t); x, y = lerp(1180, 470, v), lerp(380, 480, v) + 8 * sn(t * 3); rak(Q, x, y, .17, -98, 1., 0.); g = auf(t, c4 + .05, .45); schein(Q, (x, y), (770, 850), 10, 180 * g, (150, 190, 255), .25)
                def blick(q): himmel(q, (30, 36, 96), (70, 64, 150), 1., -100, 1300); oxi_an(q, 770, 1290, .80)
                okular(Q, 770, 850, 232 * g, blick); Q.word("FALSCH!" if 0 else "ÄH … LINKS?", 540, 270, 0.1, 99)
        ruhig(P, .72); nachhall(P)

    B = oxi_plan
    return dict(
        mood="mysterious_2", counter=None, theme=dict(hook="space", luft="dusk", punkt="cold", ruhig="rose", tief="teal", rohr="deep", ende="space"), trans=dict(luft="left", punkt="left", ruhig="left", tief="left", rohr="left", ende="left"),
        scenes=dict(hook=hook, luft=luft, punkt=punkt_, ruhig=ruhe, tief=tief, rohr=rohr_, ende=ende),
        cam=[(0, (0, 0, 1.0)), (fBR, (0, 0, 1.03)), (fHO, (0, 0, 1.0), .3), (HK.z, (0, 0, 1.03)), (LU.a + .1, (0, 0, 1.0), .2), (EN.a, (0, 0, 1.0)), (EN[1] - .2, (0, 0, 1.02)), (EN[1] + .1, (0, 0, 1.0), .2), (T, (0, 0, 1.03))], shake=[(HK("verbrennt"), 14), (RU("Einsteigen") + .64, 8), (EN.a + .1, 10)], rumble=[(EN.a, EN("gibt"), 4)], blur=[], warp=[], flash=[(HK("verbrennt"), .15)],
        oxi=B(V, [(0, (560, 1165, .62), "think", "wow", dict(zu=(260, 560))), (.9, None, "shrug", "think", dict(zu=(812, 530))), (fBR, (560, 1165, .6), "shock", "wow", dict(zu=(540, 900))), (fHO - .1, (560, 1165, .60), "hips", "happy", dict(zu=(868, 800))), (HK("Welcher") - .1, None, "think", "think", dict(zu=(260, 540))), (HK("richtige") - .2, None, "think", "think", dict(zu=(812, 530))), (HK[2] - .28, (545, 1180, .86), "pointL", "think", dict(zu=(255, 560))), (HK("linke") + .5, None, "shrug", "meh", dict(zu=(540, 560))),
                  (LU.a, (540, 1172, .56), "up", "think", dict(zu=(290, 620))), (LU("funkelt"), None, "pointL", "wow", dict(zu=(290, 620), huepf=True)), (LU("unsere"), None, "shock", "wow", dict(zu=(540, 500))), (LU[1] - .1, (235, 1172, .54), "side", "happy", dict(zu=(540, 700))), (LU("wirbelt"), None, "shock", "wow", dict(zu=(600, 640), huepf=True)), (LU("lenkt"), None, "point", "wow", dict(zu=(560, 1050))), (LU("Licht") + .2, None, "up", "joy", dict(zu=(540, 800), huepf=True)), (LU[2] - .1, (205, 1176, .64), "point", "happy", dict(zu=(650, 640))), (LU("still") - .1, None, "think", "think", dict(zu=(650, 640))), (LU("zittert"), None, "shock", "wow", dict(zu=(650, 640), huepf=True)),
                  (PU.a, (250, 1176, .66), "shock", "wow", dict(zu=(540, 640))), (PU("weit"), None, "wave", "happy", dict(zu=(560, 540))), (PU("nur") - .1, None, "point", "think", dict(zu=(560, 540))), (PU("Punkte"), None, "shrug", "meh", dict(zu=(560, 540))), (PU[1] - .1, (165, 1172, .56), "side", "happy", dict(zu=(440, 985))), (PU("eigentlich"), None, "point", "wow", dict(zu=(600, 600), huepf=True)), (PU("Scheibe"), None, "up", "joy", dict(zu=(600, 600))),
                  (RU.a, (905, 1182, .33), "sideL", "wow", dict(zu=(400, 650))), (RU("gleichen"), None, "thumbs", "joy", dict(zu=(500, 700), huepf=True)), (RU[1] - .1, (540, 1165, .62), "point", "happy", dict(zu=(812, 530))), (RU[2] - .28, (520, 1180, .86), "point", "joy", dict(zu=(812, 530), huepf=True)), (RU("Einsteigen") - .05, None, "fly", "joy", dict(zu=(868, 700))), (RU("Einsteigen") + .75, None, "wave", "joy", dict(zu=(540, 640))),
                  (TI.a, (250, 1165, .5), "down", "happy", dict(zu=(640, 500))), (TI("Plötzlich") - .05, None, "shock", "wow", dict(zu=(800, 668))), (TI[1] - .1, (180, 1174, .50), "side", "think", dict(zu=(700, 760))), (SCH, None, "point", "happy", dict(zu=(560, 930))), (TI("viel"), None, "point", "wow", dict(zu=(760, 700))), (TI("hoch") - .1, None, "up", "wow", dict(zu=(165, 480))),
                  (RO.a, (540, 1182, .92), "shrug", "sad", dict(zu=(560, 500))), (RO[1] - .1, (225, 1176, .62), "point", "joy", dict(zu=(560, 700), huepf=True)), (RO("Darin") - .1, None, "up", "think", dict(zu=(285, 545))), (RO("Planet") - .05, None, "up", "joy", dict(zu=(795, 545), huepf=True)),
                  (EN.a, (640, 1165, .5), "up", "joy", dict(zu=(640, 500))), (EN("gibt"), None, "wave", "happy", dict(zu=(540, 700))), (EN("Hier") - .1, (540, 1182, .66), "point", "happy", dict(zu=(758, 585))), (EN("keiner") - .05, None, "shrug", "wow", dict(zu=(322, 585))), (EN("dreht") - .3, None, "shock", "wow", dict(zu=(700, 480))), (EN("Welcher") - .05, None, "think", "sad", dict(zu=(322, 585))), (EN("es", 2) if 0 else EN("mal") - .2, None, "shrug", "sad", dict(zu=(758, 585))), (EN[2] - .28, (770, 1290, .80), "pointL", "think", dict(zu=(255, 700))), (EN("linke") + .35, None, "pointL", "joy", dict(zu=(255, 700)))],
                 hops=[], spins=[(EN("dreht") - .1, .7)], props=[["taucherbrille", LU[2] - .2, PU.a - .02]]),
        sfx=ton("funkeln-3d", dazu=[(HK("verbrennt") - .1, "impact", .4)]))
