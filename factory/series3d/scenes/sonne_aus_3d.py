"""sonne-aus-3d: Oxi im Planschbecken, als die Sonne ausgeht (28.12.2026, Umbau von sonne-aus).
Zum Wiederverwenden: pool(P, x, y, s, eis, innen) Planschbecken mit Figur darin · welt(P, n, e) Wiese von Tag bis Nacht (n) und Frost (e) · verschneit(name) macht aus jeder gruenen oder blauen Landschaft eine verschneite · eiserde() Erde friert von den Polen her zu · sonnenlampe() Sonne mit Zugschnur · becken von unten: tiefsee(), rauch()."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, W, H
from gewicht_3d import tp, himmel, ruhig, nachhall, linie, flirren, schnuppe, sterne
from sonnenfahrt_3d import oxi_an
from urknall_3d import photon
from perihel_3d import flocken
from eismonde_3d import meer as wasser, blasen
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
S3.THEMES.update(sa_tag=((70, 150, 232), (176, 218, 248), (190, 226, 250), (110, 170, 230), (230, 240, 250)), sa_nacht=((6, 8, 30), (18, 26, 66), (40, 54, 120), (20, 26, 70), (50, 60, 130)), sa_tief=((2, 8, 24), (6, 30, 58), (16, 60, 96), (8, 24, 50), (30, 80, 110)))
GRUEN, GELB, ROTZ, CYAN = (130, 255, 170), (255, 214, 120), (255, 120, 96), (130, 225, 255)
mix = lambda a, b, k: tuple(lerp(x, y, k) for x, y in zip(a, b))

# ------------------------------------------------------------------ Helfer
_vs = {}
def verschneit(name, blau=False):
    """dieselbe Landschaft unter Schnee (blau = Meer wird Eis)"""
    if name not in _vs:
        m = prop(name)["spr"][0].m[0].astype(np.float32); hs = cv2.cvtColor(m[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32); g = m[..., :3].mean(2)
        if blau: k = np.full(g.shape, .86, np.float32); lo, ho = np.percentile(g, (2, 99)); v = np.clip((g - lo) / (ho - lo + 1), 0, 1); ziel = np.dstack([236 + 19 * v, 218 + 36 * v, 196 + 58 * v])
        else: k = np.clip(1 - np.abs(hs[..., 0] - 52) / 34, 0, 1) ** .5 * np.clip(hs[..., 1] / 90, 0, 1); k = cv2.GaussianBlur(k, (0, 0), 1.2) * .93; v = np.clip(g / 150, 0, 1); ziel = np.dstack([206 + 49 * v, 192 + 60 * v, 180 + 68 * v])
        m[..., :3] = m[..., :3] * (1 - k[..., None]) + ziel * k[..., None] * m[..., 3:] / 255; _vs[name] = S3.Spr(m, True)
    return _vs[name]
def land(P, name, x, y, s, e=0., tint=(1, 1, 1), blau=False, flip=False):      # e = Schnee 0..1
    if e < .99: tp(P, name, x, y, s, tint, flip=flip)
    if e > .01: X, Y, z = P.xy(x, y); S3.blit(P.img, verschneit(name, blau), X, Y, s * z, 0, e, sx=-1 if flip else 1, tint=tint)
def eisschnitt():      # Schnitt durch die Erde, Oberflaeche unter Eis
    if "schnitt" not in _vs: m = prop("schnitt_erde")["spr"][0].m[0].astype(np.float32); hs = cv2.cvtColor(m[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32); warm = ((hs[..., 0] < 24) & (hs[..., 1] > 95) & (hs[..., 2] > 150)).astype(np.uint8); warm = cv2.morphologyEx(cv2.morphologyEx(warm, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); k = cv2.GaussianBlur(1 - warm.astype(np.float32), (0, 0), 1.5)[..., None] * .86; v = np.clip(m[..., :3].mean(2) / 130, 0, 1); m[..., :3] = m[..., :3] * (1 - k) + np.dstack([150 + 100 * v, 120 + 125 * v, 96 + 140 * v]) * k * m[..., 3:] / 255; _vs["schnitt"] = S3.Spr(m, True)
    return _vs["schnitt"]
NT = (.50, .33, .27)      # Nachtfaerbung (BGR)
def welt(P, n=0., e=0., sonne=True, dorf=True, y=1330):
    """Wiese vor dem Dorf; n = Nacht 0..1, e = Schnee 0..1"""
    himmel(P, mix((52, 134, 228), (5, 7, 26), n), mix((198, 230, 250), (26, 38, 88), n), 1., -100, 900); n > .02 and sterne(P, n, 150, 880, 7)
    if n < .98 and sonne: P.halo(870, 330, 360, (255, 236, 170), .8 * (1 - n)); P.halo(870, 330, 150, (255, 250, 225), 1 - n)
    P.wolken(26, 270, 520, 5, .85 * (1 - .93 * n), .8, 2)
    t_ = mix((1, 1, 1), mix(NT, (.88, .72, .63), e), n); dorf and land(P, "tagland", 540, 905, 1.02, e, t_); land(P, "wiesenfeld", 540, y, 1.08, e, t_)
_pv = {}
def pool(P, x, y, s, eis=0., innen=None, n=0.):
    """Planschbecken, (x, y) = Mitte; innen(P, xw, yw) zeichnet, was im Wasser steht (yw = Wasserlinie); n = Nacht"""
    sp = prop("pool")["spr"][0]; u = 1100 / 4.2; yw = y - .30 * u * s; t_ = mix((1, 1, 1), (.62, .46, .40), n)
    X, Y, z = P.xy(x, y); S = sp.shadow(); S3.blit(P.img, S, X + 10 * s * z, Y + 34 * s * z, s * z * 4, 0, .45)
    if eis < .99: S3.blit(P.img, sp, X, Y, s * z, tint=t_)
    if eis > .01: S3.blit(P.img, prop("pool_eis")["spr"][0], X, Y, s * z, 0, eis, tint=t_)
    X0, Y0, _ = P.xy(x, yw)
    if eis < .5:      # Wellenringe auf dem Wasser
        for i in range(3): q = (P.t * .45 + i / 3) % 1; r = (.35 + 1.05 * q) * u * s * z; cv2.ellipse(P.img, (int(X0), int(Y0)), (int(r), int(r * .41)), 0, 0, 360, (255, 236, 190) if n < .5 else (170, 120, 80), max(1, int(4 * s * z)), cv2.LINE_AA) if q < .93 else None
    if innen:
        innen(P, x, yw)
        if eis < .5:
            kk = tuple(round(v / s) for q in getattr(innen, "kanten", ()) for v in q)
            if kk not in _pv:      # Wasserlinie woelbt sich vor Oxi und Ente
                xs = np.arange(sp.w) - sp.w / 2; yc = np.full(sp.w, sp.h / 2 - .30 * u)
                for i in range(0, len(kk), 3): yc += kk[i + 2] * np.sqrt(np.clip(1 - ((xs - kk[i]) / kk[i + 1]) ** 2, 0, 1))
                _pv[kk] = S3.Spr(sp.m[0] * np.clip((np.arange(sp.h)[:, None] - yc[None]) / 4, 0, 1)[..., None], True)
            S3.blit(P.img, _pv[kk], X, Y, s * z, tint=t_)
            for i in range(2): q = (P.t * .7 + i / 2) % 1; r = (.42 + .30 * q) * u * s * z; cv2.ellipse(P.img, (int(X0 - .10 * u * s * z), int(Y0 + 8 * s * z)), (int(r), int(r * .41)), 0, 0, 180, (255, 246, 214) if n < .5 else (190, 140, 100), max(1, int(6 * (1 - q) * s * z)), cv2.LINE_AA)
def sonnenlampe(P, x, y, R, an=1., zug=0., schnur=True, lon=0., gesicht=None, sl=1.):
    """Sonne als Lampe: an = 1 leuchtet, 0 aus; zug = Schnur gezogen 0..1"""
    if an > .02: P.halo(x, y, R * 2.7, (255, 170, 60), .75 * an); P.halo(x, y, R * 1.7, (255, 214, 120), .6 * an)
    if an > .02: P.planet("sun", x, y, R, lon=lon)
    if an < .98: X, Y, z = P.xy(x, y); ov = P.img.copy(); cv2.circle(ov, (int(X * 16), int(Y * 16)), int(R * 1.004 * z * 16), (30, 20, 26), -1, cv2.LINE_AA, 4); cv2.circle(ov, (int(X * 16), int(Y * 16)), int(R * z * 16), (70, 60, 130), 5, cv2.LINE_AA, 4); [cv2.ellipse(ov, (int(X + R * z * a), int(Y + R * z * b)), (int(R * z * c), int(R * z * c * .5)), 20, 0, 360, (36, 28, 58), -1, cv2.LINE_AA) for a, b, c in ((-.35, -.3, .26), (.3, .15, .33), (-.2, .5, .22), (.38, -.45, .16))]; cv2.addWeighted(ov, 1 - an, P.img, an, 0, P.img)
    if gesicht: P.eyes(x, y, R, gesicht, P.t)
    if schnur:
        L = (R * .95 + 46 * zug) * sl; x1, y1 = x + R * .62, y + R * .76; sw = 7 * sn(P.t * 2.6); n = 9
        for i in range(n): q = i / (n - 1); a, b, z = P.xy(x1 + sw * q * q, y1 + L * q); cv2.circle(P.img, (int(a * 16), int(b * 16)), int(max(3, R * .032) * z * 16), (150, 226, 255), -1, cv2.LINE_AA, 4); cv2.circle(P.img, (int(a * 16), int(b * 16)), int(max(3, R * .032) * z * 16), (60, 110, 170), 2, cv2.LINE_AA, 4)
        a, b, z = P.xy(x1 + sw, y1 + L + R * .10); S3.blit(P.img, prop("kugel")["spr"][0], a, b, R * .13 * z / (prop("kugel")["spr"][0].w / 2.1), tint=(.16, .45, 1.)); return x1 + sw, y1 + L + R * .10
def eiserde(P, x, y, R, k, lon=0., lat=10., sun=(-30, 20), tint=None):
    """Erde friert von den Polen her zu, k = 0..1"""
    P.planet("earth", x, y, R, lon=lon, lat=lat, sun=sun)
    if k < .01: return
    X, Y, z = P.xy(x, y); r = R * z; x0, x1, y0, y1 = [int(v) for v in (max(0, X - r - 4), min(W, X + r + 4), max(0, Y - r - 4), min(H, Y + r + 4))]
    if x1 <= x0 or y1 <= y0: return
    im = P.img.copy(); Q = S3.Pen(P.st, im, P.t, P.cam); Q.planet("erde_schneeball", x, y, R, lon=lon, lat=lat, sun=sun); yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); d = np.abs((yy - Y) / r + rad(lat) * .5 * 0); n = cv2.resize(S3.N1, (x1 - x0, y1 - y0)) - .5
    m = np.clip((d + .45 * n - lerp(1.15, -.45, k)) / .10, 0, 1)[..., None]; P.img[y0:y1, x0:x1] = (P.img[y0:y1, x0:x1] * (1 - m) + im[y0:y1, x0:x1] * m).astype(np.uint8)
    rand = np.clip(1 - np.abs(d + .45 * n - lerp(1.15, -.45, k)) / .05, 0, 1) * (np.hypot(xx - X, yy - Y) < r * .98) * (k < .99); P.img[y0:y1, x0:x1] = np.clip(P.img[y0:y1, x0:x1] + rand[..., None] * np.array([120, 80, 30]), 0, 255).astype(np.uint8)
def grad(P, x, y, s, wert, lo=-80, hi=20):
    """grosses Thermometer, Saeule zeigt den Wert (+20 bis -80 Grad)"""
    X, Y, z = P.xy(x, y); w, h = 74 * s * z, 520 * s * z; ov = P.img; R_ = lambda x0, y0, x1, y1, c, r: (cv2.rectangle(ov, (int(x0), int(y0 + r)), (int(x1), int(y1 - r)), c, -1, cv2.LINE_AA), cv2.circle(ov, (int((x0 + x1) / 2), int(y0 + r)), int(r), c, -1, cv2.LINE_AA), cv2.circle(ov, (int((x0 + x1) / 2), int(y1 - r)), int(r), c, -1, cv2.LINE_AA))
    f = cl((wert - lo) / (hi - lo)); c = mix((255, 170, 60), (60, 70, 255), cl((wert + 2) / 18)); R_(X - w / 2 + 8, Y - h / 2 + 12, X + w / 2 + 8, Y + h / 2 + 12, (40, 20, 16), w / 2); cv2.circle(ov, (int(X + 8), int(Y + h / 2 + 8)), int(w * .82), (40, 20, 16), -1, cv2.LINE_AA)
    cv2.circle(ov, (int(X), int(Y + h / 2)), int(w * .82), (240, 244, 250), -1, cv2.LINE_AA); R_(X - w / 2, Y - h / 2, X + w / 2, Y + h / 2, (240, 244, 250), w / 2); cv2.circle(ov, (int(X), int(Y + h / 2)), int(w * .60), c, -1, cv2.LINE_AA); yo = lerp(Y + h * .34, Y - h * .42, f); cv2.rectangle(ov, (int(X - w * .20), int(yo)), (int(X + w * .20), int(Y + h / 2)), c, -1, cv2.LINE_AA); cv2.circle(ov, (int(X), int(yo)), int(w * .20), c, -1, cv2.LINE_AA)
    for i in range(6): q = Y + h * .34 - h * .76 * i / 5; cv2.line(ov, (int(X + w * .26), int(q)), (int(X + w * .44), int(q)), (110, 90, 84), max(2, int(5 * s * z)), cv2.LINE_AA)
    if lo < 0 < hi and hi > 30: q = lerp(Y + h * .34, Y - h * .42, -lo / (hi - lo)); cv2.line(ov, (int(X - w * .62), int(q)), (int(X + w * .62), int(q)), (60, 50, 200), max(2, int(7 * s * z)), cv2.LINE_AA); P.label("0", x - 74 * s, y + (q - Y) / z + 14, 44, (255, 255, 255))
    cv2.circle(ov, (int(X - w * .22), int(Y + h / 2 - w * .2)), int(w * .12), (255, 255, 255), -1, cv2.LINE_AA)
def flut(P, y0, oben, unten, y1=1300):      # Wasser ohne Sonnenstrahlen (es ist ja dunkel), faehrt mit dem Abschnitt mit
    x0, o_, _ = P.xy(-120, y0); x1, B, _ = P.xy(1200, y1); l, r, o = max(0, int(x0)), min(W, int(x1)), max(0, int(o_))
    if r > l and o < H: g = np.clip((np.arange(o, H) - o_) / (B - o_), 0, 1)[:, None]; P.img[o:H, l:r] = (np.array(oben[::-1]) * (1 - g) + np.array(unten[::-1]) * g)[:, None].astype(np.uint8)
def tiefsee(P, hell=1.):
    flut(P, -900, (4, 30, 66), (22, 84, 122), 1000); tp(P, "tiefseeboden", 540, 1380, 1.10, (1.45, 1.05, .82)); blasen(P, 120, 1000, 6, 760, 60, 11, 7); blasen(P, 960, 1000, 6, 760, 60, 11, 8)
    for i in range(40): x = (i * 211 + 26 * sn(P.t * .7 + i)) % 1080; y = (i * 337 + P.t * (20 + 9 * (i % 4))) % 1080; P.halo(x, y, 6 + 5 * (i % 3), (150, 200, 220), .5)
def rauch(P, x, y, s, seed=0, n=15, hoch=620, a=.9):
    """dunkler Rauch aus dem Schlot, unten gluehend"""
    sp = prop("wolke")["spr"][0]; r = np.random.default_rng(seed)
    for i in range(n): q = r.uniform(.8, 1.2); u = (P.t * .33 * q + i / n) % 1; X, Y, z = P.xy(x + (60 * sn(u * 5 + i + P.t * .4) * u + r.uniform(-20, 20) * u) * s, y - hoch * u * s); g = (1 - u) ** 5; S3.blit(P.img, sp, X, Y, (.10 + .52 * u) * s * z, 20 * sn(i), a * (1 - u) ** .8 * ss(0, .06, u), tint=(.24 + .1 * g, .20 + .35 * g, .22 + .75 * g))
FARB = ((.55, 1.0, .62), (1.0, .80, .45), (.70, .62, 1.0), (.45, .85, 1.0), (1.0, .60, .85))
def mikrobe(P, x, y, s, i, t0, flip=False):
    e = P.t - t0
    if e > 0: k = back(e / .4, 1.8); c = FARB[i % 5]; P.halo(x, y, 190 * s * k, tuple(255 * v for v in c[::-1]), .75); tp(P, "bakterie", x + 10 * sn(P.t * 1.6 + i), y + 12 * sn(P.t * 2.1 + i * 2), s * k, c, 6 * sn(P.t * 1.8 + i), phase=i * .21, flip=flip)
def farbe(name, bild, art):      # Teil umfaerben: rot = Farbkanaele tauschen, gelb = roter Ballon wird gelb
    k = (name, bild, art)
    if k not in _vs: m = prop(name)["spr"][bild].m[0].copy(); m = m[..., [2, 1, 0, 3]] if art == "rot" else np.dstack([m[..., 0], np.maximum(m[..., 1], (m[..., 2] * .74).astype(np.uint8)), m[..., 2], m[..., 3]]); _vs[k] = S3.Spr(m, True)
    return _vs[k]
def luftflocken(P, t0, n=26):
    """gefrorene Luft: grosse Molekuel-Paare N2 (blau) und O2 (rot) fallen als Schnee und bleiben liegen"""
    r = np.random.default_rng(21); t = P.t
    for i in range(n):
        x0, q, w, yb = r.uniform(30, 1050), r.uniform(.8, 1.25), r.uniform(0, 2.9), r.uniform(1030, 1190); e = t - t0 - w * 1.15; c = i % 4; s_ = .26 + .16 * q * (yb - 900) / 290
        if e < 0: continue
        y = min(yb, -60 + 620 * q * e); g = ss(yb - 60, yb, y); rt = (e * 90 * q if g < .99 else (yb + 60) / (620 * q) * 90 * q) % 360 * (1 - .8 * g) + i * 20 * (1 - g); xx = x0 + 34 * sn(t * 1.4 * q + i) * (1 - g); n_ = prop("stickstoff")["n"]; X, Y, z = P.xy(xx, y); tp(P, "stickstoff", xx, y, s_, (1.1, 1.1, 1.1), rt, sh=.3, frame=int(t * 30 + i) % n_) if c else S3.blit(P.img, farbe("stickstoff", 0, "rot"), X, Y, s_ * z, rt, tint=(.55, .42, 1.0))

# ------------------------------------------------------------------ Regie
def direct(V):
    Z = worte(V); T = V.dur; HK, LI, DU, KA, JA, ME, LU, QU, EN = (Z[k] for k in ("hook", "licht", "dunkel", "kalt", "jahr", "meer", "luft", "quelle", "ende"))
    AUS = HK("aus") - .06; NACHT = DU("dunkel") - .06
    def bad(so, sente=.42, dx=-60, dy=165, ex=215):      # Oxi und Ente im Pool
        def f(P, xw, yw):
            oxi_an(P, xw + dx, yw + dy, so); tp(P, "badeente", xw + ex, yw - 38 + 9 * sn(P.t * 2.3), sente, rot=5 * sn(P.t * 1.9), flip=False)
        f.kanten = ((dx - 4, 122 * so, 27 * so), (ex + 6, 165 * sente, 42 * sente)); return f

    def hook(P, t, oxi):
        h = HK; c1 = h[1] - .12; Q = P.teil(0, c1, None, "links")
        if Q:
            an = 1 - ss(AUS, AUS + .10, t) if t < AUS + .10 else .0; an = max(an, .55 * (AUS + .16 < t < AUS + .22)); zug = ss(AUS - .30, AUS, t) * (1 - ss(AUS + .05, AUS + .35, t))
            welt(Q, 0, 0, True, True); pool(Q, 540, 1060, .80, 0, bad(.62)); flirren(Q, .5, (255, 246, 210), 700, 1100)
            X0, _, z = Q.xy(-200, 0); X1 = Q.xy(1280, 0)[0]; ys = int(Q.xy(0, 640)[1]); a, b = max(0, int(X0)), min(W, int(X1))      # oben: der Weltraum mit der Sonne, unten: die Erde
            if b > a and ys > 0:
                im = np.empty_like(P.img); im[:] = (30, 10, 8); R_ = S3.Pen(P.st, im, t, Q.cam); R_.fixed = R_; sterne(R_, 1., 110, 640); sonnenlampe(R_, 540, 425, 150, an, zug, lon=t * 9); AUS < t and R_.burst(633, 700, AUS, 12, "spark", 160, .5, 3); P.img[:ys, a:b] = im[:ys, a:b]; linie(Q, (-190, 640), (1270, 640), 12, (255, 255, 255))
            Q.word("SONNE AUS?", 540, 225, 140, -.6, AUS, "cream", .0, "pop"); Q.word("SONNE AUS!", 540, 225, 146, AUS + .02, None, "rot", .012, "pop"); Q.tag("Weltall", 165, 585, 46, "dunkel", -.4); Q.tag("Erde", 135, 705, 46, "blau", -.4)
            k8 = h("8") - .10; Q.tag("Noch 8 Min. hell!", 815, 705, 50, "gold", k8, None, rot=-2)
        Q = P.teil(c1, None, "rechts")
        if Q:      # die Kaelte rueckt als Eiswand an
            k = ss(c1, h.z, t); e = ss(h("bevor") - .1, h("gefriert") + .6, t); welt(Q, .30 * e, .85 * e); wk = ss(h("bevor") - .45, h("gefriert") + .3, t)
            if wk > .01: ey = lerp(1500, 600, wk) + 5 * sn(t * 38) * (wk < .95); [tp(Q, "eiswand", x, ey + d, 1.5, (1.05, 1., .96), flip=f) for x, f, d in ((60, 0, 0), (1020, 1, 10), (540, 0, 60))]; land(Q, "wiesenfeld", 540, 1330, 1.08, .85 * e, mix((1, 1, 1), (.8, .7, .65), e))
            pool(Q, 540, 1060, .80, 0, bad(.62)); P.extrem("kaelte", .62 * e)
            Q.word("WO BLEIBT ES", 540, 235, 112, h("Findet") - .05, None, "rot", .015, "pop"); Q.word("WARM?", 540, 370, 176, h("Wärme") - .10, None, "gold", .03, "pop")
        ruhig(P, .74); nachhall(P)

    def licht(P, t, oxi):
        h = LI; c1 = h[1] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # das letzte Licht reist zur Erde, Weg und Uhr laufen gleich
            sterne(Q, .9, 110, 1150); t0, t1 = h[0] + .15, h("Sekunden") + .10; k = ss(t0, t1, t) if False else cl((t - t0) / (t1 - t0)); sonnenlampe(Q, 150, 580, 240, 0, 0, False)
            ex, ey = 865, 860; P0 = lambda q: (lerp(370, ex - 190, q), lerp(660, ey - 50, q)); linie(Q, P0(0), P0(1), 5, (255, 255, 255), .28); [linie(Q, (P0(i / 8)[0], P0(i / 8)[1] - 15), (P0(i / 8)[0], P0(i / 8)[1] + 15), 5, (255, 255, 255), .45) for i in range(9)]
            Q.planet("earth", ex, ey, 170, lon=t * 14 + 10, sun=(-62, 16), glow=(90, 160, 255)); x, y = P0(k); Q.trail([P0(max(0, k - .30 + .30 * i / 9)) for i in range(10)], (90, 214, 255), 34, .75)
            for i in range(9): u = (t * 1.7 + i / 9) % 1; Q.halo(x - 40 - 170 * u, y - 14 + 34 * sn(i * 4) * u, 24 * (1 - u) + 6, (255, 226, 140), .8 * (1 - u))
            tp(Q, "koffer", x - 60, y + 82 + 5 * sn(t * 9), .36, rot=8 * sn(t * 7), sh=.2); photon(Q, x, y, 76, "wow" if k > .97 else "happy", (8, 0)); Q.burst(ex - 170, ey, t1, 20, "spark", 260, .7, 4)
            Q.tag("Das letzte Licht", max(x, 420), y - 145, 50, "gold", h("Licht") - .05); Q.tag("150 Mio. km", 480, 1045, 60, "blau", h("bis") - .35); s_ = int(round(500 * k)); Q.count(f"{s_ // 60}:{s_ % 60:02d} MIN", 540, 320, 160, h[0] - .05, None, "gold"); Q.tag("Reisezeit", 540, 178, 50, "dunkel", h.a + .1); oxi_an(Q, 140, 1175, .42)
        Q = P.teil(c1, None, "rechts")
        if Q:      # auf der Erde: Sommer wie immer, die Uhr laeuft ab
            welt(Q); sx, sy = 870, 345; Q.planet("sun", sx, sy, 105, lon=t * 8); Q.eyes(sx, sy, 105, "happy", t); tp(Q, "sonnenschirm", 215, 850, .95, sh=.3); pool(Q, 540, 1060, .80, 0, bad(.62)); tp(Q, "kokosdrink", 930, 1080, .46, sh=.4); flirren(Q, .8, (255, 244, 200), 600, 1100)
            k = cl((t - c1 - .1) / (NACHT - c1 - .1)); r = int(math.ceil(500 * (1 - k ** 1.0))); Q.tag("Licht reicht noch", 380, 225, 50, "dunkel", c1 + .05); Q.count(f"{r // 60}:{r % 60:02d}", 380, 385, 190, c1 + .05, None, "gold" if r > 60 else "rot")
        ruhig(P, .74); nachhall(P)

    def dunkel(P, t, oxi):
        h = DU; c1 = h[2] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:
            n = ss(NACHT, NACHT + .16, t); welt(Q, n)
            if n < .9: k = cl((t - LI[1] + .04) / (NACHT - LI[1] + .04)); r = int(math.ceil(500 * (1 - k))); Q.planet("sun", 870, 345, 105 * (1 - .0 * n), lon=t * 8); Q.eyes(870, 345, 105, "wow", t); Q.count(f"0:{min(59, r % 60):02d}" if r < 60 else f"{r // 60}:{r % 60:02d}", 380, 385, 190, -9, None, "rot"); Q.tag("Licht reicht noch", 380, 225, 50, "dunkel", -9); tp(Q, "sonnenschirm", 215, 850, .95, sh=.3)
            else:
                tp(Q, "sonnenschirm", 215, 850, .95, NT, sh=.3); a = ss(NACHT + .5, NACHT + 1.3, t); r_ = np.random.default_rng(3)
                for i in range(int(260 * a)): u, v = r_.uniform(-.2, 1.2), r_.normal(0, .055); X, Y, z = Q.xy(1140 * u - 20, 640 - 420 * u + 1000 * v); 0 < X < W and 0 < Y < 780 and cv2.circle(Q.img, (int(X * 8), int(Y * 8)), int(r_.uniform(.9, 2.6) * 8), (255, 226, 206), -1, cv2.LINE_AA, 3)      # Milchstrasse wird sichtbar
                schnuppe(Q, NACHT + .55, 520, 250, 420, 150); schnuppe(Q, NACHT + .95, 60, 330, 460, 160); schnuppe(Q, h("Hey") + .5, 120, 250, 420, 130); schnuppe(Q, h("Licht") + .1, 620, 330, 340, 110)
            n > .5 and flirren(Q, 1.7, (225, 255, 120), 780, 1190); n > .5 and Q.halo(480, 830, 330, (150, 190, 255), .38); pool(Q, 540, 1060, .80, 0, bad(.62), n); Q.word("DUNKEL!", 540, 330, 200, NACHT + .02, None, "eis", .03, "pop")
        Q = P.teil(c1, None, "rechts")
        if Q:      # die Schwerkraft bleibt: Erde kreist um die dunkle Sonne
            himmel(Q, (8, 12, 40), (18, 26, 72), 1., -100, 1300); sterne(Q, 1., 120, 1250); cx, cy, rx, ry = 540, 720, 400, 190; w = -.9 + (t - c1) * 1.75; ex, ey = cx + rx * cs(w), cy + ry * sn(w); vorn = sn(w) > 0; kg = h("Schwerkraft") - .1
            q = [Q.xy(cx + rx * cs(a), cy + ry * sn(a))[:2] for a in np.linspace(0, 2 * pi, 90)]; cv2.polylines(Q.img, [np.int32(np.array(q) * 8)], True, (190, 140, 110), 5, cv2.LINE_AA, 3)
            def erde():
                Q.trail([(cx + rx * cs(w - .9 + .1 * i), cy + ry * sn(w - .9 + .1 * i)) for i in range(9)], (255, 200, 120), 16, .55); s = 1 + .28 * sn(w); Q.planet("earth", ex, ey, 96 * s, lon=t * 60, sun=(98, 24), glow=(90, 150, 255)); Q.eyes(ex, ey, 96 * s, "happy", t); Q.planet("moon", ex + 142 * s * cs(t * 2.4), ey + 40 * s * sn(t * 2.4), 22 * s, sun=(98, 20))
            if not vorn: erde()
            sonnenlampe(Q, cx, cy, 158, 0, 0, False); 
            if t > kg:      # Zugband der Schwerkraft
                a = cl((t - kg) / .3); d = math.hypot(ex - cx, ey - cy); ux, uy = (ex - cx) / d, (ey - cy) / d
                for i in range(7): u = (i / 7 - t * 1.1) % 1; q = lerp(170 * (.55 + .45 * abs(ux)), d - 108, u); X, Y = cx + ux * q, cy + uy * q; Q.halo(X, Y, 44, (130, 255, 170), .9 * a); Q.trail([(X + ux * 26, Y + uy * 26), (X, Y)], (150, 255, 130), 13, a)
            if vorn: erde()
            Q.word("KREIST WEITER", 540, 270, 128, h("kreist") - .1, None, "gold", .014, "pop"); Q.tag("Licht: aus", 215, 985, 58, "rot", c1 + .2); Q.tag("Schwerkraft: an", 330, 1100, 58, "gruen", kg); oxi_an(Q, 950, 1150, .36)
        ruhig(P, .74); nachhall(P)
    WO = KA("Woche")

    def kalt(P, t, oxi):
        h = KA; c1, c2 = h[1] - .14, h[2] - .26; Q = P.teil(h.a, c1, None, "links")
        if Q:
            e = ss(h("schnell") - .2, c1 + .4, t); welt(Q, 1, .75 * e); Q.halo(400, 840, 330, (150, 190, 255), .35); pool(Q, 420, 1070, .70, 0, bad(.56, .36, -50, 150, 190), 1); k = ss(h("wird"), c1 + .1, t); v = lerp(15, 0, k); grad(Q, 900, 720, 1.05, v, -20, 45); Q.pfeil(785, 560, 785, 760, 18, (255, 190, 90), .9, h("schnell") - .1); flocken(Q, .55 * e, 40, 1120)
            Q.count(f"{int(round(v))} °C", 540, 280, 190, h.a + .15, None, "gold" if v > 11 else "eis"); P.extrem("kaelte", .30 * e)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # Globus friert zu, sieben Tage
            himmel(Q, (6, 9, 32), (14, 22, 62), 1., -100, 1300); sterne(Q, 1., 110, 1200); k = cl((t - c1 - .1) / (WO - c1 + .05)); tag_ = min(7, 1 + int(k * 6.999)); eiserde(Q, 560, 720, 330, .02 + .66 * k ** 1.1, lon=t * 16 - 20); Q.halo(560, 720, 560, (110, 180, 255), .25); flocken(Q, .5 * k, 30, 1150)
            Q.count(f"TAG {tag_}", 540, 265, 180, c1 + .1, None, "gold" if tag_ < 7 else "eis"); Q.burst(560, 720, WO, 26, "ice", 560, 1., 4); Q.tag("unter –18 °C", 690, 1055, 62, "blau", WO + .1); oxi_an(Q, 135, 1175, .44)
        Q = P.teil(c2, None, "rechts")
        if Q:      # Eisbahn
            welt(Q, 1, 1); Q.halo(520, 800, 420, (160, 200, 255), .45); x = 470 + 95 * sn((t - c2) * 2.4)
            def drin(R, xw, yw):
                tp(R, "badeente", xw + 255, yw - 4, .46, (1.35, 1.05, .85), -16, frame=0); X, Y, z = R.xy(xw + 255, yw + 44); [S3.blit(R.img, prop("wolke")["spr"][0], X + dx * z, Y + (16 + dy) * z, g * z, 0, 1., tint=(1.05, 1., .95)) for dx, dy, g in ((-84, -6, .15), (84, -4, .16), (-38, 6, .17), (44, 8, .18), (4, 12, .17))]
                R.trail([(xw - 70 + 95 * sn((t - c2 - .5 + .05 * i) * 2.4), yw + 36) for i in range(11)], (255, 255, 255), 9, .8); oxi_an(R, xw - 70 + 95 * sn((t - c2) * 2.4), yw + 40, .70)
            pool(Q, 540, 1035, .92, 1, drin, .35); flocken(Q, .9, 46, 1150); P.extrem("kaelte", .45); Q.word("ZUGEFROREN!", 540, 275, 138, c2 + .15, None, "eis", .014, "pop")
        ruhig(P, .74); nachhall(P)

    def jahr(P, t, oxi):
        h = JA; c1 = h[1] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Flucht mit dem Schlitten
            e = t - h.a; himmel(Q, (5, 7, 26), (30, 46, 98), 1., -100, 900); sterne(Q, 1., 150, 800, 7); w = prop("tagland")["spr"][0].w * 1.16 - 4; sch = -e * 330
            for i in range(-1, 4): land(Q, "tagland", 540 + (sch * .55) % (2 * w) - w * 2 + i * w, 775, 1.16, 1, (.72, .56, .48), flip=bool(i % 2))
            tp(Q, "schneefeld", 540, 1345, 1.08, (.82, .68, .60))
            x = (sch * 1.25 + 900) % 1700 - 300; tp(Q, "schneemann", x, 930, .42, (.86, .78, .74))
            hp = abs(sn(t * 7)); ox, oy = 690, 1120 - 16 * hp; sx, sy = 290, 1040 + 4 * sn(t * 14); [linie(Q, (sx + 175, sy + 20 + 16 * j), (ox - 30, oy - 170), 7, (235, 190, 120)) for j in (0,)]
            tp(Q, "schlitten", sx, sy, .48, (.92, .84, .80), sh=.4, frame=0); tp(Q, "ente_eis", sx - 20, sy - 132, .50, (1.0, .93, .88), 2.5 * sn(t * 14)); Q.halo(ox, oy - 200, 330, (160, 200, 255), .35); oxi_an(Q, ox, oy, .56); flocken(Q, 1., 60, 1180)
            for i in range(9): u = (t * 1.5 + i / 9) % 1; Q.trail([(1200 - 1500 * u + 60 * j, 420 + 80 * i + 14 * sn(j + i)) for j in range(6)], (255, 236, 214), 7, .5)
            Q.tag("Zum Meer  >", 800, 560, 62, "gruen", h("Meer") - .1); Q.word("DORT NOCH WARM?", 540, 290, 118, h("wenigstens") - .1, None, "gold", .012, "pop"); P.extrem("kaelte", .35)
        Q = P.teil(c1, None, "rechts")
        if Q:      # minus 70 gegen den Suedpol
            himmel(Q, (8, 14, 44), (52, 84, 150), 1., -100, 1000); sterne(Q, .9, 110, 800, 5); tp(Q, "schneefeld", 540, 1360, 1.08, (.86, .74, .66)); ks = h("Kälter") - .15; m = ss(ks, ks + .4, t); flocken(Q, 1., 60, 1180); v = lerp(-18, -70, ss(h("Jahr") - .1, h("70") + .12, t)); gx = lerp(540, 345, m)
            grad(Q, gx, 690, .98, v, -120); eiserde(Q, gx, 975, 104, .97, lon=t * 20); Q.count(f"–{abs(int(round(v)))} °C", gx - 15 * m, lerp(340, 300, m), lerp(200, 100, m), h("Jahr") - .1, None, "eis"); Q.tag("Nach 1 Jahr", 540, 172, 54, "dunkel", h("Jahr") - .1, ks)
            if t > ks:
                q = back((t - ks) / .45, 1.4); grad(Q, 810, 640 - 900 * (1 - q), .84, -60, -120); tp(Q, "suedpolstation", 795, 1010 - 900 * (1 - q), .54, (.95, .88, .84), sh=.3); Q.word("–60 °C", 815, 300, 100, ks + .25, None, "cream", 0, "pop"); Q.tag("Erde", gx, 1125, 52, "blau", ks + .1); Q.tag("Südpol-Winter", 800, 1130, 52, "weiss", h("Südpol-Winter") - .25); Q.tag("kälter als", 572, 700, 50, "rot", ks + .3)
            P.extrem("kaelte", lerp(.25, .45, ss(c1, h("70"), t))); oxi_an(Q, 118, 1180, .39)
        ruhig(P, .74); nachhall(P)

    def meer(P, t, oxi):
        h = ME; c1 = h[1] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:
            himmel(Q, (5, 8, 30), (34, 54, 110), 1., -100, 900); sterne(Q, 1., 130, 780, 3); e = ss(h("Meere") + .1, h("Oberfläche") + .1, t); land(Q, "meerboden", 540, 1300, 1.10, e, mix((.62, .48, .42), (1.0, .93, .88), e), True); g = 1 - e; x, y = 660, 770 + 16 * sn(t * 2.6) * g
            tp(Q, "schiff", x, y, .95, (.90, .80, .76), 5 * sn(t * 2.1) * g + 9 * e, sh=0); tp(Q, "segelboot", 345, 850 + 14 * sn(t * 2.4 + 1) * g, .40, (.86, .74, .70), -5 * sn(t * 1.9) * g - 14 * e); X, Y, z = Q.xy(x, 925)
            for (bx, by, bw) in ((660, 905, 400), (345, 945, 130)):      # Eis schliesst sich um die Boote
                for i in range(9): q = cl(e * 1.6 - i * .06); q > .03 and tp(Q, "eiswuerfel", bx - bw + 2 * bw * i / 8, by + 12 * sn(i * 2.2), (.10 + .07 * abs(sn(i * 1.7))) * q * (bw / 420) ** .5, (1.05, 1., .96), i * 33)
            r = np.random.default_rng(9)
            for i in range(9):      # Risse laufen ueber das neue Eis
                a0, b0 = r.uniform(80, 1000), r.uniform(980, 1160); p = [(a0, b0)]; [p.append((p[-1][0] + r.uniform(-90, 90), p[-1][1] + r.uniform(-24, 34))) for _ in range(3)]; ke = cl(e * 2 - .5 - i * .08); [linie(Q, p[j], (lerp(p[j][0], p[j + 1][0], ke), lerp(p[j][1], p[j + 1][1], ke)), 5, (255, 255, 255), .8) for j in range(3) if ke > .05]
            flocken(Q, .8, 50, 1150); Q.word("MEER FRIERT ZU", 540, 285, 126, h("frieren") - .1, None, "eis", .014, "pop"); Q.burst(660, 900, h("zu") - .05, 26, "ice", 480, .9, 6); P.extrem("kaelte", .30 + .25 * e); oxi()
        Q = P.teil(c1, None, "rechts")
        if Q:      # Schnitt: Eis als Steppdecke
            himmel(Q, (6, 9, 32), (40, 62, 120), 1., -100, 500); sterne(Q, 1., 60, 380, 8); flut(Q, 560, (40, 122, 184), (8, 34, 88)); flirren(Q, .5, (170, 220, 255), 640, 1190); kd = h("Decke") - .15; yd = 510 - 260 * (1 - back((t - c1 - .05) / .5, 1.3)) if t > c1 else 100
            for i, (nm, y, s, v, ph, fl) in enumerate((("fisch", 760, .40, 95, 0, 1), ("fisch", 900, .28, 130, 500, 0), ("loeffelstoer", 985, .55, 70, 300, 0), ("fisch", 690, .24, 110, 820, 0))): d = 1 if fl else -1; x = (ph + d * t * v) % 1500 - 200; tp(Q, nm, x, y + 14 * sn(t * 2 + i), s, (1, .92, .86), 4 * sn(t * 4 + i), flip=bool(fl))
            tp(Q, "krake", 890, 880 + 14 * sn(t * 1.7), .58, (1, .94, .90), 4 * sn(t * 1.3)); blasen(Q, 890, 760, 7, 170, 40, 10, 1); blasen(Q, 250, 1120, 9, 460, 60, 11, 2); tp(Q, "steppdecke", 540, yd, .86, (1., .96, .94), sh=.25); t > kd and [Q.halo(130 + 205 * i, 690 + 16 * sn(t * 3 + i), 130, (255, 170, 90), .32 * cl((t - kd) * 2)) for i in range(5)]
            for i in range(5): u = (t * .55 + i / 5) % 1; t > h("warm") - .1 and Q.pfeil(150 + 195 * i, 830 - 60 * u, 150 + 195 * i, 725 - 60 * u, 11, (90, 160, 255), .85 * sn(pi * u))
            flocken(Q, .7, 40, 330); Q.tag("–70 °C", 185, 265, 60, "blau", h("Eis") - .1); Q.word("EISDECKE", 640, 262, 122, h("Decke") - .15, None, "cream", .02, "pop", maxw=640); Q.tag("Noch flüssig!", 790, 1105, 62, "gruen", h("Darunter") + .35); oxi(); Q.folge_schild(545, 800, h("Darunter") - .05, 1.55)
        ruhig(P, .74); nachhall(P)

    def luft(P, t, oxi):
        h = LU; g0 = h("Luft") - .15; g1 = h("gefriert") + .30; himmel(P, (3, 4, 18), (26, 40, 92), 1., -100, 950); sterne(P, 1., 170, 860, 11); e = ss(h.a, h.z, t); land(P, "tagland", 540, 905, 1.02, 1, (.80, .60, .50)); tp(P, "schneefeld", 540, 1375 - 45 * e, 1.08, (.90, .76, .66))
        P.halo(560, 700, 460, (120, 170, 255), .35); fr = int(2 * round(19 * ss(g0, g1, t))); S3.blit(P.img, farbe("luftballon", min(fr, prop("luftballon")["n"] - 1), "gelb"), 540, 730 + lerp(12 * sn(t * 2), 70, ss(g0, g1, t)), .92, 4 * sn(t * 1.6) * (1 - ss(g0, g1, t)))
        P.tag("Luft", 540, 720 + lerp(12 * sn(t * 2), 90, ss(g0, g1, t)), 66, "weiss", h.a + .2, g0 + .25); luftflocken(P, h("später") - .2); k0 = h("Schnee") - .1; oxi()
        P.tag("Viel später", 540, 178, 54, "dunkel", h.a + .1); P.word("SCHNEE OHNE WASSER", 540, 310, 104, k0, g0 - .05, "cream", .010, "pop"); P.word("LUFT GEFRIERT!", 540, 310, 136, g0 + .02, None, "eis", .012, "pop")
        [P.tag(tx, x, 480, 50, f, q) for tx, x, f, q in (("Stickstoff", 200, "blau", h("Wasser") + .1), ("Sauerstoff", 880, "rot", h("Wasser") + .35))]
        ruhig(P, .74); nachhall(P)

    def schlot(P, x, y, s):
        tp(P, "raucher", x, y, s, (1.12, 1.08, 1.08)); k = 1200 / 4.8 * s; T_ = ((.07, 1.05, .8, 1.), (-1.73, -.15, .62, .8), (1.35, .35, .7, .85), (.35, -.85, .5, .6)); [P.halo(x + dx * k, y - dz * k, r * k, (255, 140, 50), .85) for dx, dz, r, _ in T_]; [rauch(P, x + dx * k, y - dz * k, s * q * 1.25, j, 17) for j, (dx, dz, _, q) in enumerate(T_)]
    def quelle(P, t, oxi):
        h = QU; c1, c2 = h[1] - .14, h[2] - .24; Q = P.teil(h.a, c1, None, "links")
        if Q:
            tiefsee(Q); schlot(Q, 600, 860, .66); l0 = h("Leben") - .1
            for i, (x, y, s, f) in enumerate(((230, 640, .40, 1), (890, 560, .36, 0), (330, 850, .30, 0), (870, 830, .42, 0), (200, 440, .26, 1), (760, 1040, .30, 1))): mikrobe(Q, x, y, s, i, l0 + .12 * i, bool(f))
            Q.word("TIEFSEE", 540, 285, 170, h("Tiefsee") - .1, l0 - .05, "eis", .03, "pop"); Q.word("LEBEN OHNE LICHT", 540, 285, 116, l0, None, "gruen", .012, "pop"); Q.tag("Heisse Quelle", 590, 1125, 56, "orange", h("Quellen") - .1, l0 + .3); blasen(Q, 320, 1120, 8, 700, 70, 10, 3); oxi_an(Q, 140, 1175, .44)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # die Erde als Heizung
            himmel(Q, (4, 8, 26), (12, 22, 52), 1., -100, 1300); sterne(Q, .9, 100, 1200); x, y = 470, 700; hz = h("heizt") - .1; g = cl((t - hz) / .6); Q.halo(x, y, 640, (255, 120, 40), .55 * g); eiserde(Q, x, y, 292, .97, lon=t * 10); q = ss(c1 + .15, c1 + .55, t); q > .01 and (lambda X_, Y_, z_: S3.blit(Q.img, eisschnitt(), X_, Y_, 585 / (eisschnitt().w * .93) * z_, 0, q, tint=(1.05 + .1 * sn(t * 5), 1.05, 1.1)))(*Q.xy(x, y))
            for i in range(3): u = (t * .8 + i / 3) % 1; X, Y, z = Q.xy(x, y); g > 0 and cv2.circle(Q.img, (int(X), int(Y)), int((300 + 170 * u) * z), (70, 150, 255), max(1, int(12 * (1 - u) * g)), cv2.LINE_AA)
            f = int(2 * round(19 * ss(hz - .35, h("innen") + .1, t))); tp(Q, "heizventil", 850, 960, .50, frame=f, sh=.45); linie(Q, (690, 850), (760, 900), 26, (190, 196, 214)); w = rad(-125 + 250 * f / 38); [Q.label(str(i), 850 + 118 * sn(rad(-125 + 50 * i)), 960 - 118 * cs(rad(-125 + 50 * i)) + 12, 34, (255, 110, 30) if i == round((f / 38) * 5) else (60, 56, 80)) for i in range(6)]
            Q.word("HEIZT VON INNEN", 540, 285, 122, hz, h("Ganz") - .1, "gold", .012, "pop"); Q.word("OHNE SONNE!", 540, 285, 146, h("Ganz") - .05, None, "gold", .014, "pop"); sonnenlampe(Q, 900, 470, 92, 1, 0, False, t * 8) if t > h("ohne") - .1 else None; Q.strike(900, 470, 260, -32, h("ohne") + .1); oxi_an(Q, 130, 1180, .42)
        Q = P.teil(c2, None, "rechts")
        if Q:      # endlich baden: warmes Wasser neben der Quelle
            tiefsee(Q); schlot(Q, 860, 830, .46); [Q.halo(400 + 260 * sn(i * 2.2 + t * .5), 800 + 140 * cs(i * 1.7), 260, (255, 150, 70), .20) for i in range(5)]; y = 1050 + 30 * sn(t * 2.2); blasen(Q, 300, 1130, 12, 760, 90, 13, 5); blasen(Q, 560, 1130, 10, 700, 80, 11, 6); oxi_an(Q, 375 + 14 * sn(t * 1.3), y, .80); tp(Q, "badeente", 720, 890 + 18 * sn(t * 2.4 + 1), .62, rot=9 * sn(t * 2)); mikrobe(Q, 170, 470, .27, 0, c2, True); mikrobe(Q, 640, 560, .24, 2, c2 + .15); mikrobe(Q, 930, 1080, .30, 3, c2 + .3)
            Q.word("SCHÖN WARM!", 540, 285, 146, c2 + .12, None, "gold", .014, "pop"); Q.burst(700, 640, h("baden") - .05, 6, "heart", 210, 1., 5, g=-120)
        ruhig(P, .74); nachhall(P)

    def ende(P, t, oxi):
        h = EN; c1 = h[1] - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:
            sterne(Q, .8, 90, 1200); k = back((t - h.a) / .5, 1.3); x, y, R = 520, 660, 285 * k; q = .5 + .5 * sn(t * 3); [Q.trail([(x + (R * 1.12 + 26 * q) * cs(a), y + (R * 1.12 + 26 * q) * sn(a)), (x + (R * 1.32 + 40 * q) * cs(a), y + (R * 1.32 + 40 * q) * sn(a))], (70, 190, 255), 24, .8) for a in [2 * pi * i / 14 + t * .25 for i in range(14)]]
            zx, zy = sonnenlampe(Q, x, y, R, 1, 0, True, t * 8, "happy", .36); Q.stempel("NICHT ZIEHEN!", zx - 40, zy + 88, h("leuchtet") - .1, None, "rot", 66, -5); Q.word("KEINE SORGE!", 540, 275, 132, h("Keine") - .05, h("noch") - .1, "cream", .012, "pop"); Q.word("NOCH MILLIARDEN JAHRE", 540, 275, 104, h("noch") - .05, None, "gold", .010, "pop"); Q.burst(x, y, h("Jahre") - .05, 40, "confetti", 620, 1.2, 4); oxi_an(Q, 150, 1175, .48)
        Q = P.teil(c1, None, "rechts")
        if Q:      # wie am Anfang, nur haengt jetzt die Schnur bis herunter
            welt(Q); sx, sy = 800, 385; Q.halo(sx, sy, 330, (255, 200, 110), .5); zx, zy = sonnenlampe(Q, sx, sy, 130, 1, 0, True, t * 8, "happy", 1.15); Q.tag("Nicht ziehen!", zx - 40, zy + 62, 46, "rot", c1 + .3, rot=4 * sn(t * 2.6)); tp(Q, "sonnenschirm", 215, 850, .95, sh=.3); pool(Q, 540, 1060, .80, 0, bad(.62)); flirren(Q, .8, (255, 244, 200), 600, 1100)
            Q.word("AHHH …", 330, 330, 150, h("badet") - .05, None, "cream", .03, "pop") if False else None; [Q.burst(480 + 90 * i, 950, h("Oxi") + .25 + .45 * i, 16, "spark", 260, .7, 3 + i, col=((255, 230, 170), (255, 255, 255)), g=700) for i in range(3)]; e = (t - c1 - .15) / .62
            if 0 < e < 4: i = int(e); u = e - i; XB = (-120, 200, 480, 740, 1250); hB = (980, 640, 740, 900, 1000); tp(Q, "fussball", lerp(XB[i], XB[i + 1], u), lerp(hB[i], hB[i + 1], u) - 4 * u * (1 - u) * (260 if i < 3 else 330), .30, rot=e * 260, sh=.25)      # Ball huepft ueber Schirm, Oxi und Ente
            Q.burst(480, 700, h("weiter") - .05, 9, "heart", 380, 1.1, 3)
        ruhig(P, .74); nachhall(P)

    X_ = (480, 1165, .62)      # Oxis Platz im Pool (nur fuer Blickrichtung)
    return dict(
        mood="mysterious", counter=None, theme=dict(hook="sa_tag", licht="space", dunkel="sa_nacht", kalt="sa_nacht", jahr="cold", meer="deep", luft="sa_nacht", quelle="sa_tief", ende="gold"), trans=dict(licht="left", dunkel="none", kalt="left", jahr="left", meer="right", luft="left", quelle="right", ende="left"),
        scenes=dict(hook=hook, licht=licht, dunkel=dunkel, kalt=kalt, jahr=jahr, meer=meer, luft=luft, quelle=quelle, ende=ende),
        cam=[(0, (0, 0, 1.0)), (NACHT, (0, 0, 1.0)), (DU[2] - .6, (0, 0, 1.06)), (DU[2] - .1, (0, 0, 1.0)), (EN[1], (0, 0, 1.0)), (T, (0, 0, 1.07))], shake=[(AUS, 10), (NACHT, 14), (ME("zu") - .05, 10)], blur=[], warp=[], flash=[(AUS, .16)],
        # Oxi: (zeit, platz, pose, gesicht, dict(zu=(x, y), huepf=True)); seine eigenen Saetze kommen von selbst gross ins Bild
        oxi=oxi_plan(V, [(0, X_, "wave", "joy", dict(zu=(700, 700))), (AUS + .5, None, "hips", "happy", dict(zu=(760, 900))), (HK("8"), None, "thumbs", "joy", dict(zu=(540, 700))), (HK[1] - .1, None, "think", "think", dict(zu=(540, 400))), (HK("bevor"), None, "shock", "wow", dict(zu=(900, 700))),
                         (LI.a, (140, 1175, .42), "side", "wow", dict(zu=(600, 660))), (LI("Minuten"), None, "point", "happy", dict(zu=(700, 700))), (LI("Sekunden"), None, "shock", "wow", dict(zu=(880, 760), huepf=True)), (LI[1] - .1, X_, "wave", "joy", dict(zu=(870, 380))), (LI("einfach"), None, "hug", "love", dict(zu=(760, 900))),
                         (NACHT + .05, X_, "shock", "wow", dict(zu=(700, 400))), (DU[1] - .1, X_, "up", "wow", dict(zu=(760, 420), huepf=True)), (DU("ausgemacht"), None, "shrug", "wow", dict(zu=(760, 420))), (DU[2] - .1, (950, 1150, .36), "sideL", "think", dict(zu=(540, 720))), (DU("Schwerkraft"), None, "thumbs", "joy", dict(zu=(540, 720))),
                         (KA.a, X_, "hug", "sad", dict(zu=(890, 720))), (KA[1] - .1, (135, 1175, .44), "point", "think", dict(zu=(560, 700))), (KA("Woche"), None, "shock", "wow", dict(zu=(560, 700))), (KA[2] - .1, (470, 1100, .70), "shock", "wow", dict(zu=(700, 900), huepf=True)), (KA("Mein"), None, "fly", "sad", dict(zu=(760, 900), roll=6)),
                         (JA.a, (690, 1120, .56), "side", "sad", dict(zu=(1000, 760))), (JA("Ist"), None, "point", "think", dict(zu=(1000, 600))), (JA[1] - .1, (120, 1180, .40), "hug", "sad", dict(zu=(540, 700))), (JA("Kälter"), (118, 1180, .38), "shock", "wow", dict(zu=(700, 700))),
                         (ME.a, (170, 1180, .50), "up", "wow", dict(zu=(600, 780))), (ME("Oberfläche"), None, "sad", "sad", dict(zu=(600, 800))), (ME[1] - .1, (215, 1110, .50), "fly", "happy", dict(zu=(560, 500), roll=8)), (ME("Decke"), None, "up", "joy", dict(zu=(540, 480))), (ME("Darunter") - .1, None, "point", "joy", dict(zu=(545, 800))),
                         (LU.a, (190, 1175, .56), "up", "wow", dict(zu=(560, 500))), (LU("Luft"), None, "shock", "wow", dict(zu=(560, 760), huepf=True)),
                         (QU.a, (140, 1175, .44), "side", "wow", dict(zu=(590, 700))), (QU("Leben"), None, "wave", "joy", dict(zu=(300, 640), huepf=True)), (QU[1] - .1, (130, 1180, .42), "point", "happy", dict(zu=(470, 700))), (QU("Ganz"), None, "thumbs", "joy", dict(zu=(700, 600))), (QU[2] - .1, (390, 1110, .84), "fly", "love", dict(zu=(720, 880), roll=9)), (QU("baden"), None, "up", "joy", dict(zu=(720, 880), roll=-6)),
                         (EN.a, (150, 1175, .48), "wave", "joy", dict(zu=(520, 660))), (EN("noch"), None, "thumbs", "joy", dict(zu=(520, 660), huepf=True)), (EN[1] - .1, X_, "hug", "love", dict(zu=(760, 900))), (EN("Ruhe"), None, "hips", "happy", dict(zu=(860, 600))), (T - .9, None, "thumbs", "joy", dict(zu=(540, 640)))],
                     hops=[], spins=[], props=[["pudelmuetze", KA[2] - .3, LU.z], ["schal", KA[2] - .3, LU.z], ["schwimmring", QU[2] - .4, QU.z + .1]]),
        sfx=ton("sonne-aus-3d", dazu=[(.02, "whoosh", .30), (AUS, "pop", .5), (NACHT, "impact", .5)]))
