"""lichtreise-k6 «Die Antwort»: das Tor weicht zurueck, Strasse ohne Ende, Raum als Gummituch, Rolltreppe gegen die Laufrichtung, Universum als Kugel im echten Massstab
(erreichbar 18, sichtbar 46,5 Mrd. Lichtjahre = 6 % / 94 %), Tor im Tor im Tor, Mauer ohne Dahinter, zwei Uhren mit echter Zeitdehnung, ein Menschenleben bis Andromeda, 2,5 Mio. Jahre im Zeitraffer, kalter Znacht, Jupiter-Endbild."""
import math, numpy as np, cv2, bausteine, ablaeufe as AB, stage3d as S3, planets as PL
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, blit, Spr, FPS
from lichtreise_k1 import leuchten, photon, schleier, dorf
sn, cs, pi = math.sin, math.cos, math.pi
GAL = ("galaxie", "galaxie_andromeda", "galaxie_blau", "galaxie_gold")

# ------------------------------------------------ kleine Galaxien als fertige Bildchen (bunt und grau)
_mini = {}
def mini(i, grau=False):
    k = (i % 12, grau)
    if k not in _mini:
        t, dv = prop(GAL[i % 4])["spr"][0].level(.24); n = 260; q = math.radians(37 * (i % 12)); ti = (.34, .55, .8)[i % 3]; s = n * .92 / t.shape[1]; A = np.array([[cs(q), -sn(q)], [sn(q), cs(q)]]) @ np.diag([1, ti]) * s; c = np.array([n / 2, n / 2]) - A @ np.array([t.shape[1] / 2, t.shape[0] / 2]); im = cv2.warpAffine(t, np.float32(np.column_stack([A, c])), (n, n), flags=cv2.INTER_AREA).astype(np.float32)
        if grau: g = im[..., :3].mean(2, keepdims=True); im[..., :3] = g * np.array([1.0, .84, .82]) * 1.05
        else: im[..., :3] = np.clip(im[..., :3] * 1.15, 0, 255)
        _mini[k] = Spr(im, True)
    return _mini[k]
def gala(P, i, x, y, r, a=1., grau=False, rot=0.): X, Y, z = P.xy(x, y); s = mini(i, grau); blit(P.img, s, X, Y, 2 * r * z / s.w, rot, a)
def feld(P, n=26, seed=4, a=1., x0=-460, x1=1540, y0=260, y1=1230, r=(14, 46), dreh=1.):      # Galaxien im Hintergrund
    g = np.random.default_rng(seed)
    for i in range(n): x, y, q = g.uniform(x0, x1), g.uniform(y0, y1), g.uniform(*r); gala(P, i, x + 6 * sn(P.t * .5 + i), y, q, a * g.uniform(.55, 1), False, P.t * 4 * dreh * (-1) ** i)

# ------------------------------------------------ das sichtbare Universum als Kugel (Einheit: 46,5 Mrd. Lichtjahre)
_r = np.random.default_rng(12); NU = 760; _d = _r.normal(size=(NU, 3)); _d /= np.linalg.norm(_d, axis=1)[:, None]; UP = _d * (_r.uniform(0, 1, NU) ** (1 / 3))[:, None] * .985; UR = np.linalg.norm(UP, axis=1); UG = _r.uniform(.7, 1.35, NU); RE = 18 / 46.5
UP[:9] = _d[:9] * np.linspace(.10, .33, 9)[:, None]; UR[:9] = np.linspace(.10, .33, 9)
def kosmos(P, x, y, R, t, grau, a=1.):
    """R = Radius der ganzen Kugel in Bildpunkten; grau = 0..1 (Unerreichbares wird grau)"""
    b = t * .16 + .4; c, s = cs(b), sn(b); X = UP[:, 0] * c + UP[:, 2] * s; Z = -UP[:, 0] * s + UP[:, 2] * c; Y = UP[:, 1]; ne = .30; Y, Z = Y * cs(ne) - Z * sn(ne), Y * sn(ne) + Z * cs(ne); f = 3.2 / (3.2 - Z); px, py = x + X * f * R * .95, y + Y * f * R * .95
    for i in np.argsort(Z):
        inn = UR[i] < RE; r = (13 + 13 * inn) * UG[i] * f[i] * (R / 430) ** .55; q = (.30 + .55 * (Z[i] + 1) / 2)
        if not (-480 < px[i] < 1560 and 230 < py[i] < 1420): continue
        if inn: gala(P, int(i), px[i], py[i], r, a * lerp(.6, 1, cl((R - 425) / 400)), False, t * 9)
        else:
            if grau < 1: gala(P, int(i), px[i], py[i], r, a * q * (1 - grau))
            if grau > 0: gala(P, int(i), px[i], py[i], r, a * q * grau, True)
def ring(P, x, y, r, col, th=8, a=1., k=1.): leuchten(P, [[(x + r * cs(-pi / 2 + 2 * pi * k * i / 120), y + r * sn(-pi / 2 + 2 * pi * k * i / 120)) for i in range(121)]], col, th, a)

# ------------------------------------------------ Uhr mit eigenen Zeigern (g, k = Umdrehungen)
def uhr2(P, name, x, y, s, g, k): P.p(name, x, y, s, None, sh=.45); q = s * (prop(name)["meta"]["px"] / prop("zeiger_gross")["meta"]["px"]); cy = y + .12 * prop(name)["meta"]["px"] * s; P.p("zeiger_klein", x, cy, q, None, rot=360 * k, sh=.25); P.p("zeiger_gross", x, cy, q, None, rot=360 * g, sh=.3)

# ------------------------------------------------ Jupiter gross und scharf
_j = {}
def jupiter(P, x, y, R, lon):
    k = round(lon * 5) / 5; n = 1240
    if k not in _j:
        if len(_j) > 3: _j.clear()
        D = 6.; fov = 2 * math.degrees(math.atan(1.10 / math.sqrt(35))); im = PL.render_planet("jupiter", cam_dist=D, cam_lon=k, cam_lat=8, fov=fov, sun_lon=k - 24, sun_lat=30, size=(n, n), stars=0); m = np.zeros((n, n), np.uint8); r = n / 2 / 1.10; fl = PL.PLANETS["jupiter"].get("flat", 1.); cv2.ellipse(m, (n * 8, n * 8), (int(r * 16), int(r * fl * 16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4); im = np.minimum((im * np.array([.62, .76, .88])).astype(np.uint8), m[..., None]); _j[k] = Spr(np.dstack([im, m]), True)
    X, Y, z = P.xy(x, y); P.halo(x, y, R * 1.35, (255, 190, 130), .5); blit(P.img, _j[k], X, Y, R * z / (n / 2 / 1.10))

def direct(V):
    Z = worte(V); T = V.dur; F, R, N = Z["fazit"], Z["rand"], Z["ende"]
    rnd, nein, weg_, lang = F("Rand"), F("Nein"), F("Weg"), F("lang"); F1 = F[1] - .10; uni, gr, fl, raum, imm = F("Universum"), F("grösser"), F("während"), F("Raum"), F("immer"); F2 = F[2] - .12; F3 = F[3] - .16; entg, mehr = F("entgegenläuft"), F("mehr")
    z18, err, nie, z94, seh = R("18"), R("erreichst"), R("nie"), R("94"), R("wir"); R2 = R[2] - .12; gibt, gar, kante, klopf, kann = R("gibt"), R("gar"), R("Kante"), R("klopfen"), R("kannst"); RM = kante - .62; R3 = R[3] - .10
    vC = [(R("näher") - .1, 0.), (R("Lichtgeschwindigkeit", 2), .5), (R("kommst"), .9), (R("langsamer"), .97), (R("tickt") + .2, .99), (R("Uhr"), .999), (R("genau"), .999), (R("Lichtgeschwindigkeit", 3) + .5, 1.)]
    def tempo(t):
        if t <= vC[0][0]: return 0.
        for (a, va), (b, vb) in zip(vC, vC[1:]):
            if t < b: return lerp(va, vb, ss(a, b, t))
        return 1.
    n = int(T * 60); tt = np.arange(n) / 60; on = (tt > R3 - .5); erd = np.cumsum(on * .62) / 60; kap = np.cumsum(on * .62 * np.array([math.sqrt(max(0, 1 - tempo(q) ** 2)) for q in tt])) / 60; lies = lambda A, t: float(np.interp(t, tt, A))
    R4 = R[4] - .10; R5 = R("Doch") - .12; R6 = R[5] - .18; andr, leb, mio, verg = R("Andromeda"), R("Menschenleben"), R("Millionen"), R("vergangen")
    jup, faell, hier, abo = N("Jupiter"), N("fällst"), N("hier"), N("Abonniere"); E2 = N("Das") + .15

    # Rolltreppe: Weg der Stufen (immer schneller) und Oxis Platz darauf
    RX, RY, RS = 420, 812, .95; ru = 1500 / 8.6 * RS; stufen = np.cumsum(np.array([0 if q < F3 - .4 else .9 + 7.5 * ss(entg + .2, F.z, q) ** 1.6 for q in tt])) / 60
    def tritt(x): z = lerp(-1.9, 1.7, cl((x + 2.7) / 5.4)); return RX + x * ru, RY - (z + .05) * ru - 6

    # ================================================= Die Antwort
    def fazit(P, t, oxi):
        Q = P.teil(F.a, F1, None, "zoom")
        if Q:      # das Tor aus dem Einstieg: man kommt naeher, dann weicht es zurueck
            gz = float(track([(0, .16), (.05, .84, 2.9, "io"), (rnd - .02, .30, 1.3, "io")], t)); gx = 700 + 120 * ss(rnd, rnd + 1.2, t); Q.nebel("nebel_rosa", 700, 700, 760, .28); feld(Q, 24, 4, .95)
            Q.galaxie("galaxie_gold", 1310, 470, 190, 64, 24, -8, .95); Q.galaxie("galaxie_blau", 330, 420, 110, 60, -25, 9, .8); u = ss(rnd, rnd + 1.2, t)
            if u > .02: [Q.lichtspur([(lerp(700 + q * 330, gx + q * 100, u * i / 8), lerp(1085, 880, u * i / 8)) for i in range(9)], (255, 200, 120), 14, .8 * u) for q in (-1, 1)]
            Q.halo(gx, 730, 900 * gz + 120, (255, 190, 120), .55); Q.strahlen(gx, 720, 900 * gz + 200, (255, 215, 160), 16, .35, 14); Q.p("weltraumtor", gx, 742, gz, None, sh=.4, frame=0); j = F("jemals")
            if t > j - .1: pu = 1 + .07 * sn(t * 5.5); Q.p("fragezeichen", gx, 760, 1.12 * gz * pu, j - .1, None, rot=5 * sn(t * 2.2), sh=.5)
            Q.tag("RAND DES UNIVERSUMS", gx, 1010 - 110 * u, 50 - 10 * u, "gold", rnd - .15)
        Q = P.teil(F1, F2, "zoom", "links")
        if Q:      # NEIN! und die Strasse, die kein Ende nimmt
            vx, vy = 560, 560; pr = lambda x, z: (vx + x * 300 / z, vy + 620 / z); q = np.array([Q.xy(*pr(s * 1.15, z))[:2] for s, z in ((-1, .55), (-1, 30), (1, 30), (1, .55))]); cv2.fillPoly(P.img, [np.int32(q * 16)], (92, 40, 62), cv2.LINE_AA, 4); leuchten(Q, [[pr(s * 1.15, .55), pr(s * 1.15, 30)] for s in (-1, 1)], (255, 170, 90), 12, 1.); e = t - F1
            for i in range(26):      # Mittelstreifen kommt entgegen
                z = (i * 1.1 - e * (3 + 3.5 * e)) % 28.6 + .5; m = np.array([Q.xy(*pr(x, zz))[:2] for x, zz in ((-.07, z), (-.07, z + .5), (.07, z + .5), (.07, z))]); a = ss(28, 12, z) if z > 12 else 1; cv2.fillPoly(P.img, [np.int32(m * 16)], tuple(int(v * a + w * (1 - a)) for v, w in zip((225, 235, 250), (92, 40, 62))), cv2.LINE_AA, 4)
            for i in range(6):       # Galaxien am Strassenrand
                z = (i * 1.7 - e * (1.0 + 1.1 * e)) % 10.2 + .8; s = (-1) ** i; x, y = pr(s * (2.0 + .5 * (i % 3)), z); gala(Q, i * 5 + 1, x, y - 330 / z, 250 / z, ss(10.6, 8, z) * ss(.8, 1.1, z), False, t * 10)
            Q.halo(vx, vy, 420, (255, 200, 130), .9); Q.halo(vx, vy, 160, (255, 250, 230), .9); Q.nebel("nebel_rosa", vx, vy - 20, 170, .5)
            Q.word("NEIN!", 700, 690, 430, nein - .06, F("liegt") + .20, "rot", .03, "pop", maxw=1150); Q.burst(700, 690, nein + .02, 60, "spark", 1000, .9, 3); Q.word("SO WEIT SEHEN WIR HEUTE", 790, 400, 130, weg_ - .15, None, "gold", .012, "pop", maxw=1080); Q.tag("rund 46 Milliarden Lichtjahre", 790, 505, 50, "gold", lang - .1)
        Q = P.teil(F2, F3, "unten", "links")
        if Q:      # der Raum als Gummituch: Galaxien bleiben gleich gross, die Abstaende wachsen
            u = max(0, t - gr + .35); a = math.exp(.030 * u ** 2 + .035 * u); f = 520; hy = 330; ux, uz = -1.05, 2.05
            def pj(x, z): return 540 + f * x / z, hy + f * 1.62 / z
            GG = [(i, j) for j in range(10, -4, -1) for i in range(-10, 11)]; we = lambda i, j: (ux + a * i * .86, uz + a * j * .80)
            def lin(p, q, m=26):
                o = []
                for k in range(m + 1):
                    x, z = lerp(p[0], q[0], k / m), lerp(p[1], q[1], k / m)
                    if z < .45: continue
                    gi, gj = round((x - ux) / a / .86), round((z - uz) / a / .80); wx, wz = we(gi, gj); d2 = (x - wx) ** 2 + (z - wz) ** 2; X, Y = pj(x, z); o.append((X, Y + 62 / z * math.exp(-d2 / .045)))
                return o
            L1 = [lin(we(i, -3), we(i, 9), 260) for i in range(-10, 11)] + [lin(we(-10, j), we(10, j), 340) for j in range(-3, 9)]; leuchten(Q, [l for l in L1 if len(l) > 1], (176, 100, 255), 5, .46)
            for n_, (i, j) in enumerate(GG):
                x, z = we(i, j)
                if .75 < z < 14: X, Y = pj(x, z); r = 215 / z; Q.halo(X, Y - r * .1, r * .9, (150, 170, 255), .45 * ss(12, 5, z)); (-560 < X < 1650) and gala(Q, i * 7 + j * 3 + 40, X, Y - r * .10, r, ss(.75, 1.0, z) * ss(14, 9, z), False, t * 14 * (-1) ** i)
            (X, Y), (X2, Y2) = pj(*we(0, 0)), pj(*we(1, 0)); Q.halo(X, Y, 150, (255, 200, 110), .5); Q.tag("Milchstrasse", X, Y - 150, 40, "gold", uni - .1)
            if t > raum - .15:
                k = eout((t - raum + .15) / .4); m = (X + X2) / 2; h = (X2 - X) / 2 * k - 66; h > 40 and (Q.pfeil(m, Y + 4, m + h, Y + 4, 13, (90, 220, 255)), Q.pfeil(m, Y + 4, m - h, Y + 4, 13, (90, 220, 255)))
            Q.word("DER RAUM DEHNT SICH", 800, 385, 130, F("dehnt") - .15, imm - .12, "cream", .014, "pop", maxw=1250); Q.word("IMMER SCHNELLER!", 800, 385, 160, imm - .05, None, "gold", .014, "pop", maxw=1250)
        Q = P.teil(F3, None, "rechts", None)
        if Q:      # Rolltreppe laeuft entgegen
            w = lies(stufen, t); v = .9 + 7.5 * ss(entg + .2, F.z, t) ** 1.6; feld(Q, 16, 9, .7, y1=800); Q.halo(1290, 430, 430, (255, 200, 110), .6); Q.galaxie("galaxie_gold", 1290, 430, 210, 58, 18, -10, 1.); Q.tag("Ferne Galaxie", 1290, 640, 44, "gold", F3 + .4)
            Q.p("rolltreppe", RX, RY, RS, None, sh=.4, frame=int(w * 12) % 12)
            for i in range(7):      # Pfeile auf der Wange laufen nach unten
                q = (i / 7 - w * .10) % 1; x = lerp(-2.0, 2.75, q); x, y = RX + x * ru, RY - (lerp(-2.25, 1.0, q) - .32) * ru; al = sn(q * pi) ** .5; leuchten(Q, [[(x + 30, y - 38), (x - 18, y + 6), (x + 40, y + 20)]], (255, 200, 90), 12, .9 * al)
            if v > 2.2:
                r = np.random.default_rng(3)
                for i in range(12): q = (r.uniform() - t * v * .22) % 1; x = lerp(-2.6, 2.9, q); o = r.uniform(.2, 2.0); Q.lichtspur([(RX + (x + .05 * j) * ru, RY - (lerp(-1.9, 1.7, (x + .05 * j + 2.7) / 5.4) + o) * ru) for j in range(8, -1, -1)], (255, 240, 210), 7, .5 * ss(2.2, 5, v))
            Q.tag("immer mehr Tempo!", 170, 470, 60, "rot", mehr - .2, None, -4)
        oxi()

    # ================================================= Rand
    KX = lambda t: lerp(540, 330, ss(R[1] - .1, R[1] + 1.0, t))
    def rand(P, t, oxi):
        Q = P.teil(R.a, R2, None, "zoom")
        if Q:      # echte Verhaeltnisse: 18 von 46,5 Milliarden Lichtjahren
            zo = ss(R[1] - .25, R[1] + 1.1, t); Rs = lerp(330 / RE, 425, zo); Rs *= 1 + .02 * (t - R.a) / 8; Rr = Rs * RE; x, y = KX(t), 735; gu = ss(z18 - .1, z18 + 1.0, t); Q.halo(x, y, Rr * 1.5, (255, 170, 70), (.30 + .2 * gu) * (1 - .35 * zo)); zo > .5 and Q.halo(x, y, Rs * 1.45, (110, 90, 230), .45 * zo); kosmos(Q, x, y, Rs, t, gu)
            k = eout((t - z18 + .1) / .9); ring(Q, x, y, Rr, (255, 200, 90), 11, gu, max(.02, k)); Q.halo(x, y, 80, (255, 250, 220), .9 * (1 - .7 * zo))
            if zo > .3: ring(Q, x, y, Rs * 1.0, (150, 130, 255), 7, zo * .8)
            a = 1 - zo
            if a > .02 and t > z18 - .15: q = eout((t - z18 + .15) / .6); leuchten(Q, [[(x, y), (x + Rr * q * cs(-.62), y + Rr * q * sn(-.62))]], (255, 235, 180), 8, a); Q.tag("18 Milliarden Lichtjahre", 1080, 440, 52, "gold", z18, R[1] - .3); Q.tag("Du", x, y + 62, 40, "dunkel", R.a + .5, R[1] - .3)
            # Licht rennt los, die Galaxie draussen rueckt schneller weg
            for n_, (t0, b, g) in enumerate(((err - .5, .50, 14), (nie + .5, 2.55, 22), (nie + 1.0, -2.6, 30))):
                e = t - t0
                if e > 0 and a > .02:
                    s = Rr * (1 - math.exp(-e * 2.2)) * .985; gx = Rr * 1.13 + 95 * e ** 1.25; Q.lichtspur([(x + s * (.55 + .45 * i / 9) * cs(b), y + s * (.55 + .45 * i / 9) * sn(b)) for i in range(10)], (255, 220, 130), 18, a); photon(Q, x + s * cs(b), y + s * sn(b), 26, "wow" if e > .8 else "happy", a); gala(Q, g, x + gx * cs(b), y + gx * sn(b), 74, a * eout(e / .3), False, t * 12)
            Q.stempel("NIE!", 1180, 930, nie, R[1] - .35, "rot", 130, -9)
            if zo > .4: v = int(round(94 * ss(R[1] - .1, z94 + .08, t))); Q.count(f"{v} %", 1090, 560, 330, R[1] - .05, None, "eis", maxw=660); Q.tag("für immer unerreichbar", 1090, 760, 54, "lila", R("Prozent") + .1); Q.tag("6 % erreichbar", x, y + Rr + 52, 42, "gold", R("aller")); leuchten(Q, [[(690, 955), (860, 985)]], (170, 150, 255), 6, .9 * ss(seh, seh + .3, t)); Q.tag("alle Galaxien,\ndie wir heute sehen können", 1120, 985, 38, "dunkel", seh)
        Q = P.teil(R2, RM, "zoom", "links")
        if Q:      # Tor im Tor im Tor
            c = 1.25 * ein((t - gar + .55) / (RM + .2 - gar + .55), 1.5) * 2.1 if t > gar - .55 else 0; q0 = 4.; feld(Q, 26, 14, 1.); u = 1000 / 5.3
            offen = 0.
            for k in range(5):
                s = .86 * q0 ** (c - k)
                if s > 6: offen = 1.; continue
                if s < .004: continue
                gx, gy = 540, 735; m = 742 - 735; au = ss(gibt - .05, gibt + .55, t) if k == 0 else ss(.10, .32, s); vis = 1 - ss(2.6, 4.6, s)
                if vis < .02: offen = 1.; continue
                if k and ss(.35, .7, offen) < .05: break
                vis *= ss(.35, .7, offen) if k else 1; offen = au
                Q.halo(gx, gy, 620 * s, (200, 150, 255), .5 * vis); Q.p("weltraumtor", gx, gy + 7 * s, s, None, sh=.35, frame=int(39 * au), a=vis)
                if au > .35:
                    b = 1.02 * ss(.35, 1, au); po = [(-b, -1.72), (b, -1.72)] + [(b * cs(pi * i / 20), .50 + 1.18 * sn(pi * i / 20)) for i in range(21)]; X = np.array([Q.xy(gx + px * u * s, gy + 7 * s - (pz - .17) * u * s)[:2] for px, pz in po]); ov = P.img.copy(); cv2.fillPoly(ov, [np.int32(X * 16)], (38, 14, 18), cv2.LINE_AA, 4); al = ss(.35, .7, au) * vis; cv2.addWeighted(ov, al, P.img, 1 - al, 0, P.img); r = np.random.default_rng(k + 5)
                    for i in range(12): px, pz = r.uniform(-.8, .8) * b, r.uniform(-1.4, 1.2); gala(Q, i + k * 5, gx + px * u * s, gy - pz * u * s, r.uniform(9, 24) * s, al)
            Q.tag("DER RAND?", 540, 380, 74, "gold", R("Rand") - .1, gibt - .15); Q.word("GIBT ES NICHT!", 540, 400, 170, gar - .1, None, "cream", .02, "pop", maxw=1200)
        Q = P.teil(RM, R3, "rechts", "oben")
        if Q:      # Mauer am Ende des Universums ... und dahinter geht es einfach weiter
            Q.nebel("nebel_blau" if False else "nebel_rosa", 1050, 740, 620, .5 * ss(kann, kann + .5, t)); feld(Q, 34, 21, .95, 300); Q.galaxie("galaxie_andromeda", 1080, 700, 270, 62, 22, 9, eout((t - kann) / .5) if t > kann else .001); Q.galaxie("galaxie_gold", 1390, 430, 110, 60, -30, -9, .9); Q.galaxie("galaxie_blau", 760, 1010, 120, 60, 40, 9, .9)
            bw, bh = 199, 98; g = np.random.default_rng(6); e = t - kann + .02
            for r in range(12):
                for s in range(-1, 6):
                    x, y, w1, w2, w3 = 690 + bw * (s + .5 * (r % 2)), 1360 - bh * r, g.uniform(-1, 1), g.uniform(-1, 1), g.uniform(.6, 1.3)
                    if x < 590: continue
                    d = math.hypot(x - 700, y - 800); wa = 7 * math.exp(-d / 260) * sum(math.exp(-(t - k0) * 14) * sn((t - k0) * 60) for k0 in (klopf - .02, klopf + .20) if t > k0); u = max(0, e - d / 3000)
                    if u > 1.3: continue
                    P_ = 1 - ss(.75, 1.25, u); nx, ny = (x - 640) / max(60, d), (y - 800) / max(60, d); Q.p("mauerstein" if (r * 3 + s) % 4 else "mauerstein_b", x + wa + (900 * nx + 260 * w1) * u * w3, y + (760 * ny + 200 * w2) * u * w3, .8 * (1 + .5 * u * w3), None, rot=300 * w1 * u, a=P_, sh=.35)
            if t < kann + .3: Q.tag("ENDE DES UNIVERSUMS?", 1085, 560, 58, "rot", kante - .2, kann - .02, -3)
            [Q.tag("klopf!", 560 + 60 * i, 500 - 85 * i, 54, "weiss", klopf - .04 + .22 * i, kann + .25, -8 + 14 * i) for i in range(2)]; Q.burst(700, 800, kann, 60, "star", 900, 1.1, 5, g=40)
        Q = P.teil(R3, R4, "unten", "links")
        if Q:      # zwei Uhren, echte Zeitdehnung
            v = tempo(t); Xk, Xe, y = 200, 1160, 675; steht = R("stehen"); fr = ss(steht - .5, steht, t); Q.halo(Xk, y, 460, (80, 160, 255), .55 + .3 * fr); Q.strahlen(Xk, y, 470, (120, 190, 255), 14, .35 * v, 8 * (1 - v)); Q.planet("earth", Xe, y + 60, 300, lon=t * 24, lat=18, sun=(-40, 22), glow=(90, 160, 255)); uhr2(Q, "uhr_kapsel", Xk, y, .60, lies(kap, t), lies(kap, t) / 12); uhr2(Q, "uhr_erde", Xe, y, .56, lies(erd, t), lies(erd, t) / 12)
            Q.tag("Deine Uhr", Xk, 955, 50, "blau", R3 + .25); Q.tag("Uhr auf der Erde", Xe, 955, 50, "gruen", R3 + .4)
            if t > R("näher") - .3:      # Tempo-Balken
                x0, x1, yb = 130, 1180, 1066; k = eout((t - R("näher") + .3) / .4); leuchten(Q, [[(x0, yb), (lerp(x0, x1, k), yb)]], (110, 100, 180), 14, .9); xx = lerp(x0, x1, v ** 3 if v < 1 else 1); xx > x0 + 4 and leuchten(Q, [[(x0, yb), (xx, yb)]], (255, 190, 80), 18, 1.); photon(Q, xx, yb, 34, "happy" if v < .99 else "wow"); tx = "100" if v >= .99995 else f"{v * 100:.1f}".replace(".", ",") if v > .99 else f"{v * 100:.0f}"; Q.count(tx + " %", 655, 430, 150, R("näher") - .2, None, "gold", maxw=430); Q.label("der Lichtgeschwindigkeit", 655, 520, 36, (255, 240, 220), R("näher"))
                if v > .3: Q.tag("tickt langsamer\n(von der Erde aus gesehen)", Xk + 455, 800, 34, "blau", R("langsamer"), R("genau"), 3)
            if t > steht - .1: Q.stempel("STEHT STILL", Xk + 330, 790, steht - .02, None, "rot", 62, -5); Q.burst(Xk, y, steht, 46, "ice", 620, 1.2, 4)
            t > R("sogar") and Q.tag("schafft nur das Licht selbst", 655, 600, 34, "dunkel", R("sogar"))
        Q = P.teil(R4, R5, "rechts", "oben")
        if Q:      # in einem Menschenleben bis Andromeda
            Q.galaxie("galaxie_andromeda", 1215, 560, 330, 64, 22, 7, 1.); Q.halo(1215, 560, 420, (190, 180, 255), .8); Q.halo(1215, 560, 120, (255, 240, 210), .8); Q.planet("earth", -330, 560, 86, lon=t * 20, lat=18, sun=(-40, 22), glow=(90, 160, 255)); x = OXF(t); Q.lichtspur([(lerp(-250, x - 60, i / 9), 567) for i in range(10)], (255, 214, 120), 26, ss(-180, 0, x))
            for i, (nm, xx, tx) in enumerate((("junge_wave", 60, "10 Jahre alt"), ("jungemitte_cheer", 500, "45 Jahre alt"), ("jungealt_cheer", 940, "80 Jahre alt"))): t0 = (R4 + .25, andr + .1, leb - .30)[i]; Q.p("platform", xx, 1005, .30, R4 - .1, None, sh=.3); Q.p(nm, xx, 1000, .56, t0, None, anchor="foot", sh=.35); Q.tag(tx, xx, 1062, 40, ("blau", "lila", "orange")[i], t0 + .15)
            Q.word("AN BORD: EIN MENSCHENLEBEN", 380, 395, 120, R("in") - .1, None, "gold", .010, "pop", maxw=1180); Q.tag("Andromeda", 1240, 850, 46, "dunkel", andr - .1) if False else Q.tag("Andromeda", 1260, 370, 46, "dunkel", andr - .1)
        Q = P.teil(R5, R6, "unten", "links")
        if Q:      # 2,5 Millionen Jahre im Zeitraffer: Dorf, Eiszeit, Wald
            e = t - R5; k = ss(R("Erde", 2) - .1 if False else R("wären") - .3, mio + .35, t); j = 2.5e6 * k ** 1.5; ph = e * 5.5; hell = .5 + .5 * sn(ph * 2); schleier(P, (70, 120, 200), (.20 + .45 * hell) * ss(R5 + .02, R5 + .45, t))
            for b, nm in ((0, "sun"), (pi, "moon")):
                x, y = 540 - 900 * cs(ph + b), 1000 - 300 * sn(ph + b)
                if y < 1200: Q.lichtspur([(540 - 900 * cs(ph + b - .05 * i), 1000 - 300 * sn(ph + b - .05 * i)) for i in range(9, -1, -1)], (255, 200, 110) if nm == "sun" else (170, 190, 255), 46, .5); Q.planet(nm, x, y, 66, lon=0) if nm == "moon" else Q.sonne(x, y, 66)
            t1, t2, t3 = R("wären"), R("2,5") + .05, mio + .1; w1, w2 = ss(t1 - .1, t2, t), ss(t2 + .25, t3 + .35, t)
            if w1 < 1: dorf(Q, 0, .86, .78 + .35 * hell)
            else:
                X, Y, z = Q.xy(540, 0); cv2.ellipse(P.img, (int(X), int(Q.xy(540, 1960)[1])), (int(2100 * z), int(860 * z)), 0, 0, 360, (62, 104, 40), -1, cv2.LINE_AA); g = np.random.default_rng(8)
                for i, x in enumerate(np.linspace(-430, 1510, 15)): Q.p("baum", x + g.uniform(-30, 30), 1100 + abs(x - 540) ** 2 / 9500 + 60 * (i % 2) + g.uniform(-10, 10), g.uniform(.62, .95) * (.25 + .75 * ss(t3 - .3, t3 + .9, t)), None, anchor="foot", sh=.3, phase=i * .13, flip=i % 2 == 0)
            if 0 < w1 and w2 < 1:      # Gletscher schiebt sich herein und schmilzt wieder
                for s in (1, 0): Q.p("eiswand", 0 + 1080 * s + 2150 * (1 - w1), 960 + 900 * ein(w2, 2), 1.02, None, sh=.3, flip=s == 0)
                AB_k = w1 * (1 - w2); r = np.random.default_rng(2); [cv2.circle(P.img, (int((r.uniform(0, 1920) - t * 500 * q) % 1920), int((r.uniform(0, 1080) + t * 260 * q) % 1080)), int(3 + 4 * q), (255, 250, 244), -1, cv2.LINE_AA) for q in r.uniform(.5, 1.4, int(120 * AB_k))]
            Q.halo(-262, 603, 210, (150, 140, 255), .6); a = Q.xy(-262, 603); cv2.circle(P.img, (int(a[0]), int(a[1])), int(136 * a[2]), (214, 236, 255), -1, cv2.LINE_AA); cv2.circle(P.img, (int(a[0]), int(a[1])), int(127 * a[2]), (60, 22, 26), -1, cv2.LINE_AA); gala(Q, 1, -225, 560, 74, 1., False, t * 8); Q.tag("Oxi bei Andromeda", -215, 775, 34, "dunkel", R5 + .15)
            s = f"{int(j):,}".replace(",", "'"); Q.count(s, 540, 440, 230, R("Erde", 1) - .1, None, "gold", maxw=1200); Q.tag("Jahre sind auf der Erde vergangen", 540, 590, 48, "dunkel", R("Erde", 1) + .1)
        Q = P.teil(R6, None, "unten", None)
        if Q:      # das Abendessen ist kalt
            Q.halo(960, 720, 700, (255, 170, 90), .45); Q.strahlen(960, 700, 640, (255, 200, 140), 14, .30, 6); w = 1 + .02 * math.exp(-max(0, t - R("Abendessen")) * 6) * sn(t * 50); Q.p("znacht_alt", 960, 790, .84 * w, None, sh=.4); r = np.random.default_rng(7)
            for i in range(34): q = r.uniform(.4, 1); Q.halo(430 + r.uniform(0, 1050), (r.uniform(300, 1100) + 26 * t * q) % 850 + 290, 9 * q + 4, (255, 235, 210), .5 * q)      # Staub
            Q.tag("kalt seit Millionen Jahren", 960, 400, 54, "blau", R("viel") - .1, None, -3); Q.stempel("ZU SPÄT!", 1240, 950, R("spät"), None, "rot", 80, -10)
        oxi()

    def OXF(t): return lerp(-170, 1130, ss(R("könntest") - .3, R("erreichen") + .25, t))

    # ================================================= Endbild
    def ende(P, t, oxi):
        u = ss(E2 - .2, hier + .2, t); jx, jy, jr = lerp(830, 540, u), lerp(745, 1800, u), lerp(400 + 14 * (t - N.a), 870, u); jupiter(P, jx, jy, jr, 40 + 2.2 * (t - N.a))
        if t < E2 + .5:      # Sturz in den Jupiter
            k = cl((t - N.a - .15) / (faell + .15 - N.a - .15)); q = k ** 1.7; x, y = lerp(-330, 700, q), lerp(330, 690, q) - 70 * sn(pi * q); s = lerp(1.15, .10, k ** 1.25); wi = -160 + 8 * sn(t * 3)
            if k < 1: gl = ss(.35, .75, k); gl > .02 and P.eintritt(x, y, 150 * s, wi, gl); P.p("kapsel", x, y, .80 * s, None, rot=-62 + 7 * sn(t * 9), sh=.2)
            e = t - faell - .13
            if e > 0: [P.halo(700, 690, 60 + 420 * e, (255, 230, 170), .55 * math.exp(-e * 4))]; [ring(P, 700, 690, (30 + 190 * (e - .12 * i)), (255, 236, 200), 8, math.exp(-e * 2.4)) for i in range(3) if e > .12 * i]; P.burst(700, 690, faell + .13, 40, "spark", 420, .9, 3)
            P.word("JUPITER", 90, 1010, 190, jup - .1, E2 + .1, "gold", .03, "pop", maxw=600)
        # freie Flaechen fuer zwei Videokarten (620x350) und den Abo-Kreis
        for i, (x, tx) in enumerate(((-75, "Sturz in den Jupiter"), (1155, "Noch mehr Weltall"))):
            t0 = hier - .10 + .22 * i; k = back((t - t0) / .45, 1.4)
            if t > t0: w, h = 620 * k, 350 * k; a, b = P.xy(x - w / 2, 660 - h / 2), P.xy(x + w / 2, 660 + h / 2); karte(P.img, a, b, 24); P.tag(tx, x, 428, 44, "orange" if i == 0 else "blau", t0 + .25)
        if t > abo - .15: k = back((t - abo + .15) / .45, 1.6); X, Y, z = P.xy(540, 620); P.halo(540, 620, 260 + 16 * sn(t * 3), (255, 90, 70), .6); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(122 * k * z * 16), (34, 20, 26), -1, cv2.LINE_AA, 4); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(122 * k * z * 16), (70, 80, 255), 8, cv2.LINE_AA, 4); P.tag("Abonnieren", 540, 792, 44, "rot", abo + .1)
        if t > E2 + 1:      # Monde ziehen oben vorbei, ab und zu faellt eine Kapsel hinein
            e = t - E2 - 1; P.planet("io", 540 + 330 * sn(e * .22 - .8), 372 + 14 * sn(e * .4), 30, lon=t * 9, sun=(-30, 20)); P.planet("europa", 540 - 250 * sn(e * .17 + .4), 330, 20, lon=t * 7, sun=(-30, 20))
            for i in range(5):
                k = (e - 2.6 - 3.1 * i) / 2.3; s = 1 if i % 2 else -1
                if 0 < k < 1: q = k ** 1.3; x, y = 540 + s * lerp(1010, 520, q), lerp(880, 1095, q); P.eintritt(x, y, 34 * (1 - .55 * q), -20 if s > 0 else -160, ss(0, .3, k)); P.p("kapsel", x, y, .17 * (1 - .55 * q), None, rot=-s * -60, sh=0)
                elif 1 <= k < 1.5: P.halo(540 + s * 520, 1095, 60 + 240 * (k - 1), (255, 225, 160), .9 * (1.5 - k) * 2)
        oxi()

    kl_oben = (-190, 1060, .30)
    st = [(F3 + .55, -2.45), (F3 + 1.0, -1.7), (F3 + 1.4, -.9), (F3 + 1.8, -.1), (F3 + 2.2, .55)]      # Oxi huepft hinauf ...
    plan = [(F.a, "links", "side", "happy", dict(zu=(700, 640))), (F("mit"), (-60, 1110, .44), "fly", "joy", dict(zu=(700, 640))), (rnd + .1, (30, 1130, .44), "shock", "wow", dict(zu=(800, 700))), (F1 + .1, "links", "shock", "sad", dict(zu=(540, 640))), (F("dass"), None, "shrug", "think", dict(zu=(560, 480))),
            (F2 + .1, (-230, 1120, .36), "side", "wow", dict(zu=(300, 800))), (raum, None, "point", "wow", dict(zu=(500, 800))), (imm, None, "shock", "wow", dict(zu=(700, 600)))]
    for i, (a, x) in enumerate(st): X, Y = tritt(x); plan.append((a, (X, Y, .33), "side" if i == 0 else None, "joy" if i == 0 else None, dict(zu=(1200, 420)) if i == 0 else {}))
    for i, (a, x) in enumerate(((entg + .55, .15), (mehr - .2, -.9), (mehr + .35, -2.0), (mehr + .75, -2.7))): X, Y = tritt(x); plan.append((a, (X, Y, .33), ("shock", None, "up", None)[i], ("wow", "sad", "wow", None)[i], dict(zu=(1200, 420), roll=(0, 0, -10, 0)[i]) if i in (0, 2) else {}))
    plan += [(F.z - .42, (-700, 1200, .33), None, None), (R.a + .25, (-215, 1130, .32), "point", "happy", dict(zu=(540, 700))), (err, None, "think", "think", dict(zu=(700, 800))), (nie + .1, None, "shock", "sad", dict(zu=(1000, 800))), (z94, (-250, 1130, .30), "shock", "wow", dict(zu=(900, 560))), (seh, None, "sideL", "sad", dict(zu=(900, 700))),
             (R2 + .1, (-130, 1120, .42), "think", "think", dict(zu=(540, 700))), (gibt, None, "shock", "wow", dict(zu=(540, 700))), (gar + .5, None, "fly", "joy", dict(zu=(540, 700))), (RM + .15, (330, 1130, .56), "side", "happy", dict(zu=(900, 760))), (klopf - .16, None, "point", "think", dict(zu=(900, 760))), (kann + .05, None, "shock", "wow", dict(zu=(1050, 700))),
             (R3 + .1, (-255, 1130, .33), "side", "happy", dict(zu=(230, 700))), (R("langsamer"), None, "think", "think", dict(zu=(230, 700))), (R("sie", 1), None, "shock", "wow", dict(zu=(230, 700)))]
    f0, f1 = R("könntest") - .3, R("erreichen") + .25; plan += [(R4 + .05, (-170, 690, .24), "fly", "joy", dict(zu=(1200, 600), legs="fly"))]
    plan += [(R5 + .05, (-262, 695, .16), "shock", "wow", dict(zu=(540, 640))), (R("vergangen"), None, "sad", "sad", dict(zu=(540, 700))), (R[5] - .28, (40, 1165, .70), "talk", "sad", dict(huepf=True, zu=(960, 760))), (R("spät") - .1, None, "shock", "wow", dict(zu=(960, 760))),
             (N.a - .02, (-280, 900, .34), "point", "wow", dict(zu=(700, 640))), (E2, (540, 1175, .37), "side", "happy", dict(zu=(-75, 660))), (abo - .1, None, "up", "joy", dict(zu=(540, 600))), (abo + 1.6, None, "wave", "joy", dict(zu=(540, 760)))]
    for i, a in enumerate((74.6, 78.4, 82.2, 85.4)): plan.append((a, None, ("pointL", "wave", "side", "wave")[i], ("happy", "joy", "happy", "joy")[i], dict(zu=((-75, 660), (540, 760), (1155, 660), (540, 760))[i], huepf=i % 2 == 1)))
    O = oxi_plan(V, plan, start="da", hops=[a - .05 for a, _ in st], spins=[(mehr + .55, .7)]); pos = []
    for p in O["pos"]:      # Flug nach Andromeda genau an der Lichtspur; Huepfer auf der Treppe kurz
        if any(abs(p[0] - a) < .03 for a, _ in st[1:]): p = (p[0], p[1], .28, "out")
        pos.append(p)
        if abs(p[0] - R4 - .05) < .03: pos += [(f0 + (f1 - f0) * i / 12, (OXF(f0 + (f1 - f0) * (i + 1) / 12), 690, .24), (f1 - f0) / 12 + .02) for i in range(12)]
    i = next(i for i, p in enumerate(pos) if abs(p[0] - R5 - .05) < .02); ziel = pos[i]; pos[i:i + 1] = [(R5 - .30, (1950, 640, .24), .26, "in"), (R5 + .0, (-700, 695, .16), .002), (R5 + .06, ziel[1], .40, "out")]      # Schnitt: rechts hinaus, im runden Fenster wieder da
    O["pos"] = sorted(pos, key=lambda p: p[0])
    def uhr(t):
        if t > F3 - .1: return None
        q = ss(fl, F3, t); v = 2.5e6 * (4000 ** q); return f"{v / 1e6:.1f}".replace(".", ",") + " Mio. Jahre" if v < 9.95e6 else f"{v / 1e6:.0f} Mio. Jahre" if v < 9.95e8 else f"{v / 1e9:.1f}".replace(".", ",") + " Mrd. Jahre"
    return dict(
        mood=[(0, R3, "epic"), (R3, N.a, "mysterious"), (N.a, T, "warm")], counter=None, uhr=uhr, theme=dict(fazit="gold", rand="deep", ende="cold"), trans=dict(rand="zoom", ende="left"), scenes=dict(fazit=fazit, rand=rand, ende=ende),
        kapsel=[(0, F3 - .06), (R.a, R6 + .02)],
        cam=[(0, (0, 0, 1.0)), (.2, (0, 0, 1.03), 3), (F1 - .1, (0, 0, 1.), .3), (F3 + .3, (0, 0, 1.02), 3), (R.a - .1, (0, 0, 1.), .3), (R3 + .3, (0, 0, 1.03), 7), (R4 - .1, (0, 0, 1.), .3), (R6 + .2, (0, 0, 1.03), 2.4), (N.a - .1, (0, 0, 1.), .3)],
        shake=[(nein, 20), (nie, 14), (klopf, 5), (klopf + .22, 6), (kann, 20), (R("stehen"), 10), (faell + .13, 16), (R("spät"), 9)], rumble=[(mehr - .3, F.z, 5), (R("wären"), mio + .2, 5), (jup, faell + .2, 4)], blur=[(mehr, F.z), (kann, kann + .4)],
        warp=[(.05, .5), (rnd, 1.2), (F1 + .2, 2.4), (gar + .2, 1.6), (R4 + .4, 2.6)], flash=[(kann + .02, .4), (faell + .13, .10)],
        oxi=O, sfx=ton("lichtreise-k6", dazu=[(.05, "whoosh", .3), (nein - .04, "impact", .5), (rnd, "whoosh", .4), (F3 + .2, "rumble", .2, 3.5), (klopf - .02, "hit", .5), (klopf + .20, "hit", .5), (kann, "impact", .5), (R("stehen"), "sparkle", .35), (faell + .13, "impact", .45), (R("spät"), "impact", .4)]))

def karte(img, a, b, r):
    """leere dunkle Glasflaeche mit hellem Rand (Platz fuer die YouTube-Endkarte)"""
    x0, y0, x1, y1 = int(a[0]), int(a[1]), int(b[0]), int(b[1])
    if x1 - x0 < 2 * r or y1 - y0 < 2 * r: return
    from PIL import Image, ImageDraw
    k = (x1 - x0, y1 - y0)
    if k not in _ka:
        q = 2; m = 30; w, h = k; im = Image.new("RGBA", ((w + 2 * m) * q, (h + 2 * m) * q)); d = ImageDraw.Draw(im); d.rounded_rectangle([(m - 9) * q, (m - 9) * q, (w + m + 9) * q, (h + m + 9) * q], (r + 9) * q, fill=(255, 236, 214, 255)); d.rounded_rectangle([m * q, m * q, (w + m) * q, (h + m) * q], r * q, fill=(20, 20, 52, 255)); _ka[k] = Spr(np.array(im.resize((w + 2 * m, h + 2 * m), Image.LANCZOS))[..., [2, 1, 0, 3]].copy())
    s = _ka[k]; S = s.shadow(); blit(img, S, (x0 + x1) / 2 + 8, (y0 + y1) / 2 + 20, 4, 0, .5); blit(img, s, (x0 + x1) / 2, (y0 + y1) / 2)
_ka = {}
