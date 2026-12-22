"""Earthrise in 3D (Umbau, 22.12.2026): wie Apollo 8 das beruehmteste Weihnachtsfoto fast verpasste. Eigene Bildideen: Weihnachtsrahmen, Foto umkreist die Erde, Kabinenwand mit echtem Durchblick, Welt wird schwarz-weiss, Daumen verdeckt die Erde, Taschenlampe im Dunkeln."""
import math, cv2, numpy as np
import bausteine, stage3d as S3
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, Spr, blit
sn, cs, pi = math.sin, math.cos, math.pi
SUN = (-46, 26); EB = (150, 200, 255)
_f = {}
def foto(modus, rand=True):
    """Foto des Erdaufgangs aus unseren eigenen 3D-Bausteinen: farbe | sw | leer; rand = weisser Papierrand"""
    k = (modus, rand)
    if k not in _f:
        a = np.zeros((S3.H, S3.W, 3), np.uint8); a[:] = (16, 7, 6); r = np.random.default_rng(4)
        for _ in range(60): x, y = r.integers(120, 960), r.integers(300, 760); cv2.circle(a, (int(x), int(y)), 1, (150, 140, 130), -1, cv2.LINE_AA)
        if modus != "leer": S3.halo(a, 560, 560, 230, EB, .55); S3.planet(a, "earth", 560, 560, 112, lon=-25, lat=-8, sun=SUN)
        blit(a, prop("moonfloor")["spr"][0], 540, 775 + 445 * .80, .80); a = a[333:987, 130:950].copy()
        if modus == "sw": g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY); a = cv2.merge([g, g, g])
        if rand: b = np.full((a.shape[0] + 76, a.shape[1] + 76, 3), (236, 243, 246), np.uint8); b[38:-38, 38:-38] = a; cv2.rectangle(b, (0, 0), (b.shape[1] - 1, b.shape[0] - 1), (196, 204, 210), 3); a = b
        _f[k] = Spr(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]))
    return _f[k]
def direct(V):
    if not prop("herd").get("weich"):     # Dampf oben weich auslaufen lassen
        for q in prop("herd")["spr"]: m = q.m[0]; m[:70] = (m[:70] * np.linspace(0, 1, 70)[:, None, None] ** 1.3).astype(np.uint8); q.m = [m]
        prop("herd")["weich"] = True
    w = V.wt; s0 = {c["key"]: c["start"] for c in V.scenes}; s1 = {c["key"]: c["end"] for c in V.scenes}; T = V.dur; J = lambda **k: k; CX = 1112
    # Wortzeiten
    ging, welt, und, fast, verp = w("hook", 0, "ging"), w("hook", 0, "Welt"), w("hook", 1, "Und"), w("hook", 1, "fast"), w("hook", 1, "verpasst")
    apo, flog, drei, erste, zum, ox1, herd, aus = w("apollo", 0, "Apollo"), w("apollo", 0, "flogen"), w("apollo", 0, "drei"), w("apollo", 0, "erste"), w("apollo", 0, "zum"), V.lt("apollo", 1), w("apollo", 1, "Herd"), w("apollo", 1, "ausgemacht")
    heil, kreis, rund, keiner, aufg, fen, zeig, falsch = w("orbit", 0, "Heiligabend"), w("orbit", 0, "kreisten"), w("orbit", 1, "Drei"), w("orbit", 1, "keiner"), w("orbit", 1, "aufgehen"), w("orbit", 1, "Fenster"), w("orbit", 1, "zeigten"), w("orbit", 1, "falsche")
    pl, tau, erd, bill, griff, kam = w("rise", 0, "Plötzlich"), w("rise", 0, "tauchte"), w("rise", 0, "Erde"), w("rise", 1, "Bill"), w("rise", 1, "griff"), w("rise", 1, "Kamera")
    kl1, filmw, sw, ox2, bunt = w("film", 0, "Klick"), w("film", 0, "Film"), w("film", 0, "schwarz"), V.lt("film", 1), w("film", 1, "bunt")
    halb, such, hekt, farb, zus, weg = w("suche", 0, "halbe"), w("suche", 0, "suchten"), w("suche", 0, "hektisch"), w("suche", 0, "Farbfilm"), w("suche", 1, "Zu"), w("suche", 1, "weg")
    jim, hier, andf, kl2, infa = w("fund", 0, "Jim"), w("fund", 0, "Hier"), w("fund", 0, "anderen"), w("fund", 1, "Klick"), w("fund", 1, "Farbe")
    hob, dau, fenst, ganz, versch, mit_, mill, mens, ox3, licht = w("daumen", 0, "hob"), w("daumen", 0, "Daumen"), w("daumen", 0, "Fenster"), w("daumen", 0, "ganze"), w("daumen", 0, "verschwand"), V.lt("daumen", 1), w("daumen", 1, "dreieinhalb"), w("daumen", 1, "Menschen"), V.lt("daumen", 2), w("daumen", 2, "Licht")
    sag, and_, wir, los, mond, erk, und2, ent, erde2 = w("schluss", 0, "sagte"), w("schluss", 0, "Anders"), w("schluss", 0, "Wir"), w("schluss", 0, "los"), w("schluss", 0, "Mond"), w("schluss", 0, "erkunden"), w("schluss", 1, "Und"), w("schluss", 1, "entdeckten"), w("schluss", 1, "Erde")

    # ---- Werkzeuge
    def bild(P, modus, x, y, sc, rot=0., a=1., rand=True, sx=1.):     # Foto mit Schatten
        s = foto(modus, rand); X, Y, z = P.xy(x, y); S_ = s.shadow(); blit(P.img, S_, X + 22 * sc, Y + 40 * sc, sc * z * 4, rot, .5 * a, sx=sx); blit(P.img, s, X, Y, sc * z, rot, a, sx=sx)
    def rahmen(P, x, y, sc, modus, rot=0.):     # Weihnachtsrahmen, Foto liegt hinter der Oeffnung
        r = math.radians(rot); s = foto(modus, False); X, Y, z = P.xy(x, y); dy = 23.5 * sc; bx, by = X - sn(r) * dy * z, Y + cs(r) * dy * z; blit(P.img, s, bx, by, sc * z * 1.0, rot); q = prop("rahmen_weihnacht")["spr"][0]; blit(P.img, q.shadow(), X + 18, Y + 34, sc * z * 4, rot, .45); blit(P.img, q, X, Y, sc * z, rot)
    def schnee(P, a=1.):
        R = np.random.default_rng(8)
        for i in range(34): v = R.uniform(70, 170); x = R.uniform(0, 1080) + 30 * sn(P.t * R.uniform(.5, 1.3) + i); y = (R.uniform(0, 2000) + P.t * v) % 2000 - 40; r = R.uniform(3, 8); X, Y, z = P.xy(x, y, .6); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(r * 16), (255, 250, 246), -1, cv2.LINE_AA, 4) if r < 5.5 else P.p("schneeflocke", x, y, r / 90, None, rot=P.t * 40 + i * 20, d=.6, sh=0)
    def fenster(P, x, form="eckig", tint=(1, 1, 1), erde=None, sc=1.03, horizont=112, mood=None, leer=0., mondx=0.):
        """Kabinenwand mit Durchblick ins All; erde = (dx, dy, R) relativ zur Fenstermitte"""
        wx, wy = x, 960 + (665 - 665) ; cy = wy - 295 * sc; hw, hh = (372, 292) if form == "eckig" else (322, 322); a, b = P.xy(x - hw * sc, cy - hh * sc), P.xy(x + hw * sc, cy + hh * sc)
        if b[0] > 0 and a[0] < 1080:
            r = [int(max(0, a[0])), int(max(0, a[1])), int(min(1080, b[0])), int(min(1920, b[1]))]; P.img[r[1]:r[3], r[0]:r[2]] = (22, 9, 8); R = np.random.default_rng(12)
            for i in range(70): X, Y, z = P.xy(x + R.uniform(-hw, hw) * sc, cy + R.uniform(-hh, hh) * sc); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int((1.2 + 1.6 * R.random()) * 8), tuple(int(c * (.55 + .45 * sn(P.t * 2 + i))) for c in (255, 235, 220)), -1, cv2.LINE_AA, 3)
            if erde and erde[2] > 1: ex, ey, er = x + erde[0] * sc, cy + erde[1] * sc, erde[2] * sc; P.halo(ex, ey, er * 2.5, EB, .65); P.planet("earth", ex, ey, er, lon=-25 + P.t * 2, lat=-8, sun=SUN); mood and P.eyes(ex, ey, er, mood, P.t)
            if leer > 0:
                for i in range(14): q = 2 * pi * i / 14 + P.t * .5; P.trail([(x + 92 * cs(q + j * .05), cy - 40 + 92 * sn(q + j * .05)) for j in range(5)], (255, 230, 210), 8, leer * .9)
            if horizont is not None: P.p("moonfloor", x + mondx, cy + (horizont + 445 * .62) * sc, .62 * sc, None, sh=0)
        X, Y, z = P.xy(x, wy)
        if -620 * z < X < 1080 + 620 * z: blit(P.img, prop("fensterwand" if form == "eckig" else "fensterwand_rund")["spr"][0], X, Y, sc * z, 0, 1., tint=tint)
        return cy
    def sucher(P, x, y, w_, h_, a, col=(255, 255, 255)):     # Sucher-Ecken der Kamera
        if a <= .01: return
        for sx in (-1, 1):
            for sy in (-1, 1): px, py = x + sx * w_ / 2, y + sy * h_ / 2; q = [P.xy(*p)[:2] for p in ((px - sx * 70, py), (px, py), (px, py - sy * 70))]; cv2.polylines(P.img, [np.int32(np.array(q) * 16)], False, tuple(int(c * a) for c in col[::-1]), 11, cv2.LINE_AA, 4)
    def grau(P, k):
        if k > .01: g = cv2.cvtColor(P.img, cv2.COLOR_BGR2GRAY); P.img[:] = cv2.addWeighted(P.img, 1 - k, cv2.merge([g, g, g]), k, 0)
    def lupe(P, x, y, sc, t):     # Lupe mit klarem Glas: darin der Mond stark vergroessert
        sp = prop("lupe")["spr"][0]; P.p("lupe", x, y, sc, None, frame=0); X, Y, z = P.xy(x - 66 * sc, y - 94 * sc); R = 136 * sc * z; n = int(R * 2)
        if n < 8: return
        m = prop("moonfloor")["spr"][0].m[0]; h = n // 2; k_ = 1.40; e_ = int(n * k_); y0, x0 = 925 - e_ // 2 + int(30 * cs((t - 1) * 5)), 960 - e_ // 2 + int(46 * sn(t * 5)); f = cv2.resize(m[y0:y0 + e_, x0:x0 + e_], (n, n), interpolation=cv2.INTER_AREA).astype(np.float32); yy, xx = np.mgrid[0:n, 0:n]; a = np.clip(h - np.hypot(xx - h, yy - h), 0, 1)[..., None]; f[..., :3] = np.clip((f[..., :3] - 160) * 2.0 * [.9, .97, 1.0] + 135, 0, 255); f[..., 3] = 255; blit(P.img, Spr(f * a, True), X, Y, 1.); P.halo(x - 110 * sc, y - 145 * sc, 60 * sc, (255, 255, 255), .5)
    CREW = (("frank", "Frank", 275, .0), ("jim", "Jim", 575, .24), ("bill", "Bill", 875, .48))

    # ------------------------------------------------ Hook: Weihnachtsrahmen -> Foto umrundet die Welt -> Erde faellt aus dem Bild
    FX, FY, FS = 540, 752, .82
    def hook(P, t, oxi):
        P.halo(540, 740, 760, (255, 170, 110), .45); P.strahlen(540, 740, 760, (255, 190, 120), 14, .30, 6); schnee(P)
        q = ss(ging - .20, ging + .20, t) * (1 - ss(und - .22, und + .12, t)); vo = verp + .10
        if q > .02:
            P.halo(540, 710, 620, (110, 170, 255), .7 * q); OB = []
            for i in range(6): b = 2 * pi * i / 6 + (t - ging) * 2.1 + .6; OB.append((sn(b), 540 + 400 * q * cs(b), 710 + 128 * q * sn(b) - 60 * cs(b) * q, .22 + .07 * sn(b), 9 * cs(b)))
            for tief, x, y, z_, r in sorted(OB): 
                if tief <= 0: bild(P, "farbe", x, y, z_ * q, r)
            P.planet("earth", 540, 710, 235 * back(q, 1.2), lon=t * 60, lat=10, sun=(-38, 24), glow=(120, 180, 255))
            for tief, x, y, z_, r in sorted(OB):
                if tief > 0: bild(P, "farbe", x, y, z_ * q, r)
        k = 1 - q
        if k > .03: b = 1 + .05 * math.exp(-max(0, t - vo) * 6) * (t > vo); rahmen(P, FX, FY, FS * k * b, "farbe" if t < vo else "leer", 1.3 * sn(t * 1.7) + 14 * q + 3 * sn((t - vo) * 26) * math.exp(-max(0, t - vo) * 5) * (t > vo))
        P.word("24.12.1968", 540, 236, 150, -3 if t < ging else 99, ging - .1, "cream", .0, shine=.7); P.word("UM DIE WELT!", 540, 262, 134, w("hook", 0, "um") - .12, und - .15, "gold", .025, "pop"); P.word("FAST VERPASST!", 540, 236, 122, fast - .12, None, "gold", .025, "pop")
        P.word("?", 500, 712, 230, verp + .42, None, "cream", 0, "pop", wave=14)
        for i, (wer, x) in enumerate((("frank", 400), ("jim", 570), ("bill", 905))):     # drei Astronauten tauchen vor dem Rahmen auf
            t0 = w("hook", 1, "drei") + .05 + i * .18; P.p(f"{wer}_{('float' if wer != 'bill' else 'wave') if t < vo else ('shock' if wer != 'jim' else 'float')}", x, 1165 - (60 * abs(sn((t - vo) * 9)) * math.exp(-(t - vo) * 2) if t > vo else 0), .52, t0, None, anchor="foot", inn="drop", fps=30, sh=.4)
        if t > vo:     # die Erde purzelt aus dem Rahmen
            u = t - vo; x = 556 + 330 * eout(u / .55, 2) * .56; y = 716 - 460 * u + 1500 * u * u; r = 92 + 40 * u; P.halo(x, y, r * 2.2, EB, .7); P.planet("earth", x, y, r, lon=-25 + 260 * u, lat=-8, sun=SUN); P.eyes(x, y, r, "wow", t); P.burst(556, 716, vo, 40, "spark", 560, .8, 2)
        oxi()

    # ------------------------------------------------ Apollo 8: Start, Besatzung, Flug zum Mond, Herd
    def apollo(P, t, oxi):
        s = s0["apollo"]
        if t < erste + .2:
            up = ein((t - flog + .05) / 1.0, 2.0); P.planet("earth", 540, 1960, 960, lon=-80 + (t - s) * 2, lat=27, sun=(-30, 34), glow=(110, 170, 255)); P.p("startrampe", 720, 1130 + 900 * ein((t - drei + .35) / .45, 2), .86, None, drei + .08, anchor="foot", sh=.2, frame=30); R = np.random.default_rng(3); on = ss(apo - .1, apo + .1, t)
            for i in range(26): u = ((t - apo) * R.uniform(.5, .9) + R.random()) % 1; b = R.uniform(-1, 1); P.halo(530 + b * 330 * eout(u, 2), 1110 - 90 * u * abs(b) + 20 * sn(i), 70 + 130 * u, (235, 226, 232), .34 * (1 - u) * on)
            y = 1150 - 1500 * up; P.halo(530, y - 40, 260 + 20 * sn(t * 50), (255, 170, 70), .9 * on); P.p("saturn5_start" if t > apo - .05 else "saturn5", 530 + 4 * sn(t * 70) * on, y + (185 if t > apo - .05 else 0), .86, None, anchor="foot", sh=.2, frame=None if t > apo - .05 else 0)
            P.word("APOLLO 8", 540, 250, 180, apo - .12, erste - .1, "gold", .03, "pop"); P.burst(530, 1090, apo, 50, "spark", 620, .9, 5)
            for wer, nm, x, d in CREW:
                t0 = drei + d
                if t > t0 - .02: P.p(f"{wer}_wave", x, 1140, .86, t0, erste, anchor="foot", inn="drop", phase=d, fps=26); P.tag(nm, x, 610, 46, ("gruen", "orange", "blau")[int(d * 4.2)], t0 + .12, erste)
        if t > erste - .5:
            X = CX; hd = ein((t - herd + .45) / .4, 2); q = ss(erste, ox1 + .5, t); P.planet("earth", X + 960, 1060, 270, lon=-80 + t * 6, lat=16, sun=(-38, 24), glow=(120, 180, 255)); mw = 1 + .10 * math.exp(-max(0, t - zum - .2) * 5) * (t > zum + .2); P.planet("moon", X + 215, 565 - 900 * hd, 128 * mw, lon=t * 7, lat=6, sun=(-38, 24), glow=(200, 210, 255)); P.eyes(X + 215, 565 - 900 * hd, 128 * mw, "wow" if t > zum else "happy", t, a=1 - ss(herd - .3, herd, t))
            pt = lambda v: (X + lerp(800, 340, v), lerp(960, 615, v) - 130 * sn(pi * v) - 900 * hd); n = 26
            for i in range(n): v = i / (n - 1); a = ss(erste - .1 + v * .5, erste + .1 + v * .5, t); cx, cy, z = P.xy(*pt(v)); cv2.circle(P.img, (int(cx * 16), int(cy * 16)), int(5.5 * z * 16), tuple(int(c * a) for c in ((90, 190, 255) if v < q else (170, 150, 150))), -1, cv2.LINE_AA, 4) if a > .05 else None
            a, b = pt(q), pt(max(0, q - .03)); wi = math.degrees(math.atan2(a[1] - b[1], a[0] - b[0])) if q > .03 else 215
            P.trail([pt(max(0, q - .20 + .02 * i)) for i in range(11)], (90, 200, 255), 16, 1 - hd); P.p("csm", a[0], a[1], .42, None, rot=wi - 180, fps=20)
            P.word("ZUM MOND!", X + 540, 242, 150, zum - .12, ox1 - .1, "cream", .025, "pop"); P.tag("noch nie war jemand so weit weg", X + 540, 368, 44, "lila", w("apollo", 0, "Menschen"), ox1 - .1)
            if t > herd - .15:     # Oxis Gedanke: der Herd zuhause
                hx, hy = X + 330, 1130; P.halo(hx, 760, 560, (255, 130, 60), .7 * ss(herd - .1, herd + .2, t)); P.p("herd", hx, hy, 1.22, herd - .12, anchor="foot", inn="drop", fps=36); P.burst(hx, 700, herd + .22, 30, "spark", 460, .8, 7)
                for i in range(5): u = ((t - herd) * .9 + i / 5) % 1; P.p("feuer", hx - 170 + 85 * i, 1120, .20 + .07 * sn(t * 17 + i * 2), aus - .1 + i * .06, anchor="foot", sh=0, phase=i * .2)
            for i, (x, y) in enumerate(((560, 330), (790, 440))): P.word("?", X + x, y, 180, w("apollo", 1, "ausgemacht") + .05 + i * .16, None, "gold", 0, "pop", wave=12)
        oxi()

    # ------------------------------------------------ Mondumlaufbahn: drei Runden, falsche Blickrichtung
    def orbit(P, t, oxi):
        s = s0["orbit"]; MX, MY, MR = 540, 775, 225
        if t < fen + .35:
            r3 = [rund - .05, keiner - .05, aufg - .05]; f = ((t - kreis) / 1.9 if t < rund else (rund - kreis) / 1.9 + (t - rund) / 1.0); b = 2 * pi * f + pi * .9; cx, cy = MX + 425 * cs(b), MY + 120 * sn(b) - 55 * cs(b); vorn = sn(b) > 0
            P.bahn(MX, MY, 425, .28, (150, 190, 255), .5 * ss(kreis - .4, kreis, t))
            # Erde guckt hinter dem Mond hervor, niemand sieht sie
            g = ss(rund + .1, rund + .6, t); up = g * (.80 + .20 * sn((t - rund) * 2 * pi / 1.0)); P.planet("earth", MX + 205, MY - 120 - 190 * up, 82, lon=-20 + t * 10, lat=6, sun=(-38, 24), glow=EB) if g > .01 else None; P.eyes(MX + 205, MY - 120 - 190 * up, 82, "happy" if t < aufg else "sad", t, a=g) if g > .3 else None
            ship = lambda: (P.trail([(MX + 425 * cs(b - .11 * j), MY + 120 * sn(b - .11 * j) - 55 * cs(b - .11 * j)) for j in range(9, 0, -1)], (90, 200, 255), 15), P.p("csm", cx, cy, (.34 if vorn else .25), None, fps=20, flip=not vorn, rot=-8 if vorn else 8))
            if not vorn: ship()
            P.planet("moon", MX, MY, MR * (.7 + .3 * back((t - s) / .5, 1.2)), lon=t * 14, lat=6, sun=(-38, 24), glow=(180, 195, 255))
            if vorn: ship()
            P.p("tannenbaum", MX - 40, MY - MR + 24, .46, heil - .1, rund + .1, anchor="foot", inn="drop", rot=-6 + 2 * sn(t * 3)); P.burst(MX - 40, MY - MR - 205, heil + .25, 24, "star", 330, 1., 4, size=.7); P.word("HEILIGABEND", 540, 236, 126, heil - .12, rund - .15, "gold", .025)
            for i, tt in enumerate(r3): P.tag(f"Runde {i + 1}", 235 + 305 * i, 268, 56, ("blau", "lila", "orange")[i], tt, fen - .1)
            P.blase("Hallo?", 905, 395, 54, keiner, fen - .15, seite=-1)
        if t > fen - .4:
            X = CX; P.planet("moon", X + 300 + 620 * (1 - ss(fen - .4, fen - .08, t)), 1610, 640, lon=t * 6, lat=8, sun=(-38, 24), glow=(180, 195, 255)); sx, sy = X + 372, 625 + 8 * sn(t * 2); k = ss(fen, zeig + .15, t)
            q = [P.xy(*p)[:2] for p in ((sx - 112, sy - 34), (sx - 330 * k, sy - 34 + 600 * k), (sx + 40 * k, sy - 34 + 600 * k))]; lay = np.zeros((480, 270, 3), np.uint8); cv2.fillPoly(lay, [np.int32(np.array(q) / 4 * 16)], (70, 170, 215), cv2.LINE_AA, 4); yk = np.clip(1.15 - (np.arange(480) - q[0][1] / 4) / 150, 0, 1)[:, None, None]; strahl = cv2.resize((cv2.GaussianBlur(lay, (0, 0), 3) * yk).astype(np.uint8), (1080, 1920))
            P.p("csm", sx, sy, .74, None, fps=20, sh=.35); cv2.add(P.img, strahl, P.img); P.halo(sx - 112, sy - 34, 70, (255, 230, 150), .9 * k); P.tag("nur Mond!", X + 560, 1000, 50, "grau", zeig); ex, ey = X + 865, 520 + 12 * sn(t * 3); P.planet("earth", ex, ey, 128, lon=-20 + t * 6, lat=6, sun=(-38, 24), glow=EB); P.eyes(ex, ey, 128, "sad", t, look=(-1, 0)); P.blase("Hier bin ich!", X + 815, 318, 46, fen + .15, None, seite=1)
            P.word("FALSCHE", X + 325, 262, 104, falsch - .12, None, "rot", .02, "pop"); P.word("RICHTUNG", X + 325, 372, 96, w("orbit", 1, "Richtung") - .12, None, "rot", .02, "pop"); P.p("kreuz", X + 560, 890, .28, w("orbit", 1, "Richtung") + .05, sh=.3)
        oxi()

    # ------------------------------------------------ Erdaufgang im Fenster
    BL = (.84, .95, 1.10)     # BGR-Toenung der Wand
    def rise(P, t, oxi):
        g = ss(tau - .15, w("rise", 0, "auf") + .1, t); cy = fenster(P, 540, "eckig", (1.16, .98, .86), (18, 210 - 300 * g, 100), mood="happy" if t > erd + .9 else None)
        P.halo(558, cy + 210 - 300 * g, 520, (140, 190, 255), .14 * g); P.word("ERDAUFGANG", 540, 240, 122, erd - .1, bill - .25, "gold", .03); P.burst(558, cy - 90, w("rise", 0, "Mondhorizont") + .5, 26, "star", 520, 1., 9, size=.8)
        bx = lerp(1300, 850, eout((t - pl + .1) / .5)); hk = back((t - griff + .05) / .4, 1.6) if t > griff - .05 else 0; P.p("bill_shock" if t < griff else "bill_kamera", bx - 35 * hk, 1150, .86 + .16 * hk, None, anchor="foot", sh=.35, flip=t >= griff, rot=2 * sn(t * 2)); P.tag("Bill Anders", 800, 268, 58, "blau", bill - .1, None)
        a = ss(kam - .1, kam + .08, t); sucher(P, 545, cy - 60, lerp(700, 420, a), lerp(560, 360, a), a); P.halo(545, cy - 60, 40, (255, 60, 50), a * (sn(t * 16) > 0))
        oxi()

    # ------------------------------------------------ Klick: nur schwarz-weiss; die ganze Welt verliert die Farbe
    def film(P, t, oxi):
        e = t - kl1; P.halo(560, 680, 680, (120, 220, 230), .4); o = ss(ox2 - .3, ox2 + .15, t); k = back(e / .45, 1.4) if e > 0 else 0
        if e <= 0: P.p("telekamera", 540, 700, 1.25, None, sh=.4)
        else:
            bild(P, "sw", 555 - 150 * o, 725 - 115 * o, (.94 - .30 * o) * max(.02, k), -5 + 2.5 * sn(t * 1.8) + 40 * (1 - min(1, k))); P.p("telekamera", 200, 1010, .52, None, sh=.4) if t < sw else None
            P.p("film_sw", 860 - 640 * o, 1010 - 30 * o, .66, filmw - .1, bunt - .2, rot=8 * sn(t * 2.4)); P.burst(860, 1010, filmw + .1, 20, "spark", 340, .7, 6, col=((230, 230, 230), (255, 255, 255)))
        P.word("KLICK!", 540, 250, 200, kl1 - .02, filmw - .1, "gold", .02, "pop"); P.word("NUR SCHWARZ-WEISS", 540, 250, 98, sw - .15, ox2 - .1, "weiss", .02, "pop")
        [P.word(c, x, y, 170, ox2 + .15 + i * .14, None, "cream", 0, "pop", wave=12) for i, (c, x, y) in enumerate((("?", 610, 300), ("!", 740, 250), ("?", 960, 330)))] if t < bunt - .1 else None
        if t > bunt - .15: P.burst(720, 720, bunt, 90, "confetti", 820, 1.5, 11, g=520); [P.halo(720, 800, 560 - 80 * i, c, .32 * ss(bunt, bunt + .2, t)) for i, c in enumerate(((255, 80, 90), (255, 190, 60), (80, 230, 120), (90, 150, 255)))]; P.word("BUNT!", 330, 1010, 150, bunt, None, "gold", .03, "pop")
        oxi()
        g = ss(sw - .1, sw + .3, t)     # alles wird grau, bei «bunt» kommt die Farbe als Kreis zurueck
        if g > 0 and t < bunt + .7:
            v = ein((t - bunt + .05) / .6, 1.6); farbe = P.img.copy() if v > 0 else None; grau(P, g)
            if v > 0: m = np.zeros((480, 270), np.uint8); cv2.circle(m, (180, 215), int(420 * v), 255, -1, cv2.LINE_AA); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 3), (1080, 1920)).astype(np.float32)[..., None] / 255; P.img[:] = (P.img * (1 - m) + farbe * m).astype(np.uint8)

    # ------------------------------------------------ Hektische Suche in der Kabine, Erde wandert aus dem Fenster
    DINGE = (("film_sw", .42, 0), ("socke", .40, 1), ("handbuch", .40, 2), ("klebeband", .36, 3), ("sandwich", .36, 4), ("tasse", .34, 5), ("film_sw", .36, 6), ("taschentuch", .36, 7), ("schraubenzieher", .5, 8))
    def suche(P, t, oxi):
        s = s0["suche"]; al = .5 + .5 * sn(t * 9); ruhig = ss(farb + .35, zus, t); fort = ein((t - farb + .30) / .5, 2); gx = 640 * ss(such, w("suche", 1, "Die") + .5, t); ro = (1 - ruhig) * al; cy = fenster(P, 540, "eckig", (.86 - .16 * ro, .88 - .12 * ro, 1.12 + .10 * ro), (18 + gx, -88 - gx * .06, 100) if gx < 630 else None, mood="wow" if t < zus else "sad", leer=ss(weg - .25, weg, t))
        P.halo(110, 300, 380, (255, 50, 40), .55 * ro); P.halo(970, 300, 380, (255, 50, 40), .55 * ro)
        if ruhig < 1:
            R = np.random.default_rng(6)
            for nm, sc, i in DINGE:
                if nm == "schraubenzieher": nm = "screwdriver"
                v = R.uniform(.28, .5) * (1 if i % 2 else -1); u = ((t - s) * abs(v) + i * .37) % 1.0; x = lerp(-180, 1260, u if v > 0 else 1 - u); y = 420 + (i * 173) % 640 + 70 * sn(t * 1.6 + i * 2); P.p(nm, x, y + (1000 if i % 2 else -1300) * fort, sc, None, rot=(t * 110 * (1 if i % 2 else -1) + i * 50), sh=.3)
            a = ein(ruhig, 2) * 900; P.p("frank_float", 215 + 45 * sn(t * 2.9), 850 + 50 * sn(t * 4.1) + a, .84, None, rot=26 * sn(t * 2.3), fps=48, sh=.35); P.p("bill_shock", 500 + 40 * sn(t * 3.4 + 2), 1150 + 20 * sn(t * 5) + a, .84, None, anchor="foot", fps=40, rot=9 * sn(t * 4), sh=.35)
            if t < farb: P.p("jim_float", 790 + 60 * sn(t * 2.5 + 3), 720 + 60 * sn(t * 3.7) + a, .84, None, rot=-30 * sn(t * 2.1), fps=48, sh=.35)
            n = int(27 * cl((t - halb) / (farb - halb))); P.p("stoppuhr", 175, 290, .40, halb - .1, zus - .15, rot=4 * sn(t * 30) * (n < 27), frame=n); P.count(f"{n} s", 590, 285, 210, halb, zus - .15, "cream")
            if t >= farb - .05: P.halo(600, 560, 330, (255, 200, 90), .3 * (1 - ruhig)); P.p("jim_float", 780, 850 + a, .95, None, fps=30, sh=.35); P.p("film_farbe", 600, 560 + a, .66, farb - .05, None, rot=10 * sn(t * 4)); P.burst(600, 560, farb, 40, "confetti", 520, 1.2, 8); P.burst(600, 560, farb, 7, "star", 300, .7, 9, size=.7)
        if t > zus - .2: P.word("ZU SPÄT!", 540, 246, 196, zus - .10, s1["suche"] - .40, "rot", .025, "pop"); P.p("bill_sad", 800, 1155, .92, zus + .15, s1["suche"] - .32, anchor="foot", inn="drop"); P.word("?", 540, cy - 40, 170, weg - .05, s1["suche"] - .40, "cream", 0, "pop", wave=10)
        oxi()

    # ------------------------------------------------ Jim findet sie im anderen Fenster, Farbfoto
    def fund(P, t, oxi):
        s = s0["fund"]; ph = kl2 + .05
        if t < ph + .05:
            q = ss(s, s + .45, t); fenster(P, 540, "eckig", (lerp(.86, 1.02, q), lerp(.88, .94, q), lerp(1.12, .98, q)), None, leer=1 - ss(jim, jim + .3, t)); cy = fenster(P, 540 + CX, "rund", (1.08, 1.06, .84), (0, 120 - 150 * ss(jim, hier, t), 112), horizont=170, mood="love" if t > hier else "happy"); X = CX
            P.halo(X + 540, cy - 30, 560, (140, 190, 255), .14 + .05 * sn(t * 6)); P.p("jim_point", X + 185, 1150, .98, None, anchor="foot", sh=.35, fps=36); P.tag("Jim Lovell", X + 250, 268, 58, "orange", jim - .05); P.word("DA!", X + 740, 262, 180, hier - .06, None, "gold", .03, "pop"); P.burst(X + 540, cy - 30, hier, 14, "heart", 560, 1.1, 5, g=-80); P.burst(X + 540, cy - 30, hier + .05, 10, "star", 600, .9, 6)
            a = ss(andf, andf + .2, t); sucher(P, X + 540, cy - 30, lerp(640, 440, a), lerp(560, 380, a), a)
        else:
            u = t - ph; k = back(u / .5, 1.3); P.halo(540, 690, 860, (255, 200, 120), .55); P.strahlen(540, 690, 900, (255, 214, 140), 16, .5, 14); bild(P, "farbe", 540, 690, 1.02 * max(.02, k) + .02 * u, 4 - 2.5 * sn(t * 1.6) + 50 * (1 - min(1, k)))
            P.burst(540, 690, ph, 110, "confetti", 980, 1.7, 21, g=560); P.burst(540, 690, ph, 12, "star", 900, 1.1, 22)
            for i, (c, f_) in enumerate(zip("FARBE!", ("rot", "gold", "gruen", "blau", "lila", "rot"))): P.word(c, 235 + 122 * i - (16 if i > 4 else 0), 262, 178, infa - .12 + i * .04, None, f_, 0, "pop", wave=10)
            P.p("film_farbe", 905, 1040, .52, ph + .35, rot=8 * sn(t * 3))
        oxi()

    # ------------------------------------------------ Daumen verdeckt die Erde samt 3,5 Milliarden Menschen; Licht aus
    LEUTE = ("maedchen_wave", "bauer_cheer", "oma_wave", "koenig_wave", "forscherin_cheer", "mann_wave", "junge_cheer", "aerztin_wave", "polizist_wave", "frau_cheer")
    def daumen(P, t, oxi):
        zu = ss(ganz, versch + .22, t); cy = fenster(P, 540, "eckig", (1.10, .92, 1.0), (0, -20, 66), horizont=None, sc=1.12, mood="happy" if t < ganz else "wow") if t < ox3 - .15 else fenster(P, 540, "eckig", (1.10, .92, 1.0), None, horizont=None, sc=1.12); ey = cy - 22
        P.halo(540, ey, 420, (140, 190, 255), .14 * (1 - zu)); dk = ss(ox3 - .12, ox3 + .08, t)
        fx, fy = track([(0, (900., 1500.)), (hob - .1, (330., 150.), .7, "back"), (ganz, (0., 0.), .72)], t); rr = -13 + 2 * sn(t * 2.6) + 12 * (1 - zu); q = math.radians(rr); ox, oy = -167 * cs(q) + 225 * sn(q), -167 * sn(q) - 225 * cs(q)     # (ox, oy) = breite Stelle des Daumens relativ zur Bildmitte
        if t > hob - .15 and dk < .98: P.p("daumen_hand", 540 + fx - ox, ey + fy - oy + 4 * sn(t * 3), 1.15, None, rot=rr, fps=24, sh=.5, a=1 - dk)
        P.word("DIE GANZE ERDE", 540, 232, 112, ganz - .1, versch - .05, "cream", .02, "pop"); P.word("WEG!", 540, 236, 190, versch + .20, mit_ - .1, "gold", .03, "pop"); P.burst(540, ey, versch + .22, 30, "spark", 460, .8, 8)
        if t > mit_ - .1:
            v = 3.5e9 * eout((t - mill + .1) / 1.2, 2.2); q = int(v); tx_ = f"{q:,}".replace(",", "'"); P.count(tx_, 540, 236, 150, mill - .15, None, "gold", maxw=980) if t > mill - .15 else None
            for i, nm in enumerate(LEUTE): x = 66 + 105 * i; P.p(nm, x, 1150 - 26 * (i % 2), .40, mit_ + .05 + i * .09, anchor="foot", inn="drop", phase=i * .17, sh=.3)
        oxi()
        dk = ss(ox3 - .12, ox3 + .08, t) * (1 - ss(s1["daumen"] - .34, s1["daumen"] - .06, t))
        if dk > 0:     # Licht aus: nur noch Oxi im Schein, dann Taschenlampe
            an = ss(licht - .05, licht + .06, t); m = np.full((480, 270), .17, np.float32); yy, xx = np.mgrid[0:480, 0:270].astype(np.float32); m += .80 * np.clip(1 - np.hypot((xx - 200) / 78, (yy - 232) / 92), 0, 1) ** .6; lx, ly = 137., 232.; dx, dy = lx - xx, yy - ly; wb = np.arctan2(dy + (dx * .42), np.maximum(dx, .1)); m += an * 1.0 * np.exp(-(wb / .36) ** 4) * (dx > 0) * np.clip(1.15 - dx / 260, 0, 1); m = cv2.resize(np.clip(m, 0, 1.05), (1080, 1920), interpolation=cv2.INTER_LINEAR)[..., None]; P.img[:] = np.clip(P.img * (1 - dk + dk * m), 0, 255).astype(np.uint8)
            if an > 0:     # Lichtstrahl
                lay = np.zeros((480, 270, 3), np.uint8); wk = 14 * sn(t * 4); cv2.fillPoly(lay, [np.int32([(126, 224), (126, 218), (0, 96 + wk), (0, 214 + wk)])], (60, 120, 140), cv2.LINE_AA); lay = (cv2.GaussianBlur(lay, (0, 0), 4) * np.linspace(.35, 1, 270)[None, :, None] * an).astype(np.uint8); cv2.add(P.img, cv2.resize(lay, (1080, 1920)), P.img)
            if t > ox3 + .1: fl = P.fixed; fl.p("taschenlampe", 590, 925 + 6 * sn(t * 3), .50, ox3 + .1, rot=22 + 3 * sn(t * 4), flip=True, sh=0); fl.halo(500, 890, 260, (255, 240, 170), .8 * an)

    # ------------------------------------------------ Schluss: Mond erkunden, Erde entdecken, zurueck in den Rahmen
    def schluss(P, t, oxi):
        s = s0["schluss"]; schnee(P); fr = T - 1.35; x2 = ein((t - und2 + .1) / .35, 2)
        if t < und2 + .3:
            P.halo(740 + 900 * x2, 560, 520, (200, 210, 255), .5); mk = back((t - wir + .2) / .5, 1.4) if t > wir - .2 else 0
            if mk: P.planet("moon", 740 + 1000 * x2, 590, 215 * mk, lon=t * 12, lat=6, sun=(-38, 24), glow=(200, 210, 255))
            bx = 540 - 300 * ss(wir - .3, wir + .1, t) - 900 * x2; P.p("bill_wave" if t < wir - .1 else "bill_cheer", bx, 1150, 1.10 - .16 * ss(wir - .3, wir + .1, t), s + .03, anchor="foot", inn="drop"); P.tag("Bill Anders", bx, 480 if t < wir - .2 else 560, 58, "blau", and_ - .25, wir - .25)
            P.word("SPÄTER", 540, 262, 170, w("schluss", 0, "Später") - .1, wir - .2, "cream", .03); P.word("ZIEL: MOND", 540, 262, 140, los, und2 - .12, "cream", .025, "pop")
            if t > wir - .1:
                q = ss(wir, mond + .1, t); pt = lambda v: (lerp(430, 650, v), lerp(860, 650, v) - 170 * sn(pi * v)); a, b = pt(q), pt(max(0, q - .04)); P.trail([(pt(max(0, q - .30 + .03 * i))[0] + 1000 * x2, pt(max(0, q - .30 + .03 * i))[1]) for i in range(11)], (90, 200, 255), 15, 1 - ss(mond, erk, t)); P.p("csm", a[0] + 1000 * x2, a[1], .50 * (1 - .5 * q), wir - .1, mond - .08, flip=True, fps=20, rot=math.degrees(math.atan2(a[1] - b[1], a[0] - b[0])) if q > .04 else -50)
            if t > erk - .3: g = 26 * sn((t - erk) * 5); lupe(P, 790 + g + 1000 * x2, 640 + 18 * cs((t - erk) * 5), .98 * back((t - erk + .25) / .4, 1.5), t)
        if t > und2 - .1:
            k = back((t - und2) / .7, 1.25) if t < fr else 1.; q = ss(fr - .1, fr + .42, t); x, y, R = lerp(540, FX + 16 * FS, q), lerp(700, FY + 23.5 * FS - 98 * FS, q), lerp(318 + 14 * sn(t * 3), 112 * FS, q)
            q0 = ss(und2 - .1, und2 + .3, t); P.halo(540, 700, 800, (255, 190, 120), .55 * q0); P.strahlen(540, 720, 820, (255, 200, 130), 14, .45 * q0, 8)
            P.burst(540, 700, erde2, 34, "heart", 900, 1.3, 14, g=-90); P.burst(540, 700, ent, 34, "star", 860, 1.1, 15)
            if t > fr - .1: X, Y, z = P.xy(FX, FY + 23.5 * FS); blit(P.img, foto("leer", False), X, Y, FS * z * lerp(1.6, 1, q), 0, cl(q * 1.6))
            if q < 1 and k > .01: P.planet("earth", x, y, R * max(0, k), lon=-25 - 22 * (1 - q), lat=8 - 16 * q, sun=SUN, glow=(120, 180, 255)); P.eyes(x, y, R * max(0, k), "love" if t > erde2 - .2 else "happy", t, a=1 - q)
            P.word("ENTDECKT:", 540, 236, 130, ent - .12, fr - .1, "cream", .025, "pop")
            if t > fr: u = eout((t - fr) / .5, 3); rahmen(P, FX, FY, FS * lerp(1.9, 1., u), "farbe", lerp(-14, 1.3 * sn((t - T) * 1.7), u)) if q >= 1 else rahmen_ueber(P, u); P.word("24.12.1968", 540, 236, 150, fr + .35, None, "cream", .02, shine=T + 1)
        oxi()
    def rahmen_ueber(P, u):     # Rahmen faehrt von vorn heran, waehrend die Erde ins Bild schrumpft
        X, Y, z = P.xy(FX, FY); q = prop("rahmen_weihnacht")["spr"][0]; sc = FS * lerp(1.9, 1., u); blit(P.img, q, X, Y, sc * z, lerp(-14, 0, u), cl(u * 3))

    A = lambda **k: k; fr = T - 1.35
    return dict(
        counter=None, mood="warm", theme=dict(hook="rose", apollo="space", orbit="deep", rise="space", film="teal", suche="space", fund="dusk", daumen="cold", schluss="rose"),
        trans=dict(apollo="up", orbit="right", rise="left", film="zoom", suche="left", fund="none", daumen="right", schluss="left"),
        scenes=dict(hook=hook, apollo=apollo, orbit=orbit, rise=rise, film=film, suche=suche, fund=fund, daumen=daumen, schluss=schluss),
        cam=[(0, (0, 0, 1.0)), (verp, (0, 0, 1.05), .4), (s0["apollo"], (0, 0, 1.0), .001), (erste - .25, (CX, 0, 1.0), .6), (herd - .1, (CX, 0, 1.05), .5), (s0["orbit"], (0, 0, 1.0), .001), (rund, (0, 0, 1.05), 1.2), (fen - .28, (CX, 0, 1.0), .55), (falsch, (CX, 0, 1.05), .6), (s0["rise"], (0, 0, 1.0), .001), (erd, (0, -10, 1.10), 1.6), (bill - .3, (0, 0, 1.0), .5), (kam - .1, (-10, -40, 1.12), .6), (s0["film"], (0, 0, 1.0), .001), (s0["suche"], (0, 0, 1.03), .001), (zus - .1, (0, 0, 1.0), .3), (weg - .3, (0, -30, 1.10), .7), (s1["suche"] - .45, (0, 0, 1.0), .42), (jim - .15, (CX, 0, 1.0), .65), (andf, (CX, -20, 1.08), .7), (kl2 + .05, (0, 0, 1.0), .001), (s0["daumen"], (0, 0, 1.0), .001), (ganz, (0, -30, 1.08), .9), (mit_ - .1, (0, 0, 1.0), .4), (s0["schluss"], (0, 0, 1.0), .001)],
        blur=[(erste - .22, erste + .18), (fen - .25, fen + .12), (jim - .1, jim + .3)], warp=[(.02, .5), (flog, 1.2), (erste - .2, .4), (fen - .25, .3), (und2, .5)],
        shake=[(verp + .1, 20), (apo, 10), (herd + .22, 16), (falsch, 9), (w("orbit", 1, "Richtung"), 9), (kl1, 14), (sw, 7), (farb, 10), (zus, 18), (kl2, 18), (versch + .22, 12), (ox3, 9), (ent, 9), (fr + .45, 7)], rumble=[(apo, erste - .1, 11), (such - .2, farb, 7)],
        flash=[(kl1, .85), (kl2, .9), (apo, .10), (licht, .10)],
        oxi=dict(
            keys=[(0, "point", J(yaw=16, look=[20, 10])), (ging - .1, "up", J(yaw=14, look=[18, 14])), (und - .1, "think", J(yaw=16, look=[22, 10])), (verp - .05, "shock", J(yaw=14, look=[20, 12])),
                  (s0["apollo"] - .1, "salute", J(yaw=16, look=[20, 12])), (flog, "up", J(yaw=14, look=[18, 18])), (drei, "wave", J(yaw=14, look=[18, 4])), (erste - .25, "fly", J(yaw=34, roll=16, legs="fly", fl=1.5, look=[18, 6])), (zum, "hold", J(yaw=-16, look=[-20, 12])), (ox1 - .15, "think", J(yaw=-10, look=[-10, 6], tilt=8)), (herd - .1, "shock", J(yaw=-14, look=[-20, 4])), (aus + .2, "shrug", J(yaw=-12, look=[-16, 4], tilt=-8)),
                  (s0["orbit"] - .1, "wave", J(yaw=-14, look=[-18, 10])), (kreis, "sideL", J(yaw=-16, look=[-22, 10])), (keiner - .1, "pointL", J(yaw=-14, look=[-16, 14])), (fen - .3, "fly", J(yaw=34, roll=16, legs="fly", fl=1.5, look=[18, 6])), (zeig, "side", J(yaw=16, look=[20, 12])), (falsch, "shrug", J(yaw=12, look=[14, 8], tilt=8)),
                  (s0["rise"] - .1, "think", J(yaw=16, look=[22, 10])), (erd, "shock", J(yaw=16, look=[22, 14])), (bill - .2, "side", J(yaw=18, look=[24, 4])), (kam - .1, "up", J(yaw=16, look=[22, 10])),
                  (kl1, "shock", J(yaw=-14, look=[-20, 12])), (filmw, "think", J(yaw=-14, look=[-20, 8])), (sw + .1, "sad", J(yaw=-14, look=[-20, 6])), (ox2 - .15, "shock", J(yaw=-10, look=[-14, 6])), (w("film", 1, "Aber") - .1, "hold", J(yaw=-6, look=[-6, -4], tilt=8)), (bunt - .1, "up", J(yaw=-4, look=[-4, 6])),
                  (s0["suche"] - .1, "fly", J(yaw=-24, roll=-14, legs="fly", fl=1.8, look=[-16, 4])), (hekt, "shock", J(yaw=-14, look=[-20, 8])), (farb, "up", J(yaw=-14, look=[-18, 12])), (zus, "sad", J(yaw=16, look=[20, 12])),
                  (s0["fund"] - .1, "sad", J(yaw=16, look=[20, 12])), (jim - .1, "fly", J(yaw=34, roll=16, legs="fly", fl=1.5, look=[18, 6])), (hier, "up", J(yaw=-16, look=[-20, 12])), (kl2, "shock", J(yaw=14, look=[18, 12])), (infa, "up", J(yaw=12, look=[16, 12])),
                  (s0["daumen"] - .1, "thumbs", J(yaw=12, look=[14, 6])), (ganz, "think", J(yaw=16, look=[20, 12])), (versch + .2, "shock", J(yaw=14, look=[18, 12])), (mill, "side", J(yaw=16, look=[20, 12])), (ox3 - .15, "shock", J(yaw=-10, look=[-14, 8])), (licht - .15, "hold", J(yaw=-16, look=[-22, 8])),
                  (s0["schluss"] - .1, "sideL", J(yaw=-14, look=[-20, 6])), (wir, "pointL", J(yaw=-14, look=[-18, 14])), (und2, "shock", J(yaw=-14, look=[-20, 12])), (erde2 - .15, "hug", J(yaw=-10, look=[-14, 12])), (fr, "fly", J(yaw=-30, roll=-14, legs="fly", fl=1.5, look=[-14, 8])), (T - .45, "point", J(yaw=16, look=[20, 10]))],
            hops=[ging, verp + .12, apo, drei + .1, ox1, herd + .1, heil, erd + .3, kl1 + .02, ox2, bunt, farb, hier, kl2 + .05, versch + .22, ox3, erde2], spins=[(bunt + .12, .6), (infa + .2, .6)],
            pos=[(0, (165, 1168, .50)), (s0["apollo"] - .15, (160, 1165, .46), .6), (drei - .2, (75, 1165, .30), .4), (erste - .2, (600, 1165, .46), .5), (ox1 - .25, (780, 1190, .80), .45, "back"), (s0["orbit"] - .15, (930, 1165, .46), .5), (fen - .25, (150, 1165, .42), .5), (s0["rise"] - .15, (165, 1165, .50), .5), (s0["film"] - .1, (930, 1165, .44), .4), (filmw - .1, (150, 1165, .50), .45), (ox2 - .3, (750, 1190, .82), .45, "back"),
                 (s0["suche"] - .15, (960, 1165, .42), .5), (zus - .2, (165, 1165, .50), .5), (jim - .2, (930, 1165, .50), .55), (kl2 - .05, (150, 1168, .50), .45), (s0["daumen"] - .15, (170, 1165, .52), .5), (mit_ - .25, (150, 900, .34), .4), (ox3 - .28, (800, 1190, .80), .45, "back"), (s0["schluss"] - .15, (925, 1165, .50), .5), (fr, (165, 1168, .50), .8)],
            face=[(0, "joy"), (und, "think"), (verp, "wow"), (s0["apollo"], "happy"), (flog, "wow"), (drei, "joy"), (ox1 - .1, "think"), (herd - .1, "wow"), (s0["orbit"], "joy"), (rund, "think"), (keiner, "wow"), (fen, "meh"), (falsch, "sad"), (s0["rise"], "think"), (erd, "wow"), (bill, "joy"), (kl1, "wow"), (filmw, "think"), (sw + .1, "sad"), (ox2 - .1, "wow"), (bunt - .05, "joy"), (s0["suche"], "wow"), (farb, "joy"), (zus, "sad"), (jim, "wow"), (hier, "love"), (kl2, "wow"), (infa, "joy"), (s0["daumen"], "happy"), (ganz, "think"), (versch + .15, "wow"), (ox3 - .1, "wow"), (s0["schluss"], "happy"), (und2, "wow"), (erde2 - .1, "love"), (fr + .4, "joy")]),
        sfx=[(.02, "whoosh", .24), (.05, "sparkle", .24), (ging - .15, "whoosh", .24), (welt, "ding", .24), (und - .15, "whoosh", .18), (verp + .08, "crack", .42), (verp + .10, "impact", .42), (verp + .5, "wrong", .20),
             (apo - .05, "rocket", .50, 2.4), (apo, "impact", .30), (drei + .28, "pop", .30), (drei + .52, "pop", .30), (drei + .76, "pop", .30), (erste - .3, "whoosh", .24), (zum + .15, "ding", .26), (herd + .18, "hit", .42), (aus, "explosion", .14), (aus + .1, "pop", .2),
             (heil + .2, "sparkle", .36), (kreis - .1, "whoosh", .16), (rund, "pop", .30), (keiner, "pop", .30), (aufg, "pop", .30), (fen - .3, "whoosh", .24), (zeig, "pop", .24), (falsch, "wrong", .26), (w("orbit", 1, "Richtung"), "hit", .30),
             (tau - .3, "riser", .22), (w("rise", 0, "Mondhorizont") + .4, "sparkle", .40), (griff, "whoosh", .22), (kam, "ding", .20), (kl1 - .02, "shutter", .75), (kl1 + .1, "whoosh", .16), (filmw, "pop", .26), (sw, "wrong", .24), (ox2 - .05, "glitch", .16), (bunt, "correct", .28), (bunt, "sparkle", .36),
             (halb - .1, "tick_loop", .36, farb - halb + .1), (such, "whoosh", .14), (hekt, "whoosh", .16), (farb, "correct", .26), (zus - .02, "wrong", .30), (zus, "impact", .38), (jim - .15, "whoosh", .26), (hier, "sparkle", .42), (kl2 - .02, "shutter", .8), (kl2 + .1, "sparkle", .42), (infa, "correct", .28),
             (dau - .2, "whoosh", .20), (ganz, "riser", .16), (versch + .2, "hit", .42), (mit_ + .1, "pop", .2), (mit_ + .4, "pop", .2), (mit_ + .7, "pop", .2), (mill, "drumroll", .20), (mens, "ding", .26), (ox3 - .05, "glitch", .22), (licht, "pop", .42),
             (and_ - .2, "pop", .24), (wir, "whoosh", .22), (mond, "ding", .24), (und2 - .1, "whoosh", .24), (ent, "impact", .30), (erde2, "sparkle", .44), (fr, "whoosh", .20), (fr + .42, "hit", .28)])
