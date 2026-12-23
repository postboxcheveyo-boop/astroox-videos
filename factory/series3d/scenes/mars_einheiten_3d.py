"""mars-einheiten-3d: Die 125-Millionen-Dollar-Panne (Mars Climate Orbiter) im 3D-Look (23.12.2026).
Zum Wiederverwenden: sonde() Sonde am Rumpf verankert, dreht um den Rumpf · schub() Duesenstrahl mit Laenge in Pixeln · wand() bildfuellende Kulisse (kuechenwand, kontrollraum) · limb() Marsrand mit Hoehenlinien im Massstab · rechner() Taschenrechner mit leuchtender Anzeige · aepfel() 4,45 Aepfel."""
import math, os, cv2, numpy as np, bausteine, ablaeufe
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, cl, prop
sn, cs, pi = math.sin, math.cos, math.pi
_c = {}

# ------------------------------------------------------------------ Werkzeuge
def linie(P, W_, th, rgb, a=1.):
    if a < .02 or len(W_) < 2: return
    q = np.array([P.xy(x, y)[:2] for x, y in W_]) * 8; ov = P.img.copy() if a < .98 else P.img; cv2.polylines(ov, [q.astype(np.int32)], False, rgb[::-1], max(1, int(th * P.cam[2])), cv2.LINE_AA, 3); a < .98 and cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)
def weg(P, W_, k, rgb, th=9, strich=False, a=1.):
    """Bahn bis zum Anteil k; strich = gestrichelt (nur gedacht)"""
    n = int(len(W_) * cl(k))
    if n < 2: return
    if not strich: linie(P, W_[:n], th + 6, (12, 10, 34), .6 * a); linie(P, W_[:n], th, rgb, a); return
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(W_), axis=0).T))]
    for d in np.arange(0, L[n - 1] - 22, 42): i, j = np.searchsorted(L, d), np.searchsorted(L, d + 24); linie(P, W_[i:max(i + 2, j + 1)], th, rgb, a)
def sonde(P, x, y, s, rot=0., a=1., tint=(1, 1, 1), still=False, sh=.35, teil=None):
    """Mars Climate Orbiter, (x, y) = Mitte des Rumpfs, dreht um den Rumpf; Fluegel zeigt nach rechts"""
    q = prop("mco_still" if still or prop("mco")["n"] < 2 else "mco"); sp = q["spr"][int(P.t * 22) % q["n"]]; X, Y, z = P.xy(x, y); ax, ay = sp.w / 2 - 292, sp.h / 2 + 8
    if sh: S = sp.shadow(); S3.blit(P.img, S, X + 16 * s, Y + 30 * s, s * z * 4, rot, sh * a, (ax + 60) / 4, (ay + 60) / 4)
    S3.blit(P.img, sp, X, Y, s * z, rot, a, ax, ay, tint=tint)
def am(x, y, s, rot, dx, dy):
    """Punkt an der Sonde (dx, dy in Sprite-Pixeln ab Rumpfmitte) im Bild"""
    r = math.radians(rot); return x + s * (dx * cs(r) - dy * sn(r)), y + s * (dx * sn(r) + dy * cs(r))
def schub(P, x, y, wi, L, k=1., d=16):
    """Duesenstrahl: Laenge L in Pixeln, Richtung wi (Grad, 0 = rechts)"""
    if k < .03: return
    f = 1 + .05 * sn(P.t * 55) + .03 * sn(P.t * 91); u, v = cs(math.radians(wi)), sn(math.radians(wi)); L *= k * f
    P.trail([(x + u * L * (1 - i / 9), y + v * L * (1 - i / 9)) for i in range(10)], (255, 150, 70), d * 1.7, .8 * k); P.trail([(x + u * L * .72 * (1 - i / 9), y + v * L * .72 * (1 - i / 9)) for i in range(10)], (255, 235, 200), d * .75, k); P.halo(x + u * 8, y + v * 8, d * 3.2, (150, 210, 255), .8 * k)
def fuell(P, name, y, sc, dx=0.):
    """bildfuellende Kulisse, unten mit der letzten Zeile verlaengert"""
    sp = prop(name)["spr"][0]; X, Y, z = P.xy(540 + dx, y); S3.blit(P.img, sp, X, Y, sc * z); u = int(Y + sp.h * sc * z / 2 - 5); H, W = P.img.shape[:2]; l, r = max(0, int(X - sp.w * sc * z / 2)), min(W, int(X + sp.w * sc * z / 2))
    if 0 < u < H and r > l: P.img[u:, l:r] = P.img[u - 3:u, l:r].mean((0, 1)).astype(np.uint8)
def tiefe(P, y0=1130, k=.62):
    """unten sanft abdunkeln, damit der Untertitel ruhig liegt"""
    H = P.img.shape[0]; g = 1 - k * np.clip((np.arange(y0, H) - y0) / 260, 0, 1)[:, None, None]; P.img[y0:] = (P.img[y0:] * g).astype(np.uint8)
def himmel(P, oben, unten):
    x0, y0, _ = P.xy(-80, -500); x1, y1, _ = P.xy(1160, 2400); H, W = P.img.shape[:2]; l, r, o, u = max(0, int(x0)), min(W, int(x1)), max(0, int(y0)), min(H, int(y1))
    if r > l and u > o: g = np.clip(np.linspace(0, 1.45, H), 0, 1)[:, None] ** .9; P.img[o:u, l:r] = np.broadcast_to((np.array(oben[::-1]) * (1 - g) + np.array(unten[::-1]) * g)[o:u, None].astype(np.uint8), (u - o, r - l, 3))
def rechner(P, x, y, s, zeilen, k=1., rot=0., rgb=(20, 60, 40), an=(), t0=None, inn="pop"):
    """Taschenrechner; zeilen = 1 oder 2 Texte in der Anzeige; an = [(spalte, reihe, zeit)] Tasten leuchten beim Druecken"""
    P.p("taschenrechner", x, y, s, t0, None, rot=rot, inn=inn, sh=.45)
    if t0 is not None and P.t < t0 + .34: return
    r = math.radians(rot); q = lambda dx, dy: (x + s * (dx * cs(r) - dy * sn(r)), y + s * (dx * sn(r) + dy * cs(r))); n = len(zeilen); P.halo(*q(0, -351), 420 * s, (150, 255, 190), .16 * k)
    for i, z in enumerate(zeilen):
        if z: lcd(P, z, *q(0, -351 + ((i - .5) * 92 if n > 1 else 0)), (84 if n > 1 else 128) * s, rgb, rot, 545 * s)
    for i, j, tt in an:
        e = P.t - tt
        if 0 < e < .35: P.halo(*q((-1.02 + .68 * i) * 230.8, -(.56 - .64 * j) * 230.8), 150 * s, (255, 220, 120), 1 - e / .35)
def lcd(P, txt, x, y, sz, rgb, rot=0., mw=999):
    from PIL import Image, ImageDraw, ImageFont
    k = (txt, rgb)
    if k not in _c: f = ImageFont.truetype(S3.FONT if hasattr(S3, "FONT") else "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", 130); b = f.getbbox(txt); im = Image.new("RGBA", (b[2] + 20, 190), rgb + (0,)); ImageDraw.Draw(im).text((10, 95), txt, font=f, fill=rgb + (255,), anchor="lm"); _c[k] = S3.Spr(np.ascontiguousarray(np.array(im)[..., [2, 1, 0, 3]]))
    sp = _c[k]; X, Y, z = P.xy(x, y); S3.blit(P.img, sp, X, Y, min(sz / 130, mw / sp.w) * z, rot)
def aepfel(P, x, y, b, zeiten, frame=0):
    """4,45 Aepfel in einer Reihe, b = Breite pro Apfel; zeiten = Auftritt je Apfel (5)"""
    for i, tt in enumerate(zeiten): P.p("apfel" if i < 4 else "apfelstueck", x + b * (i + (.5 if i < 4 else .30)), y, b / 400, tt, None, frame=frame, inn="pop", sh=.3)
_m = {}
def mars_gross():
    if "m" not in _m:
        f = "/tmp/_mars_limb.png"
        if not os.path.exists(f):
            D = 6.; fov = 2 * math.degrees(math.atan(1.10 / math.sqrt(D * D - 1))); im = S3.PL.render_planet("mars", cam_dist=D, cam_lon=305, cam_lat=-8, fov=fov, sun_lon=305 - 24, sun_lat=46, spin=0, size=(2600, 2600), stars=0, rings=False); m = np.zeros((2600, 2600), np.uint8); cv2.circle(m, (1300, 1300), int(1300 / 1.10), 255, -1, cv2.LINE_AA); cv2.imwrite(f, np.dstack([np.minimum(im, m[..., None]), m]))
        _m["m"] = S3.Spr(cv2.imread(f, -1))
    return _m["m"]
KM, Y0, RM = 4.5, 1085, 1500      # 4,5 Pixel pro Kilometer; Boden bei y = 1085 in der Bildmitte
def hoch(km, x): return Y0 - km * KM + (RM + km * KM) - math.sqrt((RM + km * KM) ** 2 - (x - 540) ** 2)
def limb(P, rot=0., luft=1., glut=0.):
    """Marsrand mit Lufthuelle; Hoehen untereinander im Massstab"""
    for i in range(16): km = 6 + 6.5 * i; linie(P, [(x, hoch(km, x)) for x in range(-60, 1150, 40)], 34, (255, int(150 - 40 * glut), int(96 - 60 * glut)), luft * (.15 + .12 * glut) * (1 - i / 16) ** 1.2)
    sp = mars_gross(); X, Y, z = P.xy(540, Y0 + RM); S3.blit(P.img, sp, X, Y, RM / (1300 / 1.10) * z, rot)
def hlinie(P, km, k, rgb, th=8, strich=False, a=1.): weg(P, [(x, hoch(km, x)) for x in range(-40, 1130, 10)], k, rgb, th, strich, a)
def brocken(P, name, x, y, s, rot, a, tint): sp = prop(name)["spr"][0]; X, Y, z = P.xy(x, y); S3.blit(P.img, sp, X, Y, s * z, rot, a, tint=tint)
GLUT = (.55, .85, 1.75)      # BGR-Faerbung: glueht orange

def direct(V):
    Z = worte(V); T = V.dur; HO, ST_, DU, TE, EI, RE, FA, DR, AN, VE, WO = (Z[k] for k in ("hook", "start", "duesen", "teams", "einheit", "rezept", "faktor", "drift", "ankunft", "verglueht", "wort"))

    def hook(P, t, oxi):     # Flug mit Zaehler, dann knallt die Sonde in einen Taschenrechner, dann der Preis
        h = HO; ta, tb = h("scheiterte") - .12, h[1] - .14; Q = P.teil(h.a, ta, None, "links")
        if Q:
            u = cl((t + .3) / (ta + .3)); Q.planet("earth", lerp(150, -60, u), lerp(1010, 1120, u), lerp(270, 120, eout(u, 2)), lon=-60 + t * 6, lat=20, glow=(90, 160, 255)); Q.planet("mars", lerp(900, 880, u), lerp(640, 620, u), lerp(40, 120, u ** 1.6), lon=300 + t * 5, glow=(255, 130, 70))
            x, y, r = lerp(300, 375, eout(u, 2)), 885 - 25 * u + 9 * sn(t * 2), 5 + 3 * sn(t * 1.3); sonde(Q, x, y, .80, r)
            km = int(669e6 * ss(-.75, h("669") + .75, t)); Q.count(f"{km:,}".replace(",", "'"), 540, 305, 158, -1); Q.word("KILOMETER", 540, 455, 104, -.6, None, "cream", shine=.7)
        Q = P.teil(ta, tb, "rechts", "oben")
        if Q:
            hit = h("Umrechnung") + .04; e = t - hit; zit = 16 * math.exp(-6 * e) * sn(e * 60) if e > 0 else 0; Q.halo(560, 760, 620, (150, 110, 255), .35)
            rechner(Q, 630 + zit, 795, .70, ["669'000'000", "km"] if e < 0 else ["FEHLER!"], rot=5 + zit * .3, rgb=(20, 60, 40) if e < 0 else (200, 30, 24)); Q.word("UMRECHNUNG", 540, 255, 126, h("Umrechnung") - .22, None, "rot", inn="pop")
            if e < 0: k = ein((t - ta + .15) / (hit - ta + .15), 1.6); sonde(Q, lerp(-420, 330, k), lerp(250, 640, k), .50, lerp(-30, 6, k))
            else: sonde(Q, 330 - 420 * e, 640 - 120 * e + 820 * e * e, .50, 6 - 260 * e)
            Q.burst(450, 640, hit, 34, "spark", 520, .8, 5); Q.burst(330, 680, hit + .03, 9, "star", 260, .9, 6)
        Q = P.teil(tb, None, "unten")
        if Q:
            t0 = tb + .02; tz = h("rund") - .2; Q.halo(540, 820, 640, (120, 255, 150), .26); w = h("Dollar") - .02; e = max(0, t - w); Q.p("geldpalette", 540 + 5 * sn(t * 60) * (e > 0), 815, .92, t0, None, inn="drop", frame=0)
            if e > 0:      # Geld fliegt davon
                r = np.random.default_rng(4)
                for i in range(18): a_, q, w_ = r.uniform(-2.7, -.45), r.uniform(500, 1250), r.uniform(-300, 300); Q.p("geldstapel", 540 + 260 * r.uniform(-1, 1) + cs(a_) * q * e, 620 + sn(a_) * q * e + 700 * e * e, r.uniform(.20, .36), None, rot=w_ * e, sh=.2, frame=i * 3, a=cl(e / .06))
            v = 125e6 * ss(h("rund") - .1, h("Millionen", 2) + .15, t); Q.count(f"{int(v):,}".replace(",", "'"), 540, 270, 150, tz, None, "gold"); Q.word("PREIS", 540, 320, 190, h("Preis") - .1, tz - .25, "cream"); Q.word("DOLLAR", 540, 400, 96, tz + .1, None, "cream")
        oxi()

    def start(P, t, oxi):     # Delta II hebt ab, Dezember 1998
        h = ST_; himmel(P, (54, 120, 205), (176, 214, 244)); P.wolken(50, 330, 700, 5, .75, 1.); P.p("startplatz", 540, 1375, 1.12, None, sh=0); go = h("Climate") + .05; e = max(0, t - go); up = 210 * e * e + 24 * e; b = ss(h.a + .15, h.a + .5, t)
        P.p("startturm", 160, 730, .66, None, sh=.25); x = 420 + 3 * sn(t * 70) * b * (e < .5); y = 790 - up; P.halo(x, y + 400, 330, (255, 190, 90), .8 * b); r = np.random.default_rng(3)
        for i in range(34):      # Rauch quillt zu beiden Seiten
            q = (t - h.a - .1 - .045 * i) / r.uniform(.9, 1.5); w = r.uniform(-1, 1); s = r.uniform(.35, .75)
            if 0 < q < 1: X, Y, z = P.xy(420 + w * 560 * eout(q, 2), 1085 - 90 * r.uniform(0, 1) * q); S3.blit(P.img, prop("wolke")["spr"][0], X, Y, s * z * (.35 + .9 * q), 0, .92 * (1 - q) ** 1.1, tint=(.94, .97, 1.0))
        P.p("delta2", x, y, .66, None, sh=.2); P.word("1998", 800, 330, 190, h.a + .12, None, "gold"); P.tag("11. Dezember", 800, 465, 52, "dunkel", h.a + .3); P.tag("Mars Climate Orbiter", 795, 610, 46, "orange", h("Climate") - .1, rot=-3); P.pfeil(640, 555, 505, 505, 10, (90, 190, 255), cl((t - h("Climate") - .15) / .2) * (up < 60)); tiefe(P, 1140, .45)
        oxi()

    def duesen(P, t, oxi):     # nur ein Fluegel: Sonnenlicht dreht die Sonde, kleine Duesen drehen sie zurueck
        h = DU; t1 = h("muss") - .05; x, y, s = 470, 760, .66; tj = h("fast"); P.sonne(950, 330, 92); zy = .62
        sch = 27 * ss(h("sitzt") - .1, t1 + .1, t); k = 0.
        if t > tj:
            u = (t - tj) / zy; n = int(u); f = u - n; sch = 27 * (1 - ss(.12, .55, f)) if n >= 0 else 27; sch = 27 * ss(.62, 1., f) if f > .62 else sch; k = ss(.05, .14, f) * (1 - ss(.42, .58, f))
        r = sch + 1.5 * sn(t * 2)
        for i in range(5):      # Lichtteilchen druecken auf den Fluegel
            for j in range(3):
                q = (t * .85 + i * .2 + j * .33) % 1; dst = am(x, y, s, r, 230 + 100 * i, -150 + 10 * j); X_, Y_ = lerp(905, dst[0], q), lerp(410, dst[1], q); P.trail([(X_ - (dst[0] - 905) * .07 * m, Y_ - (dst[1] - 410) * .09 * m) for m in (2, 1, 0)], (110, 225, 255), 9, .95 * sn(pi * q))
        g = ss(h("nur") - .1, h("nur") + .2, t) * (1 - ss(tj - .3, tj, t))
        if g > .02:      # hier fehlt der zweite Fluegel
            for i in range(3): a_ = [am(x, y, s, r, -(150 + 180 * i + dx), dy) for dx, dy in ((0, -230), (165, -230), (165, 55), (0, 55), (0, -230))]; W_ = [(lerp(a_[m][0], a_[m + 1][0], q), lerp(a_[m][1], a_[m + 1][1], q)) for m in range(4) for q in np.linspace(0, 1, 30)]; weg(P, W_, 1, (190, 205, 255), 6, True, g)
            P.word("?", *am(x, y, s, r, -400, -80), 170, h("nur") - .05, tj - .35, "eis", inn="pop")
        if k > .02: schub(P, *am(x, y, s, r, 205, -140), r, 200, k, 22); schub(P, *am(x, y, s, r, -205, 200), 180 + r, 200, k, 22)      # Gegendrehung: oben nach rechts, unten nach links ausstossen
        sonde(P, x, y, s, r, still=True); P.tag("Solarpanel", *am(x, y, s, r, 440, 60), 50, "blau", h("Solarpanel") - .05, h("nur") - .1); P.word("NUR EINE SEITE", 435, 290, 106, h("nur") - .1, t1 - .1, "cream", maxw=730)
        if sch > 3 and t < tj: a0 = np.linspace(-.9, .5, 26); W_ = [(x + 390 * cs(q), y + 390 * sn(q)) for q in a0]; m = cl((t - h("sitzt")) / .5); weg(P, W_, m, (255, 170, 70), 11); q = W_[max(1, int(25 * m))]; q0 = W_[max(0, int(25 * m) - 2)]; m > .2 and P.pfeil(q0[0], q0[1], q[0] - (q[1] - q0[1]) * .4, q[1] + 16, 12, (70, 170, 255))
        if t > tj: n = int((t - tj) / zy) + 1; P.word("TAG", 330, 300, 150, tj - .05, None, "gold", inn="pop"); P.count(str(n), 570, 300, 170, tj + zy * (n - 1), None, "cream"); P.tag("kleine Düsen", 640, 1080, 54, "blau", h("kleine") - .05)
        oxi()

    def teams(P, t, oxi):     # Firma rechnet, NASA steuert
        h = TE; t1 = h[1] - .14; Q = P.teil(h.a, t1, None, "links")
        if Q:
            Q.p("boden_wiese", 390, 1040, .92, None, sh=0); Q.p("firmenhaus", 370, 735, .92, h.a + .02, None, inn="drop", frame=0); tr = h("berechnet") - .15; q = ss(tr - .1, tr + .3, t)
            y = 600; x = 800 + 700 * ein((t - tr + .15) / .4, 2); k = .5 + .5 * sn(t * 9); mx, my = am(x - 60, y, .30, 0, -205, -118); schub(Q, mx, my, 180, 110, .35 + .65 * k, 13); sonde(Q, x - 60, y, .30, 0); Q.word("WIE STARK?", 540, 285, 130, h("stark") - .1, h("Firma") - .1, "gold")
            Q.p("computer_alt", 800, 860, .92, tr, None, frame=0, inn="drop"); Q.word("LOCKHEED", 540, 262, 138, h("Lockheed") - .12, None, "cream"); Q.word("MARTIN", 540, 392, 118, h("Martin") - .12, None, "cream")
            r = np.random.default_rng(2)
            for i in range(9):      # Zahlen steigen aus dem Rechner
                u = ((t - tr) * .7 + i / 9) % 1; t > tr + .3 and Q.label(f"{r.uniform(.2, 4.9):.1f}".replace(".", ","), 700 + 200 * r.uniform(0, 1) + 14 * sn(t * 3 + i), 745 - 230 * u, 44, (140, 255, 170), d=1.) if sn(pi * u) > .25 else r.uniform() + r.uniform()
        Q = P.teil(t1, None, "rechts")
        if Q:
            Q.p("boden_wueste", 330, 1050, .86, None, sh=0); Q.p("nasahaus", 300, 800, .82, None, frame=int(8 + 6 * sn(t * 1.5))); Q.planet("mars", 900, 420, 118, lon=300 + t * 8, glow=(255, 130, 70)); W_ = [((1 - u) ** 2 * -40 + 2 * u * (1 - u) * 420 + u * u * 800, (1 - u) ** 2 * 500 + 2 * u * (1 - u) * 405 + u * u * 425) for u in np.linspace(0, 1, 80)]; k = ss(h.a, h.z + .4, t); k = .30 + .42 * ss(t1, h.z, t); weg(Q, W_, 1, (190, 200, 255), 6, True, .7); weg(Q, W_, k, (120, 235, 160), 10); i = int(79 * k)
            for q in range(5): u = (t * 1.1 + q / 5) % 1; a_, b_ = (372, 668), (W_[i][0], W_[i][1] + 40); Q.halo(lerp(a_[0], b_[0], u), lerp(a_[1], b_[1], u), 30, (110, 210, 255), .95 * sn(pi * u))
            sonde(Q, *W_[i], .24, -4)
            Q.p("ingenieurin_point", 700, 1130, 1.05, h("Ingenieure") - .25, None, anchor="foot", inn="drop"); Q.word("NASA", 400, 285, 190, h("NASA") - .15, None, "blau")
        oxi()

    def blatt(P, x, y, s, t, t0, tz, tq, rot=-3.):      # Messblatt: Zahl steht da, die Einheit fehlt
        P.p("messblatt", x, y, s, None, rot=rot); z = (x + 3, y - 64 * s)
        if t > tz: k = back((t - tz) / .3, 2.2); lcd(P, "1,0", *z, 190 * s * k, (30, 60, 150), rot)
        if t > tq: p = .5 + .5 * sn(t * 8); P.halo(x + 9, y + 172 * s, 230 * s, (255, 90, 60), .10 + .12 * p); lcd(P, "Einheit: ?", x + 9, y + 172 * s, 92 * s * (1 + .05 * p) * back((t - tq) / .3, 2), (205, 40, 30), rot)

    def einheit(P, t, oxi):     # gleiche Zahl, zwei Einheiten
        h = EI; t1 = h[1] - .14; P.halo(540, 700, 480, (120, 230, 255), .30); blatt(P, 540, 700, .62, t, h.a, h("Das") - .05, h("Werte") - .1, 0); w = h("Pfund") - .02; n = h("Newton") - .02; m = h("metrisch") - .08
        for i in range(9):      # Werte fliegen aus Denver aufs Blatt
            u = (t - h.a - .25 - .24 * i) / .75
            if 0 < u < 1: X_, Y_ = lerp(120, 540, u), lerp(960, 655, u) - 330 * sn(pi * u) * (1 - .35 * u); P.halo(X_, Y_, 66, (90, 230, 255), .55 * sn(pi * u)); P.tag(("0,8", "1,3", "0,4", "2,1", "1,7", "0,9", "1,2", "0,6", "1,0")[i], X_, Y_, 50 * (.5 + .5 * sn(pi * u)), "blau", None, rot=20 * (.5 - u))
        P.p("ingenieur_talk" if h("Nur") < t < t1 else "ingenieur_idle", 160, 1130, 1.0, None, anchor="foot"); P.tag("Denver", 165, 1105, 42, "orange", h.a + .3); P.word("PFUND", 255, 292, 150, w - .1, None, "gold", maxw=430); P.p("pfundgewicht", 160, 480, .40, w - .05, None, inn="drop", frame=0)
        P.p("ingenieurin_talk", 920, 1130, 1.0, t1, None, anchor="foot", inn="drop"); P.tag("Pasadena", 910, 1105, 42, "blau", t1 + .3); P.tag("metrisch", 900, 480, 48, "blau", m, n - .1); P.word("NEWTON", 800, 292, 150, n - .1, None, "blau", maxw=470); P.p("apfel", 920, 480, .34, n - .02, None, inn="drop", frame=0)
        oxi()

    def rezept(P, t, oxi):     # 200 Zucker: Schaelchen oder Berg (im Massstab)
        h = RE; tb, tc = h("Gramm") - .12, h[2] - .14; Q = P.teil(h.a, tc, None, "links")
        if Q:
            fuell(Q, "kuechenwand", 800, 1.17); k = ss(tb - .15, tb + .2, t); yy = 1135
            Q.p("koch_think" if t < h("Pfund") + .1 else "koch_shock", lerp(800, 430, k), yy + 22 - 60 * k, lerp(1.22, .80, k), None, anchor="foot", sh=.3)
            Q.p("rezeptkarte", 345, 745, .74, h("Rezept") - .2, tb - .05, rot=-4, inn="drop"); z = h("200") - .1; q = cl((t - z) / .15) * (1 - ss(tb - .15, tb, t)); Q.halo(350, 838, 360 * (1 + .08 * sn(t * 9)), (255, 210, 80), .38 * q); Q.word("200 WAS?", 540, 300, 150, h("Zucker") - .1, tb - .1, "cream")
            Q.p("zuckerschale", 118, yy - 40, .25, tb + .05, None, inn="drop"); w = h("Pfund") - .06; Q.p("zuckerberg", 705, yy - 290, .60, w, None, inn="drop", sh=.35); Q.tag("200 Gramm", 178, 900, 48, "blau", h("Gramm") + .02); Q.tag("200 Pfund Zucker", 690, 400, 62, "rot", w + .18, rot=-3); Q.burst(705, yy - 20, w + .28, 40, "ice", 620, .9, 4)
            tiefe(Q, 1150, .5)
        Q = P.teil(tc, None, "rechts")
        if Q:      # beide schauen auf die Zahl, niemand fragt
            blatt(Q, 540, 700, .62, t, 0, 0, 0, 0); Q.p("ingenieur_idle", 200, 1130, 1.0, None, anchor="foot"); Q.p("ingenieurin_idle", 880, 1130, 1.0, None, anchor="foot"); Q.blase("Pfund!", 205, 500, 54, h("Keiner") + .05, None, -1); Q.blase("Newton!", 860, 500, 50, h("hakt"), None, 1); Q.word("KEINER FRAGT", 540, 290, 128, h("Keiner") - .05, None, "rot")
        oxi()

    def faktor(P, t, oxi):     # Strahl und Aepfel im Verhaeltnis 1 : 4,45
        h = FA; E = 100; x0 = 345; y1, y2 = 880, 500; go = h("Düsenstoss") - .05; g = h("4,5") - .05; n = h("Navigation") - .25; z = 4 * sn(t * 50) * (t > go) * (1 - ss(h.z - .5, h.z - .2, t))
        k1 = ss(go, go + .2, t); L = lerp(E, E * 4.45, eout((t - g) / .45, 3) if t > g else 0)
        P.halo(210, y1, 340, (255, 150, 80), .35); schub(P, x0 - 5 + z, y1 - 60, 0, L, k1, 34); X, Y, zz = P.xy(210 + z, y1); S3.blit(P.img, prop("mco_rumpf")["spr"][0], X, Y, .66 * zz); P.tag("so war es", 215, y1 + 215, 50, "rot", go + .1)
        aepfel(P, x0, y1 + 75, E, [go + .15] + [g + .06 + .08 * i for i in range(4)]); P.word("4,5 x", 590, y1 - 195, 165, g, None, "rot", inn="pop")
        Q = P.teil(n, None, "oben")
        if Q: schub(Q, x0 - 105, y2 - 45, 0, E, 1, 30); X, Y, zz = Q.xy(200, y2); S3.blit(Q.img, prop("mco_rumpf")["spr"][0], X, Y, .46 * zz); Q.p("apfel", x0 - 100 + E * .5, y2 + 55, E / 400, None, frame=0); Q.tag("so dachte die Navigation", 370, y2 - 195, 48, "blau", None); Q.p("ingenieurin_think", 905, y2 + 150, .74, None, anchor="foot", flip=True)
        else: P.word("JEDER STOSS", 540, 330, 135, h("Jeder") - .15, h("stärker") - .3, "cream"); P.word("STÄRKER!", 540, 330, 170, h("stärker") - .1, n - .2, "gold")
        oxi()

    # Bahn von der Erde (Radius 1) zum Mars (1,5), Sonne in der Mitte; echte Halbellipse, die Abweichung ist uebertrieben
    CX, CY, RE_ = 540, 480, 185
    def bahn(k, n=120):
        a = 1.25; e = .2; W_ = []
        for u in np.linspace(0, 1, n): f = pi * u; r = a * (1 - e * e) / (1 + e * cs(f)); r *= 1 - k * u ** 2.2; w = math.radians(200) - f; W_.append((CX + RE_ * r * cs(w) * 1.42, CY + RE_ * r * sn(w)))
        return W_
    def drift(P, t, oxi):     # Kontrollraum mit Flugbahn, dann Hinweise, dann naehert sich der Mars
        h = DR; tb, tc = h[1] - .14, h[2] - .32; Q = P.teil(h.a, tb, None, "links")
        if Q:
            fuell(Q, "kontrollraum", 832, 1.02); A, B = bahn(0), bahn(.17); u = ss(h.a + .2, tb - .1, t); Q.sonne(CX, CY, 34)
            for R_ in (1., 1.5): linie(Q, [(CX + RE_ * R_ * cs(w) * 1.42, CY + RE_ * R_ * sn(w)) for w in np.linspace(0, 2 * pi, 90)], 3, (110, 130, 190), .7)
            Q.planet("earth", *A[0], 24, lon=0); Q.planet("mars", *A[-1], 26, lon=300, glow=(255, 120, 60)); weg(Q, A, 1, (110, 240, 150), 6, True); weg(Q, B, u, (255, 90, 70), 9); i = int(119 * u); sonde(Q, *B[i], .17, -20, sh=0); m = int(9.4 * u); Q.tag(("DEZ 98", "JAN 99", "FEB 99", "MÄR 99", "APR 99", "MAI 99", "JUN 99", "JUL 99", "AUG 99", "SEP 99")[m], 175, 185, 44, "dunkel", None)
            Q.tag("geplant", 390, 792, 40, "gruen", h.a + .5); Q.tag("wirklich", 700, 792, 40, "rot", h("driftet")); Q.label("Abweichung stark übertrieben", 540, 850, 40, (215, 225, 255)); Q.word("VOM KURS AB!", 400, 1010, 128, h("vom") - .1, None, "rot", maxw=690, inn="pop"); tiefe(Q, 1150, .5)
        Q = P.teil(tb, tc, "rechts", "oben")
        if Q:
            Q.p("ingenieur_think", 330, 1130, 1.08, None, anchor="foot"); Q.p("ingenieurin_think", 760, 1130, 1.02, None, anchor="foot", flip=True, phase=.7); d = h("Hinweise") - .1
            for i, (x, y, r_, dt) in enumerate(((190, 500, -10, 0), (540, 460, 4, .16), (890, 500, 12, .32))): Q.p("envelope", x, y, .66, d + dt, None, rot=r_, frame=0, inn="drop"); Q.tag("Seltsam …" if i == 0 else "Kurs?" if i == 1 else "Hm …", x, y + 102, 42, "rot", d + dt + .2, rot=r_ * .4)
            Q.word("HINWEISE", 540, 300, 150, d - .08, h("niemand") - .15, "gold"); Q.word("URSACHE: ?", 540, 300, 145, h("findet") - .1, None, "cream")
            for i in range(3): w = h("niemand") + .3 * i; Q.word("?", (120, 960, 545)[i], (740, 740, 760)[i], 120, w, None, "eis", inn="pop")
        Q = P.teil(tc, None, "unten")
        if Q:      # unterwegs: gruen am Mars vorbei, rot mitten hinein
            Q.planet("mars", 880, 600, 200, lon=300 + t * 6, glow=(255, 120, 60)); u = cl((t - tc) / (h.z - tc)); qb = lambda a, b, c: [((1 - q) ** 2 * a[0] + 2 * q * (1 - q) * b[0] + q * q * c[0], (1 - q) ** 2 * a[1] + 2 * q * (1 - q) * b[1] + q * q * c[1]) for q in np.linspace(0, 1, 100)]; A = qb((60, 880), (620, 430), (1010, 330)); B = qb((60, 892), (560, 560), (735, 475)); weg(Q, A, 1, (110, 240, 150), 8, True); weg(Q, B, .62 + .32 * u, (255, 80, 60), 10); i = int(99 * (.62 + .32 * u)); sonde(Q, *B[i], .26, -14); Q.tag("Plan", 880, 292, 46, "gruen", tc + .15)
        oxi()

    def ankunft(P, t, oxi):     # Jubel im Kontrollraum, dann die wahre Hoehe
        h = AN; tb = h[1] - .14; Q = P.teil(h.a, tb, None, "oben")
        if Q:
            fuell(Q, "kontrollraum", 832, 1.02); u = ss(h.a, tb, t); Q.planet("mars", 700, 560, lerp(120, 230, u), lon=300 + t * 6, glow=(255, 120, 60)); sonde(Q, lerp(90, 330, u), lerp(700, 480, u), .30, -18); Q.word("23.9.1999", 540, 215, 110, h("September") - .05, None, "gold", stag=.03)
            Q.p("ingenieur_cheer", 250, 1140, .98, h("Ankunft") - .15, None, anchor="foot", inn="pop"); Q.p("ingenieurin_cheer", 560, 1140, .94, h("Ankunft") + .02, None, anchor="foot", inn="pop", phase=.6); Q.burst(420, 640, h("Mars") - .05, 34, "confetti", 480, 1.2, 4); tiefe(Q, 1150, .5)
        Q = P.teil(tb, None, "unten")
        if Q: diagramm(Q, t, h)
        oxi()
    def diagramm(P, t, h, vz=0., teil2=False):
        u150, u60 = AN("150") - .12, AN("60") - .08; ta = AN("Tatsächlich"); g = VE("85") - .12; gl = ss(g, g + .8, t) if teil2 else 0
        limb(P, (t - AN[1]) * 1.2, 1., gl); k = eout((t - u150) / .5, 2) if t > u150 else 0; hlinie(P, 150, k, (110, 240, 150), 8, True); P.tag("Plan: 150 km", 650, hoch(150, 650) + 54, 52, "gruen", ta - .15)
        if t < ta:      # Hoehe wird vom Boden aus gemessen
            v = ss(AN[1] - .25, u150 + .1, t); am2 = 1 - ss(ta - .3, ta, t); xm = 560; y_ = hoch(150 * v, xm); linie(P, [(xm, hoch(0, xm)), (xm, y_ + 14)], 9, (255, 226, 150), am2); P.pfeil(xm, y_ + 60, xm, y_ + 8, 12, (150, 226, 255), am2); P.tag(f"{int(150 * v)} km", xm + 130, y_ + 80, 56, "gold", AN[1] - .3, ta - .3)
            for i in range(7): q = (t * 1.1 + i / 7) % 1; P.halo(xm, lerp(hoch(0, xm), y_, q), 34, (255, 226, 150), .8 * am2 * sn(pi * q))
        x = 90 + 205 * max(0, t - AN[1]) if t < ta else 90 + 205 * (ta - AN[1]) + 60 * (t - ta); xg = (x - 60) % 1500 if t < ta else x; a = 1 - .55 * ss(ta - .1, ta + .2, t)
        if t < ta + .1 or not teil2: sonde(P, lerp(60, 370, eout((t - AN[1]) / 2.6, 2)) + 14 * max(0, t - ta), hoch(150, 540) - 6 + (0 if t < ta else 0), .24, 6, a if t > ta else 1, sh=.2) if t > AN[1] - .1 else None
        f = eout((t - ta) / .45, 3) if t > ta else 0
        if f > 0:      # echte Hoehe
            hlinie(P, 60, f, (255, 90, 70), 8); xx = lerp(-160, 620, eout((t - ta) / (VE.a - ta), 2)) if not teil2 else 620 + 26 * (t - VE.a); hz = gl; zit = 7 * hz * sn(t * 62); y = hoch(60, xx)
            if hz > .03: P.komet(xx - 14, y + zit, 74 * (.6 + .6 * hz), 172, .95 * hz, False, None, 6.); P.halo(xx, y, 230, (255, 140, 60), .75 * hz)
            m = tuple(lerp(1, q, hz * (.75 + .25 * sn(t * 21))) for q in GLUT); sonde(P, xx, y + zit, .30, 8 + 5 * hz * sn(t * 40), 1, m, sh=.25 * (1 - hz)); P.tag("Echt: 60 km", 210, hoch(60, 230) - 4, 58, "rot", u60 - .1)
        for km in (0, 50, 100, 150): P.label(f"{km} km" if km else "Boden", 960, hoch(km, 960) + (4 if km else -30), 42, (255, 236, 220)); linie(P, [(1036, hoch(km, 1040)), (1072, hoch(km, 1072))], 5, (255, 236, 220))

    def verglueht(P, t, oxi):     # zu tief: glueht, verschwindet hinter dem Mars, Funkstille
        h = VE; tb, tc = h[1] - .14, h("meldet") - .06; Q = P.teil(h.a, tb, None, "links")
        if Q:
            diagramm(Q, t, AN, 0, True); g = h("85") - .12; hlinie(Q, 85, eout((t - g) / .4, 2) if t > g else 0, (255, 200, 80), 12); Q.tag("Minimum: 85 km", 300, hoch(85, 300) - 54, 54, "gold", g + .1); Q.word("ZU TIEF!", 560, 262, 170, h("überlebt") - .05, None, "rot"); w = h("nicht") - .05; e = t - w
            if e > 0: x, y = 620 + 26 * (t - h.a), hoch(60, 640); Q.halo(x, y, 420, (255, 190, 90), .8 * math.exp(-3 * e)); Q.burst(x, y - 10, w, 60, "spark", 560, 1., 8); Q.burst(x - 60, y, w + .25, 40, "spark", 460, .9, 9)
        Q = P.teil(tb, tc, "rechts", "links")
        if Q:      # hinter den Mars
            gl = h("hinter") + .05; q = lerp(0, 1, cl((t - tb) / (gl - tb))) if t < gl else 1 + (t - gl) * 1.6; f = lambda q: (lerp(215, 440, q), lerp(585, 452, q) - 14 * sn(pi * q)) if q < 1 else (440 + 420 * (q - 1), 452 + 240 * (q - 1)); g = lerp(.75, 1., cl(q)) * (1 - ss(1.25, 1.35, q)); T_ = [f(q - .035 * i) for i in range(16, -1, -1)]; g > .02 and Q.trail(T_, (70, 150, 255), 24, g); g > .02 and Q.halo(*f(q), 120, (255, 170, 80), .95 * g); q < 1.2 and sonde(Q, *f(q), .17, -20, 1, tuple(lerp(1, v, g) for v in GLUT), sh=0); Q.planet("mars", 700, 640, 330, lon=300 + t * 5, glow=(255, 120, 60)); Q.word("WEG?", 255, 300, 170, h("hinter") + .2, None, "cream", inn="pop")
        Q = P.teil(tc, None, "rechts")
        if Q:
            fuell(Q, "kontrollraum", 832, 1.02); w = h("nie") - .05; am_ = 1 - ss(h("sich") - .05, w, t); W_ = [(x, 545 + am_ * 120 * sn(x * .055 + t * 16) * sn(x * .013 - t * 5) + 3 * sn(x * .4 + t * 40)) for x in range(80, 1002, 6)]; ro = am_ < .1; linie(Q, W_, 18, (255, 80, 60) if ro else (90, 255, 150), .25); linie(Q, W_, 7, (255, 110, 90) if ro else (130, 255, 170)); Q.word("KEIN SIGNAL", 540, 330, 132, w, None, "rot", inn="pop")
            Q.p("ingenieur_shock" if t < w + .1 else "ingenieur_sad", 800, 1140, .95, None, anchor="foot"); Q.p("ingenieurin_shock" if t < w + .3 else "ingenieurin_sad", 975, 1140, .90, None, anchor="foot", phase=.5); z = h("Pfund") - .1; Q.p("pfundgewicht", 580, 905, .50, z, None, inn="drop", frame=0); Q.burst(580, 1040, z + .28, 24, "spark", 380, .7, 3); tiefe(Q, 1150, .5)
        oxi()

    def wort(P, t, oxi):     # mal 4,45: dann stimmt die Waage
        h = WO; m = h("mal") - .04; f = h("4,45") - .06; P.halo(300, 740, 480, (150, 255, 200), .22); zl = ["1 Pfund", "= ? Newton"] if t < m else ["1", "x"] if t < f + .1 else ["1 x 4,45", "="] if t < f + .5 else ["1 Pfund =", "4,45 Newton"]
        rechner(P, 285, 760, .60, zl, rot=-4, an=[(3, 1, m), (0, 2, f), (1, 4, f + .12), (0, 2, f + .24), (1, 2, f + .36), (3, 4, f + .5)])
        z0 = h("einzige") - .1; g = lerp(-11, 0, back((t - f - .55) / .6, 2.) if t > f + .55 else 0); cx, cy, L = 778, 965, 205; r = math.radians(g); P.p("wippe_fuss", cx, cy + 88, .46, None); P.p("wippe_brett", cx, cy, .50, None, rot=g)
        pt = lambda d: (cx + d * cs(r), cy + d * sn(r)); a_ = pt(-165); P.p("pfundgewicht", a_[0], a_[1] - 88, .30, z0, None, inn="drop", frame=0, rot=g); b = 62
        for i in range(5): tt = z0 + .2 if i == 0 else f + .05 + .11 * i; dx, dy = ((120, 0), (182, 0), (243, 0), (151, 52), (208, 50))[i]; q = pt(dx); P.p("apfel" if i < 4 else "apfelstueck", q[0] + dy * sn(r), q[1] - 42 - dy * cs(r), b / 400, tt, None, frame=0, inn="drop", rot=g, sh=.25)
        P.word("UMRECHNEN!", 540, 285, 135, h("Umrechnung") - .1, m - .1, "cream"); P.word("x 4,45", 540, 300, 210, m, None, "gold"); P.tag("1 Newton = etwa 1 Apfel", 800, 1125, 34, "blau", z0 + .4)
        gt = h("gerettet") - .2
        if t > gt: u = (t - gt) / (T - gt); X_ = lerp(1250, 720, eout(u, 2)); P.planet("mars", 860, 590, 92, lon=300 + t * 8, glow=(255, 120, 60), a=cl((t - gt) / .3)) if False else None; w = -2.6 + 1.5 * (t - gt); sx, sy = 800 + 150 * cs(w), 610 + 62 * sn(w); vorn = sn(w) > 0; k = back((t - gt) / .4, 1.6); draw = lambda: sonde(P, sx, sy, .17 * k, -10, sh=0); not vorn and draw(); P.planet("mars", 800, 610, 96 * k, lon=300 + t * 8, glow=(255, 120, 60)); vorn and draw()
        P.burst(800, 900, f + 1.0, 40, "confetti", 560, 1.3, 6)
        oxi()

    return dict(
        mood="suspense", counter=None, theme=dict(hook="space", start="cold", duesen="dusk", teams="teal", einheit="rose", rezept="gold", faktor="deep", drift="space", ankunft="deep", verglueht="deep", wort="teal"), trans=dict(start="left", duesen="up", teams="right", einheit="left", rezept="left", faktor="right", drift="left", ankunft="left", verglueht="none", wort="left"),
        scenes=dict(hook=hook, start=start, duesen=duesen, teams=teams, einheit=einheit, rezept=rezept, faktor=faktor, drift=drift, ankunft=ankunft, verglueht=verglueht, wort=wort),
        cam=[(0, (0, 0, 1.0)), (HO("Umrechnung"), (0, 0, 1.0)), (HO[1] - .2, (0, 0, 1.04)), (HO[1] + .2, (0, 0, 1.0)), (ST_.a, (0, 0, 1.0)), (ST_.z, (0, 0, 1.03)), (DU.a + .2, (0, 0, 1.0)), (VE.a, (0, 0, 1.0)), (VE[1] - .2, (0, 0, 1.05)), (VE[1] + .1, (0, 0, 1.0)), (WO.a, (0, 0, 1.0)), (T, (0, 0, 1.02))],
        shake=[(HO("Umrechnung") + .04, 14), (HO[1] + .16, 12), (RE("Pfund") + .24, 16), (VE("nicht") - .05, 12), (VE("Pfund") + .2, 9)], blur=[], warp=[(.02, 1.6)], flash=[(HO("Umrechnung") + .04, .35)],
        oxi=oxi_plan(V, [(HO.a, "links", "side", "wow", dict(zu=(560, 700))), (HO("scheiterte"), (130, 1165, .42), "shock", "wow", dict(zu=(500, 600))), (HO[1], (130, 1165, .44), "think", "sad", dict(zu=(540, 800))), (HO("Dollar"), None, "shock", "wow", dict(zu=(540, 700), huepf=True)),
                         (ST_.a, (930, 1165, .46), "wave", "joy", dict(zu=(420, 700))), (ST_("startet") - .2, None, "up", "wow", dict(zu=(420, 300))),
                         (DU.a, (130, 1165, .42), "side", "think", dict(zu=(600, 720))), (DU("fast"), None, "up", "joy", dict(zu=(470, 760))),
                         (TE.a, (130, 1165, .42), "side", "happy", dict(zu=(600, 800))), (TE("berechnet"), None, "point", "happy", dict(zu=(800, 850))), (TE[1], (940, 1165, .44), "sideL", "happy", dict(zu=(500, 700))),
                         (EI.a, (540, 1165, .36), "think", "think", dict(zu=(300, 700))), (EI("Pfund"), None, "point", "happy", dict(zu=(800, 500))), (EI("Newton"), None, "shrug", "wow", dict(zu=(800, 460))),
                         (RE.a, (560, 1165, .42), "pointL", "think", dict(zu=(345, 760))), (RE("Pfund"), (930, 1165, .46), "shock", "wow", dict(zu=(640, 700))), (RE[2] - .1, (540, 1165, .44), "shrug", "sad", dict(zu=(540, 640))),
                         (FA.a, (965, 1165, .40), "sideL", "wow", dict(zu=(500, 860))), (FA("4,5"), None, "shock", "wow", dict(zu=(600, 860), huepf=True)), (FA("Navigation"), None, "think", "think", dict(zu=(700, 500))),
                         (DR.a, (900, 1165, .42), "pointL", "think", dict(zu=(540, 500))), (DR[1], (535, 1165, .42), "up", "think", dict(zu=(540, 500))), (DR[2] - .28, (300, 1185, .64), "talk", "think", dict(zu=(700, 620), huepf=True)),
                         (AN.a, (900, 1165, .46), "wave", "joy", dict(zu=(600, 600))), (AN[1], (110, 1165, .36), "side", "happy", dict(zu=(560, 420))), (AN("Tatsächlich"), None, "shock", "wow", dict(zu=(600, 800), huepf=True)),
                         (VE.a, (110, 1165, .36), "shock", "sad", dict(zu=(640, 780))), (VE[1], (150, 1165, .44), "side", "wow", dict(zu=(600, 600))), (VE("und"), (200, 1165, .44), "sad", "sad", dict(zu=(560, 500))), (VE[2] - .28, "gross_links", "talk", "wow", dict(zu=(700, 850), huepf=True)),
                         (WO.a, (530, 1165, .34), "shrug", "sad", dict(zu=(285, 600))), (WO("mal"), None, "point", "happy", dict(zu=(800, 900))), (WO("4,45") + .7, None, "thumbs", "joy", dict(zu=(700, 800), huepf=True))],
                     hops=[], spins=[]),
        sfx=ton("mars-einheiten-3d", dazu=[(.02, "whoosh", .30)]))     # nach der Regie: python3 ablaeufe.py ton mars-einheiten-3d
