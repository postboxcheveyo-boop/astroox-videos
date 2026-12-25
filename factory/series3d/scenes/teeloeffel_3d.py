"""teeloeffel-3d: Ein Loeffel Neutronenstern. Oxi will ihn in den Kaffee, jede Szene ist ein neues Hindernis. Wippe, Presse, Stadt im Massstab, Krane bis zum Horizont, Papiermensch, Kueche. Bausteine: scenes/README.md"""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop, Spr, W, H
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
_c = {}
def tausend(v): return f"{int(v):,}".replace(",", "'")

# ------------------------------------------------------------------ Helfer
def tp(P, name, x, y, s, tint=(1, 1, 1), rot=0., frame=None, a=1., fps=30, flip=False, foot=False, phase=0., sh=0., sx=1.):
    q = prop(name); sp = q["spr"][int((P.t + phase) * fps) % q["n"] if frame is None else int(frame) % q["n"]]; X, Y, z = P.xy(x, y); ay = sp.h * .985 if foot else None
    if sh: S = sp.shadow(); S3.blit(P.img, S, X + 14 * s * z, Y + 26 * s * z, s * z * 4, rot, sh * a, None if ay is None else S.w / 2, None if ay is None else (ay + 60) / 4, sx)
    S3.blit(P.img, sp, X, Y, s * z, rot, a, None, ay, (-1 if flip else 1) * sx, tint=tint)
def dreh(x, y, w): r = rad(w); return x * cs(r) - y * sn(r), x * sn(r) + y * cs(r)
def linie(P, a, b, th, col): (x0, y0, z), (x1, y1, _) = P.xy(*a), P.xy(*b); cv2.line(P.img, (int(x0 * 8), int(y0 * 8)), (int(x1 * 8), int(y1 * 8)), tuple(col[::-1]), max(1, int(th * z)), cv2.LINE_AA, 3)
LEUTE = ["maedchen_cheer", "mann_wave", "oma_cheer", "junge_cheer", "frau_wave", "bauer_cheer", "aerztin_wave", "professor_cheer", "sportler_cheer", "koenig_wave", "forscherin_cheer", "chef_wave", "reporterin_cheer", "polizist_wave", "pilot_cheer", "forscher_cheer", "ingenieurin_wave", "richter_cheer", "praesident_wave", "ingenieur_cheer", "galilei_wave"]
LEUTE += LEUTE[3:9]
SCHOCK = [n.rsplit("_", 1)[0] + "_shock" for n in LEUTE]
def menge(reihen, dx, dy):      # Menschen-Pyramide, hinten zuerst: (u, v, nr)
    A, k = [], 0
    for r, n in enumerate(reihen):
        for i in range(n): A.append(((i - (n - 1) / 2) * dx, r * dy, k)); k += 1
    return sorted(A, key=lambda q: -q[1])
def wippe(P, x, y, w, s=.80):
    """Drehpunkt (x, y), Winkel w (positiv = rechts unten); gibt Funktion (u, v) -> Bildpunkt auf dem Brett zurueck"""
    tp(P, "wippe_fuss", x, y + 118 * s, s, sh=.3); tp(P, "wippe_brett", x, y - 34 * s, s, rot=w, sh=.25)
    def an(u, v): a, b = dreh(u, -v - 14 * s, w); return x + a, y - 34 * s + b
    return an
def loeffel(P, x, y, s, was="stern", rot=0., a=1., glut=1., sh=.35):
    """(x, y) = Mitte der Laffe"""
    ax, ay = dreh(453 * s, -20 * s, rot)
    if was == "stern" and glut: P.halo(x, y - 40 * s, 520 * s * (1 + .05 * sn(P.t * 7)), (110, 180, 255), .75 * glut * a)
    tp(P, "loeffel_" + was, x + ax, y + ay, s, rot=rot, a=a, sh=sh)
    if was == "stern" and glut: P.halo(x, y - 60 * s, 260 * s, (190, 225, 255), .30 * glut * a)
def stern(P, x, y, R, mood="happy", a=1., lon=None): P.sonne(x, y, R, "stern_neutron", lon); R > 26 and mood and P.eyes(x, y, R * .9, mood, P.t, (0, 0), a)
def boden(P, name, y, R=900, glow=None):      # grosse Kugel als Boden, y = Horizont in der Mitte
    X, Y, z = P.xy(540, y + R); glow and P.halo(540, y + 120, 900, glow, .5); q = S3.planet_img(name, R * z, -6 + P.t * .8, 20); S3.blit(P.img, q, X, Y, R * z / q.R, tint=(1, 1, 1) if name == "earth" else (.80, .50, .36))
def dampf(P, x, y, s=1.):
    for i in range(6):
        u = (P.t * .42 + i / 6) % 1; P.halo(x + (i % 3 - 1) * 70 * s + 26 * s * sn(P.t * 1.7 + i * 2), y - 230 * s * u, (46 + 60 * u) * s, (255, 236, 220), .34 * sn(pi * u))
def neutron(P, x, y, s, a=1.): tp(P, "kugel", x, y, s, tint=(1.12, .86, .70), a=a, sh=.25); P.label("n", x, y - 6 * s, max(10, int(150 * s)), (24, 40, 92))
def kueche(P, y=745, sc=1.12, hell=1.):
    sp = prop("kuechenwand")["spr"][0]; X, Y, z = P.xy(540, y); S3.blit(P.img, sp, X, Y, sc * z, tint=(hell,) * 3); u = int(Y + sp.h * sc * z / 2 - 5); l, r = max(0, int(X - sp.w * sc * z / 2)), min(W, int(X + sp.w * sc * z / 2))
    if 0 < u < H and r > l: P.img[u:, l:r] = P.img[u - 3:u, l:r].mean((0, 1)).astype(np.uint8)
def ruhig(P, k=.66, a=1130):      # unter dem Untertitel sanft abdunkeln
    g = 1 - (1 - k) * np.clip((np.arange(a, H) - a) / 220, 0, 1); z = P.img[a:H]; z[:] = cv2.multiply(z, np.broadcast_to((g * 255).astype(np.uint8)[:, None, None], z.shape), scale=1 / 255)
def papiermann():      # Blatt mit flachgedrueckter Figur
    if "pm" not in _c:
        q = prop("paper")["spr"][0].m[0].astype(np.float32); f = prop("astronaut_shock")["spr"][10].m[0].copy(); al = f[..., 3:].copy(); f = np.dstack([cv2.pyrMeanShiftFiltering(f[..., :3].copy(), 14, 48), al]).astype(np.float32); h, w = q.shape[:2]; q = cv2.resize(q, (650, 880), interpolation=cv2.INTER_CUBIC); h, w = q.shape[:2]; fh = int(h * .74); fw = int(f.shape[1] * fh / f.shape[0] * 1.12); f = cv2.resize(f, (fw, fh), interpolation=cv2.INTER_CUBIC); y, x = (h - fh) // 2, (w - fw) // 2; r = q[y:y + fh, x:x + fw]; al = np.clip(f[..., 3:] / 255, 0, 1); r[..., :3] = r[..., :3] * (1 - al) + (f[..., :3] * .86 + al * 255 * .14)
        _c["pm"] = Spr(q.clip(0, 255).astype(np.uint8), True)
    return _c["pm"]
def presskopf():      # oberer Balken nochmals vorn, damit die Stange darin verschwindet
    if "pk" not in _c: q = prop("presse_gestell")["spr"][0].m[0].copy(); q[330:] = 0; _c["pk"] = Spr(q, True)
    return _c["pk"]
def KRANE():      # Krane in Reihen bis zum Horizont, vorn gross
    if "kr" not in _c:
        A, y, k = [], 1130., 0
        while y > 560 and len(A) < 420: s = .30 * .90 ** k; m = int(1240 / (760 * s)) + 1; A += [(540 + (i - (m - 1) / 2 + (k % 2) * .5) * 760 * s, y, s) for i in range(m)]; y -= 330 * s; k += 1
        _c["kr"] = A[::-1]
    return _c["kr"]
def kran(P, x, y, s, w=0., schatten=.3):
    """(x, y) = vordere Raupenkante am Boden, w = Kippwinkel; gibt die Mastspitze zurueck"""
    mx, my = dreh(-130 * s, -566 * s, w); tp(P, "kran", x + mx, y + my, s, rot=w, sh=schatten); tx, ty = dreh(332 * s, -1123 * s, w); return x + tx, y + ty
def seil(P, a, b, haken=1.): linie(P, a, b, 7, (30, 26, 48)); linie(P, a, b, 4, (232, 236, 246)); haken and _haken(P, b[0], b[1], 34 * haken)

def direct(V):
    Z = worte(V); T = V.dur

    def hook(P, t, oxi):     # 0.00 - 6.53
        h = Z["hook"]; A = P.teil(h.a, h[1] - .12, None, "links")
        if A:
            land = h("wiegt"); boden(A, "earth", 1035, 900, (90, 150, 255)); k = spring((t - land) / 1., 1.7, 4.2) if t > land else 0; w = lerp(13, -13, k) + .6 * sn(t * 3); an = wippe(A, 540, 862, w, .84)
            for u, v, i in menge((7, 6, 5, 4), 58, 62):      # alle Menschen fliegen hoch
                e = t - land - .04 - (i % 5) * .025; f = 0.
                if e > 0: d = .95 + .10 * (i % 4); q = e / d; f = 4 * q * (1 - q) * (105 + 26 * (i % 3)) if q < 1 else 60 * abs(sn((e - d) * 7)) * math.exp(-(e - d) * 3)
                x, y = an(262 + u * .92, v + f); tp(A, (SCHOCK if e > 0 and f > 30 else LEUTE)[i], x, y + 6, .235, rot=w * .5 + (24 * sn(e * 7 + i) if f > 40 else 0), foot=True, phase=i * .23, sh=.2)
            yl = -430 * (1 - ein(cl((t + .2) / (land + .2)), 3)) if t < land else 0; x, y = an(-300, 26); x = lerp(x, 250, 1 - ss(.2, land, t)); loeffel(A, x, y + yl * .62 - (10 if t < land else 0), .40, rot=w * (1 if t > land else .4))
            t > land and A.burst(x, y + 30, land, 44, "spark", 420); t > land and A.burst(x, y + 40, land, 18, "star", 380, 1.1, 3)
            A.fixed.word("1 TEELÖFFEL", 540, 285, 172, -.8, None, "gold", .03, "pop") if t < h[1] - .4 else A.word("1 TEELÖFFEL", 540, 285, 172, -9, None, "gold", 0, "pop"); A.word("SCHWERER ALS ALLE MENSCHEN", 540, 400, 90, h("mehr") - .1, None, "cream", .02, "pop")
        B = P.teil(h[1] - .12, None, "rechts")
        if B:
            kueche(B); hb = 14 * sn(t * 2.6); tp(B, "kaffeetasse", 330, 930, .43, sh=.4); dampf(B, 310, 780, .8); loeffel(B, 250, 560 + hb, .42, rot=-6); B.p("fragezeichen", 480, 360, .75, h("Kaffee") - .1, sh=.3)
        oxi()

    def sternszene(P, t, oxi):     # 6.53 - 19.58
        h = Z["stern"]; A = P.teil(h.a, h[1] - .1, None, "oben")
        if A:      # Loeffel gross, daraus steigt der Neutronenstern
            j = h("Neutronenstern") - .12; k = ss(h.a, j, t); q = eout((t - j) / .7, 3); s = lerp(.62, .86, k) * (1 - .32 * q); y = lerp(720, 790, k) + 170 * q; x = lerp(330, 370, k); A.strahlen(x, y - 60, 620, (120, 180, 255), 14, .35, 9); loeffel(A, x, y, s, rot=-3 + 2 * sn(t * 1.6))
            for i in range(14): u = (t * .55 + i / 14) % 1; w = i * 2.4; A.halo(x + 330 * s * cs(w) * (1 - .3 * u), y - 90 * s - 330 * u, 26 * (1 - u) + 8, (150, 205, 255), .8 * sn(pi * u))
            A.tag("Was ist das?", 720, 500, 58, "blau", h("Material") - .1, j - .1, rot=5)
            if q > 0: A.burst(x, y - 60, j, 40, "spark", 520); stern(A, lerp(x, 540, q), lerp(y - 80, 640, q), lerp(16, 205, back((t - j) / .6, 1.6)), "joy" if q > .5 else None); A.word("NEUTRONENSTERN", 540, 330, 112, j + .10, None, "cream", .02, "pop")
        B = P.teil(h[1] - .1, h[2] - .1, "unten", "links")
        if B:      # Riesenstern explodiert, ein kleiner Rest bleibt
            e = h("Explosion") - .02; r0 = h("riesigen") - .25; g = back((t - r0) / .7, 1.3); zit = ss(e - .9, e, t)
            if t < e:
                R = lerp(150, 285, g) * (1 + .05 * zit * sn(t * 34)) * (1 - .30 * ss(e - .16, e, t)); B.sonne(540 + 7 * zit * sn(t * 51), 660, R, "stern_riese"); B.eyes(540 + 7 * zit * sn(t * 51), 660, R * .86, "happy" if t < h("nach") else "wow", t)
                B.tag("RIESENSTERN", 540, 290, 72, "rot", h("riesigen"), e - .15)
            else:
                u = t - e; stern(B, 540, 660, 40 + 5 * sn(t * 6), None)
                for i in range(3): r = (90 + 640 * eout(u / 1.3, 2)) * (1 - i * .17); _ring(B, 540, 660, r, 46 * (1 - cl(u / 1.5)) + 5, ((255, 150, 70), (255, 96, 120), (150, 130, 255))[i], (1 - ss(.7, 1.45, u)) * .8)
                B.ablauf("nova", 540, 660, 1.9, e); B.burst(540, 660, e, 90, "spark", 900, 1.2, 4); B.burst(540, 660, e, 30, "star", 760, 1.2, 6); B.tag("Rest: Neutronenstern", 540, 830, 58, "blau", e + .45)
        C = P.teil(h[2] - .1, None, "rechts")
        if C:      # Presse: Proton + Elektron = Neutron
            d = h("zusammengepresst"); u1 = d + .95; y0, s = 750, .70; kp = ein(cl((t - d + .1) / .75), 2) * (1 - .33 * ss(h("fast"), h("fast") + .4, t)); unten = y0 + 372 * s * 1.0; sy = lerp(-250, 118, kp); pl = y0 + sy * s + 226 * s
            zi = 6 * sn(t * 60) * (d < t < u1); tp(C, "presse_gestell", 540, y0 + zi * .4, s, sh=.35); C.halo(540, y0 + 130, 330, (255, 120, 90), .7 * ss(d, d + .6, t) * (1 - ss(u1 + .2, u1 + 1., t)))
            n = 7; raum = unten - pl; mix = ss(d + .35, d + .80, t)
            for i in range(n):
                x = 540 + (i - (n - 1) / 2) * 60; wa = i * 1.9 + t * 2.4; hh = max(0, raum - 90); yy = unten - 34 - hh * (.5 + .42 * sn(wa)) * (1 - mix); dx = 26 * (1 - mix)
                if mix < .98: tp(C, "proton", x - dx, yy, .165, a=1 - ss(.8, 1, mix)); tp(C, "elektron", x + dx, yy + 26 * cs(wa * 1.7) * (1 - mix) - 6, .115, a=1 - ss(.8, 1, mix))
            if mix > .8:      # dicht an dicht, der Stempel bleibt drauf
                for i in range(17): zw = i >= 9; xx = 540 + ((i - 9 - 3.5) if zw else (i - 4)) * 50; yy = min(unten - 29 - 44 * zw, unten - 29); yy = max(yy, pl + 24) if zw else yy; neutron(C, xx + 1.6 * sn(t * 31 + i * 2), yy + 1.2 * sn(t * 37 + i), .195, ss(.8, 1, mix))
            tp(C, "presse_stempel", 540, y0 + sy * s + zi, s, sh=.2); X, Y, z = C.xy(540, y0 + zi * .4); S3.blit(C.img, presskopf(), X, Y, s * z)
            for i in range(3): kk = (t * 2.2 + i / 3) % 1; a_ = ss(h("stark") - .2, h("stark"), t) * (1 - ss(u1 - .1, u1 + .1, t)); a_ > .02 and [_keil(C, 540 + q * 300, 540 + 90 * i + 50 * kk, 34, (255, 190, 70), a_ * sn(pi * kk)) for q in (-1, 1)]
            C.burst(540, unten - 30, d + .72, 46, "spark", 520); C.word("ZUSAMMENGEPRESST", 540, 300, 100, h("stark") - .1, h("fast") - .25, "cream", .015, "pop"); C.word("NEUTRONEN", 540, 300, 150, h("Neutronen", 2) - .12, None, "blau", .025, "pop")
        oxi()

    def stadt(P, t, oxi):     # 19.58 - 27.93
        h = Z["stadt"]; c = h("Aber") - .12; A = P.teil(h.a, c, None, "links")
        if A:      # Kugel und Stadt im gleichen Massstab
            q = ss(h[1] - .15, h[1] + .45, t); R = 232; y = lerp(650, 542, q) + 8 * sn(t * 2); n_ = h("nur") - .15; gr = lerp(1.72, 1., back((t - n_) / .6, 1.5)) if t > n_ else 1.72 + .10 * sn((t - h.a) * 5)
            for i in range(26):      # Sternenstaub wird vom Stern angezogen
                u = (t * .75 + i * .618) % 1; b_ = i * 2.399 + 2.2 * u; rr = lerp(620, R * gr * .95, u ** 1.5); q < .5 and A.halo(540 + rr * cs(b_), y + rr * .85 * sn(b_), 22 * (1 - .4 * u), (170, 215, 255), .95 * sn(pi * u))
            stern(A, 540, y, R * gr, "happy" if q < .5 else "wow")
            if q > 0: yc = lerp(1500, 985, eout((t - h[1] + .15) / .6, 3)); A.halo(540, yc, 420, (90, 200, 255), .4); tp(A, "stadtinsel", 540, yc, 232 / 528, frame=0, sh=.4)
            for x in (540 - R, 540 + R):
                for i in range(12): yy = y + 30 + i * 42; k = ss(h("20") + i * .03, h("20") + .2 + i * .03, t); yy < lerp(900, 950, q) and A.halo(x, yy, 13 * k, (255, 226, 140), .95 * k)
            yd = lerp(945, 818, q); A.dim(540 - R, 540 + R, yd, h("20") - .1); A.count("20 km", 540, lerp(300, 208, q) if False else 285 if q < .5 else 285, 150, h("20") - .12, h[1] - .05, "gold"); q > .3 and A.word("GLEICH GROSS", 540, 240, 100, h("wie") - .1, None, "cream", .02, "pop"); A.tag("20 km", 540, 818, 50, "gold", h("Stadt") - .05)
        B = P.teil(c, None, "rechts")
        if B:      # Wippe: Sonne gegen Neutronenstern
            land = h("schwerer") + .12; k = spring(t - land, 1.5, 3.8) if t > land else 0; w = lerp(12, -14, k) + .5 * sn(t * 3); an = wippe(B, 540, 850, w, .92); boden_ = B.halo(540, 1090, 420, (120, 110, 220), .5)
            e = t - land; f = max(0, 4 * (e / 1.0) * (1 - e / 1.0) * 120) if 0 < e < 1 else 0; x, y = an(300, 150 + f); B.sonne(x, y, 150, "sun"); B.eyes(x, y, 130, "wow" if t > land else "happy", t); x, y = an(-340, 44); yl = -620 * (1 - ein(cl((t - c) / (land - c)), 2)) if t < land else 0; stern(B, x, y + yl, 44, "joy")
            B.burst(x, y + 40, land, 46, "spark", 440); B.tag("Sonne", 860, 330, 54, "orange", c + .1, h("schwerer") + .15); B.tag("Neutronenstern", 300, 1068, 50, "blau", land + .15); B.word("SCHWERER!", 540, 300, 150, h("als") - .1, None, "gold", .025, "pop")
        oxi()

    def waage(P, t, oxi):     # 27.93 - 37.29
        h = Z["waage"]; A = P.teil(h.a, h[1] - .1, None, "links")
        if A:      # Digitalwaage gibt auf
            au = h("Milliarden") - .05; br = h("Tonnen") + .10; pl = ss(br, br + .13, t); zi = 7 * sn(t * 55) * (au < t < br); fall = eout((t - h.a) / .45, 2); s = 1.02; ky = 1 - .62 * pl; q = prop("waage_digital")["spr"][0]; X, Y, z = A.xy(540 + zi, 1150); S3.blit(A.img, q, X, Y, s * ky * z, 0, 1, None, q.h * .985, (1 + .16 * pl) / ky)
            yo = 1150 - 478 * s * .80 * ky; loeffel(A, 330 + zi, yo - 30 - 700 * (1 - fall), .52, rot=-2 + 5 * pl)
            A.burst(540, 1050, br, 60, "spark", 620); A.burst(540, 1050, br, 16, "star", 560, 1.1, 5)
            if pl < .3: v = 4.0e9 * ein(cl((t - h("wiegt") + .5) / (br - h("wiegt") + .5)), 3); S3.label(A.img, tausend(v) if t > h.a + .5 else "0", X, A.xy(0, 1150 - 478 * s * .5 + 105 * s)[1], 50, (120, 255, 170))
            else: A.tag("FEHLER", 540, 1150 - 62, 50, "rot", br + .1)
            A.word("MILLIARDEN", 540, 300, 160, au, None, "gold", .02, "pop"); A.word("TONNEN", 540, 440, 130, h("Tonnen") - .1, None, "cream", .02, "pop")
        B = P.teil(h[1] - .1, h[2] - .04, "rechts", "oben")
        if B:      # alle Menschen auf der Waage, Messlatte bis 1 Milliarde
            q = prop("waage_digital")["spr"][0]; X, Y, z = B.xy(400, 1150); S3.blit(B.img, q, X, Y, .80 * z, 0, 1, None, q.h * .985); yo = 1150 - 478 * .80 * .80
            for u, v, i in menge((7, 6, 5, 4, 3), 78, 88):
                e = t - h[1] + .05 - (5 - i % 6) * .02 - v / 100 * .13; k = eout(e / .35, 2)
                if e > 0: tp(B, LEUTE[i], 400 + u, yo + 62 - v - 700 * (1 - k) - 16 * abs(sn(t * 5 + i)) * (e > .5), .30, foot=True, phase=i * .27, sh=.2)
            v = .39 * ss(h("Menschen"), h("nicht"), t); S3.label(B.img, f"{v:.2f}".replace(".", ",") + " Mrd. t", X, B.xy(0, 1150 - 478 * .80 * .5 + 105 * .80)[1], 44, (120, 255, 170))
            x, y0, y1 = 860, 1050, 470; linie(B, (x, y0), (x, y1), 60, (24, 18, 46)); linie(B, (x, y0), (x, y0 - (y0 - y1) * v), 44, (90, 230, 140)); kk = back((t - h("eine") + .1) / .4, 1.8)
            if t > h("eine") - .1: linie(B, (x - 80 * kk, y1), (x + 80 * kk, y1), 12, (255, 90, 80))
            B.tag("1 Milliarde t", 835, 412, 46, "rot", h("eine") - .1); B.tag("0,39", x, y0 - (y0 - y1) * v, 50, "gruen", h("zusammen")); B.word("ALLE MENSCHEN", 540, 262, 112, h("Alle") - .1, None, "cream", .02, "pop")
        C = P.teil(h[2] - .04, None, "unten")
        if C:      # Oxi bricht auf
            C.strahlen(800, 480, 520, (130, 180, 255), 14, .4, 8); stern(C, 800, 480, 150, "happy"); tp(C, "loeffel_leer", 760, 960 + 10 * sn(t * 3), .36, rot=-24, sh=.35)
            for i in range(9): u = i / 9; k = ss(h("hol") + i * .05, h("hol") + .1 + i * .05, t); C.halo(lerp(470, 690, u) - 60 * sn(pi * u), lerp(700, 560, u) - 130 * sn(pi * u), 20 * k, (255, 220, 130), k)
        oxi()

    def kranszene(P, t, oxi):     # 37.29 - 46.41
        h = Z["kran"]; m = h("Du") - .15; A = P.teil(h.a, h[1] - .1, None, "links")
        if A:      # Kran kippt, Loeffel bleibt liegen
            boden(A, "stern_neutron", 1050, 1100, (120, 170, 255)); zu = h("könnte"); ki = 8 * ss(zu, h("heben"), t) + 1.4 * sn(t * 24) * ss(zu, zu + .3, t); xs, ys = 716, 1012; sp = kran(A, 440, 1070, .60, ki)
            loeffel(A, xs, ys, .30, rot=0); kh = (xs - 26 * (1 - ss(zu, zu + .5, t)), ys - 190); [linie(A, (kh[0], kh[1] + 62), (xs + q * 122, ys - 4), th, c) for q in (-1, 1) for th, c in ((9, (30, 26, 48)), (5, (255, 190, 50)))]; seil(A, sp, kh, 1.)
            A.word("KEINE CHANCE", 540, 300, 128, h("heben") - .15, None, "gold", .02, "pop"); A.tag("hebt sich: 0 mm", 846, 640, 40, "rot", h("heben") + .1)
            t > zu and [A.halo(230 + 60 * sn(i * 2 + t), 1040 - 90 * ((t * 1.2 + i / 5) % 1), 60, (210, 200, 220), .25 * (1 - (t * 1.2 + i / 5) % 1)) for i in range(5)]
        B = P.teil(h[1] - .1, m, "rechts", "links")
        if B:      # Rekord: zwei Eiffeltuerme
            hub = 75 * ss(h("schafft"), h("Tonnen"), t); B.p("boden_metall", 540, 1130, 1.9, sh=0, anchor=None) if False else None; B.halo(540, 1130, 620, (90, 160, 200), .5); linie(B, (-40, 1120), (1120, 1120), 26, (36, 60, 84)); linie(B, (-40, 1108), (1120, 1108), 5, (150, 220, 240)); sp = kran(B, 400, 1112, .62, 1.2 * sn(t * 2)); xx = sp[0] + 60; ya = 505 - hub
            seil(B, sp, (sp[0], ya), 0); [linie(B, (sp[0], ya), (sp[0] + q * 150, ya + 110), 5, (232, 236, 246)) for q in (-1, 1)]; linie(B, (sp[0] - 165, ya + 112), (sp[0] + 165, ya + 112), 16, (255, 178, 30)); [tp(B, "eiffelturm", sp[0] + q * 110, ya + 118 + prop("eiffelturm")["spr"][0].h * .185, .37, rot=2 * sn(t * 2 + q), sh=.3) for q in (-1, 1)]
            B.count(tausend(20000 * ss(h("rund") - .2, h("20") + .25, t)) + " t", 540, 300, 165, h("rund") - .2, None, "gold"); B.tag("so schwer wie 2 Eiffeltürme", 540, 1150, 48, "blau", h("rund") - .1)
        C = P.teil(m, None, "rechts")
        if C:      # Krane bis zum Horizont
            K = KRANE(); n = len(K); a = h("bräuchtest"); e = h("100") + .30; g = ss(a - .2, e, t); C.halo(540, 470, 720, (120, 170, 255), .55)
            for i, (x, y, s) in enumerate(K):
                j = (n - i) / n; k = back((g * 1.15 - j * .98) / .07, 1.6) if i < n - 6 else back((t - m) / .3, 1.5)
                if k > .02: kran(C, x + 60 * s, y + 6 * sn(t * 5 + i) * s, s * k, 1.6 * sn(t * 3 + i * .7), .0 if s < .12 else .25)
            C.count(tausend(100000 * g ** 1.5) + ("+" if t > e else ""), 540, 290, 185, a - .15, None, "gold"); C.tag("Krane", 540, 440, 64, "orange", h("100"))
        oxi()

    def drehszene(P, t, oxi):     # 46.41 - 57.60
        h = Z["dreh"]; A = P.teil(h.a, h[1] - .1, None, "links")
        if A:      # Gesicht wirbelt um den Stern
            v0 = h("dreht") - .2; u = max(0, t - v0); ph = .9 * (t - h.a) + 2 * pi * (1.7 * u * u if u < 1 else 1.7 + 3.4 * (u - 1)); k = ss(0, 1, u); x, y, R = 540, 745, 215; b = rad(-62)
            for q in (0, pi):      # Leuchtturm-Strahlen, schwenken mit
                w = .55 * sn(ph); L = 640; dx, dy = cs(b + q + w * .35) * L, sn(b + q + w * .35) * L; A.trail([(x + dx * i / 14, y + dy * i / 14) for i in range(15)][::-1], (255, 200, 130), 34, .30 + .35 * abs(cs(ph)))
            A.sonne(x, y, R, "stern_neutron", lon=math.degrees(ph) % 360)
            for j in (0,):      # Gesicht mit Nachbildern
                q = ph - j * .30 * k; c_ = cs(q); c_ > .12 and A.eyes(x + R * .72 * sn(q), y, R * .74 * (.55 + .45 * c_), "wow" if t > v0 else "happy", t, (0, 0), (1, .24)[j] * ss(.12, .4, c_))
            for i in range(4):      # Tempo-Ringe
                rr = R * (1.28 + .15 * i); q0 = ph * (1 - .1 * i) + i * 1.7; k > .05 and A.trail([(x + rr * cs(q0 + g * .13), y + (i - 1.5) * 74 + rr * .20 * sn(q0 + g * .13)) for g in range(14)], (255, 226, 170), 9, k * .8)
            n = 700 * ss(v0, h("700") + .25, t); A.count(tausend(n) + ("+" if t > h("700") + .5 else ""), 540, 295, 210, h("sich") - .2, None, "gold"); A.word("pro Sekunde", 540, 425, 92, h("pro") - .1, None, "cream", .02, "pop"); A.tag("Neutronenstern", 540, 1010, 54, "blau", h.a + .5, v0 + .2)
        B = P.teil(h[1] - .1, h[2] - .22, "rechts", "links")
        if B:      # in 1 Sekunde um die Erde
            a, e = h("1") - .05, h("Erde") - .05; k = ss(a, e, t) * .35 + .65 * cl((t - a) / (e - a)); x, y, R = 540, 760, 205; B.planet("earth", x, y, R, lon=-20 + t * 6, glow=(110, 170, 255)); wi = -90 + 360 * k; r = 290
            f = lambda g: (x + r * cs(rad(g)), y + r * sn(rad(g))); [B.halo(*f(g), 11, (180, 200, 255), .5) for g in range(0, 360, 15)]
            if t > a: B.trail([f(-90 + (wi + 90) * i / 40) for i in range(41)], (90, 200, 255), 20, 1.); fx, fy = f(wi); B.halo(fx, fy, 120, (255, 220, 130), .8)
            fx, fy = x + (R + 2) * cs(rad(wi)), y + (R + 2) * sn(rad(wi)); tp(B, "sportler_sprint", fx, fy, .47, tint=(1.12, 1.12, 1.12), rot=wi + 90, sh=.2, foot=True, fps=60); t > e and B.burst(*f(-90), e, 40, "confetti", 420, 1.2)
            B.p("stoppuhr", 175, 400, .50, h("schnell"), frame=0) if t < a else B.p("stoppuhr", 175, 400, .50, h("schnell"), frame=cl((t - a) / (e - a)) * .999 * prop("stoppuhr")["n"]); B.count(f"{cl((t - a) / (e - a)):.1f}".replace(".", ",") + " s", 640, 262, 135, h("schnell"), None, "gold"); B.tag("45'000 km pro Sekunde", 540, 1120, 54, "blau", h("schnell"), a + .1)
        C = P.teil(h[2] - .22, None, "rechts")
        if C:      # Oxi ist schwindlig
            tp(C, "stadtinsel", 540, 610, .62, frame=(t - h[2]) * 26, sh=.0, a=.95) if False else None; stern(C, 540, 520, 120, None)
            for i in range(6): w = t * 1.3 + i * pi / 3; [C.trail([(540 + (170 + 74 * i) * cs(w + g * .07) * 1.05, 640 + (170 + 74 * i) * sn(w + g * .07)) for g in range(16)], ((255, 190, 120), (140, 160, 255), (200, 130, 255))[i % 3], 14, .65)]
        oxi()
        if t > h[2] - .1:
            for i in range(5): w = t * 4.2 + i * 2 * pi / 5; P.p("star", 540 + 190 * cs(w), 560 + 52 * sn(w), .52, h[2] + .05 * i, sh=0)

    def flach(P, t, oxi):     # 57.60 - 62.20
        h = Z["flach"]; f = h("flach") - .02; b = h("Blatt") - .06; boden(P, "stern_neutron", 1040, 1100, (150, 190, 255)); k = ss(f, f + .11, t); druck = ss(h("Schwerkraft"), f, t)
        for i in range(5):      # Schwerkraft-Pfeile fallen
            for j in range(3): u = (t * (1.3 + .9 * druck) + j / 3 + i * .13) % 1; a = ss(h("Schwerkraft") - .1, h("Schwerkraft") + .15, t) * (1 - ss(f + .3, f + .6, t)) * sn(pi * u); a > .02 and _keil(P, 200 + i * 170, 420 + 520 * u, 46, (255, 176, 60), a)
        if t < b + .1:
            q = prop("astronaut_shock" if t > h("Schwerkraft") else "astronaut_wave"); sp = q["spr"][int(t * 30) % q["n"]]; X, Y, z = P.xy(540 + 5 * druck * sn(t * 50), 1062); hy = lerp(1.05 * (1 - .16 * druck), .035, k); S3.blit(P.img, sp, X, Y, hy * z, 0, 1 - ss(b - .02, b + .1, t), None, sp.h * .985, lerp(1.05 * (1 + .10 * druck), 1.9, k) / hy)
        P.burst(540, 1040, f + .04, 50, "spark", 560)
        if t > b:      # Blatt Papier mit Abdruck
            u = t - b; g = back(u / .45, 1.8); sp = papiermann(); X, Y, z = P.xy(540 + 26 * sn(u * 2.2), lerp(1010, 700, eout(u / .5, 3)) + 14 * sn(u * 3)); P.strahlen(540, 700, 560, (255, 214, 130), 14, .5, 9); ro = 7 * sn(u * 2.2); S = sp.shadow(); fl = (cs(2 * pi * ss(-.08, .42, u)) if u < .42 else .92 + .08 * cs((u - .42) * 3.1)); fl = fl if abs(fl) > .035 else .035; S3.blit(P.img, S, X + 22, Y + 34, .80 * g * z * 4, ro, .4, sx=fl); S3.blit(P.img, sp, X, Y, .80 * g * z, ro, 1, sx=fl)
        P.word("SCHWERKRAFT", 540, 300, 128, h("Schwerkraft") - .1, f - .1, "cream", .02, "pop"); P.word("FLACH!", 540, 270, 190, f, None, "gold", .02, "pop"); oxi()

    def kaffee(P, t, oxi):     # 62.20 - 70.30
        h = Z["kaffee"]; e = h("explodieren") - .05; b = h[1] - .12; A = P.teil(h.a, b, None, "links") if t < b + .1 else None
        if A:
            u = t - e; kueche(A, hell=1. if u < 0 else lerp(.30, .22, cl(u))); d = ss(h("Ohne"), e, t); zi = 9 * d * sn(t * 58) * (u < 0)
            if u < 0:
                tp(A, "kaffeetasse", 560, 960, .52, sh=.4); dampf(A, 540, 780, .9); y = lerp(420, 590, eout((t - h.a) / .8, 2)) + 8 * sn(t * 2.6); loeffel(A, 470 + zi, y, .52 * (1 + .10 * d), rot=-5 + zi * .3, glut=1 + 1.1 * d); r = 150 + 40 * d
                o = h("Ohne")      # erst haelt der Sterndruck alles zusammen, dann faellt er weg
                for i in range(8):
                    w = i * pi / 4 + .2; q = (t * 2 + i * .3) % 1; b_ = sn(pi * q); a1 = b_ * ss(h.a + .1, h.a + .4, t) * (1 - ss(o - .05, o + .25, t)); a2 = b_ * ss(h("Druck"), h("Druck") + .3, t)
                    if a1 > .03: ab = 240 - 60 * q; _pf(A, 470 + ab * cs(w), y - 40 + ab * .82 * sn(w), math.degrees(w) + 180, 42, (120, 200, 255), a1)
                    if a2 > .03: ab = 165 + (130 + 40 * d) * q; _pf(A, 470 + ab * cs(w), y - 40 + ab * .82 * sn(w), math.degrees(w), 42 + 10 * d, (255, 100, 60), a2)
                A.tag("Druck des Sterns", 540, 300, 60, "blau", h.a + .2, o); A.tag("kein Druck mehr!", 540, 300, 62, "rot", h("Druck") - .05, e - .1)
            else:
                A.halo(540, 640, 900 * (1 - .4 * cl(u)), (255, 170, 80), 1.1 * (1 - ss(.25, 1.0, u))); A.ablauf("nova", 540, 640, 2.2, e); A.p("explosion", 540, 690, 1.75 * (1 + .12 * u), e, None, sh=0, rot=6 * sn(t * 20) * (1 - cl(u))); A.burst(540, 640, e, 100, "spark", 980, 1.2, 4)
                for i in range(7): w = -2.7 + i * .42; r = 760 * eout(u / 1.0, 2); tp(A, "wolke", 540 + r * cs(w) * .62, 700 + r * sn(w) * .45, .40 + .2 * u, tint=(.32, .32, .36), a=.75 * (1 - ss(.6, 1.1, u)))
                A.word("BUMM!", 540, 660, 260, e + .04, None, "cream", .02, "pop")
        B = P.teil(b, None, "rechts")
        if B:      # neue Tasse, Zucker
            kueche(B); z0 = h("Zucker"); pl = z0 + .12; tp(B, "kaffeetasse", 480, 960, .56, sh=.4, rot=1.5 * sn((t - pl) * 16) * math.exp(-max(0, t - pl) * 3) * (t > pl)); dampf(B, 460, 760, .9); k = ein(cl((t - z0 + .22) / .34), 2); x = lerp(560, 460, k); y = lerp(470, 770, k); loeffel(B, 640, 500 + 8 * sn(t * 3), .40, "zucker" if False else "leer", rot=-14 - 10 * ss(z0 - .3, z0, t))
            if t < pl: s = .40; tp(B, "zuckerwuerfel", x, y - 46, s, rot=140 * k * -1, sh=.25); k < .05 and B.eyes(x, y - 38, 66, "happy", t)
            B.burst(460, 780, pl, 34, "ice", 340, .9, 2) if False else None; t > pl and _platsch(B, 460, 800, t - pl); B.burst(460, 680, pl + .35, 14, "heart", 420, 1.5, 3, g=-120); B.word("ZUCKER!", 540, 300, 180, z0 - .06, None, "gold", .02, "pop")
        ruhig(P, .72); oxi()

    return dict(
        mood="playful_2", counter=None, theme=dict(hook="space", stern="dusk", stadt="cold", waage="rose", kran="teal", dreh="deep", flach="gold", kaffee="space"), trans=dict(stern="left", stadt="zoom", waage="left", kran="right", dreh="zoom", flach="left", kaffee="right"),
        scenes=dict(hook=hook, stern=sternszene, stadt=stadt, waage=waage, kran=kranszene, dreh=drehszene, flach=flach, kaffee=kaffee),
        cam=[(0, (0, 0, 1.0))], shake=[(Z["hook"]("wiegt"), 18), (Z["stern"]("Explosion"), 18), (Z["stern"]("zusammengepresst") + .6, 12), (Z["stadt"]("schwerer") + .12, 14), (Z["waage"]("Tonnen") + .1, 18), (Z["flach"]("flach"), 16), (Z["kaffee"]("explodieren"), 26)], blur=[], warp=[(.05, .5)], flash=[(Z["stern"]("Explosion"), .7), (Z["kaffee"]("explodieren") - .04, .9)],
        oxi=oxi_plan(V, [(1.45, "klein_rechts", "up", "wow", dict(zu=(800, 400))), (3.0, None, "shock", "wow", dict(zu=(300, 800))), (Z["hook"][1] - .15, (800, 1175, .78), "talk", "joy", dict(huepf=True, zu=(300, 700))), (Z["hook"]("Kaffee") - .1, None, "point", "happy", dict(zu=(300, 700), yaw=-24)),
                         (Z["stern"].a, "klein_rechts", "think", "think", dict(zu=(350, 700))), (Z["stern"]("Neutronenstern") - .1, None, "up", "wow", dict(zu=(540, 600))), (Z["stern"][1], "klein_links", "side", "happy", dict(zu=(540, 650))), (Z["stern"]("Explosion"), None, "shock", "wow", dict(zu=(540, 650))), (Z["stern"][2], "klein_links", "think", "think", dict(zu=(540, 750))), (Z["stern"]("zusammengepresst"), None, "shock", "wow", dict(zu=(540, 850))), (Z["stern"]("Neutronen", 2), None, "thumbs", "joy", dict(zu=(540, 900))),
                         (Z["stadt"].a, "klein_links", "side", "happy", dict(zu=(540, 640))), (Z["stadt"]("20"), None, "up", "wow", dict(zu=(540, 500))), (Z["stadt"][1], "klein_links", "point", "joy", dict(zu=(540, 950))), (Z["stadt"]("Aber") + .1, (930, 1165, .37), "think", "think", dict(zu=(400, 800))), (Z["stadt"]("schwerer") + .15, None, "shock", "wow", dict(zu=(300, 800))),
                         (Z["waage"].a, "klein_rechts", "down", "happy", dict(zu=(400, 800))), (Z["waage"]("Milliarden"), None, "shock", "wow", dict(zu=(540, 900))), (Z["waage"][1], (965, 1165, .30), "side", "happy", dict(zu=(500, 700))), (Z["waage"]("nicht"), None, "up", "joy", dict(zu=(860, 500))), (Z["waage"][2] - .2, (290, 1185, .80), "talk", "joy", dict(huepf=True, zu=(800, 500))), (Z["waage"]("hol") - .1, None, "point", "joy", dict(zu=(800, 480))),
                         (Z["kran"].a, "klein_links", "up", "joy", dict(zu=(600, 600))), (Z["kran"]("könnte") + .1, None, "shock", "wow", dict(zu=(640, 900))), (Z["kran"][1], "klein_links", "up", "wow", dict(zu=(700, 500))), (Z["kran"]("Du"), "klein_rechts", "side", "wow", dict(zu=(540, 700))), (Z["kran"]("100"), None, "sad", "meh", dict(zu=(540, 400))),
                         (Z["dreh"].a, "klein_links", "side", "happy", dict(zu=(540, 700))), (Z["dreh"]("dreht"), None, "shock", "wow", dict(zu=(540, 700))), (Z["dreh"][1], "klein_rechts", "think", "think", dict(zu=(540, 700))), (Z["dreh"]("1"), None, "up", "wow", dict(zu=(540, 400))), (Z["dreh"][2] - .2, (540, 1185, .84), "sad", "wow", dict(tilt=8)), (Z["dreh"]("mir"), None, "shock", "sad", dict(tilt=-8)),
                         (Z["flach"].a, "klein_links", "side", "happy", dict(zu=(540, 800))), (Z["flach"]("flach"), None, "shock", "wow", dict(zu=(540, 1000))), (Z["flach"]("Blatt"), None, "up", "wow", dict(zu=(540, 650))),
                         (Z["kaffee"].a, "klein_links", "point", "joy", dict(zu=(560, 800))), (Z["kaffee"]("Druck"), None, "think", "think", dict(zu=(480, 600))), (Z["kaffee"]("sofort"), None, "shock", "wow", dict(zu=(480, 600))), (Z["kaffee"][1] - .05, (900, 1175, .56), "sideL", "happy", dict(zu=(460, 700))), (Z["kaffee"]("Zucker") + .15, None, "thumbs", "love", dict(zu=(500, 700)))],
                     hops=[Z["stern"]("Neutronen", 2), Z["kaffee"]("Zucker") + .3], spins=[(Z["dreh"][2] - .15, .9)]),
        sfx=ton("teeloeffel-3d", dazu=[(.02, "whoosh", .30)]))

def _haken(P, x, y, r):
    for th, c in ((22, (34, 28, 52)), (13, (255, 190, 50))): X, Y, z = P.xy(x, y + r); cv2.ellipse(P.img, (int(X * 8), int(Y * 8)), (int(r * z * 8),) * 2, 0, -90, 160, c[::-1], int(th * z), cv2.LINE_AA, 3)
def _ring(P, x, y, r, th, col, a):      # Schockwelle (addiert)
    X, Y, z = P.xy(x, y); m = int(r + th * 2 + 6); f = 4; n = max(8, 2 * m // f); L = np.zeros((n, n), np.uint8); cv2.circle(L, (n // 2, n // 2), max(1, int(r / f)), 255, max(1, int(th / f)), cv2.LINE_AA); L = cv2.GaussianBlur(L, (0, 0), max(.8, th / f * .5)); s = Spr(np.dstack([L, L, L, np.zeros_like(L)]), True); S3.blit(P.img, s, X, Y, f * z, 0, a, tint=(col[2] / 255, col[1] / 255, col[0] / 255), add=1.)
def _pf(P, x, y, w, r, col, a):      # Pfeil, zeigt nach w (0 = rechts)
    if a < .03: return
    X, Y, z = P.xy(x, y); q = [(-1, -.32), (.05, -.32), (.05, -.8), (1, 0), (.05, .8), (.05, .32), (-1, .32)]; pts = np.array([dreh(u * r * z, v * r * z, w) for u, v in q]) + (X, Y); x0, y0 = np.floor(pts.min(0)).astype(int) - 3; x1, y1 = np.ceil(pts.max(0)).astype(int) + 4; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0: return
    g = P.img[y0:y1, x0:x1]; o = g.copy(); k = ((pts - (x0, y0)) * 16).astype(np.int32); cv2.fillPoly(o, [k], tuple(float(c) for c in col[::-1]), cv2.LINE_AA, 4); cv2.polylines(o, [k], True, (255, 255, 255), 3, cv2.LINE_AA, 4); g[:] = cv2.addWeighted(o, min(1, a), g, 1 - min(1, a), 0)
def _keil(P, x, y, r, col, a, richtung=1): _pf(P, x, y, 90 * richtung, r, col, a)
def _platsch(P, x, y, u):      # Kaffeespritzer
    R = np.random.default_rng(3)
    for i in range(22):
        vx, vy = R.uniform(-330, 330), R.uniform(-760, -380); px, py = x + vx * u, y + vy * u + 1100 * u * u; r = R.uniform(7, 17)
        if u < 1.4 and py < y + 20: X, Y, z = P.xy(px, py); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(r * z * 8), (30, 52, 104), -1, cv2.LINE_AA, 3); cv2.circle(P.img, (int((X - r * .3) * 8), int((Y - r * .3) * 8)), int(r * z * 2.4), (110, 150, 215), -1, cv2.LINE_AA, 3)
