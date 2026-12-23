"""tunnel-erde-3d: durch die Erde springen (23.12.2026, Umbau). Spanien -> Neuseeland in 38 Minuten.
Zum Wiederverwenden: welt() aufgeschnittener Boden mit Schacht (Spanien/Neuseeland) · rohr() rasender Blick in den Tunnel · schacht() Schacht von der Seite · halb() halbe Erde mit echten Schichten,
Tunnel und Drehung · glas() glaeserner Globus mit Vorder- und Rueckseite · stab() Linie mitten durch den Globus · gummi() dehnbares Band · tachometer()."""
import math, cv2, os, numpy as np, bausteine, ablaeufe
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, lerp, track, cl, prop
from eismonde_3d import meer, blasen
from komet_huepfen import linie, fenster, dunkel
sn, cs, pi = math.sin, math.cos, math.pi
S3.THEMES["hell"] = ((38, 104, 196), (132, 192, 240), (206, 228, 250), (90, 156, 226), (150, 200, 240))
_c = {}
W, H = S3.W, S3.H

# ------------------------------------------------------------------ Boden mit Schacht
def _boden(art):
    if art not in _c:
        sp = prop("erdschnitt_" + art)["spr"][0]; m = sp.m[0].astype(np.float32); h, w = m.shape[:2]; px = 1600 / 7.2; x = (np.arange(w) - w / 2) / px; yk = h / 2 - 2.68 * px      # Vorderkante
        qx = np.clip((.93 - np.abs(x)) / .06, 0, 1)[None, :]; rund = np.sqrt(np.clip(1 - (x / .93) ** 2, 0, 1))[None, :]; t = np.clip((np.arange(h) - yk) / (h - yk), 0, 1)[:, None]; hell = 1 - qx * (1 - (.62 - .56 * t ** .7) * (1.15 - .55 * rund)); hell = np.where(np.arange(h)[:, None] < yk - 20, 1, hell)
        m[..., :3] *= hell[..., None]; _c[art] = S3.Spr(m.clip(0, 255).astype(np.uint8), True)
    return _c[art]
def lege_h(P, B, dx, dy):
    dx, dy = int(dx) * (abs(dx) > 26), int(dy); h = B.shape[0]; a, b, c, d = max(0, dx), min(W, W + dx), max(0, dy), min(H, h + dy)
    if b > a and d > c: P.img[c:d, a:b] = B[c - dy:d - dy, a - dx:b - dx]; 0 < dy < 60 and P.img.__setitem__((slice(0, dy), slice(a, b)), B[:1, a - dx:b - dx])
def welt(P, art, y0=740, deko=True, a=1., wolk=True, schild=True):
    """Landschaft mit aufgeschnittenem Loch; y0 = Vorderkante der Wiese, Loch x 354..726"""
    if 'himmel' not in _c: g = np.linspace(0, 1, 1000)[:, None, None]; _c['himmel'] = np.repeat((np.array([206, 122, 52]) * (1 - g) + np.array([248, 216, 168]) * g).astype(np.uint8), W, 1)
    X, Y, z = P.xy(540, y0 - 120); lege_h(P, _c['himmel'], X - 540, Y - 1000)
    wolk and P.wolken(26, y0 - 520, y0 - 330, 4, .85, .62, 1)
    X, Y, z = P.xy(540, y0 - 313); S3.blit(P.img, prop("huegel_" + art)["spr"][0], X, Y, .96 * z, 0, a)
    sp = _boden(art); X, Y, z = P.xy(540, y0 + 536); S3.blit(P.img, sp, X, Y, .90 * z, 0, a)
    u = int(Y + 718 * z)
    if 1520 < u < H + 30 and abs(X - 540) < 60: P.img[max(0, u - 34):] = P.img[u - 35:u - 34]
    if not deko: return
    if art == "es": P.p("windmuehle", 175, y0 - 78, .66, anchor="foot", sh=.25)
    else: P.p("baumfarn", 955, y0 - 86, .58, anchor="foot", sh=.25); P.p("schaf", 860, y0 - 52, .37, anchor="foot", sh=.3); P.p("kiwi", 196, y0 - 26, .30, anchor="foot", flip=True, sh=.3)
    if art == "es" and schild: P.p("wegweiser_nz", 890, y0 - 26, .50, anchor="foot", sh=.3)
def spr(P, name, x, y, s=.50, rot=0., a=1., frame=None, sh=.25, tint=(1, 1, 1), phase=0.):
    if tint == (1, 1, 1): P.p(name, x, y, s, None, rot=rot, a=a, frame=frame, sh=sh, phase=phase); return
    q = prop(name); X, Y, z = P.xy(x, y); S3.blit(P.img, q["spr"][int((P.t + phase) * 30) % q["n"]], X, Y, s * z, rot, a, tint=tint)

# ------------------------------------------------------------------ Blick in den Tunnel
def _stein():
    if "stein" not in _c:
        r = np.random.default_rng(4); n = np.zeros((512, 1024), np.float32)
        for g, a in ((8, .5), (16, .35), (40, .28), (96, .2)):
            q = r.random((max(2, g // 2), g)).astype(np.float32); q = np.vstack([q, q[:1]]); q = np.hstack([q, q[:, :1]]); y, x = np.mgrid[0:512, 0:1024].astype(np.float32); n += a * cv2.remap(q, x / 1024 * g, y / 512 * (g // 2), cv2.INTER_LINEAR)
        n = (n - n.min()) / (n.max() - n.min()); lag = .5 + .5 * np.sin((np.arange(512) / 512 * 2 * pi * 5)[:, None] + 2.4 * n); _c["stein"] = (.50 + .62 * n) * (.78 + .30 * lag); yy, xx = np.mgrid[0:H // 2, 0:W // 2].astype(np.float32); _c["gitter"] = (xx, yy)
    return _c["stein"], _c["gitter"]
FARB = dict(erde=((168, 104, 62), (60, 28, 20)), fels=((132, 96, 104), (70, 36, 44)), mantel=((236, 84, 30), (255, 150, 60)), kern=((255, 166, 46), (255, 246, 190)), ende=((150, 104, 74), (190, 226, 255)))
def mischf(a, b, k): return tuple(tuple(lerp(x, y, k) for x, y in zip(p, q)) for p, q in zip(FARB[a] if isinstance(a, str) else a, FARB[b] if isinstance(b, str) else b))
def schieb(P):
    """wie weit ein Abschnitt beim Hinein-/Hinausfahren verschoben ist (Bildpunkte)"""
    A, B = P.xy(540, 760), getattr(P, "fixed", P).xy(540, 760); return A[0] - B[0], A[1] - B[1]
def lege(P, B, dx, dy):
    dx, dy = int(dx) * (abs(dx) > 26), int(dy) * (abs(dy) > 26)
    if abs(dx) < W and abs(dy) < H: a, b, c, d = max(0, dx), min(W, W + dx), max(0, dy), min(H, H + dy); P.img[c:d, a:b] = B[c - dy:d - dy, a - dx:b - dx]
def rohr(P, weg, farbe, cx=540, cy=700, dreh=0., a=1., lampen=1.):
    """Blick in den runden Tunnel; weg = zurueckgelegter Weg (1 = ein Ring), farbe = (Wand, Ende) in RGB"""
    ST, (xx, yy) = _stein(); X, Y, z = P.xy(cx, cy); sx, sy = schieb(P); X, Y = (X - sx) / 2, (Y - sy) / 2; dx, dy = xx - X, yy - Y; r = np.sqrt(dx * dx + dy * dy) + 1; th = np.arctan2(dy, dx) + dreh; d = 150. * z / r; r_ = 1 + .05 * np.sin(5 * th + 6 * d)
    g = cv2.remap(ST, np.float32(((th / (2 * pi)) % 1) * 1023), np.float32(((d * r_ * 190 + weg * 260) % 511)), cv2.INTER_LINEAR); hell = np.clip((r - 16) / 330, 0, 1) ** .75; L = np.exp(-(((d + weg * 1.36) % 1.36 - .68) / .055) ** 2) * lampen * np.clip(hell * 3, 0, 1); wa, en = np.array(farbe[0], np.float32)[::-1], np.array(farbe[1], np.float32)[::-1]
    k = np.clip(1.25 * (1 - hell) - .10, 0, 1)[..., None] ** 1.6; seite = (.80 + .28 * np.cos(th + 2.2)); B = (wa * (g * seite * (.30 + .85 * hell))[..., None]) * (1 - k) + en * k + L[..., None] * np.array([120, 200, 255], np.float32) * .55
    B = cv2.resize(np.clip(B, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR); lege(P, B, sx, sy)
def strich(P, n=26, tempo=1.6, a=.8, cx=540, cy=700, rgb=(255, 244, 224), seed=3):
    """Fahrtwind-Linien vom Fluchtpunkt weg nach aussen"""
    sx, sy = schieb(P)
    if abs(sx) + abs(sy) > 60: return
    r = np.random.default_rng(seed); O = np.zeros_like(P.img); X, Y, z = P.xy(cx, cy)
    for i in range(n): w = r.uniform(0, 2 * pi); u = (r.random() + P.t * tempo * r.uniform(.7, 1.3)) % 1; q = 90 + 1000 * u ** 1.8; L = 40 + 300 * u; c = min(1, u * 3) * a; cv2.line(O, (int(X + q * cs(w)), int(Y + q * sn(w))), (int(X + (q + L) * cs(w)), int(Y + (q + L) * sn(w))), tuple(v * c for v in rgb[::-1]), max(1, int(2 + 7 * u)), cv2.LINE_AA)
    cv2.add(P.img, cv2.GaussianBlur(O, (0, 0), 1.6), P.img)

# ------------------------------------------------------------------ Schacht von der Seite
def schacht(P, weg, xl=300, xr=780, wand=(150, 92, 60), hinten=(58, 30, 28)):
    """bildfuellend: Rueckwand rund, links und rechts Fels im Schnitt; weg in Bildpunkten nach unten"""
    ST, (xx, yy) = _stein(); sx, sy = schieb(P); XL, _, z = P.xy(xl - sx, 0); XR = P.xy(xr - sx, 0)[0]; y = np.arange(H // 2, dtype=np.float32); wl = 9 * np.sin((y * 2 + weg) * .013) + 5 * np.sin((y * 2 + weg) * .031); L = (XL / 2 + wl)[:, None]; R = (XR / 2 + 9 * np.sin((y * 2 + weg) * .011 + 2) + 5 * np.sin((y * 2 + weg) * .027))[:, None]
    g = cv2.remap(ST, np.float32((xx * 1.1) % 1023), np.float32((yy * .9 + weg * .45) % 511), cv2.INTER_LINEAR); u = (xx - L) / (R - L); inn = np.clip(np.minimum(xx - L, R - xx), 0, 1); rund = np.sqrt(np.clip(1 - (2 * u - 1) ** 2, 0, 1)); kante = np.exp(-(np.minimum(np.abs(xx - L), np.abs(xx - R)) / 5) ** 2)
    wa, hi = np.array(wand, np.float32)[::-1], np.array(hinten, np.float32)[::-1]; B = (wa * (g * 1.05)[..., None]) * (1 - inn[..., None]) + (hi * (g * (.45 + .85 * rund))[..., None]) * inn[..., None] + (kante * 46)[..., None]; lege(P, cv2.resize(np.clip(B, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR), sx, sy)

# ------------------------------------------------------------------ halbe Erde
def halb(P, x, y, R, rot=0., tun=(-1.04, 1.04), a=1., glut=.5, breit=.10):
    """halbe Erde mit echten Schichten; tun = Tunnel von..bis (-1 = Spanien, 1 = Neuseeland); rot 0 = Spanien oben"""
    P.halo(x, y, R * 1.45, (90, 160, 255), .55 * a); X, Y, z = P.xy(x, y); S3.blit(P.img, prop("erdhaelfte")["spr"][0], X, Y, R / 697.7 * z, rot, a); P.halo(x, y, R * .55, (255, 200, 90), (glut + .10 * sn(P.t * 4)) * a)
    if tun and tun[1] > tun[0] + .005: b = R * breit; p, q = pkt(x, y, R, tun[0], rot), pkt(x, y, R, tun[1], rot); linie(P, [p, q], b + max(5, R * .022), (255, 214, 160), a); linie(P, [p, q], b, (40, 18, 34), a); linie(P, [p, q], b * .35, (74, 34, 48), a)
def pkt(x, y, R, s, rot=0.): w = math.radians(rot); return (x - R * s * sn(w), y + R * s * cs(w))
def fallort(u): return -cs(pi * u)      # -1 Start, 1 Ziel, u = Anteil der 38 Minuten
def punkt(P, x, y, s=.17, rot=0., name="sp_faellt", glow=1.): glow and P.halo(x, y, 720 * s, (120, 210, 255), .8 * glow); P.p(name, x, y, s, None, rot=rot, sh=0)
def enden(P, y): bausteine.tag(P, "Spanien", 165, y, 42, "orange"); bausteine.tag(P, "Neuseeland", 905, y, 42, "gruen")
def halo_(P, X, Y, r, a): S3.halo(P.img, X, Y, r, (255, 200, 90), a)
def gummi(P, a, b, th=22, rgb=(255, 92, 140)):
    d = max(1, math.hypot(b[0] - a[0], b[1] - a[1])); t = th * max(.42, min(1, 150 / d)); n = (-(b[1] - a[1]) / d, (b[0] - a[0]) / d); W_ = [(lerp(a[0], b[0], k) + n[0] * 5 * sn(k * 9 + P.t * 26), lerp(a[1], b[1], k) + n[1] * 5 * sn(k * 9 + P.t * 26)) for k in np.linspace(0, 1, 24)]; linie(P, W_, t + 9, (74, 16, 44)); linie(P, W_, t, rgb); linie(P, [(p - 3, q - 3) for p, q in W_], t * .28, (255, 214, 228))
def tachometer(P, x, y, s, v, t0=None, t1=None):
    """v = 0..1 (1 = 28'000 km/h)"""
    P.p("tacho", x, y, s, t0, t1)
    if (t0 is None or P.t > t0 + .12) and (t1 is None or P.t < t1): P.p("tacho_nadel", x, y, s, None, rot=-135 + 236 * v + 1.4 * sn(P.t * 40) * (v > .02), sh=.3)

# ------------------------------------------------------------------ glaeserner Globus
def _land():
    if "land" not in _c: im = cv2.imread(f"{S3.BL}/textures/earth-water.png", 0); im = cv2.resize(im, (1024, 512), interpolation=cv2.INTER_AREA); _c["land"] = cv2.GaussianBlur(255 - im, (0, 0), .8).astype(np.float32) / 255
    return _c["land"]
def lage(lo, la, lon0, lat0): a, b, c = math.radians(lo - lon0), math.radians(la), math.radians(lat0); return cs(b) * sn(a), -(cs(c) * sn(b) - sn(c) * cs(b) * cs(a)), sn(c) * sn(b) + cs(c) * cs(b) * cs(a)
def glas(P, x, y, R, lon0, lat0, teil, a=1.):
    """teil 'hinten' (zuerst), dann den Stab zeichnen, dann 'vorn'"""
    X, Y, z = P.xy(x, y); r = int(R * z); L = _land()
    if r < 8: return
    yy, xx = np.mgrid[-r:r, -r:r].astype(np.float32) / r; q = xx * xx + yy * yy; inn = np.clip((1 - np.sqrt(q)) * r, 0, 1); zz = np.sqrt(np.clip(1 - q, 0, 1)) * (1 if teil == "vorn" else -1); c = math.radians(lat0); Yv = -yy; ys = Yv * cs(c) + zz * sn(c); zc = zz * cs(c) - Yv * sn(c); la = np.arcsin(np.clip(ys, -1, 1)); lo = np.arctan2(xx, zc) + math.radians(lon0)
    m = cv2.remap(L, ((lo / (2 * pi) + .5) % 1) * 1023, (.5 - la / pi) * 511, cv2.INTER_LINEAR); gr = np.maximum(np.exp(-((np.degrees(lo) % 30 - 15) / .7) ** 2), np.exp(-((np.degrees(la) % 30 - 15) / .7) ** 2)); rim = np.sqrt(q).clip(0, 1) ** 5
    if teil == "vorn": col = np.array([96, 214, 120], np.float32) * m[..., None] * (1 - .35 * q[..., None].clip(0, 1)) + np.array([255, 196, 120], np.float32) * rim[..., None] * .8 * (1 - m[..., None]) + 60 * gr[..., None] * (1 - m[..., None]); al = np.clip(.86 * m + .55 * rim + .16 * gr + .10, 0, 1)
    else: col = np.array([150, 92, 40], np.float32) * (1 - m[..., None]) * .8 + np.array([190, 150, 70], np.float32) * m[..., None]; al = np.clip(.62 + .3 * m, 0, 1)
    gl = np.exp(-(((xx + .42) ** 2 + (yy + .46) ** 2) / .030)) * (teil == "vorn"); col = col + 150 * gl[..., None]; al = np.maximum(al, gl * .7) * inn * a
    S3.blit(P.img, S3.Spr(np.dstack([np.minimum(col, 255) * al[..., None], al * 255]).clip(0, 255).astype(np.uint8), True), X, Y, 1.)
def stab(P, x, y, R, lon0, lat0, k0, k1, th=24, rgb=(255, 196, 40)):
    """gerade Linie Spanien - Mittelpunkt - Neuseeland, von k0 bis k1 (0 = Spanien, 1 = Neuseeland)"""
    p = lage(-3.7, 40.4, lon0, lat0); f = lambda k: (x + R * p[0] * (1 - 2 * k), y + R * p[1] * (1 - 2 * k))
    if k1 > k0: linie(P, [f(k0), f(k1)], th + 9, (90, 44, 10)); linie(P, [f(k0), f(k1)], th, rgb); linie(P, [(u - 4, v - 4) for u, v in (f(k0), f(k1))], th * .3, (255, 244, 190))
    return f
def nadel(P, x, y, rgb, t0):
    e = P.t - t0
    if e > 0: q = -420 * (1 - eout(e / .22)); P.p("pin", x, y + q, .34 * (1 + .25 * math.exp(-e * 9) * sn(e * 22)), None, anchor="foot", sh=.3)
def funken(P, x, y, wi, n=16, seed=0, gr=1.):
    """dauernder Funkenstrahl (Schrammen an der Wand)"""
    r = np.random.default_rng(seed)
    for i in range(n): u = (P.t * r.uniform(2.2, 3.6) + r.random()) % 1; w = math.radians(wi + r.uniform(-34, 34)); L = r.uniform(120, 360) * gr * u; X, Y, z = P.xy(x + L * cs(w), y + L * sn(w) + 90 * u * u); q = 26 * (1 - u) + 5; cv2.line(P.img, (int(X), int(Y)), (int(X - q * cs(w)), int(Y - q * sn(w))), (int(60 + 120 * (1 - u)), 210, 255), max(2, int(10 * (1 - u))), cv2.LINE_AA)
def kabine(P):
    """Flugzeugkabine von innen: helle Wand, Zierstreifen, Boden"""
    if "kab" not in _c:
        g = np.zeros((H, W, 3), np.uint8); v = np.linspace(0, 1, H)[:, None, None]; g[:] = np.array([168, 130, 96]) * (1 - .35 * v) + np.array([40, 26, 10]) * v; g[:235] = (g[:235] * .62).astype(np.uint8); cv2.rectangle(g, (0, 228), (W, 246), (232, 214, 196), -1); cv2.rectangle(g, (0, 905), (W, 935), (60, 140, 255), -1); cv2.rectangle(g, (0, 935), (W, 1130), (120, 88, 62), -1); cv2.rectangle(g, (0, 1130), (W, H), (66, 42, 34), -1)
        for x in (20, 560, 1070): cv2.line(g, (x, 246), (x, 905), (146, 110, 80), 5, cv2.LINE_AA)
        for i in range(9): cv2.line(g, (i * 150 - 60, H), (300 + i * 60, 1130), (82, 54, 44), 5, cv2.LINE_AA)
        _c["kab"] = cv2.GaussianBlur(g, (0, 0), 1.2)
    lege(P, _c["kab"], *schieb(P))
def zzz(P, x, y, t0):
    for i in range(3): u = ((P.t - t0) * .55 + i / 3) % 1; P.t > t0 and P.word("Z", x + 90 * u + 20 * sn(u * 7), y - 130 * u, 40 + 50 * u, -9, None, "eis", 0, "pop", 1., False, 0., shine=-9) if .06 < u < .9 else None

def direct(V, st=None):
    Z = worte(V); T = V.dur; HK, TU, ZI, FA, BR, RA, PE, RE, DR, EN = (Z[k] for k in ("hook", "tunnel", "ziel", "fall", "brems", "rand", "pendel", "real", "dreh", "ende")); Y0 = 740
    AUS = [(HK.z - 0, TU.a), (TU.a, TU("und") + .1), (HK.a, HK.z), (BR("Nach") - .3, BR.z), (RA.a, RA.z), (PE.a, PE("Und") - .1), (EN("Tag") + .2, T + 1)]
    _st = S3.Stage.stars
    def sterne(s, img, t, cx, cy):
        if s.name != V_NAME or not any(a <= t <= b for a, b in AUS): _st(s, img, t, cx, cy)
    if not getattr(S3.Stage.stars, "_tu", 0): sterne._tu = 1; S3.Stage.stars = sterne

    # ------------------------------------------------ Hook: Sprung, 38 Minuten, Neuseeland
    def hook(P, t, oxi):
        h = HK; l = h("Loch"); m38, nz, b2 = h("38"), h("Neuseeland"), h[1]
        Q = P.teil(0, m38 - .02, None, "oben")
        if Q:
            q = ss(l - .1, m38 + .2, t) * 330; Q.cam = (Q.cam[0], Q.cam[1] + q) + tuple(Q.cam[2:]); welt(Q, "es", Y0); Q.halo(540, Y0 + 520, 420, (255, 130, 40), .55 + .1 * sn(t * 6))
            P.fixed.word("SPRING!", 620, 236, 158, -.3, l + .28, "gold", .03, "pop"); u = cl((t - .28) / .62)      # Anlauf und Sprung im Bogen, danach freier Fall
            if t < .28: spr(Q, "springer_cheer", 250, Y0 - 222, .90)
            elif u < 1: spr(Q, "sp_faellt", lerp(250, 540, u), lerp(Y0 - 214, Y0 - 168, u) - 110 * sn(pi * min(1, u * 1.08)) + 120 * u * u, .50, rot=lerp(-10, 14, u))
            else: spr(Q, "sp_faellt", 540, Y0 - 48 + 1050 * (t - .9) ** 2 * .9, .50, rot=14 - 40 * (t - .9))
            Q.burst(540, Y0 - 60, .92, 26, "spark", 330, .7, 4, col=((90, 170, 210), (120, 210, 240)));
        Q = P.teil(m38, nz - .02, "unten", "oben")
        if Q:
            u = ss(m38 - .15, h('Minuten') + .45, t); R = 330; halb(Q, 540, 790, R); s = fallort(u); punkt(Q, *pkt(540, 790, R, s), .20, rot=180 * ss(.45, .6, u)); Q.trail([pkt(540, 790, R, fallort(max(0, u - .18 + .018 * i))) for i in range(11)], (255, 220, 120), 24)
            Q.word("38 MINUTEN", 540, 310, 140, m38 - .12, None, "gold", .02, "pop")
        Q = P.teil(nz, None, "unten")
        if Q:
            welt(Q, "nz", Y0); fall = h("vergisst") + .18; k = eout((t - nz + .25) / .75, 3); y = lerp(Y0 + 560, Y0 - 105, k) + 9 * sn(t * 2.6) * (t < fall); f = max(0, t - fall); y += 1500 * f * f
            spr(Q, "sp_steigt" if t < fall - .05 else "sp_faellt", 540, y, .54, rot=8 * sn(t * 1.7) if t < fall else 16 * sn(f * 9)); Q.burst(540, Y0 - 160, nz + .12, 44, "confetti", 560, 1.3, 9, g=520)
            P.fixed.word("NEUSEELAND!", 540, 310, 138, nz - .06, b2 - .25, "cream", .025, "pop")
            e = h("eines"); P.fixed.p("checkkarte", 800, 440, .62, b2 + .05, None, rot=5 + 2 * sn(t * 2), inn="drop"); t > e and P.fixed.halo(800, 500, 260, (255, 210, 90), .5 + .25 * sn(t * 9)); [P.fixed.word("?", x, yy, em, e - .05 + .09 * i, None, "rot" if i == 0 else "gold", 0, "pop") for i, (x, yy, em) in enumerate(((300, 420, 330), (150, 560, 120), (470, 330, 130)))]
        oxi()

    # ------------------------------------------------ Tunnel: luftleer, quer durch, Erdkern
    def tunnel(P, t, oxi):
        h = TU; lu, un, qu, km, mi, ker = h("luftleer"), h("und"), h("quer"), h("12'700"), h("mitten"), h("Erdkern")
        Q = P.teil(h.a, un, None, "oben")
        if Q:
            welt(Q, "es", Y0, schild=False); X0, YS = 768, Y0 - 104; Q.p("staubsauger", X0, YS, .86, h.a + .02, inn="drop")
            for i in range(16):      # Luft (kleine Wolken) stroemt aus dem Loch in den Schlauch
                u = (t * 1.5 + i / 16) % 1; w = i * 2.4; s = (1 - u) ** .8; k = 1 - .75 * ss(lu, lu + .5, t); X, Y, z = Q.xy(550 + 190 * s * cs(w), Y0 + 90 + 360 * s * abs(sn(w * .7)) ); t > h.a + .25 and S3.blit(Q.img, prop("wolke")["spr"][0], X, Y, (.05 + .17 * s) * z, 0, .75 * min(1, 6 * u) * min(1, (1 - u) * 5) * k)
            P.fixed.word("LUFTLEER", 540, 262, 170, lu - .1, None, "cream", .03, "pop")
        Q = P.teil(un, None, "unten")
        if Q:
            z_ = ss(mi - .15, ker + .25, t); R = lerp(350, 1150, z_ ** 1.6); y = lerp(800, 730, z_); k = ss(qu - .05, h("Erde") - .05, t); halb(Q, 540, y, R, 0, (-1.04, -1.04 + 2.08 * k), glut=.5 + .35 * z_, breit=.10)
            if 0 < k < 1: p = pkt(540, y, R, -1.04 + 2.08 * k); Q.halo(*p, 170, (255, 220, 120), 1.); funken(Q, *p, -90, 14, 3); Q.p("bohrkopf", p[0], p[1] - 52, .16, None, frame=0, rot=0, sh=0)
            Q.burst(540, y + R, h("Erde"), 34, "spark", 340, .8, 5)
            if h("Erde") < t < mi + .1:      # Lichtkugel saust durch den fertigen Tunnel
                q_ = (t - h("Erde")) / .62; o_ = [pkt(540, y, R, -cs(pi * max(0, q_ - .30 + .03 * i))) for i in range(11)]; a_ = 1 - ss(mi - .2, mi + .1, t); Q.trail(o_, (150, 240, 255), 40, a_); Q.halo(*o_[-1], 120, (255, 246, 190), .95 * a_)
            if t > km - .3 and z_ < .5:
                a = 1 - ss(0, .4, z_); g = eout((t - km + .25) / .5); [linie(Q, [(975, y - q * 14), (975, y + q * (-R * g))], 12, (255, 214, 90), a) for q in (1, -1)]; [linie(Q, [(975 - 30, y + q * (R * g - 34)), (975, y + q * R * g), (975 + 30, y + q * (R * g - 34))], 12, (255, 214, 90), a) for q in (1, -1)]
                n = int(12700 * eout((t - km + .30) / .60, 2.4)); P.fixed.count(f"{n // 1000}'{n % 1000:03d} km" if n >= 1000 else f"{n} km", 540, 310, 158, km - .30, mi - .05, "gold")
            if t > mi: punkt(Q, *pkt(540, y, R, lerp(-.62, .02, ss(mi, ker + .35, t))), .13 + .30 * z_); P.fixed.word("ERDKERN", 540, 320, 180, ker - .2, None, "gold", .03, "pop")
            if t < mi + .1: a = ss(un + .3, un + .6, t); Q.label("Spanien", 700, y - R - 38, 46, (255, 236, 180), un + .4, mi - .3); Q.label("Neuseeland", 730, y + R + 12, 46, (190, 255, 190), h("Erde") - .15, mi - .3)
        oxi()

    # ------------------------------------------------ Ziel: Schweiz -> Pazifik, Spanien -> Neuseeland
    def ziel(P, t, oxi):
        h = ZI; sw, gr, pa = h("Schweiz"), h("am"), h("Pazifiks"); da, sp_, ge, nz, ox = h[1], h("Spanien"), h("Genau"), h("Neuseeland"), h[2]
        Q = P.teil(h.a, gr - .05, None, "oben")
        if Q:
            k = eout((t - h.a) / .7); R = lerp(300, 400, k); lon, lat = 8.2 - 60 * (1 - k), 42; Q.planet("earth", 540, 740, R, lon=lon, lat=lat, sun=(-30, 22), glow=(110, 170, 255)); x, y = ort(8.2, 46.8, 540, 740, R, lon, lat); Q.p("flagge_ch", x + 60, y - 118, .56, sw - .2, inn="drop"); Q.burst(x, y, sw + .1, 16, "spark", 220, .6, 3)
            P.fixed.word("SCHWEIZ", 540, 300, 150, sw - .15, None, "rot", .025, "pop")
        Q = P.teil(gr, da, "unten", "links")
        if Q:
            meer(P, -900, ss(gr - .25, gr, t), .30); y = 1050; X, Y, z = Q.xy(540, y)
            S = np.float32([[-900, 0], [-600, -34], [-220, -20], [-120, -58], [120, -58], [230, -16], [600, -40], [900, 6], [900, 1500], [-900, 1500]]) + [X, Y]; cv2.fillPoly(P.img, [np.int32(S * 16)], (96, 132, 150), cv2.LINE_AA, 4); cv2.fillPoly(P.img, [np.int32((S + [0, 34]) * 16)], (66, 98, 118), cv2.LINE_AA, 4); cv2.ellipse(P.img, (int(X), int(Y - 44)), (150, 34), 0, 0, 360, (28, 26, 40), -1, cv2.LINE_AA)
            [S3.blit(P.img, prop("mondgestein")["spr"][i * 5 % prop("mondgestein")["n"]], X + dx_, Y + dy_, s_, 0, 1, tint=(.62, .60, .52)) for i, (dx_, dy_, s_) in enumerate(((-420, 0, .34), (-350, 26, .18), (330, 4, .24), (440, 10, .40), (-230, 330, .3), (260, 380, .22), (-460, 480, .4), (450, 560, .3), (-60, 520, .2)))]
            for i, (dx_, L_, c_) in enumerate(((-480, 230, (70, 150, 60)), (-440, 170, (60, 120, 40)), (400, 260, (70, 150, 60)), (450, 200, (60, 120, 40)), (490, 280, (80, 170, 80)))): linie(P.fixed, [(540 + dx_ + 26 * sn(j * .7 + t * 1.8 + i) * j / 9, y + 14 - L_ * j / 9) for j in range(10)], 20, c_[::-1])
            e = t - gr - .10; k = back(e / .5, 1.6) if e > 0 else 0; clip = P.img[int(Y - 44):].copy(); spr(Q, "sp_steigt", 540, lerp(y + 240, y - 215, k) + 10 * sn(t * 3), .56, rot=6 * sn(t * 2.2)); P.img[int(Y - 44) + 26:] = clip[26:]
            blasen(Q, 540, y - 260, 14, 560, 150, 15, 2); Q.p("krake", 230, 820 + 16 * sn(t * 2), .62, gr + .05, rot=-8); Q.p("fisch", 860 - 60 * (t - gr), 610 + 12 * sn(t * 3), .36, gr + .1); Q.p("fisch", 950 - 90 * (t - gr), 900, .24, gr + .25, phase=.5); Q.word("!", 330, 560, 170, pa - .25, None, "gold", 0, "pop")
            P.fixed.word("PAZIFIK", 540, 310, 170, pa - .1, None, "eis", .025, "pop")
        Q = P.teil(da, ox - .16, "rechts", "links")
        if Q:
            R = 345; y = 770; w = ss(ge - .1, nz + .1, t); lon0 = lerp(24, 82, w) + 3 * sn(t); lat0 = lerp(24, 14, w); pf = lage(-3.7, 40.4, lon0, lat0); k = ss(ge, nz - .05, t); glas(Q, 540, y, R, lon0, lat0, "hinten"); f = stab(Q, 540, y, R, lon0, lat0, 0, k)
            if 0 < k < 1: Q.halo(*f(k), 130, (255, 240, 170), 1.); punkt(Q, *f(k), .15)
            glas(Q, 540, y, R, lon0, lat0, "vorn", .80); a, b = f(-.16), f(1.16); t > ge - .05 and stab(Q, 540, y, R, lon0, lat0, -.16, 0); k > .98 and stab(Q, 540, y, R, lon0, lat0, 1, 1.16)
            Q.halo(*f(0), 90, (255, 90, 70), .8 * ss(sp_, sp_ + .2, t)); bausteine.tag(Q, "Spanien", f(0)[0] + 10, f(0)[1] - 92, 58, "orange", sp_ - .1); bausteine.tag(Q, "Neuseeland", f(1)[0] - 20, f(1)[1] + 92, 58, "gruen", nz - .05); Q.burst(*f(1), nz, 36, "confetti", 420, 1.1, 6, g=420)
            P.fixed.word("START: SPANIEN", 540, 290, 124, da + .1, ge - .3, "gold", .02, "pop"); P.fixed.word("GENAU GEGENÜBER", 540, 290, 112, ge - .05, None, "cream", .02, "pop")
        Q = P.teil(ox - .16, None, "rechts")
        if Q:
            so = h("Sonnencreme"); Q.halo(720, 800, 520, (255, 190, 90), .45); Q.p("koffer_offen", 740, 940, 1.02, ox - .1, inn="drop"); d = (t - so - .10) / .42
            for i, (nm, x, s, t0) in enumerate((("sonnenbrille", 610, .30, h("pack") + .05), ("badehose", 860, .40, h("mal")), ("sonnencreme", 735, .52, so))):
                e = (t - t0) / .45
                if e > 0: Q.p(nm, x, lerp(330, 830 if nm != "sonnencreme" else 800, min(1, e) ** 2) - (24 * abs(sn((e - 1) * 7)) * math.exp(-(e - 1) * 3) if e > 1 else 0), s, None, rot=(1 - min(1, e)) * 160 + (-12, 10, 6)[i], sh=.3)
            Q.burst(735, 800, so + .45, 24, "star", 380, .9, 4, size=.8); Q.p("sonne_gesicht" if False else "sun_" if False else "sonnenschirm", 940, 560, .5, h("schon"), inn="drop") if False else None
        oxi()

    # ------------------------------------------------ Fall: schneller, Erdmittelpunkt, Flugzeug-Rennen
    def tempo(t): u = cl((t - FA.a) / (FA("28'000") + .15 - FA.a)); return sn(pi / 2 * u)
    WEG = [0.]
    for i in range(1, int(T * 60) + 2): x = i / 60; v = 1.2 + 7.5 * tempo(x) if x < FA[1] else 6.; v = v if x < BR.a else lerp(7., 0., ss(BR("Du") - .3, BR("null") + .15, x)); WEG.append(WEG[-1] + v / 60)
    weg = lambda t: lerp(WEG[int(t * 60)], WEG[int(t * 60) + 1], t * 60 % 1)
    def fall(P, t, oxi):
        h = FA; im, em, ue, k28, b2, dr, fz, ox = h("Im"), h("Erdmittelpunkt"), h("über"), h("28'000"), h[1], h("dreissigmal"), h("Passagierflugzeug"), h[2]
        Q = P.teil(h.a, b2, None, "links")
        if Q:
            k = ss(h.a + .3, im, t); f = mischf("erde", "mantel", ss(.1, .8, k)); f = mischf(f, "kern", ss(im - .2, em + .3, t)); rohr(Q, weg(t), f, 540 + 40 * sn(t * 1.3), 720, .25 * t); strich(P, 26, 1.2 + 1.2 * tempo(t), .25 + .6 * tempo(t), 540, 720)
            Q.halo(540, 720, 520, (255, 236, 170), .8 * ss(em - .2, em + .2, t)); s = lerp(.86, .62, ss(h.a, em, t)); spr(Q, "sp_faellt", 540 + 40 * sn(t * 1.9), 760 + 26 * sn(t * 2.7), s, rot=22 * sn(t * 2.1)); F_ = P.fixed
            n = int(28000 * tempo(t)); F_.count(f"{n // 1000}'{n % 1000:03d} km/h" if n >= 1000 else f"{n} km/h", 540, 300, 146, h("fällst") - .1, None, "gold" if t < em else "blau", maxw=960) if not em - .15 < t < ue - .1 else None; em - .1 < t < ue + .3 and F_.word("ERDMITTELPUNKT", 540, 300, 118, em - .05, ue - .18, "blau", .018, "pop"); t > ue - .1 and F_.label("mehr als", 540, 196, 54, (255, 255, 255), ue - .05)
            Q.burst(540, 740, em, 46, "spark", 620, .9, 8)
        Q = P.teil(b2, ox - .16, "rechts", "links")
        if Q:
            x0, x1 = 130, 950; ya, yb = 530, 830; a0 = dr - .15; u = (t - a0) / .85; uu = cl(u); vor = cl(max(0, u) / 31)
            for y, c in ((ya, (120, 200, 255)), (yb, (255, 176, 60))): linie(Q, [(x0, y + 105), (x1, y + 105)], 12, (30, 26, 66)); linie(Q, [(x0, y + 105), (x1, y + 105)], 6, (150, 150, 210)); [linie(Q, [(x0 + (x1 - x0) * i / 10, y + 88), (x0 + (x1 - x0) * i / 10, y + 118)], 6, (150, 150, 210)) for i in range(11)]; linie(Q, [(x1, y - 90), (x1, y + 122)], 10, (255, 255, 255))
            xs = lerp(x0 + 30, x1, uu); 0 < u < 1.25 and Q.trail([(max(x0, xs - 44 * (12 - i)), yb) for i in range(13)], (90, 190, 255), 50, .9 * (1 - ss(1, 1.25, u))); spr(Q, "sp_faellt", xs - 40 * ss(1, 1.4, u), yb - 6, .34, rot=lerp(72, 0, ss(1.0, 1.3, u)) + 5 * sn(t * 9)); Q.p("flugzeug", x0 + 60 + (x1 - x0) * vor, ya + 10, .50, None, sh=.3, rot=1.5 * sn(t * 3))
            Q.word("900 km/h", 610, ya + 20, 82, b2, None, "blau", 0, "pop"); Q.word("28'000 km/h", 560, yb - 120, 82, b2 + .05, None, "gold", 0, "pop"); P.fixed.word("30x SCHNELLER", 540, 300, 136, dr - .05, None, "cream", .02, "pop"); P.fixed.label("mehr als", 540, 200, 52, (255, 232, 200), dr - .05)
            Q.burst(x1, yb, a0 + .85, 34, "confetti", 420, 1.2, 3, g=420)
        Q = P.teil(ox - .16, None, "rechts")
        if Q:
            f = mischf("mantel", ((104, 176, 60), (200, 240, 120)), .82); rohr(Q, weg(t), f, 600 + 90 * sn(t * 4), 720 + 60 * cs(t * 3.4), 2.4 * sn(t * 1.8)); Q.p("spucktuete", 800, 800, .95, ox + .05, rot=10 * sn(t * 3), inn="drop"); [Q.p("star", 330 + 190 * cs(t * 5 + i * 1.571), 470 + 44 * sn(t * 5 + i * 1.571), .34, ox, sh=0, phase=i * .2) for i in range(4)]
        oxi()

    # ------------------------------------------------ Bremsen: Gummiband, Tacho auf null, oben ankommen, Pizza
    def brems(P, t, oxi):
        h = BR; zu, du, nu, na, obn, piz, so = h("zieht"), h("Du"), h("null"), h("Nach"), h("oben"), h("Pizzalieferung"), h("So")
        Q = P.teil(h.a, du, None, "links")
        if Q:
            R = 385; y = 780; u = lerp(.5, .80, ss(h.a, du + .1, t)); s = fallort(u); halb(Q, 540, y, R, -90); p = pkt(540, y, R, s, -90); c = (540, y); gummi(Q, c, p, 34); punkt(Q, p[0], p[1] - 6, .32, rot=62); enden(Q, y - 215); [Q.pfeil(p[0] + 150 - 40 * i, p[1] - 130 + 260 * i, p[0] - 10 - 40 * i, p[1] - 130 + 260 * i, 20, (120, 110, 255), .9, zu + .1 * i) for i in (0, 1)]
            P.fixed.word("ZURÜCK!", 540, 300, 170, h("zurück") - .12, None, "rot", .03, "pop")
        Q = P.teil(du, na - .05, "rechts", "oben")
        if Q:
            f = mischf("mantel", "ende", ss(du, nu, t)); rohr(Q, weg(t), f, 540, 760, .1 * t, lampen=1.); v = 1 - ss(du - .1, nu + .02, t); spr(Q, "sp_steigt", 540, 880 + 14 * sn(t * 2.3), .74, rot=7 * sn(t * 1.6)); tachometer(Q, 268, 420, .50, v, du - .1); Q.halo(760, 420, 330, (90, 255, 140), .55 * ss(nu - .05, nu + .15, t)); n = int(28000 * v); P.fixed.count(f"{n // 1000}'{n % 1000:03d} km/h" if n >= 1000 else f"{n} km/h", 755, 420, 104 if v > .01 else 150, du, None, "gold" if v > .01 else "gruen", maxw=500);
        Q = P.teil(na - .05, None, "unten")
        if Q:
            welt(Q, "nz", Y0, wolk=True); k = ss(na, obn + .12, t); y = lerp(Y0 + 330, Y0 - 105, k) + 8 * sn(t * 2.4); spr(Q, "sp_steigt", 540, y, .56, rot=5 * sn(t * 1.9)); Q.burst(540, Y0 - 170, h("an"), 60, "confetti", 640, 1.5, 12, g=560); F_ = P.fixed
            F_.p("stoppuhr", 135, 455, .50, na + .05, so + .1, frame=int(38 / 60 * prop("stoppuhr")["n"] * ss(na, h("Minuten"), t))); F_.word("38 MINUTEN", 560, 300, 138, h("38") - .1, so - .1, "gold", .025, "pop")
            if t > so - .1: e = eout((t - so - .15) / .55); X = lerp(1360, 868, e); Q.p("pizzaroller", X, Y0 - 140, .47, None, rot=-7 * sn(min(1, max(0, (t - so - .5) / .3)) * pi), sh=.35); F_.word("WIE EIN PIZZABOTE", 540, 300, 112, piz - .3, None, "cream", .02, "pop"); d = (t - piz - .05) / .5; d > 0 and Q.p("pizza", lerp(870, 700, eout(d)), lerp(Y0 - 330, Y0 - 215, cl(d)) - 90 * sn(pi * cl(d)), .28, None, rot=360 * cl(d), sh=.2)
        oxi()

    # ------------------------------------------------ Rand: still stehen, festhalten
    def rand(P, t, oxi):
        h = RA; tr, am, st_, ha, fe = h("Trick"), h("Am"), h("still"), h("Halt"), h("fest"); Q = P; welt(Q, "nz", Y0 + 60, wolk=True); yR = Y0 + 60; k = ss(ha - .12, ha + .12, t); Q.p("haltestange", 540, yR - 110, .74, h.a + .05, inn="drop", sh=.35)
        y = yR + 26 + 9 * sn(t * 2.2) * (1 - ss(st_, st_ + .2, t)) - 40 * ss(h.a, am, t)
        kl = 1 - ss(h.a + .5, st_ - .05, t)
        if kl > .22: [Q.pfeil(540 + q * 200, y + 90, 540 + q * 200, y + 90 - 250 * kl, 26, (120, 255, 190), .95) for q in (-1, 1)]
        for i in range(9): u = (t * .55 + i / 9) % 1; Q.halo(420 + 240 * ((i * .618) % 1) + 24 * sn(t * 2 + i), yR + 330 - 420 * u, 13, (255, 236, 170), .9 * sn(pi * u))
        if k < .5: spr(Q, "sp_steigt", 540, y, .56)
        else: spr(Q, "sp_haengt", 540, yR - 62 - 14 * math.exp(-(t - ha) * 6) * sn((t - ha) * 20), .54, rot=3 * sn(t * 2.4)); Q.burst(540, yR - 215, ha, 30, "spark", 360, .7, 3)
        F_ = P.fixed; F_.word("DER TRICK", 540, 310, 145, tr - .1, am - .05, "cream", .025, "pop"); a = ss(st_ - .15, st_ + .1, t) * (1 - ss(ha - .15, ha + .05, t))
        if a > 0: F_.word("0 km/h", 540, 325, 165, st_ - .12, ha - .15, "gruen", 0, "pop"); [linie(Q, [(540 + q * 190, y - 110), (540 + q * 190, y + 110)], 14, (190, 255, 210), a) for q in (-1, 1)]
        F_.word("HALT DICH FEST!", 540, 330, 104, ha - .05, None, "gold", .02, "pop"); oxi()

    # ------------------------------------------------ Pendel
    def pendel(P, t, oxi):
        h = PE; zu, un, hi, pe, im, ox = h("zurück"), h("Und"), h("Hin"), h("Pendel"), h("immer"), h[1]
        Q = P.teil(h.a, un - .05, None, "oben")
        if Q:
            f = max(0, t - h("Sonst") - .15); q = ss(zu - .1, un, t) * 240; Q.cam = (Q.cam[0], Q.cam[1] + q) + tuple(Q.cam[2:]); welt(Q, "nz", Y0 + 60); Q.p("haltestange", 540, Y0 - 50, .74, sh=.35); spr(Q, "sp_faellt" if f else "sp_haengt", 540, Y0 - 2 + 900 * f * f * (f > 0), .54, rot=26 * sn(f * 7)); P.fixed.word("AUSGERUTSCHT!", 540, 300, 128, h("Sonst") + .1, None, "rot", .018, "pop")
        Q = P.teil(un - .05, h("her") + .28, "unten", "links")
        if Q:
            R = 385; y = 780; u = (t - un + .1) / .62; s = fallort(u); halb(Q, 540, y, R, -90); Q.trail([pkt(540, y, R, fallort(u - .3 + .03 * i), -90) for i in range(11)], (255, 220, 120), 34); punkt(Q, *pkt(540, y, R, s, -90), .24, rot=70 * (1 if sn(pi * u) > 0 else -1)); enden(Q, y - 215); n = 2 + int(max(0, u)); P.fixed.count(f"{n}. Runde", 540, 300, 158, un - .1, None, "gold")
        Q = P.teil(h("her") + .28, ox - .02, "rechts", "links")
        if Q:
            alt = t > im - .3; s = .88; Q.halo(540, 760, 620, (255, 170, 90), .40); Q.p("standuhr", 540, 862, s, None, sh=.35); a = 17 * sn((t - pe) * 2 * pi / 1.15); px, py = 540, 862 - .78 * 232 * s + 10; L = 150; w = math.radians(a); f = lambda u, v: (px + v * sn(w) + u * cs(w), py + v * cs(w) - u * sn(w)); X, Y, z = Q.xy(px, py)
            for th, c in ((22, (110, 60, 10)), (14, (255, 200, 70))): linie(Q, [f(0, 0), f(0, L)], th, c); linie(Q, [f(-112, L), f(112, L)], th + 8, c)
            cv2.circle(P.img, (int(X), int(Y)), 19, (70, 190, 255), -1, cv2.LINE_AA); s_ = .44; b = f(0, L + 282 * s_); spr(Q, "sp_haengt_bart" if alt else "sp_haengt", b[0], b[1], s_ * (1100 / 900 if alt else 1), rot=-a, sh=.3); alt and Q.burst(b[0], b[1], im - .3, 18, "star", 420, .7, 5, size=.6); F_ = P.fixed; F_.word("WIE EIN PENDEL", 540, 262, 112, pe - .5, im - .55, "cream", .015, "pop"); F_.word("FÜR IMMER", 540, 262, 150, im - .32, None, "gold", .025, "pop")
        Q = P.teil(ox - .02, None, "rechts")
        if Q:
            r_ = sn((t - ox) * 3.6); rohr(Q, weg(20) + 3.2 * r_, mischf("fels", "mantel", .35 + .3 * r_), 540, 720, .4 * r_); dr = h("aussteigen"); hits = [ox + .75, ox + 1.05, dr + .15, dr + .45, dr + .75]; e = min([t - q for q in hits if t >= q] + [9]); Q.p("stopknopf", 790, 720, 1.0 - .06 * math.exp(-e * 9), ox + .02, inn="drop", frame=int(cl(e / .3) * 19) if e < .3 else 0); [Q.burst(790, 700, q, 12, "spark", 330, .5, i, col=((80, 80, 255), (120, 200, 255))) for i, q in enumerate(hits)]
        oxi()

    # ------------------------------------------------ Realitaet: 12 km und 5000 Grad
    def real(P, t, oxi):
        h = RE; bo, ni, ti, lo, z12, tf, b2, gr, he = h("Bohren"), h("nicht"), h("tiefste"), h("Welt"), h("12"), h("tief", 2), h[1], h("5000"), h("heiss")
        Q = P.teil(h.a, h("Das"), None, "links")
        if Q:
            x = 5 * sn(t * 47) * (t < ni); Q.halo(540, 700, 620, (255, 160, 90), .35); Q.p("boden_wueste", 540, 1130, 1.55, sh=0); Q.p("bohrturm", 540 + x, 1085, .78, h.a + .02, anchor="foot", inn="drop"); Q.p("ingenieur_sad" if t > ni - .1 else "ingenieur_point", 850, 1085, .74, h.a + .2, anchor="foot", flip=True); [Q.halo(540 + 80 * sn(i * 2.3) * u, 1050 - 90 * u, 90 * (.5 + u), (220, 170, 120), .4 * (1 - u)) for i in range(7) for u in [(t * 1.3 + i / 7) % 1]]; P.fixed.stempel("GEHT NICHT!", 540, 560, h("so") - .02)
        Q = P.teil(h("Das"), b2 - .05, "rechts", "oben")
        if Q:
            R = 330; y = 830; halb(Q, 470, y, R, 0, (-1.0, -.975), glut=.4 + .15 * sn(t * 5), breit=.02); k = back((t - ti + .05) / .45, 1.3) if t > ti - .05 else 0; lx, ly, lr = 720, 560, 235 * k      # Lupe: 60 km Ausschnitt, 12 km Loch im gleichen Massstab
            if lr > 20:
                X, Y, z = Q.xy(lx, ly); r = int(lr * z); alt = P.img.copy(); hz = Y - r * .42; km = r * 2 / 40.; cv2.circle(P.img, (int(X), int(Y)), r, (226, 176, 110), -1, cv2.LINE_AA); g = np.linspace(0, 1, 40)
                for j, (d0, d1, c) in enumerate(((0, 1.2, (70, 170, 90)), (1.2, 12, (62, 96, 160)), (12, 40, (44, 62, 128)))): cv2.rectangle(P.img, (int(X - r), int(hz + d0 * km)), (int(X + r), int(hz + d1 * km)), c, -1)
                tiefe = 12 * cl((t - ti - .25) / (z12 - ti - .15)) if t > ti + .25 else 0; bz = hz + tiefe * km; cv2.rectangle(P.img, (int(X - 13), int(hz)), (int(X + 13), int(hz + tiefe * km)), (30, 16, 24), -1); m = np.zeros(P.img.shape[:2], np.uint8); cv2.circle(m, (int(X), int(Y)), r, 255, -1, cv2.LINE_AA); mm = m[..., None].astype(np.float32) / 255; P.img[:] = (P.img * mm + alt * (1 - mm)).astype(np.uint8)
                t < z12 + .1 and tiefe > 0 and (halo_(P, X, bz, 60, .9), funken(Q, lx, ly - lr * .42 + tiefe * km / z, -90, 16, 4, .5)); Q.p("bohrturm", lx + 3 * sn(t * 50) * (0 < tiefe < 12), ly - lr * .42 + 4, .115 * k, None, anchor="foot", sh=0); cv2.circle(P.img, (int(X), int(Y)), r, (60, 34, 40), 26, cv2.LINE_AA); cv2.circle(P.img, (int(X), int(Y)), r, (250, 240, 236), 14, cv2.LINE_AA); linie(Q, [(470, y - R), (lx - lr * .86, ly + lr * .62)], 7, (255, 255, 255), .8)
                if t > z12 - .2: linie(Q, [(lx + 46, ly - lr * .42), (lx + 46, ly - lr * .42 + 12 * km / z)], 8, (255, 214, 90)); Q.word("12 km", lx - 112, ly - lr * .42 + 6 * km / z + 10, 62, z12 - .1, None, "gold", 0, "pop")
            P.fixed.word("TIEFSTES LOCH", 540, 285, 104, ti - .05, None, "gold", .02, "pop"); bausteine.tag(Q, "von 12'700 km", 590, y + R * .50, 58, "dunkel", z12 + .3)
        Q = P.teil(b2 - .05, None, "unten")
        if Q:
            R = 1500; yc = 1080; halb(Q, 540, yc, R, 0, (-1.0, -.20), glut=.35, breit=.17); k = ss(gr - .8, he + .45, t); y = lerp(150, 628, eout((t - b2 + .1) / .75, 2)); k < .45 and linie(Q, [(540, -900), (540, y - 190)], 74, (104, 114, 140)); k < .45 and linie(Q, [(524, -900), (524, y - 190)], 14, (190, 200, 222)); Q.halo(540, 790, 330, (255, 220, 120), .5 + .1 * sn(t * 5)); Q.p("bohrkopf", 540, y, .60, None, frame=int(27 * k) // 2 * 2, sh=.3); P.extrem("hitze", .45)
            if k > .4: [Q.halo(540 + 170 * sn(i * 2.4) * u, 780 - 150 * u, 60 * (.6 + u), (255, 236, 190), .5 * (1 - u)) for i in range(8) for u in [(t * 1.2 + i / 8) % 1]]
            n = int(5000 * eout((t - gr + .55) / .6, 2)); P.fixed.count(f"{n} °C", 540, 300, 190, gr - .5, None, "cream"); bausteine.tag(Q, "ERDKERN", 540, 1030, 76, "dunkel", b2 + .25); P.fixed.label("über", 540, 180, 54, (255, 255, 255), gr - .45)
        oxi()

    # ------------------------------------------------ Drehung: die Wand kommt
    def dreh(P, t, oxi):
        h = DR; er, dt, wu, stg, wa, sm = h("Erde"), h("dreht"), h("würdest"), h("ständig"), h("Wand"), h("schrammen")
        Q = P.teil(h.a, wu - .02, None, "unten")
        if Q:
            R = 350; y = 760; w = -48 * (t - h.a) - 30 * ein((t - h.a) / 1.8, 2); halb(Q, 540, y, R, w)
            for q in (0, 1): A = [(540 + 432 * cs(b), y + 432 * sn(b)) for b in np.linspace(-.35 + q * pi, -1.5 + q * pi, 20)]; k = ss(er - .5, er, t); A = A[:max(2, int(20 * k))]; linie(Q, A, 24, (30, 40, 90)); linie(Q, A, 15, (110, 220, 255)); d = math.atan2(A[-1][1] - A[-2][1], A[-1][0] - A[-2][0]); linie(Q, [(A[-1][0] - 50 * cs(d + s * .6), A[-1][1] - 50 * sn(d + s * .6)) if s else A[-1] for s in (-1, 0, 1)], 15, (110, 220, 255))
            p = pkt(540, y, R, lerp(-.8, -.35, ss(h.a, wu, t)), w); punkt(Q, *p, .22, rot=w); P.fixed.word("SIE DREHT SICH", 540, 280, 122, dt - .35, None, "eis", .018, "pop")
        Q = P.teil(wu - .02, None, "oben")
        if Q:
            g = 2100 * (t - wu); wk = ss(wu - .1, stg + .05, t); xl, xr = 560 - 90 - 300 * 1 + 60 * (1 - wk), 850 + 60 * (1 - wk) - 20; hit = [stg, h("gegen"), wa, sm + .1]; e = min([t - q for q in hit if t >= q] + [9]); st_ = 26 * math.exp(-e * 8) * sn(e * 50); schacht(Q, g, xl + st_, xr + st_); x = lerp(480, xr - 100, wk) - 46 * abs(sn((t - stg) * 7)) * (t > stg) * .6 + st_; y = 700 + 20 * sn(t * 5)
            if t > stg - .03: funken(Q, xr - 20, y - 60, -112, 44, 2, 1.9); funken(Q, xr - 24, y + 150, -112, 26, 5, 1.4); Q.halo(xr - 30, y - 30, 230, (255, 190, 80), .7)
            spr(Q, "sp_faellt", x, y, .80, rot=16 + 10 * sn(t * 14) * (t > stg)); [linie(Q, [(xl + 60 + i * 74, 260 + (i * 337 - t * 1900) % 900), (xl + 60 + i * 74, 260 + (i * 337 - t * 1900) % 900 + 120)], 6, (255, 230, 200), .35) for i in range(5)]
            F_ = P.fixed; [F_.word(w_, x_, y_, em, q, q + .45 if q < hit[1] else None, c, 0, "pop") for w_, x_, y_, em, q, c in (("AUA!", 330, 330, 190, hit[0], "gold"), ("RUMMS!", 420, 330, 190, hit[2] - .02, "rot"))]; F_.word("KRRRTZ!", 420, 300, 150, hit[3] + .16, None, "rot", 0, "pop") if False else None; [Q.burst(xr - 10, y - 120, q, 9, "star", 260, .55, i, size=.65) for i, q in enumerate(hit)]
        oxi()

    # ------------------------------------------------ Ende: Flugzeug, ganzer Tag, doch lieber springen
    def ende(P, t, oxi):
        h = EN; fz, b1, me, ta, ox = h("Flugzeug"), h("Und"), h("mehr"), h("Tag"), h[1]
        Q = P.teil(h.a, b1 - .05, None, "links")
        if Q:
            R = 315; y = 850; u = ss(h.a, b1 + .3, t); lon0 = lerp(20, 95, u); lat0 = 12; Q.planet("earth", 540, y, R, lon=lon0, lat=lat0, sun=(-30, 22), glow=(110, 170, 255)); w = lerp(-1.15, 1.0, u); f = lambda b: (540 + (R + 62) * sn(b), y - (R + 62) * cs(b)); Q.trail([f(-1.15 + (w + 1.15) * i / 24) for i in range(25)], (255, 230, 150), 14); p = f(w); bausteine.tag(Q, "Spanien", f(-1.15)[0] - 5, f(-1.15)[1] - 10, 46, "orange", h.a + .1); bausteine.tag(Q, "Neuseeland", f(1.15)[0] - 10, f(1.15)[1] - 10, 46, "gruen", h.a + .25); Q.p("flugzeug", p[0], p[1] - 20, .62, None, rot=math.degrees(w), sh=.3); P.fixed.word("FLUGZEUG", 540, 270, 165, fz - .1, None, "cream", .025, "pop")
        Q = P.teil(b1 - .05, ox - .16, "rechts", "oben")
        if Q:
            tag = (t - b1) / (ta - b1 + .05); k = cl(tag)
            def aussen(P): 
                b = 2 * pi * k * 1.0 - .4; hell = .5 + .5 * cs(b); r = P.img; r[:] = (np.float32(r) * (.25 + .75 * hell)).astype(np.uint8); P.p("sonnenschalter" if False else "wolke", 760 + 90 * sn(t), 760, .3, sh=0, a=.7); hell > .28 and P.sonne(790 + 210 * sn(b), 700 - 190 * cs(b), 58, a=ss(.28, .5, hell)); hell < .5 and P.planet("moon", 790 - 210 * sn(b), 700 + 190 * cs(b), 48, a=1 - ss(.3, .5, hell))
            X, Y, z = Q.xy(0, 0); kabine(Q); fenster(Q, 800, 640, 330, 430, "hell", aussen); Q.p("sp_schlaeft", 340, 800, .82, None, sh=.4); zzz(Q, 470, 590, b1 + .1)
            n = int(round(24 * ss(b1 + .1, ta - .25, t))); P.fixed.count(f"{n} Stunden" if t < ta - .15 else "über 24 h", 540, 270, 150, b1 + .1, None, "gold")
        Q = P.teil(ox - .16, None, "unten")
        if Q:
            welt(Q, "es", Y0); Q.halo(540, Y0 + 520, 420, (255, 130, 40), .55 + .1 * sn(t * 6)); P.fixed.word("SPRING!", 620, 236, 158, T - .75, None, "gold", .02, "pop"); spr(Q, "springer_cheer", 250, Y0 - 222, .90) if t > EN("lieber") + .1 else None
        oxi()

    OE = EN.ende(1)
    return dict(
        mood="playful", counter=None, theme=dict(hook="hell", tunnel="dusk", ziel="cold", fall="dusk", brems="deep", rand="hell", pendel="gold", real="dusk", dreh="space", ende="cold"), trans=dict(tunnel="right", ziel="left", fall="up", brems="left", rand="left", pendel="right", real="left", dreh="up", ende="left"),
        scenes=dict(hook=hook, tunnel=tunnel, ziel=ziel, fall=fall, brems=brems, rand=rand, pendel=pendel, real=real, dreh=dreh, ende=ende),
        cam=[(0, (0, 0, 1.0)), (RA.a + .1, (0, 20, 1.17), 2.6), (PE.a - .03, (0, 0, 1.0), .03), (RE("Das") + .05, (70, -75, 1.16), 1.9), (RE[1] - .42, (0, 0, 1.0), .34)], shake=[(.95, 10), (HK("vergisst") + .2, 14), (TU("Erde"), 12), (RE("so"), 16), (RA("Halt"), 12), (DR("ständig"), 14), (DR("gegen"), 14), (DR("Wand"), 22), (DR("schrammen") + .1, 20)], rumble=[(FA.a + .4, FA[1] - .2, 5)], blur=[(HK("Loch"), HK("Loch") + .5)], warp=[], flash=[(FA("Erdmittelpunkt") + .02, .16)],
        oxi=oxi_plan(V, [(0, (960, Y0 - 4, .30), "cheer" if False else "up", "joy", dict(zu=(400, 500))), (HK("38") - .1, "rechts", "point", "wow", dict(zu=(540, 760))), (HK("Neuseeland"), (300, Y0 - 2, .30), "shock", "wow", dict(zu=(540, 600), huepf=True)), (HK("eines"), None, "think", "think", dict(zu=(800, 480))),
                         (TU.a, (240, Y0 - 2, .30), "point", "happy", dict(zu=(560, 760))), (TU("und"), "klein_links", "side", "wow", dict(zu=(540, 700))), (TU("mitten"), None, "shock", "wow", dict(zu=(540, 760))),
                         (ZI.a, "klein_rechts", "wave", "happy", dict(zu=(540, 700))), (ZI("am"), (930, 1120, .44), "shock", "wow", dict(zu=(300, 800))), (ZI[1], "klein_links", "point", "think", dict(zu=(540, 700))),
                         (FA.a, (180, 1130, .44), "fly", "wow", dict(zu=(540, 740))), (FA[1], (140, 1180, .31), "point", "joy", dict(zu=(600, 800))),
                         (FA[2] - .28, "gross_links", "sad", "meh", dict(zu=(700, 800))), (PE[1] - .28, "gross_links", "sideL" if False else "shock", "wow", dict(zu=(790, 720), huepf=True)), (PE("will"), None, "point", "wow", dict(zu=(790, 720), huepf=True)),
                         (BR.a, "klein_links", "shock", "wow", dict(zu=(700, 700))), (BR("Du"), (170, 1150, .42), "think", "happy", dict(zu=(540, 500))), (BR("Nach") - .05, (320, Y0 - 2, .30), "wave", "joy", dict(zu=(540, 600))), (BR("So"), None, "up", "love", dict(zu=(800, 500), huepf=True)),
                         (RA.a, (240, Y0 + 58, .32), "point", "think", dict(zu=(540, 700))), (RA("Halt"), None, "shock", "wow", dict(zu=(540, 800), huepf=True)),
                         (PE.a + .02, None, "shock", "sad", dict(zu=(540, 900))), (PE("Und"), "klein_links", "side", "wow", dict(zu=(700, 700))), (PE("her") + .3, "klein_links", "think", "meh", dict(zu=(540, 700))),
                         (RE.a + .02, "klein_links", "think", "think", dict(zu=(540, 700))), (RE("Das"), "klein_links", "point", "wow", dict(zu=(700, 560))), (RE[1], "links", "shock", "sad", dict(zu=(540, 640))),
                         (DR.a, "klein_rechts", "side", "wow", dict(zu=(540, 700))), (DR("würdest"), "klein_links", "shock", "sad", dict(zu=(760, 700))),
                         (EN.a, "klein_links", "point", "happy", dict(zu=(700, 600))), (EN("Und"), "klein_rechts", "hips", "meh", dict(zu=(340, 700))),
                         (EN[1], (290, Y0 + 20, .62), "talk", "joy", dict(zu=(540, 760), huepf=True)), (OE + .02, (540, Y0 - 170, .50), "up", "joy", dict(zu=(540, 900))), (OE + .42, (540, Y0 + 1250, .46), "up", "wow", dict(zu=(540, 1100)))],
                     hops=[], spins=[]),
        sfx=ton("tunnel-erde-3d", dazu=[(.30, "whoosh", .32), (.95, "whoosh", .34)]))
V_NAME = "tunnel-erde-3d"
