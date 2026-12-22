"""Das erste Foto eines Schwarzen Lochs (Umbau in 3D, 22.12.2026), Geschichte ohne Zaehler. Klammer: Sofortbild mit dem Ring am Anfang und am Schluss, dazwischen der Donut.
Echt gerechnet: die acht Teleskope stehen an ihren wirklichen Orten, die vier Monde zeigen die Phasen vom 5., 6., 10. und 11. April 2017, elf Sonnensysteme (Neptunbahn 60 AE) passen in den Schatten (667 AE).
Der Ring ist eine eigene, lebendige Zeichnung nach dem EHT-Bild (Radiowellen, eingefaerbt), kein Originalfoto."""
import math, cv2, numpy as np
import bausteine, stage3d as S3
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, Spr
sn, cs, pi = math.sin, math.cos, math.pi
GOLD = (90, 205, 255)      # Spurfarbe (BGR)
def zahl(n):
    s = str(int(n)); o = ""
    while len(s) > 3: o = "'" + s[-3:] + o; s = s[:-3]
    return s + o

# ---- der Ring: Leuchtband mit hellem Bogen unten, Gas stroemt im Kreis, innen dunkler Schatten
_N = 320; _yy, _xx = (np.mgrid[0:_N, 0:_N].astype(np.float32) - _N / 2 + .5) / (_N / 4); _r = np.hypot(_xx, _yy); _th = np.arctan2(_yy, _xx); _G = {}
def _wab(seed):
    g = np.random.default_rng(seed); n = np.zeros((128, 512), np.float32)
    for c, k in ((4, 1.), (8, .6), (16, .35), (32, .2)): q = g.random((c, c * 2)).astype(np.float32); q = np.pad(q, ((1, 1), (2, 2)), mode="wrap"); b = cv2.resize(q, (512 * (c * 2 + 4) // (c * 2), 128 * (c + 2) // c), interpolation=cv2.INTER_CUBIC); x = 512 * 2 // (c * 2); y = 128 // c; n += k * b[y:y + 128, x:x + 512]
    n -= n.min(); return n / n.max()
_W = _wab(4); _cx = np.array([0, .10, .28, .52, .78, 1.0]); _cc = np.array([(0, 0, 0), (70, 10, 4), (190, 52, 6), (255, 138, 22), (255, 214, 96), (255, 250, 220)], np.float32)
def ringspr(t, b=0.):
    """b = Unschaerfe 0..1"""
    k = (int(t * 30), round(b, 2))
    if k not in _G:
        if len(_G) > 8: _G.clear()
        w = .17 + .22 * b; q = np.where(_r < 1, (_r - 1) / w, (_r - 1) / (w * 1.45)); I = np.exp(-q * q); az = .34 + .66 * (.5 + .5 * np.sin(_th + .35)) ** 1.1 + .22 * np.exp(-((np.angle(np.exp(1j * (_th - 2.45)))) / .45) ** 2)
        mx = (((_th / (2 * pi) + .5) * 512 - t * 62 + 40 * _r) % 511).astype(np.float32); my = np.clip(_r * 60, 0, 126).astype(np.float32); f = cv2.remap(_W, mx, my, cv2.INTER_LINEAR); sp = 1 - .55 * (1 - f) * (1 - .6 * b); v = np.clip(I * az * sp * 1.18, 0, 1); C = np.stack([np.interp(v, _cx, _cc[:, i]) for i in (2, 1, 0)], -1)
        a = np.maximum(np.clip(v * 2.6, 0, 1), .97 * np.clip((1.04 - _r) / .16, 0, 1)) * 255; _G[k] = Spr(np.dstack([np.minimum(C, a[..., None]), a]), True)
    return _G[k]
def ring(P, x, y, R, b=0., a=1., rot=0., glut=.8):
    if R < 1.5 or a < .01: return
    glut and P.halo(x, y, R * 2.7, (255, 120, 40), glut * a * .8); X, Y, z = P.xy(x, y); S3.blit(P.img, ringspr(P.t, b), X, Y, 4 * R * z / _N, rot, a)
def dreh(x, y, dx, dy, rot): c, s = cs(math.radians(rot)), sn(math.radians(rot)); return x + dx * c - dy * s, y + dx * s + dy * c
def foto(P, x, y, s, rot=0., dev=1., b=0.):      # Sofortbild; dev = entwickelt 0..1
    if s < .02: return
    P.halo(x, y - 60 * s, 760 * s, (255, 130, 50), .55 * dev); P.p("sofortbild", x, y, s, None, rot=rot, sh=.5); a, c = dreh(x, y, 0, -79 * s, rot); ring(P, a, c, 176 * s, b + .9 * (1 - dev), dev, rot, .35 * dev)
def bild(P, x, y, s, a=1., b=0.):      # Monitor mit Ring
    if s < .02: return
    P.p("monitor", x, y, s, None, sh=.4); ring(P, x, y - 117 * s, 128 * s, b, a, 0, .4 * a)

# ---- M87: elliptische Riesengalaxie mit Strahl; Sonnensystem von oben
def _m87():
    n = 700; y, x = (np.mgrid[0:n, 0:n].astype(np.float32) - n / 2) / (n / 2); d = np.hypot(x, y * 1.12); g = np.random.default_rng(3); I = np.exp(-d / .16) * 1.7 + np.exp(-(d / .42) ** 1.2) * .80; I *= np.clip((1 - d) * 3, 0, 1); C = I[..., None] * np.array([1., .80, .52]) + np.exp(-(d / .05) ** 2)[..., None] * np.array([1, .95, .85])
    S = np.zeros((n, n), np.float32); m = 900; r = np.abs(g.normal(0, .36, m)); a = g.uniform(0, 6.283, m); u, v = (n / 2 + r * np.cos(a) * n / 2).astype(int), (n / 2 + r * np.sin(a) * n / 2).astype(int); k = (u > 2) & (u < n - 2) & (v > 2) & (v < n - 2) & (r < .9); S[v[k], u[k]] = g.uniform(.4, 1.4, k.sum()); C += (cv2.GaussianBlur(S, (0, 0), 1.1) * 5)[..., None] * np.array([1, .9, .7])
    L = x * cs(-.62) + y * sn(-.62); Q = -x * sn(-.62) + y * cs(-.62); C += (np.where(L > 0, np.exp(-(Q / (.010 + .022 * L)) ** 2) * np.exp(-L / .42) * np.clip(L * 30, 0, 1), 0) * (1 + .5 * np.sin(L * 46)))[..., None] * np.array([.65, .85, 1.5]) * 1.3; C = 1 - np.exp(-C * 1.5); al = C.max(-1); return Spr(np.dstack([C[..., ::-1] * 255, al * 255]), True)
_sp = {}
def m87(P, x, y, R, a=1.):
    if "m" not in _sp: _sp["m"] = _m87()
    X, Y, z = P.xy(x, y); P.halo(x, y, R * 1.6, (255, 190, 110), .22 * a); S3.blit(P.img, _sp["m"], X, Y, 2 * R * z / 700, 0, a)
PLA = (((170, 160, 150), 7), ((240, 210, 150), 10), ((90, 160, 255), 11), ((240, 110, 70), 9), ((230, 180, 130), 19), ((240, 215, 150), 17), ((150, 225, 235), 14), ((80, 120, 255), 14))
def sonnsys(P, x, y, R, a=1.):      # R = Neptunbahn; Bahnen gleichmaessig verteilt
    q = 3 if R > 90 else 2
    if q not in _sp:
        n = 720; im = np.zeros((n, n, 4), np.uint8); c = n // 2; cv2.circle(im, (c, c), c - 6, (70, 34, 22, 150), -1, cv2.LINE_AA)
        for i in range(8): r = int((c - 14) * (.17 + .83 * i / 7)); cv2.circle(im, (c, c), r, (255, 190, 150, 235), 3 if q == 3 else (12 if i == 7 else 5 if i % 2 else 1), cv2.LINE_AA)
        for i, (co, s) in enumerate(PLA): r = (c - 14) * (.17 + .83 * i / 7); b = i * 2.1 + .5; p = (int(c + r * cs(b)), int(c + r * sn(b))); cv2.circle(im, p, int(s * (1.5 if q == 3 else 2.5)), co[::-1] + (255,), -1, cv2.LINE_AA)
        cv2.circle(im, (c, c), 34 if q == 3 else 48, (90, 215, 255, 255), -1, cv2.LINE_AA); _sp[q] = Spr(im)
    X, Y, z = P.xy(x, y); P.halo(x, y, R * 1.5, (120, 160, 255), .35 * a); S3.blit(P.img, _sp[q], X, Y, 2 * R * z / 720, P.t * (26 if R < 90 else 64), a)

# ---- Globus mit den acht Teleskopen (Laenge, Breite, Versatz)
def ort(lo, la, X, Y, R, lon0, lat0, h=1.):
    a, b, c = math.radians(lo - lon0), math.radians(la), math.radians(lat0); x = cs(b) * sn(a) * h; y = (cs(c) * sn(b) - sn(c) * cs(b) * cs(a)) * h; z = (sn(c) * sn(b) + cs(c) * cs(b) * cs(a)) * h; k = R * math.sqrt(35) / (6 - z); return X + x * k, Y - y * k
TEL = (("Chile", -67.75, -23.0, -26, 6), ("", -67.75, -23.0, 34, -4), ("Mexiko", -97.3, 19.0, 0, 0), ("Arizona", -109.9, 32.7, 0, 0), ("Hawaii", -155.5, 19.8, -22, -8), ("", -155.5, 19.8, 30, 10), ("Spanien", -3.4, 37.1, 0, 0), ("Südpol", 0, -90, 0, 10))
LAB = {"Chile": (-128, 26), "Mexiko": (92, 30), "Arizona": (-30, -128), "Hawaii": (0, 74), "Spanien": (10, -124), "Südpol": (126, 34)}

def direct(V):
    w = V.wt; lt = V.lt; s0 = {c["key"]: c["start"] for c in V.scenes}; s1 = {c["key"]: c["end"] for c in V.scenes}; T = V.dur; J = lambda **k: k
    ers, fot, swz, loc, und, fas, unm, ox1, don1 = w("hook", 0, "erste"), w("hook", 0, "Foto"), w("hook", 0, "Schwarzen"), w("hook", 0, "Lochs"), w("hook", 0, "Und"), w("hook", 0, "fast"), w("hook", 0, "unmöglich"), lt("hook", 1), w("hook", 1, "Donut")
    n55, mio, ljr, ent, z2, n65, mrd, swe, son = w("ziel", 0, "55"), w("ziel", 0, "Millionen"), w("ziel", 0, "Lichtjahre"), w("ziel", 0, "entfernt"), lt("ziel", 1), w("ziel", 1, "6,5") if False else w("ziel", 1, 3), w("ziel", 1, "Milliarden"), w("ziel", 1, "schwer"), w("ziel", 1, "Sonne")
    hie, win, wie, don2, mon = w("donut", 0, "hier"), w("donut", 0, "winzig"), w("donut", 0, "wie"), w("donut", 0, "Donut"), w("donut", 0, "Mond")
    kei, te1, gro, als, n8, te2, wel, zus, z3, wir, ein1, sog, erd = w("erde", 0, "Kein"), w("erde", 0, "Teleskop"), w("erde", 0, "genug"), w("erde", 0, "Also"), w("erde", 0, "8"), w("erde", 0, "Teleskope"), w("erde", 0, "Welt"), w("erde", 0, "zusammen"), lt("erde", 1), w("erde", 1, "wirkten"), w("erde", 1, "ein"), w("erde", 1, "gross"), w("erde", 1, "Erde")
    apr, a17, pas, ueb, wet, vie, nae, rei = w("nacht", 0, "April"), w("nacht", 0, "2017"), w("nacht", 0, "passte"), w("nacht", 0, "überall"), w("nacht", 0, "Wetter"), w("nacht", 0, "Vier"), w("nacht", 0, "Nächte"), w("nacht", 0, "reichten")
    dat, rie, fpl, per, flu, ver, fst, hal, ton, ox2, nic, ema = w("daten", 0, "Datenmenge"), w("daten", 0, "riesig"), w("daten", 0, "Festplatten"), w("daten", 0, "per"), w("daten", 0, "Flugzeug"), w("daten", 0, "verschickte"), lt("daten", 1), w("daten", 1, "halbe"), w("daten", 1, "Tonne"), lt("daten", 2), w("daten", 2, "Nicht"), w("daten", 2, "E-Mail") if False else w("daten", 2, 4)
    spo, ach, mot, spa, dor, wtr, kfl, flz = w("pol", 0, "Südpol"), w("pol", 0, "acht"), w("pol", 0, "Monate"), w("pol", 0, "später"), w("pol", 0, "Dort"), w("pol", 0, "Winter"), w("pol", 0, "kein"), w("pol", 0, "Flugzeug")
    rec, t4, str_, get, kns, abs_, all4, fan, den, rin = w("teams", 0, "rechneten"), w("teams", 0, "vier"), w("teams", 0, "streng"), w("teams", 0, "getrennt"), w("teams", 0, "Keines"), w("teams", 0, "abschreiben"), w("teams", 0, "Alle"), w("teams", 0, "fanden"), w("teams", 0, "denselben"), w("teams", 0, "Ring")
    b19, sah, gan, wlt = w("bild", 0, "2019"), w("bild", 0, "sah"), w("bild", 0, "ganze"), w("bild", 0, "Welt")
    leu, hei, gas, dun, sch, slo, z4, n88, pla, meh, zeh, neb, hin = w("ring", 0, "Leuchten"), w("ring", 0, "heisses"), w("ring", 0, "Gas"), w("ring", 0, "Dunkle"), w("ring", 0, "Schatten"), w("ring", 0, "Schwarzen"), lt("ring", 1), w("ring", 1, "8"), w("ring", 1, "Planeten"), w("ring", 1, "mehr"), w("ring", 1, "zehnmal"), w("ring", 1, "nebeneinander"), w("ring", 1, "hinein"); da2 = w("ring", 0, 5)
    hif, kom, nie, her, ox3, don3, ess, nit = w("ende", 0, "hineinfällt"), w("ende", 0, "kommt"), w("ende", 0, "nie"), w("ende", 0, "heraus"), lt("ende", 1), w("ende", 1, "Donut"), w("ende", 1, "esse"), w("ende", 1, "nicht")
    def pfeil(P, x, y, x2, y2, th, col, a=1.):
        d = math.hypot(x2 - x, y2 - y)
        if d < 12 or a < .25: return
        ux, uy = (x2 - x) / d, (y2 - y) / d; k = th * 2.6; P.trail([(lerp(x, x2 - ux * k * .5, i / 6), lerp(y, y2 - uy * k * .5, i / 6)) for i in range(7)], col, th, a); X, Y, z = P.xy(x2, y2); q = np.array([(X, Y), (X - ux * k * z - uy * k * .62 * z, Y - uy * k * z + ux * k * .62 * z), (X - ux * k * z + uy * k * .62 * z, Y - uy * k * z - ux * k * .62 * z)]); cv2.fillPoly(P.img, [np.int32(q * 16)], tuple(float(c) for c in col), cv2.LINE_AA, 4)

    # ---------------------------------------------------------------- Hook: Sofortbild entwickelt sich; fast unmoeglich; Donut
    def hook(P, t, oxi):
        m = back((t - ox1 + .15) / .5, 1.3) if t > ox1 - .15 else 0; dev = ss(-.4, swz - .1, t); x, y, s = lerp(540, 262, m), lerp(742, 615, m) + 7 * sn(t * 1.8), lerp(.76, .47, m); rot = -3 + 2.5 * sn(t * 1.3) - 5 * m + 9 * sn(t * 24) * math.exp(-max(0, t - unm) * 5) * (t > unm) * .5
        P.strahlen(x, y, 900 * (1 - .4 * m), (255, 150, 70), 14, .30 + .15 * dev, 12); foto(P, x, y, s, rot, dev)
        for i in range(16): u = (t * .30 + i * .0618 * 7) % 1; b = i * 2.4; d = 380 + 420 * u; P.halo(x + cs(b) * d, y + sn(b) * d * 1.1, 20 + 10 * (i % 3), (255, 190, 110), .8 * sn(pi * u))
        P.burst(540, 700, .28, 46, "spark", 820, 1., 2)
        P.word("DAS ERSTE FOTO", 540, 285, 122, -.6, swz - .35, "cream", .02, shine=fot); P.word("SCHWARZES LOCH", 540, 285, 118, swz - .1, fas - .25, "gold", .015, "pop"); P.burst(540, 690, loc, 40, "spark", 760, .9, 3)
        P.stempel("FAST UNMÖGLICH", 425, 985, unm - .05, ox1 - .2, "rot", 72, -6)
        if t > ox1 - .1:
            q = back((t - don1 + .28) / .45, 1.9) if t > don1 - .28 else 0; X, Y = 812, 600 + 9 * sn(t * 2.1 + 1); P.halo(X, Y, 420 * min(1, q), (255, 120, 180), .6); P.p("donut", X, Y, .50 * q, None, rot=20 * sn(t * 1.7)); P.word("=", 545, 520, 190, don1 - .02, None, "cream", 0, "pop"); P.word("EIN DONUT?!", 540, 300, 142, don1 - .1, None, "gold", .02, "pop"); P.burst(X, Y, don1 - .1, 32, "confetti", 520, 1.3, 4, g=500)
        oxi()

    # ---------------------------------------------------------------- Ziel: Flug zur Galaxie M87; Sonnen stuerzen hinein
    def ziel(P, t, oxi):
        s = s0["ziel"]
        if t < z2 + .15:
            o = ein((t - z2 + .2) / .35, 2); u = ss(s + .15, ljr + .15, t); z = 1 + .5 * o; ex, ey, er = lerp(230, 130, u) - 500 * o, lerp(900, 1010, u), lerp(190, 105, u); gx, gy, gR = lerp(850, 720, u), lerp(420, 640, u), lerp(70, 330, u) * (1 + 1.4 * o)
            m87(P, gx, gy, gR, 1 - o); P.planet("earth", ex, ey, er, lon=t * 16 - 20, lat=14, sun=(-35, 22), glow=(110, 170, 255)); pt = lambda v: (lerp(ex, gx, v) - 60 * sn(pi * v), lerp(ey, gy, v) - 120 * sn(pi * v))
            P.trail([pt(i / 30) for i in range(31)], (200, 150, 120), 6, .6 * (1 - o)); q = ss(n55 - .25, ent, t); q > 0 and (P.trail([pt(max(0, q - .35 + .03 * i)) for i in range(12)], GOLD, 34, (1 - o) * (1 - .75 * ss(ent, ent + .4, t))), P.halo(*pt(q), 150, (255, 225, 150), (1 - o) * (1 - .8 * ss(.9, 1, q))))
            P.count(f"{int(55 * ss(n55 - .3, mio + .15, t) + .01)} Mio.", 540, 300, 210, n55 - .3, z2 - .2, "gold"); P.word("LICHTJAHRE", 540, 445, 128, ljr - .12, z2 - .2, "cream", .015, "pop"); P.tag("Galaxie M87", 770, 925, 50, "blau", s + .25, z2 - .2); P.tag("du bist hier", 215, 1105, 44, "weiss", s + .15, n55 - .1); P.burst(gx, gy, ent, 26, "spark", 480, .9, 6)
        if t > z2 - .15:
            k = eout((t - z2 + .15) / .55); X, Y = 540, 770; P.p("schwarzes_loch", X, Y, 1.02 * k * (1 + .05 * ss(n65, son, t)), None, sh=0)
            for i in range(22):      # Sonnen auf Spiralbahnen
                u = (t * .42 + i / 22) % 1; e = ss(z2 + .1, z2 + .5, t); b = i * 2.39996 + 5.5 * u ** 1.6; d = lerp(620, 60, u ** 1.35); x, y = X + d * cs(b), Y + d * .62 * sn(b); r = lerp(46, 6, u ** 1.2); al = ss(0, .10, u) * (1 - ss(.90, 1, u)) * e
                if al > .02: pt = lambda v: (lambda D, B: (X + D * cs(B), Y + D * .62 * sn(B)))(lerp(620, 60, max(0, v) ** 1.35), i * 2.39996 + 5.5 * max(0, v) ** 1.6); P.trail([pt(u - .09 + .012 * j) for j in range(8)], (70, 180, 255), r * .7, .7 * al); P.halo(x, y, r * 2.4, (255, 190, 80), .7 * al); P.planet("sun", x, y, r, lon=t * 40 + i * 30, a=al)
            P.count(zahl(6.5e9 * eout((t - n65 + .3) / max(.6, mrd - n65 + .75), 2.4)) if t < mrd + .5 else "6'500'000'000", 540, 300, 168, n65 - .3, None, "gold", maxw=960); P.word("SONNEN SCHWER", 540, 422, 100, swe - .1, None, "cream", .015, "pop"); P.p("sun_" if False else "star", 0, 0, .001, None) if False else None; P.burst(X, Y, son, 50, "spark", 820, 1., 7)
        oxi()

    # ---------------------------------------------------------------- Donut auf dem Mond
    def donut(P, t, oxi):
        s = s0["donut"]
        if t < wie + .12:
            q = ss(hie - .15, win + .35, t); o = ein((t - wie + .15) / .25, 2); P.planet("earth", 540, 1620 + 500 * o, 640, lon=8 + t * 4, lat=40, sun=(-30, 30), glow=(110, 170, 255)); R = lerp(230, 5, q); y = lerp(650, 480, q); ring(P, 540, y, R, 0, 1 - o); q > .5 and P.halo(540, y, 60 + 22 * sn(t * 9), (255, 170, 80), ss(.5, 1, q) * (1 - o))
            P.p("telescope", 760, 985 + 700 * o, .72, s + .05, anchor="foot", inn="drop", flip=True, rot=-14); k = ss(win, win + .3, t) * (1 - o); k > .02 and P.bahn(540, y, 90 + 8 * sn(t * 6), 1., (255, 214, 110), .9 * k, 1., 6); k > .02 and pfeil(P, 330, y + 130, 440, y + 62, 13, (90, 205, 255), k)
            P.word("WINZIG!", 540, 300, lerp(230, 130, ss(win, win + .5, t)), win - .08, wie - .1, "cream", .02, "pop")
        if t > wie - .12:      # Mondboden mit Donut; dann weg vom Mond
            f = ein((t - mon + .10) / .55, 2.2); z = 1 - .55 * f
            if f < .45:
                g = lambda x, y: (540 + (x - 540) * z, 800 + (y - 800) * z); a = 1 - ss(.10, .42, f); yo = 700 * (1 - eout((t - wie + .12) / .35)); x, y = g(540, 1347 + yo); P.p("moonfloor", x, y, 1.08 * z, None, sh=0, a=a)
                e = t - don2 + .10; fall = cl(e / .28); yd = lerp(-300, 985, fall ** 2) if e < .28 else 985 - 60 * abs(sn((e - .28) * 8)) * math.exp(-(e - .28) * 4)
                if e > 0: x, y = g(655, yd); P.halo(x, y, 210 * z, (255, 130, 190), .8 * a); P.p("donut", x, y, .20 * z, None, rot=(1 - fall) * 120 + 5 * sn(t * 3), a=a); pfeil(P, *g(655, 850), *g(655, 905 + 8 * sn(t * 8)), 11, (90, 205, 255), a * (e > .4)) if False else None; [P.p("wolke", *g(655 + sg * (70 + 170 * u), 1040 - 50 * u + 14 * (i % 3)), (.10 + .16 * u) * z, None, a=.7 * (1 - u) * a, sh=0) for i in range(8) for sg in (-1, 1) for u in [(e - .28 - i * .02) / .8] if 0 < u < 1]
                x, y = g(330, 1085 + yo); P.p("buzz_hop", x, y, 1.0 * z, None, anchor="foot", fps=22, a=a); P.tag("8 cm", *g(660, 800), 66, "orange", don2 + .25, mon - .12)
            if f > .02: R = lerp(1300, 225, eout((t - mon + .10) / .65, 2.2)); q = ss(.02, .30, f); P.planet("moon", 540, 700 + 1100 * (1 - ss(0, 1, (1300 - R) / 1075)), R, lon=20 + t * 6, lat=10, sun=(-35, 20), a=q, glow=(200, 210, 255)); u = back((t - mon - .22) / .4, 1.8) if t > mon + .22 else 0; P.p("pin", 565, 640, .42 * u, None, anchor="foot"); u > .3 and P.p("donut", 700, 470 + 6 * sn(t * 3), .22 * u, None, rot=10 * sn(t * 2)); P.tag("384'000 km weit weg", 440, 1000, 52, "blau", mon + .28)
            P.word("DONUT", 540, 300, 210, don2 - .05, mon - .15, "gold", .03, "pop"); P.word("AUF DEM MOND", 540, 300, 138, mon - .08, None, "cream", .02, "pop"); P.burst(655, 985, don2 + .18, 26, "spark", 420, .8, 8)
        oxi()

    # ---------------------------------------------------------------- Erde: zu klein; acht Teleskope; eine Riesenschuessel
    GL = (540, 790, 312, -79, -8)
    def erde(P, t, oxi):
        s = s0["erde"]
        if t < als + .15:
            o = -1300 * ein((t - als + .22) / .35, 2)
            for i, (nm, x, y, sc, tt, fl) in enumerate((("telescope", 205, 1060, .62, s + .02, False), ("hubble", 540, 620, .74, s + .22, False), ("radioteleskop", 845, 1075, .62, s + .42, False))):
                P.halo(x + o, y - 170 * (nm != "hubble"), 260, (120, 190, 255), .5 * ss(tt, tt + .3, t)); P.p(nm, x + o, y, sc, tt, anchor=None if nm == "hubble" else "foot", inn="drop"); P.stempel("ZU KLEIN", x + o, y - (230 if nm != "hubble" else -20), gro - .10 + i * .13, None, "rot", 56, (-10, 6, -6)[i])
            P.word("KEINES REICHT", 540, 300, 134, kei - .05, als - .2, "cream", .018, "pop")
        if t > als - .2:
            k = back((t - als + .2) / .55, 1.3); X, Y, R, lo, la = GL; g = ss(z3 - .15, ein1 + .1, t); Y = lerp(Y, 755, g); R = lerp(R, 292, g) * k; G = (X, Y, R, lo + 1.5 * sn(t * .8), la); P.planet("earth", X, Y, R, lon=G[3], lat=la, sun=(-20, 18), glow=(110, 170, 255)); n = 0; PT = []
            for i, (nm, lo_, la_, dx, dy) in enumerate(TEL):
                tt = n8 - .35 + i * (wel - n8 + .15) / 8; x, y = ort(lo_, la_, *G); x += dx * R / 325; y += dy * R / 325; PT.append((x, y)); e = back((t - tt) / .35, 2.0) if t > tt else 0; n += t > tt
            zs = ss(zus - .15, zus + .45, t)
            if zs > .02:      # alle miteinander verbunden, Daten laufen
                for a, b in ((0, 2), (2, 3), (3, 4), (0, 6), (6, 2), (0, 7), (7, 4), (7, 6), (3, 6), (0, 4)):
                    (x0, y0), (x1, y1) = PT[a], PT[b]; mx, my = (x0 + x1) / 2, (y0 + y1) / 2; f = 1 + .30 * (1 - math.hypot(mx - X, my - Y) / R); qx, qy = X + (mx - X) * f, Y + (my - Y) * f; bz = lambda v: ((1 - v) ** 2 * x0 + 2 * v * (1 - v) * qx + v * v * x1, (1 - v) ** 2 * y0 + 2 * v * (1 - v) * qy + v * v * y1); P.trail([bz(zs * j / 14) for j in range(15)], (70, 200, 255), 9, .95 * (1 - .55 * g)); v = (t * 1.3 + a * .37 + b * .19) % 1; zs > .9 and P.halo(*bz(v), 46, (255, 250, 210), .95)
            for i, (x, y) in enumerate(PT):
                tt = n8 - .35 + i * (wel - n8 + .15) / 8
                if t > tt: P.halo(x, y - 20, 90, (255, 190, 90), .85); P.p("dish", x, y + 24, .22 * (1 - .15 * g), tt, anchor="foot", inn="drop"); TEL[i][0] and P.tag(TEL[i][0], x + LAB[TEL[i][0]][0], y + LAB[TEL[i][0]][1], 34, "dunkel", tt + .06, z3 - .1); P.burst(x, y, tt + .26, 10, "spark", 150, .5, 10 + i)
            if t < z3: P.count(str(max(1, n)), 200, 325, 250, n8 - .35, z3 - .2, "gold"); P.word("TELESKOPE", 620, 320, 122, te2 - .1, z3 - .2, "cream", .015, "pop")
            if t > z3 - .1:      # Schuessel so gross wie die Erde
                q = back((t - ein1 + .30) / .6, 1.3) if t > ein1 - .30 else 0; P.p("riesenschuessel", X, Y, 2 * R * 1.13 / 920 * q, None, sh=0); sx, sy = 960, 330; ln = ss(ein1 + .15, ein1 + .5, t)
                for i in range(7):      # Radiowellen aus dem All
                    v = (t * 1.25 + i / 7) % 1; b = (i - 3) * 88; x, y = lerp(sx + b * .55 + 90, X + b * .62, v), lerp(sy - 120 + b * .55, Y + b * .62, v); ln > .02 and P.trail([(x + 90 * (1 - j / 6), y - 82 * (1 - j / 6)) for j in range(7)], (120, 210, 255), 15, .95 * ln * sn(pi * v))
                P.word("EIN TELESKOP", 540, 300, 142, ein1 - .1, sog - .15, "cream", .018, "pop"); P.word("SO GROSS WIE", 540, 268, 112, sog - .08, None, "cream", .012, "pop"); P.word("DIE ERDE", 540, 385, 150, erd - .18, None, "gold", .02, "pop"); P.dim(X - R, X + R, 1095, sog, None, .9); P.burst(X, Y, erd, 44, "spark", 760, 1., 9)
        oxi()

    # ---------------------------------------------------------------- Naechte: Wolken weg an allen sechs Orten; vier Monde
    INS = (("boden_wueste", "Chile 2x"), ("boden_lava", "Hawaii 2x"), ("boden_wueste", "Arizona"), ("boden_wiese", "Mexiko"), ("boden_schnee", "Spanien"), ("boden_eis", "Südpol"))
    def nacht(P, t, oxi):
        s = s0["nacht"]; o = 1500 * ein((t - vie + .32) / .35, 2)
        if t < vie + .1:
            for i, (bo, nm) in enumerate(INS):
                x, y = 210 + 350 * (i % 2), 580 + 256 * (i // 2) - o; tt = s + .02 + i * .06; k = back((t - tt) / .4, 1.6) if t > tt else 0; frei = ss(pas - .1 + i * .10, pas + .55 + i * .10, t)
                if k < .02: continue
                P.halo(x, y - 90, 190, (140, 190, 255), .55 * frei); P.p(bo, x, y - 8, .32 * k, None, sh=.3); P.p("radioteleskop", x, y - 18, .235 * k, None, anchor="foot", phase=i * .3); [P.p("star", x - 120 + 80 * j, y - 175 + 26 * ((j * 3 + i) % 3), .07 * frei, None, rot=20 * sn(t * 2 + j + i), sh=0) for j in range(4)]
                frei < .98 and [P.p("gewitterwolke", x + sd * 38 + sd * 230 * frei ** 1.5 + 8 * sn(t * 3 + i), y - 128 + 22 * (sd > 0), .33 * k, None, a=1 - ss(.55, .98, frei), sh=.2) for sd in (-1, 1)]; P.p("haken", x + 118, y - 60, .20, ueb - .05 + i * .07)
            [P.tag(nm, 210 + 350 * (i % 2), 580 + 256 * (i // 2) - o + 50, 34, "dunkel", s + .12 + i * .06) for i, (bo, nm) in enumerate(INS)]
            P.word("APRIL 2017", 540, 295, 150, apr - .15, ueb - .1, "gold", .02, "pop"); P.word("ALLES KLAR!", 540, 295, 150, wet - .2, vie - .2, "cream", .02, "pop")
        if t > vie - .2:
            P.burst(540, 760, rei, 40, "star", 700, 1.1, 12, size=.7)
            for i, (d, ph) in enumerate(((5, 70), (6, 56), (10, 12), (11, 0))):      # echte Mondphasen, zunehmend = rechts hell
                x, y = 300 + 480 * (i % 2), 600 + 340 * (i // 2); tt = vie - .18 + i * .15; k = back((t - tt) / .45, 1.8) if t > tt else 0; k > .02 and (P.halo(x, y, 290 * k, (190, 205, 255), .75), P.planet("moon", x, y, 118 * k, lon=8, lat=4, sun=(ph, 4)), P.eyes(x, y, 118 * k, "happy", t + i, (0, 0), ss(rei - .2, rei, t))); P.tag(f"{d}. April", x, y + 150, 46, "blau", tt + .12); P.p("haken", x + 105, y - 90, .24, rei - .25 + i * .10)
            P.word("4 NÄCHTE", 540, 310, 190, nae - .15, None, "gold", .02, "pop"); [P.p("star", 80 + (i * 263) % 940, 420 + (i * 197) % 700, .06 + .03 * (i % 3), None, rot=20 * sn(t * 2 + i), a=.55 + .45 * sn(t * 4 + i * 2), sh=0) for i in range(14)]
        oxi()

    # ---------------------------------------------------------------- Daten: Turm, Flugzeug, Waage, E-Mail
    def daten(P, t, oxi):
        s = s0["daten"]; c1 = fpl - .25; c2 = fst - .22
        if t < c1 + .1:
            o = -1300 * ein((t - c1 + .22) / .32, 2)
            for i in range(16):      # Festplatten fallen und stapeln sich
                sp, r = i % 4, i // 4; x = 165 + 250 * sp + 12 * sn(i * 5) + o; yz = 1090 - r * 152; tt = s + .0 + i * .078; e = t - tt
                if e > 0: f = min(1, e / .26); P.p("festplatte", x, lerp(-250, yz, f * f) - 18 * abs(sn((e - .26) * 11)) * math.exp(-(e - .26) * 6) * (e > .26), .32, None, rot=90 + 4 * sn(i * 7), frame=(i * 7) % 60)
            P.count(zahl(5e6 * eout((t - dat + .2) / .9, 2)), 540, 300, 190, dat - .2, c1 - .12, "gold", maxw=940); P.word("GIGABYTE", 540, 425, 122, dat + .35, c1 - .12, "cream", .015, "pop")
        if c1 - .2 < t < c2 + .25:      # Flugzeug zieht eine Kette Festplatten
            u = (t - c1 + .2) / (c2 - c1 + .45); o = 1500 * ein((t - c2 + .05) / .3, 2); X = lerp(-420, 790, eout(u * 1.8, 2.4)) + 40 * u + o; Y = 640 + 22 * sn(t * 2.2); P.halo(X, Y, 520, (255, 214, 150), .5)
            for i in range(9): v = (t * (.55 + .08 * (i % 3)) + i * .137) % 1; P.p("wolke", 1280 - 1600 * v, 470 + (i * 191) % 640, .22 + .12 * (i % 3), None, a=.85, sh=0)
            K = [(X - 185 - 135 * (i + 1), Y + 70 + 38 * sn(t * 4.2 - i * .9)) for i in range(5)]; P.trail([(K[-1][0] - 60, K[-1][1])] + K[::-1] + [(X - 170, Y + 16)], (240, 230, 220), 9, .9); [P.p("festplatte", x, y, .27, None, rot=8 * sn(t * 4 - i), phase=i * .2) for i, (x, y) in enumerate(K)]; P.p("flugzeug", X, Y, .76, None, rot=-4 + 2 * sn(t * 2)); P.word("PER FLUGZEUG", 540, 300, 140, per - .08, c2 - .1, "cream", .018, "pop"); P.tag("schneller als das Internet!", 410, 1040, 46, "blau", flu + .2, c2 - .1)
        if c2 - .1 < t < ox2 + .15:
            o = -1300 * ein((t - ox2 + .22) / .35, 2); hit = fst + .16; e = t - hit; yp = lerp(-500, 1110, cl((t - hit + .30) / .30) ** 2) if e < 0 else 1110 - 30 * abs(sn(e * 9)) * math.exp(-e * 5); P.halo(540 + o, 850, 560, (255, 170, 90), .5); P.p("waage", 540 + o, 1080, 1.0, c2 - .1, sh=.4); P.p("palette", 540 + o, yp, .72, None, anchor="foot"); P.count(f"{int(454 * eout((t - hit + .05) / .8, 2))} kg", 540, 320, 230, hit - .1, ox2 - .1, "gold"); P.burst(540, 1010, hit, 50, "spark", 760, .9, 14)
            [P.p("wolke", 540 + sg * (260 + 260 * u) + o, 1060 - 50 * u, .12 + .2 * u, None, a=.6 * (1 - u), sh=0) for i in range(5) for sg in (-1, 1) for u in [(e - i * .03) / .7] if 0 < u < 1]
        if t > ox2 - .2:
            P.p("laptop", 775, 900, .84, ox2 - .12); u = ss(ox2 + .1, ema, t); a = back((t - ema - .05) / .35, 2) if t > ema + .05 else 0
            for i in range(3): v = (t * 1.1 + i / 3) % 1; t < ema and P.p("envelope", lerp(420, 775, v), 800 - 330 * sn(pi * min(1, v * 1.02)), .16 + .12 * (1 - v), None, rot=-20 + 40 * v, a=sn(pi * v), sh=.2)
            X, Y, z = P.xy(790, 470); P.tag("E-Mail: 0 %", 540, 320, 70, "blau", ox2 + .05, ema); P.stempel("ANHANG ZU GROSS!", 540, 350, ema + .02, None, "rot", 80, -5); P.p("envelope", 770, 610 + 8 * sn(t * 3), .44, ema - .1, rot=-8 + 14 * sn(t * 26) * math.exp(-max(0, t - ema) * 4)); P.p("verbot", 770, 610 + 8 * sn(t * 3), .42, ema + .12)
        oxi()

    # ---------------------------------------------------------------- Suedpol: Polarnacht, acht Monate warten
    MO = ("APRIL", "MAI", "JUNI", "JULI", "AUGUST", "SEPTEMBER", "OKTOBER", "NOVEMBER", "DEZEMBER")
    def pol(P, t, oxi):
        s = s0["pol"]; hell = ss(mot - .1, spa + .15, t) * (1 - ss(dor - .1, dor + .4, t)); P.polarlicht(540, 330, 1300, 860, .75 * (1 - hell) + .1); g = eout((t - s) / .5)
        for i in range(26): u = (t * (.22 + .03 * (i % 4)) + i * .137) % 1; P.halo((i * 173 + 160 * u + t * 40) % 1120 - 20, 260 + 950 * u, 13 + 7 * (i % 3), (255, 255, 255), .9)
        yo = 500 * (1 - g); P.p("suedpolstation", 565, 850 + yo, .82, None, sh=.35); P.p("polstab", 95, 1115 + yo, .50, spo - .1, anchor="foot", inn="drop"); P.tag("Südpol", 565, 1105 + yo, 54, "blau", spo - .12, dor - .1); ka = dor - .15
        P.p("festplatte", 830, 1085, .40, s + .3, ka + 9, rot=8 + 3 * sn(t * 3), anchor=None); P.p("schneeflocke", 830, 1000, .10 + .16 * ss(ach, dor, t), ach - .1, rot=t * 30, sh=0)
        i = int(cl((t - ach + .05) / (spa + .12 - ach + .05), 0, .999) * 9)
        if ach - .2 < t < ka: P.p("kalender", 285, 480, .62, ach - .25, ka - .15, rot=-5 + 7 * sn(t * 30) * (t < spa)); P.tag(MO[i], 700, 505, 66, "orange" if i < 8 else "gruen", ach - .1, ka - .1, rot=3 * sn(t * 20) * (i < 8)); P.word(f"{min(8, i)} MONATE", 540, 290, 170, ach - .1, ka - .1, "gold", 0, "pop", fixed=True)
        if t > dor - .1:      # Flugzeug kommt, dreht um
            u = cl((t - dor + .1) / (kfl - dor + .1)); v = max(0, t - kfl); X = lerp(1350, 640, eout(u, 2)) + 900 * ein(v / 1.1, 2); Y = 500 + 14 * sn(t * 3) - 160 * ein(v / 1.1, 2); P.p("skiflugzeug", X, Y, .72, None, rot=-3 + 10 * sn(pi * cl(v / .5)), flip=v > .16); P.p("verbot", 560, 548, .74, kfl + .02, None, rot=4 * sn(t * 4)); P.word("−60 °C".replace("−", "-"), 540, 290, 170, wtr - .1, kfl - .1, "eis", .02, "pop"); P.word("KEIN FLUG!", 540, 290, 165, flz - .15, None, "rot", .02, "pop")
            for j in range(16): q = (t * 1.5 + j * .173) % 1; yy = 380 + (j * 97) % 760; P.trail([(1180 - 1500 * q + 22 * m, yy + 6 * sn(q * 9 + m)) for m in range(7, -1, -1)], (255, 250, 245), 7, .5 * ss(wtr - .2, wtr + .2, t))
        oxi()

    # ---------------------------------------------------------------- vier Teams hinter Vorhaengen
    FIG = ("forscherin", "professor", "ingenieurin", "forscher"); KB = ((278, 474), (802, 474), (278, 934), (802, 934)); KS = .57
    def teams(P, t, oxi):
        s = s0["teams"]
        for i, (x, y) in enumerate(KB):
            tt = s + .0 + i * .09; k = back((t - tt) / .42, 1.5) if t > tt else 0; zu = eout((t - str_ + .15 - i * .07) / .38, 3) if t > str_ - .15 + i * .07 else 0; auf = back((t - all4 + .02 - i * .11) / .5, 1.2) if t > all4 - .02 + i * .11 else 0; of = 1 - zu + auf; f = KS * k
            if k < .02: continue
            on = t > all4 - .1; auf > .1 and P.halo(x, y, 330 * auf, (255, 150, 60), .8); P.p("kabine", x, y, f, None, sh=.45); yb = y + (31 + 275) * f
            if not on: P.p(FIG[i] + ("_think" if t > rec - .1 else "_wave"), x, yb - 8 * f, .56 * k, None, anchor="foot", phase=i * .4, sh=.2); t > rec and zu < .5 and [P.label(str((i * 7 + j * 3 + int(t * 9)) % 10), x - 95 + 62 * j, y - 105 + 12 * sn(t * 8 + j), 40, (130, 255, 170)) for j in range(4)]
            else: ring(P, x, y - 10 * f, 98 * k * (1 + .02 * sn(t * 6 + i)), (.10, .24, .03, .17)[i], ss(all4 - .05, all4 + .2, t), 0, .5); P.p(FIG[i] + "_cheer", x + (-1 if i % 2 == 0 else 1) * 82, yb - 2, .30 * k, all4 + .25 + i * .1, anchor="foot", inn="pop")
            if of < 1.6:
                sx = lerp(1., .22, cl(of)) if t > str_ - .2 else .22; sp = prop("vorhang")["spr"][0]; X_ = (.98 - .49 * sx) * 262 * f; wb = 1 + .02 * sn(t * 5 + i); [S3.blit(P.img, sp, *P.xy(x + sd * X_, y + 24 * f)[:2], .92 * f * P.xy(x, y)[2], 0, 1., sx=sx * wb * (-1 if sd > 0 else 1)) for sd in (-1, 1)]
            P.tag(f"TEAM {i + 1}", x, y - 262 * f, 38, "weiss", tt + .12); zu > .8 and not on and P.p("schloss", x, y + 30, .24, get - .05 + i * .06, all4 - .15, rot=8 * sn(t * 6 + i)); P.burst(x, y, all4 + .12 + i * .11, 22, "spark", 380, .8, 20 + i)
            e = (t - s - .30 - i * .13) / .5      # jedes Team bekommt eine Festplatte
            if e > 0 and zu < .6: q = min(1, e); P.p("festplatte", lerp(540, x + 88, q), lerp(120, y + 118 * f / .57, q ** 2) - 90 * sn(pi * q), .15 + .10 * (1 - q), None, rot=360 * (1 - q) + 9 * sn(t * 9 + i), phase=i * .2, a=1 - cl(zu / .6)); P.burst(x + 88, y + 110, s + .80 + i * .13, 12, "spark", 200, .5, 60 + i)
        P.word("4 TEAMS", 540, 200, 120, t4 - .1, str_ - .2, "gold", .02, "pop"); P.word("STRENG GETRENNT", 540, 200, 100, str_ - .08, all4 - .2, "cream", .012, "pop"); P.word("ALLE GLEICH!", 540, 200, 112, fan - .1, None, "gold", .012, "pop")
        P.stempel("ABSCHREIBEN VERBOTEN", 540, 682, abs_ - .2, all4 - .2, "rot", 54, -3); P.stempel("4x DERSELBE RING", 540, 682, rin - .15, None, "orange", 56, 3)
        oxi()

    # ---------------------------------------------------------------- April 2019: die ganze Welt schaut
    def bild_(P, t, oxi):
        s = s0["bild"]; X, Y = 540, 640; k = back((t - s) / .5, 1.3); P.strahlen(X, Y, 1000, (255, 170, 80), 16, .5 * min(1, k), 18); ring(P, X, Y - 50, 188 * k * (1 + .03 * sn(t * 5))); P.burst(X, Y, s + .25, 70, "spark", 900, 1., 30)
        for i in range(8):      # Zeitungen kreisen
            b = i * pi / 4 + t * .7; e = back((t - s - .15 - i * .07) / .45, 1.5) if t > s + .15 + i * .07 else 0; x, y = X + 445 * e * cs(b), Y + 5 + 262 * e * sn(b)
            if e > .02: rt = 12 * sn(t * 2 + i); sc = .30 + .05 * sn(b); P.p("zeitung", x, y, sc * e, None, rot=rt, phase=i * .2); a, c = dreh(x, y, -44 * sc / .3 * .72, -10 * sc / .3, rt); ring(P, a, c, 20 * sc / .3 * e, .2, 1, 0, 0)
        u = eout((t - sah + .25) / .6); P.planet("earth", 540, 1330 - 200 * u + 500 * (1 - u), 300, lon=t * 30, lat=14, sun=(-25, 25), glow=(110, 170, 255)); P.eyes(535, 1010 + 500 * (1 - u), 250, "wow" if t < wlt else "love", t, (0, -.8))
        for i, (nm, x) in enumerate((("reporterin_cheer", 118), ("junge_shock", 300), ("oma_cheer", 765))): P.figur(nm, x, 1150 + (i == 1) * -30, .58, sah - .05 + i * .10, None, None, phase=i * .3)
        P.word("10. APRIL 2019", 540, 280, 132, s + .12, wlt - .2, "gold", .015, "pop"); P.word("WELTPREMIERE!", 540, 280, 128, wlt - .15, None, "cream", .015, "pop"); P.burst(300, 560, wlt, 34, "confetti", 600, 1.5, 31, g=560); P.burst(780, 560, wlt + .06, 34, "confetti", 600, 1.5, 32, g=560)
        oxi()

    # ---------------------------------------------------------------- Ring erklaert; elf Sonnensysteme im Schatten
    def ring_(P, t, oxi):
        s = s0["ring"]; g = ss(z4 - .1, z4 + .5, t); X, Y = 540, lerp(710, 725, g); R = lerp(262, 392, g) * back((t - s + .1) / .5, 1.2); zu = ss(meh - .40, meh + .12, t); ra = 1 - ss(z4 - .12, z4 + .18, t) * (1 - zu); R *= 1 if t < z4 else lerp(3.2, 1, zu); ring(P, X, Y, R, 0, ra, 0, .9)
        for i in range(18 if ra > .6 and (t < z4 or zu > .95) else 0):      # Gasklumpen kreisen
            b = i * 2.39996 + t * (1.9 - .3 * (i % 3)); r = R * (.94 + .20 * ((i * .618) % 1)); f = .35 + .65 * (.5 + .5 * sn(b + .35)); P.trail([(X + r * cs(b - .30 + .05 * j), Y + r * sn(b - .30 + .05 * j)) for j in range(7)], (150, 225, 255), 7 + 5 * (i % 3), .8 * f * (1 - .5 * g))
        if t < z4 + .1:
            h = ss(leu - .1, leu + .2, t) * (1 - ss(da2 - .2, da2, t)); [P.halo(X + R * cs(b), Y + R * sn(b), 150, (255, 170, 70), .55 * h * (.7 + .3 * sn(t * 9 + b))) for b in [j * pi / 6 + t for j in range(12)]]; P.p("flamme", X + 372, Y - 250, .34, hei - .1, da2 - .1, sh=0); P.word("WAS GLÜHT DA?", 540, 300, 134, s + .05, hei - .15, "cream", .012, "pop"); P.word("HEISSES GAS", 540, 300, 150, hei - .08, da2 - .1, "gold", .02, "pop"); h > .1 and pfeil(P, 850, 560, X + R * .92, Y - R * .42, 15, (90, 205, 255), h * ss(gas - .1, gas + .1, t)); P.tag("Radiowellen, eingefärbt", 540, 1100, 42, "dunkel", gas + .1, da2 - .05)
            d = ss(da2 - .1, dun + .15, t); d > .02 and P.bahn(X, Y, R * .76, 1., (150, 130, 255), .85 * d * (.7 + .3 * sn(t * 8)), 1., 7)
            for i in range(9):      # Licht faellt hinein und kommt nicht mehr heraus
                v = ((t - da2) * .95 + i / 9) % 1; b = i * 2.39996 + 2.2 * v; q = lambda u: (X + lerp(R * 2.0, 0, u ** .8) * cs(i * 2.39996 + 2.2 * u), Y + lerp(R * 2.0, 0, u ** .8) * sn(i * 2.39996 + 2.2 * u)); t > da2 and P.trail([q(max(0, v - .14 + .02 * j)) for j in range(8)], (255, 225, 190), 11, d * sn(pi * min(1, v * 1.08)) * (1 - ss(.72, .95, v)))
            P.word("DER SCHATTEN", 540, 300, 126, sch - .12, z4 - .15, "lila", .02, "pop"); P.word("?", X, Y + 10, 200, dun - .1, sch - .15, "lila", 0, "pop", wave=10)
        else:
            RS = R * .82; rk = 2 * RS / 11 / 2; u = ss(meh - .35, meh + .10, t); a0 = back((t - z4 - .05) / .5, 1.4)
            if t < zeh + .1: x, y = lerp(X, X - RS + rk, u), Y; sonnsys(P, x, y, lerp(270, rk, u) * a0)
            n = 1
            for i in range(1, 11):
                tt = meh + .12 + i * max(.05, (zeh + .55 - meh - .12) / 11); e = back((t - tt) / .28, 2.2) if t > tt else 0; n += t > tt; e > .02 and sonnsys(P, X - RS + rk * (2 * i + 1), Y - 60 * (1 - min(1, e)), rk * e)
            if t >= zeh + .1: sonnsys(P, X - RS + rk, Y, rk)
            P.word("UNSER", 540, 262, 100, z4 + .1, meh - .3, "cream", .02, "pop"); P.word("SONNENSYSTEM", 540, 366, 116, z4 + .3, meh - .3, "cream", .012, "pop"); P.tag("8 Planeten", X, Y + 340, 56, "blau", n88 - .1, meh - .3); P.count(f"{n}x", 540, 305, 260, meh - .05, None, "gold"); t > neb and P.dim(X - RS, X + RS, Y + 95, neb + .15, None, .8); P.burst(540, 305, hin, 60, "spark", 820, 1., 41)
        oxi()

    # ---------------------------------------------------------------- Ende: alles faellt hinein; der Donut auch; Sofortbild wie am Anfang
    DI = (("auto", .42), ("koffer", .36), ("socke", .32), ("festplatte", .30), ("teeloeffel", .36), ("badeente", .34), ("kuh", .38), ("tasse", .30), ("pizza", .34))
    def ende(P, t, oxi):
        s = s0["ende"]; m = ss(ox3 - .25, ox3 + .2, t); sl = ss(T - 1.05, T - .55, t); X, Y, R = lerp(540, 238, m), lerp(720, 600, m), lerp(250, 158, m) * (1 - sl); t > nit + .42 and P.halo(X, Y, R * 3.4, (255, 150, 60), .9 * sn(pi * cl((t - nit - .42) / .5))); R > 4 and ring(P, X, Y, R * back((t - s + .1) / .45, 1.2), 0, 1., 0, .9)
        for i, (nm, sc) in enumerate(DI):
            u = (t - s - .02 - i * .17) / 1.25; q = lambda v: (lambda D, B: (X + D * cs(B), Y + D * sn(B)))(lerp(660, 0, cl(v) ** 1.25), i * 2.39996 + 3.6 * cl(v) ** 1.5)
            if 0 < u < 1: x, y = q(u); P.trail([q(u - .10 + .014 * j) for j in range(8)], (110, 180, 255), 26 * (1 - u), .6); P.p(nm, x, y, sc * 1.35 * (1 - u) ** .75 * min(1, u * 8), None, rot=560 * u * u + i * 40)
        P.word("WAS REINFÄLLT,", 540, 300, 128, s + .08, nie - .3, "cream", .012, "pop"); P.word("NIE WIEDER!", 540, 300, 160, nie - .1, ox3 - .15, "rot", .02, "pop"); P.burst(540, 300, nie, 40, "spark", 700, .9, 50)
        if ox3 + .5 < t < nit + .6:      # erste Streusel fliegen schon los
            for i in range(14):
                v = ((t - ox3 - .5) * .62 + i * .618) % 1; b = ss(ox3 + .5, ox3 + 1.1, t) * sn(pi * min(1, v * 1.05)); E = lambda v: (lerp(838, X, v ** 1.2) + (1 - v) * 95 * cs(i * 2.4 + v * 5), lerp(545, Y, v ** 1.2) - 150 * sn(pi * v) + (1 - v) * 95 * sn(i * 2.4 + v * 5)); P.trail([E(max(0, v - .045 + .015 * j)) for j in range(4)], ((90, 200, 255), (255, 210, 90), (120, 235, 120), (250, 250, 250), (200, 120, 255))[i % 5], 22 * (1 - .6 * v), b)
        if ox3 - .1 < t < T - .3:      # der Donut rutscht weg
            z = ss(nit + .02, nit + .52, t); D = lambda v: (lerp(838, X, v ** 1.2) + 0, lerp(545, Y, v ** 1.2) - 150 * sn(pi * v)); x, y = D(z); k = back((t - ox3 - .02) / .4, 1.8) if t > ox3 + .02 else 0; k > .02 and z < .99 and (P.halo(x, y, 330 * k * (1 - z), (255, 120, 180), .6), P.trail([D(max(0, z - .2 + .025 * j)) for j in range(9)], (190, 130, 255), 34 * (1 - z), .7), P.p("donut", x, y, .47 * k * (1 + .06 * sn(t * 9))  * (1 - z) ** .7, None, rot=12 * sn(t * 3) + 420 * z * z)); P.word("NICHT DEN DONUT!", 540, 300, 122, don3 - .05, T - 1.1, "gold", .012, "pop")
        if sl > .01: q = back((t - T + 1.05) / .55, 1.2); foto(P, 540, 742 + 7 * sn(t * 1.8) + 1300 * (1 - q), .76, -3 + 2.5 * sn(t * 1.3), lerp(1, .55, ss(T - .4, T, t))); P.word("DAS ERSTE FOTO", 540, 285, 122, T - .75, None, "cream", .02)
        oxi()

    return dict(
        mood="mysterious", counter=None, theme=dict(hook="dusk", ziel="space", donut="cold", erde="teal", nacht="deep", daten="rose", pol="cold", teams="dusk", bild="gold", ring="deep", ende="dusk"), trans=dict(ziel="zoom", donut="left", erde="up", nacht="left", daten="right", pol="up", teams="left", bild="zoom", ring="zoom", ende="left"),
        scenes=dict(hook=hook, ziel=ziel, donut=donut, erde=erde, nacht=nacht, daten=daten, pol=pol, teams=teams, bild=bild_, ring=ring_, ende=ende),
        cam=[(0, (0, 0, 1.0)), (swz - .2, (0, 0, 1.05), .8), (ox1 - .2, (0, 0, 1.), .4), (s0["ziel"], (0, 0, 1.), .001), (n65, (0, 0, 1.05), 1.4), (s0["donut"], (0, 0, 1.), .001), (s0["erde"], (0, 0, 1.), .001), (zus, (0, 0, 1.04), .6), (z3 + .1, (0, 0, 1.), .5), (s0["nacht"], (0, 0, 1.), .001), (nae, (0, 0, 1.03), .8), (s0["daten"], (0, 0, 1.), .001), (hal, (0, 0, 1.04), .3), (ox2 - .2, (0, 0, 1.), .3), (s0["pol"], (0, 0, 1.0), .001), (dor, (0, 0, 1.03), 1.5), (s0["teams"], (0, 0, 1.), .001), (all4, (0, 0, 1.02), .6), (s0["bild"], (0, 0, 1.), .001), (wlt, (0, 0, 1.04), .6), (s0["ring"], (0, 0, 1.), .001), (dun, (0, 0, 1.06), 1.4), (z4 - .1, (0, 0, .97), .4), (z4 + .3, (0, 0, 1.07), 2.0), (meh - .3, (0, 0, 1.), .4), (neb, (0, 0, 1.03), .6), (s0["ende"], (0, 0, 1.), .001)],
        blur=[(c1_, c1_ + .3) for c1_ in (als - .2, vie - .3, fpl - .4, ox2 - .2)], warp=[(z4 + .1, 1.6), (.05, .5), (n55 - .2, 1.6), (win - .1, .9), (hif, 1.2)],
        shake=[(.30, 8), (unm, 16), (don1, 8), (ent, 8), (son, 14), (don2 + .18, 15), (gro, 10), (gro + .2, 10), (zus + .3, 9), (erd, 14), (rei, 8), (fst + .16, 20), (ema + .03, 14), (spa + .1, 9), (kfl + .04, 13), (abs_ - .18, 14), (all4 + .2, 10), (rin - .1, 13), (s0["bild"] + .25, 12), (hin, 14), (nie, 12), (nit + .5, 10)], rumble=[(n65 - .2, son, 5), (hif - .1, nie, 5)],
        flash=[(.26, .16), (son, .08), (erd, .10), (fst + .16, .10), (all4 + .1, .08), (s0["bild"] + .22, .18), (hin, .10)],
        oxi=dict(
            keys=[(0, "fly", J(yaw=20, pitch=-8, roll=18, legs="fly", fl=1.6, look=[14, 14])), (.9, "sideL", J(yaw=-14, look=[-20, 14])), (swz - .1, "shock", J(yaw=-14, look=[-22, 16])), (fas - .1, "think", J(yaw=-12, look=[-18, 14], tilt=8)), (unm - .05, "shrug", J(yaw=-10, look=[-14, 12])), (ox1 - .18, "talk", J(yaw=-8, look=[-14, 12])), (don1 - .1, "up", J(yaw=8, look=[14, 12])),
                  (s0["ziel"] - .1, "point", J(yaw=16, look=[22, 14])), (mio, "shock", J(yaw=-10, look=[-14, 16])), (z2 - .1, "shock", J(yaw=-14, look=[-22, 14])), (mrd, "think", J(yaw=-14, look=[-20, 14], tilt=8)), (swe, "up", J(yaw=-14, look=[-20, 12])),
                  (s0["donut"] - .1, "point", J(yaw=14, look=[18, 16])), (win - .1, "think", J(yaw=12, look=[14, 18], tilt=8)), (wie - .1, "sideL", J(yaw=-14, look=[-20, 6])), (don2, "shock", J(yaw=-14, look=[-22, 8])), (mon, "wave", J(yaw=-12, look=[-16, 14])),
                  (s0["erde"] - .1, "shrug", J(yaw=0, look=[0, 14])), (gro - .1, "hips", J(yaw=-6, look=[-6, 14], tilt=6)), (als - .1, "pointL", J(yaw=-14, look=[-20, 14])), (te2, "up", J(yaw=-14, look=[-22, 14])), (zus - .1, "shock", J(yaw=-14, look=[-22, 12])), (z3, "think", J(yaw=-14, look=[-20, 14], tilt=8)), (ein1, "shock", J(yaw=-14, look=[-22, 16])), (erd - .1, "up", J(yaw=-14, look=[-20, 14])),
                  (s0["nacht"] - .1, "think", J(yaw=0, look=[0, 14], tilt=8)), (ueb, "thumbs", J(yaw=6, look=[4, 12])), (vie - .1, "point", J(yaw=0, look=[6, 18])), (rei - .1, "up", J(yaw=0, look=[0, 14])),
                  (s0["daten"] - .1, "shock", J(yaw=14, look=[20, 16])), (rie - .1, "up", J(yaw=14, look=[18, 14])), (fpl - .1, "wave", J(yaw=-14, look=[-18, 16])), (fst - .1, "shock", J(yaw=-14, look=[-22, 10])), (hal, "hug", J(yaw=-14, look=[-20, 8])), (ox2 - .15, "talk", J(yaw=12, look=[14, 8])), (nic - .05, "shrug", J(yaw=14, look=[18, 10], tilt=8)), (ema + .1, "shock", J(yaw=6, look=[8, 12])),
                  (s0["pol"] - .1, "hug", J(yaw=14, look=[18, 10])), (ach - .1, "think", J(yaw=10, look=[14, 16], tilt=8)), (spa, "shrug", J(yaw=10, look=[14, 14])), (dor, "wave", J(yaw=10, look=[14, 18])), (kfl, "shock", J(yaw=10, look=[14, 18])), (flz + .2, "hug", J(yaw=8, look=[8, 8])),
                  (s0["teams"] - .1, "point", J(yaw=0, look=[0, 14])), (str_ - .1, "shock", J(yaw=-10, look=[-16, 12])), (kns - .1, "sideL", J(yaw=-20, look=[-26, 10])), (abs_ - .15, "shock", J(yaw=6, look=[4, 14])), (all4 - .1, "think", J(yaw=10, look=[14, 14])), (rin - .1, "up", J(yaw=0, look=[0, 12])),
                  (s0["bild"] - .1, "up", J(yaw=0, look=[0, 16])), (wlt - .1, "wave", J(yaw=0, look=[0, 12])),
                  (s0["ring"] - .1, "point", J(yaw=16, look=[22, 14])), (gas, "shock", J(yaw=14, look=[20, 16])), (da2, "think", J(yaw=14, look=[20, 14], tilt=8)), (sch, "hug", J(yaw=14, look=[18, 14])), (z4, "side", J(yaw=14, look=[20, 12])), (meh - .1, "shock", J(yaw=14, look=[20, 16])), (neb, "up", J(yaw=12, look=[16, 14])),
                  (s0["ende"] - .1, "shock", J(yaw=-14, look=[-22, 14])), (nie - .1, "hug", J(yaw=-14, look=[-20, 12])), (ox3 - .15, "think", J(yaw=8, look=[4, 6], tilt=8)), (don3 - .1, "sideL" if False else "side", J(yaw=14, look=[14, 14])), (ess, "shock", J(yaw=-6, look=[-8, 14])), (nit + .3, "shrug", J(yaw=0, look=[0, 6])), (T - 1.0, "fly", J(yaw=16, pitch=-8, roll=14, legs="fly", fl=1.6, look=[14, 10]))],
            pos=[(0, (-130, 1330, .42)), (0, (905, 1175, .42), .95, "out"), (ox1 - .30, (545, 1188, .66), .45, "back"),
                 (s0["ziel"] - .15, (470, 1175, .38), .5), (z2 - .2, (905, 1175, .44), .5), (s0["donut"] - .15, (330, 1165, .46), .5), (wie - .2, (900, 1175, .46), .5),
                 (s0["erde"] - .15, (530, 1175, .42), .5), (als - .2, (925, 1178, .38), .5), (s0["nacht"] - .15, (890, 1175, .56), .5), (vie - .25, (540, 1178, .42), .5), (s0["daten"] - .15, (120, 1175, .40), .5), (fpl - .3, (905, 1175, .42), .5), (ox2 - .30, (330, 1190, .74), .45, "back"),
                 (s0["pol"] - .15, (255, 1175, .42), .5), (s0["teams"] - .15, (540, 1178, .36), .5), (kns - .2, (555, 1010, .36), .4), (abs_ + .15, (540, 1178, .36), .4), (s0["bild"] - .15, (945, 1178, .46), .5),
                 (s0["ring"] - .15, (140, 1175, .44), .5), (s0["ende"] - .15, (915, 1175, .44), .5), (ox3 - .30, (545, 1190, .66), .45, "back"), (T - 1.0, (905, 1175, .42), .6)],
            face=[(0, "joy"), (swz, "wow"), (fas, "think"), (unm, "meh"), (ox1 - .1, "joy"), (s0["ziel"], "happy"), (n55, "wow"), (z2, "wow"), (mrd, "think"), (son, "wow"), (s0["donut"], "happy"), (win, "think"), (don2, "love"), (mon + .1, "joy"), (s0["erde"], "think"), (gro, "meh"), (als, "happy"), (zus, "wow"), (z3, "think"), (ein1, "wow"), (erd, "joy"), (s0["nacht"], "think"), (ueb, "joy"), (vie, "happy"), (rei, "joy"),
                  (s0["daten"], "wow"), (fpl, "happy"), (fst, "wow"), (hal, "sad"), (ox2 - .1, "wow"), (ema + .15, "meh"), (s0["pol"], "sad"), (ach, "think"), (dor, "joy"), (kfl, "sad"), (s0["teams"], "happy"), (str_, "wow"), (kns, "joy"), (abs_, "meh"), (all4, "wow"), (rin, "joy"), (s0["bild"], "wow"), (wlt, "joy"), (s0["ring"], "wow"), (gas, "joy"), (da2, "think"), (sch, "wow"), (z4, "happy"), (meh, "wow"), (hin, "joy"),
                  (s0["ende"], "wow"), (nie, "sad"), (ox3 - .1, "think"), (don3, "love"), (ess, "wow"), (nit + .4, "sad"), (T - .9, "joy")],
            hops=[.95, unm + .05, ox1 + .05, don1 + .05, ent, son + .05, don2 + .2, gro, zus + .3, erd + .05, ueb + .1, rei + .05, rie, hal, ox2 + .05, ema + .1, spa + .1, kfl + .05, get + .2, abs_ - .1, all4 + .2, rin, wlt + .05, wlt + .5, gas + .1, sch + .1, hin + .05, nie + .05, ox3 + .05, nit + .2], spins=[(mon + .45, .7), (T - 1.0, .7)], props=[]),
        sfx=[(.02, "whoosh", .30), (.26, "hit", .34), (.30, "sparkle", .28), (swz - .5, "riser", .18), (swz - .05, "sting", .24), (unm - .05, "impact", .42), (ox1 - .1, "oxi_blip", .24), (don1 - .2, "pop", .34), (don1 + .05, "boing", .22),
             (n55 - .3, "tick_loop", .16, 1.1), (n55 - .1, "rocket", .24), (ljr - .1, "pop", .26), (ent, "ding", .30), (z2 - .1, "rumble", .30), (n65 - .3, "riser", .22), (swe - .1, "pop", .26), (son, "impact", .42), (win - .05, "glitch", .16), (win, "whoosh", .28), (don2 + .16, "impact", .42), (don2 + .2, "boing", .24), (mon - .1, "whoosh", .36), (mon + .25, "pop", .30), (mon + .3, "ding", .22),
             (s0["erde"] + .1, "hit", .22), (te1 - .05, "hit", .22), (gro - .1, "wrong", .26), (gro, "hit", .28), (gro + .15, "hit", .28), (als - .15, "whoosh", .28)] + [(n8 - .10 + i * (wel - n8 + .15) / 8, "pop", .24) for i in range(8)] + [(zus - .1, "sparkle", .32), (zus + .3, "correct", .28), (ein1 - .3, "riser", .22), (ein1 + .05, "hit", .30), (sog, "whoosh", .22), (erd, "impact", .42),
             (apr - .1, "pop", .26), (pas - .1, "whoosh", .28), (ueb, "sparkle", .28), (wet - .15, "correct", .26), (vie - .2, "whoosh", .28)] + [(vie - .1 + i * .15, "pop", .24) for i in range(4)] + [(rei - .15, "ding", .30), (s0["daten"] + .1, "tick_loop", .18, 1.2), (dat - .1, "hit", .22), (rie, "hit", .26), (fpl - .3, "rocket", .32), (per - .1, "pop", .26), (fst + .16, "impact", .50), (fst + .2, "crack", .20), (ton, "ding", .24), (ox2 - .1, "oxi_blip", .22), (ema + .02, "wrong", .34), (ema + .04, "hit", .30),
             (s0["pol"] + .1, "space_ambience_loop", .20, 2.6), (spo - .1, "hit", .26), (ach - .05, "tick_loop", .24, spa - ach + .2), (spa + .1, "ding", .30), (dor - .05, "rocket", .24), (wtr - .1, "sparkle", .22), (kfl + .02, "wrong", .32), (kfl + .1, "whoosh", .32), (flz - .1, "pop", .24),
             (s0["teams"] + .15, "pop", .24), (rec - .05, "tick_loop", .14, .9), (str_ - .12, "whoosh", .36), (get, "hit", .30), (kns, "boing", .16), (abs_ - .2, "impact", .40), (all4 - .9, "drumroll", .22, .9), (all4, "whoosh", .34), (all4 + .15, "sparkle", .34), (rin - .15, "impact", .38), (rin, "correct", .28),
             (s0["bild"] + .2, "impact", .44), (s0["bild"] + .3, "sparkle", .32), (sah - .1, "pop", .28), (wlt - .05, "correct", .32), (leu - .1, "whoosh", .22), (hei, "rocket", .16), (da2 - .1, "rumble", .30), (sch - .1, "sting", .28), (z4 + .1, "pop", .28), (n88 - .05, "ding", .24), (meh - .3, "whoosh", .28), (meh + .1, "tick_loop", .24, zeh + .55 - meh), (hin, "impact", .42),
             (hif - .3, "whoosh", .32), (hif + .1, "whoosh", .26), (nie - .1, "impact", .40), (ox3 - .1, "oxi_blip", .22), (ox3 + .05, "pop", .30), (ess + .05, "riser", .20), (nit + .5, "boing", .30), (T - 1.0, "whoosh", .30), (T - .55, "hit", .26)])
