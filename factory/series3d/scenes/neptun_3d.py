"""neptun-3d: 7 Fakten ueber Neptun, erzaehlt ueber Oxis leeren Eimer (27.12.2026, Umbau von neptun).
Zum Wiederverwenden: nep(P, x, y, R, k) Neptun, k = 0 tiefblau (Voyager-Bild) bis 1 echte blasse Farbe · okular(P, x, y, R, fn) Blick durchs Fernrohr · bogen() gebogener Pfeil · seil() durchhaengendes Seil · umlaufbahn mit Jahreszahlen (Szene year) · zerreissen() Mond wird zum Ring."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, W, H
from gewicht_3d import tp, himmel, ruhig, nachhall, linie, flirren, schnuppe, sterne, see
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
S3.THEMES.update(np_sturm=((10, 30, 84), (30, 86, 168), (50, 130, 220), (30, 70, 190), (60, 140, 220)), np_blass=((10, 44, 62), (34, 104, 124), (70, 170, 186), (40, 100, 160), (80, 170, 180)))
GRUEN, GELB, ROTZ, CYAN = (130, 255, 170), (255, 214, 120), (255, 120, 96), (130, 225, 255)
BL = ((1.20, 1.02, .72), (1.25, 1.06, .78), (1.30, 1.10, .86))     # Wolkendecke blass blaugruen (BGR)
ZH, PK = (8.54, 47.37), (116.4, 39.9)

# ------------------------------------------------------------------ Helfer
def nep(P, x, y, R, k=0., lon=0., lat=8., a=1., glow=None):
    if k < .99: P.planet("neptune", x, y, R, lon=lon, lat=lat, a=a, glow=glow)
    if k > .01: P.planet("neptune_blass", x, y, R, lon=lon, lat=lat, a=a * k)
def seil(P, a, b, durch=0., th=9, col=(255, 240, 205), n=24):
    q = [P.xy(lerp(a[0], b[0], i / n), lerp(a[1], b[1], i / n) + durch * 4 * (i / n) * (1 - i / n))[:2] for i in range(n + 1)]; z = P.xy(0, 0)[2]; p = [np.int32(np.array(q) * 8)]
    cv2.polylines(P.img, p, False, (60, 84, 120), max(1, int((th + 5) * z)), cv2.LINE_AA, 3); cv2.polylines(P.img, p, False, col[::-1], max(1, int(th * z)), cv2.LINE_AA, 3)
def bogen(P, cx, cy, rx, ry, a0, a1, th=14, col=(130, 255, 170), a=1.):
    """gebogener Pfeil auf einer Ellipse (Grad, 0 = rechts, 90 = vorn unten)"""
    q = [(cx + rx * cs(rad(lerp(a0, a1, i / 18))), cy + ry * sn(rad(lerp(a0, a1, i / 18)))) for i in range(19)]; P.trail(q[:-1], col, th, a); (x0, y0), (x1, y1) = q[-3], q[-1]; d = math.hypot(x1 - x0, y1 - y0) + 1e-6; ux, uy = (x1 - x0) / d, (y1 - y0) / d; k = th * 2.4; X, Y, z = P.xy(x1 + ux * k * .5, y1 + uy * k * .5)
    p = np.array([(X, Y), (X - (ux * k + uy * k * .66) * z, Y - (uy * k - ux * k * .66) * z), (X - (ux * k - uy * k * .66) * z, Y - (uy * k + ux * k * .66) * z)]); ov = P.img.copy(); cv2.fillPoly(ov, [np.int32(p * 8)], col[::-1], cv2.LINE_AA, 3); cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)
def okular(P, x, y, R, fn, grund=(8, 8, 26)):
    """runder Blick durchs Fernrohr: fn(Q) zeichnet nur innerhalb"""
    X, Y, z = P.xy(x, y); r = R * z
    if X + r < -40 or X - r > W + 40 or r < 4: return
    im = np.empty_like(P.img); im[:] = grund[::-1]; Q = S3.Pen(P.st, im, P.t, P.cam); Q.fixed = Q; fn(Q); m = np.zeros((H, W), np.uint8); cv2.circle(m, (int(X * 16), int(Y * 16)), int(r * 16), 255, -1, cv2.LINE_AA, 4); m3 = cv2.merge([m] * 3)
    np.copyto(P.img, cv2.add(cv2.multiply(P.img, cv2.bitwise_not(m3), scale=1 / 255), cv2.multiply(im, m3, scale=1 / 255)))
    for dr, th, c in ((16, 34, (70, 44, 34)), (16, 26, (38, 122, 255)), (8, 7, (120, 190, 255)), (30, 5, (20, 70, 190))): cv2.circle(P.img, (int(X * 16), int(Y * 16)), int((r + dr * z) * 16), c, max(1, int(th * z)), cv2.LINE_AA, 4)
def ring_strich(P, x, y, R, col, n=14, th=6, dreh=0., a=1., k=1.):
    X, Y, z = P.xy(x, y); ov = P.img.copy()
    for i in range(n):
        if i / n < k: b = 360 * i / n + dreh; cv2.ellipse(ov, (int(X * 16), int(Y * 16)), (int(R * z * 16),) * 2, 0, b, b + 210 / n, col[::-1], th, cv2.LINE_AA, 4)
    cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)
_sf = np.random.default_rng(5).uniform(0, 1, (120, 4))
def sternfeld(Q, x, y, R, dx=0., dy=0., n=120, a=1.):
    for i, (u, v, q, w) in enumerate(_sf[:n]): X, Y, z = Q.xy(x - R + ((u * 2 * R + dx) % (2 * R)), y - R + ((v * 2 * R + dy) % (2 * R))); k = a * (.35 + .65 * q) * (.75 + .25 * sn(Q.t * 4 + 9 * w)); cv2.circle(Q.img, (int(X * 16), int(Y * 16)), int((1.4 + 3.4 * q ** 3) * z * 16), tuple(float(c * k) for c in (255, 236, 220)), -1, cv2.LINE_AA, 4)
def raetsel(P, t, n=9, x0=60, x1=1020, y0=150, y1=1050, em=92, tempo=430, a0=0.):
    """goldene Fragezeichen fallen vom Himmel, jedes mit Glitzerspur"""
    r = np.random.default_rng(12)
    for i in range(n):
        x = lerp(x0, x1, (i * .382 + .11) % 1); q = r.uniform(.8, 1.2); w = r.uniform(0, 1); u = (t * tempo * q / (y1 - y0) + w) % 1; y = lerp(y0, y1, u); s = em * r.uniform(.75, 1.2) * ss(0, .10, u) * (1 - ss(.86, 1, u))
        if s > 8: P.trail([(x, y - 170 + 17 * j) for j in range(9)], (255, 220, 130), 10, .45); P.word("?", x, y + s * .3, s, -9, None, "gold", 0, "pop", wave=0, shine=-9)
def diaregen(P, t, n=14, x0=80, x1=1000, y0=200, y1=1130, s=.22, tempo=520, seed=3, alpha=1.):
    r = np.random.default_rng(seed); D = prop("diamant")
    for i in range(n):
        x = lerp(x0, x1, (i * .618 + .07) % 1); q, w, g = r.uniform(.75, 1.3), r.uniform(0, 1), r.uniform(.6, 1.25); u = (t * tempo * q / (y1 - y0) + w) % 1; y = lerp(y0, y1, u); k = alpha * ss(0, .08, u) * (1 - ss(.90, 1, u)); X, Y, z = P.xy(x, y)
        P.trail([(x, y - 130 * g + 14 * g * j) for j in range(9)], (150, 230, 255), 9 * g, .35 * k); S3.blit(P.img, D["spr"][int(t * 26 + i * 7) % 48], X, Y, s * g * z, 14 * sn(t * 2 + i), k); f = max(0, sn(t * 5 + i * 2.1)) ** 12; f > .1 and P.halo(x - 10 * g, y - 20 * g, 70 * g, (230, 250, 255), .9 * f * k)
def sturm(P, t, n=26, y0=260, y1=1180, tempo=2600, a=.6, col=(210, 238, 255), steig=.0, seed=6):
    r = np.random.default_rng(seed)
    for i in range(n): y, q, l = r.uniform(y0, y1), r.uniform(.6, 1.35), r.uniform(120, 380); x = (r.uniform(0, 1700) + t * tempo * q) % 1900 - 400; P.trail([(x + l * j / 6, y - steig * (x + l * j / 6 - 540) + 10 * sn(j * .9 + i + t * 5)) for j in range(7)], col, 9 * q, a * q)
def zerreissen(P, cx, cy, rx, ry, k, w0, vorn, n=150):
    """Mond wird zum Ring: k = 0 (Klumpen beim Winkel w0) bis 1 (ganzer Ring); vorn = nur vordere oder hintere Haelfte"""
    r = np.random.default_rng(8)
    for i in range(n):
        o, q, g, h_ = r.uniform(-1, 1), r.uniform(.90, 1.12), r.uniform(.3, 1), r.uniform(-1, 1); w = w0 - P.t * .9 + o * pi * k; f = sn(w) > 0
        if f != vorn: continue
        x, y = cx + rx * q * cs(w), cy + ry * q * sn(w) + h_ * 26 * (1 - k); X, Y, z = P.xy(x, y)
        if i % 5 == 0: S3.blit(P.img, prop("oortbrocken_" + "abc"[i % 3])["spr"][int(P.t * 20 + i) % 2], X, Y, (.05 + .10 * g) * z * (1 - .35 * k), P.t * 60 * h_ + i * 40, 1., tint=(1.0, .96, 1.12))
        else: cv2.circle(P.img, (int(X * 16), int(Y * 16)), int((2 + 5 * g) * z * 16), (236, 222, 240) if i % 2 else (214, 190, 220), -1, cv2.LINE_AA, 4)

def alp(P, y=1010, s=.80):
    """Alp bei Nacht, Wiese laeuft unten bis zum Bildrand weiter"""
    tp(P, "almnacht", 540, y, s, (1.15, 1.1, 1.1)); sp = prop("almnacht")["spr"][0]; X, Y, z = P.xy(540, y); k = int(Y + (sp.h / 2 - 5) * s * z); x0, x1 = max(0, int(X - sp.w / 2 * s * z)), min(W, int(X + sp.w / 2 * s * z))
    if 0 < k < H and x1 > x0 + 4: c = P.img[k - 3:k, x0:x1].astype(np.float32).mean((0, 1)); P.img[k - 1:, x0:x1] = (c * np.linspace(1, .45, H - k + 1)[:, None, None]).astype(np.uint8)
# ------------------------------------------------------------------ Regie
def direct(V):
    Z = worte(V); T = V.dur; HK, WI, MT, EY, YE, TR, BU, DI, EN = (Z[k] for k in ("hook", "wind", "math", "eye", "year", "triton", "blau", "diamonds", "end"))

    def hook(P, t, oxi):
        h = HK; c1 = h[1] - .14; Q = P.teil(0, c1, None, "links")
        if Q:
            z = 1 + .05 * t; nep(Q, 540, 690, 372 * z, 0, lon=t * 14, glow=(80, 140, 255)); raetsel(Q, t); Q.burst(540, 690, h("Kostbares") - .06, 24, "star", 620, 1.0, 5); Q.word("NEPTUN", 540, 430, 250, -.5, None, "cream", .03, "pop", shine=.6); Q.tag("7 FAKTEN", 540, 245, 76, "orange", -.4, None, rot=-2 + 1.2 * sn(t * 2)); k = h("Kostbares") - .06; oxi()
            Q.word("KOSTBAR!", 540, 620, 168, k, None, "gold", .02, "pop")
        Q = P.teil(c1, None, "rechts")
        if Q:
            nep(Q, 540, 1500, 820, 0, lon=t * 5, lat=30); hop = 40 * abs(sn((t - h("voll")) * 9)) * math.exp(-(t - h("voll")) * 3) if t > h("voll") else 0; q = back((t - c1) / .5, 1.6); Q.halo(560, 700, 560, (255, 190, 90), .35); raetsel(Q, t, 7, 60, 1020, 200, 700, 80, 380)
            Q.p("eimer_leer", 560, 790 - hop, .92 * q, None, sh=.5, frame=int(t * 14) % 60); Q.tag("LEER!", 560, 1010 - hop, 74, "rot", h("leeren") - .02, None, rot=-5); oxi()
            g0 = h("Kriegt") - .1; k = back((t - g0) / .4, 1.6) if t > g0 else 0      # Fuellanzeige: 0 %
            if k > .02:
                X, Y, z = Q.xy(960, 760); w_, l_ = int(46 * k * z), int(230 * k * z); cv2.rectangle(Q.img, (int(X - w_), int(Y - l_)), (int(X + w_), int(Y + l_)), (62, 34, 24), -1, cv2.LINE_AA); cv2.rectangle(Q.img, (int(X - w_), int(Y - l_)), (int(X + w_), int(Y + l_)), (255, 255, 255), 6, cv2.LINE_AA); Q.label("0 %", 960, 1035, 56, GELB, g0)
            Q.word("OXIS EIMER", 540, 290, 140, h("leeren") - .1, g0 - .1, "cream", .02, "pop"); Q.word("WIRD ER VOLL?", 540, 290, 132, g0 + .05, None, "gold", .02, "pop")
        ruhig(P, .72); nachhall(P)

    def wind(P, t, oxi):
        h = WI; c1, c2 = h[1] - .14, h[2] - .16; Q = P.teil(h.a, c1, None, "links")
        if Q:
            x, y, R = 540, 735, 330; bo = lambda w: (x + 1.34 * R * cs(w), y + .26 * R * sn(w) - 30); w = 1.2 - (t - h.a) * 3.1; vorn = sn(w) > 0; (bx, by) = bo(w); s = .40 + .13 * sn(w)     # Windboe rast um den Planeten (hinten kleiner), vorne nach rechts
            def boe(): Q.trail([bo(w + .13 * j) for j in range(12, 0, -1)], (225, 244, 255), 30 * (.7 + .3 * sn(w)), .55); tp(Q, "windboe", bx, by, s, flip=not vorn, sh=.2)
            if not vorn: boe()
            nep(Q, x, y, R, 0, lon=-t * 95, glow=(80, 150, 255))
            for i in range(20):      # Winde auf dem Planeten: Striche entlang der Breitengrade
                la = rad(-62 + 6.6 * i); u = (t * (1.5 + .5 * sn(i * 2.3)) + i * .37) % 1.25; a0 = lerp(-1.45, 1.45, u); ry = R * .99 * cs(la); pts = [(x + ry * sn(b), y - R * .99 * (sn(la) * cs(rad(8)) - cs(la) * cs(b) * sn(rad(8)))) for b in np.linspace(max(-1.45, a0 - .55), min(1.45, a0), 8)]; a0 - .55 < 1.4 and Q.trail(pts, (220, 242, 255), 8, .75)
            if vorn: boe()
            oxi(); k = ss(h("über") - .15, h("2000") + .3, t); Q.word("SCHNELLSTE WINDE", 540, 300, 104, h("schnellsten") - .1, h("über") - .75, "cream", .012, "pop"); t > h("über") - .15 and Q.count(f"{int(2000 * k)} KM/H" if k < 1 else "ÜBER 2000 KM/H", 540, 315, 150 if k < 1 else 118, h("über") - .15 if k < 1 else h("2000") + .3, None, "gold"); Q.burst(540, 320, h("Kilometer") - .05, 26, "spark", 420, .8, 2)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:
            himmel(Q, (24, 74, 168), (120, 196, 240), 1., -100, 1150); Q.wolken(-420, 380, 1080, 7, .55, .9, 4); sturm(Q, t, 12, 640, 960, 2600, .5, seed=3); t0, t1 = h("doppelt") - .35, h("Passagierjet") + .25; u = cl((t - t0) / (t1 - t0)); X0, X1 = 215, 905; xj, xb = lerp(X0, X1, .45 * u), lerp(X0, X1, u)
            for yy, e, c in ((590, xj, (255, 170, 90)), (990, xb, (210, 244, 255))): linie(Q, (X0 - 60, yy), (X1 + 40, yy), 8, (255, 255, 255), .45); linie(Q, (X0 - 60, yy), (max(X0 - 58, e), yy), 16, c, .95); [linie(Q, (X0 + (X1 - X0) * i / 4, yy - 16), (X0 + (X1 - X0) * i / 4, yy + 16), 6, (255, 255, 255), .7) for i in range(5)]
            for i in range(24):
                for j in (0, 1): (a, b, z) = Q.xy(X1 + 30 + 24 * j, 436 + 24 * i); cv2.rectangle(Q.img, (int(a), int(b)), (int(a + 24 * z), int(b + 24 * z)), (255, 255, 255) if (i + j) % 2 else (40, 26, 30), -1)
            Q.p("flugzeug", xj, 505 + 7 * sn(t * 4), .62, None, sh=.3); tp(Q, "windboe", xb - 40, 860 + 9 * sn(t * 9), .52, fps=60, sh=.25); Q.tag("Jet  900 km/h", 560, 672, 50, "orange", c1 + .25); Q.tag("Wind  2000 km/h", 560, 1070, 50, "blau", c1 + .40); Q.burst(X1 + 20, 860, t1, 34, "confetti", 420, 1., 6)
            Q.word("MEHR ALS", 540, 285, 84, c1 + .1, None, "cream", .015, "pop"); Q.word("DOPPELT SO SCHNELL", 540, 385, 98, h("doppelt") - .1, None, "gold", .012, "pop"); oxi()
        Q = P.teil(c2, None, "rechts")
        if Q:
            himmel(Q, (18, 50, 140), (70, 150, 220), 1., -100, 1150); Q.wolken(1500, 300, 1100, 8, .5, 1.1, 7, (1., .95, .85)); sturm(Q, t, 30, 250, 1190, 3100, .65, steig=.12); e = t - WEG; oxi()
            Q.word("WUSCH!", 540, 320, 176, WEG + .02, None, "eis", .03, "pop", maxw=700)
            if e > 0:      # der Eimer reisst los und fliegt davon
                u = cl(e / 1.15); x, y = lerp(205, 890, eout(u, 1.6)), lerp(940, 560, eout(u, 2)) - 120 * sn(pi * u); s = lerp(.36, .60, sn(pi * min(1, u * 1.15))) if u < .6 else lerp(.57, .10, (u - .6) / .4); Q.trail([(x - 26 * j, y + 14 * j) for j in range(8, 0, -1)], (255, 230, 150), 16, .6); u < 1 and tp(Q, "eimer_leer", x, y, s, rot=e * 620, frame=5); Q.burst(890, 560, WEG + 1.15, 16, "star", 170, .6, 4)
        ruhig(P); nachhall(P)
    WEG = WI("Mein") - .05

    def math_(P, t, oxi):
        h = MT; c0, c1, c2 = h("Teleskop") - .30, h[1] - .14, h("Treffer") - .22; Q = P.teil(h.a, c0, None, "oben")
        if Q:
            sterne(Q, .8, 60, 1000); cx, cy = 540, 1010; el = lambda a, r: (cx + 1.0 * r * cs(rad(a)), cy - .92 * r * sn(rad(a))); kz = h("zuerst") - .1; kb = h("berechnet") - .05      # Uranus weicht von seiner Bahn ab, jemand Unsichtbares zieht: dort muss Neptun sein
            Q.trail([el(a, 440) for a in range(15, 166, 6)], (150, 170, 220), 7, .7); u = cl((t - h.a) / (kb - h.a)); aw = lerp(158, 72, u); pull = lambda a: 440 + 62 * math.exp(-((a - 72) / 26) ** 2); Q.trail([el(a, pull(a)) for a in np.linspace(163, aw, 26)], (120, 240, 235), 12, .95); ux, uy = el(aw, pull(aw)); Q.planet("uranus", ux, uy, 44, lon=t * 40)
            nx, ny = el(60, 660); kk = back((t - kz) / .4, 1.8) if t > kz else 0; Q.halo(nx, ny, 210 * kk, (90, 150, 255), .8); ring_strich(Q, nx, ny, 66 * max(.01, kk), GELB, 12, 7, t * 60); t > kz and Q.pfeil(ux + 34, uy - 30, lerp(ux, nx, .66), lerp(uy, ny, .66), 11, (255, 214, 110)[::-1], .9)
            if t < kb + .12: Q.word("?", nx, ny + 34, 100 * max(.1, kk), kz, None, "gold", inn="pop", wave=0)
            else: nep(Q, nx, ny, 50 * back((t - kb) / .35, 2), 0, lon=t * 30); Q.burst(nx, ny, kb + .12, 22, "spark", 260, .7, 3)
            Q.p("rechner1846_think" if t < kb else "rechner1846_cheer", 540, 1120, .80, None, sh=.3, anchor="foot"); Q.p("rechenpult", 540, 990, .74, None, sh=.4); Q.p("armillar", 290, 862, .30, None, sh=.3)
            r = np.random.default_rng(4)
            for i in range(26):      # Zahlen stroemen vom Pult zum Punkt
                q = (t * .85 + i / 26) % 1; x = lerp(540 + r.uniform(-150, 150), nx, q) + 60 * sn(q * 9 + i) * (1 - q); y = lerp(760, ny, q); s = str(r.integers(0, 10)) if i % 4 else "+-="[i // 4 % 3]; t > kz - .3 and Q.label(s, x, y, 46, (GELB, CYAN)[i % 2], None) if .06 < q < .9 else None
            Q.tag("Uranus", ux - 125, uy + 58, 42, "blau", h.a + .2); Q.word("ZUERST BERECHNET", 540, 300, 104, kz, None, "gold", .012, "pop"); oxi()
        Q = P.teil(c0, c1, "unten", "links")
        if Q:
            sterne(Q, 1., 110, 1100); k = back((t - c0 - .1) / .5, 1.3); f = h("gefunden") - .1; Q.p("telescope", 400, 860, 1.05, None, sh=.35); Q.trail([(lerp(560, 800, j / 7), lerp(700, 520, j / 7)) for j in range(8)], (130, 200, 255), 26, .35); q = back((t - f) / .4, 1.8) if t > f else 0; Q.halo(820, 505, 90 + 170 * q, (90, 150, 255), .9); nep(Q, 820, 505, 12 + 96 * q, 0, lon=t * 40); t > f and Q.eyes(820, 505, 108 * min(1, q), "happy", t); Q.word("GEFUNDEN!", 540, 300, 138, f, None, "gruen", .02, "pop"); Q.burst(820, 505, f, 26, "star", 330, .9, 4); oxi()
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:
            sterne(Q, .8, 70, 700); s0, s1 = h("schickte") - .15, h("Berlin") + .02; u = cl((t - s0) / (s1 - s0)); u = ss(0, 1, u); Q.p("platform", 262, 1040, .46, None, sh=.3, float_=5); Q.p("platform", 805, 1040, .50, None, sh=.3, float_=5, phase=.7); Q.p("rechner1846_point" if t < s1 else "rechner1846_wave", 250, 1030, .82, None, anchor="foot", sh=.3); kn = h("schaute"); Q.p("observatory", 800, 850, .78 * (1 + .05 * math.exp(-abs(t - s1) * 9)), None, sh=.35); Q.tag("PARIS", 262, 575, 62, "blau", c1); Q.tag("BERLIN", 835, 1090, 62, "orange", c1)
            fl = lambda u: (lerp(330, 780, u), lerp(760, 800, u) - 420 * 4 * u * (1 - u) * .62); 0 < u and Q.trail([fl(max(0, u - .30) + (u - max(0, u - .30)) * j / 9) for j in range(10)], (255, 226, 150), 12, .8 * (1 - ss(s1, s1 + .3, t))); t < s1 + .12 and u > 0 and Q.p("envelope", *fl(u), .40, s0, None, rot=lerp(-16, 20, u), sh=.2); Q.burst(790, 800, s1, 18, "spark", 260, .7, 4)
            if t > kn - .1: k = eout((t - kn + .1) / .4); X = lerp(800, 560, k); Y = lerp(700, 330, k); Q.trail([(lerp(800, X, j / 9), lerp(705, Y, j / 9)) for j in range(10)], (150, 215, 255), 56, .5); Q.trail([(lerp(800, X, j / 9), lerp(705, Y, j / 9)) for j in range(10)], (230, 246, 255), 16, .7); Q.halo(X, Y, 170 * k, (120, 180, 255), .9); 0
            Q.word("1846", 540, 300, 150, h("Position") - .1, kn - .15, "cream", .03, "pop"); oxi()
        Q = P.teil(c2, None, "rechts")
        if Q:
            x, y, R = 500, 730, 335; tr = h("Treffer"); xn, yn = x + 88, y - 38
            def innen(I):
                sternfeld(I, x, y, R, -(t - c2) * 6, 0, 110); ring_strich(I, x, y, 62, GELB, 12, 6, t * 25); linie(I, (x - 22, y), (x + 22, y), 5, GELB, .9); linie(I, (x, y - 22), (x, y + 22), 5, GELB, .9); I.halo(xn, yn, 95 + 14 * sn(t * 8), (90, 150, 255), 1.); nep(I, xn, yn, 21 + 5 * math.exp(-max(0, t - tr) * 4), 0, lon=t * 50)
            okular(Q, x, y, R, innen, (10, 14, 44)); Q.tag("berechnet", x - 130, y - 98, 46, "gold", c2 + .15); Q.tag("Neptun", xn + 122, yn - 62, 46, "blau", tr - .05); no = h("noch") - .05; no < t and Q.pfeil(x + 30, y + 70, xn + 4, yn + 40, 8, CYAN[::-1], .9); Q.tag("nur 1° daneben", x + 60, y + 134, 44, "weiss", no); Q.stempel("TREFFER!", 540, 338, tr - .05, None, "gruen", 90, -4); Q.burst(xn, yn, tr, 30, "spark", 420, 1., 5); Q.tag("23. September 1846", 540, 1112, 50, "dunkel", h("derselben") - .15); Q.p("forscher_cheer", 905, 1125, .62, tr - .1, None, anchor="foot", sh=.3); oxi()
        ruhig(P, .75); nachhall(P)

    def eye(P, t, oxi):
        h = EY; c1 = h[1] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:
            himmel(Q, (8, 10, 40), (40, 44, 110), 1., -100, 1100); sterne(Q, .9, 90, 950); schnuppe(Q, h("Planet") + .1, 240, 330, 380, 110); alp(Q); PL = (("mercury", "Merkur", 34), ("venus", "Venus", 48), ("mars", "Mars", 40), ("jupiter", "Jupiter", 66), ("saturn", "Saturn", 50), ("uranus", "Uranus", 44)); p0 = h("einzige") - .55
            for i, (n, nm, R) in enumerate(PL):
                x, y = 160 + 253 * (i % 4), 455 + 235 * (i // 4) + (30 if i % 2 else 0); tt = p0 + .13 * i; q = back((t - tt) / .35, 2) if t > tt else 0
                if q > .02: Q.halo(x, y, R * 3.0, (255, 236, 200), (.8 if i < 5 else .3) * q); Q.planet(n, x, y, R * q, lon=t * 20, a=1. if i < 5 else .62); Q.label(nm if i < 5 else "Uranus (knapp)", x, y + 92, 40, (255, 255, 255) if i < 5 else (170, 220, 230), tt + .05)
            for i in range(6):      # gruene Haken bei allen, die man sieht
                x, y = 160 + 253 * (i % 4) + 62, 455 + 235 * (i // 4) + (30 if i % 2 else 0) - 48; e = back((t - h("nicht") + .30 - .05 * i) / .3, 2) if t > h("nicht") - .30 + .05 * i else 0; e > .05 and (linie(Q, (x - 20 * e, y), (x - 4 * e, y + 17 * e), 11, GRUEN), linie(Q, (x - 4 * e, y + 17 * e), (x + 26 * e, y - 22 * e), 11, GRUEN))
            x, y = 690, 720; kn = h("Planet") - .1; k = back((t - kn) / .4, 1.7) if t > kn else 0; k > .02 and ring_strich(Q, x, y, 74 * k, (110, 160, 255), 14, 8, t * 45); t > kn and Q.word("?", x, y + 38, 110, kn, None, "blau", inn="pop"); Q.label("Neptun", x, y + 112, 46, CYAN, kn + .05); [linie(Q, (x - 62, y - 62 * m), (x + 62, y + 62 * m), 15, (255, 80, 70)) for m in (-1, 1)] if t > h("nicht") - .05 else None; Q.p("junge_think" if t < h("sehen") - .1 else "junge_shock", 872, 1140, .62, None, anchor="foot", sh=.35); s_ = h("nicht") - .05
            [Q.trail([(lerp(845, x + 60, j / 6), lerp(925, y + 70, j / 6)) for j in range(7) if (j + int(t * 12)) % 2], (150, 190, 255), 7, .6) for _ in (0,)] if s_ < t else None; Q.word("NEPTUN? UNSICHTBAR", 540, 300, 100, s_, None, "rot", .012, "pop"); oxi()
        Q = P.teil(c1, None, "rechts")
        if Q:
            sterne(Q, .7, 60, 1000); x, y, R = 520, 735, 300; st_ = h("steckt") - .05; u = (t - c1) * 1000; SA = (("badeente", 230, 0, .55), ("donut", 640, -70, .45))
            def innen(I):
                sternfeld(I, x, y, R, -u, 26 * sn(t * 3), 110)
                for n, a, dy, s in SA: X = x + a - u + 260; abs(X - x) < R + 180 and tp(I, n, X, y + dy + 14 * sn(t * 3 + a), s, rot=10 * sn(t * 2 + a))
                t > h("Eimer") - .1 and I.word("?", x, y + 60, 330, h("Eimer") - .1, None, "gold", inn="pop")
            okular(Q, x + 14 * sn(t * 2.3), y, R, innen, (12, 14, 46)); Q.p("telescope", 300, 1010, .62, None, flip=False, sh=.35); Q.word("WO IST DER", 540, 285, 84, h("wo") - .1, None, "cream", .015, "pop"); Q.word("EIMER?", 540, 380, 128, h("Eimer") - .1, None, "gold", .03, "pop"); oxi()
        ruhig(P); nachhall(P)

    def year(P, t, oxi):
        h = YE; c1, c2 = h[1] - .14, h[2] - .16; Q = P.teil(h.a, c1, None, "links")
        if Q:
            z0, z1 = h("dauert") - .45, h("165") + .75; k = cl((t - z0) / (z1 - z0)); J = 165 * k; nep(Q, 175, 335, 92, 0, lon=t * 18, glow=(80, 140, 255)); Q.word("1 JAHR", 600, 330, 120, h("Jahr") - .1, z0 - .05, "cream", .02, "pop", maxw=640); t > z0 and Q.count(f"{int(J)} JAHRE", 610, 335, 124, z0, None, "gold", maxw=690); Q.burst(610, 320, z1, 26, "confetti", 420, 1., 4)
            R1 = (("kinderwagen", 0, .40), ("junge_wave", 14, .50), ("mann_wave", 42, .56), ("oma_wave", 80, .54)); R2 = (("kinderwagen", 83, .40), ("maedchen_wave", 97, .50), ("frau_wave", 125, .56), ("professor_wave", 163, .56))
            for r, (L, y, a0) in enumerate(((R1, 745, 0), (R2, 1105, 83))):      # zwei ganze Menschenleben nacheinander
                xe = lerp(110, 860, cl((J - a0) / 82)); linie(Q, (110, y + 14), (860, y + 14), 14, (255, 255, 255), .22); J > a0 and linie(Q, (110, y + 14), (xe, y + 14), 14, (255, 190, 90), .95); J > a0 and Q.halo(xe, y + 14, 70, (255, 200, 110), .9)
                for i, (n, a, s) in enumerate(L): tt = z0 + (z1 - z0) * a / 165; Q.p(n, 150 + 218 * i, y, s, tt, None, anchor="foot", sh=.35, flip=(n == "kinderwagen")); Q.label(f"{a - a0} J.", 150 + 218 * i, y + 52, 34, (255, 255, 255), tt)
                Q.tag(f"{r + 1}. Leben", 480, y - 292, 44, "blau" if r == 0 else "lila", z0 + (z1 - z0) * (.12 + .5 * r)) if r == 0 else Q.tag("2. Leben", 480, 853, 44, "lila", z0 + (z1 - z0) * .56)
            oxi()
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:
            sterne(Q, .9, 90, 1150); schnuppe(Q, h("er"), 90, 420, 360, 110); schnuppe(Q, h("umrundet"), 600, 1060, 380, -90); cx, cy, rx, ry = 540, 748, 415, 255; e0, e1 = h("Entdeckung") + .2, h("Das") + .1; u = ss(0, 1, cl((t - e0) / (e1 - e0))) if t < e1 else 1 + .012 * (t - e1); J = 1846 + 165 * min(1, u); wi = lambda u: pi / 2 - 2 * pi * u; pt = lambda u, f=1.: (cx + rx * f * cs(wi(u)), cy + ry * f * sn(wi(u)))
            X = [Q.xy(*pt(i / 90))[:2] for i in range(91)]; cv2.polylines(Q.img, [np.int32(np.array(X) * 8)], True, (170, 130, 110), 5, cv2.LINE_AA, 3); Q.sonne(cx, cy, 62); [Q.trail([pt(u * j / 60) for j in range(int(60 * .5 * m), int(60 * .5 * (m + 1)) + 1)], (120, 190, 255), 15, .9) for m in (0, 1)] if u > .02 else None
            for jj, n, s, f in ((1886, "motorwagen", .26, .60), (1928, "radio", .24, .58), (1969, "saturn5", .27, .66), (1990, "hubble", .28, .52)):      # was in dieser einen Runde auf der Erde passierte
                a = (jj - 1846) / 165; tt = next((e0 + (e1 - e0) * q for q in np.linspace(0, 1, 60) if ss(0, 1, q) >= a), e1); px, py = pt(a, f); Q.p(n, px, py, s, tt, None, sh=.3); Q.label(str(jj), px + (62 if n == "saturn5" else 0), py + (-40 if n == "saturn5" else -62 if n == "hubble" else 92 if n == "motorwagen" else 70), 36, GELB, tt); a_, b_ = pt(a); t > tt and Q.halo(a_, b_, 46, (255, 214, 120), 1.)
            sx, sy = pt(0); Q.tag("1846", sx, sy + 72, 48, "orange", h("Entdeckung") - .1, h("Das") - .1); Q.halo(sx, sy, 60, (255, 170, 80), 1.); x, y = pt(u); nep(Q, x, y, 58, 0, lon=t * 40, glow=(80, 140, 255)); Q.eyes(x, y, 58, "happy" if t > e1 else "wow", t); t > c1 + .3 and Q.count(f"{int(J)}", 540, 335, 180, c1 + .3, None, "gold" if t < e1 else "gruen"); f1 = h("einmal") - .05; Q.tag("1. Runde", 850, 480, 52, "blau", f1, None, rot=5); Q.burst(sx, sy, e1, 40, "confetti", 480, 1.1, 5); Q.tag("GESCHAFFT!", sx, sy + 98, 50, "gruen", e1 - .02); oxi()
        Q = P.teil(c2, None, "unten")
        if Q:
            Q.strahlen(770, 780, 620, (120, 220, 210), 14, .35, 12); n = h("nie") - .05; Q.p("platform", 770, 1105, .74, None, sh=.35); k = t > n; tp(Q, "torte_alt" if k else "torte", 770, 905, .60 * (1 + .10 * math.exp(-max(0, t - n) * 8) if k else 1), sh=.35); k and Q.burst(770, 820, n, 26, "spark", 360, .8, 6, col=((190, 190, 196), (230, 230, 235))); Q.word("GEBURTSTAG!", 540, 330, 134, c2 + .2, h("Dann") - .2, "cream", .02, "pop"); J = int(165 * ss(h("Dann") - .1, h("Geburtstag") + .1, t)); t > h("Dann") - .1 and Q.count("ERST IN 165 JAHREN", 540, 335, 108, h("Dann") - .1, None, "rot"); oxi()
        ruhig(P, .75); nachhall(P)

    def triton(P, t, oxi):
        h = TR; c1, c2 = h[1] - .14, h[2] - .14; x, y, R = 540, 740, 235
        def welt(Q, w, rx, ry, r, augen="happy", eimer=False, T_=True):
            px, py = x + rx * cs(w), y + 20 + ry * sn(w); vorn = sn(w) > 0
            def mond(): Q.planet("triton", px, py, r, lon=t * 30, lat=10); Q.eyes(px, py, r, augen, t)
            (T_ and not vorn) and mond(); nep(Q, x, y, R, 0, lon=-t * 55, lat=14, glow=(80, 140, 255)); (T_ and vorn) and mond(); return px, py
        Q = P.teil(h.a, c1, None, "links")
        if Q:
            sterne(Q, .9, 80, 1150); w = .20 + (t - h.a - .9) * 1.05; f = h("falsche") - .08; rx, ry = 410, 120; X = [Q.xy(x + rx * cs(a), y + 20 + ry * sn(a))[:2] for a in np.linspace(0, 2 * pi, 80)]; cv2.polylines(Q.img, [np.int32(np.array(X[40:]) * 8)], False, (150, 110, 120), 4, cv2.LINE_AA, 3)
            Q.trail([(x + rx * cs(w - .10 * j), y + 20 + ry * sn(w - .10 * j)) for j in range(9, 0, -1)], (255, 120, 110), 16, .8) if sn(w) <= 0 else None; welt(Q, w, rx, ry, 62); cv2.polylines(Q.img, [np.int32(np.array(X[:41]) * 8)], False, (190, 150, 160), 4, cv2.LINE_AA, 3); sn(w) > 0 and (Q.trail([(x + rx * cs(w - .10 * j), y + 20 + ry * sn(w - .10 * j)) for j in range(9, 0, -1)], (255, 120, 110), 16, .8), Q.planet("triton", x + rx * cs(w), y + 20 + ry * sn(w), 62, lon=t * 30, lat=10), Q.eyes(x + rx * cs(w), y + 20 + ry * sn(w), 62, "happy", t))
            for i in range(2): u = (t * .55 + i * .5) % 1; a0 = lerp(158, 60, u); bogen(Q, x, y - 60 + 0 * i, R * 1.0, R * .30, a0 + 34, a0, 15, GRUEN, .95 * sn(pi * u))      # Drehrichtung Neptuns: vorne nach rechts
            Q.tag("Neptun dreht so", 540, 455, 46, "gruen", h("Triton") - .3); k_ = h("kreist"); t > k_ and bogen(Q, x, y + 60, rx, ry * 1.6, 62, 118, 18, (255, 110, 100), .95); Q.tag("Triton kreist so", 540, 1070, 46, "rot", k_); Q.p("verbot", 165, 1010, .42, f, None, sh=.35); Q.word("FALSCHE RICHTUNG!", 540, 310, 112, f, None, "rot", .012, "pop"); oxi()
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:
            sterne(Q, .9, 80, 1150); nep(Q, 945, 590, 125, 0, lon=-t * 40); xt, yt, rt = 590, 1075, 330; Q.planet("triton", xt, yt, rt, lon=20 + t * 12, lat=6, glow=(190, 190, 255)); k = h("da") - .05; q = back((t - k) / .4, 1.8) if t > k else 0; Q.halo(xt, 625, 330 * q, (255, 214, 110), .8); q > .02 and tp(Q, "eimer_leer", xt, 778 - 26 * abs(sn((t - k) * 6)) * math.exp(-(t - k) * 2), .46 * q, foot=True, frame=int(t * 10) % 60, sh=.4); Q.burst(xt, 625, k, 24, "star", 420, 1., 4); L = h("Eimer") - .1; u = eout((t - L) / .3) if t > L else 0; oxi(); hx, hy = 318, 1000
            u > 0 and seil(Q, (hx, hy), (lerp(hx, xt - 2, u), lerp(hy, 441, u)), 40 * (1 - u) - 10); u >= 1 and ring_strich(Q, xt - 2, 441, 26, (255, 240, 205), 1, 9, 0, 1.); Q.word("DA IST ER!", 540, 300, 124, k, None, "gold", .02, "pop")
        Q = P.teil(c2, None, "rechts")
        if Q:
            sterne(Q, .9, 80, 1150); z0 = h("zerreissen") - .02; J = ss(c2 + .2, z0 - .1, t); w = pi * .50 + (t - z0) * .52; xn, yn, rn = 540, 730, 220; rx, ry = lerp(430, 335, J), lerp(130, 96, J); k = eout((t - z0) / 1.0, 2) if t > z0 else 0; px, py = xn + rx * cs(w), yn + 10 + ry * sn(w); vo = sn(w) > 0
            def mond(): sp = S3.planet_img("triton", 58, 30 * int(t * 4) / 4 * 4, 10); X, Y, z = Q.xy(px, py); st = 1 + .55 * ss(z0 - .7, z0, t); S3.blit(Q.img, sp, X, Y, 58 / sp.R * z / st ** .5, math.degrees(math.atan2(yn - py, xn - px)), 1., sx=st); Q.eyes(px, py, 58, "sad" if t > c2 + .9 else "wow", t)
            k > 0 and zerreissen(Q, xn, yn + 10, rx, ry, k, pi * .50 + z0 * .9, False); (k <= 0 and not vo) and mond(); nep(Q, xn, yn, rn, 0, lon=-t * 55, lat=14, glow=(80, 140, 255)); k > 0 and zerreissen(Q, xn, yn + 10, rx, ry, k, pi * .50 + z0 * .9, True); (k <= 0 and vo) and mond(); Q.burst(px, py, z0, 34, "spark", 420, .8, 3); t < z0 and [Q.pfeil(lerp(px, xn, .30) + 0, lerp(py, yn, .30) + d, lerp(px, xn, .52), lerp(py, yn, .52) + d, 8, (110, 120, 255), .8) for d in (-22, 22)]
            schnuppe(Q, c2 + .4, 60, 330, 380, 120); schnuppe(Q, h("dürfte"), 640, 1010, 360, -90); Q.word("in rund 3,6 Mrd. Jahren", 540, 320, 88, h("Milliarden") - .4, z0 - .3, "cream", .01, "pop"); Q.word("ZERRISSEN!", 540, 320, 150, z0, None, "rot", .02, "pop"); oxi()
        ruhig(P, .75); nachhall(P)

    def blau(P, t, oxi):
        h = BU; s0, w0, b0 = h("Stark") - .1, h("Wahrheit") - .05, h("blass") + .15; k = ss(w0, b0, t); x, y, R = 400, 740, 268; q = 1 - k; bild = back((t - h.a - .05) / .4, 1.2)
        P.halo(x, y, 520, (80, 140, 255) if k < .5 else (150, 230, 230), .5); X, Y, z = P.xy(x, y); a, b = int(322 * z), int(318 * z); cv2.rectangle(P.img, (int(X - a - 16), int(Y - b - 16)), (int(X + a + 16), int(Y + b + 86 * z)), (150, 92, 60), -1, cv2.LINE_AA); cv2.rectangle(P.img, (int(X - a), int(Y - b)), (int(X + a), int(Y + b)), (34, 14, 10), -1, cv2.LINE_AA)
        r = np.random.default_rng(3); [cv2.circle(P.img, (int(X + r.uniform(-.95, .95) * a), int(Y + r.uniform(-.95, .95) * b)), int(r.integers(1, 4)), (200, 190, 190), -1, cv2.LINE_AA) for _ in range(40)]; nep(P, x, y, R, k, lon=t * 9); P.label("Voyager 2, 1989" if k < .5 else "so sieht er wirklich aus", x + (75 if k < .5 else -45), y + 352, 38, (255, 255, 255)); t > b0 + .5 and P.eyes(x - 10, y + 8, R, "happy", t, a=ss(b0 + .55, b0 + .75, t))
        kn = back((t - s0) / .45, 1.4) if t > s0 else 0; rx, ry, s = 905, 700, .64; dx = 420 * (1 - kn)
        if kn > 0: tp(P, "regler", rx + dx, ry, s, sh=.4); ky = ry - 228 + 456 * k + (3 * sn(t * 40) if w0 < t < b0 else 0); P.halo(rx + dx, ky, 150, (90, 150, 255) if k < .5 else (150, 240, 235), .7); tp(P, "regler_knopf", rx + dx, ky, s * .92, sh=.4); P.label("BLAU", rx + dx, ry + 362, 46, CYAN)
        else: P.p("voyager_gross", 880, 520 + 14 * sn(t * 2), .46, None, sh=.3); f = h("tiefe"); P.halo(790, 520, 260, (255, 255, 255), 1.3 * math.exp(-((t - f) / .06) ** 2) + 1.1 * math.exp(-((t - h("Blau") - .1) / .06) ** 2))
        P.word("DIESES BLAU?", 540, 300, 132, h("dieses") - .1, s0 - .1, "blau", .02, "pop"); P.word("NACHBEARBEITET!", 540, 300, 118, h("nachbearbeitet") - .1, w0 - .1, "rot", .012, "pop"); P.word("BLASS BLAUGRÜN", 540, 300, 122, h("blass") - .1, None, "eis", .015, "pop"); P.burst(rx, ry + 228, b0, 22, "spark", 300, .7, 4); oxi(); ruhig(P); nachhall(P)

    def diamonds(P, t, oxi):
        h = DI; ti, c1, c2 = h("tief") - .12, h[1] - .16, h[2] + .10; Q = P.teil(h.a, ti, None, "links")
        if Q:
            sterne(Q, .8, 60, 1000); nep(Q, 690, 650, 260, 1, lon=t * 14, glow=(130, 220, 225)); Q.p("forscherin_think", 300, 1135, 1.0, None, anchor="foot", sh=.35); [Q.halo(430 + 40 * i, 640 - 6 * i, 16 + 7 * i, (255, 255, 255), .9) for i in range(1, 3)]; v = h("vermuten") - .1; Q.word("?", 690, 760, 330, v, None, "gold", inn="pop"); Q.word("VERMUTUNG", 540, 300, 136, v, None, "cream", .02, "pop"); flirren(Q, .6, (170, 240, 240)); oxi()
        Q = P.teil(ti, c1, "zoom", "links")
        if Q:
            z = lerp(.62, .98, eout((t - ti) / 1.6, 2)); x, y = 540, 745; d = h("Diamanten") - .08; tp(Q, "schnitt_neptun", x, y, z, (1.06, 1.16, 1.30), sh=0); U = 500 * z; r = np.random.default_rng(6); D = prop("diamant")      # Diamanten sinken im dunkelblauen Mantel Richtung Kern
            if t > d - .15:
                for i in range(20):
                    a = rad(14 + 146 * ((i * .618 + .13) % 1)); q, w = r.uniform(.75, 1.25), r.uniform(0, 1); u = (t * .62 * q + w) % 1; f_ = 1 if a < 2.2 else .82; po = lambda v: (x + U * lerp(.68, .34, v) * f_ * cs(a) * .86, y - U * lerp(.68, .34, v) * f_ * sn(a) - .02 * U); k = ss(0, .12, u) * (1 - ss(.86, 1, u)) * ss(d - .15, d + .1, t); X, Y, zz = Q.xy(*po(u))
                    Q.trail([po(max(0, u - .42) + (u - max(0, u - .42)) * m / 7) for m in range(8)], (190, 240, 255), 15, .95 * k); S3.blit(Q.img, D["spr"][int(t * 24 + 5 * i) % 48], X, Y, (.15 + .05 * (i % 3)) * z * zz, 10 * sn(t * 3 + i), k); f = max(0, sn(t * 6 + i * 1.7)) ** 14; f > .1 and S3.halo(Q.img, X, Y, 56, (230, 250, 255), f * k)
            Q.word("DIAMANTEN!", 540, 310, 148, d, None, "eis", .025, "pop"); oxi()
        def decke(Q, y=960): himmel(Q, (26, 88, 112), (150, 220, 226), 1., -100, 1100); Q.wolken(46, 420, 760, 5, .5, 1., 5, (1., .97, .85)); see(Q, y, t, BL)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:
            decke(Q, 1010); ru = h("Eimer", 1) - .05; e = max(0, t - ru); wx, wy = 770, 760; tp(Q, "seilwinde", wx, wy + 40, .62, frame=int(e * 95) % 48 if e > 0 else 0, sh=.35); xe = wx - 6; ye = 965 + min(1, e / 1.15) ** 1.6 * 420
            seil(Q, (xe, wy + 95), (xe, ye - 60), 0, 8); e < 1.2 and tp(Q, "eimer_leer", xe, ye + 60, .34, frame=0, sh=.3) if t > c1 else None; see(Q, 1120, t, BL[1:]); Q.word("EIMER RUNTER!", 540, 320, 122, h("Eimer") - .06, None, "gold", .02, "pop"); [Q.halo(xe + r_, 1130, 100, (200, 250, 250), .5) for r_ in (-60, 60)]; oxi()
        Q = P.teil(c2, None, "rechts")
        if Q:
            sterne(Q, .8, 70, 1100); x, y, R, lo, la = 450, 690, 330, 62 + 2 * sn(t), 38; Q.planet("earth", x, y, R, lon=lo, lat=la, sun=(-20, 20), glow=(110, 170, 255)); vek = lambda p: np.array([cs(rad(p[1])) * cs(rad(p[0])), cs(rad(p[1])) * sn(rad(p[0])), sn(rad(p[1]))]); A, B = vek(ZH), vek(PK); W0 = math.acos(float(A @ B))
            def gk(u): v = (sn((1 - u) * W0) * A + sn(u * W0) * B) / sn(W0); return ort(math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2])), x, y, R, lo, la, 1 + .10 * sn(pi * u))
            z0, p0 = h("Zürich") - .05, h("Peking") + .05; u = ss(z0, p0, t); (ax, ay), (bx, by) = gk(0), gk(1)
            if u > .01: q = [Q.xy(*gk(u * i / 40))[:2] for i in range(41)]; pp = [np.int32(np.array(q) * 8)]; cv2.polylines(Q.img, pp, False, (50, 70, 110), 17, cv2.LINE_AA, 3); cv2.polylines(Q.img, pp, False, (205, 240, 255), 11, cv2.LINE_AA, 3); ex, ey = gk(u); Q.halo(ex, ey, 60, (255, 236, 190), .9)
            ph = 118 / prop("pin")["spr"][0].h; Q.p("pin", ax, ay, ph, z0 - .15, None, anchor="foot", inn="drop"); Q.p("pin", bx, by, ph, p0 - .35, None, anchor="foot", inn="drop"); Q.tag("Zürich", ax + 10, ay + 62, 48, "orange", z0); Q.tag("Peking", bx - 60, by + 120, 48, "orange", p0 - .2); Q.count(f"{int(8000 * u / 10) * 10} KM LANG", 540, 320, 124, z0 - .1, None, "gold") if t > z0 - .1 else None; 
            def tiefe(I): sx, sy = 870, 1050; tp(I, "schnitt_neptun", sx, sy, .42, (1.06, 1.16, 1.30), sh=0); y0, y1 = sy - 205, sy - 205 + 72 * u; seil(I, (sx - 14, y0 - 60), (sx - 14, y1), 0, 7); tp(I, "eimer_leer", sx - 14, y1 + 20, .085, frame=3)
            okular(Q, 870, 960, 165, tiefe, (14, 40, 60)); Q.tag("im Neptun: 8000 km tief", 775, 1122, 44, "blau", c2)
            Q.burst(bx, by, p0, 24, "spark", 320, .8, 3); oxi()
        ruhig(P, .75); nachhall(P)

    def end(P, t, oxi):
        h = EN; k0 = h("165") - .05; k1 = h("Jahre") + .10; k = ss(k0, k1, t); Q = P; n = (t - k0) * 5.2; f = (.5 - .5 * cs(2 * pi * n)) if k0 < t < k1 else 0      # Tage und Naechte rasen vorbei
        himmel(Q, tuple(int(lerp(a, b, .8 * f)) for a, b in zip((26, 88, 112), (8, 14, 40))), tuple(int(lerp(a, b, .7 * f)) for a, b in zip((150, 220, 226), (50, 80, 120))), 1., -100, 1100); f > .05 and sterne(Q, f, 60, 760); w = pi * (n % 1); f and Q.sonne(540 + 620 * cs(w + pi), 640 - 330 * sn(w), 13)
        Q.wolken(46 + 900 * (k0 < t < k1), 420, 760, 5, .5, 1., 5, (1., .97, .85)); alt = t > k1 - .25; sturm(Q, t, 12, 420, 980, 1500, .5, (225, 250, 250), seed=11); see(Q, 1010, t, BL); wx, wy = 815, 700; ho = ss(k1, k1 + .7, t)     # am Schluss holt die Winde den Eimer herauf: immer noch leer
        tp(Q, "seilwinde", wx, wy, .56, (.82, .86, .92) if alt else (1, 1, 1), frame=int(-ho * 70) % 48 if ho > 0 else 0, sh=.35); ye = lerp(1330, 870, eout(ho, 2)); seil(Q, (wx - 6, wy + 80), (wx - 6, ye - 170), 0, 8)
        if ho > 0: tp(Q, "eimer_netz", wx - 6, ye, .48, frame=int(t * 12) % 60, sh=.3)
        see(Q, 1125, t, BL[1:])
        flirren(Q, .9, (225, 250, 250), 350, 1150); oxi(); k0 - .1 < t and Q.count(f"{int(165 * k)} JAHRE", 540, 320, 160, k0 - .1, None, "gold"); Q.word("BIS ZUM GEBURTSTAG", 540, 310, 98, h("Bis") - .05, h[1] - .1, "cream", .012, "pop"); Q.tag("Immer noch leer!", wx - 40, 1112, 58, "rot", k1 + .55, None, rot=-2); ruhig(P); nachhall(P)

    G = "gross_links"
    return dict(
        mood="playful", counter="FAKT", theme=dict(hook="space", wind="np_sturm", math="cold", eye="deep", year="teal", triton="deep", blau="space", diamonds="np_blass", end="np_blass"), trans=dict(wind="left", math="right", eye="left", year="right", triton="left", blau="right", diamonds="left", end="left"),
        scenes=dict(hook=hook, wind=wind, math=math_, eye=eye, year=year, triton=triton, blau=blau, diamonds=diamonds, end=end),
        cam=[(0, (0, 0, 1.0))], shake=[(WEG, 14), (MT("Treffer"), 12), (TR("zerreissen"), 16), (DI("Diamanten"), 10)], blur=[], warp=[(.05, .5)], flash=[(MT("Treffer"), .25), (DI("Diamanten") - .05, .25)],
        # Oxi: (zeit, platz, pose, gesicht, dict(zu=(x, y), huepf=True)); seine eigenen Saetze kommen von selbst gross ins Bild
        oxi=oxi_plan(V, [(0, (540, 1180, .62), "hold", "joy", dict(zu=(540, 300))), (HK("Kostbares"), None, "hold", "wow", dict(zu=(700, 300), huepf=True)), (HK[1] - .1, (170, 1165, .50), "side", "happy", dict(zu=(560, 760))), (HK("Kriegt"), None, "shrug", "think", dict(zu=(560, 700))),
                         (WI.a, "links", "side", "wow", dict(zu=(540, 700))), (WI("Stunde"), None, "shock", "wow", dict(zu=(540, 330))), (WI[1], "klein_links", "side", "happy", dict(zu=(700, 860))), (WI("Passagierjet"), None, "hips", "wow", dict(zu=(860, 860), huepf=True)),
                         (WI[2] - .15, (390, 1185, .80), "fly", "wow", dict(zu=(860, 420), legs="fly", fl=1., roll=14)), (WI("Eimer"), None, "side", "sad", dict(zu=(860, 420), legs="fly", fl=1., roll=8)),
                         (MT.a, "klein_links", "think", "think", dict(zu=(760, 480))), (MT("berechnet"), None, "point", "wow", dict(zu=(860, 440))), (MT("Teleskop") - .2, (880, 1165, .50), "sideL", "happy", dict(zu=(820, 505))), (MT("gefunden"), None, "up", "joy", dict(zu=(820, 505), huepf=True)), (MT[1] - .05, (540, 1165, .44), "think", "happy", dict(zu=(540, 500))), (MT("schaute"), None, "point", "wow", dict(zu=(620, 330))), (MT("Treffer") - .1, "links", "point", "joy", dict(zu=(560, 700), huepf=True)),
                         (EY.a, "links", "point", "happy", dict(zu=(400, 480))), (EY("nicht"), None, "shrug", "think", dict(zu=(690, 720))), (EY[1] - .1, (850, 1175, .54), "sideL", "think", dict(zu=(320, 900))), (EY("Eimer"), None, "point", "sad", dict(zu=(760, 640))),
                         (YE.a, (975, 1130, .40), "shrug", "wow", dict(zu=(500, 900))), (YE("Erdjahre"), None, "shock", "wow", dict(zu=(500, 330), huepf=True)), (YE[1] - .1, (130, 1175, .40), "side", "think", dict(zu=(540, 760))), (YE("Das"), None, "wave", "joy", dict(zu=(540, 1000))), (YE[2] - .15, (285, 1185, .78), "shock", "wow", dict(zu=(770, 850))), (YE("nie"), None, "sad", "sad", dict(zu=(770, 900))),
                         (TR.a, "rechts", "sideL", "think", dict(zu=(540, 740))), (TR("falsche"), None, "shock", "wow", dict(zu=(400, 800))), (TR[1] - .1, (170, 1175, .54), "up", "joy", dict(zu=(590, 560), huepf=True)), (TR("Eimer"), None, "side", "joy", dict(zu=(590, 520))), (TR[2] - .05, (150, 1165, .48), "hug", "sad", dict(zu=(540, 740))), (TR("zerreissen"), None, "shock", "wow", dict(zu=(540, 760), huepf=True)),
                         (BU.a, (190, 1175, .46), "point", "think", dict(zu=(415, 700))), (BU("nachbearbeitet"), (735, 1175, .44), "side", "wow", dict(zu=(915, 480))), (BU("Wahrheit"), None, "point", "think", dict(zu=(915, 660))), (BU("blass"), None, "thumbs", "joy", dict(zu=(415, 690), huepf=True)),
                         (DI.a, "rechts", "sideL", "think", dict(zu=(690, 640))), (DI("tief"), (900, 1175, .46), "think", "wow", dict(zu=(540, 740))), (DI("Diamanten"), None, "up", "love", dict(zu=(540, 600), huepf=True)), (DI[1] - .16, (330, 1190, .76), "talk", "joy", dict(zu=(770, 760), huepf=True)), (DI("runter"), None, "side", "joy", dict(zu=(770, 760))), (DI[2] - .1, "klein_links", "point", "wow", dict(zu=(540, 700))), (DI("Peking"), None, "shock", "wow", dict(zu=(700, 640))),
                         (EN.a, (330, 1190, .80), "hips", "joy", dict(zu=(760, 700), huepf=True)), (EN("Bis"), None, "thumbs", "joy", dict(zu=(540, 640))), (EN[1] - .05, (300, 1185, .72), "down", "happy", dict(zu=(760, 800))), (EN("Jahre"), None, "shrug", "meh", dict(zu=(760, 900)))],
                     hops=[], spins=[], props=[["eimer", -1, HK[1] - .02], ["eimer", WI.a - .25, WEG], ["eimer", TR[2] - .3, DI[1] - .12], ["partyhut", YE[2] - .5, YE.z - .1], ["partyhut", EN.a - .1, T + 1], ["bart", EN("165") + .1, T + 1]]),
        sfx=ton("neptun-3d", dazu=[(.02, "whoosh", .30), (WEG, "whoosh", .5)]))
