"""7 Fakten ueber die Eismonde (Umbau in 3D, 22.12.2026). Klammer: Enceladus ist undicht (Pflaster am Anfang, Korken am Schluss).
Echt gerechnet: Regen 9 gegen 1,6 m/s, Monde im Massstab, Wasserkugeln 1 : 1,26 (doppeltes Volumen), Titans Lufthuelle 600 km, E-Ring-Bahn bei 3,95 Saturnradien, Wackeln der Polarlichter 6 gegen 2 Grad."""
import math, cv2, numpy as np
import bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, cl, prop
sn, cs, pi = math.sin, math.cos, math.pi
S3.THEMES["titan"] = ((92, 48, 20), (226, 146, 70), (246, 176, 96), (176, 98, 44), (236, 160, 88))
S3.THEMES["meer"] = ((4, 26, 66), (6, 48, 104), (20, 110, 190), (10, 70, 150), (30, 120, 190))
SUN = (-38, 22)

# -------------------------------------------------------------------- Helfer
def fontaene(P, x, y, wi, L, k=1., n=130, br=.15, seed=0, tempo=1.15, a=1., korn=1.):
    """Eisfontaene: (x, y) = Quelle, wi = Richtung in Grad (0 = rechts, 90 = oben), L = Laenge; Licht wird addiert"""
    if k < .02: return
    X, Y, z = P.xy(x, y); L = L * z * k; r = np.random.default_rng(seed + 11); w = math.radians(wi); c, s = cs(w), -sn(w); q = r.uniform(.7, 1.25, n); u = (P.t * tempo * q + r.uniform(0, 1, n)) % 1; g = r.normal(0, 1, n) * br * L * (u ** .85) * .5; d = u * L * r.uniform(.75, 1.05, n)
    B = np.zeros((S3.H // 2, S3.W // 2, 3), np.uint8)
    for i in range(n):
        f = (1 - u[i]) ** 1.15 * min(1, u[i] * 14); px, py = X + c * d[i] - s * g[i], Y + s * d[i] + c * g[i]; R = (3 + 26 * u[i]) * z * .5 * (.6 + .4 * k); v = 120 * f * a; cv2.circle(B, (int(px * 8), int(py * 8)), int(R * 16), (v, v * .86, v * .66), -1, cv2.LINE_AA, 4)
    m = 30; pt = lambda q: (int((X + c * L * .95 * q - s * L * br * .10 * sn(q * 7 - P.t * 5 + seed) * q) * 4), int((Y + s * L * .95 * q + c * L * br * .10 * sn(q * 7 - P.t * 5 + seed) * q) * 4))
    for j in range(m):      # durchgehender Strahl: unten schmal und hell, oben breit und duenn
        u_ = j / m; v = 215 * a * (1 - u_) ** 1.0 * (.78 + .22 * sn(j * 1.1 - P.t * 17 + seed)); cv2.line(B, pt(u_), pt(u_ + 1.2 / m), (v, v * .84, v * .62), max(1, int((8 * z + br * L * 1.05 * u_) / 2)), cv2.LINE_AA, 3); v *= .7; cv2.line(B, pt(u_), pt(u_ + 1.2 / m), (v, v, v), max(1, int((5 * z + br * L * .35 * u_) / 2)), cv2.LINE_AA, 3)
    B = cv2.GaussianBlur(B, (0, 0), 5); cv2.add(P.img, cv2.resize(B, (S3.W, S3.H), interpolation=cv2.INTER_LINEAR), P.img)
    for i in range(0, int(n * korn), 3):     # einzelne Eiskoerner
        f = (1 - u[i]) * min(1, u[i] * 9); px, py = X + c * d[i] - s * g[i] * 1.3, Y + s * d[i] + c * g[i] * 1.3; f > .1 and cv2.circle(P.img, (int(px * 16), int(py * 16)), int((1.6 + 3.2 * q[i] * f) * z * 16), (255, 250, 238), -1, cv2.LINE_AA, 4)
def enc(P, x, y, R, rot=205, k=1., L=560, lon=0, stimmung=None, blick=(0, 0), glow=True):
    """Enceladus mit dem Suedpol schraeg nach oben, aus vier Spalten spritzt es (k = Staerke)"""
    if R < 3: return
    glow and P.halo(x, y, R * 1.9, (130, 190, 255), .5); s = S3.planet_img("enceladus", R, lon, -34, (38, -22)); X, Y, z = P.xy(x, y); S3.blit(P.img, s, X, Y, R / s.R * z, rot, 1.); w = math.radians(90 - (rot - 180)); px, py = x + .80 * R * cs(w), y - .80 * R * sn(w)
    if k > .02: [fontaene(P, px + (i - 1.5) * .12 * R * sn(w), py + (i - 1.5) * .12 * R * cs(w), math.degrees(w) + (1.5 - i) * 9, L * (1 - .10 * (i % 2)), k, max(24, int(80 * min(1, R / 160))), .15, i * 5) for i in range(4)]
    stimmung and P.eyes(x - .10 * R * cs(w), y + .22 * R, R * .92, stimmung, P.t, blick)
    return px, py
def meer(P, y0=-900, a=1., dunkel=0.):
    """Wasser ab Hoehe y0: Farbverlauf, Lichtstrahlen, Schwebeteilchen"""
    X, Y, z = P.xy(0, y0); y = int(max(0, Y))
    if y >= S3.H: return
    v = np.linspace(0, 1, S3.H - y)[:, None, None]; f = np.array([196, 122, 34]) * (1 - v) + np.array([92, 36, 6]) * v; f = f * (1 - .8 * dunkel); r = P.img[y:]; r[:] = (r * (1 - .92 * a) + np.repeat(f, S3.W, 1) * .92 * a).astype(np.uint8)
    if dunkel < .6:
        B = np.zeros((S3.H // 4, S3.W // 4, 3), np.uint8)
        for i in range(6): b = 60 + i * 190 + 40 * sn(P.t * .5 + i); q = (18 + 9 * sn(P.t * .9 + i * 2)) * (1 - dunkel) * a; cv2.fillPoly(B, [np.int32([(b / 4, y / 4), ((b + 70) / 4, y / 4), ((b - 130) / 4, y / 4 + 300), ((b - 330) / 4, y / 4 + 300)])], (q * 1.6, q * 1.3, q * .8), cv2.LINE_AA)
        B = cv2.GaussianBlur(B, (0, 0), 9); B[:max(0, y // 4)] = 0; cv2.add(P.img, cv2.resize(B, (S3.W, S3.H)), P.img)
    for i in range(34): px = (i * 211 + 30 * sn(P.t * .7 + i)) % 1080; py = y + ((i * 337 - P.t * (16 + 9 * (i % 4))) % max(1, S3.H - y)); cv2.circle(P.img, (int(px * 16), int(py * 16)), int((1.5 + i % 3) * 16), (230, 190, 130) if dunkel < .5 else (120, 90, 50), -1, cv2.LINE_AA, 4)
def blasen(P, x, y, n=9, h=420, sp=60, r=11, seed=0):
    for i in range(n): u = (P.t * (.35 + .06 * (i % 4)) + i / n + seed * .37) % 1; X, Y, z = P.xy(x + sp * sn(i * 5 + u * 5) * (.3 + u), y - h * u); R = r * (.4 + .3 * (i % 3) + .5 * u) * z; cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(R * 16), (255, 236, 200), 3, cv2.LINE_AA, 4); cv2.circle(P.img, (int((X - R * .35) * 16), int((Y - R * .35) * 16)), int(R * .24 * 16), (255, 252, 246), -1, cv2.LINE_AA, 4)
def welt(P, n, x, y, R, st=None, blick=(0, 0), v=14, lon0=0, glow=None):
    if R > 2: P.planet(n, x, y, R, lon=lon0 + P.t * v, sun=SUN, glow=glow); st and P.eyes(x, y, R, st, P.t, blick)

def zeiger(P, x, y, r, amp, w_):      # Skala ueber dem Pol: Bogen = ganzer Ausschlag, weisser Punkt = Achse
    q = np.array([P.xy(x + r * sn(math.radians(a)), y - r * cs(math.radians(a)))[:2] for a in np.linspace(-amp, amp, 13)]); cv2.polylines(P.img, [np.int32(q * 16)], False, (90, 190, 255), 12, cv2.LINE_AA, 4); X, Y, z = P.xy(x + r * sn(math.radians(amp * w_)), y - r * cs(math.radians(amp * w_))); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(13 * z * 16), (255, 255, 255), -1, cv2.LINE_AA, 4)
def bogen(P, px, py, i, u, a):      # dicke Tropfen spritzen im Bogen heraus
    vx = (-420, 330, 300, 460, -520, 390, 560, -360, 250)[i]; P.p("tropfen", px + vx * u * 1.1, py - 620 * u + 980 * u * u, .15 + .04 * (i % 3), None, a=cl(a) * min(1, u * 8) * (1 - ss(.82, 1, u)), sh=0)
_mt = []
def methantropfen(P, x, y, sc, a=1., sh=0.):      # Methan-Tropfen: gleiche Form wie Wasser, orange
    if not _mt: _mt.append(S3.Spr(prop("tropfen")["spr"][0].m[0][..., [2, 1, 0, 3]].copy(), True))
    X, Y, z = P.xy(x, y); sh and S3.blit(P.img, _mt[0].shadow(), X + 14, Y + 26, sc * z * 4, 0, sh * a); S3.blit(P.img, _mt[0], X, Y, sc * z, 0, a)

def direct(V):
    Z = worte(V); T = V.dur
    _st = st.stars; OHNE = {"lakes": (0, 99), "air": (Z["air"][1] - .2, 99), "europa": (Z["europa"]("riesiger") - .2, 99), "life": (0, 3.3)}
    def sterne(img, t, cx, cy):      # keine Sterne im Dunst und unter Wasser
        c = V.at(t); q = OHNE.get(c["key"]); lok = t - c["start"]
        if not (q and (q[0] <= t or q[0] == 0) and (q[1] == 99 or lok < q[1])): _st(img, t, cx, cy)
    st.stars = sterne
    J = lambda **k: k

    # ================================================================ HOOK: der undichte Mond
    def hook(P, t, oxi):
        h = Z["hook"]; un = h("undicht"); zu, auf = un + .30, h[1] - .28; k = 1 - ss(zu, zu + .10, t) * (1 - ss(auf, auf + .12, t)); k = k * (1.25 if auf < t < auf + .5 else 1)
        Q = P.teil(0, h("über") + .05, None, "links")
        if Q:
            wob = 9 * sn(t * 34) * (zu + .25 < t < auf); x, y, R = 505 + wob, 760, 262 + 5 * sn(t * 5); px, py = enc(Q, x, y, R, 205, k, 620, 10, "wow" if t < zu or t > auf else "happy", (.6, -1))
            if t > zu - .16:      # Pflaster drauf ... und wieder weg
                e = eout((t - zu + .16) / .16); f = max(0, t - auf); a_, b_ = px + (1 - e) * 380 + 900 * f, py - (1 - e) * 420 - 1500 * f + 700 * f * f; Q.p("pflaster", a_, b_, .64 + .7 * (1 - e), None, rot=26 + 900 * f + 5 * sn(t * 40) * (t > zu + .3), sh=.3 if e >= 1 else 0)
            Q.burst(px, py, zu, 22, "star", 330, .8, 3, size=.7); Q.burst(px, py, auf, 40, "ice", 620, 1.1, 4)
            for i in range(9):      # Tropfen fallen
                u = (t * .8 + i / 9) % 1; bogen(Q, px, py, i, u, k)
            Q.word("UNDICHT!", 540, 300, 178, un - .10, h("7") + .1, "blau", .03, "pop"); Q.word("7 FAKTEN", 540, 300, 176, h("7") + .14, h("über") - .1, "gold", .025, "pop")
        Q = P.teil(h("über") + .08, None, "rechts")
        if Q:      # die vier Hauptfiguren im echten Massstab
            f = .062; le = h("Leck"); z_ = ss(le - .12, le + .30, t); Q.word("EISMONDE", 540, 300, 176, h("Eismonde") - .06, le - .1, "cream", .02, "pop"); dt = h("über") + .12
            for i, (n, d, nm, x, s_) in enumerate((("ganymede", 5268, "Ganymed", 180, "happy"), ("titan", 5150, "Titan", 515, "happy"), ("europa", 3122, "Europa", 780, "happy"), ("enceladus", 504, "Enceladus", 970, None))):
                kk = back((t - dt - i * .11) / .4, 1.8) if t > dt + i * .11 else 0; r = d * f / 2 * kk; y = 870 - r - 24 * abs(sn((t - dt - i * .11) * 8)) * math.exp(-max(0, t - dt - i * .11) * 3); v = 1 - z_
                if i < 3: welt(Q, n, x - 1350 * z_, y, r, s_, (1, 0), glow=(255, 190, 90) if n == "titan" else None); Q.label(nm, x - 1350 * z_ - (15 if i == 2 else 0), 920, 42, (255, 244, 226), dt + i * .11 + .15)
                else:
                    X, Y, R = lerp(x, 540, z_), lerp(y, 775, z_), lerp(max(r, 1), 212, z_); enc(Q, X, Y, R, 205, .9 * min(1, kk), lerp(120, 520, z_), 10, "sad" if z_ > .8 else None, (.6, -1), z_ > .3); z_ < .5 and Q.label(nm, 966, 920, 33, (150, 215, 255), dt + .5, le - .15)
            if t > le - .1: Q.word("DAS LECK", 540, 300, 170, le - .02, None, "blau", .02, "pop"); Q.tag("kommt bei FAKT 6", 540, 1085, 58, "orange", h("kurz") - .1); Q.word("?", 850, 690, 230, h("kurz"), None, "gold", 0, "pop", wave=16); Q.word("?", 210, 640, 170, h("vor"), None, "gold", 0, "pop", wave=16)
        oxi()

    # ================================================================ 1 TITAN: Methansee und Regen in Zeitlupe
    TR = np.random.default_rng(8).uniform(0, 1, (40, 3))
    def tropf(P, i, t, v, x0, x1, y0, y1, sc, a=1., flocke=False):
        x = lerp(x0, x1, TR[i][0]); y = y0 + (TR[i][1] * (y1 - y0) + t * v) % (y1 - y0); s_ = sc * (.8 + .4 * TR[i][2]); rand = min(1, (y - y0) / 70, (y1 - y) / 70)
        if flocke: P.p("schneeflocke", x + 14 * sn(t * 1.4 + i), y, s_ * 1.05, None, rot=t * 40 * (-1) ** i + i * 30, a=a * rand, sh=0)
        else: methantropfen(P, x, y, s_, a * rand)
    def lakes(P, t, oxi):
        h = Z["lakes"]; see = h("Seen"); reg = h[1] - .12; zl = h("Zeitlupe"); sf = h("Schneeflocken"); ox = h[2] - .25
        Q = P.teil(h.a, see - .05, None, "oben")
        if Q: tp = h("Titan"); r = 255 + 60 * ss(h.a, see, t); Q.halo(540, 740, 520, (255, 190, 90), .6); welt(Q, "titan", 540, 740, r, "happy", (0, -.4)); Q.word("TITAN", 540, 345, 200, tp - .06, None, "gold", .03, "pop"); Q.tag("Mond des Saturn", 540, 1100, 54, "orange", tp + .12)
        boot = False
        Q = P.teil(see - .05, reg, "unten", "links")
        if Q:
            Q.halo(540, 720, 900, (255, 200, 120), .25); Q.wolken(50, 330, 560, 5, .4, 1., 2, (.55, .8, 1.05)); Q.p("titansee", 540, 1347, 1.10, None, sh=0); Q.planet("saturn", 850, 470, 78, lon=t * 8, lat=14, sun=SUN, a=.55)
            Q.word("SEEN", 330, 330, 150, see - .04, h("aber") - .15, "cream", .02, "pop"); Q.word("FLÜSSE", 700, 450, 130, h("Flüsse") - .05, h("aber") - .15, "cream", .02, "pop"); me = h("Methan"); ab = h("aber")
            oxi(); wx = 285 + 26 * sn(t * .8); Q.p("schlauchboot", wx, 1060, .58, see + .02, sh=.35); boot = True
            if t > ab - .1:      # Wasser? Nein. Methan
                w_ = ein((t - me + .28) / .28, 2); Q.p("tropfen", 660 + 900 * w_, 620, .72, ab - .05, inn="drop"); Q.tag("Wasser?", 680 + 900 * w_, 880, 58, "blau", ab + .10); Q.p("verbot", 660 + 900 * w_, 620, .95, h("flüssigem") - .05)
                Q.word("METHAN", 540, 340, 180, me - .10, None, "gold", .02, "pop")
                for i, (x, y, s_) in enumerate(((330, 640, .60), (560, 590, .80), (790, 670, .56))): Q.p("methan", x, y + 14 * sn(t * 2 + i), s_, me - .06 + i * .09, rot=14 * sn(t * 1.3 + i * 2))
                Q.tag("flüssiges Erdgas", 690, 870, 54, "orange", me + .22)
        Q = P.teil(reg, ox, "rechts", "oben")
        if Q:      # links Regen auf der Erde (9 m/s), rechts auf Titan (1,6 m/s): 190 Bildpunkte pro Meter
            PM = 190.; fl = ss(sf - .35, sf, t)
            def erde(P): [P.trail([(lerp(70, 500, TR[i][0]), 380 + (TR[i][1] * 760 + t * 9 * PM * (.9 + .2 * TR[i][2])) % 760 - 9 * j) for j in range(7)], (255, 205, 130), 7, .8) for i in range(26)]; P.p("regenschirm", 285, 1010, .50, None, anchor="foot", sh=0, rot=4 * sn(t * 22)); [P.burst(150 + (i * 97) % 280, 985, h[1] + i * .16, 5, "spark", 60, .3, i, ((255, 220, 160), (255, 255, 255))) for i in range(24)]
            def titan(P): P.p("titanboden", 800, 1290, .55, None, sh=0); [tropf(P, i, t, 1.6 * PM, 600, 1010, 360, 1150, .20, 1 - .78 * fl) for i in range(15)]; yy = 480 + (t - sf + .35) * 1.6 * PM; fl > .01 and (methantropfen(P, 890, yy, .42, fl), P.p("schneeflocke", 700, yy, .42, None, rot=t * 30, a=fl, sh=0), P.label("=", 798, yy, 110, (255, 244, 226), sf - .30))
            Q.bildschirm(reg, 285, 745, 460, 760, erde, farbe=(60, 92, 132)); Q.bildschirm(reg + .08, 795, 745, 460, 760, titan, farbe=(196, 118, 56)); Q.tag("Erde", 285, 385, 54, "blau", reg + .15); Q.tag("Titan", 795, 385, 54, "orange", reg + .22)
            Q.word("ZEITLUPE!", 540, 280, 104, zl - .10, sf - .35, "gold", .02, "pop"); Q.tag("9 m/s", 285, 1085, 60, "dunkel", h("fallen") - .1); Q.tag("1,6 m/s", 795, 1085, 60, "gold", h("langsam") - .1); Q.word("so langsam wie Schnee", 540, 272, 78, sf - .15, None, "cream", .02, "pop")
        Q = P.teil(ox, None, "unten")
        if Q:      # Oxi schlaengelt sich zwischen dicken Tropfen durch
            Q.halo(540, 720, 900, (255, 200, 120), .25); Q.p("titanboden", 540, 1347, 1.10, None, sh=0); na = h("nass"); [tropf(Q, i, t, 215, 20, 1060, 250, 1150, .33 + .10 * (i % 3)) for i in range(17) if not 300 < lerp(20, 1060, TR[i][0]) < 700]; Q.word("DANEBEN!", 540, 330, 158, h("Ich") + .10, na - .62, "blau", .02, "pop")
            u = cl((t - na + .50) / .70); 0 < u and u < 1 and methantropfen(Q, 540, 250 + 230 * u, .62, min(1, u * 5), .3); Q.burst(540, 480, na + .20, 30, "spark", 420, .7, 9, ((60, 160, 255), (170, 225, 255)))
        boot or oxi()

    # ================================================================ 2 LUFT: dicke Huelle, Wippe, Sprungbecken
    def air(P, t, oxi):
        h = Z["air"]; so = h("sogar"); b = h[1] - .10; wa = h("Wasser"); gr = h("Grund")
        Q = P.teil(h.a, so - .05, None, "links")
        if Q:
            di = h("dicke"); k = ss(di - .15, di + .45, t); R = 215; hu = R * 600 / 2575
            for i in range(6, 0, -1): X, Y, z = Q.xy(540, 730); q = Q.img.copy(); cv2.circle(q, (int(X * 16), int(Y * 16)), int((R + hu * k * i / 6) * z * 16), (40, 150, 255), -1, cv2.LINE_AA, 4); cv2.addWeighted(q, .22, Q.img, .78, 0, Q.img)
            Q.halo(540, 730, 480, (255, 180, 80), .45); welt(Q, "titan", 540, 730, R, "happy"); X, Y, z = Q.xy(540, 730)
            for i in range(26): a_ = i * .2417 + t * .35 * (1 if i % 2 else -1); r_ = R + hu * k * (.2 + .7 * ((i * 7) % 10) / 10); k > .5 and Q.trail([(540 + r_ * cs(a_ + j * .025), 730 + r_ * sn(a_ + j * .025)) for j in range(6)], (170, 225, 255), 5, .55 * k)
            Q.word("DICKE LUFT", 540, 330, 146, di - .1, None, "gold", .02, "pop"); Q.tag("Lufthülle: rund 600 km hoch", 645, 1085, 46, "orange", h("Lufthülle") - .05); k > .3 and Q.pfeil(860, 470, 540 + (R + hu * .5) * .62, 730 - (R + hu * .5) * .74, 12, (110, 220, 255), 1., di + .3)
        Q = P.teil(so - .05, b, "rechts", "links")
        if Q:      # ein Kubikmeter Luft auf der Wippe
            di = h("dichter"); a_ = -12 * eout((t - so - .1) / .3) * (1 - ss(di - .2, di, t)) * (t < di) + 13 * back((t - di) / .5, 1.6) * (t >= di); th = math.radians(a_); L = 300; cx, cy = 540, 960
            Q.p("wippe_fuss", cx, 1130, .72, None, anchor="foot"); Q.p("wippe_brett", cx, cy - 24, 1.22, None, rot=a_)
            for s_, n, nm, kg, fb, t0 in ((-1, 2, "Erde", "1,2 kg", "blau", so), (1, 9, "Titan", "5,4 kg", "orange", so + .16)):
                x, y = cx + s_ * L * cs(th), cy - 24 + s_ * L * sn(th); hk = 150; Q.p("luftkasten", x, y - hk, .60, t0 - .05, inn="drop", sh=.2)
                if t > t0 + .3: [Q.p("stickstoff", x + 78 * sn(t * (1.1 + .13 * i) + i * 2.4), y - hk + 66 * cs(t * (1.3 + .11 * i) + i * 1.7), .22, None, rot=t * 80 + i * 50, sh=0) for i in range(n)]
                Q.tag(nm, x, y - 345, 54, fb, t0 + .15); Q.tag(kg, x, y - hk + 76, 48, "dunkel", di - .02)
            Q.word("VIEL DICHTER", 540, 300, 134, di - .08, None, "gold", .015, "pop"); Q.label("1 Kubikmeter Luft am Boden", 540, 408, 44, (255, 240, 220), so + .1)
        Q = P.teil(b, None, "unten")
        if Q:      # Sprungbecken im Schnitt: Oxi springt, sinkt, sitzt am Grund
            dr = h("drückt"); bx, by, s_ = 560, 735, .66; u = 1300 / 4.9 * s_; Q.p("sprungbecken", bx, by, s_, None, sh=.25); zx = lambda x: bx + (x - .12) * u; zy = lambda z: by - (z - .20) * u; x0, x1, yo, yu = zx(-1.45), zx(1.72), zy(.38), zy(-1.93)
            for i, m in enumerate(("0 m", "1", "2", "3", "4", "5 m")): Q.label(m, min(1020, zx(2.35)), zy(.40 - 2.30 * i / 5), 40 if i in (0, 5) else 32, (255, 240, 220))
            oxi(); X0, Y0, z = Q.xy(x0, yo + 5 * sn(t * 3)); X1, Y1, _ = Q.xy(x1, yu); X0, X1, Y0, Y1 = int(max(0, X0)), int(min(S3.W, X1)), int(max(0, Y0)), int(min(S3.H, Y1))
            if X1 > X0 and Y1 > Y0: q = Q.img[Y0:Y1, X0:X1]; v = np.linspace(.14, .40, Y1 - Y0)[:, None, None]; q[:] = (q * (1 - v) + np.array([214, 120, 22]) * v).astype(np.uint8); cv2.line(Q.img, (X0, Y0), (X1, Y0), (255, 244, 220), 6, cv2.LINE_AA)
            ein_ = wa + .24; Q.burst(zx(-.55), yo, ein_, 40, "spark", 420, .8, 12, ((255, 230, 180), (255, 255, 255)), g=900); t > ein_ + .1 and blasen(Q, zx(.25), zy(-.6), 10, 330, 40, 10)
            if t > gr - .15:
                for i, (dx, dy) in enumerate(((-1, 0), (1, 0), (-.7, -.72), (.7, -.72), (0, -1))): c_ = 205 + 16 * sn(t * 7); mx, my = zx(.25), zy(-1.15); Q.pfeil(mx + dx * (c_ + 105), my + dy * (c_ + 95), mx + dx * c_ * .62, my + dy * c_ * .66, 15, (90, 210, 255), min(1, (t - gr + .15) * 4))
            Q.word("DRUCK", 780, 310, 120, dr - .06, wa - .2, "cream", .02, "pop"); Q.word("wie 5 m tief", 715, 310, 98, gr - .05, None, "gold", .015, "pop"); Q.label("Luftdruck auf Titan", 715, 398, 46, (255, 226, 190), gr + .1)
            return
        oxi()

    # ================================================================ 3 GANYMED: Parade, Magnetfeld, Polarlichter, Ozean
    def oval(P, x, y, R, th, a=1., col=((255, 190, 90), (255, 110, 190))):
        """Polarlicht-Ovale um beide Pole, Achse um th Grad gekippt"""
        B = np.zeros((S3.H // 2, S3.W // 2, 3), np.uint8); c, s = cs(math.radians(th)), sn(math.radians(th)); z0 = P.xy(x, y)[2]
        for pol in (1, -1):
            for i in range(110):
                b = i / 110 * 2 * pi; vorn = sn(b) * pol > -.1; lx, ly = .52 * R * cs(b), -pol * (.80 * R) + .15 * R * sn(b); hoch = R * (.10 + .10 * abs(sn(b * 7 + P.t * 2.3)) + .05 * sn(b * 19 - P.t * 4)); p = [(lx, ly), (lx * 1.12, ly - pol * hoch)]; q = [P.xy(x + u * c - v * s, y + u * s + v * c)[:2] for u, v in p]; f = 1. if vorn else .35; col_ = ((255, 236, 60), (255, 120, 190), (190, 255, 90))[(i // 4) % 3]
                for g in range(3): w0, w1 = g / 3, (g + 1) / 3; cv2.line(B, tuple(int((q[0][j] + (q[1][j] - q[0][j]) * w0) * 8) for j in (0, 1)), tuple(int((q[0][j] + (q[1][j] - q[0][j]) * w1) * 8) for j in (0, 1)), tuple(v * f * (1 - .36 * g) for v in col_), max(2, int(R * .013 * z0)), cv2.LINE_AA, 4)
        B = cv2.resize(cv2.addWeighted(B, .75, cv2.GaussianBlur(B, (0, 0), max(2, R * .02)), .8, 0), (S3.W, S3.H)); m = (B.max(2) * (.92 * a / 255)).astype(np.float32)[..., None]; k = np.maximum(B.max(2), 1)[..., None]; P.img[:] = (P.img * (1 - m) + B.astype(np.float32) * 255 / k * m).astype(np.uint8)
    def ganymede(P, t, oxi):
        h = Z["ganymede"]; gr = h("grösste"); hat = h("hat"); ma = h("Magnetfeld"); b = h[1] - .10; wk = h("wackeln"); ve = h("verrät"); im = h("Eis")
        Q = P.teil(h.a, hat - .10, None, "zoom")
        if Q:
            f = .0545; X = 0; L = (("ganymede", 5268, "Ganymed", 285, 785), ("titan", 5150, "Titan", 610, 785), ("callisto", 4821, "Kallisto", 905, 785), ("io", 3643, "Io", 220, 1090), ("moon", 3475, "unser Mond", 470, 1090), ("europa", 3122, "Europa", 705, 1090))
            for i, (n, d, nm, x, y) in enumerate(L):
                k = back((t - h.a - .05 - i * .07) / .4, 1.7) if t > h.a + .05 + i * .07 else 0; r = d * f / 2 * k * (1 + (.12 * sn(pi * cl((t - gr + .1) / .6)) if i == 0 else 0)); welt(Q, n, x, y - r, r, "happy" if i == 0 else ("wow" if t > gr else "happy"), (-1 if i else 0, 0), lon0=i * 50, glow=(255, 214, 120) if i == 0 else None); Q.label(nm, x, y + 40, 46 if i == 0 else 36, (255, 214, 120) if i == 0 else (235, 230, 245), h.a + .2 + i * .07)
            Q.p("krone", 288, 785 - 5268 * f * (1 + .12 * sn(pi * cl((t - gr + .1) / .6))) + 24, .27, gr - .05, anchor="foot", inn="drop", rot=5 * sn(t * 3)); Q.burst(285, 620, gr + .2, 18, "star", 420, 1., 14, size=.7); Q.word("GANYMED", 540, 300, 158, h("Ganymed") - .08, gr - .1, "cream", .02, "pop"); Q.word("DER GRÖSSTE", 540, 312, 138, gr - .02, None, "gold", .018, "pop")
        Q = P.teil(hat - .10, b, "zoom", None)
        if Q:
            welt(Q, "ganymede", 540, 740, 175, "wow" if t > ma - .1 else "happy", glow=(120, 190, 255)); t > ma - .35 and Q.magnetfeld(540, 740, 175, a=ss(ma - .35, ma + .1, t)); Q.p("magnet", 915, 1010, .42, h("eigenes") - .05, rot=-28 + 8 * sn(t * 9)); Q.word("MAGNETFELD", 540, 300, 140, ma - .12, None, "blau", .015, "pop"); Q.tag("als einziger Mond", 535, 1100, 52, "dunkel", ma + .25)
        Q = P.teil(b, wk - .30, None, "links")
        if Q: R = lerp(175, 235, ss(b, b + .5, t)); po = h("Polarlichter"); welt(Q, "ganymede", 540, 740, R, "happy", glow=(120, 190, 255)); (t < po) and Q.magnetfeld(540, 740, R, a=.7 * (1 - ss(po - .3, po, t))); t > po - .3 and oval(Q, 540, 740, R, 3 * sn(t * 2.2), ss(po - .3, po + .15, t)); Q.word("POLARLICHTER", 540, 300, 134, po - .12, None, "gruen", .012, "pop")
        Q = P.teil(wk - .30, ve - .05, "rechts", "oben")
        if Q:      # erwartet: 6 Grad, gemessen: 2 Grad (vierfach vergroessert gezeichnet)
            w_ = sn((t - wk) * 4.2)
            for x, amp, nm, zahl, fb, t0 in ((262, 12, "ohne Ozean", "6 Grad", "grau", wk - .22), (818, 4, "gemessen", "2 Grad", "gruen", wk - .10)):
                q = back((t - t0) / .4) if t > t0 else 0; R = 165 * q; welt(Q, "ganymede", x, 720, R); q > .6 and (oval(Q, x, 720, R, amp * w_, .55 if amp > 5 else 1.), zeiger(Q, x, 720, 252, amp, w_)); Q.tag(nm, x, 975, 48, fb, t0 + .1); Q.word(zahl, x, 1080, 80, t0 + .2, None, "cream" if amp > 5 else "gold", 0, "pop")
            Q.word("KAUM WACKELN", 540, 300, 128, h("kaum") - .1, None, "cream", .012, "pop"); Q.label("So stark wackeln die Polarlichter", 540, 412, 46, (190, 255, 215), wk - .1)
        Q = P.teil(ve - .05, None, "unten")
        if Q: oz = h("Ozean"); e = ss(im - .15, im + .25, t); r_ = 262 + 12 * sn(t * 2); (e < .5) and welt(Q, "ganymede", 540, 730, r_ * .94, "wow"); Q.p("schnitt_ganymed", 540, 730, 2 * r_ * .94 / (760 / 1.1) * 1.0, None, a=e) if e >= .02 else None; Q.word("VERRATEN!", 540, 300, 150, ve - .02, im - .1, "cream", .015, "pop"); Q.word("OZEAN IM EIS", 540, 300, 138, h("steckt") - .05, None, "blau", .012, "pop"); Q.burst(540, 700, im + .05, 34, "ice", 560, 1., 15); Q.pfeil(905, 985, 625, 822, 15, (255, 190, 70), 1., oz - .35); Q.tag("Ozean", 905, 1030, 56, "blau", oz - .25)
        oxi()

    # ================================================================ 4 EUROPA: vorbei an Jupiter, Schnitt, Tauchgang
    def europa(P, t, oxi):
        h = Z["europa"]; eu = h("Europa"); ri = h("riesiger") - .10; oz = h("Ozean"); ox = h[1] - .25
        Q = P.teil(h.a, ri, None, "zoom")
        if Q:
            e = ss(eu - .75, eu + .05, t); s0 = h.a; Q.planet("jupiter", lerp(620, 1010, e), lerp(610, 600, e), lerp(330, 190, e), lon=t * 16, sun=SUN, glow=(255, 190, 130)); x, y, R = lerp(230, 540, e), lerp(850, 750, e), lerp(62, 235, e); c = ss(eu + .22, eu + .42, t); c < .98 and welt(Q, "europa", x, y, R, "happy", glow=(150, 200, 255)); c > .02 and Q.p("schnitt_eismond", x, y, 2 * R / (760 / 1.1), None, a=c); Q.word("EUROPA", 540, 300, 190, eu - .06, None, "eis", .025, "pop"); Q.tag("Jupiter", 560, 1010, 50, "orange", h("Jupitermonds") - .1, eu - .3); Q.p("eiswuerfel", 830, 800, .55, h("Eis") - .1, eu - .4, rot=12 * sn(t * 3), inn="drop"); Q.burst(x, y, eu + .28, 26, "ice", 480, .9, 16)
        if t > ri - .3:
            k = 1 - eout((t - ri + .3) / .5, 3); D = lambda v: v + 1500 * k; meer(P, D(560)); P.p("eisdecke", 540, D(470), .80, None, sh=0); P.word("OZEAN", 455, D(830), 190, oz - .10, ox + .05, "cream", .03, "pop"); P.tag("Eis: wohl 15 bis 25 km dick", 540, D(440), 50, "weiss", ri + .15, ox); blasen(P, 240, D(1150), 9, 480, 60, 13); blasen(P, 860, D(1150), 8, 450, 60, 11, 2)
            if t > ox: ba = h("Badehose"); P.p("badeente", 860, D(655) + 10 * sn(t * 2.4), .46, ox + .15, rot=7 * sn(t * 2)); P.p("badehose", 775, 960 + 8 * sn(t * 2.6), .74, ba - .12, rot=8 * sn(t * 4)); P.burst(775, 960, ba, 16, "star", 520, 1., 17, size=.7)
        oxi()

    # ================================================================ 5 WASSER: zwei Kugeln, dann Europa neben dem Mond
    def water(P, t, oxi):
        h = Z["water"]; me = h("mehr"); al = h("Meere"); b = h[1] - .10; kl = h("kleiner"); mo = h("Mond")
        Q = P.teil(h.a, b, None, "links")
        if Q:      # alles Wasser als Kugel; Europas Kugel hat das doppelte Volumen, also 1,26-mal so breit
            r1 = 158; r2 = r1 * 2 ** (1 / 3); sw = prop("wasserkugel")["spr"][0].w * .87
            for n, x, r, nm, t0, R in (("europa", 300, r2, "Europa", h.a + .02, 26), ("earth", 790, r1, "Erde", h("mehr") - .35, 106)):
                e = ss(t0 + .25, t0 + .95, t); q = back((t - t0) / .4) if t > t0 else 0; y0 = 515 if n == "europa" else 490; welt(Q, n, x, y0, R * q * (1 if n == "earth" else 1), "happy" if n == "europa" else ("wow" if t > al else "happy"))
                if e > 0:
                    if e < 1: [Q.p("tropfen", x + 60 * sn(i * 2.1), lerp(y0 + R * .8, 800, (e * 1.6 + i / 8) % 1), .15, None, sh=0) for i in range(8)]
                    Q.p("wasserkugel", x, 1000 - r * e, 2 * r * e / sw, None, rot=3 * sn(t * 2)); Q.halo(x, 1000 - r * e, r * 1.5 * e, (90, 180, 255), .35)
                Q.tag(nm, x, 1060, 58, "blau" if n == "europa" else "gruen", t0 + .2)
            Q.word(">", 562, 850, 200, me - .05, None, "gold", 0, "pop"); Q.word("MEHR WASSER", 540, 300, 140, me - .08, None, "blau", .015, "pop"); Q.tag("rund 2x so viel", 300, 1000 - r2, 44, "dunkel", h("zusammen") - .45); Q.label("alle Meere", 790, 1000 - r1, 44, (255, 255, 255), al)
        Q = P.teil(b, None, "rechts")
        if Q:
            f = 445 / 3475; YB = 985
            for i, (n, d, nm, za, x, t0) in enumerate((("europa", 3122, "Europa", "3120 km", 290, b + .1), ("moon", 3475, "unser Mond", "3475 km", 775, h("Dabei") + .25))):
                k = back((t - t0) / .45, 1.7) if t > t0 else 0; r = d * f / 2 * k; yy = YB - r - 28 * abs(sn((t - t0) * 7)) * math.exp(-max(0, t - t0) * 2.6); welt(Q, n, x, yy, r, "wow" if n == "europa" and t > kl else "happy", (1 if not i else -1, 0), glow=(150, 200, 255) if not i else None); Q.label(nm, x + (32 if i else -18), YB + 52, 50, (255, 244, 226), t0 + .12); Q.label(za, x + (32 if i else -18), YB + 108, 44, (255, 206, 120), t0 + .22)
            Q.word("EUROPA", 540, 300, 160, b + .2, kl - .2, "eis", .02, "pop"); Q.word("KLEINER!", 540, 300, 160, kl - .08, None, "gold", .02, "pop"); t > mo - .1 and Q.trail([(70 + 47 * i, YB - 3122 * f) for i in range(21)], (120, 220, 255), 6, .9 * ss(mo - .1, mo + .1, t))
        oxi()

    # ================================================================ 6 ENCELADUS: das Leck
    SP = ((205, 860), (420, 815), (620, 850), (850, 830))
    def geyser(P, t, oxi):
        h = Z["geyser"]; en = h("Enceladus"); si = h("schiessen"); al = h("All"); b = h[1] - .10; ri = h("Ring"); um = h("um")
        Q = P.teil(h.a, b, None, "oben")
        if Q:
            k = eout((t - si + .10) / .45) if t > si - .1 else 0; vor = .14 * ss(h.a + .6, si - .1, t) * (1 + .5 * sn(t * 30)); Q.planet("saturn", 790, 592, 100, lon=t * 9, lat=12, sun=SUN); Q.p("eisfeld", 540, 1347, 1.10, None, sh=0)
            for i, (x, y) in enumerate(SP): fontaene(Q, x, y, 90 + (i - 1.5) * -7, 760 if i % 2 else 660, max(vor, k * (.94 + .1 * sn(t * 9 + i))), 200, .19, i * 7, 1.3, 1.45); t > si and Q.halo(x, y, 120, (120, 200, 255), .7)
            Q.burst(540, 800, si, 60, "ice", 900, 1.3, 18); Q.word("ENCELADUS", 540, 300, 150, en - .10, si - .12, "eis", .018, "pop"); Q.tag("Südpol von Enceladus", 330, 1085, 48, "dunkel", h.a + .25, si - .1); Q.tag("DAS LECK!", 300, 1085, 66, "orange", si + .12, rot=-5); Q.word("INS ALL!", 540, 300, 176, h("ins") - .06, None, "blau", .025, "pop"); Q.tag("rund 400 Meter pro Sekunde", 560, 432, 46, "dunkel", h("ins") + .35)
        Q = P.teil(b, None, "unten")
        if Q:      # Saturn (R 95), Enceladus zieht bei 3,95 Saturnradien den E-Ring
            R = 116; bn = R * 3.95; ti = .34; cx, cy = 540, 730; a0 = 2.2; u = ss(b + .1, ri + .1, t); w_ = a0 + 2 * pi * 1.06 * u + .6 * (t - b); B = np.zeros((S3.H // 2, S3.W // 2, 3), np.uint8); n = 150; bog = 2 * pi * min(1., u * 1.06)
            def ring(vorn):
                B[:] = 0
                for i in range(n):
                    d = bog * i / n; q = w_ - d; m = (sn(q) > 0) == vorn
                    if not m: continue
                    X, Y, z = Q.xy(cx + bn * cs(q), cy + bn * ti * sn(q)); f = .55 + .45 * math.exp(-d * 1.2); br = 10 + 26 * min(1, d / 2.); cv2.ellipse(B, (int(X * 8), int(Y * 8)), (int(br * 16 * .9), int(br * 16 * .42)), 0, 0, 360, (136 * f, 114 * f, 78 * f), -1, cv2.LINE_AA, 4)
                cv2.add(Q.img, cv2.resize(cv2.GaussianBlur(B, (0, 0), 6), (S3.W, S3.H)), Q.img)
            ex, ey = cx + bn * cs(w_), cy + bn * ti * sn(w_); E = lambda: (fontaene(Q, ex, ey + 8, -90, 120, 1., 40, .2, 3, 1.5, .8, .5), Q.planet("enceladus", ex, ey, 34 * (1 + .15 * sn(w_)), lon=0, sun=SUN), Q.label("Enceladus", cl(ex, 130, 950), ey + lerp(-64, 96, ss(-.12, .12, sn(w_))), 42, (190, 230, 255)))
            ring(False); sn(w_) <= 0 and E(); Q.planet("saturn", cx, cy, R, lon=t * 14, lat=16, sun=SUN, glow=(255, 214, 150)); ring(True); sn(w_) > 0 and E()
            Q.word("EISSPUR", 540, 300, 150, h("Daraus") - .05, h("ganzer") - .2, "eis", .02, "pop"); Q.word("EIN GANZER RING", 540, 300, 118, h("ganzer") - .08, None, "gold", .012, "pop"); Q.tag("der E-Ring", 540, 1040, 58, "blau", ri + .05); Q.label("aus Eis von Enceladus", 540, 1112, 44, (225, 238, 255), um)
        oxi()

    # ================================================================ 7 LEBEN: dunkler Ozean, zwei Sonden, Pruefliste, Haustuer
    def life(P, t, oxi):
        h = Z["life"]; le = h("leben"); z2 = h[1] - .10; pr = h[2] - .10; ox = h[3] - .25
        if t < z2 + .45: meer(P, -900, 1 - ss(z2 - .30, z2 + .45, t), .72)      # Meer blendet weich aus
        Q = P.teil(h.a, z2, None, "oben")
        if Q:
            Q.p("eisdecke", 540, 330, .80, None, sh=0); lx, ly = 270, 905; w_ = lerp(-31, 5, ss(h("etwas") - .30, h("etwas") + .15, t)) + 3.5 * sn((t - h.a) * 2.6); X, Y, z = Q.xy(lx + 60 * cs(math.radians(w_)), ly + 60 * sn(math.radians(w_))); B = np.zeros((S3.H // 4, S3.W // 4, 3), np.uint8); q = [math.radians(w_ + d) for d in (-13, 13)]; cv2.fillPoly(B, [np.int32([(X / 4, Y / 4)] + [((X + 1300 * cs(a)) / 4, (Y + 1300 * sn(a)) / 4) for a in q])], (165, 178, 165), cv2.LINE_AA); B[:max(0, int(Q.xy(0, 480)[1] / 4))] = 0; cv2.add(Q.img, cv2.resize(cv2.GaussianBlur(B, (0, 0), 7), (S3.W, S3.H)), Q.img)
            for i, (n, x, y, s_, t0) in enumerate((("fisch", 760, 600, .42, h("einem")), ("baertierchen", 560, 760, .36, h("Ozean")), ("wal", 800, 930, .56, h("etwas")))):      # nur Schatten: niemand weiss es
                e = ss(t0 - .1, t0 + .3, t); X, Y, z = Q.xy(x + 26 * sn(t * .9 + i * 2), y + 14 * sn(t * 1.6 + i)); sp = prop(n)["spr"]; e > .02 and S3.blit(Q.img, sp[int(t * 30) % len(sp)], X, Y, s_ * z, 0, .92 * e, tint=(.13, .08, .05)); Q.word("?", x + (118, 96, 60)[i] + 26 * sn(t * .9 + i * 2), y + (-8, 74, -128)[i], 120, t0 + .25, None, "gold", 0, "pop", wave=10)
            Q.p("taschenlampe", lx, ly, .52, None, rot=w_, sh=0); blasen(Q, 200, 850, 6, 320, 40, 10); Q.word("LEBEN?", 540, 310, 190, le - .42, None, "gruen", .025, "pop")
        Q = P.teil(z2, pr, "unten", "links")
        if Q:      # beide Sonden noch unterwegs zum Jupiter
            u = ss(z2, pr, t); Q.planet("jupiter", 870, 500, 140, lon=t * 16, sun=SUN, glow=(255, 190, 130)); Q.planet("earth", 150, 1040, 60, lon=t * 20 + 10, lat=40, sun=SUN, glow=(110, 170, 255)); Q.label("Jupiter", 870, 682, 44, (255, 226, 190)); Q.word("SCHON UNTERWEGS", 540, 300, 112, h("schon") - .08, None, "gold", .012, "pop")
            for n, x, y, s_, nm, an, d, t0, fb in (("clipper", 350, 640, .56, "Europa Clipper", "Ankunft 2030", 0, h("Zwei"), "orange"), ("juice", 620, 960, .54, "Juice", "Ankunft 2031", 1, h("Raumsonden") + .05, "blau")):
                if t > t0 - .1: x += 60 * u - 700 * (1 - eout((t - t0 + .1) / .55)); y += -30 * u + 8 * sn(t * 2 + d); Q.trail([(x - 40 * j - 120, y + 20 * j + 50) for j in range(9, -1, -1)], (255, 210, 150), 8, .5); Q.p(n, x, y, s_, None, rot=-14); Q.tag(nm, x + 10, y + 132, 48, fb, t0 + .2); Q.label(an, x + 10, y + 204, 40, (255, 232, 200), t0 + .35)
        Q = P.teil(pr, ox, "rechts", "links")
        if Q:      # Pruefliste: Wasser, Energie, Bausteine
            ju = h("Jupiters"); mm = (("europa", 260, 75, "Europa"), ("ganymede", 540, 126, "Ganymed"), ("callisto", 815, 118, "Kallisto")); u = cl((t - ju + .3) / (ox - .4 - ju + .3)); lx = lerp(230, 830, ss(0, 1, u))
            for i, (n, x, r, nm) in enumerate(mm): k = back((t - pr - .02 - i * .1) / .4) if t > pr + i * .1 else 0; nah = max(0, 1 - abs(lx - x) / 170); welt(Q, n, x, 620, r * k * (1 + .12 * nah), "wow" if nah > .5 else "happy"); Q.label(nm, x, 460, 44, (235, 240, 255), pr + .2 + i * .1)
            Q.p("lupe", lx + 52, 668, .74, h("prüfen") - .1, rot=5 * sn(t * 3), sh=.2); Q.word("TAUGEN SIE?", 540, 290, 140, h("prüfen") - .05, None, "cream", .015, "pop")
            for i, (tx, w0) in enumerate((("Wasser?", h("Jupiters")), ("Energie?", h("Eismonde")), ("Bausteine?", h("dafür")))): Q.tag(tx, (395, 610, 850)[i], 895 + (i % 2) * 92, 52, ("blau", "orange", "gruen")[i], w0 - .05, rot=(-3, 2, -2)[i])
        Q = P.teil(ox, None, "rechts")
        if Q:      # Oxi klingelt beim Eismond
            kl = [h("Hallo") + .02, h("Hallo") + .22, h("jemand"), h("Hause")]; w_ = sum(9 * math.exp(-(t - a) * 9) * sn((t - a) * 46) for a in kl if t > a); Q.planet("jupiter", 200, 470, 110, lon=t * 16, sun=SUN); Q.p("eisfeld", 540, 1347, 1.10, None, sh=0); Q.p("haustuer", 700 + w_ * .8, 1010, 1.02, ox + .05, anchor="foot", inn="drop", rot=w_ * .22)
            for i, a in enumerate(kl[:3]): Q.word("KLOPF", (560, 850, 660)[i], (440, 370, 300)[i], (92, 92, 110)[i], a, a + .75, "cream", .0, "pop")
            Q.word("?", 960, 620, 210, h("Hause") - .1, None, "gold", 0, "pop", wave=14)
        oxi()

    # ================================================================ SCHLUSS: kein Bohrer noetig, der Korken knallt
    def end(P, t, oxi):
        h = Z["end"]; bo = h("bohren"); b = h("Der") - .20; un = h("undicht"); ni = h("nicht"); kn = un + .06
        Q = P.teil(h.a, b, None, "links")
        if Q:
            Q.planet("saturn", 800, 480, 92, lon=t * 9, lat=12, sun=SUN); Q.p("eisfeld", 540, 1347, 1.10, None, sh=0); d = ss(h.a + .5, ni, t); Q.p("eisbohrer", 560 + 3 * sn(t * 60) * (t < ni), 1060 + 22 * d, .86, h.a + .12, anchor="foot", inn="drop", sh=.3); t > h.a + .6 and t < ni and [Q.burst(560, 1040, h.a + .6 + i * .22, 10, "ice", 240, .5, 30 + i) for i in range(8)]
            Q.word("BOHREN?", 540, 300, 170, h.a + .3, ni - .1, "cream", .02, "pop"); Q.p("verbot", 560, 790, 1.18, h("einmal") - .1, rot=4 * sn(t * 4)); [fontaene(Q, x, y, w, 520, ss(ni - .1, ni + .4, t), 130, .19, 7 * j, 1.3, 1.35) for j, (x, y, w) in enumerate(((215, 858, 97), (870, 832, 82)))]; Q.tag("Enceladus", 850, 1110, 50, "dunkel", h("Enceladus") - .1); Q.word("NICHT NÖTIG", 540, 300, 146, h("einmal") - .02, None, "rot", .012, "pop")
        Q = P.teil(b, None, "rechts")
        if Q:
            k = eout((t - kn) / .14) * (1.2 if t < kn + .4 else 1) if t > kn else 0; dru = ss(b, kn, t) * (t < kn); x, y, R = 505 + 10 * sn(t * 44) * dru, 760, 262 * (1 + .05 * dru); px, py = enc(Q, x, y, R, 205, k, 620, 10, "wow", (.6, -1)); f = max(0, t - kn); Q.p("korken", px + 24 + 1100 * f, py - 40 - 1900 * f + 900 * f * f, .56, None, rot=26 + 800 * f + 5 * sn(t * 50) * dru, sh=.25)
            Q.burst(px, py, kn, 50, "ice", 720, 1.2, 20); Q.burst(px, py, kn, 12, "star", 620, 1., 21, size=.7); Q.word("PLOPP!", 760, 300, 130, kn, None, "gold", .01, "pop") if False else None; Q.word("UNDICHT!", 540, 300, 178, un - .02, None, "blau", .02, "pop")
            for i in range(9): u = (t * .8 + i / 9) % 1; k > .5 and bogen(Q, px, py, i, u, min(1, f * 3))
        oxi()

    H, L_, A, G, E, W_, Y, F, N = (Z[k] for k in ("hook", "lakes", "air", "ganymede", "europa", "water", "geyser", "life", "end")); wa = A("Wasser"); by = lambda z: 735 - (z - .20) * 1300 / 4.9 * .66; bx = lambda x: 560 + (x - .12) * 1300 / 4.9 * .66
    return dict(
        mood="playful", counter="FAKT", theme=dict(hook="space", lakes="titan", air="rose", ganymede="deep", europa="cold", water="teal", geyser="space", life="meer", end="space"),
        trans=dict(lakes="zoom", air="left", ganymede="up", europa="right", water="left", geyser="zoom", life="down", end="left"),
        scenes=dict(hook=hook, lakes=lakes, air=air, ganymede=ganymede, europa=europa, water=water, geyser=geyser, life=life, end=end),
        cam=[(0, (0, 0, 1.0))], shake=[(H("undicht") + .3, 14), (H[1] - .28, 18), (Y("schiessen"), 22), (A("Wasser") + .24, 12), (N("undicht") + .06, 24)], blur=[], warp=[(.05, .5)], flash=[],
        oxi=oxi_plan(V, [
            (H.a, "links", "shock", "wow", dict(zu=(600, 520))), (H("undicht") + .15, None, "point", "joy", dict(zu=(640, 540), huepf=True)), (H[1] - .2, None, "shock", "wow", dict(zu=(640, 500))), (H("über"), (100, 1165, .29), "wave", "joy"), (H("Leck") - .1, "links", "think", "think", dict(zu=(560, 760))), (H("kurz"), None, "side", "happy", dict(zu=(560, 1050))),
            (L_.a, "rechts", "up", "wow", dict(zu=(540, 740))), (L_("Seen") - .1, (285, 1088, .34), "wave", "joy", dict(zu=(600, 600))), (L_("aber"), None, "shrug", "think", dict(zu=(540, 640))), (L_("Methan") + .1, None, "shock", "wow", dict(zu=(560, 620))), (L_[1] - .2, (540, 1175, .40), "up", "happy", dict(zu=(300, 700))), (L_("langsam") - .1, None, "side", "wow", dict(zu=(800, 700))), (L_[2] - .25, "gross", "talk", "joy", dict(huepf=True, roll=8)), (L_("gar") - .1, None, "cheer" if False else "fly", "joy", dict(roll=-10, legs="fly")), (L_("nass") + .22, None, "shock", "wow", dict(zu=(540, 300))),
            (A.a, "links", "side", "happy", dict(zu=(540, 730))), (A("dicke"), None, "hold", "wow", dict(zu=(560, 640))), (A("sogar"), (540, 1175, .30), "up", "think", dict(zu=(300, 700))), (A("dichter"), None, "shock", "wow", dict(zu=(860, 900))),
            (A[1] - .62, (bx(-1.32), by(2.13), .24), "hips", "joy", dict(zu=(600, 700))), (wa - .42, (bx(-.68), by(2.30), .24), "fly", "wow", dict(legs="fly", roll=20)), (wa - .02, (bx(-.45), by(-.2), .26), "fly", "wow", dict(roll=120, legs="fly")), (wa + .40, (bx(.25), by(-1.90), .30), "shock", "meh", dict(zu=(560, 500))), (A("Grund") + .3, None, "hug", "sad", dict(zu=(700, 700), tilt=6)),
            (G.a, (960, 1165, .34), "sideL", "happy", dict(zu=(300, 560))), (G("grösste"), None, "cheer" if False else "wave", "joy", dict(zu=(285, 540))), (G("hat") - .1, "links", "think", "think", dict(zu=(540, 740))), (G("Magnetfeld"), None, "shock", "wow", dict(zu=(540, 740), huepf=True)), (G("Polarlichter") - .1, None, "up", "love", dict(zu=(540, 560))), (G("Die") - .25, (540, 1175, .40), "think", "think", dict(zu=(800, 700), roll=0)), (G("kaum"), None, "shrug", "meh", dict(zu=(800, 700))), (G("verrät"), "links", "point", "wow", dict(zu=(540, 700))), (G("Ozean"), None, "thumbs", "joy", dict(zu=(700, 850))),
            (E.a, "rechts", "pointL", "happy", dict(zu=(300, 800))), (E("Europa"), None, "sideL", "wow", dict(zu=(540, 740))), (E("Ozean"), None, "shock", "joy", dict(zu=(540, 800), huepf=True)), (E[1] - .25, (330, 1185, .80), "talk", "joy", dict(huepf=True)), (E("Badehose"), None, "hold", "love", dict(zu=(775, 960))),
            (W_.a, (545, 1175, .36), "sideL", "happy", dict(zu=(300, 800))), (W_("mehr"), None, "up", "wow", dict(zu=(300, 800))), (W_("Meere"), None, "side", "wow", dict(zu=(790, 800))), (W_[1] - .1, (532, 1175, .36), "shrug", "think", dict(zu=(300, 780))), (W_("Mond") - .1, None, "point", "joy", dict(zu=(775, 760))),
            (Y.a, "rechts", "think", "think", dict(zu=(500, 800))), (Y("schiessen") - .05, None, "shock", "wow", dict(zu=(500, 600), huepf=True)), (Y("ins"), None, "up", "joy", dict(zu=(560, 300))), (Y[1] - .1, "klein_links", "point", "happy", dict(zu=(540, 730))), (Y("Ring"), None, "up", "love", dict(zu=(560, 640))),
            (F.a, (150, 1165, .46), "hold", "think", dict(zu=(700, 700))), (F("leben"), None, "shock", "wow", dict(zu=(760, 700))), (F[1] - .1, "klein_rechts", "salute", "happy", dict(zu=(560, 760))), (F("unterwegs"), None, "up", "joy", dict(zu=(700, 520))), (F[2] - .1, "links", "think", "think", dict(zu=(560, 640))), (F("dafür"), None, "shrug", "happy", dict(zu=(700, 640))), (F[3] - .25, (300, 1185, .80), "talk", "joy", dict(zu=(700, 700), huepf=True)), (F("jemand") - .1, None, "point", "wow", dict(zu=(700, 640))),
            (N.a, "links", "hips", "happy", dict(zu=(560, 800))), (N("einmal"), None, "shrug", "joy", dict(zu=(560, 780))), (N("Der") - .15, None, "point", "wow", dict(zu=(600, 560))), (N("undicht") + .1, None, "shock", "joy", dict(zu=(640, 500), huepf=True))],
            hops=[], spins=[(L_("gar") - .05, .8), (T - .9, .8)], start="da"),
        sfx=ton("eismonde-3d", dazu=[(.02, "whoosh", .30), (.10, "water", .25)] if False else [(.02, "whoosh", .30)]))
