"""mars-sonnenuntergang: «Unglaublich, aber wahr» im 3D-Look (24.12.2026). Warum die Sonne auf dem Mars blau untergeht.
Zum Wiederverwenden: abend(P, e) gerechneter Marshimmel fuer jede Sonnenhoehe e in Grad (Tag, Daemmerung, Nacht), mit Duenen, Sonne, blauem Schein und Sternen;
abend(..., pal="erde") derselbe Himmel fuer die Erde (Meer) · guck() Bildfenster mit eigenem Himmel · wand() Gegenueberstellung bei der Polizei · faecher() Lichtstrahlen, die gestreut werden · staub() treibende Koernchen."""
import math, cv2, numpy as np, bausteine, ablaeufe
import stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop
sn, cs, pi = math.sin, math.cos, math.pi
S3.THEMES.update(m_tag=((150, 104, 66), (214, 160, 106), (232, 184, 130), (150, 100, 66), (232, 180, 126)), m_abend=((70, 50, 48), (150, 104, 80), (110, 150, 200), (96, 66, 56), (150, 150, 180)), m_nacht=((10, 9, 22), (30, 26, 46), (60, 60, 100), (30, 26, 46), (70, 70, 110)),
                 m_wache=((26, 30, 52), (64, 74, 112), (96, 108, 150), (40, 46, 76), (110, 120, 160)), m_rost=((70, 26, 18), (170, 74, 44), (206, 100, 60), (110, 44, 30), (210, 110, 70)), m_licht=((14, 14, 34), (40, 40, 78), (70, 70, 120), (28, 28, 58), (90, 90, 140)), m_kalt=((12, 26, 58), (40, 92, 150), (90, 150, 206), (24, 56, 104), (110, 170, 220)), m_erdrot=((60, 34, 70), (230, 120, 80), (250, 160, 100), (130, 60, 80), (250, 160, 110)))
_c = {}
E_ = (-20, -13, -7, 0, 6, 20)
PAL = dict(mars=dict(zen=((8, 7, 17), (17, 14, 26), (44, 35, 42), (94, 68, 58), (138, 97, 68), (178, 130, 86)), hor=((14, 12, 22), (36, 29, 40), (92, 69, 68), (166, 118, 90), (206, 152, 106), (228, 182, 126)), glow=((70, 110, 170), (76, 124, 190), (84, 146, 220), (98, 168, 240), (120, 180, 236), (214, 206, 196)), amp=(0, .20, .58, 1., .80, .34)),
           erde=dict(zen=((6, 8, 26), (12, 16, 48), (36, 44, 98), (74, 78, 140), (70, 120, 200), (44, 110, 214)), hor=((12, 14, 36), (60, 44, 74), (190, 96, 82), (255, 146, 78), (250, 196, 130), (156, 206, 248)), glow=((120, 40, 40), (190, 60, 50), (240, 84, 44), (255, 104, 40), (255, 180, 90), (255, 250, 236)), amp=(0, .3, .7, 1., .8, .40)))
_yy, _xx = np.mgrid[0:240, 0:135].astype(np.float32); _yy = _yy * 8 + 4; _xx = _xx * 8 + 4
_korn = np.random.default_rng(1).integers(0, 4, (1920, 1080, 1), np.uint8).repeat(3, 2)
def _t(tab, e): return np.array([np.interp(e, E_, [q[j] for q in tab]) for j in range(3)], np.float32)
def himmelbild(e, sx, sy, hor, glow=1., rein=0., pal="mars", gr=1.):
    """240x135 RGB-Himmel. e = Sonnenhoehe in Grad, glow = Staerke des Scheins, rein = 1: kein Staub in der Luft (sehr dunkel)"""
    q = PAL[pal]; z, h = _t(q["zen"], e), _t(q["hor"], e); g = np.clip(_yy / hor, 0, 1)[..., None] ** 1.5; B = z * (1 - g) + h * g; A = float(np.interp(e, E_, q["amp"])) * glow; f = 1 + max(0, -e) * .07
    d = np.hypot((_xx - sx) / f, (_yy - min(sy, hor + 10)) * (1 + max(0, -e) * .03)) / gr; k = (A * (.80 * np.exp(-(d / 250) ** 1.35) + .34 * np.exp(-(d / 520) ** 1.6)))[..., None]; k = np.clip(k, 0, .97); B = B * (1 - k) + _t(q["glow"], e) * k
    if e > -1.5: B += (np.array((215, 236, 255) if pal == "mars" else (255, 226, 150), np.float32) * (np.exp(-(d / 58) ** 1.2) * .85 * cl((e + 1.5) / 1.5))[..., None])
    if rein > 0: B = B * (1 - rein) + (np.array((9, 13, 34), np.float32) * (1 - g) + np.array((24, 34, 70), np.float32) * g + np.array((255, 250, 240), np.float32) * (np.exp(-(d / 46) ** 1.5) * .8)[..., None]) * rein
    return np.clip(B, 0, 255)
def legen(P, B, hor, u=1.):
    """Himmel an seinen Platz legen; faehrt mit dem Abschnitt (Q) mit"""
    im = cv2.add(cv2.resize(B[..., ::-1].astype(np.uint8), (1080, 1920), interpolation=cv2.INTER_CUBIC), _korn); X, Y, _ = P.fixed.xy(540, 760); cx, cy = P.cam[0], P.cam[1]; dx = int(round(-cx)) if abs(cx) > 60 else 0; dy = int(round(-cy)) if abs(cy) > 200 else 0; H, W = P.img.shape[:2]; x0, x1, y0, y1 = max(0, dx), min(W, W + dx), max(0, dy), min(H, H + dy)
    if x1 <= x0 or y1 <= y0: return
    s = im[y0 - dy:y1 - dy, x0 - dx:x1 - dx]; P.img[y0:y1, x0:x1] = s if u >= 1 else cv2.addWeighted(s, u, P.img[y0:y1, x0:x1], 1 - u, 0)
KANTE = 92     # so hoch steht der Kraterrand ueber dem Horizont der Ebene
def bt(e, a=0.):     # Faerbung (BGR) fuer Dinge am Boden; a = heller
    r = _t(((.21, .20, .30), (.27, .25, .37), (.38, .35, .47), (.66, .60, .68), (.95, .90, .90), (1.14, 1.10, 1.06)), e); r = r + (1.02 - r) * a; return tuple(float(v) for v in r[::-1])
def tp(P, name, x, y, s, tint=(1, 1, 1), frame=None, foot=False, rot=0., a=1., sh=.35, flip=False):
    q = prop(name); sp = q["spr"][int(P.t * 30) % q["n"] if frame is None else int(frame) % q["n"]]; X, Y, z = P.xy(x, y); ay = sp.h * .985 if foot else None
    if sh: S_ = sp.shadow(); S3.blit(P.img, S_, X + 16 * s * z, Y + 26 * s * z, s * z * 4, rot, sh * a, None, None if ay is None else (ay + 60) / 4)
    S3.blit(P.img, sp, X, Y, s * z, rot, a, None, ay, -1 if flip else 1, tint=tint)
def funkel(P, x, y, r, a=1., col=(214, 232, 255), k=1.):
    """heller Punkt mit Lichtkreuz"""
    P.halo(x, y, r * 7, col, .55 * a); P.halo(x, y, r * 2.6, (255, 255, 255), a); X, Y, z = P.xy(x, y); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(r * .55 * z * 16), (255, 255, 255), -1, cv2.LINE_AA, 4); L = r * 6 * k
    for dx, dy in ((1, 0), (0, 1)): [P.trail([(x + q * dx * L * (1 - i / 5), y + q * dy * L * (1 - i / 5)) for i in range(6)], (255, 236, 214), max(2, r * .22), .7 * a) for q in (-1, 1)]
_st = np.random.default_rng(7).uniform(0, 1, (150, 4))
def abend(P, e, sx=540, hor=900, K=26., glow=1., rein=0., sterne=0., boden=True, sonne=True, gr=1., pal="mars", ring=0., u=1.):
    """ganze Landschaft: Himmel, Sonne (echte Hoehe e), Sterne, Duenen (Mars) oder Meer (Erde). hor = Bildhoehe des Horizonts. Gibt die Hoehe der Sonne im Bild zurueck"""
    R = 27 if pal == "mars" else 40; sk = hor - (KANTE if pal == "mars" else 0); sy = sk - e * K; F = P; dx = -P.cam[0]; alt_ = P.img.copy() if abs(dx) > 60 else None; legen(P, himmelbild(e, sx, sy, sk, glow, rein, pal, gr), sk, u)
    if sterne > .02:
        for x, y, q, w in _st:
            X, Y, z = F.xy(x * 1080, y * (hor - 30)); f = sterne * (.35 + .65 * q) * (.62 + .38 * sn(P.t * (3 + 4 * w) + w * 40)) * ss(0, 160, hor - Y); v = tuple(float(c * f) for c in ((255, 236, 220), (220, 235, 255))[int(w * 9) % 2]); xi, yi, r = int(X), int(Y), 1.2 + 2.0 * q * q
            if 6 < xi < 1074 and 6 < yi < 1900: s_ = P.img[yi - 5:yi + 6, xi - 5:xi + 6]; m = np.zeros_like(s_); cv2.circle(m, (int((X - xi + 5) * 16), int((Y - yi + 5) * 16)), int(r * 16), v, -1, cv2.LINE_AA, 4); s_[:] = cv2.add(s_, m)
    if sonne and e > -2.2: X, Y, z = P.xy(sx, sy); c = (255, 250, 240) if pal == "mars" else (150, 226, 255); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(R * z * 16), c, -1, cv2.LINE_AA, 4)
    if ring > .02: X, Y, z = P.xy(sx, sy); q = P.img.copy(); [cv2.ellipse(q, (int(X * 16), int(Y * 16)), (int((R * 1.52 + 5) * z * 16),) * 2, 0, i * 30 + P.t * 20, i * 30 + 18 + P.t * 20, (40, 140, 255), 8, cv2.LINE_AA, 4) for i in range(12)]; cv2.addWeighted(q, ring, P.img, 1 - ring, 0, P.img)
    if pal == "mars":
        tp(P, "marsduene", 540, hor + 485, 1.08, tuple(v * (1 - .45 * rein) for v in bt(e)), sh=0); G = float(np.interp(e, E_, PAL["mars"]["amp"])) * glow * (1 - rein); X, Y, z = P.xy(sx, hor)
        _dunst(P, hor, _t(PAL["mars"]["hor"], e) * (1 - rein * .7), .42 if e > -10 else .25)
        if e < 9: _boden_schein(P, sx, hor, _t(PAL["mars"]["glow"], e), .34 * G)
    else:
        tp(P, "meerboden", 540, hor + 415, 1.12, tuple(v * w for v, w in zip(bt(e, .15), (.86, .80, 1.15))) if e < 9 else (1, 1, 1), sh=0); e < 9 and _glitzer(P, sx, hor, 1.)
    if alt_ is not None: d = int(round(dx)); W = P.img.shape[1]; s_ = slice(0, min(W, max(0, d))) if d > 0 else slice(max(0, W + d), W); P.img[:, s_] = alt_[:, s_]     # beim Hereinfahren nichts ausserhalb des Abschnitts
    return sy
def _dunst(P, hor, col, a, h=190):
    X, Y, z = P.xy(540, hor); y0 = int(Y) - 130; H, W = P.img.shape[:2]; a0, b0 = max(0, y0), min(H, y0 + 130 + h); dx = -P.cam[0]
    if b0 <= a0 or abs(dx) > 1000: return
    x0, x1 = (max(0, int(dx)), min(W, W + int(dx))) if abs(dx) > 60 else (0, W); y = np.arange(a0, b0) - y0; g = (np.where(y < 130, np.clip(y / 130, 0, 1) ** 2, np.clip(1 - (y - 130) / h, 0, 1) ** 1.6) * a)[:, None, None].astype(np.float32); s = P.img[a0:b0, x0:x1]; s[:] = (s * (1 - g) + col[::-1].astype(np.float32) * g).astype(np.uint8)
def _boden_schein(P, sx, hor, col, a):
    if a < .02: return
    if "bs" not in _c: yy, xx = np.mgrid[0:128, 0:256].astype(np.float32); v = np.exp(-((xx - 128) / (26 + yy * .55)) ** 2) * np.clip(1 - yy / 127, 0, 1) ** 1.4 * np.clip(yy / 10, 0, 1) * np.clip((128 - abs(xx - 128)) / 20, 0, 1) * 255; _c["bs"] = S3.Spr(np.dstack([v, v, v, np.zeros_like(v)]).astype(np.uint8), True)
    X, Y, z = P.xy(sx, hor - 6); S3.blit(P.img, _c["bs"], X, Y, 5.2 * z, 0, a, 128, 0, tint=tuple(float(c / 255) for c in col[::-1]), add=1)
def _glitzer(P, sx, hor, a):     # Sonnenstrasse auf dem Meer
    r = np.random.default_rng(3)
    for i in range(70): v = r.random() ** 1.5; y = hor + 12 + 560 * v; w = (18 + 150 * v) * r.uniform(.4, 1); x = sx + r.uniform(-1, 1) * (30 + 150 * v) + 14 * sn(P.t * 2 + i); f = .5 + .5 * sn(P.t * (3 + 3 * r.random()) + i * 1.7); X, Y, z = P.xy(x, y); f > .25 and cv2.ellipse(P.img, (int(X * 8), int(Y * 8)), (int(w * f * 8 * .6), int((2 + 6 * v) * 8 * f)), 0, 0, 360, (96, 170, 255), -1, cv2.LINE_AA, 3)
def nachhall(P):
    """alter Untertitel blendet kurz aus, statt mit einem Schlag zu verschwinden (heller Hintergrund)"""
    for c in P.st.cap:
        e = (P.t - c["t1"]) / .16
        if 0 <= e < 1: sp = P.st.cap_img(c, len(c["w"]) - 1); S3.blit(P.img, sp, 540, 1165 + sp.h / 2, 1., 0, 1 - e)
def schnuppe(P, t0, x, y, dx=330, dy=120):
    """Sternschnuppe"""
    u = (P.t - t0) / .55
    if 0 < u < 1: P.trail([(x + dx * max(0, u - .30 * (1 - i / 7)), y + dy * max(0, u - .30 * (1 - i / 7))) for i in range(8)], (255, 240, 220), 9, sn(pi * u))
def ruhig(P, k=.62, a=1140):
    """unter dem Untertitel sanft dunkler"""
    H = P.img.shape[0]; g = 1 - (1 - k) * np.clip((np.arange(a, H) - a) / 260, 0, 1)[:, None, None]; g = (g * 255).astype(np.uint8).repeat(3, 2); z = P.img[a:H]; z[:] = cv2.multiply(z, np.broadcast_to(g, z.shape), scale=1 / 255); nachhall(P)
def staub(P, n=60, a=.6, y0=250, y1=1150, seed=2, col=(236, 170, 110), v=26, zu=None, k=0., gr=1.):
    """treibende Koernchen; zu = (x, y): werden dorthin gesaugt (k = 0..1)"""
    r = np.random.default_rng(seed)
    for i in range(n):
        q = r.uniform(.4, 1.2); x = (r.uniform(0, 1160) + P.t * v * q) % 1160 - 40; y = r.uniform(y0, y1) + 16 * sn(P.t * .9 * q + i); f = 1.
        if zu: d = cl(k * 1.9 - .9 * r.random()); d = d * d; x, y, f = lerp(x, zu[0], d), lerp(y, zu[1], d), 1 - ss(.85, 1, d)
        X, Y, z = P.xy(x, y); f > .05 and cv2.circle(P.img, (int(X * 8), int(Y * 8)), int((2 + 4.5 * q * gr) * f * z * 8), tuple(int(c * (.6 + .4 * q)) for c in col[::-1]), -1, cv2.LINE_AA, 3)
def rund(im, q, rd, col): cv2.rectangle(im, (q[0] + rd, q[1]), (q[2] - rd, q[3]), col, -1); cv2.rectangle(im, (q[0], q[1] + rd), (q[2], q[3] - rd), col, -1); [cv2.circle(im, c, rd, col, -1, cv2.LINE_AA) for c in ((q[0] + rd, q[1] + rd), (q[2] - rd, q[1] + rd), (q[0] + rd, q[3] - rd), (q[2] - rd, q[3] - rd))]
def himmelfeld(w, h, e, pal, sx=.5, hf=.74, glow=1., R=.055):
    """kleines Bild (w x h, BGR) mit Himmel, Sonne und Boden fuer Fenster und Fotos"""
    k = (w, h, round(e * 4), pal, sx, hf, glow)
    if k not in _c:
        hor = hf * 1920 * .62; B = himmelbild(e, sx * 1080, hor - e * 34, hor, glow, 0, pal, 1.15); B = cv2.resize(B[:int(hor / hf / 8)], (w, h), interpolation=cv2.INTER_CUBIC); B = np.clip(B, 0, 255).astype(np.uint8)[..., ::-1].copy(); s = h / (hor / hf); y = int((hor - e * 34) * s); e > -2 and cv2.circle(B, (int(sx * w * 16), y * 16), int(R * w * 16 * (.66 if pal == "mars" else 1)), (255, 252, 244) if pal == "mars" else ((190, 240, 255) if e < 9 else (235, 252, 255)), -1, cv2.LINE_AA, 4)
        y0 = int(hf * h); t = _t(((.13, .13, .2), (.2, .19, .29), (.36, .33, .44), (.62, .55, .60), (.95, .9, .9), (1.1, 1.05, 1)), e)
        if pal == "mars": X = np.arange(0, w + 8, 8); pts = [(x, y0 - 6 - .035 * h * (1 + sn(x * 9 / w + 1)) * .8) for x in X] + [(w + 9, h + 9), (-9, h + 9)]; cv2.fillPoly(B, [np.int32(np.array(pts) * 8)], tuple(int(v) for v in (np.array((176, 84, 46)) * t)[::-1]), cv2.LINE_AA, 3); pts = [(x, y0 + .10 * h + .03 * h * sn(x * 7 / w + 4)) for x in X] + [(w + 9, h + 9), (-9, h + 9)]; cv2.fillPoly(B, [np.int32(np.array(pts) * 8)], tuple(int(v) for v in (np.array((146, 62, 34)) * t)[::-1]), cv2.LINE_AA, 3)
        else: a, b = (np.array((40, 110, 190)), np.array((20, 70, 140))) if e > 9 else (np.array((190, 96, 90)), np.array((60, 44, 84))); g = np.linspace(0, 1, h - y0)[:, None, None]; B[y0:] = (a * (1 - g) + b * g)[..., ::-1].astype(np.uint8); [cv2.ellipse(B, (int(sx * w + 10 * sn(i * 2)), int(y0 + 8 + i * h * .035)), (int(w * (.05 + .015 * i)), 2), 0, 0, 360, (150, 200, 255) if e < 9 else (255, 236, 210), -1, cv2.LINE_AA) for i in range(6)]
        _c[k] = B
    return _c[k]
def guck(P, x, y, w, h, bild, t0=None, rand=(244, 241, 250), rot=0., s=1.):
    """Fenster mit Rahmen, bild = BGR-Bild (himmelfeld)"""
    k = 1. if t0 is None else back((P.t - t0) / .4, 1.4) if P.t > t0 else 0
    k *= s
    if k < .03: return
    key = ("g", id(bild), w, h)
    if key not in _c:
        q = 2; b = 14; W_, H_ = (w + 2 * b) * q, (h + 2 * b + 14) * q; m = np.zeros((H_, W_, 4), np.uint8); rund(m, (0, 12 * q, W_ - 1, H_ - 1), 40 * q, (40, 18, 24, 255)); rund(m, (0, 0, W_ - 1, H_ - 14 * q), 40 * q, rand[::-1] + (255,)); f = np.zeros((h * q, w * q), np.uint8); rund(f, (0, 0, w * q - 1, h * q - 1), 30 * q, 255); s = m[b * q:(b + h) * q, b * q:(b + w) * q]; g = (f / 255.)[..., None]; s[..., :3] = (cv2.resize(bild, (w * q, h * q), interpolation=cv2.INTER_CUBIC) * g + s[..., :3] * (1 - g)).astype(np.uint8); _c[key] = S3.Spr(m)
    sp = _c[key]; X, Y, z = P.xy(x, y); S3.blit(P.img, sp.shadow(), X + 10, Y + 22, 2 * k * z, rot, .4); S3.blit(P.img, sp, X, Y, .5 * k * z, rot, 1.)
def wand(P, x0=60, x1=1020, y0=330, y1=1130, licht=(540, 700)):
    """Gegenueberstellung: Wand mit Messlinien und Scheinwerferkegel"""
    if "wand" not in _c:
        w, h = x1 - x0, y1 - y0; m = np.zeros((h, w, 4), np.uint8); rund(m, (0, 0, w - 1, h - 1), 36, (214, 206, 196, 255)); f = S3.F(30); from PIL import Image, ImageDraw; im = Image.fromarray(m); d = ImageDraw.Draw(im)
        for i in range(1, 8): y = i * h / 8; d.line([(0, y), (w, y)], fill=(170, 160, 156, 255), width=4 if i % 2 == 0 else 2); i % 2 == 0 and (d.text((22, y - 38), f"{(8 - i) * 25} cm", font=f, fill=(130, 118, 116, 255)), d.text((w - 22, y - 38), f"{(8 - i) * 25} cm", font=f, anchor="ra", fill=(130, 118, 116, 255)))
        m = np.array(im); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); g = np.exp(-(((xx - w / 2) / 330) ** 2 + ((yy - h * .50) / 400) ** 2)); m[..., :3] = np.clip(m[..., :3] * (.42 + .66 * g[..., None]), 0, 255); _c["wand"] = S3.Spr(m)
    X, Y, z = P.xy((x0 + x1) / 2, (y0 + y1) / 2); S3.blit(P.img, _c["wand"].shadow(), X + 8, Y + 20, 4 * z, 0, .5); S3.blit(P.img, _c["wand"], X, Y, z)
def strahl(P, x0, y0, x1, y1, col, th, k, a=1., t=0.):
    """Lichtstrahl waechst (k) und fliesst: helle Pakete wandern"""
    if k < .02: return
    x1, y1 = lerp(x0, x1, k), lerp(y0, y1, k); P.trail([(lerp(x0, x1, i / 8), lerp(y0, y1, i / 8)) for i in range(9)], tuple(c * .75 for c in col[::-1]), th, a); L = math.hypot(x1 - x0, y1 - y0)
    for j in range(int(L // 150) + 1):
        u = ((t * 420 + j * 150) % max(L, 1)) / max(L, 1); X, Y, z = P.xy(lerp(x0, x1, u), lerp(y0, y1, u)); cv2.circle(P.img, (int(X * 8), int(Y * 8)), int(th * .62 * 8), tuple(min(255, int(c * .5 + 150)) for c in col[::-1]), -1, cv2.LINE_AA, 3)

def direct(V):
    Z = worte(V); T = V.dur; HO, OR, BL, S1, S2, LO, ST, NA, PU, EN = (Z[k] for k in ("hook", "ort", "blau", "spur1", "spur2", "loesung", "streu", "nacht", "punkt", "ende"))
    VX, VY, VS = 600, 690, .74     # Mitte und Groesse des Visiers
    alt = st.stars; AUS = [(0, HO[1] + 1.4), (OR("Himmel") - .4, BL[1] - .1), (S1("Der") - .3, S2.a), (S2("Ohne") - .3, LO.a - .1), (NA.a, NA("Die") - .1)]
    st.stars = lambda img, t, cx, cy: None if any(a <= t < b for a, b in AUS) else alt(img, t, cx, cy)

    # ------------------------------------------------ Hook: roter Planet, blauer Sonnenuntergang; der Taeter liegt unter den Fuessen
    def hook(P, t, oxi):
        h = HO; b, un, wa, tae, fu = h("blau"), h("unter"), h("Warum"), h("Der"), h("Füssen"); cut = tae - .12
        Q = P.teil(h.a, cut, None, "oben")
        if Q:
            k = ss(b - .25, b + .45, t); e = lerp(3.4, 1.0, ss(0, un + .5, t)) - .35 * ss(wa, tae, t); abend(Q, e, 455, 860, glow=.34 + .86 * k + .06 * sn(t * 5) * k, gr=.98 + .14 * k); tp(Q, "zuschauer", 800, 1168, .66, bt(e, .30), foot=True)
            if b < t < b + 1.2: u = (t - b) / 1.2; q = P.img.copy(); X, Y, z = Q.xy(455, 768 - e * 26); [cv2.circle(q, (int(X), int(Y)), int(60 + 620 * eout(cl(u * 1.25 - .2 * i), 2)), (255, 196, 130), 5, cv2.LINE_AA) for i in range(3)]; cv2.addWeighted(q, .5 * (1 - u) ** 1.5, P.img, 1 - .5 * (1 - u) ** 1.5, 0, P.img)
            staub(Q, 34, .5, 330, 1100, col=(206, 150, 112), v=34, gr=.7); Q.word("ROTER PLANET", 540, 330, 140, -.6, b - .12, "rot", .015, shine=.5, maxw=910); Q.word("BLAUE SONNE?!", 540, 330, 148, b - .02, wa - .05, "blau", .018, "pop", maxw=920); Q.word("WARUM?", 540, 330, 190, wa - .02, None, "gold", .03, "pop")
        Q = P.teil(cut, None, "unten")
        if Q:
            hoch = ss(fu - .55, fu - .15, t); st_ = tae + .42; y = 905 - 640 * (1 - ein((t - tae + .1) / .5, 2)) if t < st_ else 905 - 1150 * hoch; Q.halo(540, 900, 620, (255, 214, 150), .30 + .25 * hoch); Q.p("fussabdruck", 540, 980, .74, None, sh=.5)
            if "dk" not in _c: yy, xx = np.mgrid[0:160, 0:400].astype(np.float32); m = np.zeros((160, 400, 4), np.uint8); m[..., 3] = 200 * np.clip(1 - ((xx - 200) / 195) ** 2 - ((yy - 80) / 78) ** 2, 0, 1) ** 1.2; _c["dk"] = S3.Spr(m)
            X, Y, z = Q.xy(540, 985); S3.blit(P.img, _c["dk"], X, Y, 1.9 * z, 0, .85 * (1 - hoch) * ss(tae - .1, st_, t))     # Schatten des Stiefels
            Q.p("stiefel", 540 + 330 * hoch, y - 165, .70, None, rot=-7 * hoch - 4 * (t < st_), sh=.45); Q.burst(540, 990, st_, 26, "spark", 460, .7, 3, col=((60, 110, 190), (120, 170, 230)), g=120); [wolk(Q, 540 + q * 230, 1010, st_, i) for i, q in enumerate((-1, 1))]
            if t > fu - .2: Q.halo(540, 640, 300, (255, 200, 90), .55 + .2 * sn(t * 8)); Q.word("?", 540, 620, 300, fu - .16, None, "gold", 0, "pop", wave=10)
            Q.word("DER TÄTER", 540, 300, 150, tae + .15, None, "cream", .025)
        ruhig(P); oxi()

    # ------------------------------------------------ Ort: Gale-Krater, Karamellhimmel, 90 Sekunden
    def ort_(P, t, oxi):
        h = OR; ku, hi, ge, ka, so, ho_, no, n90 = h("kurz"), h("Himmel"), h("gelbbraun"), h("Karamell"), h[1], h("Horizont"), h("Noch"), h("90")
        Q = P.teil(h.a, hi - .22, None, "links")
        if Q:
            k = eout((t - h.a) / 1.3, 3); R = lerp(250, 345, k) * (1 + .015 * (t - h.a)); lon, lat = 137.4 - 100 * (1 - k), -2; Q.planet("mars", 540, 740, R, lon=lon, lat=lat, sun=(-58, 14), glow=(255, 150, 100)); px, py = ablaeufe.ort(137.4, -5.4, 540, 740, R, lon, lat); e = t - h.a - .75
            if e > 0: Q.halo(px, py, 90, (255, 214, 120), .8); sp = prop("pin")["spr"][0]; Q.p("pin", px, py, 150 / sp.h, h.a + .75, None, anchor="foot", inn="drop"); Q.burst(px, py, h.a + 1.05, 18, "spark", 260, .6, 5); Q.tag("Gale-Krater", 540, py + 96, 62, "orange", h.a + .95)
            Q.word("MARS", 540, 320, 190, h.a + .05, None, "rot", .03); Q.tag("kurz vor Sonnenuntergang", 625, 1095, 48, "dunkel", ku, None)
        Q = P.teil(hi - .22, so - .06, "rechts", "links")
        if Q:
            e = lerp(13.5, 11.5, ss(hi, so, t)); abend(Q, e, 800, 880, K=24); tp(Q, "curiosity", 800, 1165, .58, bt(e, .35), foot=True); staub(Q, 26, y0=330, y1=900)
            g = spring_(t, ka - .15); Q.halo(330, 640, 360 * g, (255, 226, 170), .45); Q.p("karamell", 330, 650, .62, ka - .35, inn="drop"); Q.word("WIE KARAMELL", 540, 330, 138, ge - .05, None, "gold", .02, maxw=960)
        Q = P.teil(so - .06, None, "rechts")
        if Q:
            e = lerp(4.6, 1.04, ss(so - .1, ho_ + .05, t)) - .5 * ss(n90, h.z + .6, t); abend(Q, e, 455, 860, glow=.46, ring=ss(so + .15, so + .5, t) * (1 - ss(no - .3, no, t))); tp(Q, "zuschauer", 800, 1168, .66, bt(e, .30), foot=True)
            if so + .2 < t < no: sy = 768 - e * 26; Q.tag("Sonne bei uns", 455, sy - 128, 42, "weiss", so + .3, no - .2)
            if t > ho_: X = 455; Q.trail([(X + q * 330 * eout((t - ho_) / .4) * i / 6, 769) for q in (1,) for i in range(-6, 7)], (255, 220, 170), 5, .6 * (1 - ss(no, no + .4, t)))
            staub(Q, 34, .5, 330, 1100, col=(206, 150, 112), v=34, gr=.7); Q.p("stoppuhr", 205, 400, .56, no - .1, inn="drop", frame=int(max(0, t - no) * 6)); n = 90 - int(max(0, t - n90)); Q.count(f"{n}", 560, 330, 230, n90 - .12, None); Q.word("SEKUNDEN", 625, 480, 104, h("Sekunden") - .12, None, "gold", .015, "pop", maxw=620)
        ruhig(P); oxi()

    # ------------------------------------------------ Blau: der Schein geht auf; Farbeimer; Fenster-Vergleich
    def blau(P, t, oxi):
        h = BL; da, ru, le, bl, o1, be, um, tg, bb, ab, rt = h("Da"), h("Rund"), h("leuchtet"), h("blau"), h[1] - .16, h[2] - .12, h("umgekehrt"), h("tagsüber"), h("blau", 2), h("abends"), h("rot")
        Q = P.teil(h.a, o1, None, "links")
        if Q:
            k = ss(da, bl, t); e = lerp(.55, -.9, ss(da, bl + .4, t)); abend(Q, e, 455, 860, glow=.46 + .72 * k + .05 * sn(t * 6) * k, gr=1 + .45 * k); tp(Q, "zuschauer_zeigt", 800, 1168, .66, bt(e, .30), foot=True, flip=True); sy = 768 - e * 26
            for i in range(3):
                u = (t - ru - .42 * i) / .9
                if 0 < u < 1: q = P.img.copy(); X, Y, z = Q.xy(455, 768); cv2.ellipse(q, (int(X), int(Y)), (int(40 + 480 * u), int(40 + 480 * u)), 0, 180, 360, (255, 210, 150), 7, cv2.LINE_AA); cv2.addWeighted(q, .7 * (1 - u), P.img, 1 - .7 * (1 - u), 0, P.img)
            staub(Q, 34, .5, 330, 1100, col=(206, 150, 112), v=34, gr=.7); Q.word("DA!", 540, 340, 230, da - .06, ru + .35, "cream", .03, "pop"); Q.word("BLAU!", 540, 340, 230, bl - .1, None, "blau", .03, "pop")
        Q = P.teil(o1, be, "rechts", "links")
        if Q:
            Q.halo(300, 620, 480, (90, 170, 255), .5); Q.halo(800, 620, 480, (255, 130, 60), .5); w = h("Farben"); ve = h("vertauscht"); s = ss(ve - .1, ve + .35, t); x1, x2 = lerp(190, 890, s), lerp(890, 190, s); hu = 190 * sn(pi * s); Q.p("farbeimer_blau", x1, 540 - hu, .50, o1 + .1, inn="drop", rot=6 * sn(t * 4)); Q.p("farbeimer_orange", x2, 540 + hu * .5, .50, w - .15, inn="drop", rot=-6 * sn(t * 4 + 1))
            Q.burst(190, 480, o1 + .5, 22, "spark", 380, .8, 2, col=((255, 150, 40), (255, 200, 120))); Q.burst(890, 480, w + .15, 22, "spark", 380, .8, 6, col=((40, 110, 255), (90, 160, 255))); Q.word("VERTAUSCHT?!", 540, 320, 138, ve - .1, None, "gold", .02, maxw=940)
        Q = P.teil(be, None, "rechts")
        if Q:
            x1, x2, y1, y2, w, hh = 306, 774, 505, 893, 432, 346; puls = lambda t0: 1 + (.09 * sn(pi * cl((t - t0) / .45)) if t > t0 else 0)
            Q.tag("TAG", x1, 268, 50, "weiss", be + .05); Q.tag("ABEND", x2, 268, 50, "weiss", be + .12)
            for x, y, e, pal, gl, sx_, t0, tw, nm, fb in ((x1, y2, 13, "mars", 1., .68, be + .05, 99, None, 0), (x2, y2, .8, "mars", 1.1, .5, be + .12, 99, None, 0), (x1, y1, 16, "erde", 1., .68, be + .2, tg, None, (120, 190, 255)), (x2, y1, .8, "erde", 1., .5, be + .3, ab, None, (255, 130, 70))):
                fb and Q.halo(x, y, 420, fb, .9 * ss(tw, tw + .2, t) * (1 - ss(tw + .5, tw + 1., t))); guck(Q, x, y, w, hh, himmelfeld(w, hh, e, pal, sx_, glow=gl), t0, s=puls(tw))
            Q.tag("ERDE", x1 - 128, y1 - 142, 46, "blau", be + .2); Q.tag("MARS", x1 - 128, y2 - 142, 46, "rot", be + .1)
            for t0, (a, b_), (c, d), col in ((bb + .1, (x1 + 20, y1 + 20), (x2 - 40, y2 - 50), (255, 190, 90)), (rt + .02, (x2 - 20, y1 + 60), (x1 + 60, y2 - 40), (80, 170, 255))): t > t0 and Q.pfeil(a, b_, c, d, 24, col, 1., t0=t0)
        ruhig(P); oxi()

    # ------------------------------------------------ Spur 1: die Kamera
    def spur1(P, t, oxi):
        h = S1; ne, de, cu, fo, es, j15, fa, au, du, se = h("Nein"), h("Der"), h("Curiosity"), h("fotografierte"), h("es"), h("2015"), h("Farbe"), h("Auch"), h("du"), h("sehen")
        Q = P.teil(h.a, de - .14, None, "links")
        if Q: wand(Q); Q.p("kamera", 540, 740 + 5 * sn(t * 3), 1.02, None, rot=3 * sn(t * 2.2) * (t < ne), sh=.45); Q.spur(1, "Die Kamera?", h.a + .15, de - .14, falsch=ne - .05, wort="VERDACHT", y=300, unten=1050, sx=560)
        Q = P.teil(de - .14, au - .12, "rechts", "links")
        if Q:
            e = lerp(3.0, -1.2, ss(de, au, t)); abend(Q, e, 760, 930, glow=1.0); tp(Q, "curiosity", 400, 1172, .66, bt(e, .42), foot=True, frame=int(t * 30))
            for i in range(4):
                t0 = cu - .15 + .46 * i; x, y = 165 + 250 * i, 482 + 14 * (i % 2)
                if t > t0:
                    q = eout((t - t0) / .4); X0, Y0 = 530, 760; e_ = (3.2, 1.6, .5, -.6)[i]; sp = prop("sofortbild")["spr"][0]; s_ = .24 * q; x_, y_ = lerp(X0, x, q), lerp(Y0, y, q); r_ = lerp(40, (-5, 3, -2, 5)[i], q); tp(Q, "sofortbild", x_, y_, s_, sh=.35, rot=r_); kb = ("fb", i)
                    if kb not in _c: _c[kb] = S3.Spr(np.dstack([himmelfeld(360, 360, e_, "mars", hf=.70, glow=1.05), np.full((360, 360), 255, np.uint8)]))
                    X, Y, z = Q.xy(x_, y_); a_ = math.radians(r_); of = -79 * s_; S3.blit(P.img, _c[kb], X - of * sn(a_), Y + of * cs(a_), 2.18 * 343.75 * s_ / 360 * z, r_, ss(t0 + .2, t0 + .7, t))
                    b_ = t - t0
                    if b_ < .34: Q.halo(529, 740, 400, (255, 255, 255), .75 * ss(0, .10, b_) * (1 - ss(.10, .34, b_)))
            Q.word("2015", 540, 276, 160, j15 - .1, None, "gold", .03)
        Q = P.teil(au - .12, None, "rechts")
        if Q:
            k = ss(du, se, t); himmel(P, Q, "m_abend"); Q.halo(600, 690, 800, (90, 165, 245), .45 + .4 * k); s_ = 1.95; Q.p("astronaut_visier_shock", 600, 1375, s_, None, anchor="foot", sh=.4, frame=2 * int(4 + 3 * sn(t * 2)))
            if "vis" not in _c: B = himmelfeld(420, 380, 1.0, "mars", hf=.66, glow=1.2, R=.05); yy, xx = np.mgrid[0:380, 0:420].astype(np.float32); d = ((xx - 210) / 200) ** 2 + ((yy - 190) / 180) ** 2; _c["vis"] = S3.Spr(np.dstack([B, np.clip((1 - d) * 5, 0, 1) * 235]).astype(np.uint8))
            X, Y, z = Q.xy(VX, VY); S3.blit(P.img, _c["vis"], X, Y, VS * z, 0, ss(au - .1, du + .2, t)); Q.halo(VX - 62, VY - 70, 60, (255, 255, 255), .55)
            Q.tag("mit eigenen Augen", 540, 330, 66, "blau", du - .1)
        ruhig(P); oxi()

    # ------------------------------------------------ Spur 2: die Luft
    def spur2(P, t, oxi):
        h = S2; lu, wi, an, oh, sta, hi, du, o1, pu = h("Luft"), h("wie"), h("Auch"), h("Ohne"), h("Staub"), h("Himmel"), h("dunkel"), h[1] - .16, h("putzt")
        Q = P.teil(h.a, oh - .14, None, "links")
        if Q:
            for x, y, R, nm, n, dick, col in ((285, 760, 185, "earth", 150, 1., (120, 190, 255)), (795, 760, 185 * .532, "mars", 2, .3, (240, 170, 120))):
                Q.halo(x, y, R * (1.35 + .55 * dick), col, .85 * dick + .10); Q.planet(nm, x, y, R, lon=40 + 12 * t, lat=8, sun=(-40, 20)); r = np.random.default_rng(4 + n)
                for i in range(n): a = r.uniform(0, 6.283) + t * r.uniform(-.25, .25); d = R * (1.05 + .34 * r.random() ** 1.4); X, Y, z = Q.xy(x + d * cs(a), y + d * sn(a)); cv2.circle(P.img, (int(X * 8), int(Y * 8)), 5 * 8, (255, 236, 214), -1, cv2.LINE_AA, 3)
            Q.tag("Erde", 285, 1035, 48, "blau", lu - .1); Q.tag("Mars", 795, 1035, 48, "rot", lu + .05); Q.tag("dicke Luft", 285, 1108, 40, "weiss", wi - .1); Q.tag("fast keine Luft", 795, 1108, 40, "weiss", wi + .25)
            Q.spur(2, "Die Luft?", h.a + .15, oh - .14, falsch=an - .02, wort="VERDACHT", y=300, unten=530, sx=650)
        Q = P.teil(oh - .14, o1, "rechts", "links")
        if Q:
            k = ss(sta - .05, du + .1, t); e = 13.; abend(Q, e, 800, 880, K=24, rein=k, sterne=.55 * ss(hi, du, t)); staub(Q, 150, y0=250, y1=1050, zu=(222, 1140), k=1.25 * ss(sta - .1, du + .2, t), gr=1.5); tp(Q, "staubsauger", 380, 1010 + 4 * sn(t * 40) * (t < du + .3), .66, (1, 1, 1), sh=.4, rot=1.2 * sn(t * 50) * (t < du + .3))
            Q.word("OHNE STAUB", 540, 330, 150, oh, du - .15, "cream", .02); Q.word("SEHR DUNKEL!", 540, 330, 144, du - .1, None, "blau", .02, "pop", maxw=960)
        Q = P.teil(o1, None, "rechts")
        if Q:
            himmel(P, Q, "m_tag"); s = sn(t * 13) * ss(o1 + .2, o1 + .5, t); Q.p("staubwedel", 715 + 60 * s, 710, .74, o1 + .05, rot=24 + 26 * s, inn="drop"); [wolk(Q, 720, 470, o1 + .35 + .42 * i, i) for i in range(6)]; staub(Q, 60, y0=280, y1=1050, v=90, gr=2.); Q.word("STAUB?!", 540, 320, 180, o1 + .1, None, "gold", .025)
        ruhig(P); oxi()

    # ------------------------------------------------ Loesung: ertappt; 20 Koernchen = 1 Haar
    def loesung(P, t, oxi):
        h = LO; ge, i_, es, ein_, koe, z20, due, haa = h("Genau"), h("ist"), h("es"), h("Ein"), h("Körnchen"), h("20-mal"), h("dünner"), h("Haar")
        Q = P.teil(h.a, ein_ - .10, None, "links")
        if Q:
            wand(Q); k = ss(h.a, ge + .3, t); x = lerp(1250, 540, eout((t - h.a) / .7)) if t < ge + .5 else 540; w = 1 + .05 * sn(t * 30) * math.exp(-max(0, t - es) * 4) * (t > es); Q.halo(540, 740, 520, (255, 236, 200), .4); Q.p("korn_dieb", x, 745 + 8 * sn(t * 3), .74 * w, None, rot=5 * sn(t * 2.6), sh=.45)
            for i, (x_, y_) in enumerate(((400, 610), (560, 560), (690, 640))): Q.halo(x_, y_, 170, (255, 255, 255), .8 * max(0, 1 - abs(t - es - .12 * i) / .10))
            Q.tag("VERDACHT 3", 540, 280, 46, "dunkel", h.a + .1); Q.tag("Der Staub", 540, 384, 68, "orange", ge); Q.stempel("ERWISCHT!", 560, 1070, es - .03, None, "gruen", 92, -8)
        Q = P.teil(ein_ - .10, None, "rechts")
        if Q:
            Q.halo(540, 700, 760, (255, 200, 150), .35); X, Y, z = Q.xy(540, 745); sp = prop("haar_riese")["spr"][0]; s_ = 1.0; S3.blit(P.img, sp.shadow(), X + 20, Y + 20, 4 * s_ * z, 0, .5); S3.blit(P.img, sp, X, Y + 1490 * z, s_ * z, 0, 1.); S3.blit(P.img, sp, X, Y, s_ * z, 0, 1.); b0 = 1.97 * 277.8 * s_; xl = 540 - b0 / 2; d = b0 / 20; yk = 760
            n = int(cl((t - z20 + .15) / .75) * 20 + .001)
            for i in range(max(n, 1 if t > koe - .1 else 0)): u = eout((t - (z20 - .15 + .75 * i / 20 if i else koe - .1)) / .2); tp(Q, "staubkorn_klein", xl + d * (i + .5), yk - 60 * (1 - u), d / 218 * 1.0, (1.9, 1.7, 1.55), sh=.6, frame=(i * 7) % 60, a=u)
            if koe - .1 < t < z20 + .05: k = 1 - ss(z20 - .1, z20 + .05, t); q = P.img.copy(); A = Q.xy(xl + d / 2, yk); cv2.circle(q, (int(A[0]), int(A[1])), int(46 + 6 * sn(t * 9)), (120, 230, 255), 6, cv2.LINE_AA); cv2.addWeighted(q, k, P.img, 1 - k, 0, P.img); Q.pfeil(120, 610, xl - 16, yk - 26, 11, (120, 230, 255), k, t0=koe)
            Q.tag("1 Staubkorn", 225, 560, 46, "orange", koe, z20 - .15); Q.dim(xl, xl + b0, 860, z20 + .5, None); Q.word("STAUBKORN", 540, 320, 140, koe - .05, z20 - .3, "rot", .02); Q.count(f"{max(1, n)}-MAL", 540, 330, 200, z20 - .1, None); Q.word("DÜNNER", 540, 500, 150, due - .1, None, "gold", .02, "pop"); Q.tag("dein Haar", 540, 985, 62 * (1 + .12 * sn(pi * cl((t - haa) / .5))), "weiss", ein_)
            fx, fy = 930, 1165; Q.p("frau_idle", fx, fy, .62, ein_, None, anchor="foot", sh=.4); Q.trail([(lerp(fx - 40, 810, i / 8), fy - 312 - 46 * sn(pi * i / 8)) for i in range(9)], (70, 120, 190), 8, .9 * ss(ein_ + .2, ein_ + .5, t))
        ruhig(P); oxi()

    # ------------------------------------------------ Streuung: rot breit, blau geradeaus; dann rot gegen blau
    def streu(P, t, oxi):
        h = ST; rl, br, blu, na, so, de, mr, rot_, m2, bl = h("rotes"), h("breit"), h("Blaues"), h("nah"), h("Sonne"), h[1] + .17, h("Mars"), h("rot"), h("macht", 2), h("blau")
        Q = P.teil(h.a, de, None, "links")
        if Q:
            sx, sy, kx, ky = 20, 690, 400, 690; Q.sonne(sx, sy, 100); k0 = eout((t - h.a) / .5, 2); [strahl(Q, sx + 110, sy + 22 * (i - 1), kx - 110, ky + 16 * (i - 1), (255, 246, 226), 11, k0, .9, t) for i in range(3)]
            for i, w in enumerate((-64, -50, -36, -22, 22, 36, 50, 64)): k = eout((t - rl - .03 * i) / .5, 2); a = math.radians(w); strahl(Q, kx + 40 * cs(a), ky + 40 * sn(a), kx + 560 * cs(a), ky + 560 * sn(a), (255, 74, 46), 15, k, 1 - .62 * ss(blu - .1, blu + .3, t), t)
            for i, w in enumerate((-10, -5, 0, 5, 10)): k = eout((t - blu - .05 * i) / .5, 2); a = math.radians(w); strahl(Q, kx + 40 * cs(a), ky + 40 * sn(a), kx + 560 * cs(a), ky + 560 * sn(a), (70, 160, 255), 17, k, 1, t)
            Q.p("korn_froh", kx, ky + 6 * sn(t * 3), .30, None, rot=6 * sn(t * 2), sh=.4); Q.tag("Rot: breit", 850, 330, 58, "rot", br - .2, na - .1); Q.tag("Rot: breit", 850, 1050, 58, "rot", br - .1, na - .1)
            if t > na - .15: w = 330; Q.halo(850, 690, 330, (90, 170, 255), .5); guck(Q, 850, 690, w, 300, himmelfeld(w, 300, 3.4, "mars", .5, .84, 1.15, .075), na - .15); Q.tag("was du siehst:", 850, 470, 46, "weiss", na - .05); Q.tag("Blau nah an der Sonne", 706, 905, 50, "blau", so - .2)
        Q = P.teil(de, m2 - .14, "rechts", "links")
        if Q:
            k = ss(mr, rot_, t); Q.planet("mars", 540, 720, 300 * (1 + .03 * (t - de)), lon=20 + 16 * t, lat=8, sun=(-34, 18), glow=(255, 120, 70)); r = np.random.default_rng(9)
            for i in range(70): a = r.uniform(0, 6.283) + t * r.uniform(.5, 1.1); d = 330 + 150 * r.random(); f = sn(a); Q.p("staubkorn_klein", 540 + d * cs(a), 720 + d * .34 * f - 60 * cs(a), .05 + .05 * r.random() + .03 * f, None, sh=0, phase=r.random() * 2, a=1.) if not (f < 0 and abs(d * cs(a)) < 285) else None
            Q.word("MARS: ROT", 540, 330, 170, rot_ - .15, None, "rot", .025)
        Q = P.teil(m2 - .14, None, "rechts")
        if Q: k = ss(m2, bl + .2, t); e = lerp(.8, -1.0, k); abend(Q, e, 540, 900, glow=.7 + .55 * k, gr=1.1 + .55 * k); staub(Q, 46, y0=300, y1=880, col=(170, 190, 226), gr=1.2); Q.halo(850, 650, 260, (120, 190, 255), .4); Q.p("korn_froh", 850, 640 + 14 * sn(t * 2.4), .40, None, rot=8 * sn(t * 2), sh=.3); Q.word("ABEND: BLAU", 540, 330, 160, bl - .45, None, "blau", .02, "pop", maxw=920)
        ruhig(P); oxi()

    # ------------------------------------------------ Nacht: zwei Stunden Daemmerung, dann kaelter als der Tiefkuehler
    def nacht(P, t, oxi):
        h = NA; dae, bi, zw, stu, di, ei, ru, m70 = h("dämmert"), h("bis"), h("zwei"), h("Stunden"), h("Die"), h("eisig"), h("rund"), h("70")
        Q = P.teil(h.a, di - .14, None, "links")
        if Q:
            k = ss(h.a + .2, stu + .3, t); e = lerp(-1.6, -14.5, k); abend(Q, e, 480, 880, glow=1.1, sterne=ss(.45, 1, k), gr=1.15); tp(Q, "zuschauer", 810, 1168, .66, bt(e, .28), foot=True); m = int(120 * ss(h.a + .1, zw + .1, t)); Q.p("stoppuhr", 215, 410, .54, h.a + .05, frame=int(t * 60) % 60); Q.count(f"{m // 60}:{m % 60:02d} h", 610, 390, 200, h.a + .1, None)
        Q = P.teil(di - .14, None, "rechts")
        if Q:
            himmel(P, Q, "m_kalt"); k = ss(ei - .3, m70 + .1, t); z_ = 3.5 * sn(t * 46) * ss(ru, m70, t); Q.p("tiefkuehler", 330 + z_, 720, .62, None, sh=.45); Q.tag("Gefrierfach −18 °C", 240, 1055, 38, "blau", di + .1); g = int(round(-70 * k)); X = 760; Q.p("thermometer", X, 700, 1.02, None, sh=.4, frame=0); A, B = Q.xy(X, 860), Q.xy(X, 860 - 300 * (1 - .93 * k)); C0 = Q.xy(X, 560); cv2.line(P.img, (int(C0[0] * 8), int(C0[1] * 8)), (int(A[0] * 8), int(A[1] * 8)), (236, 232, 226), 40, cv2.LINE_AA, 3); cv2.line(P.img, (int(A[0] * 8), int(A[1] * 8)), (int(B[0] * 8), int(B[1] * 8)), (62, 52, 232) if k < .5 else (232, 140, 52), 26, cv2.LINE_AA, 3)
            P.extrem("kaelte", .75 * k * (1 - ss(h.z - .42, h.z - .06, t))); Q.word("EISIG!", 540, 320, 170, ei - .1, ru + .1, "eis", .025); Q.count(f"{'–' if g < 0 else ''}{abs(g)} °C", 690, 330, 165, ru + .1, None, "eis", maxw=520)
        ruhig(P); oxi()

    # ------------------------------------------------ der helle Punkt
    PX, PY = 620, 470
    def punkt(P, t, oxi):
        h = PU; le, pk, au, he, je, o1 = h("leuchtet"), h("Punkt"), h("auf"), h("heller"), h("jeder"), h[1] - .16; k = ss(pk - .1, au + .25, t); sink = 10 * (t - pk)
        abend(P, -17.5, 540, 900, glow=1., sterne=.9 - .3 * k); y = PY + sink * .6
        if t < o1 + .2: tp(P, "zuschauer_zeigt" if t > au else "zuschauer", 430, 1168, .66, bt(-17, .30), foot=True)
        if k > .02: funkel(P, PX, y, 15 * back(k, 2.5), k, k=1 + .25 * sn(t * 5)); m = ss(he, he + .4, t); m > .02 and funkel(P, PX + 78, y + 40, 6.5, m * .9, k=.5)
        P.tag("Was ist das?", 540, 262, 62, "dunkel", he - .1, o1); [P.trail([(PX + 130 * cs(a) * (1 + .3 * (1 - i / 5)), y + 130 * sn(a) * (1 + .3 * (1 - i / 5))) for i in range(6)], (255, 230, 190), 6, .7 * (1 - ss(je + .5, o1, t))) for a in [i * pi / 4 + t * .3 for i in range(8)] if t > je]
        staub(P, 80, y0=260, y1=1150, seed=5, col=(120, 116, 158), v=75, gr=.9); schnuppe(P, h.a + .25, 760, 300, 260, 170); schnuppe(P, h.a + .85, 330, 330); schnuppe(P, o1 + .55, 860, 300, -330, 130); schnuppe(P, o1 + 1.1, 160, 330, 300, 90); schnuppe(P, o1 + 1.7, 900, 420, -300, 140)
        if t > o1: P.burst(PX, y, h("Hause"), 16, "heart", 300, 1.0, 8, size=.5)
        ruhig(P); oxi()

    # ------------------------------------------------ Ende: die Erde, und dort geht die Sonne rot unter
    def ende(P, t, oxi):
        h = EN; weg = 1 - ss(0, .42, t - h.a)
        if weg > .01: q = P.img.copy(); abend(P, -17.5, 540, 900, glow=1., sterne=.6); cv2.addWeighted(P.img, weg, q, 1 - weg, 0, P.img)
        di, er, ir, do, ge, so, un, i_, ro = h("die"), h("Erde"), h("Irgendwo"), h("dort"), h("gerade"), h("Sonne"), h("unter"), h("In"), h("Rot"); cut = so - .22
        Q = P.teil(h.a, cut, None, "links")
        if Q:
            k = eout((t - h.a) / .9, 3); R = lerp(12, 330, k) * (1 + .03 * (t - h.a)); y = lerp(PY, 730, k); Q.planet("earth", 540, y, R, lon=10 + 9 * t, lat=14, sun=(-72, 10), glow=(110, 170, 255)); Q.halo(540, y, R * 1.5, (120, 180, 255), .25); a = 1.1 * t; Q.planet("moon", 540 + 440 * cs(-.5 + .1 * t) * k, y - 260 * k, R * .273, lon=10, sun=(-60, 10)) if k > .3 else None
            Q.word("DIE ERDE", 540, 320, 180, di - .05, ir + .3, "blau", .025)
            if t > ir - .1: q = ss(ir - .1, do + .2, t); u = ss(do, cut, t); w = math.radians(lerp(-50, 34, u)); terminator(Q, 540, y, R, -72, q)
            Q.tag("hier ist gerade Abend", 540, 1108, 52, "orange", do - .1)
        Q = P.teil(cut, None, "rechts")
        if Q:
            e = lerp(3.2, .1, ss(cut, i_ + .2, t)) - .25 * ss(i_, T, t); abend(Q, e, 560, 860, pal="erde", glow=1.05, gr=1.25); x = lerp(300, 610, (t - cut) / (T - cut)); tp(Q, "segelboot", x, 815, .20, (.42, .40, .62), sh=0); tp(Q, "strand", 540, 1530, 1.12, (.50, .56, .98), sh=0); tp(Q, "liegestuhl", 640, 1085, .52, (.62, .66, .98), sh=.4); tp(Q, "palme", 985, 1190, .92, (.36, .34, .56), foot=True, sh=.2, rot=1.5 * sn(t * 1.4))
            Q.word("IN ROT", 540, 330, 230, i_ - .05, None, "rot", .03, "pop"); Q.burst(560, 860, ro, 26, "spark", 520, .9, 4, col=((60, 120, 255), (120, 200, 255)))
        ruhig(P); oxi()

    L_ = (165, 1165, .42); R_ = (925, 1165, .42)
    return dict(
        mood="mysterious", counter=None, theme=dict(hook="m_abend", ort="m_rost", blau="m_abend", spur1="m_wache", spur2="space", loesung="m_wache", streu="m_licht", nacht="m_nacht", punkt="m_nacht", ende="space"),
        trans=dict(ort="left", blau="none", spur1="right", spur2="left", loesung="right", streu="left", nacht="left", punkt="left", ende="none"),
        scenes=dict(hook=hook, ort=ort_, blau=blau, spur1=spur1, spur2=spur2, loesung=loesung, streu=streu, nacht=nacht, punkt=punkt, ende=ende),
        cam=[(0, (0, 0, 1.0)), (.05, (0, 10, 1.05), 3.0), (HO("Der") - .1, (0, 0, 1.0), .3), (OR.a, (0, 0, 1.0), .01), (OR[1], (0, 0, 1.0), .01), (OR[1] + .1, (0, 10, 1.06), 3.4), (BL[1] - .2, (0, 0, 1.0), .3), (S1("Auch"), (0, 0, 1.05), 1.6), (S2.a, (0, 0, 1.0), .01), (LO("es"), (0, 0, 1.05), .3), (LO("Ein") - .2, (0, 0, 1.0), .3), (LO("Ein"), (0, 0, 1.04), 3.), (ST.a, (0, 0, 1.0), .01), (NA.a, (0, 0, 1.0), .01), (PU.a, (0, 0, 1.0), .01), (PU.a + .02, (-34, 0, 1.05), .01), (PU.a + .05, (30, -8, 1.09), 5.), (PU[1] - .2, (24, -60, 1.27), 2.7), (EN.a, (0, 0, 1.0), .3)],
        shake=[(HO("Der") + .42, 18), (S1("Nein") - .05, 12), (S2("Auch"), 12), (LO("es"), 14), (ST("breit"), 6), (NA("70"), 8)], rumble=[(S2("Staub"), S2("dunkel") + .1, 4)], blur=[], warp=[], flash=[(LO("es") - .02, .18), (HO("blau"), .06)],
        oxi=oxi_plan(V, [(0, L_, "point", "wow", dict(zu=(455, 800))), (HO("blau") - .05, None, "shock", "wow", dict(zu=(455, 800), huepf=True)), (HO("Warum"), None, "shrug", "think", dict(zu=(455, 800))), (HO("Der") - .1, (140, 1165, .40), "side", "wow", dict(zu=(540, 800))), (HO("deinen"), None, "think", "think", dict(zu=(540, 950))),
                         (OR.a + .05, (150, 1165, .38), "point", "happy", dict(zu=(540, 740))), (OR("Himmel") - .1, (190, 1165, .44), "up", "wow", dict(zu=(420, 420))), (OR("Karamell"), None, "hug", "love", dict(zu=(330, 640), huepf=True)), (OR[1] - .05, (185, 1165, .44), "side", "happy", dict(zu=(455, 840))), (OR("Noch"), None, "shock", "wow", dict(zu=(420, 560), huepf=True)),
                         (BL("Da"), None, "point", "wow", dict(zu=(455, 840), huepf=True)), (BL[1] - .26, (540, 1185, .84), "shrug", "wow", dict(zu=(540, 700), huepf=True)), (BL[2] - .16, (120, 1165, .33), "think", "think", dict(zu=(700, 700))), (BL("tagsüber"), None, "side", "happy", dict(zu=(400, 560))), (BL("rot"), None, "thumbs", "joy", dict(zu=(700, 700))),
                         (S1.a + .05, (150, 1165, .44), "think", "think", dict(zu=(540, 740))), (S1("Nein"), None, "shrug", "meh", dict(zu=(540, 740), huepf=True)), (S1("Der") - .1, (935, 1165, .42), "sideL", "happy", dict(zu=(400, 900))), (S1("fotografierte"), None, "up", "joy", dict(zu=(540, 480))), (S1("Auch") - .1, (185, 1165, .46), "side", "wow", dict(zu=(610, 640))),
                         (S2.a + .05, (540, 1165, .34), "think", "think", dict(zu=(540, 700))), (S2("Auch"), None, "shrug", "meh", dict(zu=(540, 700))), (S2("Ohne") - .1, (900, 1165, .44), "pointL", "happy", dict(zu=(400, 900))), (S2("dunkel"), None, "shock", "wow", dict(zu=(500, 400), huepf=True)), (S2[1] - .26, (380, 1185, .84), "side", "meh", dict(zu=(720, 560), huepf=True)),
                         (LO.a + .05, (145, 1165, .44), "point", "think", dict(zu=(540, 740))), (LO("es"), None, "thumbs", "joy", dict(zu=(540, 740), huepf=True)), (LO("Ein") - .05, (150, 1165, .42), "side", "wow", dict(zu=(420, 760))), (LO("20-mal"), None, "shock", "wow", dict(zu=(540, 760), huepf=True)), (LO("dein"), None, "up", "joy", dict(zu=(540, 900))),
                         (ST.a + .05, (170, 1165, .40), "point", "happy", dict(zu=(400, 690))), (ST("breit"), None, "up", "wow", dict(zu=(800, 500))), (ST("Blaues"), None, "side", "wow", dict(zu=(800, 690), huepf=True)), (ST[1] - .05, (160, 1165, .42), "think", "think", dict(zu=(540, 720))), (ST("macht", 2), (270, 1165, .50), "shock", "wow", dict(zu=(620, 700), huepf=True)), (ST("blau"), None, "thumbs", "joy", dict(zu=(700, 700))),
                         (NA.a + .05, (235, 1165, .46), "side", "happy", dict(zu=(590, 700))), (NA("Die") - .05, (545, 1165, .44), "hug", "sad", dict(zu=(760, 700))), (NA("eisig"), None, "shock", "wow", dict(zu=(760, 700), huepf=True)), (NA("minus"), None, "hug", "sad", dict(zu=(760, 600))),
                         (PU.a + .05, (820, 1165, .46), "think", "happy", dict(zu=(600, 500))), (PU("auf"), None, "pointL", "wow", dict(zu=(600, 540), huepf=True)), (PU[1] - .26, (330, 1185, .84), "point", "love", dict(zu=(600, 520))),
                         (EN.a + .02, (160, 1165, .42), "wave", "love", dict(zu=(540, 700))), (EN("Irgendwo"), None, "point", "happy", dict(zu=(540, 740))), (EN("Sonne") - .15, (300, 1165, .50), "up", "joy", dict(zu=(455, 800))), (EN("In"), None, "hug", "love", dict(zu=(560, 760), huepf=True))],
                     hops=[], spins=[], props=[["detektivhut", HO("Der") - .2, OR.a - .1], ["detektivhut", S1.a - .1, S1("Auch") - .2], ["detektivhut", S2.a - .1, S2("Ohne") - .2], ["detektivhut", LO.a - .1, LO("Ein") - .2], ["schal", NA.a - .1, PU.a + .1]]),
        sfx=ton("mars-sonnenuntergang", dazu=[(.02, "whoosh", .30)]))

def spring_(t, t0): return 0 if t < t0 else 1 - math.exp(-6 * (t - t0)) * cs(9 * (t - t0))
def himmel(P, Q, name):
    """Farbverlauf nur im Bereich des Abschnitts (faehrt mit)"""
    if name not in _c: a, b = (np.array(S3.THEMES[name][i], np.float32) for i in (0, 1)); g = np.clip(_yy / 1300, 0, 1)[..., None]; _c[name] = a * (1 - g) + b * g
    legen(Q, _c[name], 900)
def wolk(P, x, y, t0, i, dauer=1.3):
    """kleine Staubwolke"""
    r = np.random.default_rng(i); sp = prop("wolke")["spr"][0]
    for j in range(5):
        u = (P.t - t0 - j * .03) / dauer; a, b = r.uniform(-1, 1), r.uniform(-1, 1)
        if 0 < u < 1: X, Y, z = P.xy(x + 330 * a * eout(u), y + 190 * b * eout(u) + 60 * u); S3.blit(P.img, sp, X, Y, .16 + .5 * eout(u) * r.uniform(.6, 1), 30 * a, .8 * (1 - u) ** 1.3, tint=(.42, .62, .92))
def terminator(P, x, y, R, sun, a):
    """rotes Band an der Tag-Nacht-Grenze einer Kugel; sun = Sonnenwinkel zur Kamera (Grad)"""
    X, Y, z = P.xy(x, y); s = cs(math.radians(90 + sun)); q = np.zeros_like(P.img); pts = [(X + R * z * abs(sn(math.radians(90 + sun))) * cs(b) * (1 if sun < 0 else -1), Y + R * z * sn(b)) for b in np.linspace(-pi / 2 * .97, pi / 2 * .97, 40)]; cv2.polylines(q, [np.int32(np.array(pts) * 16)], False, (30, 70, 235), int(R * .16), cv2.LINE_AA, 4); q = cv2.GaussianBlur(q, (0, 0), R * .05); cv2.polylines(q, [np.int32(np.array(pts) * 16)], False, (70, 130, 255), 7, cv2.LINE_AA, 4); P.img[:] = cv2.add(P.img, cv2.multiply(q, (a,) * 4))
