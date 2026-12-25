"""Szenen-Bausteine: fertige Bildideen als EIN Aufruf (haengen am Stift P). Import: `import bausteine` in der Regie-Datei.
Alle Zeiten sind Sekunden im Video. Alles laesst sich mit Requisiten, Schrift und Oxi mischen. Uebersicht: scenes/README.md, Bilder: scenes/katalog_bausteine.jpg"""
import math, numpy as np, cv2
import stage3d as S
from stage3d import Pen, Spr, blit, halo, prop, ss, cl, lerp, back, eout, ein, F, W, H
from PIL import Image, ImageDraw
sn, cs, pi = math.sin, math.cos, math.pi
FARBE = dict(orange=((255, 138, 40), (176, 74, 14)), blau=((56, 150, 255), (18, 70, 160)), gruen=((62, 190, 96), (20, 104, 48)), rot=((240, 64, 58), (140, 20, 24)), lila=((150, 104, 255), (76, 40, 168)), grau=((92, 98, 124), (44, 48, 68)), weiss=((255, 255, 255), (176, 168, 200)), dunkel=((38, 28, 66), (14, 9, 30)), gold=((255, 196, 58), (176, 116, 14)))
def add(f): setattr(Pen, f.__name__, f); return f
def _inout(t, t0, t1, d=.38): return 0. if t < t0 or (t1 is not None and t > t1 + .25) else back((t - t0) / d, 1.9) * (1 if t1 is None or t < t1 else 1 - ein((t - t1) / .25, 2))
_c = {}
def _tafel(txt, farbe, sz, zipfel=0, rund=.5):
    """plastische Tafel mit Text (sofort, ohne Blender): zipfel -1/1 = Sprechblase"""
    k = (txt, farbe, sz, zipfel, rund)
    if k in _c: return _c[k]
    q = 2; f = F(sz * q); Z = txt.split("\n"); tw = max(f.getlength(z) for z in Z); lh = sz * q * 1.22; pw, ph = sz * q * .72, sz * q * .42; w, h = int(tw + 2 * pw), int(lh * len(Z) + 2 * ph); P_ = int(sz * q * .55); zh = int(sz * q * .75) if zipfel else 0; ti = int(sz * q * .17); hell, dkl = FARBE[farbe]; r = int(min(h / 2, sz * q * (1.4 if rund >= .5 else .5)))
    a = Image.new("L", (w + 2 * P_, h + 2 * P_ + zh)); d = ImageDraw.Draw(a); d.rounded_rectangle([P_, P_, P_ + w, P_ + h], r, fill=255)
    if zipfel: x = P_ + w * (.5 + zipfel * .22); d.polygon([(x - sz * q * .35, P_ + h - 4), (x + sz * q * .35, P_ + h - 4), (x + zipfel * sz * q * .75, P_ + h + zh)], fill=255)
    m = np.array(a).astype(np.float32) / 255; dm = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5); ed = sz * q * .30; z = np.sqrt(np.clip(1 - (1 - np.clip(dm / ed, 0, 1)) ** 2, 0, 1)); z = cv2.GaussianBlur(z, (0, 0), 2.); gy, gx = np.gradient(z * ed); n = 1 / np.sqrt(1 + gx * gx + gy * gy); li = np.clip((-gx * -.45 + -gy * -.75 + .62) * n, 0, 1.6); sp = np.clip((-gx * -.35 + -gy * -.62 + .70) * n, 0, 1) ** 26 * .55     # Licht links oben
    yy = np.linspace(1.05, .90, m.shape[0])[:, None]; C = np.array(hell, np.float32)[None, None] * np.clip(.42 + .92 * li, .3, 1.28)[..., None] * yy[..., None] + 255 * sp[..., None]; M = np.float32([[1, 0, 0], [0, 1, ti]]); sm = np.maximum.reduce([cv2.warpAffine(m, np.float32([[1, 0, 0], [0, 1, j]]), (m.shape[1], m.shape[0] + ti)) for j in range(0, ti + 1, 2)]); o = np.zeros(sm.shape + (4,), np.float32); o[..., :3] = np.array(dkl); o[..., 3] = sm * 255; mm = m[..., None]; o[:m.shape[0], :, :3] = o[:m.shape[0], :, :3] * (1 - mm) + np.clip(C, 0, 255) * mm
    im = Image.fromarray(np.clip(o, 0, 255).astype(np.uint8), "RGBA"); d = ImageDraw.Draw(im); tf = (46, 20, 40) if farbe in ("weiss", "gold") else (255, 255, 255); sh = tuple(int(c * .55) for c in dkl) if farbe not in ("weiss", "gold") else (214, 206, 226) if farbe == "weiss" else (255, 226, 150)
    for i, zl in enumerate(Z): x, y = P_ + w / 2, P_ + ph + lh * (i + .5); d.text((x, y + sz * q * .055), zl, font=f, anchor="mm", fill=sh + (255,)); d.text((x, y), zl, font=f, anchor="mm", fill=tf + (255,))
    a = np.array(im)[..., [2, 1, 0, 3]].astype(np.float32); s = Spr(a.copy()); s.q = q; s.zip = zh; _c[k] = s; return s
@add
def tag(P, txt, x, y, sz=54, farbe="orange", t0=None, t1=None, rot=0., a=1., d=1.):
    """plastisches Schild mit beliebigem Text (kein Blender noetig); \\n = neue Zeile; farbe: orange blau gruen rot lila grau weiss dunkel gold"""
    k = 1. if t0 is None else _inout(P.t, t0, t1)
    if k > .01: s = _tafel(txt, farbe, sz); X, Y, z = P.xy(x, y, d); S_ = s.shadow(); blit(P.img, S_, X + 8, Y + 18, z * k / s.q * 4, rot, .4 * a); blit(P.img, s, X, Y, z * k / s.q, rot + (1 - k) * -10, a)
@add
def blase(P, txt, x, y, sz=58, t0=None, t1=None, seite=-1, farbe="weiss", d=1.):
    """Sprechblase; seite -1 = Zipfel links unten, 1 = rechts unten. (x, y) = Mitte der Blase"""
    k = 1. if t0 is None else _inout(P.t, t0, t1)
    if k > .01: s = _tafel(txt, farbe, sz, seite, .3); X, Y, z = P.xy(x, y + 5 * sn(P.t * 2), d); ay = s.h - s.zip * .5; ax = s.w * (.5 + seite * .25); X += (ax - s.w / 2) / s.q * z; Y += (ay - (s.h - s.zip) / 2) / s.q * z; S_ = s.shadow(); blit(P.img, S_, X + 8, Y + 20, z * k / s.q * 4, 0, .4, (ax + 60) / 4, (ay + 60) / 4); blit(P.img, s, X, Y, z * k / s.q, (1 - k) * 12 * seite, 1., ax, ay)
@add
def figur(P, name, x, y, sc=.95, t0=None, t1=None, boden=None, flip=False, a=1., phase=0., sh=.35):
    """Figur steht mit den Fuessen auf (x, y); boden = z. B. 'platform', 'platform_v', 'boden_mond' (wird passend darunter gelegt)"""
    if boden: bs = dict(platform=.46, platform_v=.46).get(boden, .62) * sc / .95; dy = 7 if boden.startswith("platform") else 52 * bs; P.p(boden, x, y + dy, bs, None if t0 is None else t0 - .16, t1, sh=.3, float_=4, phase=phase)
    P.p(name, x, y + 4 * sn(P.t * 1.9 + phase * 3), sc, t0, t1, anchor="foot", inn="drop", sh=sh, flip=flip, a=a, phase=phase)
@add
def galaxie(P, name, x, y, R, tilt=62, rot=20, dreh=6., a=1., d=1., t0=None):
    """Galaxie schraeg im Raum, dreht sich langsam (dreh = Grad/s). name: galaxie, galaxie_andromeda, galaxie_blau, galaxie_gold"""
    k = 1. if t0 is None else eout((P.t - t0) / .8) if P.t > t0 else 0
    if k <= .01: return
    X, Y, z = P.xy(x, y, d); sp = prop(name)["spr"][0]; r = R * z * k; n = int(r * 2.2); tex, dv = sp.level(min(1, r * 2 / sp.w)); s = r * 2 / tex.shape[1]; w_ = math.radians(P.t * dreh); q = math.radians(rot); A = np.array([[cs(q), -sn(q)], [sn(q), cs(q)]]) @ np.diag([1, cs(math.radians(tilt))]) @ np.array([[cs(w_), -sn(w_)], [sn(w_), cs(w_)]]) * s; c = np.array([n / 2, n / 2]) - A @ np.array([tex.shape[1] / 2, tex.shape[0] / 2]); im = cv2.warpAffine(tex, np.float32(np.column_stack([A, c])), (n, n), flags=cv2.INTER_LINEAR); blit(P.img, Spr(im, True), X, Y, 1, 0, a)
@add
def nebel(P, name, x, y, R, a=1., d=.6, rot=0.): sp = prop(name)["spr"][0]; X, Y, z = P.xy(x, y, d); blit(P.img, sp, X, Y, R * 2 * z * (1 + .02 * sn(P.t * .7)) / sp.w, rot + P.t * 1.2, a)
@add
def ablauf(P, name, x, y, sc, t0, fps=30, a=1.):
    """einmaliger Ablauf (z. B. 'nova'): Bild 0 bei t0, danach weg"""
    i = int((P.t - t0) * fps)
    if 0 <= i < prop(name)["n"]: X, Y, z = P.xy(x, y); blit(P.img, prop(name)["spr"][i], X, Y, sc * z, 0, a)
@add
def strahlen(P, x, y, r, col=(255, 200, 110), n=12, a=.5, speed=10.):
    """drehende Lichtstrahlen hinter einem wichtigen Ding"""
    X, Y, z = P.xy(x, y); r *= z; N = 256; L = np.zeros((N, N, 3), np.uint8)
    for i in range(n): b = 2 * pi * i / n + math.radians(P.t * speed); w_ = pi / n * .55; cv2.fillPoly(L, [np.int32([(N / 2 * 16, N / 2 * 16), ((N / 2 + N * cs(b - w_)) * 16, (N / 2 + N * sn(b - w_)) * 16), ((N / 2 + N * cs(b + w_)) * 16, (N / 2 + N * sn(b + w_)) * 16)])], (255, 255, 255), cv2.LINE_AA, 4)
    yy, xx = np.mgrid[0:N, 0:N]; L = L * (np.clip(1 - np.hypot(xx - N / 2, yy - N / 2) / (N / 2), 0, 1) ** 1.2)[..., None]; s = Spr(np.dstack([cv2.GaussianBlur(L.astype(np.float32), (0, 0), 1.5), np.zeros((N, N))]), True); blit(P.img, s, X, Y, 2 * r / N, 0, a, tint=(col[2] / 255, col[1] / 255, col[0] / 255), add=1.)
@add
def sonne(P, x, y, R, name="sun", lon=None, a=1.):
    """Stern mit lebendiger Korona; name: sun, stern_rot, stern_blau, stern_weiss, stern_orange, stern_riese, stern_neutron"""
    c = dict(sun=(255, 176, 70), stern_rot=(255, 80, 40), stern_blau=(110, 170, 255), stern_weiss=(220, 230, 255), stern_orange=(255, 150, 60), stern_riese=(255, 96, 40), stern_neutron=(150, 190, 255), stern_braun=(200, 60, 50))[name]; P.halo(x, y, R * (2.7 + .10 * sn(P.t * 3)), c, .75 * a); P.strahlen(x, y, R * 2.1, c, 14, .42 * a, 5); P.strahlen(x, y, R * 1.8, c, 9, .35 * a, -7); P.planet(name, x, y, R, lon=P.t * 8 if lon is None else lon, lat=5, a=a)
@add
def pulsar(P, x, y, R, tempo=.8, col=(150, 200, 255)):
    """Neutronenstern mit zwei drehenden Strahlen"""
    b = P.t * tempo * 2 * pi; X, Y, z = P.xy(x, y); L_ = 15 * R; dx, dy = cs(b) * .92, -.55 + .34 * sn(b); q = math.hypot(dx, dy)
    for s in (-1, 1):
        k = 1 + .45 * s * sn(b); pts = np.array([(X + s * dx * R * .4, Y + s * dy * R * .4), (X + s * dx * L_ * k - dy / q * R * 1.05 * k, Y + s * dy * L_ * k + dx / q * R * 1.05 * k), (X + s * dx * L_ * k + dy / q * R * 1.05 * k, Y + s * dy * L_ * k - dx / q * R * 1.05 * k)]) / 4; M = np.zeros((H // 4, W // 4, 3), np.uint8); cv2.fillPoly(M, [np.int32(pts * 16)], tuple(float(c) * .85 for c in col[::-1]), cv2.LINE_AA, 4); yy, xx = np.mgrid[0:H // 4, 0:W // 4]; M = (M * np.clip(1 - np.hypot(xx - X / 4, yy - Y / 4) / (L_ * k / 4), 0, 1)[..., None]).astype(np.uint8); M = cv2.resize(cv2.GaussianBlur(M, (0, 0), 3), (W, H), interpolation=cv2.INTER_LINEAR); cv2.add(P.img, M, P.img)
    P.halo(x, y, R * 3.4, col, .9); P.planet("stern_neutron", x, y, R, lon=P.t * tempo * 360, lat=8)
@add
def komet(P, x, y, R, wi=-35, a=1., eis=True, kern="kometenkern", L=9.):
    """Komet: Kern mit flackerndem Schweif; wi = Richtung des Schweifs in Grad (0 = rechts, -90 = oben)"""
    X, Y, z = P.xy(x, y); r = R * z; b = math.radians(wi); ln = int(r * L); wd = int(r * 3.6); yy, xx = np.mgrid[0:64, 0:160].astype(np.float32); u = xx / 159; v = (yy - 31.5) / 32; fl = .06 * np.sin(u * 14 - P.t * 9) + .03 * np.sin(u * 31 - P.t * 17)
    for br, c, k in ((.18 + .75 * u, (120, 190, 255) if eis else (255, 120, 40), .9), (.10 + .34 * u, (235, 245, 255) if eis else (255, 226, 130), .8)): m = np.exp(-((v + fl * u) / br) ** 2 * 2.2) * (1 - u) ** 1.5 * np.clip(u * 30, 0, 1) * k * a; s = Spr(np.dstack([m * c[2], m * c[1], m * c[0], np.zeros_like(m)]), True); s2 = ln / 160; blit(P.img, Spr(cv2.resize(s.m[0], (max(8, ln), max(8, wd)), interpolation=cv2.INTER_LINEAR), True), X, Y, 1, wi, 1., 0, wd / 2, add=1.)
    P.halo(x, y, R * 2.4, (150, 210, 255) if eis else (255, 150, 60), .7 * a); P.p(kern, x, y, 2.3 * R / prop(kern)["spr"][0].w, a=a, sh=0) if kern else None
@add
def eintritt(P, x, y, R, wi=-60, a=1.):
    """gluehende Stosswelle beim Eintritt in eine Atmosphaere (vor eine Kapsel/einen Asteroiden legen); wi = Richtung, aus der es kommt"""
    P.komet(x, y, R, wi, a, False, None, 8.); b = math.radians(wi + 180); P.halo(x + cs(b) * R * .8, y + sn(b) * R * .8, R * 1.7, (255, 180, 90), .9 * a)
@add
def magnetfeld(P, x, y, R, col=(110, 200, 255), a=1., n=4, neig=12, t0=None):
    """Feldlinien eines Planeten, Teilchen laufen darauf"""
    k = 1. if t0 is None else ss(t0, t0 + .8, P.t); q = math.radians(neig)
    for i in range(n):
        for s in (-1, 1):
            Rm = R * (1.5 + .75 * i) * (.6 + .4 * k); th = [math.asin(math.sqrt(R / Rm)) + (pi - 2 * math.asin(math.sqrt(R / Rm))) * j / 40 for j in range(41)]; pt = [(s * Rm * sn(h) ** 3, -Rm * sn(h) ** 2 * cs(h)) for h in th]; pt = [(x + u * cs(q) - v * sn(q), y + u * sn(q) + v * cs(q)) for u, v in pt]; P.trail(pt, tuple(int(c * .45) for c in col[::-1]), 4, .8 * a * k); j = int(((P.t * .45 + i * .23 + (s > 0) * .5) % 1) * 34); P.trail(pt[j:j + 7], col[::-1], 9, a * k)
@add
def polarlicht(P, x, y, w, h, a=1., col=((70, 255, 150), (150, 90, 255))):
    """wehender Polarlicht-Vorhang"""
    X, Y, z = P.xy(x, y); n = 220; m = 110; u = np.linspace(0, 1, n, dtype=np.float32)[None]; v = np.linspace(0, 1, m, dtype=np.float32)[:, None]; o = np.zeros((m, n, 3), np.float32)
    for i in range(3): bs = .72 + .13 * np.sin(u * (5 + i * 2) + P.t * (.8 + .3 * i) + i * 2) - .12 * i; d = (bs - v); f = np.where(d > 0, np.exp(-d * 3.4), np.exp(d * 26)) * (.55 + .45 * np.sin(u * (38 + 9 * i) + P.t * 2.2 + 3 * np.sin(u * 7 + P.t))) * np.clip(np.sin(u * pi), 0, 1) ** .7; k = np.clip(d * 1.7, 0, 1)[..., None]; o += f[..., None] * (np.array(col[0]) * (1 - k) + np.array(col[1]) * k) * 1.25
    s = Spr(np.dstack([np.clip(o[..., ::-1], 0, 255), np.zeros((m, n))]), True); s = Spr(cv2.resize(s.m[0], (int(w * z), int(h * z)), interpolation=cv2.INTER_CUBIC), True); blit(P.img, s, X, Y, 1, 0, a, add=1.)
# ------------------------------------------------ ganze Bildideen
@add
def bahn(P, x, y, R, tilt=.36, col=(150, 165, 235), a=.55, k=1., th=4):
    """gleichmaessig leuchtende Umlaufbahn (k < 1: waechst)"""
    q = np.array([P.xy(x + R * cs(i / 90 * 2 * pi * k), y + R * tilt * sn(i / 90 * 2 * pi * k))[:2] for i in range(91)]); x0, y0 = np.maximum(q.min(0).astype(int) - 14, 0); x1, y1 = q.max(0).astype(int) + 14; x1, y1 = min(W, x1), min(H, y1)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    L = np.zeros((y1 - y0, x1 - x0, 3), np.uint8); cv2.polylines(L, [np.int32((q - [x0, y0]) * 16)], False, tuple(float(c * a) for c in col[::-1]), th, cv2.LINE_AA, 4); r = P.img[y0:y1, x0:x1]; P.img[y0:y1, x0:x1] = cv2.add(cv2.add(r, cv2.GaussianBlur(L, (0, 0), 5)), L)
@add
def umlauf(P, x, y, zentrum, Rz, monde, tilt=.36, t0=None):
    """Umlaufbahnen mit richtiger Verdeckung. monde = [(name, bahnradius, groesse, umlaeufe_pro_sekunde, phase), ...]; Sterne als zentrum bekommen eine Korona"""
    k = 1. if t0 is None else back((P.t - t0) / .7, 1.3) if P.t > t0 else 0
    if k <= .01: return {}
    L = [(n, R * k, r * k, 2 * pi * (P.t * f + ph)) for n, R, r, f, ph in monde]; pos = {}
    for n, R, r, b in L: P.bahn(x, y, R, tilt)
    mal = lambda n, X, Y, r: P.planet(n, X, Y, r, lon=P.t * 25, lat=8, sun=(-60 if X > x else 60, 10) if zentrum.startswith(("sun", "stern")) else (-38, 22))
    for v in (0, 1):
        if v: P.sonne(x, y, Rz * k, zentrum) if zentrum.startswith(("sun", "stern")) else P.planet(zentrum, x, y, Rz * k, lon=P.t * 12, lat=8, sun=(-38, 22))
        for n, R, r, b in L:
            if (sn(b) > 0) == bool(v): X, Y = x + R * cs(b), y + R * tilt * sn(b); q = 1 + .16 * sn(b); mal(n, X, Y, r * q); pos[n] = (X, Y)
    return pos
@add
def vergleich(P, t0, dinge, y=1000, x0=90, x1=990, massstab=None, dt=.35, namen=True, t1=None):
    """Groessenvergleich im ECHTEN Massstab, stehen auf einer Linie. dinge = [(planetname, echter_durchmesser, 'Beschriftung', 'Zahl'), ...]"""
    D = [q[1] for q in dinge]; sp = 40; tb = [max(F(44).getlength(q[2]), F(36).getlength(q[3] or "")) if namen else 0 for q in dinge]; wd = lambda f: [max(d * f, b) for d, b in zip(D, tb)]; f = massstab or 640 / max(D)
    while not massstab and sum(wd(f)) + sp * (len(D) - 1) > x1 - x0 and f * max(D) > 60: f *= .97
    B_ = wd(f); X = (x0 + x1 - sum(B_) - sp * (len(D) - 1)) / 2
    for i, (n, d, tx, zahl) in enumerate(dinge):
        r = d * f / 2; k = _inout(P.t, t0 + i * dt, t1, .5); X += B_[i] / 2
        if k > .01:
            yy = y - r - 26 * abs(sn((P.t - t0 - i * dt) * 7)) * math.exp(-max(0, P.t - t0 - i * dt) * 2.2); P.planet(n, X, yy, max(2, r * k), lon=P.t * 14 + i * 60, lat=8, sun=(-38, 22), glow=None)
            if namen: P.label(tx, X, y + 48, 44, (255, 240, 220), t0 + i * dt + .15, t1); zahl and P.label(zahl, X, y + 96, 36, (255, 196, 110), t0 + i * dt + .3, t1)
        X += B_[i] / 2 + sp
@add
def balken(P, t0, werte, texte, namen, y=1040, hoehe=560, breite=150, farben=None, x0=150, x1=930, dt=.22, dauer=.8, t1=None):
    """3D-Balkendiagramm (echte Verhaeltnisse). werte = Zahlen, texte = Text auf dem Balken, namen = darunter"""
    n = len(werte); mx = max(werte)
    for i, (w, tx, nm) in enumerate(zip(werte, texte, namen)):
        x = x0 + (x1 - x0) * (i + .5) / n; e = P.t - t0 - i * dt
        if e <= 0 or (t1 and P.t > t1 + .25): continue
        h = max(10, hoehe * w / mx * back(e / dauer, 1.2)) * (1 if not t1 or P.t < t1 else 1 - ein((P.t - t1) / .25)); fb = (farben or ["blau"] * (n - 1) + ["orange"])[i]; hell, dk = FARBE[fb]; X, Y, z = P.xy(x, y); b = breite * z; h *= z; T_ = b * .22
        for (p, c) in (([(X + b / 2, Y), (X + b / 2 + T_, Y - T_ * .6), (X + b / 2 + T_, Y - h - T_ * .6), (X + b / 2, Y - h)], tuple(v * .62 for v in hell)), ([(X - b / 2, Y - h), (X - b / 2 + T_, Y - h - T_ * .6), (X + b / 2 + T_, Y - h - T_ * .6), (X + b / 2, Y - h)], tuple(min(255, v * 1.18 + 24) for v in hell)), ([(X - b / 2, Y), (X + b / 2, Y), (X + b / 2, Y - h), (X - b / 2, Y - h)], hell)): cv2.fillPoly(P.img, [np.int32(np.array(p) * 16)], tuple(float(v) for v in c[::-1]), cv2.LINE_AA, 4)
        q = P.img[max(0, int(Y - h)):max(0, int(Y)), max(0, int(X - b / 2)):max(0, int(X - b / 2 + b * .16))]
        if q.size: q[:] = cv2.add(q, np.full_like(q, 34))
        P.tag(tx, x + T_ / 2, y - h / z - T_ * .6 - 58, 46, "dunkel", t0 + i * dt + .25, t1); P.label(nm, x, y + 46, 42, (255, 240, 220), t0 + i * dt, t1)
@add
def zeitstrahl(P, t0, marken, y=1000, x0=130, x1=950, t1=None):
    """Zeitachse: marken = [(zeit_im_video, 'Jahr', 'Text' oder '', requisite oder None, groesse), ...]; der Punkt laeuft mit"""
    n = len(marken); XS = [x0 + (x1 - x0) * i / max(1, n - 1) for i in range(n)]; k = 0.
    for i in range(1, n): k += eout((P.t - marken[i][0] + .45) / .45, 2) if P.t > marken[i][0] - .45 else 0
    X = lerp(XS[int(min(k, n - 1))], XS[min(n - 1, int(k) + 1)], k - int(min(k, n - 1))) if k < n - 1 else XS[-1]
    if P.t < t0 or (t1 and P.t > t1): return
    q = eout((P.t - t0) / .4); P.trail([(x0, y), (x0 + (x1 - x0) * q, y)], (120, 100, 90), 9, 1); P.trail([(x0 - 30 + (X - x0) * j / 12, y) for j in range(13)], (70, 170, 255), 14)
    for (tm, jahr, tx, rq, sc), x in zip(marken, XS):
        on = P.t > tm - .02; xx, yy, z = P.xy(x, y); cv2.circle(P.img, (int(xx * 16), int(yy * 16)), int((17 if on else 11) * z * 16), (60, 160, 255) if on else (190, 170, 160), -1, cv2.LINE_AA, 4)
        if on: P.tag(jahr, x, y + 72, 44, "orange", tm, t1); rq and P.p(rq, x, y - 60, sc, tm, t1, anchor="foot", inn="drop"); tx and P.label(tx, x, y + 136, 36, (255, 240, 220), tm + .1, t1)
@add
def countdown(P, t0, n, schritt=1., x=540, y=640, em=420, style="gold", ende=None):
    """grosse Zahl zaehlt herunter, jede Zahl knallt herein; ende = Wort bei 0"""
    e = P.t - t0; i = int(e // schritt)
    if e >= 0 and i < n: P.halo(x, y, 420, (255, 170, 70), .5 * math.exp(-(e % schritt) * 3)); P.word(str(n - i), x, y, em * (1 + .25 * math.exp(-(e % schritt) * 9)), t0 + i * schritt - .3, None, style, 0, "pop")
    elif e >= 0 and ende: P.word(ende, x, y, em * .62, t0 + n * schritt, t0 + n * schritt + 1.6, style, .03, "pop"); P.burst(x, y, t0 + n * schritt, 40, "spark", 700, 1.)
@add
def reise(P, t0, t1, von, nach, ding="rakete_flug", sc=.5, bogen=-260, rot0=None, spur=(110, 200, 255)):
    """ein Ding fliegt im Bogen von (x,y) nach (x,y); dreht sich in Flugrichtung (Raketen zeigen nach oben). Rueckgabe: Position"""
    pt = lambda q: (lerp(von[0], nach[0], q), lerp(von[1], nach[1], q) + bogen * 4 * q * (1 - q)); q = ss(t0, t1, P.t)
    if P.t < t0 - .3 or P.t > t1 + .3: return pt(q)
    P.trail([pt(max(0, q - .30 + .03 * i)) for i in range(11)], spur[::-1], 16); a, b = pt(q), pt(min(1, q + .02)) if q < .98 else pt(q); c = pt(max(0, q - .02)); wi = math.degrees(math.atan2(b[1] - c[1], b[0] - c[0])) + 90 if rot0 is None else rot0; P.p(ding, a[0], a[1], sc, t0 - .3, t1, rot=wi if q > 0 else (math.degrees(math.atan2(pt(.03)[1] - von[1], pt(.03)[0] - von[0])) + 90 if rot0 is None else rot0)); return a
@add
def fuellen(P, t0, x, y, R, n, ding="earth", r=None, dauer=1.6, seed=1):
    """viele kleine Kugeln fallen in eine grosse (z. B. 1300 Erden in Jupiter): zeichnet nur die kleinen, vorher P.planet fuer die grosse"""
    g = np.random.default_rng(seed); r = r or R / (n ** .5) * .9; P_ = []; 
    for i in range(n): b = i * 2.39996; q = math.sqrt((i + .5) / n) * (R - r); P_.append((x + q * cs(b), y + q * sn(b)))
    P_.sort(key=lambda p: -p[1])
    for i, (a, b) in enumerate(P_):
        e = P.t - t0 - dauer * i / n
        if e > 0: f = min(1, e / .38); P.planet(ding, a, b - 900 * (1 - f * f), r, lon=(i * 47) % 360, lat=8, sun=(-38, 22))
@add
def gegen(P, t0, links, rechts, t1=None, y=620, vs="VS"):
    """Duell-Bild: links/rechts = (Text, 'farbe'); Inhalt selbst links (x~290) und rechts (x~790) zeichnen, danach diesen Aufruf"""
    if P.t < t0 or (t1 and P.t > t1): return
    k = back((P.t - t0) / .4, 1.5); X, Y, z = P.xy(540, 700); P.trail([(585, 250 + 850 * (1 - k)), (495, 1130)], (230, 240, 255), 12); P.tag(links[0], 285, 330, 52, links[1], t0, t1); P.tag(rechts[0], 795, 330, 52, rechts[1], t0 + .12, t1); P.tag(vs, 540, y, 70, "rot", t0 + .25, t1, rot=-6 + 3 * sn(P.t * 3))
@add
def skala(P, t0, werte, zeiger, x=860, y0=1050, y1=360, farben=((60, 130, 255), (255, 80, 50)), t1=None, lage=-1):
    """senkrechte Skala (Temperatur, Hoehe, Tiefe): werte = [(anteil 0..1, 'Text'), ...]; zeiger = Anteil 0..1 (z. B. mit ss() bewegen)"""
    k = _inout(P.t, t0, t1)
    if k < .02: return
    n = 60; w = 26
    for i in range(n): q = i / n; a, b = P.xy(x, lerp(y0, y1, q * k)), P.xy(x, lerp(y0, y1, (q + 1 / n) * k)); c = [lerp(farben[0][j], farben[1][j], q) * (1 if q <= zeiger else .30) for j in (2, 1, 0)]; cv2.line(P.img, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), c, int(w * a[2]), cv2.LINE_AA)
    for q, tx in werte: P.label(tx, x + lage * (44 + F(36).getlength(tx) / 2), lerp(y0, y1, q), 36, (255, 240, 220), t0 + .2 + q * .3, t1)
    yy = lerp(y0, y1, zeiger * k); P.halo(x, yy, 90, (255, 230, 170), .9); X, Y, z = P.xy(x, yy); cv2.circle(P.img, (int(X), int(Y)), int(25 * z), (255, 255, 255), -1, cv2.LINE_AA); cv2.circle(P.img, (int(X), int(Y)), int(16 * z), (50, 140, 255), -1, cv2.LINE_AA)
@add
def regen(P, ding, t0, t1, n=26, sc=.3, seed=2, tempo=900, rot=True, y1=1250):
    """Requisiten regnen durchs Bild (Muenzen, Tropfen, Fragezeichen ...)"""
    g = np.random.default_rng(seed); pr = prop(ding)
    for i in range(n):
        s, x, q, r = g.uniform(t0, t1), g.uniform(40, 1040), g.uniform(.6, 1.3), g.uniform(-1, 1); y = -120 + (P.t - s) * tempo * q
        if P.t > s and y < y1 + 200: P.p(ding, x, y, sc * q, phase=float(i) * .13, rot=r * (P.t - s) * 90 if rot else 0, sh=.2, a=1 - ss(y1, y1 + 150, y))
@add
def lupe_auf(P, t0, x, y, R, t1=None):
    """Lupe faehrt heran und bleibt ueber (x, y); Rueckgabe Radius des Glases (dort das Grosse zeichnen, vor diesem Aufruf)"""
    k = _inout(P.t, t0, t1, .5); P.p("lupe", x + R * .16 + 260 * (1 - min(1, k)), y - R * -.10 + 200 * (1 - min(1, k)), 2.55 * R / prop("lupe")["spr"][0].w, t0, t1) if k > .01 else None; return R * k
@add
def stempel(P, txt, x, y, t0, t1=None, farbe="rot", sz=84, rot=-12):
    """Stempel knallt aufs Bild"""
    e = P.t - t0
    if e < 0 or (t1 and P.t > t1 + .2): return
    k = 1 + 1.6 * max(0, 1 - e / .13) ** 2; a = cl(e / .06) * (1 if not t1 or P.t < t1 else 1 - (P.t - t1) / .2); s = _tafel(txt, farbe, sz, 0, .3); X, Y, z = P.xy(x, y); blit(P.img, s, X, Y, z * k / s.q, rot, a)
    P.burst(x, y, t0 + .10, 16, "spark", 420, .5, 4)
@add
def bildschirm(P, t0, x, y, w, h, fn, t1=None, farbe=(16, 28, 48)):
    """Monitor-Rahmen mit eigenem Inhalt: fn(P) zeichnet innerhalb (Koordinaten wie sonst), Rest wird abgeschnitten"""
    k = _inout(P.t, t0, t1)
    if k < .02: return
    X, Y, z = P.xy(x, y); w2, h2 = w * z * k / 2, h * z * k / 2; r = [int(v) for v in (X - w2, Y - h2, X + w2, Y + h2)]; cv2.rectangle(P.img, (r[0] - 22, r[1] - 22 + 10), (r[2] + 22, r[3] + 22 + 14), (40, 26, 22), -1, cv2.LINE_AA); cv2.rectangle(P.img, (r[0] - 20, r[1] - 20), (r[2] + 20, r[3] + 20), (206, 196, 190), -1, cv2.LINE_AA); a = max(0, r[1]), min(H, r[3]), max(0, r[0]), min(W, r[2])
    if a[1] > a[0] and a[3] > a[2]:
        alt = P.img.copy(); P.img[a[0]:a[1], a[2]:a[3]] = farbe[::-1]; fn(P); neu = P.img[a[0]:a[1], a[2]:a[3]].copy(); neu[::4] = (neu[::4] * .86).astype(np.uint8); P.img[:] = alt; P.img[a[0]:a[1], a[2]:a[3]] = neu
@add
def folge_schild(P, x, y, t0, dauer=2.2, sz=46, txt="Mehr davon?\nFolge astroox", farbe="orange"):
    """Bitte ums Folgen, nur im Bild (Regel «Folgen, Liken, Kommentieren» in FACTORY.md): Schild am Stiel neben Oxi. (x, y) = Mitte der Tafel, t0 = Auftritt; Stiel reicht bis unter Oxis Hand. Nie sprechen, hoechstens einmal pro Short."""
    t1 = t0 + dauer; k = _inout(P.t, t0, t1)
    if k <= .01: return
    X, Y, z = P.xy(x, y + 4 * sn(P.t * 3)); w = 3.5 * sn((P.t - t0) * 5) * math.exp(-(P.t - t0) * 1.3); L = sz * 5.2 * z * k; q = math.radians(w)
    a = (int(X), int(Y)); b = (int(X - L * sn(q)), int(Y + L * cs(q)))
    for c, br, dx in (((52, 74, 112), .30, 0), ((96, 134, 186), .13, -.06)): cv2.line(P.img, (a[0] + int(dx * sz * z), a[1]), (b[0] + int(dx * sz * z), b[1]), c, max(2, int(sz * br * z * k)), cv2.LINE_AA)
    P.tag(txt, x, y + 4 * sn(P.t * 3), sz, farbe, t0, t1, rot=w)
