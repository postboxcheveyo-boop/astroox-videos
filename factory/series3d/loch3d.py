"""Schwarzes Loch, echt gerechnet: Lichtstrahlen laufen durch die gekruemmte Raumzeit (Schwarzschild), davor die leuchtende Gasscheibe (Doppler: linke Seite heller).
  import loch3d;  loch3d.loch(P, x, y, r, neig=82, a=1., farbe="gold", rot=0., glut=1., scheibe=1.)
  r = Radius des dunklen Schattens in Bildpunkten (beliebig gross), neig = Blickwinkel (90 = genau von der Seite, 20 = fast von oben), farbe: gold rot blau rosa weiss
  loch3d.gesicht(P, x, y, r, "boese|sanft|schlaf|wow", look=(0, 0))   Gesicht auf dem Schatten
Die Strahlen werden pro Blickwinkel einmal gerechnet (rund 20 s) und in /home/claude/v2 abgelegt."""
import os, math, numpy as np, cv2, stage3d as S
from stage3d import Spr, blit, W, H
HW = 9.6; RI, RA = 3.0, 8.6; BS = 2.598       # Bildhaelfte, Scheibe innen/aussen, Schatten (in Horizontradien)
_tx, _bild = None, {}
def karte(neig, n):
    k = (83 if neig > 76 else round(neig), n)      # nahe beieinander liegende Winkel teilen sich eine Karte (Speicher)
    f = f"/home/claude/v2/loch_{k[0]}_{n}.npz"
    if not os.path.exists(f):
        D = 26.; i = math.radians(neig); cam = np.array([0, -D * math.sin(i), D * math.cos(i)], np.float64); vor = -cam / D; re = np.array([1., 0, 0]); ob = np.cross(re, vor); u = (np.arange(n) + .5) / n * 2 - 1; X, Y = np.meshgrid(u * HW, -u * HW); d = vor[None] * D + X.reshape(-1, 1) * re[None] + Y.reshape(-1, 1) * ob[None]; d /= np.linalg.norm(d, axis=1, keepdims=True); p = np.repeat(cam[None], n * n, 0); v = d.copy(); h2 = (np.cross(p, v) ** 2).sum(1); N = n * n; tref = np.zeros(N, np.int8); L = np.full((3, N, 3), np.nan, np.float32); tot = np.zeros(N, bool); idx = np.arange(N)
        for _ in range(1500):
            q, w, hh = p[idx], v[idx], h2[idx]; r = np.linalg.norm(q, axis=1); dt = np.clip((r - .9) * .10, .012, 1.0)[:, None]
            acc = lambda q: -1.5 * hh[:, None] * q / (np.linalg.norm(q, axis=1)[:, None] ** 5)
            k1 = acc(q); qm = q + w * dt / 2 + k1 * dt * dt / 8; k2 = acc(qm); qn = q + w * dt + k2 * dt * dt / 2; wn = w + (k1 + 4 * k2 + acc(qn)) / 6 * dt; c = (q[:, 2] * qn[:, 2] < 0)
            if c.any():
                j = np.nonzero(c)[0]; f_ = (q[j, 2] / (q[j, 2] - qn[j, 2]))[:, None]; m = q[j] + (qn[j] - q[j]) * f_; rr = np.hypot(m[:, 0], m[:, 1]); g = (rr > RI) & (rr < RA); j, m, rr = j[g], m[g], rr[g]; ii = idx[j]; o = tref[ii]; g = o < 3; ii, m, rr, o, j = ii[g], m[g], rr[g], o[g], j[g]; ph = np.arctan2(m[:, 1], m[:, 0]); be = np.sqrt(.5 / (rr - 1)); rv = wn[j] / np.linalg.norm(wn[j], axis=1)[:, None]; mu = -(-np.sin(ph) * rv[:, 0] + np.cos(ph) * rv[:, 1]); dop = np.sqrt(1 - 1.5 / rr) / (1 - be * mu) if True else 0; L[o, ii] = np.stack([rr, ph, dop], 1); tref[ii] += 1
            p[idx], v[idx] = qn, wn; rn = np.linalg.norm(qn, axis=1); tot[idx[rn < 1.02]] = True; idx = idx[(rn >= 1.02) & (rn < 34)]
            if not len(idx): break
        np.savez(f, L=L.reshape(3, n, n, 3), tot=tot.reshape(n, n))
    z = np.load(f); return z["L"], cv2.GaussianBlur(z["tot"].astype(np.float32), (0, 0), .8)
def _tex():      # Gasfaeden: Richtung lang, quer fein
    global _tx
    if _tx is None:
        g = np.random.default_rng(7); o = np.zeros((256, 2048), np.float32)
        for a, b, w_ in ((10, 24, .5), (24, 34, .9), (56, 60, 1.), (110, 110, .7)): q = g.random((a, b)).astype(np.float32); q = np.concatenate([q, q[:, :1]], 1); o += w_ * cv2.resize(q, (2049, 256), interpolation=cv2.INTER_CUBIC)[:, :2048]
        o = (o - o.min()) / (o.max() - o.min()); _tx = np.concatenate([o, o[:, :8]], 1)
    return _tx
FARB = dict(gold=((255, 236, 196), (255, 164, 62), (196, 64, 14)), rot=((255, 214, 190), (255, 92, 44), (150, 16, 14)), blau=((236, 246, 255), (104, 176, 255), (30, 60, 190)), rosa=((255, 232, 250), (255, 112, 190), (130, 26, 130)), weiss=((255, 255, 255), (226, 226, 246), (120, 120, 170)))
def bild(t, neig, n, farbe="gold", scheibe=1., glut=1., tempo=1.):
    T = _tex(); k = (83 if neig > 76 else round(neig), n); c0, c1, c2 = (np.array(c, np.float32) for c in FARB[farbe]); out = np.zeros((n, n, 3), np.float32); al = np.zeros((n, n), np.float32)
    if k not in _bild:
        L, tot = karte(neig, n); Z = []
        for o in range(3):
            r, ph, dop = L[o, ..., 0], L[o, ..., 1], L[o, ..., 2]; g = np.isfinite(r); r = np.where(g, r, RA); ph = np.where(g, ph, 0); dop = np.where(g, dop, 1); s = (r - RI) / (RA - RI); E = np.clip(s / .06, 0, 1) * np.clip((1 - s) / .55, 0, 1) ** 1.2 * (RI / r) ** 1.15 * np.clip(dop, .3, 1.9) ** 1.9 * g; Z.append(tuple(q.astype(np.float32) for q in (s * 255, ph / (2 * math.pi), E, 1.9 * r ** -1.5, cv2.GaussianBlur(g.astype(np.float32), (0, 0), .7) * np.clip((1 - s) / .35, 0, 1))))
        _bild[k] = (Z, tot)
    PER = 5.0; Z, tot = _bild[k]
    for o in (2, 1, 0):
        yy, ph, E, om, g = Z[o]; I = 0
        for b in (0, 1):
            u = (t * tempo / PER + b * .5) % 1; w_ = 1 - abs(2 * u - 1); X = ((ph - om * (u - .5) * PER * .9 + b * .37) % 1) * 2047; I = I + w_ * cv2.remap(T, X.astype(np.float32), yy.astype(np.float32), cv2.INTER_LINEAR)
        I = np.clip((I - .28) * 2.0, 0, 1.4) * .85 + .20; h = E * I * 2.1 * scheibe * glut; h3 = h[..., None]; col = np.where(h3 < .5, c2 + (c1 - c2) * np.clip(h3 / .5, 0, 1), c1 + (c0 - c1) * np.clip((h3 - .5) / .65, 0, 1)) * np.clip(h3 * 2.2, 0, 1); a = np.clip(g * np.clip(h * 2.4, 0, 1) * scheibe, 0, 1); out = out * (1 - a[..., None] * .82) + col; al = al * (1 - a) + a
    out *= 1; A = np.maximum(tot, al); return Spr(np.dstack([np.clip(out[..., ::-1], 0, 255), A * 255]), True)
def loch(P, x, y, r, neig=82, a=1., farbe="gold", rot=0., glut=1., scheibe=1., tempo=1., schein=.55, t=None):
    if r < 1 or a < .01: return
    X, Y, z = P.xy(x, y); n = 420 if r * z < 70 else 840 if r * z < 170 else 1300; c = FARB[farbe][1]; S.halo(P.img, X, Y, r * z * 5.2, c, schein * a * scheibe); sp = bild(P.t if t is None else t, neig, n, farbe, scheibe, glut, tempo); blit(P.img, sp, X, Y, r * z / (BS / HW * n / 2), rot, a)
def schatten(P, x, y, r, a=1., rand=(255, 190, 110), dick=10):      # nur der dunkle Ball mit Lichtring (fuer riesige Ansichten)
    X, Y, z = P.xy(x, y); r *= z; Q = 16
    if a > .98: cv2.circle(P.img, (int(X * Q), int(Y * Q)), int(r * Q), (6, 2, 4), -1, cv2.LINE_AA, 4)
    y0, y1, x0, x1 = 0, H, 0, W; Lr = np.zeros((H // 2, W // 2, 3), np.uint8)
    for d, k in ((dick * 5, .16), (dick * 2.2, .35), (dick, 1.)): cv2.circle(Lr, (int(X / 2 * Q), int(Y / 2 * Q)), int((r + d * .3) / 2 * Q), tuple(float(c * k * a) for c in rand[::-1]), max(1, int(d / 2)), cv2.LINE_AA, 4)
    cv2.add(P.img, cv2.resize(cv2.GaussianBlur(Lr, (0, 0), 3), (W, H), interpolation=cv2.INTER_LINEAR), P.img)
_g = {}
def gesicht(P, x, y, r, art="boese", look=(0, 0), a=1., auf=0.):
    """helle Augen auf dem dunklen Schatten; auf = Mund offen 0..1"""
    X, Y, z = P.xy(x, y); r *= z
    if r < 8: return
    n = 440; c = np.zeros((n, n, 4), np.uint8); m, R = n / 2, 190; Q = 16; bl = S.blink_at(P.t, 5) if art != "schlaf" else 0; I = lambda *v: tuple(int(q * Q) for q in v); we, dk, ro = (255, 250, 245, 255), (40, 18, 30, 255), (70, 60, 240, 255)
    for q in (-1, 1):
        ex, ey = m + q * R * .36, m - R * .10
        if art == "schlaf" or bl > .6: cv2.polylines(c, [np.int32([(ex + R * .17 * math.cos(b), ey + R * .10 * math.sin(b)) for b in np.linspace(.1, 3.04, 20)] * np.array([Q, Q]))], False, we, 13, cv2.LINE_AA, 4); continue
        ew, eh = (.20, .22) if art != "wow" else (.21, .27); cv2.ellipse(c, I(ex, ey), I(R * ew, R * eh * (1 - bl)), 0, 0, 360, we, -1, cv2.LINE_AA, 4); px, py = ex + look[0] * R * .08, ey + look[1] * R * .09 + R * .02; pr = .095 if art == "boese" else .125; cv2.circle(c, I(px, py), int(R * pr * Q), dk, -1, cv2.LINE_AA, 4); cv2.circle(c, I(px - R * .035, py - R * .04), int(R * .035 * Q), we, -1, cv2.LINE_AA, 4)
        if art == "boese": cv2.fillPoly(c, [np.int32(np.array([(ex - q * R * .30, ey - R * .02), (ex + q * R * .30, ey - R * .34), (ex + q * R * .22, ey - R * .46), (ex - q * R * .34, ey - R * .16)]) * Q)], (6, 2, 4, 255), cv2.LINE_AA, 4); cv2.line(c, I(ex - q * R * .26, ey - R * .03), I(ex + q * R * .27, ey - R * .29), (90, 150, 255, 255), 17, cv2.LINE_AA, 4)
        if art == "sanft": cv2.ellipse(c, I(ex + q * R * .16, ey + R * .30), I(R * .11, R * .06), 0, 0, 360, (150, 110, 255, 200), -1, cv2.LINE_AA, 4)
    my = m + R * .36
    if art == "boese":
        o = .10 + .20 * auf; p = [(m - R * .42, my - R * .05), (m + R * .42, my - R * .05), (m + R * .30, my + R * o), (m - R * .30, my + R * o)]; cv2.fillPoly(c, [np.int32(np.array(p) * Q)], (60, 40, 170, 255), cv2.LINE_AA, 4); k = 6
        for i in range(k): w_ = R * .84 / k; x0 = m - R * .42 + i * w_; cv2.fillPoly(c, [np.int32(np.array([(x0, my - R * .06), (x0 + w_, my - R * .06), (x0 + w_ / 2, my + R * .10)]) * Q)], we, cv2.LINE_AA, 4)
    elif art == "wow": cv2.ellipse(c, I(m, my + R * .04), I(R * .10, R * .14), 0, 0, 360, we, -1, cv2.LINE_AA, 4)
    else: cv2.polylines(c, [np.int32(np.array([(m + R * .17 * math.cos(b), my - R * .04 + R * .11 * math.sin(b)) for b in np.linspace(.15, 2.99, 20)]) * Q)], False, we, 12, cv2.LINE_AA, 4)
    blit(P.img, Spr(c), X, Y, r / R * .86, 0, a)
if __name__ == "__main__":
    import sys, time; ims = []
    for ne, fa in ((84, "gold"), (72, "blau"), (28, "rosa")):
        im = np.full((H, W, 3), (40, 18, 24), np.uint8); P = S.Pen(None, im, 1.3, (0, 0, 1, 0, 0)); t0 = time.time(); loch(P, 540, 500, 170, ne, farbe=fa); loch(P, 300, 1250, 40, ne, farbe=fa); t1 = time.time(); loch(P, 760, 1400, 90, ne, farbe=fa); print(ne, t1 - t0, time.time() - t1); gesicht(P, 540, 500, 170, ("boese", "sanft", "wow")[len(ims)]); gesicht(P, 760, 1400, 90, "schlaf"); ims.append(im)
    cv2.imwrite("/tmp/loch.jpg", cv2.resize(np.hstack(ims), None, fx=.55, fy=.55, interpolation=cv2.INTER_AREA))
