"""planeten-k6 «Die Antwort» (2.1.2027): zwei Vega-Sonden fliegen an der Kamera vorbei und setzen Kugeln ab, Heliumballon blaeht sich auf, 46 Stunden von der Nacht in den Tag ueber den Wolken,
Bauplan (gibt es noch nicht), ein echter Haken bringt die Wolke, der Tropfen wird boese; Showbuehne mit allen Welten, Wettlauf bis zur Mauer «1 Minute», der Ballon bricht durch und fliegt Stunden und Tage weiter,
Rangliste, T-Shirt gegen Saeure, Anzug statt Druckanzug, Pokal fuer die Saeurewolke, Flug heim zur Erde bis auf die Wiese; Schwarzes Loch hinter dem Abo-Kreis zieht alle Dinge aus dem Video hinein.
Zum Wiederverwenden: wolken_zeit() Wolkenmeer bei Tag und Nacht, buehne() Showbuehne mit Scheinwerfern, plan() Bauplan aus einem Teil, funk() Funkboegen, locher() Loecher in einer Figur, sog() Ding faellt auf einer Spirale ins Loch."""
import math, cv2, numpy as np, bausteine, ablaeufe, planeten_teile as PT, landschaft as LS, loch3d as LO
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, blit, Spr
from planeten_k2 import verlauf, land, tp, fall, staub, schieb, lege
from planeten_k1 import flirren
from planeten_k5 import venus_land, du, teil_, last, masse, nachhall, VD, _hz
from lichtreise_k6 import karte
from sl_reise_3d import dehn
from venus_landung import rauch
sn, cs, pi = math.sin, math.cos, math.pi
_c = {}
class Lager(dict):
    """haelt hoechstens rund 1,3 GB entpackte Teile im Speicher; was am laengsten nicht gezeigt wurde, fliegt raus und wird bei Bedarf neu geladen (sonst bricht der Render mit vollem Speicher ab)"""
    def __init__(s, d): super().__init__(d); s.alt = {k: 0 for k in d}; s.n = 0; s.gb = {}
    def __getitem__(s, k): s.n += 1; s.alt[k] = s.n; return super().__getitem__(k)
    def __setitem__(s, k, v):
        super().__setitem__(k, v); s.n += 1; s.alt[k] = s.n; s.gb[k] = sum(q.w * q.h for q in v["spr"]) * 4 * 1.4
        for q in sorted(s, key=lambda q: s.alt[q]):
            if sum(s.gb.values()) < 1.3e9 or q == k: break
            s.pop(q); s.gb.pop(q, 0)
S3._props = Lager(S3._props)

# ------------------------------------------------ Werkzeuge
mix3 = lambda a, b, k: tuple(lerp(x, y, k) for x, y in zip(a, b))
def wolken_zeit(Q, pos, yaw, pitch, n, a=0., bis=0., himmel=True):
    """Wolkenmeer der Venus; n = Nacht 0..1, a = Abend- oder Morgenrot 0..1"""
    n = round(cl(n) * 40) / 40; a = round(cl(a) * 20) / 20; f = lambda t, d, g: mix3(mix3(t, d, a), g, n)
    hl, sch, du_ = f((206, 142, 86), (232, 112, 84), (46, 54, 118)), f((176, 104, 74), (128, 58, 92), (17, 17, 52)), f(VD, (250, 150, 120), (40, 42, 100))
    if himmel:
        h = cl(_hz(pitch), .03, .97); verlauf(Q, [(0, f((214, 160, 150), (122, 74, 132), (9, 10, 40))), (h * .5, f((244, 190, 150), (214, 110, 120), (22, 22, 68))), (h, du_), (1, du_)])
        x, y, z = LS.punkt(pos, yaw, pitch, 46, [pos[i] + 90 * v for i, v in enumerate(LS.sonne(26, 15))])
        if n < .95: Q.halo(x, y, 1000, (255, 190, 150), .45 * (1 - n)); Q.halo(x, y, 330, (255, 236, 214), .8 * (1 - n))
    LS.wolken(Q, pos, yaw, pitch, 46, Q.t, licht=hl, schatten=sch, dunst=du_, so=(26, 15), bis=bis)
def licht_(P, maler, k=1., weich=9):
    """addiertes weiches Licht: maler(L) zeichnet auf ein Bild in Viertelgroesse"""
    L = np.zeros((S3.H // 4, S3.W // 4, 3), np.uint8); maler(L); L = cv2.resize(cv2.GaussianBlur(L, (0, 0), weich), (S3.W, S3.H), interpolation=cv2.INTER_LINEAR); P.img[:] = cv2.add(P.img, L if k > .99 else cv2.convertScaleAbs(L, alpha=max(0, k)))
def kegel(P, L, x, y, r, oben, farbe, k=1.):
    """Scheinwerfer von (oben, 200) auf den Fleck (x, y)"""
    A, B, z = P.xy(oben, 200); X, Y, _ = P.xy(x, y); q = lambda *v: [int(w / 4 * 16) for w in v]; c = tuple(v * k for v in farbe[::-1])
    O = np.zeros_like(L); cv2.fillPoly(O, [np.int32([q(A - 12, B), q(A + 12, B), q(X + r * z, Y), q(X - r * z, Y)])], tuple(v * .34 for v in c), cv2.LINE_AA, 4); cv2.ellipse(O, (int(X / 4 * 16), int(Y / 4 * 16)), (int(r * z / 4 * 16), int(r * .24 * z / 4 * 16)), 0, 0, 360, tuple(v * .62 for v in c), -1, cv2.LINE_AA, 4); cv2.add(L, O, L)
def buehne(Q, t, ziele, k=1.):
    """dunkle Showbuehne mit Vorhaengen; ziele = [(x, y, r, oben, farbe)] Scheinwerfer"""
    verlauf(Q, [(0, (26, 10, 48)), (.62, (74, 26, 92)), (.70, (120, 52, 120)), (.72, (70, 30, 84)), (1, (34, 14, 54))])
    for i, x in enumerate((-430, -270, 1350, 1510)): tp(Q, "vorhang", x, 680, 1.32, (.62, .62, .78) if i in (0, 3) else (.82, .82, .95), rot=.7 * sn(t * 1.1 + i), sh=.3)
    licht_(Q, lambda L: [kegel(Q, L, *z, k) for z in ziele])
def funk(P, x, y, t0, t1, wi=0., weit=70, n=3, farbe=(120, 240, 255), R=520):
    """Funkboegen laufen von (x, y) in Richtung wi (Grad, 0 = rechts)"""
    X, Y, z = P.xy(x, y)
    for i in range(n * 9):
        e = P.t - t0 - .26 * i
        if t0 + .26 * i > t1 or not 0 < e < 1.1: continue
        r = (50 + R * e / 1.1) * z; a = ss(0, .12, e) * (1 - ss(.55, 1.1, e)); O = P.img.copy()
        for th, g in ((26, .25), (9, 1.)): cv2.ellipse(O, (int(X * 16), int(Y * 16)), (int(r * 16), int(r * 16)), wi, -weit / 2, weit / 2, farbe[::-1], int(th * z), cv2.LINE_AA, 4); cv2.addWeighted(O, a * g * .9, P.img, 1 - a * g * .9, 0, P.img); O = P.img.copy()
def plan(name, x0=0):
    """Linienzeichnung eines Teils (weisse Linien, durchsichtig)"""
    if ("pl", name) not in _c:
        m = prop(name)["spr"][0].m[0]; al = m[..., 3]; g = cv2.GaussianBlur(cv2.cvtColor(m[..., :3].astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 1.6); e = cv2.max(cv2.Canny(g, 22, 60), cv2.Canny(cv2.GaussianBlur(al.astype(np.uint8), (0, 0), 1.2), 60, 160)); e = cv2.GaussianBlur(cv2.dilate(e, np.ones((3, 3), np.uint8)), (0, 0), .9); f = (al > 120).astype(np.float32) * 26; A = np.maximum(e.astype(np.float32), f); _c["pl", name] = np.dstack([np.full_like(A, 255.), np.full_like(A, 250.), np.full_like(A, 236.), A]).astype(np.uint8)
    return _c["pl", name]
def plan_(P, name, x, y, s, k, rot=0.):
    """Zeichnung waechst von oben nach unten, k = 0..1"""
    m = plan(name); h = m.shape[0]; q = int(cl(k) * 40)
    if q < 1: return
    if ("pq", name, q) not in _c: [_c.pop(z) for z in [z for z in _c if z[:2] == ("pq", name)]]; o = m.copy(); n = int(h * q / 40); o[n:, :, 3] = 0; _c["pq", name, q] = Spr(o)
    X, Y, z = P.xy(x, y); blit(P.img, _c["pq", name, q], X, Y, s * z, rot)
def papier(Q):
    """blaues Planpapier mit Raster"""
    if "pap" not in _c:
        B = np.full((S3.H, S3.W, 3), (150, 78, 24), np.float32); yy, xx = np.mgrid[0:S3.H, 0:S3.W].astype(np.float32); B *= (1.12 - .42 * np.hypot((xx - S3.W / 2) / S3.W, (yy - S3.H / 2) / S3.H))[..., None]; B = B.clip(0, 255).astype(np.uint8); O = B.copy(); [cv2.line(O, (x, 0), (x, S3.H), (226, 176, 120), 3 if x % 240 == 0 else 1) for x in range(0, S3.W, 48)]; [cv2.line(O, (0, y), (S3.W, y), (226, 176, 120), 3 if y % 240 == 0 else 1) for y in range(12, S3.H, 48)]; B = cv2.addWeighted(O, .30, B, .70, 0); cv2.rectangle(B, (30, 30), (S3.W - 30, S3.H - 30), (255, 244, 226), 4, cv2.LINE_AA); _c["pap"] = B
    lege(Q, _c["pap"])
def locher(sp, key, P_, k):
    """Loecher in einem Bild: P_ = [(x, y, r)] Anteile von Breite und Hoehe; k = 0..1; Haut scheint durch, Rand glueht gruen"""
    q = int(cl(k) * 20); kk = ("lo", key, q)
    if q == 0: return sp
    if kk not in _c:
        if sum(z[0] == "lo" for z in _c) > 70: [_c.pop(z) for z in [z for z in _c if z[0] == "lo"]]
        im = sp.m[0].copy(); h, w = im.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); al = im[..., 3:4].astype(np.float32) / 255; f = im[..., :3].astype(np.float32)
        for i, (x, y, r) in enumerate(P_):
            R = r * w * eout(cl(q / 20 * (1 + .5 * (len(P_) > 1)) - i * .5 / len(P_)), 2)
            if R < 2: continue
            w_ = np.arctan2(yy - y * h, xx - x * w); d = np.hypot(xx - x * w, yy - y * h) / (1 + .15 * np.sin(w_ * 3 + i) + .07 * np.sin(w_ * 7 + i * 2)); m = np.clip((R - d) / 2 + .5, 0, 1)[..., None] * al; f = f * (1 - m) + np.array((138, 176, 236), np.float32) * m * (1 - .30 * np.clip((R - d) / R < .25, 0, 1)[..., None]); g = np.clip(1 - np.abs(d - R - 3) / 8, 0, 1)[..., None] * al; f = f * (1 - g) + np.array((40, 200, 150), np.float32) * g
        im[..., :3] = f.clip(0, 255); _c[kk] = Spr(im, True)
    return _c[kk]
def du_loch(P, name, x, fuss, s, P_, k, rot=0., fr=None, h=0.):
    q = prop(name); i = (int(P.t * 30) if fr is None else fr) % q["n"]; sp = locher(q["spr"][i], (name, i, len(P_)), P_, k); X, Y, z = P.xy(x, fuss - (.37 + 1.24) * 293 * s - h); blit(P.img, sp.shadow(), X + 18 * s * z, Y + 30 * s * z, s * z * 4, rot, .4); blit(P.img, sp, X, Y, s * z, rot)
def vega(P, x, y, s, rot=0., kugel=True):
    """Sonde mit Landekugel obenauf"""
    r = math.radians(rot); kugel and teil_(P, "vega_kugel", x + sn(r) * 345 * s, y - cs(r) * 345 * s, .72 * s, rot); teil_(P, "vega_sonde", x, y, s, rot)
def vballon(P, x, y, s, auf=1., sw=0., lampe=0., gl=1., a=1.):
    """Vega-Ballon mit Gondel; (x, y) = Mitte der Huelle, auf = aufgeblasen 0..1"""
    u = 339.6 * s; r = math.radians(sw); R = 2 * u * auf; gx, gy = x - sn(r) * (2 * u + 2.35 * u), y + cs(r) * (2 * u + 2.35 * u); A, B = P.xy(x - sn(r) * (R + .3 * u * auf), y + cs(r) * (R + .3 * u * auf)), P.xy(gx + sn(r) * 1.65 * u, gy - cs(r) * 1.65 * u)
    for c, th in (((70, 50, 60), 4), ((240, 246, 255), 2.2)): cv2.line(P.img, (int(A[0] * 8), int(A[1] * 8)), (int(B[0] * 8), int(B[1] * 8)), c, max(1, int(th * s / .2)), cv2.LINE_AA, 3)
    g = s * 339.6 / 273.8 * .86; teil_(P, "vega_gondel", gx, gy, g, sw); teil_(P, "vega_ballon", x, y + .40 * u * auf * 1, s * auf, sw * .4, a)
    if lampe: P.halo(gx - 40 * g, gy + 250 * g, 90 * g / .3 * (1 + .25 * sn(P.t * 9)), (255, 90, 60), .9 * lampe); P.halo(x, y, 2.6 * u, (150, 170, 255), .25 * lampe)
    return gx, gy, g
def sog(P, name, t, t0, dauer, seite, s, cx=540, cy=620, hoch=1, spin=200, drehs=1.35):
    """Ding treibt von aussen heran und faellt auf einer Spirale ins Loch; seite -1 links, 1 rechts; hoch 1 oben, -1 unten"""
    u = (t - t0) / dauer
    if not 0 < u < 1: return
    v = u ** 1.35; R = lerp(1120, 60, eout(v, 1.25) if 0 else v ** .8); w0 = (0 if seite > 0 else pi) - seite * hoch * .58; w = w0 - seite * hoch * drehs * 2 * pi * max(0, v - .25) ** 1.7; x, y = cx + R * cs(w), cy + R * sn(w) * lerp(1., .62, ss(500, 200, R)) * (.9); q = s * lerp(1, .10, ss(.45, 1, v)); rot = spin * v * v * 3 * seite + 12 * sn(t * 1.3 + t0); z = ss(.55, .95, v); pr = prop(name); sp = pr["spr"][0 if name in ("bleisoldat", "luftballon") else int(t * 30) % pr["n"]]; X, Y, zz = P.xy(x, y); f = 1 - .9 * ss(.86, 1, v)
    if z > .05: rot = math.degrees(math.atan2(cy - y, cx - x)) - 90
    blit(P.img, sp, X, Y, q * zz * (1 + .5 * z), rot, f, sx=max(.2, 1 - .65 * z), tint=(1 - .15 * z, 1 - .2 * z, 1))
def schlauch_(P, pts):
    """blauer Atemschlauch (weiche Kurve)"""
    p = np.array(pts, float); u = np.linspace(0, len(p) - 1, 60); q = np.stack([np.interp(u, range(len(p)), p[:, j]) for j in (0, 1)], 1); g = np.stack([np.convolve(np.pad(q[:, j], 9, "edge"), np.hanning(19) / np.hanning(19).sum(), "valid") for j in (0, 1)], 1); g[0], g[-1] = p[0], p[-1]; L = [np.int32([(P.xy(a, b)[0] * 8 + d, P.xy(a, b)[1] * 8 + d) for a, b in g]) for d in (0, -40)]
    for l, c, w in ((L[0], (150, 84, 20), 34), (L[0], (255, 158, 50), 27), (L[1], (255, 214, 160), 7)): cv2.polylines(P.img, [l], False, c, w, cv2.LINE_AA, 3)
def maske_(P, x, y, s, rot):
    """nur die Maske, ohne Flasche"""
    if "mk" not in _c: m = prop("atemmaske")["spr"][0].m[0].copy(); m[:, int(m.shape[1] * .50):] = 0; _c["mk"] = Spr(m[:, :int(m.shape[1] * .52)].copy(), True)
    X, Y, z = P.xy(x, y); blit(P.img, _c["mk"].shadow(), X + 12, Y + 22, s * z * 4, rot, .35); blit(P.img, _c["mk"], X, Y, s * z, rot)
def vorschau(P, a, b, t, k):
    """Bild im linken Rahmen, bis YouTube die Karte zeigt: «du» faellt ins Schwarze Loch"""
    x0, y0, x1, y1 = int(a[0]) + 3, int(a[1]) + 3, int(b[0]) - 3, int(b[1]) - 3
    if k < .01 or x1 - x0 < 300: return
    w, h = x1 - x0, y1 - y0; B = np.empty((S3.H, S3.W, 3), np.uint8); B[:] = (52, 14, 26); r = np.random.default_rng(3); [cv2.circle(B, (int(r.uniform(0, w)), int(r.uniform(0, h))), int(r.integers(1, 3)), (230, 210, 200), -1, cv2.LINE_AA) for _ in range(50)]
    sp = LO.bild(t, 80, 840, "gold"); S3.halo(B, w * .66, h * .52, h * .9, (255, 150, 70), .6); blit(B, sp, w * .66, h * .52, h * .00155, -14); u = (t * .32) % 1; q = prop("du_faellt")["spr"][int(t * 30) % 40]; blit(B, q, lerp(w * .12, w * .58, u ** 1.5), lerp(h * .30, h * .52, u), lerp(.27, .03, u ** 1.3), 40 + 160 * u); B = B[:h, :w]
    m = np.zeros((h, w), np.uint8); cv2.rectangle(m, (20, 0), (w - 20, h), 255, -1); cv2.rectangle(m, (0, 20), (w, h - 20), 255, -1); [cv2.circle(m, c, 20, 255, -1, cv2.LINE_AA) for c in ((20, 20), (w - 20, 20), (20, h - 20), (w - 20, h - 20))]; m = (m / 255. * k)[..., None]; X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(S3.W, x1), min(S3.H, y1); R = P.img[Y0:Y1, X0:X1]; c = (slice(Y0 - y0, Y1 - y0), slice(X0 - x0, X1 - x0)); R[:] = (R * (1 - m[c]) + B[c] * m[c]).astype(np.uint8)
def planet_sog(P, name, x, y, R, t, t0, cx=540, cy=620, gl=None):
    """Planet haengt erst herum, dann wird er ab t0 hineingezogen"""
    u = (t - t0) / 1.25
    if u >= 1: return
    v = ein(cl(u), 2.2); w = math.atan2(y - cy, x - cx) + 2.6 * v; d = math.hypot(x - cx, y - cy) * (1 - v); X, Y = cx + d * cs(w), cy + d * sn(w); r = R * (1 - .9 * v); P.planet(name, X, Y, r, lon=t * 18, lat=8, sun=(-38, 22)); mood = ("sleep" if 0 else "happy") if t < t0 - .15 else "wow"; r > 10 and P.eyes(X, Y, r * (.9 if name == "saturn" else 1), mood, t, ((cx - X) / 700, .2)); u > 0 and P.trail([(cx + d * cs(w - .5 * q) * (1 + .12 * q), cy + d * sn(w - .5 * q) * (1 + .12 * q)) for q in np.linspace(1, 0, 12)], (130, 200, 255), 14 * (1 - v), .6)
ACHT = [("mercury", "Merkur"), ("venus", "Venus"), ("mars", "Mars"), ("jupiter", "Jupiter"), ("saturn", "Saturn"), ("uranus", "Uranus"), ("neptune", "Neptun"), ("titan", "Titan")]

def direct(V):
    Z = worte(V); T = V.dur; B, F, N = Z["beweis"], Z["fazit"], Z["ende"]
    wirk, j85, zwei, sow, sond, gef, hel = B("wirklich"), B("1985"), B("zwei"), B("sowjetischen"), B("Sonden"), B("Gefüllt"), B("Helium"); s46, std, lang, fnk, auw = B("46"), B("Stunden"), B("lang"), B("funkten"), B("Wolken", 1)
    atl, mens, niem, vers, und, hak, dies, nich, wass = B("Atemluft"), B("Menschen"), B("niemand"), B("versucht"), B("Und", 2), B("Haken"), B("Diese"), B("nicht"), B("Wasser")
    A1, A2, A3, A4, A5 = j85 - .12, gef - .10, s46 - .12, B("Mit", 2) - .05 if 0 else atl - .30, und - .08
    tropf, treff = nich + .62, wass + .42
    # ------------------------------------------------ Beweis
    def sonde_ort(i, t):
        u = (t - A1 - .05 - .30 * i) / 1.9; d = lerp(.10, 1., eout(cl(u), 2.6)); zx, zy, zs = ((150, 690, .46), (690, 560, .33))[i]; sx, sy = ((-900, 420), (-760, 1500))[i]; dr = max(0, t - A1 - 1.5)
        return zx + (sx - zx) * (1 / d - 1) / 9 + 22 * dr, zy + (sy - zy) * (1 / d - 1) / 9 - 6 * dr, zs / d ** .72, ((-14, 12)[i]) * (1 - eout(cl(u), 2)) + (5, -6)[i] + 2 * sn(t * 1.3 + i), u
    def beweis(P, t, oxi):
        t > A2 - .30 and t < A5 + .2 and not A4 < t < A5 and verlauf(P.fixed, [(0, (30, 22, 60)), (1, (120, 70, 90))], ss(A2 - .30, A2 - .08, t))
        Q = P.teil(0, A1, None, "links")
        if Q:      # wirklich? kleine Ballone umkreisen die Venus
            x, y, R = 1010, 700, 250 + 26 * ss(0, A1, t); L = []
            for i in range(3): w = t * 1.15 + i * 2.1; k = back((t - .50 - .16 * i) / .4, 1.6) if t > .5 + .16 * i else 0; L.append((sn(w), x + 1.30 * R * cs(w), y + (-215, 165, -170)[i] + 34 * sn(w), (.088 + .018 * sn(w)) * k))
            [vballon(Q, a, b, s, sw=6 * sn(t * 2 + a)) for d, a, b, s in L if d < 0 and s > .005]; Q.planet("venus", x, y, R, lon=8 * t, lat=6, sun=(-38, 18), glow=(255, 190, 90)); Q.eyes(x, y, R, "happy", t, (-.4, .1)); [vballon(Q, a, b, s, sw=6 * sn(t * 2 + a)) for d, a, b, s in sorted(L) if d >= 0 and s > .005]
            Q.stempel("WIRKLICH PASSIERT", 300, 440, wirk - .05, None, "gruen", 74, -6)
        Q = P.teil(A1, A2, "rechts", "unten")
        if Q:      # zwei Sonden rasen vorbei, jede setzt eine Kugel ab
            R = 620; x, y = 1060, 1290 - 50 * ss(A1, A2, t); Q.halo(x, y, R * 1.5, (255, 180, 90), .5); Q.planet("venus", x, y, R, lon=8 * t, lat=6, sun=(-38, 24), glow=(255, 200, 120)); Q.word("1985", 1195, 400, 215, j85 - .02, None, "gold", .05, maxw=640)
            for i in (1, 0):
                X, Y, s, rot, u = sonde_ort(i, t); lo = sow + .10 + .28 * i
                if u < .02: continue
                f = cl((t - lo) / (A2 + .15 - lo)); kx, ky = X + sn(math.radians(rot)) * 345 * s, Y - cs(math.radians(rot)) * 345 * s; zx, zy = ((760, 860), (1200, 830))[i]
                if f > 0:
                    g = f ** 1.25; bx, by = lerp(kx, zx, g), lerp(ky, zy, g ** 1.5) - 130 * sn(pi * g); bs = .72 * s * lerp(1, .20, g); gl = ss(.55, .85, f); ang = math.degrees(math.atan2(-(zy - ky) * 1.3, zx - kx)); gl > .02 and Q.eintritt(bx, by, 330 * bs, -ang, gl); teil_(Q, "vega_kugel", bx, by, bs, 40 * f); f < .25 and Q.burst(kx, ky + 160 * s, lo, 14, "spark", 160, .5, i)
                vega(Q, X, Y, s, rot, f <= 0); u > .75 and Q.tag(("Vega 1", "Vega 2")[i], X, Y + 330 * s + 30, 44, "blau", zwei + .12 * i)
        Q = P.teil(A2, A3, "oben", None) if t < A3 else None
        if Q:      # der Ballon blaeht sich auf: Helium stroemt hinein, dann Blick hinein
            n = .55; pos = (2 + .2 * (t - A2), 20 + .5 * (t - A2), 2.5); wolken_zeit(Q, pos, 0, -6, .35, .9); auf = .16 + .84 * back((t - gef - .05) / 1.0, 1.5) if t > gef + .05 else .16; x, y = 500 + 10 * sn(t), 590 - 40 * ss(gef, hel, t) + 260 * (1 - eout((t - A2 + .3) / .7)); k = ss(hel - .45, hel - .1, t); Q.halo(x, y, 640, (255, 220, 170), .35 * auf)
            R = 2 * 339.6 * .32 * auf; gx, gy, g = vballon(Q, x, y, .32, auf, 3 * sn(t * 1.6), 0, a=1 - .62 * k); r = np.random.default_rng(5)
            for i in range(22): w, q, v = r.uniform(0, 6.28), r.uniform(.05, 1) ** .5, r.uniform(.6, 1.3); k > .05 and teil_(Q, "teil_helium", x + cs(w + t * .8 * v) * q * R * .78, y + sn(w * 1.3 + t * .9 * v) * q * R * .78, .13 * k * r.uniform(.8, 1.2), 15 * sn(t * 2 + i), 1., r.random(), sh=.18)
            for i in range(16):
                u = (t - gef + .1 - .055 * i) / .55; sx, sy = (-420, 1080) if i % 2 else (1180, 1160)
                if 0 < u < 1 and u < 1: teil_(Q, "teil_helium", lerp(sx, x, u), lerp(sy, y + R, u) - 200 * sn(pi * u), .20 * (1 - .5 * u), 220 * u, 1., .1 * i)
            Q.word("HELIUM", 1130, 620, 190, hel - .12, None, "gold", .03, "pop", maxw=620); Q.burst(x, y, gef + .55, 26, "star", 620, .8, 3, size=.6)
        if A3 <= t < A4 + .05:      # 46 Stunden: von der Nacht in den Tag
            Q = P; e = t - A3; v0 = 1 - ss(A3, A3 + .5, t); kn = (1 - ss(auw - .9, auw + .75, t)) * lerp(1, .35, v0); ab = .9 * v0 + ss(auw - 1.3, auw - .2, t) * (1 - ss(auw + .2, auw + 1.0, t)); pos = (4 + .55 * e, 40 + 1.5 * e, 2.25 + .05 * e); wolken_zeit(Q, pos, 4, -3.5, kn, ab); z = 1 + .05 * e
            x2, y2 = 1010 + 16 * e, 690 - 6 * e; vballon(Q, x2, y2, .085, 1, 4 * sn(t * 1.3 + 1), kn); x, y = lerp(330 - 20 * e, 500, v0), lerp(560 + 8 * sn(t * 1.2), 550, v0); gx, gy, g = vballon(Q, x, y, lerp(.265 * z, .32, v0), 1, 3.5 * sn(t * 1.05), kn)
            LS.wolken(Q, pos, 4, -3.5, 46, t, licht=mix3((206, 142, 86), (46, 54, 118), round(kn * 40) / 40), schatten=mix3((176, 104, 74), (17, 17, 52), round(kn * 40) / 40), dunst=mix3(VD, (40, 42, 100), round(kn * 40) / 40), so=(26, 15), bis=1.4)
            ex, ey = 1330, 440; ek = back((t - fnk + .25) / .4, 1.6) if t > fnk - .25 else 0
            if ek > .02: Q.halo(ex, ey, 190, (110, 180, 255), .6 * ek); Q.planet("earth", ex, ey, 66 * ek, lon=t * 20, lat=12, sun=(-38, 22)); Q.eyes(ex, ey, 66 * ek, "happy", t, (-.7, .3)); Q.tag("Erde", ex, ey + 104, 40, "blau", fnk)
            funk(Q, gx + 20, gy - 130 * g, fnk - .05, A4 - .3, -14, 58, 3, (150, 245, 255), 900); funk(Q, x2, y2 + 60, fnk + .10, A4 - .3, -22, 60, 3, (150, 245, 255), 420); Q.word("46 STUNDEN", 880, 970, 165, s46 - .04, fnk - .10, "gold", .025, "pop", maxw=900)
        Q = P.teil(A4, A5, "unten", "oben")
        if Q:      # Bauplan: das hat noch niemand versucht
            papier(Q); R = 172; x, y = 560, 510; s, s2, yr, ys = masse(x, y, R); u = (t - A4 + .2) / 1.25
            kl = ss(atl - .05, atl + .35, t); X, Y, z = Q.xy(x, y); O = P.img.copy(); cv2.circle(O, (int(X), int(Y)), int(R * .97 * kl), (255, 210, 120), -1, cv2.LINE_AA); cv2.addWeighted(O, .42, P.img, .58, 0, P.img); r = np.random.default_rng(4)
            for i in range(16): w, q, v = r.uniform(0, 6.28), r.uniform(.05, 1) ** .5, r.uniform(.5, 1.2); kl > .3 and teil_(Q, "teil_luft", x + cs(w + t * .5 * v) * q * R * .74, y + sn(w * 1.3 + t * .6 * v) * q * R * .74, .105 * back(cl((t - atl - .02 * i) / .35)), 15 * sn(t * 2 + i), 1., r.random(), sh=.15)
            plan_(Q, "riesenballon", x, y + 221 * s, s, u); plan_(Q, "du_schaukel", x, yr + 623 * s2 - prop("du_schaukel")["spr"][0].h * 0 - 0 * s2, s2, (u - .55) * 1.8); mk = back((t - mens + .05) / .4, 1.8) if t > mens - .05 else 0
            if mk > .03: sp = prop("du_schaukel")["spr"][int(t * 30) % 60]; X, Y, z = Q.xy(1130, 720); O = P.img.copy(); cv2.circle(O, (int(X), int(Y)), int(190 * mk), (214, 150, 90), -1, cv2.LINE_AA); P.img[:] = O; blit(P.img, sp, X, Y, .56 * mk, 2 * sn(t * 1.5), 1., None, sp.h / 2 + 95) if 0 else du(Q, "du_shirt", 1130, 895, .52 * mk); cv2.circle(P.img, (int(X), int(Y)), int(190 * mk), (255, 250, 240), 8, cv2.LINE_AA); ax, ay, _ = Q.xy(x + 60, yr + 300 * s2); cv2.line(P.img, (int(X - 190 * mk), int(Y + 30)), (int(ax), int(ay)), (255, 250, 240), 6, cv2.LINE_AA)
            Q.tag("Atemluft", 250, 470, 54, "blau", atl - .02); Q.tag("Mensch", 1130, 950, 54, "orange", mens + .05)
            Q.stempel("NOCH NIE VERSUCHT", 560, 1010, niem + .05, None, "rot", 76, -4)
        Q = P.teil(A5, None, "rechts") if t > A5 - .3 else None
        if Q:      # der Haken bringt die Wolke, der Tropfen wird boese
            e = t - A5; pos = (30 + .12 * e, 60 + .25 * e, 2.6); wolken_zeit(Q, pos, 0, -7, .0, .25 * ss(nich, wass, t)); hx = 560 + 190 * math.exp(-max(0, t - hak) * 2.2) * sn((t - hak) * 4.6 + .5) * (t > hak - .8); hy = lerp(-420, 470, eout((t - und + .22) / (hak - und + .1), 1.9)) - 70 * 0; rt = (hx - 560) * -.035
            fg = eout((t - dies + .32) / .5, 2.2) if t > dies - .32 else 0; cx, cy = lerp(1900, hx, fg), lerp(470, 600, fg); gr = ss(nich - .05, nich + .45, t); zk = 1 + .10 * math.exp(-max(0, t - dies - .15) * 6) * sn(max(0, t - dies - .15) * 20)
            teil_(Q, "kranhaken", hx, hy - 95, .62, rt)
            if fg > 0:
                sp = prop("wolke")["spr"][int(t * 30) % prop("wolke")["n"]]; X, Y, z = Q.xy(cx, cy + 40); blit(P.img, sp.shadow(), X + 20, Y + 36, 1.35 * z * 4, 0, .35); blit(P.img, sp, X, Y, 1.35 * z * zk, rt, 1., tint=mix3((1, 1, 1), (.58, 1.0, .90), gr))
            if t > hak - .10 and t < dies + .1: Q.word("DER HAKEN", 980 if 0 else 1060, 700, 150, hak - .28, dies - .22, "rot", .025, "pop", maxw=720)
            tx, ty = cx - 20, cy + 150; gk = back((t - dies - .30) / .5, 1.6) if t > dies + .3 else 0; f = cl((t - tropf) / (treff - tropf)); dx, dy = lerp(tx, 760, f), lerp(ty + 70, 1015, f ** 1.8); mx = 800
            if t < treff - .02: du(Q, "du_shirt", mx, 1180 + 300 * (1 - eout((t - dies) / .45)), .54) if t > dies else None
            else: kl = (t - treff) / .7; du_loch(Q, "du_faellt", mx + 5 * sn(t * 46) * math.exp(-(t - treff) * 2), 1180 + 20, .54, [(.475, .565, .060)], kl, fr=int(t * 20) % 40 // 2 * 2)
            if t > dies + .3 and f < 1:
                wb = 1 + .10 * sn(t * 11); bl = prop("tropfen")["spr"][0]; X, Y, z = Q.xy(dx, dy); g_ = .56 * gk
                if gr < 1: blit(P.img, bl, X, Y, g_ * z * (1 - gr) ** .3 * 1.0, 4 * sn(t * 5), 1 - gr, sx=1 / wb)
                if gr > 0: teil_(Q, "saeuretropfen", dx, dy, .50 * gk * (1 + .25 * sn(pi * gr)) * (1 - .25 * f), 4 * sn(t * 5), gr)
                Q.tag("Wasser?", dx - 250, dy + 10, 62, "blau", dies + .45, nich - .05); Q.tag("KEIN WASSER!", cx - 385, cy + 228, 62, "rot", nich + .05, None)
            if t > treff: Q.burst(mx - 25, 1040, treff, 26, "spark", 300, .6, 2, ((90, 255, 190), (255, 255, 255))); rauch(Q, mx + 70, 1010, treff, 7, (.80, 1., .88), .55, 1.3, 3, 60, 300); Q.word("ZISCH!", 1190, 740, 150, treff + .02, None, "gruen", .02, "pop", maxw=560)
        PT.ballon(P, 1); oxi(); A2 < t and nachhall(P)

    # ------------------------------------------------ Fazit
    G1, G2, G3, G4, G5 = F[1] - .12, F[2] - .10, F("ausgerechnet") - .22, F[3] - .12, F[4] - .12
    laeng, minu, ball_, daraus, stund, vllt, tage = F("längsten"), F("Minute"), F("Ballon"), F("daraus"), F("Stunden"), F("Vielleicht"), F("Tage"); ausg, venu = F("ausgerechnet"), F("Venus"); tsh, reicht, nicht, best, swf, mask, klei, hlt, aber, keinen, druck = F("T-Shirt"), F("reicht"), F("nicht"), F("bestehen"), F("Schwefelsäure"), F("Maske"), F("Kleidung"), F("aushält"), F("Aber", 2), F("keinen"), F("Druckanzug")
    saew, der2, allen, an_, ger, atm = F("Säurewolke"), F("Der", 2) if 0 else F[4] + 0, F("allen"), F("dem", 1), F("gerade"), F("atmest"); G6 = F("beste", 3) - .30
    BX = [(-70 + 206 * i, 1000 - 46 * sn(pi * i / 7), (62, 84, 74, 108, 86, 84, 84, 70)[i]) for i in range(8)]; WAND = 1150; LY = [352 + 103 * i for i in range(8)]; RENN = (G1 + .15, minu)
    def welt(Q, i, x, y, R, mood, t, a=1.): Q.planet(ACHT[i][0], x, y, R * (.72 if i == 4 else 1), lon=t * 24 + 40 * i, lat=8, sun=(-38, 22)); Q.eyes(x, y, R * (.72 if i == 4 else 1), mood, t, (.2, 0))
    MAUER = [(WAND + (j - .5) * 74, 330 + 62 * i + 0, (i + j) % 2, i * 2 + j) for i in range(14) for j in range(2)]
    def cam_w(t): return lerp(0, 6250, ss(daraus + .15, tage + .35, t) ** .9) if t > daraus else 0.
    def fazit(P, t, oxi):
        Q = P.teil(F.a, G1, None, "links")
        if Q:      # Showbuehne: wer gewinnt?
            e = t - F.a; sl = lambda i, v: 540 + 620 * sn(v * t * (1 + 1.4 * ss(laeng + .5, laeng + 1.3, t)) + i * 2.1); w = F("Wo"); akt = int((t - w) / .25) if t > w else -1
            buehne(Q, t, [(sl(0, 1.7), 1040, 150, 200, (255, 190, 110)), (sl(1, 1.35), 1040, 150, 540, (130, 190, 255)), (sl(2, 1.55), 1040, 150, 880, (255, 130, 190))], ss(F.a - .1, F.a + .4, t))
            for i, (x, y, R) in enumerate(BX):
                h = fall(t, F.a + .05 + .07 * i, 900); hp = 46 * sn(pi * cl((t - w - .25 * i) / .34)) if h is not None else 0
                if h is not None: welt(Q, i, x, y - h - hp, R, "wow" if t > laeng - .1 or abs(i - akt) < 1 else "happy", t); Q.tag(ACHT[i][1], x, y + R + 42, 36, "dunkel", F.a + .5 + .05 * i)
            Q.p("fragezeichen", 650, 660 + 8 * sn(t * 2), 1.15 * (1 + .12 * math.exp(-max(0, t - laeng) * 5)), w - .15, None, rot=7 * sn(t * 3), frame=0); Q.word("AM LÄNGSTEN?", 650, 400, 170, laeng - .25, None, "gold", .02, "pop", maxw=1100)
        Q = P.teil(G1, G3, "rechts", "links")
        if Q:      # Wettlauf: alle laufen gegen die Mauer bei 1 Minute, dann bricht der Ballon durch
            cw = cam_w(t); bruch = daraus + .28; dz = ss(bruch, bruch + .35, t)
            if dz < 1: verlauf(Q, [(0, (22, 16, 58)), (1, (64, 32, 96))])
            if dz > 0:      # Stunden und Tage ueber den Wolken: es wird zweimal Nacht
                B_ = P.img.copy(); e = t - bruch; n = .5 - .5 * cs(2 * pi * e / 1.15); n = n * n * (3 - 2 * n); wolken_zeit(Q, (70 + 2.6 * e, 60 + 5.2 * e, 2.5), 8, -5, n, 4 * n * (1 - n)); dz < 1 and cv2.addWeighted(P.img, dz, B_, 1 - dz, 0, P.img)
            dz < .05 and flirren(Q, .5, (190, 170, 255), 46, (-90, -14), 9, gr=.9)
            k = cl((t - RENN[0]) / (RENN[1] - RENN[0])); zu = .10 * math.exp(-max(0, t - minu) * 6) * sn(max(0, t - minu) * 30) if t > minu else 0
            for i, y in enumerate(LY):
                if cw > 1500 or dz >= 1: break
                X0, Y0, z = Q.xy(-140 - cw, y - 44); X1, Y1, _ = Q.xy(WAND - 70 - cw, y + 44); O = P.img[max(0, int(Y0)):max(0, int(Y1)), max(0, int(X0)):max(0, int(X1))]; O.size and O[:].__setitem__(slice(None), cv2.add(O, np.full_like(O, (34, 20, 24) if i % 2 else (16, 8, 12))))
                o = (1, 0, 2, 3, 4, 5, 6, 7)[i]; gr = {1: .055, 0: .20, 2: .235}.get(o); zi = gr if gr else 1.; xa, xb = -85, WAND - 128 - 0 * i; u = min(k, zi); aus = gr is not None and k >= gr; x = lerp(xa, xb, u) - cw; rt = (not aus) and k < 1
                h = -10 * abs(sn(t * 11 + i * 1.3)) if rt and k > 0 else 0; x += (26 * zu * 10 * (1 if i % 2 else .7) - 44 * (t > minu + .25) * abs(sn((t - minu - .25) * 7.5 + .9 * i)) * ss(minu + .25, minu + .6, t) if not gr else 7 * sn(t * 2.4 + i) * ss(minu - 1, minu, t)); R = 41; Q.planet(ACHT[o][0], x, y + h, R * (.74 if o == 4 else 1), lon=(u * 900 if rt else zi * 900) + 50 * i, lat=8, sun=(-38, 22)); Q.eyes(x, y + h, R * (.74 if o == 4 else 1), "sad" if aus else "wow" if k >= 1 else "happy", t, (.6, 0))
                if rt and k > .02: Q.trail([(x - 46 - 90 * q, y + h) for q in (1, .6, .3, 0)], (255, 190, 150), 8, .5)
                if aus: ta = RENN[0] + gr * (RENN[1] - RENN[0]); Q.tag(ACHT[o][1] + (": Sekunden" if o == 1 else ": 10–15 s"), x + 232, y, 40, "rot", ta + .05)
            bx = lerp(-900, 610, eout((t - ball_ + .75) / 1.0, 2.4)) if t > ball_ - .75 else -900; R = 190; rs = prop("mauerstein")["spr"][0]; r = np.random.default_rng(8)
            bk = ein(cl((t - daraus + .12) / (bruch - daraus + .12)), 2); bwx = bx + bk * 480 if t < bruch else lerp(1090, 520, ss(bruch + .03, bruch + .42, t))
            for x, y, v, i in MAUER:
                x0 = x - cw
                if t < bruch: X, Y, z = Q.xy(x0 + 30 * zu, y); blit(P.img, rs, X, Y, 74 / rs.w * 1.14 * z, 0, 1., tint=(.85, .85, 1.0) if v else (1, 1, 1))
                else: q = t - bruch; a, sp, dr = r.uniform(-.7, .7), r.uniform(500, 1500), r.uniform(-500, 500); X, Y, z = Q.xy(x - cw * .55 + sp * q * cs(a), y + sp * q * sn(a) - 380 * q + 1300 * q * q); q < 1.4 and blit(P.img, rs, X, Y, 74 / rs.w * 1.14 * z * (1 + q), dr * q, 1., tint=(.85, .85, 1.0) if v else (1, 1, 1))
            if t < bruch: Q.tag("1 MINUTE", WAND + 200, 700 - 0, 62, "rot", G1 + .25) if 0 else Q.word("1 min", WAND + 205, 700, 118, G1 + .35, None, "rot", .02, "pop", maxw=235)
            Q.burst(1140, 600, tage, 30, "star", 800, 1., 3, size=.7); Q.word("STUNDEN", 1120, 620, 170, stund - .02, vllt - .05, "gold", .015, "pop", maxw=700); Q.word("TAGE?", 1140, 620, 215, tage - .22, None, "gold", .02, "pop", maxw=700)
            if t > ball_ - .75: dr = ss(bruch, bruch + .5, t) * (1 - ss(tage - .2, tage + .4, t)); y = 560 + 12 * sn(t * 1.6) + 20 * dr; [Q.trail([(bwx - 180 - 420 * q, y + o) for q in (1, .7, .4, .1, 0)], (255, 236, 214), 12, .5 * dr) for o in (-120, -30, 70, 330)] if dr > .05 else None; last(Q, bwx, y, R, 0., 1., -10 * dr - 14 * bk * (t < bruch) + 3 * sn(t * 1.7))
            Q.burst(WAND - cw * .6, 640, bruch, 60, "spark", 900, .8, 4, size=1.5)
        Q = P.teil(G3, G4, "rechts", "unten")
        if Q:      # die Venus steigt vom letzten auf den ersten Platz
            verlauf(Q, [(0, (40, 18, 70)), (.6, (140, 58, 90)), (1, (236, 140, 70))]); Q.strahlen(600, 720, 1250, (255, 190, 110), 16, .30 * ss(venu, venu + .3, t) + .06, 9); Q.burst(650, 480, venu + .12, 80, "confetti", 1150, 1.5, 6, size=1.5); Q.burst(650, 480, venu + .10, 30, "star", 900, 1., 4, size=.8); Q.rangliste(G3 - .1, "k6", "Venus", vorher="k5" if 0 else PT.STAND["k5"], x=650, y=735, sc=.96, wechsel=venu - .42);
        Q = P.teil(G4, G5, "oben", "links")
        if Q:      # T-Shirt reicht nicht, Anzug haelt die Saeure aus, Druckanzug braucht es nicht
            e = t - G4; pos = (60 + .15 * e, 30 + .22 * e, 2.5); wolken_zeit(Q, pos, 0, -6, 0., .5 * ss(best - .2, swf, t) * (1 - .6 * ss(klei, hlt, t))); an = klei - .02; x = lerp(560, 430, ss(aber - .35, aber + .1, t)); fs = 1172; s = .86
            sch = 5 * sn(t * 1.1)
            for q in (-1, 1):
                A, C = Q.xy(x + q * 235, fs + 6), Q.xy(x + q * 120 + sch, 150); [cv2.line(P.img, (int(A[0] * 8), int(A[1] * 8)), (int(C[0] * 8), int(C[1] * 8)), c, w_, cv2.LINE_AA, 3) for c, w_ in (((58, 74, 110), 17), ((146, 190, 226), 10))]
            A, C = Q.xy(x - 265, fs - 2), Q.xy(x + 265, fs - 2); [cv2.line(P.img, (int(A[0]), int(A[1]) + d), (int(C[0]), int(C[1]) + d), c, w_, cv2.LINE_AA) for d, c, w_ in ((14, (34, 66, 112), 30), (4, (72, 138, 200), 26), (-3, (112, 180, 234), 8))]
            wk = eout((t - best + .5) / .7, 2.4) if t > best - .5 else 0
            if t < an: du_loch(Q, "du_shirt" if t < reicht + .1 else "du_faellt", x, fs + (0 if t < reicht + .1 else 20), s, [(.50, .60, .055), (.42, .50, .040), (.57, .52, .036), (.47, .68, .042), (.55, .67, .034)], (t - reicht + .1) / 1.2, fr=None if t < reicht + .1 else int(t * 20) % 40 // 2 * 2)
            else: k = 1 + .14 * math.exp(-(t - an) * 7) * sn((t - an) * 22); du(Q, "du_saeure", x, fs, s * k); Q.burst(x, 850, an, 46, "star", 760, .9, 3, size=.8)
            if mask - .35 < t < an:      # Maske fliegt herbei und sitzt
                u = eout((t - mask + .35) / .42, 2.4); mx, my = lerp(1500, x + 330, u), lerp(420, 700, u) + 8 * sn(t * 3); schlauch_(Q, [(mx + 30, my - 20), (mx + 130, my - 70), (mx + 150, my - 260), (mx + 60, 200)]); maske_(Q, mx, my, 1.0, 10 * (1 - u) + 3 * sn(t * 3))
            if wk > .01 and t < aber + .2: wx = lerp(-900, -40, wk) + 1500 * ein(cl((t - aber + .30) / .5), 2) * -1; teil_(Q, "saeurewolke", wx + 12 * sn(t), 560 + 10 * sn(t * 1.4) - 60 * ss(mask - .3, mask, t), .46)
            r = np.random.default_rng(6)      # Saeureregen: trifft das Hemd, prallt am Anzug ab
            for i in range(90):
                t0 = tsh - .1 + .08 * i; x0 = r.uniform(-330, 330); ht = r.uniform(.30, .75); u = (t - t0) / .55; zx = x + x0; off = abs(x0) < 150
                if t0 > aber - .2 or u <= 0: continue
                ziel = fs - 520 * s * ht - 60 if off else 1230
                if u < 1: teil_(Q, "saeuretropfen", zx + (1 if x0 > 0 else -1) * (330 if off else 20) * (1 - u), lerp(250, ziel, u ** 1.4), .19, 0, 1., r.random() * 0, sh=.15)
                elif off and u < 1.9: v = (u - 1) / .9; q = 1 if x0 > 0 else -1; (teil_(Q, "saeuretropfen", zx + q * 420 * v, ziel - 300 * v + 620 * v * v, .15 * (1 - .4 * v), q * 260 * v, 1 - ss(.7, 1, v), sh=.1) if t0 + .55 > an else Q.halo(zx, ziel, 90 * (1 - v), (150, 255, 120), .8 * (1 - v)))
            if t > mask + .15: Q.tag("Maske", 1150, 640, 54, "blau", mask + .15, aber - .3)
            if t >= an: schlauch_(Q, [(x + 199, fs - 850), (x + 190, fs - 900), (x + 150, 180)])
            if t > an: Q.tag("säurefester Anzug", 1150, 770, 54, "lila", an + .12, aber - .3); Q.p("haken", 1440, 750, .24, hlt + .05, aber - .3, frame=0); Q.p("haken", 1300, 625, .24, hlt - .05, aber - .3, frame=0)
            if t < an: lo_ = ss(reicht, reicht + .25, t); mu = (x - 2, fs - 492); en = (lerp(mu[0], x + 250 + 24 * sn(t * 2.2), lo_), lerp(mu[1], 560 + 10 * sn(t * 2), lo_)); schlauch_(Q, [en, (en[0] + 40, en[1] + 62 * (1 - lo_) + 30 * lo_), (x + 215, 600 - 60 * lo_), (x + 205, 420), (x + 150, 180)]); X, Y, z = Q.xy(*en); cv2.circle(P.img, (int(X), int(Y)), 27, (48, 36, 40), -1, cv2.LINE_AA); cv2.circle(P.img, (int(X) - 3, int(Y) - 3), 13, (76, 78, 240), -1, cv2.LINE_AA)
            reicht < t < an and [rauch(Q, x + q, 960, reicht + .1, 6, (.80, 1., .88), .5, 1.5, 400 + q, 70, 320) for q in (-190, 190)]
            Q.tag("SCHWEFELSÄURE", 1060, 440, 74, "gruen", swf - .10, mask - .35)
            if t > aber - .3:      # Druckanzug: unnoetig
                u = fall(t, aber - .22, 1000); weg = ein(cl((t - druck - .95) / .5), 2); ax = 1060
                if u is not None: du(Q, "anzug_voll", ax, fs - u + 900 * weg, s * .97, rot=18 * weg); Q.tag("Druckanzug", ax, 560 - 90, 56, "dunkel", aber + .1); Q.strike(ax, 830, 560, -52, druck - .02, None); Q.strike(ax, 830, 560, 52, druck + .12, None)
        Q = P.teil(G5, G6, "rechts", "zoom")
        if Q:      # Pokal fuer die Saeurewolke
            k = ss(saew - .25, saew, t); sl = lambda i: lerp(540 + 560 * sn(1.9 * t + i * 2.1), (380, 560, 740)[i], k); buehne(Q, t, [(sl(0), 1080, 170, 200, (255, 200, 120)), (sl(1), 1080, 190, 540, (190, 255, 120)), (sl(2), 1080, 170, 880, (255, 200, 120))])
            for i, (x, y, R) in enumerate([(0, 1095, 60), (140, 1105, 66), (1215, 1090, 84), (1385, 1085, 70)]): welt(Q, (0, 2, 3, 5)[i], x, y - 24 * abs(sn(t * 7 + i)) * (t > saew), R, "wow" if t < saew else "happy", t)
            Q.p("podest_zwei", 560, 1085, .80, None, frame=0, sh=.4) if 0 else None; h = fall(t, saew - .36, 900); Q.strahlen(560, 690, 900, (210, 255, 130), 16, .35 * k, 12)
            if h is None: Q.p("fragezeichen", 560, 720, 1.05, G5 + .05, None, rot=8 * sn(t * 4), frame=0)
            else: teil_(Q, "saeurewolke", 560, 775 - h + 8 * sn(t * 2), .68 * (1 + .05 * sn(t * 5) * math.exp(-(t - saew) * 2))); tp(Q, "pokal", 985, 985 - (fall(t, saew - .12, 900) or 0) if fall(t, saew - .12, 900) is not None else -900, .74, rot=3 * sn(t * 3)); Q.burst(560, 640, saew, 70, "confetti", 1100, 1.5, 3, size=1.5)
            Q.word("BESTER ORT", 560, 400, 150, F("beste", 2) - .05, None, "gold", .02, "pop", maxw=900) if t < der2 + 99 else None
        if t > G6 - .05: heim(P, t)
        uw = F[5] - .3; G3 - .2 < t < G6 + 9 and PT.ballon(P, 1 - 2 * ss(G6, G6 + .6, t), 1 - .22 * ss(an_, an_ + .5, t))
        t < G3 - .2 and PT.ballon(P, 1); oxi(); G4 < t and nachhall(P)
    HIM = [(0, (74, 156, 236)), (.45, (150, 208, 248)), (.62, (226, 240, 246)), (1, (236, 240, 220))]
    def wiese(P, t, k=1., dk=0.):
        verlauf(P, HIM, k)
        if k < .98: return
        P.halo(1260, 440, 620, (255, 236, 180), .55); P.halo(1260, 440, 210, (255, 250, 226), .9)
        for i, (x, y, s, v) in enumerate(((-250, 430, .62, 9), (340, 380, .44, 6), (900, 500, .36, 5), (1420, 620, .5, 8))): tp(P, "wolke", x + v * (t - G6), y, s, sh=0, frame=0)
        land(P, "tagland", 745, 1.20, 560); tp(P, "haus_gross", 1210, 1075, .62, foot=True, sh=.25, frame=0) if 0 else None; land(P, "wiesenfeld", 985, 1.62, 540); tp(P, "baum", 1290, 1150, 1.25, foot=True, rot=.8 * sn(t * 1.2), sh=.3)
        for i in range(3): u = (t * .11 + i * .3) % 1; tp(P, "vogel", lerp(-560, 1640, u), 470 + 60 * i + 26 * sn(t * 2 + i), .22, sh=0)
    def heim(P, t):
        """von der Venus nach Hause: die Erde waechst, durch die Wolken, auf die Wiese"""
        lan = an_ + .10; u = ss(G6, lan, t); w = ss(lan - .22, lan - .02, t); auf_ = ss(lan - .03, lan + .30, t)
        if t < lan:
            R = 46 * (1050 / 46) ** (u ** 1.1); x, y = lerp(700, 560, u), lerp(690, 900, u); P.halo(x, y, R * 1.7, (90, 160, 255), .55); P.planet("earth", x, y, R, lon=10 + 9 * (t - G6), lat=lerp(14, 40, u), sun=(-30, 24), glow=(120, 190, 255)); R < 420 and P.eyes(x, y, R, "love", t, (0, 0), 1 - ss(300, 420, R)); P.word("DER BESTE", 560, 410, 170, allen - .30, lan - .45, "gold", .018, "pop", maxw=900)
            if w > .01: P.img[:] = (P.img * (1 - w) + np.array((250, 244, 236), np.float32) * w).astype(np.uint8)
            return
        z = 1 + .55 * (1 - eout((t - lan) / .9, 3)); A = S3.Pen(P.st, P.img, t, (P.cam[0], P.cam[1] - 90 * (z - 1), P.cam[2] * z, P.cam[3], P.cam[4])); A.fixed = P.fixed; wiese(A, t); x, fs = 600, 1165; c = t - atm + .30; fr = 0 if c < 0 else (c / .95 * 30 if c < .95 else 30 + (c - .95 - .25) / 1.5 * 30 if c > 1.2 else 30) ; c2 = c - 2.7; fr = fr if c < 2.7 else (c2 % 3.0) / 1.2 * 30 if c2 % 3.0 < 1.2 else 30 + (c2 % 3. - 1.2) / 1.8 * 30; fr = int(fr / 2) * 2 % 60; br = .5 - .5 * cs(2 * pi * fr / 60); du(A, "du_atmet", x, fs, .84, frame=fr)
        ein_z = (0 <= c < 1.2) or (c > 2.7 and c2 % 3. < 1.2); m = (x - 6, fs - (1.24 + .72) * 293 * .84)
        for i in range(11):      # Luft stroemt zur Nase und wieder hinaus
            q = (i * .618) % 1; v = ((t * .62 + q) % 1); s_ = 1 if i % 2 else -1; X = m[0] + s_ * lerp(620, 30, v) ; Y = m[1] + lerp(-210 + 380 * ((i * .37) % 1), 6, v ** .8) + 20 * sn(t * 2 + i); a = ss(0, .15, v) * (1 - ss(.86, 1, v)) * ss(atm - .35, atm, t); a > .02 and teil_(A, "teil_luft", X, Y, .25 * (1 - .5 * v), 20 * sn(t * 2 + i), a, q, (1.1, 1.2, 1.25), sh=.1)
        if auf_ < 1: P.img[:] = (P.img * auf_ + np.array((250, 244, 236), np.float32) * (1 - auf_)).astype(np.uint8)
        flirren(P, .5, (255, 250, 210), 40, (26, -22), 7, gr=.9)

    # ------------------------------------------------ Ende: Schwarzes Loch
    harm, hier, sl_, abo, reise_ = N("harmlos"), N("Hier"), N("Schwarzes"), N("Abo"), N("Reise"); LX, LYY = 540, 640
    HP = [("mars", -250, 520, 92, .0), ("jupiter", 1230, 560, 150, .42), ("neptune", 240, 420, 74, .20), ("saturn", 880, 400, 84, .58), ("mercury", 1420, 900, 54, .30), ("uranus", -330, 900, 88, .50), ("venus", 120, 830, 96, .12)]
    SACHEN = [("liegestuhl", -1, .30, -1), ("kuh", 1, .38, -1), ("kuechenofen", -1, .24, -1), ("donut", 1, .30, -1), ("marsmaske", -1, .26, -1), ("sonnenschirm", 1, .34, -1), ("bleisoldat", -1, .24, -1), ("kokosdrink", 1, .30, -1), ("vega_gondel", -1, .17, -1), ("druckuhr", 1, .24, -1), ("pool", -1, .30, -1), ("vega_sonde", 1, .20, -1)]
    def ende(P, t, oxi):
        dk = ss(N.a - .0, N.a + .45, t); tief = ss(harm - .2, hier, t)
        if t < N.a + .5: B_ = P.img.copy(); heim(P, t); P.img[:] = (P.img * (1 - dk) + B_ * dk).astype(np.uint8)
        r = 118 * back((t - harm + .10) / .6, 1.3) if t > harm - .1 else 0; r *= 1 + .02 * sn(t * 1.7); gz = ss(hier - .1, hier + .5, t)
        if r > 1: P.halo(LX, LYY, 1100, (255, 130, 60), .30 * tief); LO.loch(P, LX, LYY, r, 80, 1., "gold", -14 + 3 * sn(t * .35), 1., tempo=1.0)
        for n_, x, y, R, d in HP:
            k = back((t - N.a - .15 - .5 * d) / .45, 1.5) if t > N.a + .15 + .5 * d else 0; k > .02 and planet_sog(P, n_, x, y + 8 * sn(t * 1.5 + x), R * k, t, harm + .25 + d * 1.5, LX, LYY)
        rg = np.random.default_rng(12)
        for i in range(46):      # Lichtstaub kreist hinein
            o_, w0, v_, th = rg.random(), rg.uniform(0, 6.28), rg.uniform(.10, .20), rg.uniform(3, 7)
            if r < 20: continue
            q = (o_ + t * v_) % 1; R = lerp(1050, 130, q ** .8); w = w0 + 4.2 * q * q; a = ss(0, .2, q) * (1 - ss(.88, 1, q)); P.trail([(LX + R * (1 + .03 * j) * cs(w - .05 * j), LYY + R * (1 + .03 * j) * sn(w - .05 * j) * .62) for j in (4, 3, 2, 1, 0)], (120, 196, 255) if i % 3 else (255, 210, 170), th, .75 * a * tief)
        for i, (n_, se, s, ho) in enumerate(SACHEN * 2): sog(P, n_, t, hier + .6 + 1.95 * i * .5 * 1.12, 5.2, se, s, LX, LYY, ho)
        t < abo - .1 and r > 60 and LO.gesicht(P, LX, LYY, r * .92, "boese", (.3 * sn(t * 2), .2), ss(harm + .1, harm + .3, t) * (1 - ss(abo - .35, abo - .1, t)), .5 + .5 * sn(t * 6))
        for i, (x, tx) in enumerate(((-75, "Sturz ins Schwarze Loch"), (1155, "Noch mehr Weltall"))):
            t0 = hier - .06 + .25 * i; k = back((t - t0) / .45, 1.4)
            if t > t0: w, h = 620 * k, 350 * k; a, b = P.xy(x - w / 2, 660 - h / 2), P.xy(x + w / 2, 660 + h / 2); karte(P.img, a, b, 24); i == 0 and vorschau(P, a, b, t, 1 - ss(61.9, 62.4, t)); P.tag(tx, x, 428, 44, "orange" if i == 0 else "blau", t0 + .25)
        if t > abo - .15: k = back((t - abo + .15) / .45, 1.6); X, Y, z = P.xy(LX, LYY); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(118 * k * z * 16), (20, 12, 16), -1, cv2.LINE_AA, 4); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int((118 + 3 * sn(t * 4)) * k * z * 16), (70, 80, 255), 9, cv2.LINE_AA, 4);
        PT.ballon(P, lerp(-1, 1, ss(N.a, N.a + .5, t)), lerp(.78, .60, ss(N.a, N.a + .5, t)), lerp(1, .8, ss(N.a, N.a + .5, t))); oxi(); t > abo and P.tag("Abonnieren", LX, 812, 44, "rot", abo + .1)

    L1 = (A3, std + .25, 46)
    def uhr(t):
        if A3 <= t < A4 - .05: return f"{int(46 * ss(L1[0] - .1, L1[1], t) + .5)} h"
        if G1 - .05 <= t < G3 - .2:
            b_ = daraus + .28
            if t < b_: v = int(60 * cl((t - RENN[0]) / (RENN[1] - RENN[0])) + 1e-6); return f"{v // 60}:{v % 60:02d}"
            q = ss(b_, tage + .2, t) ** 1.6; m = 1 + q * 48 * 60; return f"{int(m // 60)} h" if m >= 60 else f"{int(m)} min"
        return None
    ob = (-330, 1160, .36)
    plan_o = [(0.02, "links", "wave", "happy", dict(zu=(1000, 700))), (wirk - .05, None, "thumbs", "joy", dict(zu=(1000, 700), huepf=True)), (A1 + .1, (-280, 1150, .38), "shock", "wow", dict(zu=(400, 500))), (zwei, None, "point", "wow", dict(zu=(900, 500))), (A2 + .1, (-290, 1150, .40), "up", "wow", dict(zu=(500, 600))), (hel, None, "thumbs", "joy", dict(zu=(500, 600))),
              (A3 + .05, (-300, 1150, .36), "side", "happy", dict(zu=(330, 560))), (fnk, None, "point", "wow", dict(zu=(1330, 440))), (A4 + .1, (-280, 1160, .40), "think", "think", dict(zu=(560, 700))), (mens, None, "point", "happy", dict(zu=(1120, 800))), (niem, None, "shrug", "sad", dict(zu=(700, 700))), (A5 + .1, (-250, 1160, .42), "up", "think", dict(zu=(560, 400))), (hak, None, "shock", "wow", dict(zu=(560, 500))), (dies, None, "think", "think", dict(zu=(560, 700))), (nich, None, "shock", "wow", dict(zu=(560, 800))), (treff, None, "hug", "sad", dict(zu=(800, 1000), huepf=True)),
              (F.a + .15, (-310, 1180, .50), "talk", "joy", dict(zu=(700, 800))), (F("Raumanzug"), None, "up", "wow", dict(zu=(540, 600))), (laeng, None, "think", "think", dict(zu=(540, 600))), (G1 + .05, (-330, 1166, .30), "fly", "wow", dict(zu=(600, 700))), (minu, None, "shock", "sad", dict(zu=(1100, 700), huepf=True)), (ball_, None, "up", "joy", dict(zu=(500, 560))), (daraus + .28, None, "thumbs", "joy", dict(zu=(900, 600), huepf=True)), (tage, None, "up", "wow", dict(zu=(900, 500))),
              (G3 + .05, (-210, 1160, .44), "think", "think", dict(zu=(600, 900))), (venu - .35, None, "up", "wow", dict(zu=(600, 400))), (venu + .2, None, "fly", "joy", dict(zu=(600, 450), huepf=True)), (G4 + .1, (-270, 1160, .40), "side", "happy", dict(zu=(560, 800))), (reicht, None, "shock", "wow", dict(zu=(560, 900))), (swf, None, "hug", "sad", dict(zu=(560, 700))), (mask - .1, None, "point", "happy", dict(zu=(800, 600))), (an_ if 0 else klei, None, "thumbs", "joy", dict(zu=(560, 800), huepf=True)), (aber, None, "think", "think", dict(zu=(1060, 700))), (druck, None, "shrug", "happy", dict(zu=(1060, 700))),
              (G5 + .1, (-310, 1180, .46), "talk", "happy", dict(zu=(560, 700))), (saew, None, "up", "joy", dict(zu=(560, 700), huepf=True)), (G6 + .1, (-110, 1100, .40), "fly", "joy", dict(zu=(650, 700), legs="fly", roll=12)), (an_ + .15, (60, 1172, .50), "side", "love", dict(zu=(600, 800))), (F[5] - .26, (80, 1182, .80), "talk", "joy", dict(zu=(700, 700), huepf=True)),
              (N.a + .1, (540, 1178, .40), "side", "happy", dict(zu=(1200, 560))), (harm, None, "shock", "wow", dict(zu=(540, 640), huepf=True)), (hier, None, "pointL", "wow", dict(zu=(-75, 660))), (abo - .1, None, "up", "joy", dict(zu=(540, 640))), (reise_ + .4, None, "wave", "joy", dict(zu=(540, 760)))]
    for i, a in enumerate((67.6, 70.4, 73.2, 76.0, 78.6)): plan_o.append((a, None, ("pointL", "shock", "point", "thumbs", "wave")[i], ("happy", "wow", "happy", "joy", "joy")[i], dict(zu=((-75, 660), (540, 600), (1155, 660), (540, 640), (540, 760))[i])))
    return dict(
        mood=[(0, F.a, "mysterious"), (F.a, N.a, "warm"), (N.a, T, "epic")], counter=None, theme=dict(beweis="gold", fazit="dusk", ende="deep"), trans=dict(fazit="left", ende="none"),
        scenes=dict(beweis=beweis, fazit=fazit, ende=ende), uhr=uhr, uhr_titel="STOPPUHR", uhr_rot=[(minu, daraus + .28)],
        cam=[(0, (0, 0, 1.0))],
        shake=[(wirk, 12), (sow + .1, 8), (niem + .1, 18), (hak, 20), (treff, 16), (laeng, 10), (minu, 20), (daraus + .28, 30), (venu + .1, 18), (an_ if 0 else klei, 12), (druck, 12), (saew, 18), (harm, 20)], rumble=[(harm, hier + .8, 4)], blur=[(daraus + .3, tage - .3)],
        warp=[(.05, .5), (A1 + .2, 1.6), (G6 + .1, 1.2)], flash=[(daraus + .26, .30), (saew, .12), (harm, .10)],
        oxi=oxi_plan(V, plan_o, hops=[], spins=[]),
        sfx=ton("planeten-k6", dazu=[(.02, "whoosh", .25), (A1, "whoosh", .38), (A1 + .38, "whoosh", .32), (sow + .08, "pop", .32), (sow + .36, "pop", .30), (gef + .02, "whoosh", .34), (fnk, "ding", .20), (fnk + .52, "ding", .17), (fnk + 1.04, "ding", .14), (A4 - .22, "whoosh", .26), (A5 - .22, "whoosh", .24), (hak - .02, "impact", .46), (dies - .28, "whoosh", .24), (nich + .02, "hit", .30), (treff, "impact", .42),
            (G1 - .2, "whoosh", .24), (minu, "impact", .48), (ball_ - .25, "whoosh", .28), (daraus + .28, "impact", .60), (daraus + .34, "rumble", .22, 1.6), (venu - .42, "whoosh", .34), (reicht, "hit", .28), (klei, "sparkle", .34), (druck, "hit", .34), (druck + .14, "hit", .30), (saew - .02, "impact", .40), (G6 - .1, "whoosh", .34), (G6 + .3, "rumble", .20, 1.6), (an_ + .05, "whoosh", .30), (harm, "impact", .48), (harm + .1, "rumble", .24, 3.5)] + [(t_, "whoosh", .10) for t_ in (66.5, 70.0, 73.5, 77.0)]))
