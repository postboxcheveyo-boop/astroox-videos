"""7 Fakten ueber den Urknall (Umbau in 3D, 22.12.2026). Klammer: alter Fernseher am Anfang, Sofa davor am Schluss (Loop).
Echt gerechnet: Uhr 23:49 (300'000 von 13,8 Mrd. Jahren = 11,4 min), Balken Sonnenkern/Urknall im Verhaeltnis, Rosinen bleiben gleich gross, nur die Abstaende wachsen."""
import math, cv2, numpy as np
import bausteine, stage3d as S3
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, Spr
sn, cs, pi = math.sin, math.cos, math.pi
GOLD = (90, 205, 255)      # Spurfarbe (BGR)
GX = ("galaxie", "galaxie_andromeda", "galaxie_blau", "galaxie_gold")
def zahl(n):
    s = str(int(n)); o = ""
    while len(s) > 3: o = "'" + s[-3:] + o; s = s[:-3]
    return s + o

# ---- lebendiges Bildrauschen auf dem Roehrenfernseher tv_gross
_yy, _xx = np.mgrid[0:248, 0:324].astype(np.float32); _rm = np.zeros((248, 324), np.uint8); cv2.rectangle(_rm, (34, 0), (289, 247), 255, -1); cv2.rectangle(_rm, (0, 34), (323, 213), 255, -1); [cv2.circle(_rm, c, 34, 255, -1, cv2.LINE_AA) for c in ((34, 34), (289, 34), (34, 213), (289, 213))]; _rm = _rm.astype(np.float32)[..., None] / 255
_d = np.hypot((_xx - 162) / 162, (_yy - 124) / 124)
def schirm(t, ur=0., gold=0.):
    """ur = Glut des Urknalls im Rauschen (0..1), gold = einzelne Punkte leuchten golden (0..1)"""
    g = np.random.default_rng(int(t * 30) + 7); n = cv2.resize(g.random((62, 81)).astype(np.float32), (324, 248), interpolation=cv2.INTER_NEAREST) ** 1.4; n = .12 + .80 * n; n *= .86 + .14 * np.sin(_yy * .9 + t * 3); n *= 1 + .30 * np.exp(-(((_yy - (t * 95) % 330) / 26) ** 2)); im = np.stack([n * 1.06, n, n * .94], 2) * 225 * (1 - .62 * gold)
    if ur > .01: k = (np.exp(-(_d / (.20 + .55 * ur)) ** 2) * ur)[..., None]; im = im * (1 - .55 * k) + k * (n[..., None] * .55 + .60) * np.array([70, 165, 255], np.float32) + (np.exp(-(_d / (.10 + .16 * ur)) ** 2) * ur)[..., None] * np.array([190, 235, 255], np.float32)
    if gold > .01:
        q = np.random.default_rng(int(t * 9)); m = np.zeros((62, 81), np.float32); m[q.integers(3, 59, 42), q.integers(3, 78, 42)] = 1; m = cv2.resize(m, (324, 248), interpolation=cv2.INTER_NEAREST); im = im * (1 - m[..., None] * gold) + (m[..., None] * gold) * np.array([60, 205, 255], np.float32) + cv2.GaussianBlur(m, (0, 0), 5)[..., None] * gold * np.array([60, 190, 255], np.float32) * 2.4
    im *= (1.04 - .42 * _d ** 2.4)[..., None]; im += np.exp(-(((_xx - 70) / 60) ** 2 + ((_yy - 36) / 18) ** 2))[..., None] * 34; return Spr(np.dstack([np.clip(im, 0, 255) * _rm, _rm * 255]), True)
def tv(P, x, y, s, t0=None, rot=0., **k):
    if s < .02 or (t0 is not None and P.t < t0): return
    P.halo(x - 120 * s, y + 90 * s, 620 * s, (150, 180, 255), .45); P.p("tv_gross", x, y, s, None, rot=rot, sh=.4); X, Y, z = P.xy(x - 120 * s, y + 93 * s); S3.blit(P.img, schirm(P.t, **k), X, Y, 2.09 * s * z, rot, 1.)
def ball(P, x, y, r, col, a=1., glow=0.):      # glaenzende Kugel in beliebiger Farbe (RGB)
    X, Y, z = P.xy(x, y); glow and P.halo(x, y, r * 2.6, col, glow * a); sp = prop("kugel")["spr"][0]; S3.blit(P.img, sp, X, Y, r * z / (sp.w / 2.1), 0, a, tint=(col[2] / 255, col[1] / 255, col[0] / 255))
def photon(P, x, y, r, mood="happy", look=(0, 0), a=1.):      # das Licht als kleine Figur
    P.halo(x, y, r * 4.2, (255, 215, 110), .85 * a); P.halo(x, y, r * 2.2, (255, 250, 220), .7 * a); ball(P, x, y, r, (255, 216, 92), a); r > 16 and P.eyes(x, y, r * 1.18, mood, P.t, look, a)
def wolk(P, x, y, sc, col, a): X, Y, z = P.xy(x, y); S3.blit(P.img, prop("wolke")["spr"][int(P.t * 20) % prop("wolke")["n"]], X, Y, sc * z, 0, a, tint=(col[2] / 255, col[1] / 255, col[0] / 255))
def schleier(P, col, a):      # Nebel ueber dem ganzen Bild
    if a > .01: ov = np.empty_like(P.img); ov[:] = col[::-1]; cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)
_vorn = None
def schuessel_vorn():      # vordere Haelfte der Schuessel (liegt vor dem Teig)
    global _vorn
    if _vorn is None:
        m = prop("schuessel")["spr"][0].m[0].copy(); h, w = m.shape[:2]; u = w / 3.6; xs = (np.arange(w) - w / 2) / u; q = np.sqrt(np.clip(1 - (xs / 1.60) ** 2, 0, 1)); y0 = h / 2 - (.30 + .1) * u * cs(math.radians(12)) + 1.555 * u * sn(math.radians(12)) * q - .055 * u; yy = np.arange(h)[:, None]; k = np.clip((yy - y0[None]) / 2, 0, 1); _vorn = Spr((m * k[..., None]).astype(np.uint8), True)
    return _vorn

def doppel(P, x0, y0, x1, y1, a, col=(214, 62, 130)):      # Doppelpfeil zwischen zwei Punkten, deckend (BGR)
    (X0, Y0, z), (X1, Y1, _) = P.xy(x0, y0), P.xy(x1, y1); d = math.hypot(X1 - X0, Y1 - Y0); ux, uy = (X1 - X0) / d, (Y1 - Y0) / d; m = 42 * z; h = (d / 2 - m) * a; cx, cy = (X0 + X1) / 2, (Y0 + Y1) / 2
    if h < 26: return
    for c, th, ex in (((255, 255, 255), 24, 6), (col, 13, 0)):
        cv2.line(P.img, (int((cx - ux * (h - 18)) * 8), int((cy - uy * (h - 18)) * 8)), (int((cx + ux * (h - 18)) * 8), int((cy + uy * (h - 18)) * 8)), c, th, cv2.LINE_AA, 3)
        for q in (-1, 1): tx, ty = cx + q * ux * (h + ex), cy + q * uy * (h + ex); b = 30 + ex * 1.6; k = 19 + ex * 1.1; cv2.fillPoly(P.img, [np.int32(np.array([(tx, ty), (tx - q * ux * b - uy * k, ty - q * uy * b + ux * k), (tx - q * ux * b + uy * k, ty - q * uy * b - ux * k)]) * 16)], c, cv2.LINE_AA, 4)

def direct(V):
    w = V.wt; lt = V.lt; s0 = {c["key"]: c["start"] for c in V.scenes}; s1 = {c["key"]: c["end"] for c in V.scenes}; T = V.dur; J = lambda **k: k
    rau, fsh, ste, rest, urk, l7, fak, anf, alm, letz, betr, dich = w("hook", 0, "Rauschen"), w("hook", 0, "Fernseher"), w("hook", 0, "steckte"), w("hook", 0, "Rest"), w("hook", 0, "Urknall"), w("hook", 1, "7"), w("hook", 1, "Fakten"), w("hook", 1, "Anfang"), w("hook", 1, "allem"), w("hook", 1, "letzte"), w("hook", 1, "betrifft"), w("hook", 1, "dich")
    kein, expl, raum, sel, aus, dough, ros, geht, auf_, rueck, ausein = w("nobang", 0, "keine"), w("nobang", 0, "Explosion"), w("nobang", 1, "Raum"), w("nobang", 1, "selbst"), w("nobang", 1, "ausgedehnt"), lt("nobang", 2), w("nobang", 2, "Rosinen"), w("nobang", 2, "Geht"), w("nobang", 2, "auf"), w("nobang", 2, "rücken"), w("nobang", 2, "auseinander"); r0 = lt("nobang", 1)
    n13, mia, alt, jahr, wir, men, silv, elf, mitt, ox1, falt = w("age", 0, "13,8") if False else w("age", 0, 4), w("age", 0, "Milliarden"), w("age", 0, "alt"), w("age", 1, "Jahr"), w("age", 1, "wir"), w("age", 1, "Menschen"), w("age", 1, "Silvester"), w("age", 1, "elf"), w("age", 1, "Mitternacht"), lt("age", 2), w("age", 2, "Falte"); keine = w("age", 2, "keine"); wae = lt("age", 1)
    kurz, bio, grad, heis, kern, son, n15, mio = lt("hot", 0), w("hot", 0, "Billionen"), w("hot", 0, "Grad"), w("hot", 0, "heiss"), lt("hot", 1), w("hot", 1, "Sonne"), w("hot", 1, "15"), w("hot", 1, "Millionen")
    ato, ent, n380, jre, dann, dur, lic, los = w("atoms", 0, "Atome"), w("atoms", 0, "entstanden"), w("atoms", 0, "380'000"), w("atoms", 0, "Jahren"), lt("atoms", 1), w("atoms", 1, "durchsichtig"), w("atoms", 1, "Licht"), w("atoms", 1, "los")
    li2, heu, unt, es, ant, dach, und, tei, rsc, gen, dli, ox2, urg, cool = w("tv", 0, "Licht"), w("tv", 0, "heute"), w("tv", 0, "unterwegs"), w("tv", 0, "Es"), w("tv", 0, "Antenne"), w("tv", 0, "Dach"), lt("tv", 1), w("tv", 1, "kleiner"), w("tv", 1, "Rauschen"), w("tv", 1, "genau"), w("tv", 1, "Licht"), lt("tv", 2), w("tv", 2, "Urknall"), w("tv", 2, "Cool")
    deh, heut, imm, schn, war, nie, gnu = w("expand", 0, "dehnt"), w("expand", 0, "heute"), w("expand", 0, "immer"), w("expand", 0, "schneller"), lt("expand", 1), w("expand", 1, "niemand"), w("expand", 1, "genau")
    cur, ckn, zen, er_, ueb, gle, also, dort, wo, sitz, ox3, auf3, sofa = w("center", 0, "Urknall"), w("center", 0, "kein"), w("center", 0, "Zentrum"), w("center", 0, "Er"), w("center", 0, "überall"), w("center", 0, "gleichzeitig"), lt("center", 1), w("center", 1, "dort"), w("center", 1, "wo"), w("center", 1, "sitzt"), lt("center", 2), w("center", 2, "Auf"), w("center", 2, "Sofa")

    # ------------------------------------------------ Hook: Fernseher rauscht, darin glueht der Urknall; dann die 7 mit allen Themen im Kreis
    cut = l7 - .22
    ICON = (("explosion", .50), ("torte", .36), ("thermometer", .50), ("atom", .52), ("fernseher", .52), ("galaxie_gold", 0), ("fragezeichen", .56))
    def hook(P, t, oxi):
        if t < cut + .12:
            u = .10 + .12 * max(0, sn(t * 5)) + .85 * ss(rest - .35, urk + .25, t); z = 1 + 3.2 * ein((t - cut + .32) / .40, 3); x, y, s = 610, 790, .74; sx, sy = x - 120 * s, y + 93 * s; f = lambda X, Y: (sx + (X - sx) * z, sy + (Y - sy) * z); tx, ty = f(x, y)
            P.word("URKNALL", 540, 328, 185, -.6, cut - .25, "gold", .02, shine=1.0); P.p("kommode", *f(610, 1236), .80 * z, None, sh=0) if z < 1.6 else None
            tv(P, tx, ty, s * z, ur=u, rot=1.2 * sn(t * 17) * math.exp(-max(0, t - rau) * 2.2) * (t > rau - .1))
            k = ss(rest - .2, urk + .2, t); P.halo(sx, sy, (330 + 60 * sn(t * 9)) * k * z, (255, 150, 60), .95 * k); P.strahlen(sx, sy, 700 * k, (255, 180, 80), 14, .50 * k, 22) if k > .05 else None
            for i in range(14): q = (t - urk + .25) / .9 - i * .05; b = i * 2.4 + 1; 0 < q < 1 and ball(P, sx + cs(b) * 560 * q, sy + sn(b) * 470 * q, 8 + 22 * q, ((255, 190, 80), (255, 110, 70), (130, 180, 255))[i % 3], 1 - ss(.7, 1, q), .8)
            P.burst(sx, sy, urk - .02, 60, "spark", 760, 1., 3)
        if t > cut - .1:
            c = ss(letz - .25, letz + .2, t); k = back((t - cut) / .45, 1.7); P.halo(540, 660, 620 * min(1, k), (255, 160, 70), .75 * (1 - .4 * c)); P.strahlen(540, 660, 900, (255, 180, 90), 16, .35 * min(1, k), 16)
            for i, (nm, sc) in enumerate(ICON):      # die sieben Themen kreisen um die 7
                b = -pi / 2 + i * 2 * pi / 7 + (t - cut) * .55; e = back((t - fak + .25 - i * .11) / .4, 1.8); g = 1 + 2.2 * ein((t - letz + .35) / .5, 2) if i < 6 else 1; R = (385 * g, 285 * g); X, Y = 540 + R[0] * cs(b) * min(1, e), 730 + R[1] * sn(b) * min(1, e)
                if i == 6: X, Y = lerp(X, 540, c), lerp(Y, 690, c); sc *= (1 + 1.1 * c) * (1 - ein((t - betr - .1) / .3, 2))
                if e > .02 and g < 3.1: P.galaxie(nm, X, Y, 105 * e) if nm.startswith("gal") else P.p(nm, X, Y, sc * e, None, rot=8 * sn(t * 2 + i))
            P.word("7", 540, 730, 520, cut + .02, letz - .22, "gold", 0, "pop", shine=anf); P.word("FAKTEN", 540, 285, 170, fak - .1, letz - .2, "cream", .03, "pop")
            P.word("FAKT 7", 540, 285, 190, letz - .02, betr + .15, "cream", .02, "pop"); P.word("BETRIFFT", 540, 270, 150, betr + .22, None, "cream", .015, "pop"); P.word("DICH!", 540, 430, 260, dich - .08, None, "gold", .03, "pop"); P.burst(540, 720, dich, 44, "star", 700, 1.1, 5, size=.8); P.burst(540, 660, cut + .05, 40, "spark", 700, .8, 4)
        oxi()

    # ------------------------------------------------ Fakt 1: keine Explosion; der Raum waechst; Rosinenteig
    KN = [(i, j, k) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)]
    ROS = [(-.62, .05), (-.30, -.42), (.02, .10), (.36, -.38), (.68, .06), (-.30, .34), (.36, .38), (.03, -.70)]
    def nobang(P, t, oxi):
        s = s0["nobang"]
        if t < r0 + .15:
            o = -1300 * ein((t - r0 + .2) / .35, 2); b = 1 + .06 * sn(t * 11); X, Y = 540 + o, 765; no = ss(kein - .05, kein + .1, t); P.halo(X, Y, 560 * b, (255, 120, 50), .8 * (1 - .6 * no)); P.strahlen(X, Y, 640, (255, 150, 60), 12, .5 * (1 - no), 40); P.p("explosion", X, Y, (1.35 - .30 * no) * b, s + .05, rot=4 * sn(t * 9))
            for i in range(9): q = ((t - s) * .9 + i / 9) % 1; a = i * 2.4; no < .5 and P.p("fels", X + cs(a) * 620 * q, Y + sn(a) * 520 * q, .14 + .16 * q, None, rot=t * 200 + i * 50, a=ss(0, .1, q) * (1 - ss(.8, 1, q)), sh=0)
            P.p("verbot", X, Y, 1.32, kein - .06, rot=3 * sn(t * 3)); P.word("BUMM?", 540, 330, 200, s + .25, kein - .15, "rot", .03, "pop"); P.word("KEINE", 540, 300, 130, kein - .02, r0 - .15, "cream", .02, "pop"); P.word("EXPLOSION", 540, 415, 165, expl - .1, r0 - .15, "cream", .015, "pop"); P.burst(540, 765, s + .1, 50, "spark", 800, .9, 7)
        if r0 - .15 < t < dough + .05:      # Raumgitter dehnt sich, Galaxien bleiben gleich gross
            k = back((t - r0 + .15) / .4, 1.2) * (1 - ein((t - dough + .15) / .25, 2)); L_ = lerp(135, 330, ss(raum - .1, aus + .65, t)) * max(.01, k); a = .42 + .22 * (t - r0); ca, sa = cs(a), sn(a); pr = lambda p: (lambda x, y, z: (540 + (x * ca + z * sa) * L_, 715 + (y * .92 + (-x * sa + z * ca) * .34) * L_, -x * sa + z * ca))(*p)
            M = np.zeros_like(P.img); X_ = lambda q: tuple(int(v * 16) for v in P.xy(q[0], q[1])[:2])
            for p in KN:
                for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                    q = tuple(u + v for u, v in zip(p, d))
                    if max(q) <= 1: A, B = pr(p), pr(q); g = .55 - .22 * (A[2] + B[2]) / 2; cv2.line(M, X_(A), X_(B), (255 * g, 200 * g, 120 * g), 4, cv2.LINE_AA, 4)
            cv2.add(P.img, cv2.GaussianBlur(M, (0, 0), 7), P.img); cv2.add(P.img, M, P.img)
            for i, p in sorted(enumerate(KN), key=lambda q: -pr(q[1])[2]): x, y, z = pr(p); -60 < x < 1140 and P.galaxie(GX[(i * 5) % 4], x, y, (62 - 10 * z) * min(1, k), tilt=52, rot=(i * 47) % 180 - 60, dreh=20, a=1 - .28 * (z + 1))
            P.word("DER RAUM", 540, 300, 130, raum - .1, dough - .15, "cream", .02, "pop"); P.word("WÄCHST!", 540, 430, 150, aus - .1, dough - .15, "gold", .02, "pop")
        if t > dough - .06:
            yo = 900 * (1 - eout((t - dough + .06) / .42)); g = ss(geht - .1, ausein + .2, t); S_ = lerp(.68, .98, g) + .012 * sn(t * 5) * g; X, Y = 540, lerp(850, 725, g) + yo; bx, by = 540, 965 + yo; P.halo(540, 760 + yo, 640, (255, 200, 120), .45)
            P.p("schuessel", bx, by, .80, None, sh=.4); P.p("teig", X, Y, S_, None, sh=0); A = lambda r: (X + r[0] * 440 * S_, Y + r[1] * 330 * S_ - 30 * S_)
            for i, r in enumerate(ROS): x, y = A(r); P.p("rosine", x, y, .40, dough + .12 + i * .07, rot=i * 47, sh=.5)
            bX, bY, z = P.xy(bx, by); S3.blit(P.img, schuessel_vorn(), bX, bY, .80 * z)
            for i, (p, q) in enumerate(((0, 1), (1, 3), (3, 4))):
                (x0, y0), (x1, y1) = A(ROS[p]), A(ROS[q]); a = ss(rueck - .3 + i * .15, rueck - .05 + i * .15, t); a > .02 and doppel(P, x0, y0, x1, y1, a)
            P.word("ROSINENTEIG", 540, 300, 140, dough + .02, ros - .1, "cream", .015, "pop"); P.tag("Rosine = Galaxie", 540, 345, 82, "lila", ros - .05, geht - .05); P.tag("Teig = Raum", 540, 345, 82, "orange", geht + .05, rueck - .05); P.word("ALLE ABSTÄNDE", 540, 305, 112, rueck - .02, None, "cream", .012, "pop"); P.word("WACHSEN!", 540, 412, 135, ausein - .1, None, "gold", .02, "pop"); [P.burst(X + x, Y - 150, auf_ + .05, 12, "spark", 260, .6, 9 + i) for i, x in enumerate((-250, 250))]
        oxi()

    # ------------------------------------------------ Fakt 2: Geburtstagstorte; Jahr im Zeitraffer; 23:49
    MON = ("JAN", "FEB", "MÄR", "APR", "MAI", "JUN", "JUL", "AUG", "SEP", "OKT", "NOV", "DEZ")
    def age(P, t, oxi):
        s = s0["age"]
        if t < wae + .15:
            o = -1300 * ein((t - wae + .2) / .35, 2); P.halo(540 + o, 800, 600, (255, 150, 190), .5); P.p("platform_v", 540 + o, 1120, .62, s + .05, sh=.3); P.p("torte", 540 + o, 1118, .98, s + .15, anchor="foot", inn="drop"); v = 13.8 * eout((t - n13 + .25) / 1.2, 2.2)
            P.count(f"{v:.1f}".replace(".", ","), 540, 350, 260, n13 - .25, wae - .1, "gold"); P.word("Milliarden Jahre", 540, 495, 104, mia - .1, wae - .1, "cream", .012, "pop"); P.burst(300, 520, alt, 40, "confetti", 620, 1.5, 11, g=620); P.burst(800, 520, alt + .1, 40, "confetti", 620, 1.5, 12, g=620)
            for i in range(9): u = (t * .35 + i * .37) % 1; P.p("star", 90 + (i * 233) % 900 + o, 1050 - 760 * u, .10 + .05 * (i % 3), None, rot=40 * sn(t + i), a=.9 * sn(pi * u), sh=0)
        if wae - .15 < t < silv + .15:      # 12 Monate laufen durch
            o = -1300 * ein((t - silv + .2) / .35, 2); f = min(11.99, 12 * ss(wae + .10, wir + .35, t)); P.halo(540, 640, 600, (120, 170, 255), .35)
            for i, m in enumerate(MON): x, y = 180 + 240 * (i % 4) + o, 450 + 145 * (i // 4); on = f >= i; jetzt = i <= f < i + 1; P.tag(m, x, y, 60 if not jetzt else 72, "orange" if jetzt else "blau" if on else "dunkel", wae - .10 + i * .025, None, rot=3 * sn(t * 5 + i) if jetzt else 0)
            P.word("1 JAHR", 610, 300, 140, wae + .05, silv - .2, "cream", .02, "pop"); P.tag("Urknall", 180 + o, 350, 40, "rot", wae + .20); 
            for i, nm in enumerate(("urmensch_wave",)): P.figur(nm, 640 + o, 1135, .72, men - .05, None, "platform", phase=i)
            P.blase("Hallo?", 855 + o, 850, 52, men + .28, None, -1)
        if silv - .12 < t < ox1 + .1:      # Uhr: 23:49
            o = 1300 * ein((t - ox1 + .25) / .35, 2); fr = 42 * eout((t - silv) / 1.1, 2) + 18 * ss(mitt + .05, mitt + .55, t); k = back((t - silv + .1) / .4, 1.6); P.halo(540 + o, 690, 560 * k, (255, 190, 90), .6); P.p("silvesteruhr", 540 + o, 690, .82 * k, None, frame=min(59, fr), rot=2 * sn(t * 21) * ss(elf, mitt, t)); P.word("SILVESTER", 540, 300, 135, silv + .02, mitt - .1, "cream", .015, "pop"); P.tag("23:49 Uhr", 500 + o, 1065, 84, "rot", elf - .1, mitt + .1); P.tag("Mitternacht!", 500 + o, 1065, 76, "gold", mitt + .32)
            P.p("platform", 905 + o, 1136, .22, elf - .35, None, sh=.3); P.figur("urmensch_cheer" if t > mitt else "urmensch_shock", 905 + o, 1131, .60, elf - .25, None, None, phase=.3)
            for i, (x, y, kd) in enumerate(((170, 420, "star"), (910, 380, "confetti"), (240, 860, "spark"), (820, 560, "star"), (540, 300, "confetti"))): P.burst(x, y, mitt + .28 + i * .10, 30, kd, 420, 1., 20 + i, size=.8)
        if t > ox1 - .2:      # das Universum schaut in den Spiegel
            k = eout((t - ox1 + .2) / .5); gx, gy = 330, 560 + 10 * sn(t * 1.7); P.nebel("nebel_rosa", gx, gy, 330 * k, .7); P.galaxie("galaxie_gold", gx, gy, 285 * k, tilt=30, rot=-12, dreh=55); P.strahlen(gx, gy, 620 * k, (190, 110, 200), 9, .24 * k, 48); [P.p("star", gx + (300 + 26 * sn(t * 3 + i)) * cs(t * 2.1 + i * .5236), gy + (215 + 20 * cs(t * 2 + i)) * sn(t * 2.1 + i * .5236), (.24 + .06 * sn(t * 4 + i * 2)) * k, None, phase=i * .3, sh=.2) for i in range(12)]; P.burst(gx, gy, keine, 24, "heart", 480, 1.2, 35, g=-60); P.eyes(gx, gy, 230, "wow" if t < keine else "love" if t > falt else "happy", t, (.8, .3), ss(ox1 - .1, ox1 + .2, t))
            if t > ox1 + .1: mx, my = 805, 640 + 8 * sn(t * 2.1); q = back((t - ox1 - .1) / .45, 1.6); P.p("handspiegel", mx, my, 1.0 * q, None, rot=7 + 6 * sn(t * 3.2)); q > .9 and (P.halo(mx + 6, my - 88, 190, (190, 90, 160), .8), P.galaxie("galaxie_gold", mx + 6, my - 88, 135, tilt=30, rot=12, dreh=-14), P.eyes(mx + 6, my - 88, 145, "love" if t > falt else "happy", t, (-.8, .3)))
            P.word("0 FALTEN!", 540, 305, 145, falt - .1, None, "gold", .02, "pop"); P.burst(805, 550, falt, 24, "star", 420, .9, 31, size=.8)
        oxi()

    # ------------------------------------------------ Fakt 3: Teilchensuppe, dann der Vergleich mit dem Sonnenkern
    RG = np.random.default_rng(5); SU = [(RG.uniform(40, 1040), RG.uniform(250, 1150), RG.uniform(22, 50), RG.integers(0, 4), RG.uniform(0, 6.3), RG.uniform(5, 11)) for _ in range(64)]
    QF = ((255, 74, 60), (80, 210, 110), (74, 140, 255), (255, 206, 70))
    def hot(P, t, oxi):
        s = s0["hot"]; ex = eout((t - s - .12) / .8, 3); wg = ein((t - kern + .25) / .40, 2)
        if wg < 1:
            P.halo(540, 720, 900 * max(.12, ex), (255, 150, 60), .95 * (1 - wg) * ss(s, s + .35, t)); P.halo(540, 720, 420, (255, 240, 200), ss(s, s + .35, t) * (.9 - .5 * ex) * (1 - wg) * (1 - .8 * ss(bio - .4, bio, t)))
            for x, y, r, c, ph, f in SU:
                q = ex; X, Y = 540 + (x - 540) * q + 30 * sn(t * f + ph) * q + 14 * sn(t * f * 2.7 + ph * 2), 720 + (y - 720) * q + 30 * cs(t * f * .9 + ph) * q; X += (X - 540) * 2.4 * wg; Y += (Y - 720) * 2.4 * wg; ball(P, X, Y, r * (.35 + .65 * q), QF[c], 1 - wg, .28)
            n = 1e12 * eout((t - bio + .5) / 1.0, 3); P.tag("mehr als", 540, 480, 52, "dunkel", bio - .1, kern - .48); P.tag(zahl(10 ** (12 * eout((t - bio + .45) / 1.05, 1.6))) + " °C", 540, 600, 72, "rot", bio - .35, kern - .48); P.word("GRAD", 540, 750, 210, grad - .1, kern - .48, "cream", .03, "pop"); hz = s1["hot"]
            P.p("thermometer", 925, 965, .78 + .05 * sn(t * 40) * ss(bio, heis, t), s + .5, kern - .25, rot=8 + 5 * sn(t * 31) * ss(bio, heis, t)); P.burst(925, 830, heis + .1, 46, "spark", 560, .9, 33, col=((60, 90, 255), (120, 200, 255))); P.burst(540, 720, s + .12, 70, "spark", 900, 1., 32)
        if t > kern - .3:      # echte Verhaeltnisse: 15 Mio. gegen ueber 1 Bio. Grad
            k = back((t - kern + .25) / .5, 1.5); P.halo(300, 640, 420 * k, (255, 170, 60), .7); P.p("schnitt_sonne", 300, 640 + 8 * sn(t * 1.6), .76 * k, None); P.halo(312, 653, 120 + 20 * sn(t * 8), (255, 255, 220), .9 * k); P.tag("Kern", 300, 420, 50, "orange", w("hot", 1, "Kern") - .05)
            for i in range(6): q = (t * .9 + i / 6) % 1; t > kern + .6 and P.p("flamme", 780 + 80 * sn(i * 2.3 + t), 470 - 190 * q, .24 + .14 * (1 - q), None, a=.9 * sn(pi * q), sh=0)
            if t > kern - .1:
                h = 640 * eout((t - kern + .1) / 1.1, 2); P.halo(780, 1040 - h, 260, (255, 120, 50), .7); P.balken(kern - .1, [15e6, 1.5e12], ["15 Mio. °C", "über 1 Bio. °C"], ["Sonne", "Urknall"], y=1055, hoehe=600, breite=170, farben=["gold", "rot"], x0=60, x1=1020, dt=.05, dauer=1.0)
            [ball(P, 780 + 230 * cs(t * 2.6 + i * .9), 1010 - 560 * ((t * .55 + i / 9) % 1), 15 + 5 * (i % 3), QF[i % 4], .95 * sn(pi * ((t * .55 + i / 9) % 1)), .4) for i in range(9) if t > kern + .3]
            P.tag("über 60'000-mal\nheisser!", 790, 760, 50, "gold", mio - .05, None, rot=-5 + 3 * sn(t * 6))
            P.word("NUR!", 300, 315, 120, w("hot", 1, "nur") - .05, None, "cream", .02, "pop"); P.burst(300, 960, n15 + .05, 24, "spark", 360, .7, 34)
        oxi()

    # ------------------------------------------------ Fakt 4: Kerne fangen Elektronen ein; Nebel reisst auf; das Licht schiesst los
    AT = ((540, 700, 92, 235, 0), (205, 560, 58, 145, 1.3), (875, 560, 58, 145, 2.2), (195, 920, 58, 145, 3.4), (880, 920, 58, 145, 4.6))
    PH = [(RG.uniform(80, 1000), RG.uniform(300, 1080), RG.uniform(0, 6.3)) for _ in range(9)]
    def atoms(P, t, oxi):
        s = s0["atoms"]; cl_ = ss(dur - .15, dur + .65, t); fog = 1 - cl_; go = max(0, t - lic + .05)
        fog *= ss(s, s + .5, t); P.halo(540, 720, 900, (255, 150, 90), .5 * fog)
        for i, (x, y, r, R, ph) in enumerate(AT):      # Wasserstoff: ein Proton, ein Elektron
            c = ss(n380 + .42 + i * .09, n380 + .92 + i * .09, t); k = back((t - s - .05 - i * .08) / .4, 1.6); x += 26 * sn(t * 3.1 + ph) * (1 - c) + 5 * sn(t + i); y += 22 * cs(t * 2.7 + ph) * (1 - c)
            if k < .02: continue
            b = t * 4.4 + ph; ox, oy = x + R * cs(b), y + R * .42 * sn(b); fx, fy = 540 + 430 * sn(t * 2.3 + ph * 2.1), 700 + 390 * cs(t * 1.9 + ph * 1.7); ex_, ey = lerp(fx, ox, c), lerp(fy, oy, c); hin = c > .5 and sn(b) < 0; el = lambda: (P.halo(ex_, ey, r * 1.3, (90, 170, 255), .8), P.p("elektron", ex_, ey, r * .46 / 143, None, sh=.3))
            c > .3 and P.bahn(x, y, R, .42, (130, 190, 255), .75 * c, 1., 5); hin and el(); P.halo(x, y, r * 2, (255, 110, 80), .5); P.p("proton", x, y, r / 171 * k, None, rot=6 * sn(t * 2 + i)); hin or el()
            P.burst(x, y, n380 + .85 + i * .09, 16, "spark", 210, .6, 40 + i)
        for i, (x, y, ph) in enumerate(PH):      # Licht steckt im Nebel fest und prallt ab ... dann fliegt es davon
            if go <= 0: q = lambda T_: (x + 95 * (2 * abs(((T_ * 1.9 + ph) % 2) - 1) - 1), y + 80 * (2 * abs(((T_ * 1.47 + ph * 1.7) % 2) - 1) - 1)); P.trail([q(t - .02 * j) for j in range(8, -1, -1)], GOLD, 13, .8 * ss(s, s + .4, t)); photon(P, *q(t), 17 if i % 3 else 24, "sad" if t < dann else "wow")
            else: b = math.atan2(y - 700, x - 540); d = 1500 * go ** 1.5; X, Y = x + cs(b) * d, y + sn(b) * d; P.trail([(X - cs(b) * j * 26 * min(1, go * 3), Y - sn(b) * j * 26 * min(1, go * 3)) for j in range(9, -1, -1)], GOLD, 26); abs(X - 540) < 700 and photon(P, X, Y, 24 + 30 * go, "love")
        if go > 0:      # immer neue Strahlen
            for i in range(26): b = i * 2.39996; u = ((t - lic) * 1.15 + i * .173) % 1; q0, q1 = 120 + 950 * max(0, u - .16) ** 1.4, 120 + 950 * u ** 1.4; P.trail([(540 + cs(b) * lerp(q0, q1, j / 6), 700 + sn(b) * lerp(q0, q1, j / 6)) for j in range(7)], (130, 225, 255), 5 + 15 * u, ss(lic - .05, lic + .3, t) * sn(pi * u))
        for i in range(12): x, y = 60 + (i * 211) % 1000, 300 + (i * 137) % 830; d = 1 if x > 540 else -1; fog > .02 and wolk(P, x + 40 * sn(t * .8 + i) + d * 900 * cl_ ** 1.5, y, .75 + .1 * (i % 4), (255, 190, 140), .30 * fog * ss(s, s + .4, t))
        schleier(P, (255, 158, 96), .26 * fog)
        P.tag("Proton", 540, 838, 44, "rot", ato - .3, dann - .1); P.tag("Elektron", 540, 565, 44, "blau", ato + .05, n380 + .55); P.tag("Atom!", 540, 558, 54, "gruen", n380 + .95, dann - .1)
        yr = 380000 * ss(ent - .1, n380 + .55, t); P.count(zahl(yr), 540, 335, 180, ent - .1, dann - .1, "gold"); P.word("Jahre", 540, 442, 80, n380 + .30, dann - .1, "cream", .02, "pop"); P.word("DURCHSICHTIG!", 540, 310, 128, dur - .05, lic - .02, "cream", .012, "pop"); P.word("LICHT", 540, 325, 190, lic + .02, None, "gold", .02, "pop"); P.word("LOS!", 540, 475, 165, los - .06, None, "cream", .03, "pop")
        oxi()

    # ------------------------------------------------ Fakt 5: Reise des Lichts, Dachantenne, goldene Punkte im Rauschen, Oxi schaut Urknall
    def tvsz(P, t, oxi):
        s = s0["tv"]
        if t < es + .1:      # Flug vorbei an Galaxien
            a = 1 - ss(es - .2, es + .1, t)
            for i in range(9):
                u = ((t - s) * (.42 + .05 * (i % 3)) + i * .137) % 1; b = i * 2.4 + .6; d = 60 + 900 * u ** 2.2; P.galaxie(GX[i % 4], 540 + cs(b) * d * 1.05, 640 + sn(b) * d, 14 + 210 * u ** 2, tilt=55, rot=i * 50, dreh=10, a=a * ss(0, .15, u) * (1 - ss(.85, 1, u)))
            x, y = 540 + 34 * sn(t * 2.2), 705 + 24 * sn(t * 3.1); P.trail([(x + (540 - x) * j / 9 * .6, y + 380 * j / 9) for j in range(9, -1, -1)], GOLD, 70, a); photon(P, x, y, 105, "love" if unt < t else "happy", (.6 * sn(t * 1.5), 0), a)
            v = 13.8 * ss(li2 - .1, unt + .3, t); P.count(f"{v:.1f}".replace(".", ",") + " Mrd. Jahre", 540, 300, 160, li2 - .1, es - .05, "gold", maxw=960); P.word("UNTERWEGS", 540, 440, 120, unt - .1, es - .05, "cream", .015, "pop")
        if es - .25 < t < und + .1:      # Dach mit Antenne
            yo = 1300 * (1 - eout((t - es + .25) / .55)) + 1500 * ein((t - und + .2) / .3, 2); X, Y = 560, 860 + yo; hit = dach - .02; ax, ay = X + 98, Y - 360; P.halo(X, 700 + yo, 640, (120, 170, 255), .45); P.p("dachantenne", X, Y, .86, None, sh=.3); u = ss(es + .1, hit, t)
            if t < hit + .05: pt = lambda q: (lerp(120, ax, q) + 60 * sn(pi * q), lerp(170, ay, q ** 1.5)); P.trail([pt(max(0, u - .5 + .05 * j)) for j in range(11)], GOLD, 40); photon(P, *pt(u), lerp(64, 34, u), "happy")
            for j in range(3): e = (t - hit - j * .13) / .6; 0 < e < 1 and P.bahn(ax, ay, 60 + 330 * e, .5, (255, 214, 110), .9 * (1 - e), 1., 7)
            P.burst(ax, ay, hit, 44, "spark", 560, .9, 50); P.burst(ax, ay, hit, 10, "star", 380, .9, 51, size=.7); P.tag("Antenne", 880, 345 + yo, 52, "blau", ant - .05); t > hit + .05 and P.trail([(X + 108, lerp(ay, Y + 20, ss(hit, hit + .5, t) * j / 8)) for j in range(9)], GOLD, 22)
        if t > und - .15:      # Fernseher; die goldenen Punkte sind das alte Licht
            m = ss(ox2 - .3, ox2 + .15, t); yo = 1200 * (1 - eout((t - und + .15) / .5)); x, y, sc = lerp(600, 700, m), lerp(780, 740, m) + yo, lerp(.80, .64, m); g = ss(rsc - .05, gen + .1, t); sx, sy = x - 120 * sc, y + 93 * sc
            m > .3 and P.halo(sx, sy, 640 * m, (255, 150, 60), .7 * m); tv(P, x, y, sc, gold=g * (1 - m), ur=.95 * m * (.85 + .15 * sn(t * 7)), rot=1.2 * sn(t * 15) * (1 - g))
            P.word("RAUSCHEN", 540, 330, 130, rsc - .1, gen - .1, "weiss", .015, "pop"); P.word("UND DARIN:", 540, 305, 130, tei - .2, rsc - .15, "cream", .015, "pop"); P.word("UR-LICHT!", 540, 345, 130, dli - .1, ox2 - .1, "gold", .02, "pop")
            q = P.lupe_auf(gen - .15, sx + 90, sy + 30, 150, ox2 - .25) if False else back((t - gen + .15) / .45, 1.5) * (1 - ein((t - ox2 + .3) / .25, 2)) if t > gen - .15 else 0
            if q > .05: lx, ly = sx + 110 + 300 * (1 - min(1, q)), sy + 40 + 250 * (1 - min(1, q)); R = 150 * q; ball(P, lx - 0, ly, R * .98, (52, 40, 92)); photon(P, lx, ly + 4 * sn(t * 9), 74 * q, "love"); P.p("lupe", lx + R * .16, ly + R * .22, 2.55 * R / prop("lupe")["spr"][0].w, None, rot=0) if False else P.bahn(lx, ly, R * 1.05, 1., (255, 140, 50), 1., 1., 18); P.p("shaft", lx + R * 1.22, ly + R * 1.22, .30 * q, None, rot=45)
            P.p("popcorn", 480, 1070, .62, ox2 + .15, anchor=None, inn="drop", rot=-6 + 3 * sn(t * 5)); [P.p("kugel", 480 + 120 * sn(i * 2.1) * e, 930 - 420 * e + 620 * e * e, .06 + .02 * (i % 2), None, rot=t * 300) for i in range(8) for e in [(t - urg + .1 - i * .06) / .9] if 0 < e < 1]
            P.word("URKNALL-TV", 540, 305, 135, urg - .1, None, "gold", .015, "pop"); P.burst(sx, sy, cool, 40, "confetti", 700, 1.4, 52, g=520)
        oxi()

    # ------------------------------------------------ Fakt 6: alles rast davon, immer schneller; niemand weiss warum
    GAL = [(b_ * 2.39996, .13 + .036 * b_) for b_ in range(26)]
    def expand(P, t, oxi):
        s = s0["expand"]; wk = ss(war - .3, war + .1, t); e = max(0, t - s); d = .26 * e + .42 * max(0, t - imm + .3) ** 2; k = math.exp(min(d, 4.6)) * .62
        for i, (b, r) in enumerate(GAL):
            R = r * 640 * k; X, Y = 540 + cs(b) * R, 690 + sn(b) * R * 1.0
            if abs(X - 540) < 800 and abs(Y - 700) < 760: v = min(1, d * .5); P.trail([(540 + cs(b) * R * (1 - .30 * v * j / 6), 690 + sn(b) * R * (1 - .30 * v * j / 6)) for j in range(6, -1, -1)], (255, 190, 150), 20, .7 * v * (1 - wk)); P.galaxie(GX[i % 4], X, Y, 84 * back((e - i * .03) / .4, 1.5), tilt=48, rot=i * 40, dreh=16)
        if wk < 1:
            P.planet("earth", 540, 690, 62 * (1 - wk) * back(e / .4, 1.5), lon=t * 40, lat=12, sun=(-35, 22), glow=(110, 170, 255)); P.word("ES WÄCHST", 540, 320, 140, deh - .1, imm - .15, "cream", .015, "pop"); P.word("IMMER", 540, 325, 120, imm - .05, war - .25, "cream", .02, "pop"); P.word("SCHNELLER!", 540, 440, 150, schn - .1, war - .25, "gold", .015, "pop")
            K = back((t - heut) / .45, 1.4) * (1 - wk); P.p("tacho", 850, 1000, .34 * K, None) if t > heut else None; t > heut and P.p("tacho_nadel", 850, 1000, .34 * K, None, rot=-120 + 245 * ss(imm - .4, war - .3, t) + 4 * sn(t * 40))
        if t > war - .2:
            q = 1 + .05 * sn(t * 6); P.halo(540, 640, 560, (150, 110, 255), .75); P.strahlen(540, 640, 700, (160, 130, 255), 12, .4, 20); P.p("fragezeichen", 540, 610, 1.15 * q, war - .12, rot=7 * sn(t * 3)); P.word("WARUM?", 540, 310, 160, war - .05, None, "cream", .025, "pop")
            for nm, x, dt in (("forscherin_think", 215, 0), ("professor_think", 865, .16)): P.figur(nm, x, 1125, .76, war + .02 + dt, None, "platform_v", phase=dt * 5)
            for i, (x, y) in enumerate(((150, 600), (930, 600), (270, 450), (810, 450))): P.word("?", x, y, 130, nie + i * .10, None, ("lila", "eis", "gold", "rot")[i], 0, "pop", wave=14)
            P.tag("Dunkle Energie?", 540, 835, 54, "lila", nie + .05, None, rot=-2 + 2 * sn(t * 4))
        oxi()

    # ------------------------------------------------ Fakt 7: kein Zentrum; ueberall; Zoom bis aufs Sofa; Bild vom Anfang
    PT = [(140, 520), (390, 490), (690, 495), (945, 530), (250, 690), (830, 700), (160, 860), (400, 960), (690, 970), (945, 890), (540, 620), (560, 820)]
    def center(P, t, oxi):
        s = s0["center"]; z1 = also - .1
        if t < also + .5:
            zz = 1 + 3 * ein((t - also + .05) / .5, 2); a = 1 - ss(also + .1, also + .45, t); F_ = lambda x, y: (540 + (x - 540) * zz, 700 + (y - 700) * zz)
            for i, (x, y) in enumerate(PT): P.galaxie(GX[(i * 3) % 4], *F_(x, y + 6 * sn(t * 2 + i)), 78 * zz * back((t - s - i * .03) / .4, 1.4), tilt=50, rot=i * 37, dreh=12, a=a)
            X, Y = 550, 640; P.p("pin", X, Y - 60, .78, cur - .25, er_ - .1, inn="drop"); P.tag("Hier?", X, 1000 - 60, 62, "weiss", cur, er_ - .1, rot=-4); P.p("kreuz", X, Y - 60, .95, ckn - .05, er_ - .1, rot=5 * sn(t * 4)); P.word("KEIN ZENTRUM", 540, 300, 130, ckn + .02, er_ + .1, "cream", .012, "pop"); P.word("ÜBERALL!", 540, 325, 160, ueb - .08, also, "gold", .02, "pop")
            for i, (x, y) in enumerate(PT): q = ueb - .12 + ((i * 5) % 12) * .055; P.p("pin", x, y - 34, .34, q, also - .05, inn="drop"); e = t - gle - .05; e > 0 and P.halo(x, y, 250, (255, 190, 90), 1.2 * math.exp(-e * 3.2)); P.burst(x, y, gle + .02, 14, "spark", 260, .8, 60 + i)
        if t > also - .1:      # Erde, Haus, Wohnzimmer
            u = t - also; re = lerp(20, 900, ein((u + .1) / 1.0, 3)); aE = 1 - ss(.72, .95, u)
            if aE > .02 and u < 1: P.planet("earth", 540, 720, max(2, re), lon=8.5, lat=lerp(20, 46, ss(0, .8, u)), sun=(-30, 18), glow=(110, 170, 255), a=aE)
            h = (u - .55) / .95
            if 0 < h < 1: P.p("dachantenne", 540, 720 + 160 * h, .10 + 1.9 * h ** 2.2, None, a=ss(0, .15, h) * (1 - ss(.72, 1, h)), sh=0)
            r = ss(dort + .15, wo + .25, t)
            if r > .02:
                en = ss(T - 1.35, T - .75, t); b = 1 + .02 * sn(t * 2); W_ = lerp(.55, .92, r); xo = -1200 * ein(en, 2); P.halo(470 + xo, 830, 700, (255, 200, 130), .55 * r); P.p("wohnzimmer", 470 + xo, 800, W_ * b, None, a=min(1, r * 1.4), flip=True); 
                P.p("pin", 470 + xo, 545 - 26 * abs(sn((t - sitz) * 4)), .62, sitz - .20, ox3 - .35, inn="drop"); P.tag("HIER!", 470 + xo, 345, 76, "rot", sitz + .02, None, rot=-4 + 2 * sn(t * 5)) if en < .5 else None; P.word("GENAU DORT", 540, 310, 140, dort - .05, sitz - .1, "cream", .012, "pop")
                for i in range(3): e = (t - sitz - .1 - i * .16) / .8; 0 < e < 1 and P.bahn(470, 720, 60 + 470 * e, .45, (255, 170, 80), .9 * (1 - e), 1., 8)
                P.burst(420, 720, sitz + .1, 50, "spark", 620, 1., 75); P.burst(520, 620, sofa, 46, "confetti", 700, 1.3, 76, g=560); P.burst(520, 620, sofa, 26, "spark", 700, .9, 77)
                kb = back((t - wo - .15) / .45, 1.4) if t > wo + .15 else 0; x, y, sc = lerp(872, 610, en), lerp(842, 790, en), lerp(.36, .74, en) * kb; kb > .02 and P.p("kommode", lerp(872, 610, en), lerp(1070, 1236, en), lerp(.36, .80, en) * kb, None, sh=.3 * (1 - en)); kb > .02 and tv(P, x, y, sc, ur=.15 + .8 * ss(sofa - .1, sofa + .2, t) * (1 - en) + .10 * en)
                P.word("URKNALL", 540, 328, 185, T - .95, None, "gold", .02, shine=T)
        oxi()

    return dict(
        mood="playful", theme=dict(hook="space", nobang="dusk", age="rose", hot="abend", atoms="gold" if False else "deep", tv="cold", expand="space", center="teal"), trans=dict(nobang="left", age="up", hot="left", atoms="left", tv="zoom", expand="right", center="left"),
        scenes=dict(hook=hook, nobang=nobang, age=age, hot=hot, atoms=atoms, tv=tvsz, expand=expand, center=center),
        cam=[(0, (0, 0, 1.0)), (rau, (0, 10, 1.05), 1.6), (cut, (0, 0, 1.0), .2), (letz, (0, 0, 1.04), 1.2), (s0["nobang"], (0, 0, 1.0), .001), (geht, (0, -10, 1.05), 1.8), (s0["age"], (0, 0, 1.0), .001), (n13, (0, 0, 1.04), 1.8), (wae - .2, (0, 0, 1.0), .3), (elf, (0, 0, 1.06), 1.0), (ox1 - .2, (0, 0, 1.0), .3), (ox1 + .5, (0, 0, 1.07), 2.0), (bio - .2, (0, 0, 1.06), .9), (kern - .2, (0, 0, 1.0), .3), (n15 - .2, (0, 0, 1.05), 1.0), (s0["atoms"], (0, 0, 1.0), .001), (n380, (0, 0, 1.05), 1.6), (dur, (0, 0, 1.0), .5), (s0["tv"], (0, 0, 1.0), .001), (gen, (-20, 20, 1.07), 1.0), (ox2 - .3, (0, 0, 1.0), .4), (imm, (0, 0, 1.06), 1.0), (war - .2, (0, 0, 1.0), .3), (ueb, (0, 0, 1.05), 1.0), (also, (0, 0, 1.0), .3)],
        blur=[(cut - .25, cut + .12), (r0 - .15, r0 + .15), (wae - .15, wae + .15), (silv - .1, silv + .2), (lic, los + .5), (es - .2, es + .25), (und - .15, und + .2), (imm, war - .1), (also, also + 1.1), (T - 1.3, T - .8)],
        warp=[(.05, .5), (cut - .2, .6), (r0, 1.4), (s0["hot"] + .1, .6), (lic - .1, 1.7), (s0["tv"], es - s0["tv"]), (imm - .3, war - imm + .3), (also - .1, 1.2)],
        shake=[(rau, 8), (urk, 14), (cut + .05, 14), (dich, 16), (s0["nobang"] + .1, 18), (kein, 16), (aus, 8), (n13 + .9, 8), (silv + .05, 14), (mitt + .3, 10), (falt, 8), (s0["hot"] + .15, 20), (heis, 14), (n15, 9), (dur, 10), (los, 14), (dach, 14), (dli, 8), (cool, 9), (war, 12), (cur + .1, 12), (ckn, 12), (gle, 16), (sitz + .1, 18), (sofa, 12)], rumble=[(rest, cut, 7), (kurz, heis + .3, 8), (lic, los + .5, 6), (imm, war - .1, 7), (also, wo + .2, 5)],
        flash=[(cut + .02, .14), (s0["hot"] + .14, .20), (lic, .12), (dach, .08), (gle + .02, .14), (sitz + .08, .08)],
        oxi=dict(
            keys=[(0, "sideL" if False else "side", J(yaw=22, look=[26, 6])), (rau - .1, "shock", J(yaw=22, look=[26, 6])), (ste - .1, "think", J(yaw=20, look=[26, 4], tilt=8)), (rest, "shock", J(yaw=24, look=[28, 8])), (urk, "up", J(yaw=18, look=[24, 10])), (l7 - .1, "wave", J(yaw=8, look=[8, 14])), (anf, "point", J(yaw=10, look=[12, 16])), (letz - .1, "think", J(yaw=8, look=[10, 14], tilt=8)), (betr, "talk", J(yaw=2, look=[0, 4])), (dich - .1, "thumbs", J(yaw=0, look=[0, 2], pitch=4)),
                  (s0["nobang"] - .1, "shock", J(yaw=-16, look=[-24, 12])), (kein - .1, "hips", J(yaw=-14, look=[-20, 12])), (expl, "shrug", J(yaw=-12, look=[-14, 8], tilt=8)), (raum - .1, "up", J(yaw=-12, look=[-14, 14])), (aus, "shock", J(yaw=-12, look=[-18, 14])), (dough - .1, "point", J(yaw=14, look=[18, 6])), (ros, "think", J(yaw=16, look=[24, 2], tilt=8)), (auf_, "shock", J(yaw=16, look=[24, 6])), (ausein, "up", J(yaw=14, look=[22, 8])),
                  (s0["age"] - .1, "wave", J(yaw=-16, look=[-22, 4])), (n13, "shock", J(yaw=-14, look=[-18, 16])), (alt, "up", J(yaw=-12, look=[-14, 14])), (wae - .1, "point", J(yaw=12, look=[14, 14])), (wir - .1, "side", J(yaw=18, look=[24, 2])), (silv - .1, "shock", J(yaw=16, look=[22, 14])), (elf, "think", J(yaw=16, look=[22, 12], tilt=8)), (mitt + .2, "up", J(yaw=14, look=[16, 14])), (ox1 - .15, "talk", J(yaw=-6, look=[-10, 14])), (keine - .1, "sideL", J(yaw=-10, look=[-14, 14])), (falt - .05, "thumbs", J(yaw=0, look=[0, 6])),
                  (s0["hot"] - .05, "shock", J(yaw=12, look=[18, 14])), (bio - .1, "shock", J(yaw=14, look=[18, 16], roll=6)), (heis, "sad", J(yaw=12, look=[14, 14])), (kern - .1, "point", J(yaw=10, look=[4, 16])), (n15 - .1, "shrug", J(yaw=-10, look=[-14, 12], tilt=8)), (mio + .2, "side", J(yaw=16, look=[22, 14])),
                  (s0["atoms"] - .1, "think", J(yaw=-14, look=[-20, 12], tilt=-6)), (ent, "shock", J(yaw=-14, look=[-20, 12])), (n380, "up", J(yaw=-12, look=[-14, 16])), (dann, "think", J(yaw=-12, look=[-16, 12])), (dur, "shock", J(yaw=-10, look=[-14, 14])), (lic - .05, "fly", J(yaw=-20, roll=-14, legs="fly", fl=1.6, look=[-14, 12])), (los, "up", J(yaw=-10, look=[-12, 16])),
                  (s0["tv"] - .1, "fly", J(yaw=30, roll=22, legs="fly", fl=1.8, look=[20, 8])), (es - .1, "point", J(yaw=16, look=[22, 14])), (dach, "shock", J(yaw=16, look=[22, 16])), (und - .1, "side", J(yaw=16, look=[22, 8])), (rsc, "think", J(yaw=16, look=[22, 10], tilt=8)), (gen, "shock", J(yaw=16, look=[24, 8])), (ox2 - .15, "talk", J(yaw=12, look=[10, 6])), (urg - .1, "point", J(yaw=16, look=[16, 10])), (cool - .1, "up", J(yaw=4, look=[2, 6])),
                  (s0["expand"] - .1, "wave", J(yaw=20, look=[20, 12])), (heut, "fly", J(yaw=34, roll=22, legs="fly", fl=1.8, look=[18, 10])), (imm - .05, "fly", J(yaw=40, roll=40, pitch=-8, legs="fly", fl=2.6, look=[16, 6])), (war - .15, "shrug", J(yaw=0, look=[0, 16], tilt=8)), (nie, "shrug", J(yaw=-6, look=[-4, 6], tilt=-8)),
                  (s0["center"] - .1, "point", J(yaw=16, look=[20, 12])), (ckn - .05, "hips", J(yaw=14, look=[18, 12])), (ueb - .1, "shock", J(yaw=8, look=[6, 16])), (gle, "up", J(yaw=6, look=[4, 14])), (also - .05, "point", J(yaw=16, look=[18, 12])), (wo, "side", J(yaw=14, look=[20, 12])), (sitz, "shock", J(yaw=16, look=[22, 14])), (ox3 - .15, "shock", J(yaw=0, look=[0, 4], legs="tuck")), (auf3 - .1, "shrug", J(yaw=8, look=[0, -8], legs="tuck")), (sofa - .05, "shock", J(yaw=-4, look=[0, 6], legs="tuck")), (T - 1.1, "side", J(yaw=22, look=[26, 6]))],
            pos=[(0, (165, 1165, .50)), (cut - .05, (130, 1165, .42), .5), (letz - .1, (200, 1165, .50), .5), (dich - .3, (540, 1190, .76), .4, "back"), (s0["nobang"] - .15, (925, 1165, .46), .5), (r0 - .1, (935, 1165, .42), .5), (dough - .15, (125, 1165, .44), .5), (s0["age"] - .15, (925, 1165, .48), .5), (wae - .15, (170, 1165, .50), .5), (silv - .1, (140, 1165, .46), .5), (ox1 - .30, (560, 1190, .76), .45, "back"),
                 (s0["hot"] - .15, (135, 1165, .46), .5), (kern - .2, (570, 1165, .36), .5), (s0["atoms"] - .15, (540, 1165, .36), .5), (s0["tv"] - .15, (170, 1165, .46), .5), (und - .15, (105, 1165, .40), .5), (ox2 - .30, (215, 1190, .76), .45, "back"), (s0["expand"] - .15, (170, 1165, .44), .5), (imm - .1, (210, 1120, .48), .6), (war - .2, (540, 1165, .33), .5), (s0["center"] - .15, (120, 1165, .42), .5), (also - .05, (150, 1165, .46), .5), (wo, (185, 1165, .42), .5), (ox3 - .30, (470, 915, .58), .45, "back"), (T - 1.25, (165, 1165, .50), .6)],
            face=[(0, "happy"), (rau, "wow"), (ste, "think"), (rest, "wow"), (urk + .3, "joy"), (l7, "joy"), (letz, "think"), (betr, "happy"), (dich, "joy"), (s0["nobang"], "wow"), (kein, "meh"), (raum, "happy"), (aus, "wow"), (dough, "happy"), (ros, "love"), (auf_, "wow"), (ausein, "joy"), (s0["age"], "joy"), (n13, "wow"), (alt, "joy"), (wae, "think"), (wir, "happy"), (silv, "wow"), (elf, "think"), (mitt + .2, "joy"), (ox1 - .1, "wow"), (keine, "joy"), (falt + .3, "love"),
                  (s0["hot"], "wow"), (heis, "sad"), (kern, "think"), (n15, "meh"), (mio + .2, "wow"), (s0["atoms"], "think"), (ent, "wow"), (n380, "joy"), (dann, "think"), (dur, "wow"), (los, "joy"), (s0["tv"], "joy"), (unt, "love"), (es, "think"), (dach, "wow"), (und, "happy"), (rsc, "think"), (gen, "wow"), (dli, "love"), (ox2 - .1, "wow"), (cool - .1, "joy"), (s0["expand"], "happy"), (imm, "wow"), (war, "think"), (nie, "meh"), (s0["center"], "think"), (ckn, "meh"), (ueb, "wow"), (gle, "joy"), (also, "happy"), (sitz, "wow"), (sofa + .5, "joy"), (T - .9, "happy")],
            hops=[rau + .02, urk + .05, cut + .1, dich + .02, s0["nobang"] + .15, kein + .02, aus + .1, auf_, alt + .05, silv + .05, mitt + .35, ox1 + .05, falt + .05, heis, n15 + .1, ent + .5, dur + .05, dach + .05, gen + .05, ox2 + .05, cool, war, gle + .05, sitz + .15, ox3 + .05, sofa + .05], spins=[(anf, .7), (los + .1, .7), (T - .75, .6) if False else (gle + .35, .6)], props=[]),
        sfx=[(.02, "glitch", .20), (.05, "whoosh", .22), (rau, "glitch", .22), (rest - .5, "riser", .24), (urk, "impact", .45), (urk + .03, "sparkle", .28), (cut - .2, "whoosh", .32), (cut + .05, "impact", .45), (fak, "pop", .28)] + [(fak - .25 + i * .11, "pop", .16) for i in range(7)] + [(letz - .1, "whoosh", .24), (letz + .15, "hit", .26), (dich - .05, "impact", .42), (dich, "ding", .30),
             (s0["nobang"] + .1, "explosion", .34), (kein - .03, "wrong", .28), (kein, "hit", .40), (r0 - .1, "whoosh", .28), (raum, "riser", .20), (aus + .1, "sparkle", .28), (dough - .1, "whoosh", .24)] + [(dough + .12 + i * .07, "pop", .15) for i in range(8)] + [(geht, "boing", .22), (auf_ + .05, "boing", .20), (rueck, "whoosh", .22), (ausein, "ding", .28),
             (s0["age"] + .45, "hit", .32), (n13 - .2, "tick_loop", .18, 1.1), (n13 + .9, "ding", .30), (alt, "correct", .28), (wae - .1, "whoosh", .24), (wae + .1, "tick_loop", .24, silv - wae - .3), (men + .2, "hit", .24), (men + .3, "oxi_blip", .16), (silv - .05, "whoosh", .28), (silv + .05, "impact", .36), (elf - .05, "tick_loop", .20, .9), (elf - .1, "pop", .26), (mitt + .25, "rocket", .20), (mitt + .32, "explosion", .16), (mitt + .4, "sparkle", .32), (ox1 - .15, "oxi_blip", .24), (ox1 + .12, "pop", .26), (falt - .05, "ding", .30), (falt, "sparkle", .30),
             (s0["hot"] + .1, "explosion", .34), (s0["hot"] + .12, "impact", .40), (bio - .4, "riser", .22), (heis, "hit", .36), (heis + .1, "crack", .30), (kern - .15, "whoosh", .24), (kern + .2, "riser", .16), (son, "pop", .24), (n15, "hit", .30), (mio, "ding", .22),
             (s0["atoms"] + .1, "space_ambience_loop", .20, 3.5)] + [(n380 + .82 + i * .09, "pop", .26) for i in range(5)] + [(n380 + .55, "ding", .30), (dur - .2, "whoosh", .34), (dur + .1, "sparkle", .28), (lic - .05, "whoosh", .34), (los - .02, "impact", .42), (los + .02, "sting", .20),
             (s0["tv"] + .15, "whoosh", .26), (li2, "sparkle", .26), (unt, "ding", .24), (es - .2, "whoosh", .28), (dach - .02, "impact", .36), (dach, "radio", .22), (und - .1, "hit", .26), (rsc - .05, "glitch", .24), (gen - .1, "whoosh", .22), (dli, "sparkle", .34), (dli + .02, "ding", .24), (ox2 - .15, "oxi_blip", .24), (ox2 + .4, "pop", .26), (urg, "impact", .26), (cool, "correct", .30),
             (s0["expand"] + .3, "whoosh", .22), (heut, "pop", .24), (imm - .3, "riser", .28), (imm, "rocket", .26), (schn, "whoosh", .34), (war - .1, "hit", .34), (war, "boing", .22), (nie, "wrong", .18), (nie + .1, "pop", .22),
             (cur + .05, "hit", .34), (ckn, "wrong", .28), (ckn + .02, "hit", .28)] + [(ueb - .1 + i * .08, "pop", .18) for i in range(8)] + [(gle, "impact", .42), (gle + .03, "sparkle", .34), (also - .05, "riser", .22), (also + .3, "whoosh", .32), (dort + .2, "whoosh", .26), (sitz + .08, "impact", .46), (ox3 - .12, "oxi_jump", .26), (sofa, "boing", .24), (sofa + .02, "sparkle", .22), (T - 1.25, "whoosh", .28), (T - .85, "glitch", .20)])
