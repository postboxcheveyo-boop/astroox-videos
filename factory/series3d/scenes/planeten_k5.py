"""planeten-k5 «Titan» + «Der Gewinner» (2.1.2027): Kameraflug ueber Saturns Ringe zu Titan, Monde ohne Luft, Landung in den Duenen, Taucher in 5 m Tiefe mit derselben Druckuhr, fester Boden,
Flug mit Fluegeln ueber Titans Seen, Maske und Heizanzug fliegen herbei, Rueckwaerts-Reise an allen Planeten vorbei zur verhuellten Venus; Sturz durch die Wolken, der oben stehen bleibt, Liegestuhl aus k1,
Schnitt: oben 27 Grad, unten Hoelle; du faellst, schwere CO2-Teilchen, Oxis Ballon, Wippe mit gleich vielen Teilchen, Luft steigt wie Helium, Ballon 8 m neben dem Haus, Atemluft durch den Schlauch.
Zum Wiederverwenden: titan_land(), venus_land() (echte Kamerafluege aus landschaft.py), last() Riesenballon mit Schaukel im echten Massstab, schlauchweg(), vorbei() Planeten rasen an der Kamera vorbei."""
import math, cv2, numpy as np, bausteine, ablaeufe, planeten_teile as PT, landschaft as LS
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, blit, Spr, Pen
from planeten_k2 import verlauf, land, tp, fall, druckuhr, sand, wuerfel, staub, schieb, TF, venus_himmel, venus_boden
from planeten_k1 import nebel_, flirren, nachhall as _nachhall, schlauch
from lichtreise_k2 import flug as ringflug
from venus_landung import rauch, flamme, hoehe
sn, cs, pi = math.sin, math.cos, math.pi
_c = {}
S3.GL_FARBE["tiefblau"] = (.10, .36, .92)      # kraeftiges Blau fuer helle Wolken
TD = (222, 142, 78)      # Titans Dunst
VD = (255, 216, 164)     # Venus-Dunst

def nachhall(P):
    """alter Untertitel blendet aus, aber nur solange noch kein neuer dasteht"""
    any(c["t0"] <= P.t < c["t1"] for c in P.st.cap) or _nachhall(P)
# ------------------------------------------------ Landschaften
def _hz(pitch): return round(.5 + math.tan(math.radians(pitch)) / (2 * math.tan(math.radians(23))), 2)
def titan_land(Q, pos, yaw, pitch, roll=0.):
    h = cl(_hz(pitch), .06, .96); verlauf(Q, [(0, (64, 34, 42)), (h * .55, (136, 78, 56)), (h, TD), (1, TD)]); LS.duenen(Q, pos, yaw, pitch, 46, Q.t, roll=roll)
def venus_land(Q, pos, yaw, pitch, k=1., sonne_=1.):
    h = cl(_hz(pitch), .03, .97); verlauf(Q, [(0, (214, 160, 150)), (h * .5, (244, 190, 150)), (h, VD), (1, VD)]); x, y, z = LS.punkt(pos, yaw, pitch, 46, [pos[i] + 90 * v for i, v in enumerate(LS.sonne(26, 15))])
    if z > 0 and sonne_: Q.halo(x, y, 1000, (255, 190, 150), .45 * sonne_); Q.halo(x, y, 330, (255, 236, 214), .8 * sonne_)
    LS.wolken(Q, pos, yaw, pitch, 46, Q.t, so=(26, 15), k=k)
def vorn(Q, pos, yaw, pitch, bis): LS.wolken(Q, pos, yaw, pitch, 46, Q.t, so=(26, 15), bis=bis)      # Wolken vor einem Ding

# ------------------------------------------------ Dinge
def titan_(P, x, y, R, lon=0.):
    """Titan: matte orange Dunstkugel mit blaeulichem Rand (nicht wie eine Sonne)"""
    X, Y, z = P.xy(x, y); R *= z
    if R < 2 or abs(X - S3.W / 2) > S3.W / 2 + R * 1.3: return
    halo = S3.halo; halo(P.img, X, Y, R * 1.45, (150, 130, 255), .75); q = S3.planet_img("titan", R, lon, 6, (-44, 18)); blit(P.img, q, X, Y, R / q.R, tint=(.95, .80, .93))
def heizung(P, x, y, s, gl=1., rot=0., a=1., dunkel=False):
    """untere Haelfte der Solarheizung: der Heizofen allein"""
    q = prop("solarheizung"); i = int(cl(gl) * 12)
    if ("hz", i) not in _c: m = q["spr"][min(i, q["n"] - 1)].m[0]; n = int(m.shape[0] * .47); _c["hz", i] = Spr(m[n:].copy(), True)
    sp = _c["hz", i]; X, Y, z = P.xy(x, y); dunkel or blit(P.img, sp.shadow(), X + 14 * s, Y + 24 * s, s * z * 4, rot, .4 * a); blit(P.img, sp, X, Y, s * z, rot, a, tint=(.05, .05, .10) if dunkel else (1, 1, 1))
def umriss(P, x, y, r, t0, t1=None, farbe=(130, 200, 255)):
    """gestrichelter Kreis: hier fehlt etwas"""
    k = bausteine._inout(P.t, t0, t1)
    if k < .03: return
    X, Y, z = P.xy(x, y); L = P.img.copy(); cv2.circle(L, (int(X), int(Y)), int(r * k * z), (40, 24, 34), -1, cv2.LINE_AA); cv2.addWeighted(L, .55, P.img, .45, 0, P.img)
    for a in range(0, 360, 20): cv2.ellipse(P.img, (int(X), int(Y)), (int(r * k * z), int(r * k * z)), 0, a + P.t * 18, a + 11 + P.t * 18, farbe[::-1], 7, cv2.LINE_AA)
def du(P, name, x, fuss, s, t0=None, tint=(1, 1, 1), rot=0., a=1., h=0., frame=None, flip=False, sx=1., sy_=None, sh=.4):
    """«du» steht mit den Fuessen auf y = fuss (293 px je Einheit, wie fig() in k1)"""
    q = prop(name); sp = q["spr"][int(P.t * 30) % q["n"] if frame is None else int(frame) % q["n"]]; X, Y, z = P.xy(x, fuss - (.37 + 1.24) * 293 * s - h)
    if sh: blit(P.img, sp.shadow(), X + 18 * s * z, Y + 30 * s * z, s * z * 4, rot, sh * a)
    blit(P.img, sp, X, Y, s * z, rot, a, sx=-sx if flip else sx, tint=tint)
def hoehe_r(P, km, a):
    S3.OX += 330
    try: hoehe(P, km, a)
    finally: S3.OX -= 330
def blauer(P, x, y, s, rot):
    """derselbe Luftballon in Blau (Helium)"""
    if "blau" not in _c: _c["blau"] = Spr(prop("luftballon")["spr"][0].m[0][..., [2, 1, 0, 3]].copy(), True)
    X, Y, z = P.xy(x, y); blit(P.img, _c["blau"].shadow(), X + 14, Y + 26, s * z * 4, rot, .25); blit(P.img, _c["blau"], X, Y, s * z, rot, tint=(1.0, 1.25, 1.1))
def oxi_hand(P):
    """Bildpunkt von Oxis rechter Hand (aus der fertigen Animation)"""
    x, y, s = PT._oxi_ort(P); X, Y, z = P.fixed.xy(x, y, .35); O = P.st.oxi or {}; d = O.get(str(min(P.st.N - 1, int(P.t * S3.FPS))))
    if d is None: return X + 200 * s, Y - 560 * s
    q = s * z * 900 / O.get("h", 900); return X + (d["hand"][0] - d["foot"][0]) * q, Y + (d["hand"][1] - d["foot"][1]) * q
def wurf(u, a, b, hoch): return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - 4 * hoch * u * (1 - u)
def karte(P, x, y, nr, txt, t0, t1=None, ok=None, w=520, gut=None):
    """Problem-Karte mit Nummer; ok = Zeit, ab der sie gruen wird und einen Haken bekommt"""
    k = bausteine._inout(P.t, t0, t1)
    if k < .02: return
    g = ok is not None and P.t > ok; txt = gut if g and gut else txt; key = ("ka", nr, txt, g, w)
    if key not in _c:
        from PIL import Image, ImageDraw; q = 2; h = 128; im = Image.new("RGBA", ((w + 20) * q, (h + 24) * q)); d = ImageDraw.Draw(im); hell, dk = ((64, 196, 104), (20, 96, 52)) if g else ((238, 72, 62), (122, 20, 28)); R = lambda b, r, f: d.rounded_rectangle([v * q for v in b], r * q, fill=f)
        R((6, 14, w + 6, h + 14), 40, dk + (255,)); R((6, 6, w + 6, h + 6), 40, hell + (255,)); R((14, 11, w - 2, h * .5), 30, tuple(min(255, v + 26) for v in hell) + (255,)); d.ellipse([22 * q, 20 * q, 122 * q, 120 * q], fill=(255, 250, 240, 255)); d.text((72 * q, 71 * q), str(nr), font=S3.F(66 * q), anchor="mm", fill=dk + (255,)); fs = 62
        while S3.F(fs * q).getlength(txt) / q > w - 170: fs -= 1
        d.text((142 * q, 71 * q), txt, font=S3.F(fs * q), anchor="lm", fill=(255, 255, 255, 255)); _c[key] = Spr(np.array(im)[..., [2, 1, 0, 3]].copy())
    sp = _c[key]; e = P.t - (ok if g else t0); wk = (4 * math.exp(-e * 6) * sn(e * 26)) if e > 0 else 0; s = k * (1 + (.12 * math.exp(-e * 7) if g else 0)); X, Y, z = P.xy(x, y); blit(P.img, sp.shadow(), X + 10, Y + 18, s * z * 2, wk, .45); blit(P.img, sp, X, Y, s * z / 2, wk)
    if g: P.p("haken", x + w / 2 + 28, y - 30, .34, ok + .04, t1, frame=0); P.burst(x + w / 2 + 28, y - 30, ok, 14, "star", 260, .7, nr, size=.5)
def teil_(P, name, x, y, s, rot=0., a=1., ph=0., tint=(1, 1, 1), sh=.3): q = prop(name); sp = q["spr"][int(P.t * 30 + ph * 60) % q["n"]]; X, Y, z = P.xy(x, y); sh and blit(P.img, sp.shadow(), X + 10 * s, Y + 20 * s, s * z * 4, rot, sh * a); blit(P.img, sp, X, Y, s * z, rot, a, tint=tint)
def schwarm(P, name, k, n=26, s=.18, v=(0, 60), seed=3, a=1., loch=None, tint=(1, 1, 1)):
    """viele Teilchen treiben durchs Bild; k = Anteil sichtbar; loch = (x, y, r): dort weichen sie aus"""
    r = np.random.default_rng(seed)
    for i in range(n):
        x0, y0, q, ph = r.uniform(-500, 1580), r.uniform(0, 1300), r.uniform(.6, 1.35), r.random(); u = cl((k * (n + 4) - i) / 4)
        if u <= 0: continue
        x = (x0 + 500 + P.t * v[0] * q) % 2100 - 510 + 34 * sn(P.t * 1.1 * q + i); y = (y0 + P.t * v[1] * q) % 1300 + 180
        if loch: dx, dy = x - loch[0], y - loch[1]; d = math.hypot(dx, dy) + 1e-6; z = max(0, loch[2] + 60 - d); x += dx / d * z; y += dy / d * z
        teil_(P, name, x, y, s * q * back(u), 14 * sn(P.t * 1.3 + i * 2), a, ph, tint)
# ------------------------------------------------ Riesenballon im echten Massstab: Huelle 8,5 m, Mensch 1,8 m
SU = 289.8; HW = [(0, .72), (.13, .44), (.34, .38), (.62, .50), (.88, .84), (.94, 1.25), (.84, 1.75), (.60, 2.30), (.30, 2.74), (.05, 3.06)]      # Schlauch in Einheiten der Schaukel: Maske bis Ring
def masse(x, y, R): s = R / 633.4; s2 = 1.8 * R / 4.25 / 737; yr = y + 1093 * s; return s, s2, yr, yr + 623 * s2
def schlauchweg(x, y, R):
    """Punkte vom Inneren des Ballons bis zur Maske"""
    s, s2, yr, ys = masse(x, y, R); oben = [(x, y + .55 * R), (x, y + 1.0 * R), (x + 4 * s, y + 1.22 * R), (x + 6 * s, yr - 8 * s)]; return oben + [(x + a * SU * s2, ys - (b - .95) * SU * s2) for a, b in HW[::-1]]
def auf_weg(pts, u):
    p = np.array(pts, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; q = cl(u) * d[-1]; return float(np.interp(q, d, p[:, 0])), float(np.interp(q, d, p[:, 1]))
def last(P, x, y, R, offen=0., mensch=1., sw=0., innen=0):
    """Ballon mit Seilnetz (offen = aufgeschnitten, 0..1 Ueberblendung), darunter «du» auf der Schaukel"""
    s, s2, yr, ys = masse(x, y, R); X, Y, z = P.xy(x, y + 221 * s); A, B = P.xy(x + 2 * s, y + 1.15 * R), P.xy(x + 5 * s, yr)
    if mensch > .02: cv2.line(P.img, (int(A[0] * 8), int(A[1] * 8)), (int(B[0] * 8), int(B[1] * 8)), (255, 160, 46), max(2, int(30 * s)), cv2.LINE_AA, 3)
    for nm, a in (("riesenballon", 1.), ("riesenballon_offen", offen)):
        if a > .01 and (nm != "riesenballon" or offen < .99): blit(P.img, prop(nm)["spr"][0], X, Y, s * z, 0, a)
    if offen > .05 and innen:
        r = np.random.default_rng(4)
        for i in range(innen): w, q, v = r.uniform(0, 6.28), r.uniform(.05, 1) ** .5, r.uniform(.5, 1.2); px = x + (cs(w + P.t * .35 * v) * q * 1.18) * R / 2; py = y + (sn(w * 1.3 + P.t * .42 * v) * q * 1.16) * R / 2; teil_(P, "teil_luft", px, py, R * .00040 * r.uniform(.8, 1.2), 20 * sn(P.t * 1.4 + i), offen, r.random(), sh=.18)
    if mensch > .02: q = prop("du_schaukel"); sp = q["spr"][int(P.t * 30) % q["n"]]; X, Y, z = P.xy(x, yr); blit(P.img, sp, X, Y, s2 * z * mensch, sw, 1., None, sp.h / 2 - 623)
def vorbei(P, t0, name, dauer, off, r, lon=0.):
    """Planet kommt aus der Ferne und rast an der Kamera vorbei"""
    u = (P.t - t0) / dauer
    if not 0 < u < 1: return None
    d = 4.2 * (1 - u) ** 1.25 + .13; x, y, R = 640 + off[0] / d, 700 + off[1] / d, r / d
    if abs(x - 540) - R * 1.2 > 1100: return None
    return d, name, x, y, R, lon
MONDE = [("ganymede", -250, 610, 96), ("callisto", -60, 905, 84), ("io", 205, 560, 70), ("moon", 1085, 905, 66), ("europa", 1330, 610, 60)]

def direct(V):
    Z = worte(V); T = V.dur; TI, FL, WO, BA = Z["titan"], Z["flug"], Z["wolken"], Z["ballon"]
    # ================================================= Titan
    krei, sat, und_, kein, mond, dicke, huelle = TI("kreist"), TI("Saturn"), TI("Und"), TI("kein"), TI("Mond"), TI("dicke"), TI("Lufthülle"); A1, A2 = kein - .30, TI[1] - .15
    drk, bod, andert, uns, spuer, fuenf, tief = TI("Druck"), TI("Boden"), TI("anderthalbmal"), TI("uns"), TI("spürst"), TI("5"), TI("Wassertiefe"); A3 = TI[2] - .22
    stehst, fest, bod2, drk2, stimmt, ohne, anz = TI("stehst"), TI("festem"), TI("Boden", 2), TI("Druck", 2), TI("stimmt"), TI("ohne"), TI("Druckanzug"); weg = anz + .38
    PIT = -5.
    def titan(P, t, oxi):
        Q = P if t < A1 else None
        if Q:      # Flug ueber die Ringe, Titan zieht vorn vorbei
            k = ss(-.2, A1 + .3, t); w = math.radians(lerp(-62, -96, k)); r = lerp(4.3, 2.55, k); ringflug(Q, "saturn", (r * cs(w), r * sn(w), lerp(1.05, .34, k)), (.15, .9 * k, lerp(.0, .12, k)), 44, lerp(-9, -3, k), (-44, 16), 1 - ss(A1 - .45, A1 - .02, t), 1.1); zz = ss(A1 - .55, A1, t)
            x, y, R = lerp(1560, 905, eout((t - .25) / 2.9, 2)), lerp(640, 720, k), lerp(70, 300, k ** 1.6); x, y, R = lerp(x, 560, zz), lerp(y, 720, zz), lerp(R, 205, zz); titan_(Q, x, y, R, -40 + 12 * t); Q.eyes(x, y, R, "wow" if t < und_ else "happy", t, (-.7, .1), ss(.8, 1.2, t)); Q.word("TITAN", 900, 405, 215, TI("Titan") - .08, A1 - .45, "gold", .045)
        Q = P.teil(A1, A2, None, "unten")
        if Q:      # Monde ohne Luft; Titan bekommt seine dicke Huelle
            hk = ss(dicke - .1, huelle + .55, t); x, y, R = 560, 720, 205
            for i, (n, mx, my, r) in enumerate(MONDE): f = max(0, t - mond - .16 - .07 * i); px, py = mx + (mx - x) * .9 * f * f, my + 2400 * f * f * .55; q = 1 - .35 * ss(mond - .1, mond + .15, t); Q.planet(n, px, py, r * back((t - A1 - .05 * i) / .4, 1.3), lon=t * 14 + i * 60, sun=(-44, 18)); t > mond - .2 + .05 * i and Q.p("kreuz", px + r * .5, py - r * .5, .26, mond - .2 + .05 * i, frame=0)
            for i, (q, a) in enumerate(((1.62, .30), (1.44, .42), (1.27, .55))):      # drei Schichten Dunst
                rr = R * (1 + (q - 1) * back((t - dicke + .05 - .14 * (2 - i)) / .55, 1.6)) if t > dicke - .05 + .14 * (2 - i) else 0
                if rr > R: X, Y, z = Q.xy(x, y); L = P.img.copy(); cv2.circle(L, (int(X * 8), int(Y * 8)), int(rr * z * 8), ((70, 130, 210), (80, 150, 236), (96, 176, 255))[i], -1, cv2.LINE_AA, 3); cv2.addWeighted(L, a, P.img, 1 - a, 0, P.img); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(rr * z * 8), (150, 214, 255), 3, cv2.LINE_AA, 3)
            Q.halo(x, y, 640, (255, 150, 60), .55 * hk); titan_(Q, x, y, R, 20 + 12 * t); Q.eyes(x, y, R, "happy" if t > mond else "wow", t, (0, .1)); Q.word("KEIN ANDERER MOND", 560, 385, 130, kein - .05, dicke - .3, "cream", .016, "pop", maxw=1200); Q.word("DICKE LUFT", 560, 385, 170, dicke - .1, None, "gold", .03, "pop", maxw=900)
            r = np.random.default_rng(3)
            for i in range(int(46 * hk)): w, q = r.uniform(0, 6.28) + t * r.uniform(.2, .6), r.uniform(1.10, 1.55); X, Y, z = Q.xy(x + R * q * cs(w), y + R * q * sn(w)); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(r.uniform(4, 9) * 8), (200, 236, 255), -1, cv2.LINE_AA, 3)
        if t > A2 - .3:      # ab hier Titans Boden: eine einzige Kamerafahrt (Landung, dann langsam naeher)
            Q = P.teil(A2, None, "oben")
            if Q:
                e = eout((t - A2 + .1) / 1.35, 3); g = t - A2; pos = (2.2 + .05 * g, -2.4 + 3.4 * e + .10 * g, lerp(5.2, 1.18, e)); pit = lerp(-26, PIT, e); titan_land(Q, pos, 0, pit); u = ss(A3 - .25, A3 + .25, t); auf = t > A2 + .9
                if u < 1:      # gleiche Druckuhr: Titans Boden und 5 m Wassertiefe
                    o = -2300 * ein(u, 2); fl = fall(t, A2 + .62); Q1 = Pen(Q.st, Q.img, t, (Q.cam[0] - o, *Q.cam[1:])); Q1.fixed = Q.fixed
                    vt = .97 * math.log(1 + .47 * ss(drk, andert + .45, t)) / math.log(90.5); z5 = 4.7 * ss(spuer, fuenf + .35, t); vw = .97 * math.log(1 + z5 / 10) / math.log(90.5)
                    if fl is not None: druckuhr(Q1, 330, 815 - fl, .60, vt + .006 * sn(t * 23)); staub(Q1, 330, 1120, A2 + .92, (.34, .52, .86), 10, .7, 260)
                    Q1.count(f"{1 + .5 * ss(andert - .25, andert + .4, t):.1f}x".replace(".", ","), 330, 400, 190, andert - .25, None, "gold"); Q1.tag("so stark wie bei uns", 330, 538, 46, "dunkel", uns - .55); Q1.tag("Titan, am Boden", 330, 1135, 46, "orange", drk - .05)
                    d = fall(t, spuer - .18, 1300)
                    if d is not None:      # Becken faellt in den Sand
                        S = .66; px, py = 1050, 800 - d; k5 = 265.3 * S; q = lambda a, b: (px + (a - .12) * k5, py - (b - .20) * k5 * .995); tp(Q1, "sprungbecken", px, py, S, sh=.4); (xa, ya), (xb, yb) = q(-1.45, .36), q(1.85, -1.93)
                        X0, Y0, _ = Q1.xy(xa, ya); X1, Y1, _ = Q1.xy(xb, yb); a, b, c_, f = int(cl(X0, 0, S3.W)), int(cl(X1, 0, S3.W)), int(cl(Y0, 0, S3.H)), int(cl(Y1, 0, S3.H))
                        if b > a and f > c_: W_ = P.img[c_:f, a:b].astype(np.float32); m = np.linspace(.30, .52, f - c_)[:, None, None]; P.img[c_:f, a:b] = (W_ * (1 - m) + np.array((214, 138, 40), np.float32) * m).astype(np.uint8); pts = [(x, Y0 + 5 * sn(x * .03 + t * 4)) for x in np.linspace(X0, X1, 40)]; cv2.polylines(P.img, [np.int32(pts)], False, (255, 246, 220), 8, cv2.LINE_AA)
                        ty = lerp(ya + 40, yb - 82, cl(z5 / 4.7)); tx = px + 20 + 20 * sn(t * 1.2); tp(Q1, "du_taucht", tx, ty, .235, rot=4 * sn(t * 1.6), sh=.3); r = np.random.default_rng(5)
                        for i in range(9): w = (t * .8 + i / 9) % 1; X, Y, z = Q1.xy(tx + 26 + 16 * sn(i * 4 + w * 7), ty - 50 - (ty - 60 - ya) * w); Y > Y0 and cv2.circle(P.img, (int(X * 8), int(Y * 8)), int((4 + 5 * w) * 8), (255, 240, 210), 2, cv2.LINE_AA, 3)
                        e_ = t - spuer - .12      # es spritzt, Licht tanzt im Wasser
                        if 0 < e_ < 1.3:
                            r = np.random.default_rng(8)
                            for i in range(46): v, h_ = r.uniform(-420, 420), r.uniform(500, 1150); X, Y, z = Q1.xy(px + r.uniform(-220, 260) + v * e_, ya - h_ * e_ + 1150 * e_ * e_); Y < Y0 + 30 and cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(r.uniform(5, 13) * 8), (255, 226, 170), -1, cv2.LINE_AA, 3)
                        if b > a and f > c_:
                            L = np.zeros((f - c_, b - a, 3), np.uint8)
                            for i in range(6): u_ = (i + .5) / 6 * (b - a) + 46 * sn(t * 1.6 + i * 1.7); cv2.fillPoly(L, [np.int32([(u_, 0), (u_ + 34 + 16 * sn(t * 2.3 + i), 0), (u_ - 40, f - c_), (u_ - 120, f - c_)])], (70, 58, 34), cv2.LINE_AA)
                            P.img[c_:f, a:b] = cv2.add(P.img[c_:f, a:b], cv2.GaussianBlur(L, (0, 0), 6))
                        for i in range(6): X, Y, z = Q1.xy(*q(1.70, .36 - 2.29 * i / 5)); cv2.line(P.img, (int(X) - 26, int(Y)), (int(X) + 6, int(Y)), (255, 255, 255), 5, cv2.LINE_AA); i in (0, 5) and Q1.label(f"{i} m", q(1.70, 0)[0] - 74, q(0, .36 - 2.29 * i / 5)[1] - 22 * (i == 5) - 10, 34, t0=spuer + .3)
                        staub(Q1, px, 1120, spuer + .12, (.34, .52, .86), 14, 1., 420); druckuhr(Q1, px + 20, 620 - d * 0 - 0, .001, 0) if 0 else None; druckuhr(Q1, 1372, 545, .30, vw + .006 * sn(t * 23), spuer + .25); Q1.tag("5 m unter Wasser", 1060, 575, 42, "blau", fuenf - .05); Q1.tag("gleich viel Druck", 1060, 480, 46, "weiss", tief + .15)
                if u > 0:      # fester Boden
                    o = 2300 * (1 - eout(u, 2)); Q2 = Pen(Q.st, Q.img, t, (Q.cam[0] - o, *Q.cam[1:])); Q2.fixed = Q.fixed; h = fall(t, stehst - .62, 1000, .26); x = 540; lf = stehst - .36
                    Q2.word("FESTER BODEN", 560, 385, 165, fest - .05, drk2 - .2, "cream", .02, "pop", maxw=1100); Q2.word("DRUCK STIMMT", 560, 385, 165, drk2 - .05, ohne - .62, "gruen", .02, "pop", maxw=1100); Q2.word("OHNE DRUCKANZUG", 560, 385, 150, ohne - .05, TI.z - .42, "gold", .018, "pop", maxw=1250)
                    f = max(0, t - weg); ax, ay = 1130 + 230 * f * sn(f * 9) + 120 * f, 820 - 620 * f ** 1.25 - 60 * sn(f * 11) * f; gr = .70 * (1 - .55 * cl(f / 1.1)); a1 = fall(t, ohne - .42)
                    if a1 is not None and ay > -400:
                        f > 0 and Q2.trail([(1130 + 230 * g_ * sn(g_ * 9) + 120 * g_, 900 - 620 * g_ ** 1.25 - 60 * sn(g_ * 11) * g_) for g_ in np.linspace(max(0, f - .45), f, 12)], (255, 255, 255), 20, .55); tp(Q2, "druckanzug", ax, ay - a1, gr * (1 + .02 * sn(t * 5)), rot=0 if f <= 0 else 420 * f + 30 * sn(f * 20), frame=int(t * 20)); rauch(Q2, 1130, 960, weg, 10, (.9, .95, 1.), .7, 1., 4, 160, 160); f <= 0 and staub(Q2, 1130, 1090, ohne - .12, (.34, .52, .86), 8, .6, 220)
                    f <= 0 and Q2.p("kreuz", 1130, 800, .95, anz + .02, frame=0)
                    druckuhr(Q2, 125, 850, .40, .08 + .01 * sn(t * 9), drk2 - .35, TI.z - .32); Q2.p("haken", 225, 720, .32, stimmt, TI.z - .32, frame=0)
                    if h is not None: du(Q2, "du_shock" if t < lf + .45 else "du_idle", x, 1165, .74, h=h, tint=(.96, .96, 1.06)); staub(Q2, x, 1140, lf, (.34, .52, .86), 16, .9, 330)
                    Q2.p("haken", 690, 1105, .32, bod2, TI.z - .32, frame=0)
                flirren(Q, .5 * e, (255, 200, 130), 50, (90, 20), 4, gr=.8)
        PT.ballon(P, 1); oxi(); nachhall(P)

    # ================================================= Fliegen, Maske, Heizung
    leicht, flue, losf, koenn, eig, kraft = FL("leicht"), FL("Flügeln"), FL("losfliegen"), FL("könntest"), FL("eigenen"), FL("Kraft"); B1 = FL[1] - .16; zwei, fehl, sauer, hei, drau, minus, grad = FL("Zwei"), FL("fehlen"), FL("Sauerstoff"), FL("Heizung"), FL("Draussen"), FL("179") if 0 else FL("-179"), FL("Grad"); STOP = fehl + .10; B2 = FL[2] - .14
    maske, gehz, anzu, spaz, aber, nur, sein, bal = FL("Atemmaske"), FL("geheizten"), FL("Anzug"), FL("spazieren"), FL("Aber"), FL("nur"), FL("seinen"), FL("Ballon"); B3 = aber - .02; B4 = FL[3] - .16; ort_, ja, wir, dort = FL("Ort"), FL("Ja"), FL("wir"), FL("dort"); ab = flue + .25
    def fpos(t): u = max(0, t - ab); v = 2.6 * (u - (1 - math.exp(-u * 1.6)) / 1.6); q0 = min(t, ab) - FL.a; return (2.2 + .05 * (FL.a - A2 + q0) + 1.9 * sn(u * .5), 1.0 + .10 * (FL.a - A2 + q0) + v, 1.18 + .95 * ss(0, 1.6, u) + .25 * sn(u * 1.1)), 9 * sn(u * .5) * (u > 0), lerp(PIT, -11, ss(0, 1.5, u)), -7 * sn(u * 1.05) * ss(0, .8, u)
    def flug(P, t, oxi):
        bg = P.img.copy() if B4 - .32 < t < B4 else None; t < B4 and verlauf(P.fixed, [(0, (110, 62, 50)), (.42, TD), (1, (120, 66, 48))])
        Q = P.teil(FL.a, B1, None, "links")
        if Q:      # federleicht, dann hebt es ab
            pos, yaw, pit, rol = fpos(t); titan_land(Q, pos, yaw, pit, rol); u = t - FL.a
            if t < ab + .1:      # hoher, langsamer Huepfer
                h = 265 * 4 * (lambda q: q * (1 - q))(cl((t - FL.a - .45) / 1.75)); du(Q, "du_idle", 540, 1165, .74, h=h, rot=5 * sn(t * 3), tint=(.96, .96, 1.06), sh=.4 if h < 30 else .15); Q.p("feder", 860 + 60 * sn(t * 2.2), 560 + 150 * (t - FL.a), .42, leicht - .25, ab - .1, rot=30 * sn(t * 2.2)); Q.word("LEICHT WIE NIE", 560, 385, 150, leicht - .1, ab - .15, "cream", .02, "pop", maxw=1000)
            else:
                e = eout((t - ab) / .9); x = lerp(540, 905, e) + 46 * sn(t * 1.3); y = lerp(760, 690, e) + 34 * sn(t * 1.9); tp(Q, "du_flug", x, y, lerp(.66, .70, e), rot=-4 + 5 * sn(t * 1.3), sh=.25, fps=34, tint=(.97, .97, 1.05)); Q.burst(560, 760, ab, 30, "star", 560, .8, 3, size=.6)
                for i in range(12): r = np.random.default_rng(i); q = (t * 1.1 + r.random()) % 1; w = r.uniform(0, 6.28); d0, d1 = 300 + 900 * q ** 2, 300 + 900 * q ** 2 + 130 * q; Q.trail([(540 + d_ * cs(w) * 1.3, 700 + d_ * sn(w) * .8) for d_ in np.linspace(d0, d1, 5)], (255, 224, 186), 6, .35 * q)
                Q.word("DU FLIEGST!", 640, 395, 180, losf - .06, eig - .2, "gold", .025, "pop", maxw=1100); Q.word("MIT EIGENER KRAFT", 640, 395, 150, eig - .05, None, "cream", .018, "pop", maxw=1250)
        Q = P.teil(B1, B3, "rechts", "links")
        if Q:      # zwei Luecken, dann fliegen Maske und Anzug herbei, dann Spaziergang
            g = max(0, t - spaz + .15); pos = (16.5 + .9 * g, 11 + .03 * (t - B1), 1.25); titan_land(Q, pos, 0, -5); sand(Q, 90, 830, 1180, .8, 420, (96, 150, 214)); k = ss(drau - .1, grad, t) * (1 - ss(anzu - .1, anzu + .4, t)); warm = t > anzu + .04; x = 540; zit = 5 * sn(t * 58) * k
            umriss(Q, 95, 700, 190, zwei + .05, maske + .5); umriss(Q, 985, 700, 190, zwei + .22, anzu + .1, (255, 190, 120))
            if t < maske + .6:      # Atemmaske: Schatten, dann echt, dann aufs Gesicht
                u = ss(maske + .15, maske + .5, t); mx, my = wurf(u, (95, 700), (x, 700), 130); s = bausteine._inout(t, sauer - .05, None) * .50 * (1 - .55 * u); sh_ = t < maske - .1; s > .02 and u < 1 and tp(Q, "atemmaske", mx, my, s, (.05, .05, .10) if sh_ else (1, 1, 1), 200 * u, sh=0 if sh_ else .35); sh_ or Q.burst(95, 700, maske - .1, 20, "spark", 360, .6, 3)
            if t < anzu + .1: u = ss(anzu - .22, anzu + .08, t); mx, my = wurf(u, (985, 690), (x, 800), 90); s = bausteine._inout(t, hei - .05, None) * .56 * (1 - .5 * u); an = t > gehz - .1; s > .02 and heizung(Q, mx, my, s, ss(gehz - .1, gehz + .5, t), 90 * u, 1., not an); an and Q.halo(985, 690, 420, (255, 110, 40), .5); Q.burst(985, 690, gehz - .1, 20, "spark", 360, .6, 5)
            for tx, x_, a_, b_ in (("Sauerstoff", 95, sauer, maske + .2), ("Heizung", 985, hei, anzu - .1)): Q.tag(tx, x_, 935, 54, "blau" if x_ < 500 else "orange", a_ - .02, b_); Q.stempel("FEHLT", x_ + 20, 560, a_ + .28, (maske if x_ < 500 else gehz) - .15, "rot", 66, -9)
            if not warm: du(Q, "du_shock" if t > drau else "du_idle", x + zit, 1165, .74, tint=(1 + .32 * k, .97 - .08 * k, 1.02 - .32 * k)); u = ss(maske + .5, maske + .55, t); u and 0
            else: gx = lerp(x, x + 40, ss(0, 2, g)); du(Q, "du_kalt_walk" if g > 0 else "du_kalt_idle", gx, 1165, .80, flip=False); Q.halo(gx, 800, 380, (255, 120, 50), .28); Q.burst(x, 800, anzu, 40, "spark", 640, .8, 7)
            c = minus - .70
            if t > drau - .05 and t < B2 + .25:      # Thermometer faellt ins Bodenlose
                d = fall(t, drau - .05) or 0; z = -1600 * ein((t - B2 + .15) / .3, 2) * (t > B2 - .15); tp(Q, "thermometer", 1370, 1130 - d + z, 1.0, (1.25, 1.02, .9), 3 * sn(t * 30) * k, foot=True, frame=TF(.62 * (1 - ss(c, minus + .25, t)))); Q.count(f"{'-' if t > c + .12 else ''}{int(179 * ss(c, minus + .10, t))} °C", 540, 385 + z, 190, c, None, "eis", maxw=800); P.extrem("kaelte", .85 * k * (1 - ss(B2 - .1, B2 + .5, t)))
            Q.word("SPAZIERGANG", 560, 385, 150, spaz - .08, None, "gold", .02, "pop", maxw=1000); g > 0 and [staub(Q, x - 10 - 60 * (i % 2) - 90 * (g - .42 * i), 1150, spaz - .15 + .42 * i, (.34, .52, .86), 3, .35, 50) for i in range(1, 6)]
            flirren(Q, .5, (255, 200, 130), 50, (90, 20), 4, gr=.8)
        Q = P.teil(B3, None, "rechts") if t < B4 else None
        if Q:      # Oxi allein mit seinem Ballon
            titan_land(Q, (26 + .25 * (t - B3), 20, 1.3), 30, -4); dk = ss(B3 + .1, nur, t); yy, xx = np.mgrid[0:S3.H // 8, 0:S3.W // 8].astype(np.float32) * 8
            if "spot" not in _c: d = np.hypot((xx - 960) / 560, (yy - 560) / 640); _c["spot"] = cv2.resize(np.clip(1 - .68 * (1 / (1 + np.exp(-(d - 1) * 7))), 0, 1), (S3.W, S3.H))[..., None]
            P.img[:] = (P.img * (1 - dk + dk * _c["spot"])).astype(np.uint8)
            for i, (n, a_) in enumerate((("maske", aber + .25), ("heiz", aber + .55))):
                yk = 620 + 330 * i; k = bausteine._inout(t, a_, None)
                if k > .03: (tp(Q, "atemmaske", -110, yk, .42 * k, (.62, .62, .66), sh=.35) if i == 0 else heizung(Q, -110, yk, .46 * k, 0.)); Q.p("kreuz", -20, yk - 20, .44, a_ + .22, frame=0)
            bx, by = PT.ballon_xy(P); t > sein and (Q.halo(bx, by, 460, (255, 90, 70), .55), P.fixed.strahlen(bx, by, 470, (255, 190, 150), 12, .35 * ss(sein, bal, t)))
        if bg is not None: cv2.addWeighted(P.img, 1 - ss(B4 - .32, B4, t), bg, ss(B4 - .32, B4, t), 0, P.img)
        Q = P if t >= B4 else None
        if Q:      # Rueckwaerts an allen Planeten vorbei zu einer Welt, die wir schon kennen
            L = [vorbei(Q, B4 + .05 + .42 * i, n, 1.5, o, r, 40 * i + 20 * t) for i, (n, o, r) in enumerate((("neptune", (-330, -110), 130), ("uranus", (360, 120), 130), ("saturn", (-420, 170), 150), ("jupiter", (480, -190), 260), ("mars", (-300, -60), 90), ("mercury", (280, 130), 70)))]
            e = eout((t - ort_ - .55) / (ja - ort_ + .0), 2); zk = ss(FL[4] - .3, FL[4] + .2, t) * (1 - ss(FL.z - .5, FL.z - .05, t)); x, y = 980 + 230 * zk, 720 - 60 * zk; R = (285 * e + 10 * sn(t * 1.1) * e) * (1 - .32 * zk)
            if R > 5:
                X, Y, z = Q.xy(x, y); gl = .5 + .5 * ss(ja - .1, ja + .1, t); Q.halo(x, y, R * 2.0, (255, 196, 90), .62 * gl); Q.strahlen(x, y, 760, (255, 200, 120), 16, .5 * ss(ja, ja + .25, t) * (1 - ss(FL[4] - .4, FL[4], t)), 30); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(R * z * 8), (34, 18, 26), -1, cv2.LINE_AA, 3); cv2.ellipse(P.img, (int(X), int(Y)), (int(R * z), int(R * z)), 0, 150, 300, (120, 206, 255), 6, cv2.LINE_AA); Q.p("fragezeichen", x + 8, y + 6 * sn(t * 2), .95 * (1 - .32 * zk) * (1 + .06 * sn(t * 5)), ja - .85, frame=0); Q.burst(x, y, ja, 46, "star", 760, 1., 4, size=.7); Q.word("WIR WAREN SCHON DORT", 560, 385, 130, wir - .08, FL[4] - .25, "cream", .016, "pop", maxw=1350)
            for d, n, px, py, R_, lo in sorted([q for q in L if q], reverse=True): Q.planet(n, px, py, R_, lon=lo, lat=10, sun=(-40, 20))
        t > B4 and P.burst(200, 760, FL("kalter") + .1, 46, "ice", 620, 1.1, 5, size=.8)
        if t > B4 and t > FL[4] - .25: flirren(P, .8 * (1 - ss(FL.z - .5, FL.z - .05, t)), (190, 226, 255), 90, (-160, 90), 6, gr=1.1)
        PT.ballon(P, 1, lerp(1, .70, ss(FL[4] - .4, FL[4], t) * (1 - ss(FL.z - .7, FL.z - .2, t)))); oxi(); t < B4 and _nachhall(P)
        if t > FL[4] - .3: k = ss(FL[4] - .3, FL[4] + .2, t) * (1 - ss(FL.z - .45, FL.z - .1, t)); F_ = P.fixed; sp = prop("eiszapfen_rand")["spr"][0]; X, Y, z = F_.xy(540, 285 - 190 * (1 - k)); blit(P.img, sp, S3.W / 2, 60 - 190 * (1 - k), 1.62)

    # ================================================= Zurueck zur Venus
    zur, ven, ofen, letz, platz = WO("Zurück"), WO("Venus"), WO("Ofen"), WO("letzten"), WO("Platz"); C0 = letz - .10; C1 = WO[1] - .16; nicht, bleib, oben, rund, k55, ueb, bod3 = WO("nicht"), WO("bleiben"), WO("oben"), WO("Rund"), WO("55"), WO("über"), WO("Boden"); C2 = WO[2] - .18; temp, g27, grd, drk3, sehr, hoh, berg, tsh, heis, hoel = WO("Temperatur"), WO("27"), WO("Grad"), WO("Druck"), WO("sehr"), WO("hohen"), WO("Berg"), WO("TShirtWetter") if 0 else WO("T-Shirt"), WO("heissesten"), WO("Hölle"); bg0 = WO("wie") - .15; HAL = oben + .05; SPL = WO("über", 2) - .05
    VP = -7.5
    def vpos(t):      # Sturz durch die Hoehe, bei «oben» stehen bleiben, danach langsam dahintreiben
        u = (t - C1) / (HAL - C1); e = 1 - (1 - cl(u)) ** 1.9; z = lerp(17., 2.75, e); q = max(0, t - HAL); z -= .55 * math.exp(-q * 3.2) * sn(q * 7) * (t > HAL); return (3.0 + .10 * q, 2.0 + .34 * (t - C1) + 2.6 * ss(HAL - .2, C2 + .2, t), z), lerp(-38, VP, ss(0, 1.05, u))
    LQ = (.55, 4.2)      # Liegestuhl: Ort vor der Kamera (rechts, vorn)
    def strand(Q, t, pos, pit, sink=0.):
        """Liegestuhl, Schirm und Drink stehen auf einer Wolke"""
        D = 4.3; wy = 1120 + 6 * sn(t * 1.1) + sink
        for n, x, s, a, rot in (("sonnenschirm", 1110, .98, C2 + .55, 7), ("liegestuhl", 910, .76, C2 + .28, 0), ("kokosdrink", 1210, .36, C2 + .95, 0)): d = fall(t, a, 1000) ; d is not None and tp(Q, n, x, wy - d + (24 if n == "kokosdrink" else 0), s, (.97, 1.0, 1.06), rot + (1.5 * sn(t * 1.6) if n == "sonnenschirm" else 0) + sink * .02, foot=True, frame=0, sh=.2)
    def wolken(P, t, oxi):
        pv, pit = vpos(t); t > C1 - .30 and verlauf(P.fixed, [(0, (214, 160, 150)), (.45, VD), (1, (226, 156, 104))], ss(C1 - .30, C1 - .08, t))
        Q = P.teil(WO.a, C0, None, "links")
        if Q:      # die verhuellte Welt ist die Venus
            x, y, R = 980, 720, 295 + 22 * ss(WO.a, C0, t); auf_ = ven - .06; Q.halo(x, y, R * 2.1, (255, 180, 80), .65)
            if t < auf_: X, Y, z = Q.xy(x, y); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(R * z * 8), (34, 18, 26), -1, cv2.LINE_AA, 3); Q.p("fragezeichen", x + 8, y, .95 * (1 + .2 * ss(zur, auf_, t)), None, rot=12 * sn(t * 22), frame=0)
            else: Q.planet("venus", x, y, R * (1 + .10 * math.exp(-(t - auf_) * 7)), lon=10 * t, lat=6, sun=(-38, 18), glow=(255, 190, 90)); Q.eyes(x, y, R, "happy", t, (-.6, .2)); Q.burst(x, y, auf_, 60, "star", 820, 1., 5, size=.8); Q.word("VENUS", 300, 440, 205, auf_, None, "gold", .04)
            h = fall(t, ofen - .34); h is not None and (Q.halo(470, 960, 420, (255, 90, 30), .5), tp(Q, "kuechenofen", 470, 1160 - h, .58, rot=2 * sn(t * 30) * (t > ofen), foot=True), [flamme(Q, 470 + q, 1175, .24, i) for i, q in enumerate((-190, 190))])
        Q = P.teil(C0, C1, "rechts", "unten")
        if Q: Q.rangliste(C0 + .02, PT.STAND["k5"], "Venus", None, None, 560, 712, .97, letzter="Venus"); k = ss(platz - .1, platz + .25, t); Q.stempel("LETZTER", 1275, 1047, platz + .02, C1 - .25, "rot", 62, -8)
        if t > C1 - .32:
            t < C1 and Q and Q.rangliste(C0 + .02, PT.STAND["k5"], "Venus", None, None, 560, 712, .97, letzter="Venus"); Q = P.teil(C1, None, "oben")
            if Q:
                sp_ = ss(SPL - .1, SPL + .65, t); ho = -300 * sp_; Q0 = Q; B = P.img.copy() if sp_ > .005 else None
                if sp_ > .005:      # unten: die heisseste Hoelle
                    venus_himmel(Q, 1.); venus_boden(Q, 1085 + 500 * (1 - sp_), 1.); th = fall(t, heis - .1); [flamme(Q, x, 1235 + 14 * (i % 2), .26 + .06 * (i % 3), i) for i, x in enumerate((-380, -240, 130, 300, 860, 1060, 1390))]; th is not None and (tp(Q, "kuechenofen", 1230, 1262 - th, .40, (.8, .8, 1.15), 3 * sn(t * 26), foot=True), Q.eyes(1222, 1110 - th, 120, "sad", t, (-.5, 0))); Q.count("465 °C", 520, 1078, 150, hoel - .12, WO.z - .3, "rot", maxw=700); HL = P.img.copy(); P.img[:] = B
                Qs = Pen(Q.st, Q.img, t, (Q.cam[0], Q.cam[1] - ho, *Q.cam[2:])); Qs.fixed = Q.fixed; venus_land(Qs, pv, 0, pit) if sp_ < .995 or True else None
                if sp_ > .005:      # gemeinsame Kante: Wolkenunterseite geht weich in rote Glut ueber
                    xs = np.arange(S3.W, dtype=np.float32); k0 = 940 - 300 * sp_ + 260 * (1 - ss(0, .3, sp_)) + 26 * np.sin(xs * .008 + t * .7) + 15 * np.sin(xs * .021 - t); yy = np.arange(S3.H, dtype=np.float32)[:, None]; m = np.clip((yy - k0[None]) / 110, 0, 1); m = (m * m * (3 - 2 * m))[..., None]; gl = np.exp(-((yy - k0[None] - 40) / 60) ** 2)[..., None] * .35; P.img[:] = np.clip(P.img * (1 - m) + HL * m + gl * np.array((40, 110, 230), np.float32), 0, 255).astype(np.uint8)
                if t < C2 + .3:      # Hoehenmesser
                    km = 55 + 25 * (1 - ss(C1, HAL, t) ** .8) + 2 * math.exp(-max(0, t - HAL) * 3.2) * sn((t - HAL) * 7) * (t > HAL); r_ = 1 - ss(C2 - .15, C2 + .25, t); hoehe_r(P, km, r_ * ss(C1, C1 + .3, t)); Q.word("STOPP!", 520, 440, 220, HAL - .06, rund - .1, "gold", .02, "pop"); Q.word("55 km", 520, 440, 220, k55 - .08, C2 - .15, "gold", .03, "pop"); Q.tag("über dem Boden", 520, 590, 52, "dunkel", ueb, C2 - .15); Q.burst(-170, 860, HAL, 40, "spark", 620, .8, 3)
                    flirren(Q, .8 * ss(HAL, HAL + .3, t) * (1 - ss(C2 - .3, C2, t)), (255, 246, 220), 70, (-240, 60), 7)
                    for i in range(16): u = (t * 2.6 + i * .37) % 1; v = 1 - ss(HAL - .3, HAL, t); v > .02 and Q.trail([(-420 + 1920 * ((i * .618) % 1), 1500 - 1500 * u + 60 * j) for j in range(5, -1, -1)], (255, 250, 236), 9, .5 * v)
                    t > bod3 - .1 and (P.fixed.halo(1352, 1010, 190, (255, 80, 30), .8), flamme(P.fixed, 1352, 1060, .22, 1))
                if t > C2 - .5:      # Sommertag ueber den Wolken
                    strand(Qs, t, pv, pit); k = ss(g27 - .60, g27 + .18, t); d = fall(t, temp - .2, 1000); oh = ss(drk3 - .35, drk3, t)
                    d is not None and tp(Qs, "thermometer", 300 - 900 * oh, 1130 - d, .98, rot=-3, foot=True, frame=TF(.10 + .30 * k), sh=.3); Qs.count(f"{int(round(27 * k))} °C", 560, 420 - 500 * oh, 235, g27 - .55, None, "gold")
                    if t > drk3 - .3:      # Druck wie auf einem hohen Berg
                        by = lerp(1750, 1010, back((t - bg0 + .1) / .6, 1.15)) if t > bg0 else 1750; weg_ = 1 - ss(tsh - .25, tsh + .05, t); X = lerp(-1100, 330, weg_); tp(Qs, "berg", X + 30, by - 60, 1.02, (1.0, .96, 1.0), frame=0, sh=0); LS.wolken(Qs, (pv[0], pv[1], pv[2]), 0, pit, 46, t, so=(26, 15), bis=4.1) if t > bg0 and weg_ > .02 else None
                        druckuhr(Qs, lerp(-900, 320, weg_), lerp(640, 560, ss(bg0, bg0 + .4, t)), .42, -.15 * ss(drk3, drk3 + .6, t) + (.008 + .05 * math.exp(-max(0, t - drk3 - .5) * 1.6)) * sn(t * 13), drk3 - .2); Qs.tag("wie in rund 5500 m Höhe", lerp(-1100, 340, weg_), 1120, 46, "weiss", berg - .05, None)
                    else: LS.wolken(Qs, pv, 0, pit, 46, t, so=(26, 15), bis=3.4)
                    nb = (1 - ss(C2 - .02, temp + .55, t)) * ss(C2 - .48, C2 - .04, t); nb > .02 and nebel_(Qs, .9 * nb, VD, 120, 1400, 70)
                    h = fall(t, tsh - .22, 1000)
                    if h is not None: du(Qs, "du_shirt", 470, 1150, .66, h=h, tint=(1, 1, 1.04)); LS.wolken(Qs, pv, 0, pit, 46, t, so=(26, 15), bis=3.1); Qs.word("T-SHIRT-WETTER", 560, 395, 165, tsh - .05, SPL - .05, "gold", .018, "pop", maxw=1150); Q0.tag("27 °C", 130, 480, 66, "weiss", SPL + .45, WO.z - .2)
                    flirren(Qs, .35 + .45 * ss(drk3 - .3, drk3, t) * (1 - ss(tsh - .3, tsh, t)), (255, 240, 200), 70, (120, -60), 5, gr=.9)
        PT.ballon(P, 1); oxi(); _nachhall(P)

    # ================================================= Der Ballon
    prob, gibt, faell, kann, atm = BA("Probleme"), BA("gibt"), BA("fällst"), BA("kannst"), BA("atmen"); D1 = BA[1] - .05; holt, oxi_, luftb, herv = BA("holt"), BA("Oxi"), BA("Luftballon"), BA("hervor"); D2 = BA[2] - .18; luv, kohl, rund2, schwer_, atel, normal, steigt, nach, obn, helb, hel = BA("Luft", 2) if 0 else BA("Die"), BA("Kohlendioxid"), BA("rund"), BA("schwer"), BA("Atemluft"), BA("normale"), BA("steigt"), BA("nach"), BA("oben"), BA("Wie") if 0 else BA("bei"), BA("Helium"); D2b = BA("Das") - .22; D3 = helb - .42; D4 = BA[3] - .16
    voll, trag, acht, met, so, wie, haus = BA("voller"), BA("tragen"), BA("8"), BA("Meter"), BA("So", 2), BA("wie", 3), BA("Haus"); D5 = BA[4] - .10; dich = BA("dich"); dems, kk, atm2, ein_, ding, loest, beide, pro2 = BA("demselben"), BA("könntest"), BA("atmen", 2), BA("Ein", 3), BA("Ding"), BA("löst"), BA("beide"), BA("Probleme", 2); D6 = BA[5] - .32
    BX, BY, BR = 470, 566, 226      # Ballon im Massstabsbild
    def ballon(P, t, oxi):
        bg = P.img.copy() if D6 - .32 < t < D6 else None; t < D6 and verlauf(P.fixed, [(0, (214, 160, 150)), (.45, VD), (1, (226, 156, 104))])
        if t < D1 + .32:      # du faellst, und die Luft ist nicht zum Atmen
            Q = P; f = max(0, t - faell + .05); pv, pit = vpos(t); tau = 1.55 * ss(faell - .05, faell + 1.1, t); p2 = (pv[0], pv[1], pv[2] - tau); ho = -300 * (1 - ss(BA.a - .05, BA.a + .40, t)); Qs = Pen(Q.st, Q.img, t, (Q.cam[0], Q.cam[1] - ho, *Q.cam[2:])); Qs.fixed = Q.fixed
            if ho < -4: venus_himmel(Q, 1.); venus_boden(Q, 1085, 1.); [flamme(Q, x, 1235 + 14 * (i % 2), .26 + .06 * (i % 3), i) for i, x in enumerate((-380, -240, 130, 300, 860, 1060, 1390))]; tp(Q, "kuechenofen", 1230, 1262, .40, (.8, .8, 1.15), 3 * sn(t * 26), foot=True); Q.eyes(1222, 1110, 120, "sad", t, (-.5, 0))
            HL = P.img.copy() if ho < -4 else None; venus_land(Qs, p2, 0, pit)
            if HL is not None: yy = np.arange(S3.H, dtype=np.float32)[:, None]; k0 = 940 + ho + 260 * (1 - ss(0, 90, -ho)); m = np.clip((yy - k0) / 110, 0, 1); m = (m * m * (3 - 2 * m))[..., None]; P.img[:] = (P.img * (1 - m) + HL * m).astype(np.uint8)
            sk = 1500 * f ** 2.0; f < 1.2 and strand(Qs, t, p2, pit, sk); g = ss(kann - .2, atm + .3, t)
            schwarm(Q, "teil_co2", ss(kann - .25, atm + .5, t), 20, .27, (0, -50), 8, .96, (540, 760, 260)) if t > kann - .3 else None; w0 = ss(D1 - .45, D1 + .05, t)
            if f <= 0: du(Qs, "du_shirt" if t < prob + .4 else "du_idle" if 0 else "du_shirt", 470, 1150, .66, tint=(1, 1, 1.04)); LS.wolken(Qs, p2, 0, pit, 46, t, so=(26, 15), bis=3.1)
            else: x = lerp(470, 540, ss(0, .6, f)); y = 1150 + 260 * sn(pi * cl(f / .55)) * (f < .55) - 120 * ss(.3, .9, f); du(Q, "du_faellt", lerp(x + 26 * sn(t * 3), 1330 + 20 * sn(t * 3), w0), lerp(y + 20 * sn(t * 4), 690 + 60 * sn(t * 1.3), w0), lerp(lerp(.66, .78, ss(0, .8, f)), .34, w0), rot=lerp(9 * sn(t * 2.4), 14 * sn(t * 2.2), w0), tint=(1 - .0 * g, 1 - .10 * g, 1.04 - .06 * g), sh=.25); [Q.trail([(-420 + 1920 * ((i * .618) % 1), 1500 - 1500 * ((t * 1.8 + i * .37) % 1) + 50 * j) for j in range(5, -1, -1)], (255, 250, 236), 8, .5 * ss(0, .3, f)) for i in range(16)]
            Q.word("2 PROBLEME", 560, 400, 185, prob - .30, faell - .28, "rot", .025, "pop", maxw=1000); karte(Q, 80, 395, 1, "Du fällst", faell - .05, D1 - .5); karte(Q, 1070, 395, 2, "Keine Atemluft", kann - .05, D1 - .5, w=620)
            n = ss(D1 - .55, D1 + .0, t); n > .01 and nebel_(Q, .0 * n, VD)
        Q = P.teil(D1, D2, None, "links")
        if Q:      # der grosse Moment: Oxi holt den Ballon nach vorn
            alt = P.img.copy() if t < D1 + .32 else None; dk = ss(D1, holt + .2, t); venus_land(Q, (40 + .2 * t, 30, 3.0), 10, -5, 1., 1 - .999 * dk); P.img[:] = (P.img * (1 - dk * np.array((.42, .66, .56), np.float32))).astype(np.uint8); alt is not None and cv2.addWeighted(P.img, ss(D1, D1 + .32, t), alt, 1 - ss(D1, D1 + .32, t), 0, P.img); bx, by, bs, _ = bweg(P, t); du(Q, "du_faellt", 1330 + 20 * sn(t * 3), 690 + 60 * sn(t * 1.3), .34, rot=14 * sn(t * 2.2), tint=(.95, .85, .92), sh=0); [Q.trail([(1130 + 400 * ((i * .618) % 1), 1100 - 900 * ((t * 2.1 + i * .37) % 1) + 40 * j) for j in range(5, -1, -1)], (230, 220, 240), 6, .45) for i in range(7)]; g = ss(luftb - .1, luftb + .2, t); Q.strahlen(bx, by, 900, (255, 214, 150), 16, .75 * g, 14); Q.halo(bx, by, 820, (255, 120, 80), .75 * g); Q.halo(bx, by, 380, (255, 230, 200), .5 * g)
        Q = P.teil(D2, D2b, "rechts", "oben")
        if Q:      # ein Meer aus schweren Teilchen
            venus_land(Q, (60 + .2 * t, 12, 2.9), 0, -5); k = ss(D2 - .1, kohl + .3, t); schwarm(Q, "teil_co2", k, 34, .235, (30, 46), 5); r = .5; Q.tag("Luft der Venus", 560, 385, 62, "orange", luv); Q.word("KOHLENDIOXID", 560, 500, 165, kohl - .06, None, "rot", .02, "pop", maxw=1150)
            teil_(Q, "teil_co2", 620, 830, .74 * back((t - kohl + .5) / .5, 1.5) if t > kohl - .5 else .0, 6 * sn(t * 2))
        Q = P.teil(D2b, D3, "unten", "links")
        if Q:      # gleich viele Teilchen: welcher Kasten ist schwerer?
            venus_land(Q, (80 + .2 * t, 40, 3.1), 0, -4); cx, cy = 560, 965; kip = back((t - schwer_ + .08) / .55, 1.8) if t > schwer_ - .08 else 0; lo = ss(steigt - .05, obn + .5, t) ** 1.6; w = lerp(2.2 * sn(t * 2.4), -12, cl(kip, 0, 1.2)); r = math.radians(w); tp(Q, "wippe_fuss", cx, cy + 92, .66); tp(Q, "wippe_brett", cx, cy - 72, 2.1 * 520 / max(prop("wippe_brett")["spr"][0].w, 1), rot=w); p = lambda d, h: (cx + d * cs(r) + h * sn(r), cy - 72 + d * sn(r) - h * cs(r)); a, b = p(-420, 205), p(420, 205)
            wuerfel(Q, a[0], a[1], .66, 44, (236, 84, 70), 15, .8, 2); hy = b[1] - 900 * lo; Q.halo(b[0], hy, 360, (130, 200, 255), .5 * ss(normal, steigt, t)); wuerfel(Q, b[0] + 10 * sn(t * 2) * lo, hy, .66, 44, (110, 196, 255), 15, .8, 7); [Q.trail([(b[0] + q, hy + 200 + 60 * j) for j in range(6)][::-1], (200, 232, 255), 9, .6 * (lo > .01) * (1 - lo)) for q in (-110, 0, 110)]
            staub(Q, a[0], 1130, schwer_ + .1, (.6, .8, 1.), 8, .6, 200); Q.tag("Kohlendioxid", a[0] - 10, a[1] + 285, 50, "rot", D2b + .25); Q.tag("unsere Atemluft", b[0] + 10, hy + 245 + (40 if lo < .01 else 0), 50, "blau", atel - .25); Q.word("1,5x SO SCHWER", 330, 400, 150, BA("anderthalbmal") - .05, normal - .25, "rot", .02, "pop", maxw=900); Q.word("LUFT STEIGT AUF!", 330, 400, 150, steigt - .05, None, "tiefblau", .018, "pop", maxw=900)
        Q = P.teil(D3, D4, "rechts", "rechts")
        if Q:      # Venus mit Atemluft = Erde mit Helium
            venus_land(Q, (30 + .1 * t, 60, 2.9), 0, -5); xg = 540; X = int(Q.xy(xg, 0)[0]); u = ss(D3 - .05, D4 + .1, t); y = lerp(1060, 620, u); L = P.img[:, :max(0, min(S3.W, X))].copy(); verlauf(Q, [(0, (64, 140, 226)), (.6, (156, 210, 246)), (1, (190, 226, 250))]); land(Q, "tagland", 560, 1.45, x=1020); Q.p("wolke", 1310, 560, .6, None, sh=0); Q.p("wolke", 800, 480, .42, None, phase=.5, sh=0)
            blauer(Q, 1020 + 14 * sn(t * 1.7), y, .74, 4 * sn(t * 1.5)); P.img[:, :L.shape[1]] = L; tp(Q, "luftballon", 60 + 14 * sn(t * 1.7 + 1), y, .74, (1.05, 1.05, 1.18), 4 * sn(t * 1.5 + 1), frame=0, sh=.25); cv2.line(P.img, (X, 0), (X, S3.H), (240, 250, 255), 9, cv2.LINE_AA)
            for x_, a_, b_, f_ in ((60, "Venus", "Atemluft", "orange"), (1020, "Erde", "Helium", "blau")): Q.tag(a_, x_, 372, 62, f_, D3 + .12); Q.label(b_, x_, y - 18, 46, (255, 255, 255)); [Q.pfeil(x_ + q * 210, y + 70 + 14 * sn(t * 7), x_ + q * 210, y - 70 + 14 * sn(t * 7), 18, (60, 40, 190), .95, D3 + .1) for q in (-1, 1)]
            Q.word("=", 540, 760, 1, D3, None) if 0 else None
        Q = P.teil(D4, None, "links") if t < D6 else None
        if Q:      # Ballon waechst, hebt dich aus den Wolken, steht neben dem Haus; dann hinein und am Schlauch entlang zur Maske
            g = back((t - voll + .25) / 1.05, 1.15) if t > voll - .25 else 0; zk = ss(D5 - .15, dems + .55, t); z2 = ss(kk - .05, atm2 + .08, t); z3 = ss(atm2 + .75, loest + .35, t); z0_ = ss(BA("würde") - .50, dich - .08, t) * (1 - ss(trag + .45, acht - .15, t)); R = lerp(lerp(lerp(lerp(BR * max(.16, g), 640, z0_), 400, zk), 640, z2), 248, z3); s, s2, yr, ys = masse(0, 0, R); fx = lerp(lerp(lerp(lerp(BX, 560, z0_), 560, zk), 560, z2), 430, z3); nah_ = 1180 - 2.43 * R; fy = lerp(lerp(lerp(lerp(BY, nah_, z0_), 790, zk), nah_, z2), 1165 - 2.43 * R, z3); heb = (1 - back((t - dich + .32) / .55, 2.0)) * 430 if t > dich - .32 else 430 * ss(voll + .05, voll + .5, t); y = fy + heb + 9 * sn(t * 1.3); x = fx + 12 * sn(t * .9)
            pv = (20 + .25 * (t - D4), 75 + .35 * (t - D4), 2.35 + .55 * ss(voll, trag + .4, t)); venus_land(Q, pv, 0, -5 - 3 * (1 - ss(voll, trag, t))); of = ss(D5 + .05, dems + .25, t); sw = 2.5 * sn(t * 1.5); h8 = R * 2 * 1.08
            schwarm(Q, "teil_co2", .9 * ss(trag, trag + 1, t), 11, .085, (10, 70), 12, .9, (x, y, R * 1.15)) if z2 < .5 else None
            hoe = ss(ein_ + .2, loest + .3, t)
            if hoe > .01:      # tief unten glueht der heisse Boden
                B = P.img.copy(); venus_himmel(Q, 1.); venus_boden(Q, 1190, 1.); HL = (P.img * np.array((.50, .62, .98), np.float32)).astype(np.uint8); P.img[:] = B; xs = np.arange(S3.W, dtype=np.float32); k0 = 850 + 300 * (1 - hoe) + 22 * np.sin(xs * .008 + t * .7) + 12 * np.sin(xs * .021 - t); yy = np.arange(S3.H, dtype=np.float32)[:, None]; m = np.clip((yy - k0[None]) / 100, 0, 1); m = (m * m * (3 - 2 * m))[..., None]; P.img[:] = (P.img * (1 - m) + HL * m).astype(np.uint8); [flamme(Q, x_, 1262 + 12 * (i % 2), .24 + .05 * (i % 3), i) for i, x_ in enumerate((-390, -250, 20, 1010, 1180, 1420))]
            last(Q, x, y, R, of, 1., sw, 34); Q.tag("im Zeitraffer", -285, 486, 32, "dunkel", trag + .5, D6 - .5)
            if heb > 4 or t < trag + .6: LS.wolken(Q, pv, 0, -5 - 3 * (1 - ss(voll, trag, t)), 46, t, so=(26, 15), bis=3.3 - 1.4 * ss(trag, trag + .6, t))
            if t < dich - .34:      # «du» faellt noch, gleich faengt ihn die Schaukel auf
                u = cl((t - D4) / (dich - .36 - D4)); du(Q, "du_faellt", lerp(1120, 700, ss(.3, 1, u)) + 20 * sn(t * 4), lerp(560, 1290, u ** 1.5), .52, rot=12 * sn(t * 3), sh=.2); LS.wolken(Q, pv, 0, -5 - 3 * (1 - ss(voll, trag, t)), 46, t, so=(26, 15), bis=2.3)
            Q.burst(x, y + ys - 60, dich + .02, 40, "star", 760, .9, 6, size=.7)
            if t < voll + 1.0:      # Atemluft stroemt hinein
                for i in range(14): u = (t - voll + .35 - .07 * i) / .5; 0 < u < 1 and teil_(Q, "teil_luft", *wurf(u, (-330 + 40 * (i % 3), 1060 - 130 * (i % 4)), (x, y), 160), .16 * (1 - .5 * u), 200 * u, 1., .1 * i)
            oh = ss(D5 - .25, D5 + .1, t)
            if oh < 1:
                xm = x - R - 95; ob, un = y - h8 / 2, y + h8 / 2; k = back((t - acht + .35) / .5, 1.1) if t > acht - .35 else 0
                if k > .02:      # Massstab 8 m
                    A, B = Q.xy(xm, lerp(y, ob, k)), Q.xy(xm, lerp(y, un, k)); [cv2.line(P.img, (int(A[0]), int(A[1])), (int(B[0]), int(B[1])), c, w_, cv2.LINE_AA) for c, w_ in (((60, 30, 40), 20), ((255, 255, 255), 11))]; [cv2.line(P.img, (int(q[0]) - 34, int(q[1])), (int(q[0]) + 34, int(q[1])), c, w_, cv2.LINE_AA) for q in (A, B) for c, w_ in (((60, 30, 40), 20), ((255, 255, 255), 11))]
                Q.word("gut 8 m", xm - 215 + 0, y, 130, acht - .08, D5 - .25, "gold", .02, "pop", maxw=390); hk = eout((t - so + .1) / .6, 3) if t > so - .1 else 0
                if hk > 0: hx = lerp(2000, 1105, hk) + 900 * oh; hs = h8 / 985; tp(Q, "boden_wiese", hx, un + 88, .80, sh=0, frame=0); tp(Q, "haus_gross", hx, un - 985 * hs * .5 + 12, hs, sh=.25, frame=0); A, B = Q.xy(x + R * .35, ob - 2), Q.xy(hx + 220, ob - 2); ss(haus - .3, haus, t) > .5 and [cv2.line(P.img, (int(lerp(A[0], B[0], i / 22)), int(A[1])), (int(lerp(A[0], B[0], (i + .55) / 22)), int(A[1])), (255, 255, 255), 6, cv2.LINE_AA) for i in range(22)]; Q.tag("gleich hoch", (x + hx) / 2 + 60, ob - 52 if ob > 380 else ob + 60, 48, "weiss", haus - .05)
            if t > D5 + .2:      # Atemluft wandert durch den Schlauch in die Maske
                W_ = schlauchweg(x, y, R)
                for i in range(16): u = ((t - dems) * .42 + i / 16) % 1; (t - dems) * .42 + i / 16 - u + (1 if t > dems + i * .1 else 0) > 0 and t > dems + .06 * i and teil_(Q, "teil_luft", *auf_weg(W_, u), R * .00021 * (1.15 - .35 * u), 30 * sn(t * 2 + i), .98, i / 16, sh=.2)
                z2 > .5 and z3 < .4 and [Q.trail([(x - 14 * q - 60 * q * v - 20 * q, y + ys - (.66 - .95) * SU * s2 - 30 * v) for v in np.linspace(max(0, w_ - .3), w_, 5)], (220, 240, 255), 16, .5 * (1 - w_)) for q in (-1, 1) for w_ in [((t - atm2) * .8) % 1] if t > atm2]
                Q.word("DU ATMEST!", 1110, 620, 150, atm2 - .05, ein_ + .05, "tiefblau", .02, "pop", maxw=700)
            karte(Q, 1070, 480, 1, "Du fällst", ein_ - .05, None, loest + .05, 600, "Du schwebst") if t > ein_ - .1 else None; karte(Q, 1070, 635, 2, "Keine Atemluft", ein_ + .15, None, beide + .05, 600, "Du atmest") if t > ein_ else None
            lk = back((t - loest + .05) / .45, 1.4) if t > loest - .05 else 0
            if lk > .05:      # Lupe: «du» ganz nah, mit Maske und Schlauch
                X, Y, z = Q.xy(1085, 965); rr = int(182 * lk); sp = prop("du_schaukel")["spr"][int(t * 30) % 60]; ax_, ay_, _ = Q.xy(x + 40 * s2 * 4, y + ys + 60 * s2); [cv2.line(P.img, (int(ax_), int(ay_)), (int(X - rr * cs(q)), int(Y - rr * sn(q))), (255, 250, 240), 5, cv2.LINE_AA) for q in (-.5, .5)]; B = P.img.copy(); cv2.circle(B, (int(X), int(Y)), rr, (176, 214, 255), -1, cv2.LINE_AA); blit(B, sp, X, Y, .56 * lk, 2 * sn(t * 1.5), 1., None, sp.h / 2 + 105); m = np.zeros(P.img.shape[:2], np.uint8); cv2.circle(m, (int(X), int(Y)), rr, 255, -1, cv2.LINE_AA); m = (m / 255.)[..., None]; P.img[:] = (P.img * (1 - m) + B * m).astype(np.uint8); cv2.circle(P.img, (int(X), int(Y)), rr, (60, 30, 40), 20, cv2.LINE_AA); cv2.circle(P.img, (int(X), int(Y)), rr, (255, 250, 240), 11, cv2.LINE_AA)
            flirren(Q, .35, (255, 240, 200), 40, (60, -30), 5, gr=.8)
        if bg is not None: cv2.addWeighted(P.img, 1 - ss(D6 - .32, D6, t), bg, ss(D6 - .32, D6, t), 0, P.img)
        Q = P if t >= D6 - .05 else None
        if Q: x, y, R = 1010, 700, 250 * back((t - D6 + .05) / .4, 1.3) + 1; Q.planet("venus", x, y, R, lon=8 * t, lat=6, sun=(-38, 18), glow=(255, 190, 90)); Q.eyes(x, y, R, "love" if t < BA[5] + 1.5 else "happy", t, (-.7, .3)); Q.burst(330, 560, BA[5] + .9, 40, "star", 700, 1., 9, size=.7)
        bal_mit(P, t); oxi(); bal_vorn(P, t); D2 - .2 < t < D6 and _nachhall(P)
    # ---- Oxis Ballon in der grossen Szene: am Ruecken, dann nach vorn, dann wieder an der Schnur
    def bweg(P, t):
        a = PT._oxi_ort(P); a = (a[0] + 60, a[1] - 330 * a[2]); k = back((t - holt - .05) / (luftb - holt + .05), 1.1) if t > holt + .05 else 0; x = lerp(a[0], 905, k); y = lerp(a[1], 610, k) + 10 * sn(t * 2); b_ = PT.ballon_xy(P); z_ = ss(D2 - .55, D2 - .05, t); x, y = lerp(x, b_[0], z_), lerp(y, b_[1], z_); return x, y, lerp(.0, lerp(1.02, .52 * PT._oxi_ort(P)[2] / .46, z_), cl(k * 1.3)) * (1 + .10 * math.exp(-max(0, t - luftb) * 6) * sn(max(0, t - luftb) * 22)), k
    def bal_mit(P, t):
        if t < D1 - .1: q = ss(BA.a + .1, BA.a + .9, t); return q < .99 and PT.ballon(P, 1, lerp(1., .42, q), 1 - .85 * q)
        if t < D2: return
        if D4 < t < D6 - .1: return PT.ballon(P, 1)
        PT.ballon(P, 1, lerp(1, .70, ss(D6 - .1, D6 + .2, t) * (1 - ss(T - 1.15, T - .7, t))))
    def bal_vorn(P, t):
        if not D1 - .1 < t < D2: return
        x, y, s, k = bweg(P, t); Q = P; hx, hy = oxi_hand(P); hx += schieb(Q)[0]; A = Q.xy(x - 4, y + 205 * s); pts = [(lerp(A[0], hx, u), lerp(A[1], hy, u) + 46 * sn(pi * u)) for u in np.linspace(0, 1, 20)]
        if s < .1: return
        for c, th in (((70, 40, 60), 9), ((236, 232, 250), 5)): cv2.polylines(P.img, [np.int32(np.array(pts) * 16)], False, c, th, cv2.LINE_AA, 4)
        tp(Q, "luftballon", x, y, s, (1.05, 1.05, 1.18), 5 * sn(t * 1.6), frame=0, sh=.4); t > luftb - .1 and Q.burst(x, y, luftb - .05, 40, "star", 820, 1.2, 4, size=.7)

    L1, L2 = (stehst, STOP, 12), (trag + .1, D6 - .1, 88)
    def uhr(t): return PT.stoppuhr([L1])(t) if A3 < t < B2 - .1 else PT.stoppuhr([L2])(t) if trag - .3 < t < D6 - .1 else None
    plan = [(0.02, "links", "wave", "happy", dict(zu=(1000, 700))), (sat, None, "point", "wow", dict(zu=(900, 600))), (A1 + .05, (-300, 1150, .36), "think", "think", dict(zu=(560, 700))), (dicke, None, "up", "joy", dict(zu=(560, 700), huepf=True)),
            (A2 + .05, (-250, 700, .38), "fly", "wow", dict(zu=(200, 1100))), (A2 + 1.0, (-250, 1150, .40), "down", "happy", dict(zu=(330, 800), legs="tuck")), (andert, None, "point", "wow", dict(zu=(330, 800))), (spuer, None, "point", "happy", dict(zu=(1050, 800))), (tief + .1, None, "thumbs", "joy", dict(zu=(1050, 800))),
            (A3 + .1, (-290, 1150, .40), "hug", "wow", dict(zu=(540, 700))), (bod2, None, "thumbs", "joy", dict(zu=(540, 900), huepf=True)), (weg - .05, None, "shock", "wow", dict(zu=(1130, 500))), (weg + .9, None, "up", "joy", dict(zu=(900, 300))),
            (FL.a + .1, (-230, 1150, .40), "hips", "think", dict(zu=(560, 600))), (flue, None, "up", "joy", dict(zu=(560, 700))), (ab + .1, (-190, 1085, .44), "fly", "joy", dict(zu=(900, 500), legs="fly", roll=14)), (eig, (-230, 1060, .44), "fly", "wow", dict(zu=(900, 600), legs="fly", roll=10)),
            (B1 + .1, (-330, 1150, .36), "shrug", "sad", dict(zu=(540, 800))), (sauer, None, "point", "think", dict(zu=(95, 700))), (drau, None, "hug", "sad", dict(zu=(1370, 700))), (maske, None, "point", "happy", dict(zu=(95, 700))), (anzu, None, "thumbs", "joy", dict(zu=(540, 800), huepf=True)), (spaz, None, "wave", "happy", dict(zu=(600, 800))),
            (B3 + .05, (540, 1180, .66), "shrug", "sad", dict(zu=(200, 700))), (sein, None, "up", "think", dict(zu=(720, 500))),
            (B4 + .1, (-130, 1100, .44), "think", "think", dict(zu=(700, 700))), (ja - .05, None, "point", "joy", dict(zu=(980, 700), huepf=True)), (wir, None, "point", "happy", dict(zu=(980, 700))), (FL[4] - .25, (200, 1150, .84), "up", "joy", dict(zu=(700, 500), legs="fly")), (FL("Ein", 1) if 0 else FL("kalter") - .15, None, "hug", "sad", dict(zu=(600, 700))), (FL.z - .7, (-150, 1140, .46), "hug", "wow", dict(zu=(980, 700))),
            (WO.a + .2, None, "think", "think", dict(zu=(980, 700))), (ven, None, "shock", "wow", dict(zu=(980, 700), huepf=True)), (ofen, None, "point", "think", dict(zu=(470, 1000))), (C0 + .05, (-330, 1160, .38), "side", "sad", dict(zu=(560, 1100))), (C1 + .05, (-210, 940, .46), "shock", "wow", dict(zu=(300, 1200), legs="fly")), (HAL, None, "up", "joy", dict(zu=(560, 300))), (rund, None, "point", "happy", dict(zu=(1300, 600))), (bod3 - .1, None, "point", "wow", dict(zu=(1100, 1100))),
            (C2 + .1, (-250, 1120, .42), "think", "happy", dict(zu=(300, 800))), (g27, None, "up", "joy", dict(zu=(560, 420), huepf=True)), (drk3, None, "point", "think", dict(zu=(320, 620))), (berg, None, "point", "wow", dict(zu=(330, 800))), (tsh - .05, None, "wave", "joy", dict(zu=(500, 700), huepf=True)), (SPL, (-250, 735, .36), "shock", "wow", dict(zu=(300, 1200))),
            (BA.a + .15, (-250, 1100, .42), "think", "think", dict(zu=(470, 800))), (faell, None, "shock", "wow", dict(zu=(540, 900))), (kann, None, "sad", "sad", dict(zu=(540, 700))), (D1 + .05, (330, 1180, .78), "think", "happy", dict(zu=(540, 300))), (holt + .1, None, "point", "joy", dict(zu=(900, 560))), (luftb, None, "point", "wow", dict(zu=(900, 560), huepf=True)),
            (D2 + .1, (-310, 1160, .40), "shock", "wow", dict(zu=(620, 800))), (D2b + .1, (-330, 1160, .36), "think", "think", dict(zu=(300, 800))), (schwer_, None, "point", "wow", dict(zu=(200, 900))), (steigt, None, "up", "joy", dict(zu=(980, 400), huepf=True)), (D3 + .1, (-330, 1160, .34), "point", "happy", dict(zu=(700, 600))),
            (D4 + .1, (-330, 1160, .36), "up", "wow", dict(zu=(470, 600))), (trag, None, "thumbs", "joy", dict(zu=(470, 800), huepf=True)), (acht, None, "point", "wow", dict(zu=(300, 600))), (haus, None, "point", "joy", dict(zu=(1100, 700))), (D5 + .1, (-330, 1160, .36), "point", "wow", dict(zu=(560, 800))), (atm2, None, "thumbs", "joy", dict(zu=(560, 800))), (beide, None, "up", "joy", dict(zu=(560, 700), huepf=True)),
            (D6 + .04, (170, 1180, .84), "talk", "joy", dict(zu=(700, 600), huepf=True)), (T - 1.15, "links", "wave", "happy", dict(zu=(900, 600)))]
    return dict(
        mood="upbeat", counter=None, theme=dict(titan="gold", flug="dusk", wolken="gold", ballon="gold"), trans=dict(flug="none", wolken="none", ballon="none"),
        scenes=dict(titan=titan, flug=flug, wolken=wolken, ballon=ballon), uhr=uhr, uhr_titel="STOPPUHR", uhr_rot=[(STOP, B2)],
        cam=[(0, (0, 0, 1.0))],
        shake=[(A2 + 1.3, 16), (spuer + .1, 18), (stehst, 20), (STOP, 18), (anzu, 12), (ven - .06, 16), (ofen, 14), (HAL, 24), (faell, 18), (luftb, 20), (dich, 18), (schwer_, 14), (haus, 8)], rumble=[(C1, HAL, 7), (B4 + .6, ja - .5, 5)], blur=[(C1, HAL - .2)], warp=[(.05, .5), (B4 + .6, .95), (B4 + 1.7, .95), (T - .5, .55)], flash=[(STOP, .25), (ven - .06, .16), (luftb - .05, .30)],
        oxi=oxi_plan(V, plan, hops=[BA[5] + .5, BA[5] + .95], spins=[], props=[["fluegel", flue + .1, B1 - .05], ["fluegel", FL[4] - .45, FL.z - .1], ["hemd", tsh - .15, T - .02]]),
        sfx=ton("planeten-k5", dazu=[(.02, "whoosh", .25)]))
