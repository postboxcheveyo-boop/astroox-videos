"""apollo12-blitz: wahre Geschichte im 3D-Look (23.12.2026). Zwei Blitze treffen Apollo 12, obwohl es kein Gewitter gibt.
Zum Wiederverwenden: blitz() verzweigter Blitz entlang von Punkten · regen() · decke() dunkle Wolken · rakete() Mondrakete mit Flamme und Gesicht · warn() Warntafel mit n Lampen · schirm() Zahlen auf dem Pult · roentgen() Durchblick · kegel() Suchscheinwerfer."""
import math, cv2, numpy as np, bausteine, ablaeufe
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, prop
sn, cs, pi = math.sin, math.cos, math.pi
S3.THEMES.update(a_sturm=((30, 38, 66), (92, 108, 144), (150, 172, 214), (56, 68, 108), (128, 150, 200)), a_kabine=((26, 24, 58), (60, 52, 104), (110, 100, 190), (60, 60, 150), (110, 110, 190)), a_houston=((10, 38, 46), (26, 86, 88), (60, 170, 150), (30, 90, 110), (70, 160, 150)),
                 a_alarm=((52, 10, 26), (120, 26, 40), (220, 70, 60), (130, 30, 70), (220, 80, 70)), a_meer=((40, 112, 190), (150, 204, 236), (220, 240, 255), (90, 150, 210), (220, 236, 250)))
_c = {}
def linie(P, W_, th, rgb): q = np.array([[P.xy(x, y)[0] * 8, P.xy(x, y)[1] * 8] for x, y in W_], np.int32); cv2.polylines(P.img, [q], False, rgb[::-1], max(1, int(th * P.cam[2])), cv2.LINE_AA, 3)
def himmel2(P, oben, unten, a=1.):
    x0, y0, _ = P.xy(-60, -500); x1, y1, _ = P.xy(1140, 2400); H, W = P.img.shape[:2]; l, r, o, u = max(0, int(x0)), min(W, int(x1)), max(0, int(y0)), min(H, int(y1))
    if r <= l or u <= o or a < .02: return
    g = np.clip(np.linspace(0, 1.45, H), 0, 1)[:, None] ** .9; f = (np.array(oben[::-1]) * (1 - g) + np.array(unten[::-1]) * g)[o:u, None].astype(np.uint8); z = P.img[o:u, l:r]; f = np.broadcast_to(f, z.shape); P.img[o:u, l:r] = f if a > .99 else cv2.addWeighted(f, a, z, 1 - a, 0)
def ruhig(P, k=.62):
    H = P.img.shape[0]; a = 1130; g = 1 - (1 - np.array([k + .16, k + .05, k])[None]) * np.clip((np.arange(a, H) - a) / 260, 0, 1)[:, None]; g = (g * 255).astype(np.uint8)[:, None]; z = P.img[a:H]; z[:] = cv2.multiply(z, np.broadcast_to(g, z.shape), scale=1 / 255)
def _zack(pts, seed, tiefe=5, rau=.17):
    r = np.random.default_rng(seed); q = [np.array(p, float) for p in pts]
    for d in range(tiefe):
        n = [q[0]]
        for a, b in zip(q, q[1:]): v = b - a; l = np.hypot(*v); m = (a + b) / 2 + np.array((-v[1], v[0])) * r.uniform(-1, 1) * (rau if l > 26 else .05); n += [m, b]
        q = n
    return np.array(q)
def blitz(P, pts, t0, dauer=.55, seed=1, th=9., aeste=5, k=1., wachs=.07):
    """verzweigter Blitz durch die Punkte pts ab t0; flackert zweimal nach und verblasst"""
    e = P.t - t0
    if e < 0 or e > dauer: return
    h = k * min(1., (1. if e < .10 else .35 if e < .15 else 1. if e < .24 else .5 if e < .28 else .9) * (1 - ein(e / dauer, 2)) * 1.15); s = seed + int(e / .13) * 7; Q = _zack(pts, s); m = max(2, int(len(Q) * min(1, (e + .034) / wachs))); L = [(Q[:m], 1.)]; r = np.random.default_rng(s + 3)
    for i in range(aeste):
        j = int(r.uniform(.08, .85) * (len(Q) - 6))
        if j + 5 < m: v = Q[j + 5] - Q[j]; w = math.atan2(v[1], v[0]) + r.choice((-1, 1)) * r.uniform(.45, .95); l = r.uniform(130, 300); L.append((_zack([Q[j], Q[j] + l * np.array((cs(w), sn(w)))], s + 20 + i, 4, .2), .42))
    H, W = P.img.shape[:2]; G = np.zeros((H // 4, W // 4, 3), np.uint8); z = P.cam[2]; K = []
    for q, b in L: p = np.array([P.xy(*a)[:2] for a in q]); K.append((p, b)); cv2.polylines(G, [np.int32(p / 4 * 16)], False, (255, 150, 110), max(1, int(th * b * z * .95)), cv2.LINE_AA, 4)
    G = cv2.add(cv2.GaussianBlur(G, (0, 0), 5), cv2.multiply(cv2.GaussianBlur(G, (0, 0), 17), (1.2,) * 4)); P.img[:] = cv2.addWeighted(P.img, 1, cv2.resize(G, (W, H)), .62 * h, 0); A = P.img.copy()
    for p, b in K: cv2.polylines(A, [np.int32(p * 16)], False, (255, 214, 190), max(2, int(th * b * z * 1.5)), cv2.LINE_AA, 4); cv2.polylines(A, [np.int32(p * 16)], False, (255, 255, 255), max(1, int(th * b * z * .8)), cv2.LINE_AA, 4)
    cv2.addWeighted(A, h, P.img, 1 - h, 0, P.img)
def regen(P, a=.4, n=110, wi=.16, tempo=2300, y1=1920):
    """Regenstriche ueber das Bild"""
    if a < .02: return
    r = np.random.default_rng(4); A = P.img.copy(); H, W = A.shape[:2]
    for i in range(n): q = r.uniform(.6, 1.25); y = (r.uniform(0, 2100) + P.t * tempo * q) % 2150 - 150; x = r.uniform(-60, 1400) - y * wi; l = 74 * q; y < y1 and cv2.line(A, (int((x + S3.OX) * 8), int((y + S3.OY) * 8)), (int((x - l * wi + S3.OX) * 8), int((y + l + S3.OY) * 8)), (250, 226, 206), 3 if q > .95 else 2, cv2.LINE_AA, 3)
    cv2.addWeighted(A, a, P.img, 1 - a, 0, P.img)
def decke(P, y=230, n=8, s=1.05, farbe=(.60, .50, .46), reihen=2, zug=14, a=1., seed=0):
    """dunkle Wolkendecke ueber die ganze Breite"""
    sp = prop("wolke")["spr"][0]
    for j in range(reihen):
        f = tuple(c * (1 - .20 * j) for c in farbe)
        for i in range(n): X, Y, z = P.xy(-90 + 1260 * i / (n - 1) + 26 * sn(P.t * .5 + i * 2.1 + j) + zug * sn(P.t * .3), y - 96 * j + 26 * sn(i * 2.7 + j * 2 + seed)); S3.blit(P.img, sp, X, Y, s * (1 + .16 * sn(i * 1.9 + j + seed)) * z, 0, a, tint=f)
def zugw(P, tempo, n=8, a=.6, farbe=(.62, .52, .48), gr=1.2, seed=0):
    """Wolken fliegen nach unten vorbei (wir steigen)"""
    r = np.random.default_rng(seed + 5); sp = prop("wolke")["spr"][0]
    for i in range(n): q, s = r.uniform(.7, 1.35), r.uniform(.7, 1.5) * gr; X, Y, z = P.xy(r.uniform(-120, 1200), (r.uniform(0, 2300) + P.t * tempo * q) % 2300 - 300); S3.blit(P.img, sp, X, Y, s * z, 0, a, tint=farbe)
def teil_(P, sp, x, y, s, rot=0., a=1., sh=.4, **k): X, Y, z = P.xy(x, y); sh and S3.blit(P.img, sp.shadow(), X + 14 * s * z, Y + 26 * s * z, s * z * 4, rot, sh * a); S3.blit(P.img, sp, X, Y, s * z, rot, a, **k)
def lok(x, y, s, rot, dx, dy): r = math.radians(rot); return x + s * (dx * cs(r) - dy * sn(r)), y + s * (dx * sn(r) + dy * cs(r))
def rakete(P, x, y, s, rot=0., mood=None, flamme=1., schweif=0., blick=(0, 0), tint=None, sh=.3):
    """Mondrakete: (x, y) = Mitte, s = 1 -> 1430 px hoch; Spitze lokal -715, Triebwerke +685; schweif = Laenge der Feuerspur in px"""
    t = P.t
    if schweif > 0:
        for i in range(26): u = i / 25; X, Y = lok(x, y, 1, rot, 7 * sn(t * 23 + i * 1.7) * u, 690 * s + schweif * u); P.halo(X, Y, s * (250 + 200 * sn(pi * min(1, u * 1.2))) * (1 - .45 * u), (255, int(200 - 90 * u), int(110 - 70 * u)), .62 * (1 - u) ** .8 * flamme)
    if flamme > .02: X, Y = lok(x, y, s, rot, 0, 672 + 262); P.halo(*lok(x, y, s, rot, 0, 780), 640 * s, (255, 170, 80), .75 * flamme); P.p("flamme", X, Y, 1.72 * s * (.6 + .4 * flamme), None, rot=rot, sh=0)
    sp = prop("mondrakete")["spr"]; sp = sp[int(t * 24) % len(sp)]; teil_(P, sp, x, y, s, rot, 1, sh, **({} if tint is None else dict(tint=tint)))
    if mood: X, Y = lok(x, y, s, rot, 0, 40); P.eyes(X, Y, 205 * s, mood, t, blick)
def qualm(P, x, y, t0, k=1., n=16, farbe=(.86, .84, .86), breit=560, gr=1.):
    """Startwolken, die am Boden nach beiden Seiten quellen"""
    r = np.random.default_rng(9); sp = prop("wolke")["spr"][0]; e = P.t - t0
    if e < 0: return
    for i in range(n): u = ((e * .8 + i / n) % 1) if e * .8 + i / n - 1 > -min(1, e * 2) else -1; s = 1 if i % 2 else -1; u >= 0 and teil_(P, sp, x + s * breit * r.uniform(.5, 1) * eout(u, 2), y - 60 * u * r.uniform(.3, 1.6), gr * (.3 + .75 * u) * r.uniform(.7, 1.1), 0, k * (1 - u) ** .7 * min(1, u * 8), 0, tint=farbe)
def warn(P, x, y, s, n, t=0):
    """Warntafel mit n leuchtenden Lampen (0-15), in gemischter Reihenfolge"""
    O = (0, 7, 1, 11, 2, 5, 9, 3, 13, 4, 8, 14, 6, 10, 12); A, B = prop("warntafel_aus")["spr"][0], prop("warntafel_an")["spr"][0]; q = 1000 / 4.4; k = ("w", n)
    if k not in _c:
        m = A.m[0].copy()
        for i in O[:n]: X, Y = A.w / 2 + (-1.2 + 1.2 * (i % 3)) * q, A.h / 2 - (1.24 - .62 * (i // 3)) * q; a, b, c, d = int(X - .58 * q), int(X + .58 * q), int(Y - .29 * q), int(Y + .29 * q); m[c:d, a:b] = B.m[0][c:d, a:b]
        _c[k] = S3.Spr(m, True)
    teil_(P, _c[k], x, y, s)
    for i in O[:n]: P.halo(x + (-1.2 + 1.2 * (i % 3)) * q * s, y - (1.24 - .62 * (i // 3)) * q * s, 190 * s, (255, 70, 50) if i < 6 or i == 7 else (255, 170, 50), .30 + .14 * sn(t * 9 + i))
ZEI = "0123456789#%&?*+X"
def _zahlen(w, h, seed, ordnung=0., farbe=(120, 255, 170), g=30):
    """Zahlenbild fuer den Bildschirm: ordnung 0 = Salat, 1 = saubere Tabelle mit Haken"""
    k = (w, h, seed, round(ordnung, 2), farbe, g)
    if k in _c: return _c[k]
    from PIL import Image, ImageDraw
    r = np.random.default_rng(seed); im = Image.new("RGB", (w, h), (8, 28, 26)); d = ImageDraw.Draw(im); f = S3.F(g); nx, ny = int(w / (g * .82)), int(h / (g * 1.28)); N = ("STROM  28 V", "LUFT  OK", "DRUCK  OK", "KURS  OK", "TANK  98 %")
    for j in range(ny):
        for i in range(nx):
            x, y = g * .6 + i * g * .82, g * .75 + j * g * 1.28; salat = r.random() > ordnung; c = tuple(int(v * r.uniform(.5, 1)) for v in ((farbe if r.random() < .8 else (255, 190, 80)) if salat else farbe))
            if salat: d.text((x + r.uniform(-7, 7), y + r.uniform(-7, 7)), ZEI[r.integers(len(ZEI))], font=f, anchor="mm", fill=c)
    if ordnung > .95:
        f2 = S3.F(int(h / 7.6))
        for j, z in enumerate(N): d.text((w * .08, h * (.12 + .19 * j)), z, font=f2, anchor="lm", fill=farbe); x, y = w * .88, h * (.12 + .19 * j); d.line([(x - h * .05, y), (x - h * .01, y + h * .045), (x + h * .07, y - h * .06)], fill=(120, 255, 120), width=int(h * .025), joint="curve")
    a = np.array(im)[..., ::-1].copy(); a[::4] = (a[::4] * .72).astype(np.uint8); m = Image.new("L", (w, h)); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], int(h * .10), fill=255); _c[k] = S3.Spr(np.dstack([a, np.array(m)])); return _c[k]
def pult(P, x, y, s, seed, ordnung=0., farbe=(120, 255, 170)):
    """Pult in Houston mit Zahlen auf dem Bildschirm"""
    q = 1100 / 4.0; P.halo(x, y - .62 * q * s, 560 * s, (70, 220, 170), .35); P.p("konsole", x, y, s, None, sh=.45); X, Y, z = P.xy(x, y - .655 * q * s); S3.blit(P.img, _zahlen(620, 400, seed, ordnung, farbe), X, Y, s * z * .99)
def karte(P, x, y, s, seed, titel, farbe, rot=0., a=1.):
    P.halo(x, y, 330 * s, (90, 230, 180), .3 * a); sp = prop("monitor")["spr"][0]; X, Y, z = P.xy(x, y); q = _zahlen(420, 270, seed, 0., (120, 255, 170), 34); S3.blit(P.img, S3.Spr(np.full((8, 8, 4), 255, np.uint8)) if 0 else _rahmen(), X, Y, s * z, rot, a); S3.blit(P.img, q, X, Y, s * z, rot, a); titel and P.tag(titel, x, y - 190 * s, 46 * s, farbe, None, None, rot=rot, a=a)
def _rahmen():
    if "ra" not in _c:
        from PIL import Image, ImageDraw
        m = Image.new("RGBA", (500, 350)); d = ImageDraw.Draw(m); d.rounded_rectangle([0, 6, 499, 349], 44, fill=(60, 74, 80, 255)); d.rounded_rectangle([0, 0, 499, 338], 44, fill=(206, 214, 226, 255)); d.rounded_rectangle([26, 26, 473, 312], 34, fill=(24, 32, 40, 255)); _c["ra"] = S3.Spr(np.array(m)[..., [2, 1, 0, 3]])
    return _c["ra"]
def ziffer(P, ch, x, y, em, rot=0., style="gruen", a=1.):
    m, G = S3.glyphs(style); g = G.get(ord(ch)); ox, oy = m["origin"]; X, Y, z = P.xy(x, y); g is not None and S3.blit(P.img, g, X, Y, em / m["px"] * z, rot, a, ox + m["adv"][str(ord(ch))] / 2 * m["px"], oy - .35 * m["px"])
def funk(P, x, y, x2, y2, n=5, col=(255, 214, 130), a=1., tempo=.8):
    for i in range(n): u = (P.t * tempo + i / n) % 1; X, Y = lerp(x, x2, u), lerp(y, y2, u); w = math.atan2(y2 - y, x2 - x); R = 30 + 62 * u; P.trail([(X + R * cs(w + b), Y + R * sn(w + b)) for b in np.linspace(-.7, .7, 12)], col, 17, sn(pi * u) * a)
def kegel(P, x, y, r, dunkel=.74):
    """alles dunkel, nur der Lichtfleck (x, y, r) ist hell"""
    H, W = P.img.shape[:2]; X, Y, z = P.xy(x, y); yy, xx = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32); d = np.hypot(xx * 8 - X, yy * 8 - Y) / (r * z); m = 1 - dunkel * np.clip((d - .82) / .30, 0, 1); m = cv2.resize(m, (W, H))[..., None]; P.img[:] = (P.img * m).astype(np.uint8)
def roentgen(P, x, y, R, fn, k=1.):
    """runder Durchblick mit leuchtendem Rand; fn(P) zeichnet den Inhalt"""
    X, Y, z = P.xy(x, y); r = R * z * k
    if r < 6: return
    alt = P.img.copy(); m = np.zeros(P.img.shape[:2], np.uint8); cv2.circle(m, (int(X * 8), int(Y * 8)), int(r * 8), 255, -1, cv2.LINE_AA, 3); P.img[:] = (P.img * .18 + np.array((96, 54, 14)) * .82).astype(np.uint8); P.halo(x, y, R * 1.1, (70, 170, 255), .5); fn(P); a = m[..., None].astype(np.float32) / 255; P.img[:] = (P.img * a + alt * (1 - a)).astype(np.uint8)
    cv2.circle(P.img, (int(X * 8), int(Y * 8)), int((r + 4) * 8), (150, 92, 40), int(26 * z * k) + 1, cv2.LINE_AA, 3); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(r * 8), (255, 214, 130), int(14 * z * k) + 1, cv2.LINE_AA, 3)
def zeichen(P, x, y, r, plus=True, a=1.):
    """elektrische Ladung: rote Plus- oder blaue Minus-Kugel"""
    k = ("z", plus)
    if k not in _c: _c[k] = bausteine._tafel(" + " if plus else " – ", "rot" if plus else "blau", 60)
    s = _c[k]; P.halo(x, y, r * 2.1, (255, 90, 70) if plus else (90, 160, 255), .5 * a); X, Y, z = P.xy(x, y); S3.blit(P.img, s, X, Y, r / 46 * z / s.q, 0, a)

def direct(V):
    Z = worte(V); T = V.dur; H, OR, BL, SA, AA, SC, FS, ME, LO, EN = (Z[k] for k in ("hook", "ort", "blitz", "salat", "aaron", "schalter", "schirm", "meer", "loesung", "ende"))
    alt = st.stars; st.stars = lambda img, t, cx, cy: alt(img, t, cx, cy) if FS[1] - .3 < t < FS[1] + 2.5 or FS[2] - .3 < t < ME.a else None
    QU = [q for q in (H.a + .40, H("Blitz") + .10)]; S1, S2 = BL("knallt") + .02, BL("nochmal") + .04

    # ------------------------------------------------ Hook: zwei Einschlaege, aber kein Gewitter
    def hook(P, t, oxi):
        h = H; da, ke, ge, o1 = h("Dabei") - .05, h("kein"), h("Gewitter"), h[1] - .05
        Q = P.teil(h.a, da, None, "unten")
        if Q:
            zugw(Q, 420, 7, .85, (.62, .54, .50), 1.3); g = max(math.exp(-max(0, t - q) * 7) * (t >= q) for q in QU); x, y, s = 540 + 5 * sn(t * 47), 760 - 24 * t, .53
            P.halo(540, 640, 1000, (170, 200, 255), .42 * g); rakete(Q, x, y, s, 2 * sn(t * 1.2), "wow" if t > QU[0] else "happy", 1, 420)
            decke(Q, 150, 8, 1.15, (.52, .44, .42)); blitz(Q, [(330, 60), (500, 300), (540, 440), (556, 760), (540, 1120), (610, 1420), (560, 1800)], QU[0], .75, 5, 11, 7); blitz(Q, [(860, 40), (640, 260), (548, 420), (530, 800), (548, 1130), (420, 1500)], QU[1], 1.0, 12, 13, 8)
            Q.tag("1x", 215, 600, 100, "blau", QU[0], QU[1] - .05, rot=-8); Q.tag("2x", 225, 600, 104, "rot", QU[1], None, rot=-8); regen(P, .34)
            Q.word("VOM BLITZ", 540, 300, 150, -.6, None, "cream", .02, shine=.5); Q.word("GETROFFEN!", 540, 425, 138, -.6, None, "gold", .02, shine=.8)
        Q = P.teil(da, o1, "oben", "links")
        if Q:
            himmel2(Q, (96, 110, 140), (176, 190, 212)); Q.p("startplatz", 540, 1330, 1.10, None, sh=0); decke(Q, 520, 8, .8, (.86, .82, .80), 2); Q.p("startrampe", 850, 1085, .50, None, anchor="foot", sh=.3); Q.p("gewitterwolke", 440, 740, 1.05, da + .05, inn="drop", rot=2 * sn(t * 3)); Q.strike(440, 750, 520, -32, h("es") + .05); Q.strike(440, 750, 520, 32, h("es") + .15)
            Q.tag("6 STUNDEN LANG: 0 BLITZE", 440, 1080, 44, "dunkel", da + .12, None); regen(P, .30, 80); Q.word("KEIN GEWITTER", 540, 330, 128, h("gibt") - .10, None, "rot", .012, maxw=960)
        Q = P.teil(o1, None, "rechts")
        if Q:
            Q.halo(720, 640, 560, (255, 214, 110), .7); Q.strahlen(720, 640, 560, (255, 206, 110), 14, .35, 16); Q.p("blitz", 720, 640 + 14 * sn(t * 3), 1.35, None, rot=6 * sn(t * 4)); [Q.word("?", x, y, em, o1 + .15 + .16 * i, None, "gold" if i % 2 else "cream", 0, "pop", wave=12) for i, (x, y, em) in enumerate(((925, 400, 210), (520, 380, 170), (960, 860, 150)))]; decke(Q, 170, 8, 1.0, (.52, .44, .42), 1); regen(P, .26, 70)
        ruhig(P, .74); oxi()

    # ------------------------------------------------ Florida 1969, Start im Regen
    def ort_(P, t, oxi):
        h = OR; ap, zw, stt, re = h("Apollo") - .1, h("12"), h("startet"), h("Regen"); P.steckbrief(h.a + .25, "Florida", "1969", -80.6, 28.6, t_jahr=h("1969"), t1=ap - .2, wx=300) if t < ap + .1 else None; P.tag("November", 540, 445, 56, "dunkel", h("November"), ap - .2)
        Q = P.teil(ap, None, "unten")
        if Q:
            e = max(0, t - stt); u = 330 * e * e + 40 * e; himmel2(Q, (72, 84, 116), (164, 178, 204)); decke(Q, 340, 8, 1.0, (.74, .68, .66), 2); Q.p("startplatz", 540, 1330, 1.10, None, sh=0); Q.p("startrampe", 700, 1108, 1.06, None, anchor="foot", sh=.35)
            z = 5 * sn(t * 70) * (stt - .3 < t < stt + .8); rakete(Q, 480 + z, 760 - u, .47, 0, "happy", ss(stt - .35, stt, t), min(420, u), sh=.35); qualm(Q, 480, 1110, stt - .35, 1, 20); P.halo(480, 1090, 620, (255, 180, 90), .7 * ss(stt - .3, stt + .1, t) * (1 - ss(300, 900, u)))
            Q.p("regenschirm", 200, 905, .62, ap + .2, inn="drop", rot=-6 + 3 * sn(t * 2)); regen(P, .42, 130); Q.word("APOLLO 12", 540, 300, 158, ap + .05, None, "gold", .02)
        ruhig(P, .74); oxi()

    # ------------------------------------------------ 36 s und 52 s: Einschlaege; Sicherungen; Warnlampen
    def blitz_(P, t, oxi):
        h = BL; di, fl, ra, wi, si, ue, wa = h("Die") - .05, h("fliegen"), h("raus"), h("wie"), h("Sicherung"), h("Überall") - .05, h("Warnlampen")
        Q = P.teil(h.a, di, None, "links")
        if Q:
            g = max(math.exp(-max(0, t - q) * 6) * (t >= q) for q in (S1, S2)); zugw(Q, 760, 8, .85, (.60, .52, .48), 1.35, 3); P.halo(400, 700, 1000, (170, 200, 255), .42 * g); x, y = 400 + 5 * sn(t * 51), 640
            rakete(Q, x, y, .46, 3 * sn(t * 1.4), "wow" if t > S1 else "happy", 1, 520); Q.p("startrampe", 640, 1190 + 60 * (t - h.a), .24, None, anchor="foot", sh=0) if t < S1 + .8 else None
            blitz(Q, [(250, 40), (370, 230), (402, 330), (410, 640), (400, 980), (500, 1090), (636, 1130)], S1, .8, 21, 12, 7); blitz(Q, [(20, 420), (240, 330), (398, 400), (404, 620), (560, 760), (800, 700), (1100, 840)], S2, .9, 33, 12, 8)
            sek = lerp(28, 36, cl((t - h.a) / (h("36") + .3 - h.a))) if t < h("Kurz") else lerp(36, 52, cl((t - h("Kurz")) / (h("nochmal") - .05 - h("Kurz")))); Q.p("stoppuhr", 815, 620, .92, None, frame=int(prop("stoppuhr")["n"] * sek / 60), sh=.4); Q.count(f"{int(sek + .01)}", 815, 900, 170, h.a + .02, None, "gold")
            Q.tag("Sekunden", 815, 1010, 46, "dunkel", h.a + .02, None); Q.word("KRACH!", 700, 330, 170, S1 - .04, S2 - .25, "cream", .01, "pop", maxw=620); Q.word("NOCHMAL!", 690, 330, 150, S2 - .04, None, "rot", .01, "pop", maxw=640); regen(P, .32)
        Q = P.teil(di, ue, "rechts", "oben")
        if Q:
            fz = [fl, ra - .02, wi + .12]; f = 12 * sum(ss(q - .05, q + .16, t) for q in fz); k = ss(fl, wi + .3, t); Q.halo(540, 760, 620, (255, 240, 200), .55 * (1 - k)); r = 3 * sn(t * 60) * sum(math.exp(-(t - q) * 9) for q in fz if t > q); Q.p("sicherungskasten", 540, 770, .92, None, rot=r, frame=min(38, 2 * round(f / 2)), sh=.5)
            [Q.burst(540 + (i - 1) * 243, 720, q, 26, "spark", 330, .7, 4 + i, col=((90, 200, 255), (220, 245, 255))) for i, q in enumerate(fz)]; Q.tag("Brennstoffzellen", 540, 1105, 52, "dunkel", h("Stromquellen"), None); P.img[:] = (P.img * (1 - .34 * k)).astype(np.uint8); Q.word("STROM WEG!", 540, 330, 158, si - .1, None, "rot", .015)
        Q = P.teil(ue, None, "unten")
        if Q:
            n = int(cl((t - ue - .02) / (h.z - ue - .55)) * 15 + .5); P.halo(540, 640, 1000, (255, 50, 40), .30 + .22 * sn(t * 12)); warn(Q, 540, 640, .80, n, t); [Q.p(m, x, 1165, .74, ue + .1 + .08 * i, anchor="foot", inn="drop", phase=i * .3) for i, (m, x) in enumerate((("alan_shock", 330), ("pete_shock", 540), ("dick_shock", 750)))]; Q.word("ALARM!", 540, 285, 130, wa - .05, None, "cream", .012, "pop")
        ruhig(P, .8); oxi()

    # ------------------------------------------------ Houston: Zahlensalat, Abbruch?
    def salat(P, t, oxi):
        h = SA; ho, za, do, de, ab = h("Houston"), h("Zahlensalat"), h("Dort") - .05, h("denkt"), h("Abbruch")
        Q = P.teil(h.a, do, None, "links")
        if Q:
            g = ss(za - .45, za - .1, t); y, s = lerp(760, 640, g), lerp(.98, .68, g); wt = h("Messwerten") - .1; pult(Q, 540, y, s, 40 + int(t * 12) if t > wt - .9 else 40, 0.); Q.tag("HOUSTON", 540, 290, 78, "blau", ho - .1, za - .5); r = np.random.default_rng(6); bx, by = 540, 1010
            for i in range(26):
                t1 = za - .30 + i * .032; u = (t - t1) / .52; x0, y0 = 540 + r.uniform(-200, 200), 520 + r.uniform(-80, 80); x1 = bx + r.uniform(-240, 240); ch = "0123456789"[r.integers(10)]; st_ = ("gruen", "gold", "blau", "cream")[i % 4]; w = r.uniform(-260, 260)
                if 0 < u < 1: ziffer(Q, ch, lerp(x0, x1, u), lerp(y0, by - 40, u) - 260 * u * (1 - u) * 2, 110, w * (1 - u), st_)
            if t > za - .55: k = 1 + .05 * math.exp(-((t - za) % .2) * 14) * (za < t < za + .7); Q.p("salatschuessel", bx, by + 8, .74 * k, za - .55, inn="drop", sh=.45); Q.burst(bx, by - 120, za + .35, 24, "star", 380, .8, 5, size=.5)
            Q.word("ZAHLENSALAT", 540, 262, 128, za - .05, None, "gruen", .012, maxw=940)
        Q = P.teil(do, None, "rechts")
        if Q:
            p = .5 + .5 * sn(t * 11); P.halo(540, 980, 900, (255, 60, 40), .25 + .3 * p * ss(de, ab, t)); Q.p("flugdir_shock", 540 + 3 * sn(t * 40), 905, 1.10, None, anchor="foot", sh=.35); Q.p("abbruchknopf", 540, 880, .76, do + .12, inn="drop", frame=0, sh=.5); Q.halo(540, 800, 280, (255, 90, 70), .5 * p)
            for i in range(5): u = (t * 1.1 + i / 5) % 1; a = (-1, 1, -1, 1, 1)[i]; Q.trail([(540 + a * (165 + 90 * u + 5 * j), 420 + 26 * i + 120 * u * u - 34 * u - 7 * j) for j in range(4, -1, -1)], (120, 210, 255)[::-1], 13, sn(pi * u))
            Q.word("ABBRUCH?", 540, 290, 170, ab - .08, None, "rot", .015, maxw=880)
        ruhig(P, .8); oxi()

    # ------------------------------------------------ John Aaron kennt das Muster; SCE auf AUX
    def aaron(P, t, oxi):
        h = AA; ke, sal, te, ja, zu, l1, ste, sce, aux, o1 = h("kennt"), h("Salat"), h("Test"), h("Jahr"), h("zuvor") - .06, h[1] - .02, h("Stellt"), h("SCE"), h("AUX"), h[2] - .06
        Q = P.teil(h.a, l1, None, "links")
        if Q:
            Q.p("aaron_think" if t < zu + .1 else "aaron_point", 330, 1170, 1.10, None, anchor="foot", sh=.4); Q.tag("John Aaron", 330, 610, 56, "orange", h("John") - .05, sal - .58); g = eout((t - zu + .12) / .34); y = 440 + 6 * sn(t * 2)
            t2 = sal + .42; k2 = ss(t2 - .34, t2, t)
            if t > t2 - .24: a = back((t - t2 + .24) / .4, 1.3); karte(Q, lerp(795, 540, g) + 900 * (1 - min(1, a)), y + 26 * (1 - g), .92, 77, "TEST, 1 JAHR ZUVOR" if g < .3 else None, "lila", 4 * (1 - g))
            if t > sal - .50: a = back((t - sal + .50) / .4, 1.4); karte(Q, lerp(lerp(640, 285, k2), 540, g), lerp(-300, y, min(1, a)), lerp(1.1, .92, k2) + .06 * math.exp(-max(0, t - zu - .2) * 6) * (t > zu + .2), 77, "HEUTE" if g < .3 else None, "rot", -4 * (1 - g))
            t > zu + .2 and Q.halo(540, 450, 500, (120, 255, 170), .55 * math.exp(-(t - zu - .2) * 3)); Q.burst(540, 450, zu + .22, 40, "star", 460, .8, 6, size=.6); Q.word("DASSELBE!", 690, 712, 128, zu + .16, None, "gruen", .012, "pop", maxw=480)
        Q = P.teil(l1, o1, "rechts", "links")
        if Q:
            Q.p("aaron_point", 260, 1170, 1.05, None, anchor="foot", sh=.4); x, y = 830 + 6 * sn(t * 2), 720 - 26 * (t - l1); rakete(Q, x, y, .34, 14, "wow", 1, 260); t > ste - .1 and funk(Q, 380, 790, 750, 720, 7, (255, 236, 170), ss(ste - .1, ste + .2, t)); Q.p("schuessel", 0, 0, .01, None) if 0 else None
            Q.word("SCE", 235, 320, 170, sce - .1, None, "cream", .03); Q.word("auf", 498, 332, 84, aux - .50, None, "blau", 0, "pop"); Q.word("AUX!", 790, 320, 170, aux - .26, None, "gold", .03)
        Q = P.teil(o1, None, "zoom")
        if Q:
            Q.p("schalterwand", 560, 840, 1.25, None, sh=0); kegel(P, 660, 560, 560, .62); [Q.word("?", x, y, em, o1 + .2 + .14 * i, None, ("gold", "cream", "rot", "gold")[i], 0, "pop", wave=12) for i, (x, y, em) in enumerate(((800, 420, 230), (930, 720, 180), (570, 330, 170), (780, 960, 150)))]
        ruhig(P, .8); oxi()

    # ------------------------------------------------ Schalter finden, Klick, Ersatzstrom
    def schalter(P, t, oxi):
        h = SC; ah, ab, al, fi, sch, kl, l1, da, zu, ba, sq = h("Ahnung"), h("Aber") - .05, h("Alan"), h("findet"), h("Schalter"), h("Klick"), h[1] + .15, h("Die") - .05, h("zurück"), h("bald"), h("Stromquellen")
        Q = P.teil(h.a, ab, None, "links")
        if Q:
            X, Y, z = Q.xy(540, 850); S3.blit(P.img, prop("wall")["spr"][0], X, Y, 1.36 * z, 0, 1., tint=(.62, .60, .62)); Q.halo(540, 640, 560, (255, 230, 190), .4); Q.p("pete_ratlos", 540, 1165, 1.34, None, anchor="foot", sh=.4); Q.tag("Kommandant", 540, 470, 58, "blau", h("Kommandant") - .1, None); [Q.word("?", x, y, em, h("keine") - .1 + .13 * i, None, "gold", 0, "pop", wave=12) for i, (x, y, em) in enumerate(((235, 640, 190), (850, 600, 210), (900, 880, 140)))]; Q.word("KEINE AHNUNG", 540, 310, 128, h("hat") - .15, None, "cream", .012, maxw=960)
        Q = P.teil(ab, kl - .22, "rechts", "zoom")
        if Q:
            tx, ty = 560 + .30 * 276 * 1.25, 840; W_ = [(ab, (260, 420)), (al, (820, 520), .4), (al + .42, (300, 900), .4), (fi - .05, (850, 980), .3), (sch - .42, (tx, ty), .3)]; lx, ly = track(W_, t); f = ss(sch - .22, sch, t); Q.p("schalterwand", 560, 840, 1.25, None, sh=0); f > 0 and cv2.circle(P.img, tuple(int(v * 8) for v in Q.xy(tx, ty)[:2]), int(96 * 8 * back(f)), (60, 200, 255), 14, cv2.LINE_AA, 3); kegel(Q, lx, ly, lerp(210, 260, f), .80)
            Q.p("alan_point" if t > al - .1 else "alan_shock", 260, 1170, .92, None, anchor="foot", sh=.4); Q.tag("Alan Bean", 260, 690, 50, "orange", al - .05, None); Q.tag("DA!", tx + 30, ty - 160, 84, "gold", sch - .12, None, rot=6)
        Q = P.teil(kl - .22, l1, "zoom", "oben")
        if Q:
            c = kl + .14; fr = min(38, 2 * round(19 * ein((t - c + .10) / .12, 2))) if t > c - .10 else 0; e = max(0, t - c); Q.halo(540, 700, 760, (255, 214, 120), .5 + .5 * math.exp(-e * 5) * (t > c)); Q.p("kippschalter", 540, 710 + 16 * math.exp(-e * 9) * sn(e * 40) * (t > c), .95, None, frame=fr, sh=.5); Q.burst(540, 830, c, 46, "spark", 560, .8, 3, col=((90, 210, 255), (230, 250, 255))); Q.word("KLICK!", 540, 262, 190, c - .02, None, "gold", .008, "pop")
        Q = P.teil(l1, da, "unten", "links")
        if Q:
            k = eout((t - l1 + .02) / .36, 2); m = l1 + .32; e = max(0, t - m); an = ss(m - .02, m + .08, t); x0, x1 = 540 - 262, 540 + 262; Q.halo(x1, 700, 420, (120, 255, 150), .9 * an); Q.p("steckdosen", 540, 700, 1.0, None, sh=.4); Q.tag("NORMAL", x0, 470, 50, "grau", None, None); Q.tag("ERSATZ", x1, 470, 54, "gruen", None, None); Q.p("stecker", lerp(x0, x1, k), 700 + 185 - 150 * sn(pi * k) + 10 * math.exp(-e * 10) * sn(e * 40) * an, lerp(.98, 1.16, sn(pi * k)), None, rot=10 * sn(pi * k), sh=.5)
            Q.burst(x1, 700, m, 30, "spark", 420, .7, 8, col=((120, 255, 150), (220, 255, 230))); Q.word("ERSATZSTROM", 540, 310, 128, l1 + .02, None, "gruen", .012, maxw=960)
        Q = P.teil(da, None, "rechts")
        if Q:
            g = ss(ba - .15, ba + .25, t); od = ss(h("Messwerte"), zu, t); y = lerp(760, 610, g); s = lerp(.96, .70, g); q_ = round(od * 8) / 8; pult(Q, lerp(540, 330, g), y, s, 40 + (int(t * 12) if q_ < 1 else 0), q_); Q.burst(540, 560, zu + .05, 40, "confetti", 560, 1.2, 9); Q.p("aaron_cheer", lerp(900, 250, g), 1175, lerp(.80, .62, g), da + .25, anchor="foot", inn="drop")
            if t > ba - .15: f = 36 - 12 * sum(ss(q - .06, q + .10, t) for q in (sq - .05, sq + .22, sq + .48)); Q.p("sicherungskasten", 735, 720, .62, ba - .12, inn="drop", frame=max(0, 2 * round(f / 2)), sh=.45); [Q.burst(735 + (i - 1) * 164, 680, q, 16, "star", 200, .6, 3 + i, size=.4) for i, q in enumerate((sq - .05, sq + .22, sq + .48))]
            Q.word("ALLES KLAR!", 540, 290, 138, zu - .08, None, "gruen", .012, maxw=940)
        ruhig(P, .8); oxi()

    # ------------------------------------------------ Fallschirme: niemand weiss es, Houston schweigt
    def ohne(P, x, y, s, t, i=0):
        P.eintritt(x, y, 58 * s, -90 + 6 * sn(t * 2 + i), 1.); P.p("kapsel", x + 4 * sn(t * 40 + i), y, .62 * s, None, rot=5 * sn(t * 5 + i), sh=.3)
    def schirm(P, t, oxi):
        h = FS; pr, ge, fa, au, l1, tr, mo, un, ve, gf, l2, of, so, ru, vl = h("prüfen"), h("Gehen"), h("Fallschirme"), h("auf"), h[1] - .12, h("trotzdem"), h("Mond"), h("Und") - .05, h("verschweigt"), h("Gefahr"), h[2] - .10, h("ohne"), h("sofortiger"), h("Rückkehr"), h("verloren")
        Q = P.teil(h.a, l1, None, "links")
        if Q:
            Q.halo(540, 800, 720, (120, 170, 255), .5); Q.p("kapsel", 540, 850, 1.34, None, sh=.4); k = back((t - pr + .15) / .4, 1.4) if t > pr - .15 else 0; ry = lerp(740, 640, ss(pr + .1, ge, t)); rx = 540 + 120 * sn((t - pr) * 4) * (1 - ss(pr + .3, ge + .1, t))
            def inn(R): R.p("fallschirmpaket", 540, 640, .58, None, sh=.3); R.halo(540, 640, 220, (255, 220, 150), .3)
            k and roentgen(Q, rx, ry, 205, inn, k); [Q.word("?", x, y, 170, fa + .1 + .12 * i, None, "gold", 0, "pop", wave=12) for i, (x, y) in enumerate(((225, 560), (860, 560)))]; b0 = h("eins"); w0 = 1 - ss(ge - .5, ge - .1, t); w0 > .01 and decke(Q, 230, 8, 1.1, (.56, .48, .46), 2, 14, w0); blitz(Q, [(760, 120), (640, 330), (560, 470), (540, 560)], b0, .7, 41, 11, 4); Q.word("BLITZSCHADEN?", 540, 310, 124, b0 - .02, ge - .32, "gold", .010, maxw=960); Q.word("GEHEN SIE AUF?", 540, 310, 124, ge - .05, None, "cream", .012, maxw=960); Q.tag("Fallschirme", 540, 800, 50, "orange", fa, None); Q.tag("Prüfen? Unmöglich!", 540, 1130, 54, "rot", h("niemand"), ge - .1)
        Q = P.teil(l1, un, "rechts", "unten")
        if Q:
            Q.planet("earth", 890, 1010, 330, lon=-70 + 6 * t, lat=20, sun=(-30, 25), glow=(110, 170, 255)); Q.planet("moon", 220, 560, 130, lon=10, lat=5, sun=(-40, 20)); u = lerp(.10, .84, eout((t - l1) / (un - l1 + .2), 1.6)); B = lambda q: (lerp(750, 320, q), lerp(830, 610, q) - 330 * q * (1 - q)); Q.trail([B(max(0, u - .5 + .025 * i)) for i in range(20)], (255, 220, 140), 12, .9); x, y = B(u); x2, y2 = B(u + .02); w = math.degrees(math.atan2(y2 - y, x2 - x)) - 180; sp = prop("csm")["spr"]; sp = sp[int(t * 24) % len(sp)]; teil_(Q, sp, x, y, .62, w, 1, .3)
            Q.word("TROTZDEM", 540, 300, 140, tr - .1, None, "gold", .012); Q.word("ZUM MOND", 660, 430, 104, mo - .15, None, "cream", .012, maxw=600)
        Q = P.teil(un, l2, "oben", "links")
        if Q:
            Q.halo(330, 700, 560, (255, 120, 90), .4); Q.p("flugdir_pst", 270, 1170, 1.0, None, anchor="foot", sh=.4)
            def bord(R):
                X, Y, z = R.xy(770, 690); S3.blit(R.img, prop("wall")["spr"][0], X, Y, .9 * z, 0, 1., tint=(.75, .72, .74)); [R.p(m, 770 + d, 905, .60, None, anchor="foot", phase=.3 * i) for i, (m, d) in enumerate((("dick_wave", -125), ("alan_wave", 125), ("pete_wave", 0)))]
            Q.bildschirm(un + .15, 770, 720, 440, 420, bord); Q.tag("ahnungslos", 800, 985, 52, "blau", ve + .15, None); Q.word("PSSST!", 540, 310, 190, ve - .05, None, "rot", .012); Q.p("gedankenwolke", 275, 520, .34, h("ihnen") - .1, sh=.3); Q.p("fallschirm", 275, 505, .30, h("ihnen"), sh=0); Q.stempel("GEHEIM", 275, 520, gf + .05, sz=40)
        Q = P.teil(l2, None, "rechts")
        if Q:
            linie(Q, [(540, 400), (540, 1120)], 8, (150, 170, 230)); t > of - .3 and ohne(Q, 270, 850 + 14 * sn(t * 3), 1.1, t, 0); Q.planet("moon", 985, 700, 48, lon=10, lat=5) if t > ru - .25 else None; t > ru - .3 and ohne(Q, 810, 850 + 14 * sn(t * 3 + 1), 1.1, t, 2); [(Q.p("fallschirm", X, 520, .52, q, sh=.3), Q.strike(X, 510, 250, -30, q + .30), Q.strike(X, 510, 250, 30, q + .38)) for X, q in ((270, of - .05), (810, ru - .1))]
            Q.tag("nach dem Mond", 822, 1040, 44, "lila", ru - .1, None); Q.tag("sofort zurück", 258, 1040, 44, "orange", so - .1, None); Q.word("OHNE SCHIRM", 540, 310, 138, of - .05, None, "cream", .012, maxw=940); Q.tag("=", 540, 760, 96, "rot", vl - .12, None)
        ruhig(P, .8); oxi()

    # ------------------------------------------------ Zehn Tage spaeter: drei Schirme
    def meer(P, t, oxi):
        h = ME; ta, sp_, a0, dr, fa, oe = h("Tage"), h("später"), h("Alle"), h("drei"), h("Fallschirme"), h("öffnen"); himmel2(P, (52, 128, 206), (196, 226, 244)); P.wolken(30, 700, 860, 4, .5, .6, 3); P.p("meerboden", 540, 1420, 1.10, None, sh=0)
        A = [a0, dr + .02, fa + .02]; k = [back((t - q) / .5, 1.6) if t > q else 0 for q in A]; br = sum(ss(q, q + .5, t) for q in A) / 3; y = lerp(420, 860, ss(h.a, a0 + .2, t)) + 26 * (t - a0) * (t > a0) - 70 * ss(a0, oe, t) + 5 * sn(t * 2); x = 540 + 10 * sn(t * 1.3); w = 5 * sn(t * 9) * (1 - br) + 3 * sn(t * 2)
        if t < a0 + .3: P.wind(0, 0, 0); [P.trail([(x + d, y - 150 - 46 * j - (t * 1900 + 90 * i) % 160) for j in range(6, -1, -1)], (240, 250, 255), 9, .55 * (1 - br)) for i, d in enumerate((-90, -30, 40, 95))]
        for i, r, s in ((0, -34, .74), (2, 34, .74), (1, 0, .80)):
            if k[i] > 0:
                q = k[i]; f = prop("fallschirm")["spr"]; f = f[int(t * 20) % len(f)]; b_ = f.h * .462 * s * (.35 + .65 * q); w_ = math.radians(r * q + 2 * sn(t * 2 + i)); cx, cy = x + b_ * sn(w_), y - 128 - b_ * cs(w_); X, Y, z = P.xy(cx, cy); S3.blit(P.img, f, X, Y, s * z * (.35 + .65 * q), r * q + 2 * sn(t * 2 + i), 1., sx=max(.2, q)); P.burst(cx, cy - 60, A[i], 22, "star", 260, .7, i + 2, size=.45)
        P.p("kapsel", x, y, .62, None, rot=w, sh=.3); P.word("10 TAGE SPÄTER", 540, 300, 118, ta - .15, a0 - .15, "cream", .012, maxw=940)
        for i, q in enumerate(A): P.word(str(i + 1), (230, 540, 850)[i], 250, 130, q - .02, None, "cream", 0, "pop")
        P.burst(540, 620, oe, 60, "confetti", 700, 1.6, 9); ruhig(P, .66); oxi()

    # ------------------------------------------------ Loesung: die Rakete selbst
    def loesung(P, t, oxi):
        h = LO; bl, de, rk, se, au, l1, wa, el, gl, l2, fe, bz, fs, do, ho, ei = h("Blitz"), h("Den"), h("Rakete"), h("selbst"), h("ausgelöst"), h[1] - .12, h("waren"), h("elektrisch"), h("geladen"), h[2] - .12, h("Feuerschweif"), h("Blitzableiter"), h("fast"), h("doppelt"), h("hoch"), h("Eiffelturm")
        Q = P.teil(h.a, l1, None, "oben")
        if Q:
            f = ss(rk - .25, rk + .1, t); Q.p("boden_metall", 540, 1190, 1.1, None, sh=0); q = lerp(.10, 1, f); rakete(Q, 540, 745, .50, 2.5 * sn(t * 9) * f * (t > se), "sad" if f > .5 else None, 0, 0, (0, -.5), (q, q, q)); f < .5 and [Q.halo(540 + d, 745 + 20, 40, (255, 240, 200), .9 * (1 - f)) for d in (-32, 32)]
            sp = _c.get("licht")
            if sp is None: m = np.zeros((900, 700, 4), np.float32); yy = np.arange(900)[:, None] / 900; xx = np.abs(np.arange(700)[None] - 350) / (60 + 270 * yy); v = np.clip(1.15 - xx, 0, 1) ** 1.4 * (1 - .75 * yy) * 255; m[..., :3] = v[..., None]; sp = _c["licht"] = S3.Spr(m.clip(0, 255).astype(np.uint8), True)
            for s in (-1, 1): X, Y, z = Q.xy(540 + s * 430, 250); S3.blit(P.img, sp, X, Y, 1.15 * z, s * (34 + 3 * sn(t * 2)), f * .5, 350, 0, tint=(.75, .95, 1.), add=1)
            Q.p("blitz", 215, 560 + 10 * sn(t * 3), .62, bl - .1, rk - .1, inn="drop"); Q.word("?", 850, 600, 260, bl, rk - .15, "gold", 0, "pop"); Q.word("SIE WAR ES!", 540, 305, 150, se - .08, None, "gold", .014, maxw=940); Q.burst(540, 700, se, 34, "spark", 620, .8, 4)
        Q = P.teil(l1, l2, "unten", "links")
        if Q:
            k = ss(l1 + .1, wa + .2, t); P.halo(540, 640, 800, (120, 160, 255), .4); r = np.random.default_rng(8); sp = prop("wolke")["spr"][0]; [teil_(Q, sp, 540 + dx + 8 * sn(t * 1.3 + i), 700 + dy, s, 0, 1, .35 * (i == 0), tint=(.66, .56, .52)) for i, (dx, dy, s) in enumerate(((0, 40, 1.75), (-250, 70, 1.25), (250, 70, 1.25), (0, -110, 1.3)))]
            for i in range(20): p = i % 2 == 0; X = 540 + (-330 + 660 * ((i // 2) + .5) / 10); a = l1 + .15 + .05 * i; y0 = 720 + r.uniform(-90, 90); Y = lerp(y0, (560 if p else 850) + 24 * sn(i * 1.7), ss(wa - .1, el + .25, t)); t > a and zeichen(Q, X + 6 * sn(t * 4 + i), Y + 5 * sn(t * 5 + i * 2), 34 * back((t - a) / .3), p)
            g_ = ss(gl - .2, gl + .1, t); Q.halo(540, 560, 420, (255, 110, 80), g_ * (.35 + .12 * sn(t * 21))); Q.halo(540, 860, 420, (100, 160, 255), g_ * (.4 + .12 * sn(t * 27))); regen(P, .26, 70); Q.word("GELADEN!", 540, 305, 160, wa - .05, None, "blau", .014)
        Q = P.teil(l2, None, "rechts")
        if Q:
            by, m_ = 1110, 1.20; X0, XE = 340, 760; top = by - 600 * m_; rs = 111 * m_ / 1430; k = eout((t - fe + .1) / .7); himmel2(Q, (40, 48, 84), (112, 126, 160)); linie(Q, [(-200, by + 4), (1300, by + 4)], 10, (196, 208, 236)); decke(Q, 200, 8, .95, (.56, .48, .46), 2)
            ry = top + 111 * m_ / 2; rx = X0; L = (600 - 111) * m_ * k
            for i in range(34): u = i / 33; Q.halo(rx + 6 * sn(t * 19 + i) * u, ry + 111 * m_ / 2 + L * u, 74 - 14 * u, (255, int(214 - 90 * u), int(130 - 80 * u)), .55)
            rakete(Q, rx, ry, rs * 1.0, 0, None, 1, 0, sh=0); Q.halo(rx, ry, 110, (255, 255, 255), .25)
            for i in range(6): q = bz + .05 + .62 * i; blitz(Q, [(rx - 60, 180), (rx, top), (rx + 6, ry + 80), (rx - 8, by - 260), (rx + 4, by)], q, .62, 60 + i * 3, 7, 3, 1)
            hoe = 330 * m_; es = hoe / (1300 / 4.2 * 3.96) ; Q.p("eiffelturm", XE, by + 5 - 0, es, fs - .1, anchor="foot", inn="drop", sh=.3)
            if t > do - .05: a = ss(do - .05, do + .25, t); sp = prop("eiffelturm")["spr"][0]; X, Y, z = Q.xy(XE, by - hoe - hoe / 2 - 700 * (1 - a) * 0); S3.blit(P.img, sp, X, Y, es * z, 0, .62 * a, tint=(1.3, 1.2, 1.1))
            bz + .0 < t and [linie(Q, L__, 7, (255, 236, 200)) for L__ in ([(238, top), (238, by)], [(218, top), (258, top)], [(218, by), (258, by)])]; Q.tag("rund 600 m", 182, by - 330, 42, "rot", bz + .1, None); Q.tag("Grössenvergleich", 560, 1152, 36, "dunkel", l2 + .1, None); regen(P, .24, 90, y1=by); Q.tag("je 330 m", XE + 178, by - 170, 44, "blau", fs + .35, None); Q.tag("Rakete", X0 + 165, ry, 42, "weiss", l2 + .3, None); Q.tag("Feuerschweif", X0 + 185, by - 350, 42, "orange", fe, ei - .5 if 0 else None); Q.word("BLITZABLEITER", 540, 300, 120, bz - .08, fs - .1, "gold", .01, maxw=940); Q.word("FAST DOPPELT!", 540, 300, 124, do - .1, None, "gold", .01, maxw=940)
        ruhig(P, .74); oxi()

    # ------------------------------------------------ Pointe
    def ende(P, t, oxi):
        h = EN; sc, ra = h("schuld"), h("Rakete"); zugw(P, 260, 6, .8, (.62, .54, .50), 1.25, 2); g = math.exp(-max(0, t - ra - .75) * 6) * (t > ra + .75); P.halo(780, 640, 900, (170, 200, 255), .6 * g); rakete(P, 800, 790 + 8 * sn(t * 2), .50, 7 + 2 * sn(t * 1.5), "sad", 1, 420, (-1, .3)); decke(P, 150, 8, 1.15, (.52, .44, .42)); blitz(P, [(980, 40), (860, 260), (846, 440), (800, 790), (750, 1130), (820, 1500)], ra + .75, .8, 71, 11, 7); regen(P, .32); P.word("SELBER", 400, 300, 150, h("Selber") - .05, None, "cream", .014, maxw=640); P.word("SCHULD!", 400, 440, 150, sc - .05, None, "gold", .014, maxw=640); ruhig(P, .74); oxi()

    L_, R_ = (150, 1165, .42), (930, 1165, .42)
    return dict(
        mood="suspense", counter=None, theme=dict(hook="a_sturm", ort="a_sturm", blitz="a_sturm", salat="a_houston", aaron="a_houston", schalter="a_kabine", schirm="space", meer="a_meer", loesung="deep", ende="a_sturm"),
        trans=dict(ort="left", blitz="up", salat="left", aaron="right", schalter="zoom", schirm="left", meer="up", loesung="left", ende="right"),
        scenes=dict(hook=hook, ort=ort_, blitz=blitz_, salat=salat, aaron=aaron, schalter=schalter, schirm=schirm, meer=meer, loesung=loesung, ende=ende),
        cam=[(0, (0, 0, 1.0)), (QU[0], (0, -10, 1.05), .2), (H("Dabei") - .1, (0, 0, 1.0), .3), (OR.a, (0, 0, 1.0), .01), (OR("Apollo"), (0, 0, 1.04), 2.4), (BL.a, (0, 0, 1.0), .01), (S1, (0, 0, 1.05), .15), (BL("Die") - .1, (0, 0, 1.0), .3), (SA.a, (0, 0, 1.0), .01), (SA("Dort"), (0, -10, 1.06), 1.8), (AA.a, (0, 0, 1.0), .01), (SC.a, (0, 0, 1.0), .01), (SC("Klick") - .1, (0, 0, 1.06), .3), (SC[1] + .05, (0, 0, 1.0), .3), (FS.a, (0, 0, 1.0), .01), (FS[2], (0, 0, 1.05), 3.2), (ME.a, (0, 0, 1.0), .01), (LO.a, (0, 0, 1.0), .01), (LO("selbst"), (0, -10, 1.06), .3), (LO[1] - .1, (0, 0, 1.0), .3), (EN.a, (0, 0, 1.0), .01)],
        shake=[(QU[0], 20), (QU[1], 26), (H("es") + .05, 9), (S1, 26), (S2, 26), (BL("fliegen"), 9), (BL("raus"), 9), (BL("wie") + .12, 11), (SA("Zahlensalat"), 7), (SA("Abbruch"), 12), (AA("zuvor") + .14, 8), (SC("Klick") + .14, 18), (SC[1] + .47, 8), (FS("eins"), 12), (FS("Gefahr") + .1, 8), (ME("Alle"), 8), (ME("drei"), 8), (ME("Fallschirme"), 8), (LO("selbst"), 12), (LO("Blitzableiter"), 12), (EN("Rakete") + .75, 18)],
        rumble=[(OR("startet") - .3, OR.z, 7), (BL.a, BL("Die") - .2, 2.5)], blur=[], warp=[], flash=[(QU[0], .10), (QU[1], .13), (S1, .13), (S2, .13), (SC("Klick") + .14, .10), (EN("Rakete") + .75, .10)],
        oxi=oxi_plan(V, [(H.a, (150, 1165, .44), "shock", "wow", dict(zu=(540, 700), huepf=True)), (QU[1], None, "hug", "wow", dict(zu=(540, 700), huepf=True)), (H("Dabei"), (930, 1165, .40), "shrug", "think", dict(zu=(440, 740))), (H[1] - .28, (300, 1185, .82), "think", "wow", dict(zu=(720, 560), huepf=True)),
                         (OR.a, (150, 1165, .42), "point", "happy", dict(zu=(540, 720))), (OR("Apollo") - .1, (200, 1165, .44), "hold", "happy", dict(zu=(480, 700))), (OR("startet"), None, "up", "wow", dict(zu=(480, 400), huepf=True)),
                         (BL.a, (125, 1165, .40), "side", "think", dict(zu=(420, 640))), (S1 - .02, None, "shock", "wow", dict(zu=(420, 640), huepf=True)), (S2 - .02, None, "hug", "wow", dict(zu=(420, 640), huepf=True)), (BL("Die") - .1, (120, 1165, .36), "side", "think", dict(zu=(540, 760))), (BL("raus"), None, "shock", "wow", dict(zu=(540, 760), huepf=True)), (BL("Überall") - .1, (110, 1165, .38), "hug", "sad", dict(zu=(540, 640))),
                         (SA.a, (140, 1165, .40), "point", "happy", dict(zu=(540, 600))), (SA("Zahlensalat") - .3, (130, 1165, .40), "up", "joy", dict(zu=(540, 900), huepf=True)), (SA("Dort") - .1, (930, 1165, .42), "shock", "wow", dict(zu=(540, 800))),
                         (AA.a, (910, 1165, .44), "pointL", "happy", dict(zu=(330, 700))), (AA("Test") - .1, None, "think", "think", dict(zu=(600, 450))), (AA("Jahr"), None, "up", "joy", dict(zu=(540, 450), huepf=True)), (AA[1] - .15, (600, 1165, .34), "side", "think", dict(zu=(560, 400))), (AA("AUX"), None, "shrug", "think", dict(zu=(700, 330))), (AA[2] - .28, (330, 1185, .82), "shrug", "wow", dict(zu=(760, 560), huepf=True)),
                         (SC.a, (140, 1165, .42), "shrug", "meh", dict(zu=(540, 700))), (SC("Aber") - .1, (930, 1165, .40), "sideL", "think", dict(zu=(600, 700))), (SC("Schalter"), None, "pointL", "wow", dict(zu=(640, 700), huepf=True)), (SC("Klick") - .1, (930, 1165, .38), "up", "joy", dict(zu=(540, 700), huepf=True)), (SC[1] + .1, (130, 1165, .38), "thumbs", "joy", dict(zu=(700, 700))), (SC("Messwerte"), (130, 1165, .36), "up", "joy", dict(zu=(540, 600), huepf=True)), (SC("bald") - .1, (560, 1165, .36), "side", "happy", dict(zu=(740, 780))),
                         (FS.a, (130, 1165, .40), "think", "think", dict(zu=(540, 700))), (FS("Fallschirme"), None, "shock", "wow", dict(zu=(540, 640))), (FS[1] - .1, (440, 1165, .42), "wave", "sad", dict(zu=(320, 560))), (FS("Und") - .1, (500, 1175, .29), "shock", "wow", dict(zu=(330, 700))), (FS("Gefahr"), None, "hug", "sad", dict(zu=(330, 700))), (FS[2] - .1, (540, 1185, .30), "sad", "sad", dict(zu=(800, 760))), (FS("sofortiger"), None, "shrug", "sad", dict(zu=(280, 760))),
                         (ME.a, (160, 1165, .42), "hug", "think", dict(zu=(540, 700))), (ME("Alle"), None, "up", "wow", dict(zu=(540, 500), huepf=True)), (ME("öffnen"), None, "up", "joy", dict(zu=(540, 500), huepf=True)),
                         (LO.a, (150, 1165, .44), "think", "think", dict(zu=(540, 700))), (LO("Rakete"), None, "point", "wow", dict(zu=(540, 700), huepf=True)), (LO[1] - .1, (930, 1165, .40), "pointL", "wow", dict(zu=(540, 700))), (LO[2] - .1, (110, 1165, .32), "side", "wow", dict(zu=(700, 500))), (LO("Blitzableiter"), None, "shock", "wow", dict(zu=(340, 700), huepf=True)), (LO("Eiffelturm"), None, "up", "joy", dict(zu=(760, 700), huepf=True)),
                         (EN[0] - .28, (280, 1185, .72), "point", "joy", dict(zu=(800, 640), huepf=True)), (EN("Rakete") + .75, None, "shock", "wow", dict(zu=(800, 600)))],
                     hops=[], spins=[], props=[["regenhut", 0, BL("Die") - .15], ["headset", SA.a + .1, AA.z - .1], ["schwimmring", ME.a + .1, ME.z - .05], ["regenhut", EN.a - .1, T + 1]]),
        sfx=ton("apollo12-blitz", dazu=[(QU[0], "explosion", .30), (QU[1], "explosion", .34), (S1, "explosion", .34), (S2, "explosion", .34), (OR("startet") - .3, "rocket", .30), (BL("Überall"), "glitch", .22), (AA("Stellt"), "radio", .22), (SC("Klick") + .13, "hit", .5), (EN("Rakete") + .75, "explosion", .26)]))
