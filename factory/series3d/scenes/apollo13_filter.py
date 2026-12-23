"""apollo13-filter: wahre Geschichte im 3D-Look, 23.12.2026.
Zum Wiederverwenden: mol() = CO2-Teilchen, schwarm(), messer() (CO2-Anzeige), schnitt() (Filter im Schnitt mit Luftstrom), funk(), himmel()."""
import math, cv2, numpy as np, bausteine, ablaeufe
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop
sn, cs, pi = math.sin, math.cos, math.pi
RT, GR, BL_ = (255, 70, 70), (90, 255, 170), (120, 200, 255)

def mol(P, x, y, s=.28, i=0, a=1., sh=.2):
    if a > .02 and s > .01: P.p("co2", x, y, s, None, rot=26 * sn(P.t * 1.3 + i * 1.7), a=a, sh=sh, frame=int(P.t * 18 + i * 7) % 40)
def schwarm(P, n, x0, x1, y0, y1, seed=1, s=.26, k=1.):
    """n CO2-Teilchen treiben durch den Raum; k = 0..1 wie viele davon schon da sind"""
    r = np.random.default_rng(seed)
    for i in range(n):
        q = cl(k * n - i); x, y, p, z = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(0, 6.28), r.uniform(.7, 1.25)
        if q > 0: mol(P, x + 34 * sn(P.t * .8 + p), y + 30 * cs(P.t * .7 + p * 2), s * z * back(q, 1.6), i)
def messer(P, x, y, s, v, t0=None, t1=None):
    P.p("co2_anzeige", x, y, s, t0, t1); (t0 is None or P.t > t0 + .10) and P.p("co2_zeiger", x, y, s, None, t1, rot=lerp(-105, 105, v) + 1.6 * sn(P.t * 13) * (v > .4), sh=.25)
def funk(P, x, y, x2, y2, n=5, col=(255, 214, 130), a=1., tempo=.8):
    for i in range(n):
        u = (P.t * tempo + i / n) % 1; X, Y = lerp(x, x2, u), lerp(y, y2, u); w = math.atan2(y2 - y, x2 - x); R = 30 + 62 * u; P.trail([(X + R * cs(w + b), Y + R * sn(w + b)) for b in np.linspace(-.7, .7, 12)], col, 11, sn(pi * u) * .9 * a)
def himmel(P, oben=(60, 140, 220), unten=(205, 232, 250)):
    x0, y0, _ = P.xy(-60, -40); x1, y1, _ = P.xy(1140, 1980); H, W = P.img.shape[:2]; a, b, c, d = max(0, int(x0)), min(W, int(x1)), max(0, int(y0)), min(H, int(y1))
    if b > a and d > c: g = np.linspace(0, 1, H)[:, None] ** .8; P.img[c:d, a:b] = (np.array(oben[::-1]) * (1 - g) + np.array(unten[::-1]) * g)[c:d, None].astype(np.uint8)
def dunkel(P, k): P.img[:] = (P.img * (1 - k)).astype(np.uint8)
def kabine(P, x=540, y=850, s=1.36, k=.34):
    X, Y, z = P.xy(x, y); S3.blit(P.img, prop("wall")["spr"][0], X, Y, s * z, 0, 1., tint=(1 - k,) * 3); X, Y, z = P.xy(x, y + 151 * s)     # abgedunkelte Kabinenwand; Schraube deckt die Kreuzung der Streben
    [cv2.circle(P.img, (int((X - d) * 8), int((Y - d) * 8)), int(r * z * 8), tuple(c * (1 - k) for c in col), -1, cv2.LINE_AA, 3) for d, r, col in ((0, 15, (120, 96, 88)), (3, 9, (170, 146, 134)))]
def linie(P, W_, th, rgb): q = np.array([[P.xy(x, y)[0] * 8, P.xy(x, y)[1] * 8] for x, y in W_], np.int32); cv2.polylines(P.img, [q], False, rgb[::-1], max(1, int(th * P.cam[2])), cv2.LINE_AA, 3)
def schnitt(P, cx, cy, s, zu=0., k=1., t0=0.):
    """eckiger Filter im Schnitt mit Luftstrom von unten nach oben. zu = 0: Loch offen, die Mitte stroemt ungefiltert durch; 1: Loch zu, alles geht durch den Filterstoff"""
    e = 300 * s; X = lambda x: cx + x * e; Y = lambda z: cy - z * e; t = P.t; P.halo(cx, cy, 660 * s, (90, 170, 255), .4); P.p("filter_schnitt", cx, cy, s, None, sh=.4)
    for i in range(14):       # Mitte: rot hinein, rot hinaus
        u = (t * .62 + i / 14) % 1; a = k * (1 - zu) * ss(0, .08, u) * (1 - ss(.93, 1, u)); z = lerp(-1.95, 1.75, u); x = .11 * sn(i * 2.3 + t * 2) + (.75 * sn(i * 1.9)) * ss(-1.15, -1.95, z) + .55 * sn(i * 2.9) * ss(1.1, 1.75, z); mol(P, X(x), Y(z), .30 * s / .9, i, a)
    for i in range(16):       # Seiten: wird unterwegs geschluckt, sauber wieder heraus
        n = int(4 + 12 * zu)
        if i >= n: break
        q = 1 if i % 2 else -1; u = (t * .50 + i / n * 1.0) % 1; z = lerp(-1.95, 1.75, u); x = q * (.76 + .22 * sn(i * 2.1)); w = ss(-1.15, -1.95, z); x = lerp(x, .8 * sn(i * 1.9), w * .8); g = ss(-.85, -.15, z); mol(P, X(x), Y(z), .30 * s / .9 * (1 - .5 * g), i + 30, k * ss(0, .08, u) * (1 - g))
        if g > .02: P.halo(X(x), Y(z), 60 * s, GR, .8 * k * g * (1 - ss(.25, .7, z))); z > .1 and P.halo(X(x), Y(z), 44 * s, (200, 240, 255), .95 * k * ss(.1, .6, z) * (1 - ss(.9, 1, u)))
    return X, Y

def direct(V):
    Z = worte(V); T = V.dur
    CREW = ("fred", "jim", "jack")

    # ------------------------------------------------ Hook: drei in der Kabine, CO2 wird dichter, dann faellt die Socke
    def hook(P, t, oxi):
        h = Z["hook"]; un, ti, so = h("Und"), h("Tipp"), h("eine") - .05; kabine(P)
        q = ss(un, un + .5, t); sh = t > so + .30
        P.halo(540, 700, 620, (255, 90, 80), .16 + .10 * sn(t * 5)); schwarm(P, 22, 60, 1020, 380, 1120, 4, .25, .22 + .78 * ss(0, h("ersticken") + .4, t))
        for i, w in enumerate(CREW):
            x = (205, 540, 875)[i]; po = (("fred_sad", "jim_sad", "jack_shock") if not sh else ("fred_float", "jim_shock", "jack_shock"))[i]; y = (740, 700, 770)[i] + 14 * sn(t * 1.6 + i * 2); P.p(po, x, lerp(y, (1000, 1015, 1000)[i], q), lerp(1.12, .76, q), None, rot=4 * sn(t * 1.1 + i * 2), phase=i * .4, sh=.35)
        schwarm(P, 9, 60, 1020, 930, 1140, 9, .25, .3 + .7 * ss(0, h("ersticken") + .4, t))
        P.word("APOLLO 13", 540, 262, 170, -.60, h("drohen") + .25, "cream", .03, shine=.5); P.word("ERSTICKEN?", 540, 262, 158, h("ersticken") - .12, un + .05, "rot", .02, "pop")
        if t > un: funk(P, 540, -40, 540, 330, 5, a=ss(un, un + .3, t) * (1 - ss(so + 2.0, so + 2.3, t))); P.tag("Tipp aus Houston", 540, 235, 66, "blau", h("Houstons") - .1, None)
        if t > so: P.strahlen(540, 565, 640, (255, 190, 110), 14, .45 * ss(so + .1, so + .4, t), 16); P.p("gedankenwolke", 540, 565 + 6 * sn(t * 2.2), .70, so - .02, None, sh=.35); P.p("socke_gross", 540, 560 + 8 * sn(t * 3), .60, so, None, rot=7 * sn(t * 2.6), inn="drop", sh=.4); P.burst(540, 620, so + .32, 40, "spark", 620, .9, 3)
        oxi()

    # ------------------------------------------------ Ort: Flug zum Mond, Knall, Flucht in die Faehre, zu klein
    def ort_(P, t, oxi):
        h = Z["ort"]; ex, mo, st = h("explodiert") + .10, h("Mond"), h("Sauerstofftank"); w2, fa, ge, lt, tg = h[1], h("Mondfähre"), h("Gebaut"), h("Leute"), h("Tage")
        Q = P.teil(h.a, w2 - .12, None, "links")
        if Q:
            Q.planet("earth", 960, 1030, 250, lon=-60 + t * 2, lat=20, sun=(-40, 26), glow=(110, 170, 255)); Q.planet("moon", 140, 455, 98, lon=0, sun=(-40, 26), glow=(200, 205, 230))
            W_ = [(lerp(800, 215, u), lerp(900, 520, u) - 130 * sn(pi * u)) for u in np.linspace(0, 1, 26)]; [Q.halo(x, y, 17, (255, 226, 160), .8) for j, (x, y) in enumerate(W_) if j / 26 < eout((t - h.a - .3) / 1.6)]
            e = t - ex; f = eout((t - h.a) / 3.4, 2); x, y = lerp(1180, 580, f) + (10 * sn(e * 60) * math.exp(-e * 4) if e > 0 else 0), lerp(960, 700, f); ro = 11 + (16 * (1 - math.exp(-e * 1.4)) if e > 0 else 1.5 * sn(t * 2)); s = .84
            r = math.radians(ro); px, py = x + 200 * s * cs(r), y + 200 * s * sn(r)
            if e > 0: [Q.halo(px + (60 + 330 * u) * cs(1.2 + .5 * sn(i * 2.4)) , py + (30 + 330 * u) * sn(1.2 + .5 * sn(i * 2.4)), 60 + 130 * u, (190, 215, 255), .55 * (1 - u) * min(1, e * 4)) for i in range(12) for u in [(e * .7 + i / 12) % 1]]
            Q.p("a13_stapel" if e < 0 else "a13_stapel_defekt", x, y, s, None, rot=ro, sh=.35)
            if e > 0:
                Q.halo(px, py, 520, (255, 200, 120), 1.3 * math.exp(-e * 5)); Q.halo(px, py, 90, (255, 130, 60), .7 + .3 * sn(t * 17)); Q.burst(px, py, ex, 60, "spark", 800, 1.1, 7, g=0); Q.burst(px, py, ex + .06, 40, "spark", 480, 1.4, 9, col=((255, 235, 210), (120, 190, 255)), g=0); Q.word("KNALL!", 540, 262, 210, ex - .05, st - .35, "rot", .02, "pop")
            Q.word("APRIL 1970", 540, 262, 150, h("April") - .1, ex - .35, "gold", .03); Q.tag("Mond", 140, 600, 46, "grau", mo - .15, ex); Q.tag("Sauerstofftank", 690, 262, 56, "rot", st - .12, None); t > st and Q.pfeil(720, 330, px + 10, py - 70, 22, (80, 190, 255), 1., st)
        Q = P.teil(w2 - .12, ge - .14, "zoom", "links")
        if Q:
            c = 660; Q.p("wall", 540, c + 60, .62, None, sh=0); Q.halo(540, c, 330, (255, 220, 160), .35); ziel = ((400, c + 60), (540, c + 105), (680, c + 60)); vorn = []
            for i, w in enumerate(CREW):
                u = cl((t - w2 - .10 - .36 * i) / .75); k = u * u * (3 - 2 * u); x0, y0 = ((170, 1430), (540, 1480), (800, 1430))[i]; x, y = lerp(x0, ziel[i][0], k), lerp(y0, ziel[i][1], k) - 90 * sn(pi * k); a = (f"{w}_float" if u < 1 else ("fred_cheer", "jim_float", "jack_float")[i], x, y + 6 * sn(t * 2 + i), lerp(1.15, .46, k), 14 * sn(pi * k) * (1 - i)); (vorn if k < .74 else [Q.p(a[0], a[1], a[2], a[3], None, rot=a[4], sh=.25)]).append(a)
            Q.p("fensterwand_rund", 540, 960, 1.03, None, sh=0); [Q.p(a[0], a[1], a[2], a[3], None, rot=a[4], sh=.35) for a in vorn]; Q.word("MONDFÄHRE", 540, 262, 146, fa - .1, None, "gold", .02); t < fa + .2 and Q.wind(300, 1200, 8, 1500, .2)
        Q = P.teil(ge - .14, None, "rechts")
        if Q:
            z3 = tg + .10; r = 6 * sn(t * 55) * math.exp(-max(0, t - z3) * 5) * (t > z3); Q.halo(540, 500, 460, (255, 200, 120), .4); Q.p("lander", 540 + r, 520 + 6 * sn(t * 2), .80, None, sh=.4)
            Q.p("jim_float", 290, 890, .62, lt - .35, None, inn="drop"); Q.p("fred_float", 440, 890, .62, lt - .15, None, inn="drop", phase=.5); Q.tag("2 Leute", 385, 1090, 56, "gruen", lt - .1, z3 - .1); Q.tag("2 Tage", 810, 1090, 56, "gruen", tg - .15, z3 - .1)
            Q.p("uhr", 810, 905, .52, h("zwei", 2) - .15, None, inn="drop"); Q.p("jack_shock", 590, 900, .62, z3 - .30, None, inn="drop"); Q.tag("3 Leute!", 400, 1090, 60, "rot", z3, None); Q.tag("fast 4 Tage!", 800, 1090, 60, "rot", z3 + .12, None); Q.tag("gebaut für", 540, 270, 58, "blau", ge, z3 - .1); Q.tag("jetzt aber:", 540, 270, 58, "rot", z3, None)
        oxi()

    # ------------------------------------------------ Luft: Sauerstoff reicht, der eigene Atem ist das Problem, Filter wird voll
    def luft(P, t, oxi):
        h = Z["luft"]; re, gf, at, ko, w2, fi, do, vo = h("reicht"), h("Gefährlich"), h("ausatmen"), h("Kohlendioxid"), h[1], h("fischen"), h("Doch"), h("voll")
        Q = P.teil(h.a, gf - .12, None, "links")
        if Q:
            Q.halo(540, 700, 520, (90, 180, 255), .5); [Q.p("sauerstoff", x, y, s, h.a + d, None, inn="drop", phase=d) for x, y, s, d in ((240, 760, .95, .22), (840, 760, .95, .34), (540, 720, 1.30, .06))]; Q.word("SAUERSTOFF", 540, 262, 140, h("Sauerstoff") - .1, None, "eis", .02); Q.stempel("REICHT!", 540, 850, re - .05, None, "gruen", 110, -9); Q.burst(540, 840, re, 22, "confetti", 480, .9, 4)
        Q = P.teil(gf - .12, w2 - .12, "rechts", "links")
        if Q:
            kabine(Q, k=.42); x, y = 280, 850; at0 = at - .55; k = .5 + .5 * sn((t - at0) * 2 * pi / 1.25 - pi / 2); mx, my = x + 92, y - 112
            Q.halo(x, y - 60, 460, (255, 200, 150), .3); Q.p("jack_talk", x, y + 5 * sn(t * 2), 1.36, None, sh=.4, rot=3 * sn(t * 1.4)); Q.word("GEFAHR", 540, 262, 170, gf - .05, ko - .15, "rot", .025)
            for i in range(26):
                b = at0 + .10 * i; u = (t - b) / 1.5
                if u > 0: q = 1 - math.exp(-2.2 * u); w = -.55 + 1.0 * ((i * .618) % 1); d = 640 + 80 * sn(i * 2.1); mol(Q, mx + d * q * cs(w) + 12 * sn(t * 2 + i), my + d * q * sn(w) * .95 + 16 * cs(t * 1.7 + i), .10 + .22 * min(1, q * 1.5), i)
            Q.word("CO2", 540, 262, 210, ko - .1, None, "rot", .04, "pop"); messer(Q, 690, 1010, .42, track([(0, (.25,)), (ko, (.72,), 1.6)], t)[0], at - .2)
        Q = P.teil(w2 - .12, None, "rechts")
        if Q:
            v = ss(do - .5, vo + .05, t); cx, cy, s = 540, 850, 1.0; sc = 1 - ss(vo - .15, vo + .1, t); wk = 5 * sn(t * 50) * ss(do, vo, t); Q.halo(cx, cy - 40, 560, (lerp(80, 255, v), lerp(220, 80, v), lerp(170, 70, v)), .45)
            tl = 22
            for i in range(tl):       # Teilchen kreisen in die Oeffnung hinein; ist der Filter voll, prallen sie ab
                u = (t * .55 + i / tl) % 1; b = i * 2.4 + 5.2 * u; R = 520 * (1 - u) ** .8; X, Y = cx + R * cs(b), cy - 255 - 330 * (1 - u) ** 1.2 + R * .30 * sn(b); mol(Q, X, Y, .27 * (1 - .55 * u), i, ss(0, .1, u) * (1 - ss(.9, 1, u)) * ss(fi - .7, fi - .2, t) * sc)
            Q.p("filter_saugt", cx + wk, cy, s, w2 - .05, None, inn="drop", frame=int(38 * v), sh=.4)
            if t > vo - .1: schwarm(Q, 26, 90, 990, 330, 700, 8, .27, ss(vo - .1, vo + .35, t)); Q.stempel("VOLL!", cx, cy + 10, vo - .02, None, "rot", 150, -10); Q.burst(cx, cy - 230, vo, 30, "spark", 560, .8, 5)
            Q.tag("Filter der Mondfähre", 540, 262, 58, "blau", fi - .5, None)
        oxi()

    # ------------------------------------------------ Eckig gegen rund
    def eckig(P, t, oxi):
        h = Z["eckig"]; ne, li, fr, ab, ek, ru, oe, wi, sp, ox = h("nebenan"), h("liegen"), h("frische"), h("Aber"), h("eckige"), h("runde"), h("Öffnungen"), h("Wie"), h("Steckspiel"), h[1]
        Q = P.teil(h.a, ab - .12, None, "links")
        if Q:
            z = 1 + .05 * (t - h.a); Q.halo(560, 560, 560, (190, 150, 255), .4); Q.p("a13_stapel_defekt", 560, 560 + 8 * sn(t * 1.7), 1.0 * z, None, sh=.4); Q.tag("Mondfähre", 230, 330, 48, "grau", h.a + .05, None); Q.tag("Raumschiff", 700, 330, 54, "orange", h("Raumschiff") - .1, None); t > ne - .2 and Q.pfeil(330, 760, 545, 700, 24, (80, 200, 255), 1., ne - .2)
            for i in range(3): d = li - .30 + .20 * i; Q.halo(340 + 260 * i, 985, 190, GR, .5 * ss(d, d + .3, t)); Q.p("filter_eckig", 340 + 260 * i, 985 + 6 * sn(t * 2.4 + i), .56, d + .15, None, inn="pop", phase=i * .3)
            Q.burst(540, 960, fr + .1, 18, "star", 420, .9, 4, size=.6)
        Q = P.teil(ab - .12, wi - .12, "rechts", "links")
        if Q:
            Q.p("anschluss_rund", 780, 720, 1.0, None, sh=.4, frame=30); H1, H2 = ek + .18, oe + .02
            x = track([(0, (170,)), (H1, (440,), .34, "in"), (H1 + .42, (262,), .40, "out"), (H2, (440,), .34, "in"), (H2 + .55, (262,), .5, "out")], t)[0]; r = sum(9 * math.exp(-(t - q) * 5) * sn((t - q) * 30) for q in (H1, H2) if t > q); Q.halo(x, 720, 380, GR, .35); Q.p("filter_eckig", x, 720, .96, None, rot=r, sh=.4, frame=8)
            [Q.burst(600, 720, q, 30, "spark", 520, .7, int(q * 7) % 90) for q in (H1, H2)]; Q.word("ECKIG", 285, 330, 118, ek - .1, None, "gruen", .02, maxw=430); Q.word("RUND", 795, 330, 118, ru - .1, None, "blau", .02, maxw=430)
            if t > ru: q = eout((t - ru) / .5); X, Y, z = Q.xy(780, 720); cv2.ellipse(Q.img, (int(X * 8), int(Y * 8)), (int(172 * z * 8), int(172 * z * 8)), 0, -90, -90 + 360 * q, (255, 190, 70), 14, cv2.LINE_AA, 3)
        Q = P.teil(wi - .12, None, "rechts")
        if Q:
            b = ss(ox - .30, ox + .05, t); X, Y, s = lerp(540, 660, b), lerp(720, 660, b), lerp(1.0, .84, b); s0 = sp + .02; Q.halo(X, Y, 560, (255, 190, 110), .45); d = (t - s0) / .46; e = d % 1; n = int(d) if t > s0 else -1; w = 7 * sn(e * 26) * math.exp(-e * 5) * (t > s0); Q.p("steckspiel", X + w, Y, s, wi - .1, None, inn="drop", sh=.4)
            u = abs(sn(pi * d)) if t > s0 else cl((s0 - t) / .5); u = min(1, u); Q.p("holzwuerfel", X + lerp(330, 170, b) * u * s + w, Y - 30 * s - lerp(240, 120, b) * u * s, (.88 + .34 * u) * s, wi + .02, None, rot=24 * u, sh=.5, frame=(n * 9 + 9) % 60)
            [Q.burst(X, Y - 20, s0 + .46 * i, 18, "spark", 430, .5, 30 + i) for i in range(max(0, n - 1), n + 1)]; Q.tag("Steckspiel", 540, 262, 62, "orange", wi, ox - .1); Q.word("PASST NICHT", 540, 262, 140, ox + .15, None, "rot", .02, "pop")
        oxi()

    # ------------------------------------------------ Houston: nur Bordmaterial, Anleitung per Funk
    def houston(P, t, oxi):
        h = Z["houston"]; tu, wa, bo, un, fu, an, ho = h("tüftelt"), h("was"), h("Bord"), h("Und"), h("funkt"), h("Bastelanleitung"), h("hoch")
        Q = P.teil(h.a, un - .12, None, "links")
        if Q:
            Q.halo(540, 620, 620, (255, 220, 160), .40); [Q.p(n, x, 985 + 4 * sn(t * 2 + i), .98, h.a + d, None, anchor="foot", inn="drop", phase=i * .3, sh=.3) for i, (n, x, d) in enumerate((("ingenieur_think", 290, .10), ("forscher_think", 580, .22), ("ingenieurin_hold", 870, .16)))]
            Q.p("basteltisch", 585, 985, .95, None, sh=.4, frame=15); Q.word("HOUSTON", 540, 262, 180, h("Houston") - .1, wa - .3, "cream", .025)
            for i, x in enumerate((302, 490, 525, 670, 880)):
                a = wa - .1 + .13 * i
                if t > a: Q.halo(x, 880, 130, (255, 240, 170), .9 * math.exp(-(t - a) * 2.2)); Q.burst(x, 850, a, 8, "star", 170, .6, 20 + i, size=.42)
            Q.p("werkzeugkasten", 835, 395, .50, wa - .42, None, rot=5 * sn(t * 3)); t > bo - .15 and Q.strike(835, 400, 300, -32, bo - .15); Q.tag("nur Bordmaterial", 420, 262, 62, "gruen", wa - .15, None)
        Q = P.teil(un - .12, None, "unten")
        if Q:
            Q.planet("earth", 420, 1560, 640, lon=-95, lat=22, sun=(-30, 34), glow=(110, 170, 255)); Q.p("dish", 215, 930, .78, None, sh=.4, frame=10); sx, sy = 770, 470; Q.halo(sx, sy, 330, (150, 180, 255), .4); Q.p("a13_stapel_defekt", sx, sy + 8 * sn(t * 1.8), .56, None, rot=-6, sh=.35)
            funk(Q, 300, 800, sx - 130, sy + 110, 6, a=ss(fu - .3, fu, t))
            for i in range(3):
                b = fu - .02 + .36 * i; u = cl((t - b) / 1.0); k = u * u * (3 - 2 * u)
                if t > b and u < 1: Q.p(f"blatt_{i + 1}", lerp(290, sx - 90, k), lerp(800, sy + 40, k) - 170 * sn(pi * k), .62 * sn(pi * min(.93, max(.10, u))) ** .55, None, rot=18 * sn(u * 7), sh=.35)
                u >= 1 and Q.burst(sx - 60, sy + 20, b + 1., 14, "star", 260, .7, 5 + i, size=.5)
            Q.word("BASTELANLEITUNG", 540, 250, 108, an - .1, None, "gold", .015); t > ho and Q.burst(sx, sy, ho + .05, 24, "confetti", 480, .9, 8)
        oxi()

    # ------------------------------------------------ Bauen: vier Teile, ein Kasten
    def bauen(P, t, oxi):
        h = Z["bauen"]; W4 = (h("Plastiksack"), h("Karton"), h("Schlauch"), h("graues")); f = track([(0, (0,)), (W4[0] + .42, (14,), .5), (W4[1] + .58, (24,), .5), (W4[2] + .56, (40,), .55), (h("Klebeband") - .10, (58,), .85)], t)[0]; cx, cy, s = 540, 800, .92; w4 = h("Klebeband") + .75
        P.halo(cx, cy, 640, (255, 200, 120), .45); t > w4 and P.strahlen(cx, cy, 620, (255, 210, 130), 14, .45 * ss(w4, w4 + .2, t), 14); P.p("bastelbau", cx, cy + 5 * sn(t * 2), s, None, frame=2 * int(round(f / 2)), sh=.4)
        for i, (nm, tx, sz, st) in enumerate((("plastiksack", "PLASTIKSACK", 1.05, "eis"), ("checkkarte", "KARTON", .90, "gold"), ("anzugschlauch", "SCHLAUCH", .95, "rot"), ("klebeband", "KLEBEBAND", .90, "weiss"))):
            a = W4[i] - .15; b = (W4[0] + .32, W4[1] + .48, W4[2] + .48, h("Klebeband") - .05)[i]; k = cl((t - b) / .34); q = 1 if i % 2 else -1
            if a < t and k < 1 and i < 3: P.halo(cx + q * 230 * (1 - k), 560, 300, (255, 240, 200), .5 * (1 - k)); P.p(nm, cx + q * 230 * (1 - k), lerp(540, 700, k), sz * (1 - .75 * k), a, None, inn="pop", rot=q * 8 * (1 - k), sh=.4)
            if i == 3 and a < t < w4 + .1:       # Rolle saust um den Kasten
                g = ss(b - .1, w4, t); wi = g * 4 * pi + .4; vo = sn(wi) > -.2; X, Y = cx - 30 + 440 * cs(wi), cy + 60 - 150 * g + 90 * sn(wi); P.trail([(cx - 30 + 440 * cs(wi - .12 * j), cy + 60 - 150 * g + 90 * sn(wi - .12 * j)) for j in range(9, -1, -1)], (235, 215, 205), 26, .5 * (g > .02)); P.p(nm, X, Y, .55 if vo else .42, a, w4 - .08, inn="pop", rot=t * 220 % 360, sh=.4)
            P.word(tx, 540, 262, 146, a + .03, (W4[i + 1] - .22) if i < 3 else None, st, .018)
        P.burst(cx, cy - 80, w4, 40, "confetti", 700, 1.1, 6); oxi()

    # ------------------------------------------------ Loch: Boden zeigen, Schnitt mit Luftstrom, Idee Socke
    def loch(P, t, oxi):
        h = Z["loch"]; un, lo, da, sr, uf, vb, w2, ti, sk, rs = h("unten"), h("Loch"), h("Da"), h("strömt"), h("ungefiltert"), h("vorbei"), h[1], h("Tipp"), h("Socke"), h("reinstopfen")
        Q = P.teil(h.a, sr - .10, None, "links")
        if Q:
            k = ss(un - .10, lo - .55, t); f = 38 * k; z = track([(0, (.98,)), (lo - .1, (1.12,), .6)], t)[0]; cy = 760; Q.halo(540, cy, 600, (150, 150, 255), .45); Q.p("filter_loch", 540, cy, z, None, frame=2 * int(round(f / 2)), sh=.4); g = ss(lo - .15, lo + .05, t)
            if g > 0: Q.halo(530, cy + 20, 330, (255, 120, 60), .30 * g * (.7 + .3 * sn(t * 11))); Q.word("EIN LOCH!", 540, 262, 170, lo - .22, None, "rot", .02, "pop"); [Q.pfeil(x, y, x2, y2, 26, (80, 200, 255), 1., lo - .05) for x, y, x2, y2 in ((190, 430, 440, 690), (900, 1110, 655, 880))]
            Q.tag("unten", 540, 262, 62, "blau", un - .1, lo - .50)
        Q = P.teil(sr - .10, None, "zoom")
        if Q:
            zu = ss(rs + .10, rs + .55, t); cx, cy, s = track([(0, (540, 730, .90)), (w2 - .1, (540, 675, .80), .5)], t); X, Y = schnitt(Q, cx, cy, s, zu, ss(sr - .3, sr + .2, t)); Q.tag("Filterstoff", cx - 300, cy - 20, 44, "gruen", sr + .2, uf - .1, rot=-90 * 0)
            if uf - .1 < t < w2 - .05: Q.word("UNGEFILTERT", 540, 250, 138, uf - .1, w2 - .30, "rot", .015); Q.pfeil(cx, Y(-1.35), cx, Y(1.2), 28, (80, 90, 255), .85, uf)
            if t > w2 - .1:
                Q.tag("Idee aus Houston", 540, 250, 64, "blau", ti - .3, None); u = eout((t - ti - .10) / .5); k = ss(rs - .12, rs + .22, t); sx, sy = lerp(lerp(1300, 770, u), cx, k), lerp(1010, Y(-1.02), k)
                Q.halo(sx, sy, 230, (120, 180, 255), .65 * u); k < .8 and t > ti + .1 and Q.p("socke_gross", sx, sy, lerp(.50, .12, k), None, rot=-20 + 30 * k + 8 * sn(t * 4) * (1 - k), sh=.35); k >= .8 and Q.p("socke_pfropf", cx, Y(-1.0), .52 * s * (1 + .25 * math.exp(-max(0, t - rs - .2) * 7)), None, sh=.35, frame=5); Q.burst(cx, Y(-1.0), rs + .20, 24, "spark", 420, .7, 7)
        oxi()

    # ------------------------------------------------ Test: Schalter um, CO2 faellt, alle drei zurueck
    def test(P, t, oxi):
        h = Z["test"]; sc, um, ko, fl, nu, w2, dr, le, ha = h("schalten"), h("um"), h("Kohlendioxid"), h("fällt"), h("null"), h[1], h("drei"), h("lebend"), h("Hause"); nh = h("nach")
        Q = P.teil(h.a, w2 - .12, None, "links")
        if Q:
            kabine(Q, k=.42); on = ss(um - .1, um + .2, t); v = track([(0, (.74,)), (fl - .15, (.05,), .80)], t)[0]; weg_ = cl((v - .04) / .66); bx, by = 330, 790
            Q.halo(bx, by, 480, GR if on > .5 else (255, 150, 120), .25 + .35 * on); r = np.random.default_rng(6)
            for i in range(34):      # Teilchen aus der ganzen Kabine werden in den Kasten gesaugt
                x0, y0, p = r.uniform(60, 1020), r.uniform(330, 1120), r.uniform(0, 6.28); ab_ = um + .1 + i * (nu + .1 - um) / 34; u = cl((t - ab_) / .75); k = u ** 2.2; b = 2.4 * k; dx, dy = (x0 + 26 * sn(t * .9 + p) - bx) * (1 - k), (y0 + 24 * cs(t * .8 + p) - by - 60) * (1 - k); mol(Q, bx + dx * cs(b) - dy * sn(b), by + 60 + dx * sn(b) + dy * cs(b), .26 * (1 - .6 * k), i, 1 - ss(.86, 1, u)); 0 < u < 1 and u > .85 and Q.halo(bx, by + 60, 170, GR, .5)
            Q.p("bastelbau", bx, by + 4 * sn(t * 40) * on * .5, .74, None, frame=58, sh=.4); ks = 1 + .1 * math.exp(-max(0, t - nu) * 6) * (t > nu); messer(Q, 790, 690, .78 * ks, v); Q.tag("EIN", bx, 480, 66, "gruen", um - .08, None); Q.burst(bx, 500, um, 20, "spark", 380, .7, 3); Q.word("FAST NULL!", 540, 262, 160, h("fast") - .12, None, "gruen", .02, "pop"); Q.burst(790, 690, nu + .05, 36, "confetti", 560, 1., 5)
            Q.tag("CO2 sinkt", 540, 262, 62, "blau", ko - .1, h("fast") - .42); [Q.p(n, x, 1165 - 0, .56, h("fast") - .05 + .1 * i, None, anchor="foot", inn="drop") for i, (n, x) in enumerate((("jack_cheer", 640), ("jim_cheer", 780), ("fred_cheer", 920)))]
        Q = P.teil(w2 - .12, None, "oben")
        if Q:
            himmel(Q); [Q.p("wolke", (x + 26 * t) % 1300 - 110, y, s, None, sh=.12, a=.95) for x, y, s in ((150, 470, .62), (820, 380, .75), (1150, 640, .5))]; Q.p("meerboden", 540, 1345, 1.10, None, sh=0); lnd = le + .02; q = cl((t - w2 + .35) / (lnd - w2 + .35)); e = t - lnd; ys = lerp(400, 700, q ** .9) + (16 * sn(e * 6) * math.exp(-e * 2) if e > 0 else 0); X = 735
            if e < .7: Q.p("kapsel_schirm", X - 60 * max(0, e), ys + 150 * max(0, e) ** 1.5, 1.0, None, rot=5 * sn(t * 2.2) * (1 - q) - 14 * max(0, e), sh=.2, a=1 - ss(.12, .55, e))
            if e > 0: Q.p("kapsel", X, ys + 187, .644, None, rot=4 * sn(e * 4) * math.exp(-e), sh=.2, frame=0)
            if e > -.02: [Q.trail([(X + (60 + 330 * u) * cs(b), 1040 + (18 + 70 * u) * sn(b)) for b in np.linspace(0, 6.3, 40)], (255, 250, 235), 9, .8 * (1 - u)) for u in [cl(e / .9)]]; Q.burst(X, 1030, lnd, 46, "spark", 520, .9, 6, col=((255, 235, 200), (255, 255, 255)), g=900)
            bo = nh - .02; bx = 300; Q.word("GERETTET!", 540, 262, 168, bo + .10, None, "gold", .015)
            [Q.p(f"{n}_cheer", bx - 120 + 120 * i, 1085 + 5 * sn(t * 3 + i), .54, bo + .12 + .09 * i, None, anchor="foot", inn="drop", phase=i * .3, sh=.2) for i, n in enumerate(("jack", "jim", "fred"))]; Q.p("schlauchboot", bx, 1085 + 5 * sn(t * 3), .66, bo, None, inn="pop", sh=.3); Q.burst(bx, 900, bo + .5, 26, "confetti", 480, 1., 5)
        oxi()

    # ------------------------------------------------ Ende: Socken-Kontrolle, Handtuch, stinkende Socke
    def ende(P, t, oxi):
        h = Z["ende"]; we, so, sk, fi, ke, sie, stu, ha, ox, ox2 = h("welche"), h("Socke"), h("steckte"), h("Filter"), h("Keine"), h("Sie"), h("Stück"), h("Handtuch"), h[1], h("stinken")
        Q = P.teil(h.a, sie + .30, None, "links")
        if Q:
            F_ = ("rot", "blau", "gelb"); XS = (190, 540, 890); [Q.p(f"fuesse_{c}", x, 236 + 8 * sn(t * 1.7 + i), .80, h.a + .02 + .09 * i, None, inn="drop", phase=i * .3, sh=.35) for i, (c, x) in enumerate(zip(F_, XS))]
            u = track([(0, (190,)), (so, (190,), .2), (sk + .05, (540,), .3), (fi - .15, (890,), .35), (ke - .15, (540,), .3)], t)[0]; g = 1 - ss(ke - .15, ke + .02, t)
            Q.p("filter_loch", 540, 935, .58, h.a + .18, None, frame=38, inn="drop", sh=.4)
            if g > .02: Q.p("lupe", u + 40, 412 + 8 * sn(t * 5), .62 * g, we - .1, None, sh=.35); Q.word("WELCHE?", 540, 640, 130, we - .1, ke - .25, "gold", .02)
            if t > ke - .1: Q.word("KEINE!", 540, 672, 200, ke - .08, None, "rot", .02, "pop"); Q.tag("alle 6 noch da!", 540, 478, 58, "gruen", ke + .12, None, rot=-3); Q.burst(540, 650, ke, 34, "confetti", 640, 1., 4)
        Q = P.teil(sie + .30, ox + .02, "rechts", "links")
        if Q:
            zu = ss(ha + .02, ha + .30, t); cx, cy, s = 700, 690, .76; X, Y = schnitt(Q, cx, cy, s, zu, 1.); k = ss(stu + .02, ha + .05, t); Q.p("handtuch", 195, 600 + 6 * sn(t * 2), .58, sie + .32, None, sh=.4); Q.word("HANDTUCH", 540, 250, 160, ha - .28, None, "eis", .02)
            if k > .01: px, py = lerp(270, cx, k), lerp(720, Y(-1.0), k) + 170 * sn(pi * k); Q.halo(px, py, 170, (150, 220, 255), .6); Q.p("handtuch_pfropf", px, py, lerp(.40, .46, k) * (1 + .25 * math.exp(-max(0, t - ha - .05) * 7) * (k > .99)), None, rot=200 * (1 - k), sh=.35, frame=5); Q.burst(cx, Y(-1.0), ha + .05, 30, "star", 460, .9, 7, size=.6)
        Q = P.teil(ox + .02, None, "rechts")
        if Q:
            x, y = 740, 650; g = ss(ox2 - .35, ox2 + .1, t); Q.halo(x, y, 520, (lerp(255, 150, g), lerp(190, 230, g), lerp(120, 60, g)), .5)
            for i in range(5):       # Stinkwolken
                w = [(x - 210 + 105 * i + 26 * sn(j * .7 - t * 5 + i), y - 170 - 22 * j - 40 * ((t * .9 + i * .3) % 1)) for j in range(11)]; Q.trail(w, (90, 235, 170), 17, .85 * g)
            Q.p("socke_gross", x, y + 40 + 8 * sn(t * 2.4), .80, ox - .2, None, inn="drop", rot=8 * sn(t * 2.2) + 5 * sn(t * 31) * g, sh=.4); Q.word("PUUUH!", 330, 300, 140, ox2 - .05, None, "gruen", .03, "pop")
        oxi()

    H, O, L, E, U, B, C, S_, N = (Z[k] for k in ("hook", "ort", "luft", "eckig", "houston", "bauen", "loch", "test", "ende")); EX = O("explodiert") + .10
    return dict(
        mood="suspense", counter=None, theme=dict(hook="deep", ort="space", luft="cold", eckig="rose", houston="dusk", bauen="gold", loch="deep", test="teal", ende="dusk"),
        trans=dict(ort="zoom", luft="left", eckig="up", houston="right", bauen="zoom", loch="left", test="right", ende="left"),
        scenes=dict(hook=hook, ort=ort_, luft=luft, eckig=eckig, houston=houston, bauen=bauen, loch=loch, test=test, ende=ende),
        cam=[(0, (0, 0, 1.06)), (H("Und"), (0, 0, 1.0), 2.4), (O.a, (0, 0, 1.0), .01), (EX, (20, -10, 1.07), .25), (O[1] - .2, (0, 0, 1.0), .6), (B.a, (0, 0, 1.0), .01), (B("Klebeband"), (0, 0, 1.06), 1.2), (C.a, (0, 0, 1.0), .01), (N.a, (0, 0, 1.0), .01)],
        shake=[(H("eine") + .27, 16), (EX, 30), (O("Tage") + .10, 11), (L("reicht") - .02, 10), (L("voll"), 17), (E("eckige") + .18, 14), (E("Öffnungen") + .02, 16), (E("Steckspiel") + .02, 8), (U("Bord") - .1, 7), (B("Klebeband") + .75, 13), (C("Loch") - .1, 11), (C("reinstopfen") + .2, 11), (S_("um"), 9), (S_("lebend") + .02, 14), (N("Keine") - .05, 14), (N("Handtuch") + .05, 9)],
        rumble=[(EX, EX + 1.2, 6)], blur=[(O[1] - .4, O[1] + .1), (O("Gebaut") - .42, O("Gebaut") + .1), (L("Gefährlich") - .4, L("Gefährlich") + .1), (L[1] - .4, L[1] + .1), (E("Aber") - .4, E("Aber") + .1), (E("Wie") - .4, E("Wie") + .1), (U("Und") - .4, U("Und") + .1), (S_[1] - .4, S_[1] + .1), (N("Sie") - .02, N("Sie") + .5)],
        warp=[(.05, .5), (O.a, 2.2)], flash=[(EX, .30), (H("eine") + .27, .10), (N("Keine") - .05, .08)],
        oxi=oxi_plan(V, [(H.a, "klein_links", "shock", "sad", dict(zu=(540, 700))), (H("Tipp"), None, "up", "wow", dict(zu=(540, 300))),
                         (O.a, "klein_links", "point", "happy", dict(zu=(540, 700))), (EX - .05, None, "shock", "wow", dict(zu=(700, 720), huepf=True)), (O[1], "klein_rechts", "sideL", "wow", dict(zu=(540, 700))), (O("Gebaut"), "klein_links", "think", "think", dict(zu=(540, 600))), (O("Tage") + .2, None, "shock", "sad", dict(zu=(540, 900))),
                         (L.a, "klein_links", "thumbs", "joy", dict(zu=(540, 700))), (L("Gefährlich"), "klein_rechts", "sideL", "think", dict(zu=(300, 760))), (L("Kohlendioxid") - .1, None, "shock", "wow", dict(zu=(540, 560))), (L[1], "klein_rechts", "sideL", "happy", dict(zu=(540, 640))), (L("voll"), None, "shock", "wow", dict(zu=(540, 800), huepf=True)),
                         (E.a, "klein_links", "point", "joy", dict(zu=(560, 560))), (E("Aber"), None, "think", "think", dict(zu=(600, 720))), (E("Öffnungen"), None, "shock", "wow", dict(zu=(600, 720))), (E("Wie"), "links", "think", "meh", dict(zu=(600, 700))),
                         (U.a, "klein_links", "think", "think", dict(zu=(540, 860))), (U("Und"), "klein_rechts", "up", "joy", dict(zu=(700, 500))),
                         (B.a, "klein_links", "point", "wow", dict(zu=(540, 700))), (B("Schlauch"), "klein_rechts", "sideL", "happy", dict(zu=(540, 700))), (B("Klebeband") + .7, None, "up", "joy", dict(zu=(540, 700), huepf=True)),
                         (C.a, "klein_links", "think", "think", dict(zu=(540, 760))), (C("Loch") - .1, None, "shock", "wow", dict(zu=(540, 760), huepf=True)), (C("strömt"), "klein_rechts", "sideL", "sad", dict(zu=(540, 700))), (C[1], "klein_links", "point", "wow", dict(zu=(640, 900))), (C("reinstopfen") + .2, None, "thumbs", "joy", dict(zu=(540, 860))),
                         (S_.a, "klein_links", "side", "think", dict(zu=(330, 780))), (S_("null"), None, "up", "joy", dict(zu=(760, 700), huepf=True)), (S_[1], "klein_rechts", "sideL", "joy", dict(zu=(500, 800))), (S_("Hause") + .1, None, "up", "joy", dict(zu=(600, 800), huepf=True)),
                         (N.a, "klein_rechts", "think", "think", dict(zu=(540, 600))), (N("Keine"), None, "shock", "wow", dict(zu=(540, 700), huepf=True)), (N("Sie") + .35, "klein_links", "point", "happy", dict(zu=(600, 800))), (N[1] - .28, "gross_links", "talk", "joy", dict(zu=(740, 600), huepf=True)), (N("stinken") - .12, None, "shock", "meh", dict(zu=(300, 640), huepf=True))],
                     hops=[], spins=[]),
        sfx=ton("apollo13-filter", dazu=[(.02, "whoosh", .30)]))
