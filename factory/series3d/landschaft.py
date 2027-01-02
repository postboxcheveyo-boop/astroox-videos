"""Echte Kamerafluege im Raum, gerechnet fuer jedes Bild (Querformat, rund 0,5 s je Bild). Neu in planeten-k5 (2.1.2027).
    import landschaft as LS
    LS.wolken(P, pos, yaw, pitch, fov, zeit, ...)   Wolkenmeer von oben, auch mittendurch (pos = (x, y, z), Wolken bis z rund 2; yaw 0 = Blick nach +y)
    LS.duenen(P, pos, yaw, pitch, fov, zeit, ...)   Duenenland mit dunklem See
      bis=4.: nur die Wolken bis zu dieser Entfernung; nach einem Ding gezeichnet, steht es mitten in den Wolken (Ort im Bild: LS.punkt(...))
  Zeichnen nur das Land; den Himmel vorher malen. Farben (r, g, b)."""
import math, os, ctypes, numpy as np, cv2
import stage3d as S3
from cbuild import lib
L_ = None; _N = {}
_p = lambda a: a.ctypes.data_as(ctypes.c_void_p)
def _worley(n, z, seed):
    """umgekehrtes, kachelbares Worley-Rauschen n^3 mit z Zellen je Kante (Kugel-Waschen = Blumenkohl)"""
    from scipy.spatial import cKDTree
    r = np.random.default_rng(seed); g = np.stack(np.meshgrid(*[np.arange(z)] * 3, indexing="ij"), -1).reshape(-1, 3); q = (g + r.random(g.shape)) / z; Q = cKDTree(q, boxsize=1.0); a = (np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing="ij"), -1).reshape(-1, 3) + .5) / n; d = Q.query(a, workers=-1)[0].reshape(n, n, n) * z; return 1 - np.clip(d, 0, 1)
def _laden():
    global L_
    if L_ is not None: return
    L_ = ctypes.CDLL(lib("landschaft")); f = "/tmp/astroox_c/landschaft_6.npz"
    if not os.path.exists(f):
        v = .58 * _worley(128, 5, 1) + .27 * _worley(128, 11, 2) + .15 * _worley(128, 24, 3); v = (v - v.min()) / (v.max() - v.min()); r = np.random.default_rng(4); n = 1024; yy, xx = np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n, indexing="ij"); k = np.hypot(xx, yy)
        def rau(k0, e, s): q = np.random.default_rng(s); a = np.fft.ifft2(np.fft.fft2(q.standard_normal((n, n))) * np.where(k > 0, 1 / np.maximum(k, k0) ** e, 0)).real; return (a - a.mean()) / a.std()
        h = np.clip(.5 + .24 * rau(4, 2.6, 5), 0, 1); h = h ** 1.25
        # Duenen: lange Kaemme, leicht gewunden, steile Seite im Schatten; flache Senken mit See
        y, x = np.mgrid[0:n, 0:n] / n; w = 1.1 * rau(2, 3.0, 7); ph = 2 * np.pi * (11 * y + 3 * x) + w * 2.0; s = (ph / (2 * np.pi)) % 1; km = np.where(s < .74, (s / .74) ** 1.35, ((1 - s) / .26)); km = cv2.GaussianBlur(np.tile(km, (3, 3)), (0, 0), 2.2)[n:2 * n, n:2 * n]; gr = np.clip(.55 + .38 * rau(3, 2.8, 8), .08, 1.4); H = .85 * km * gr + .20 * rau(2, 3.0, 9)
        ripp = .004 * np.sin(2 * np.pi * (150 * y + 20 * x) + 3 * w); H = H + ripp; K = np.zeros((n, n), np.float32); q = np.random.default_rng(11)
        for i in range(0): R = q.uniform(3, 8) * (1 + .9 * (q.random() < .12)); X, Y = q.uniform(0, n, 2); yy_, xx_ = np.mgrid[int(Y - R - 1):int(Y + R + 2), int(X - R - 1):int(X + R + 2)]; d = np.hypot((xx_ - X) / R, (yy_ - Y) / R / .85); K[yy_ % n, xx_ % n] = np.maximum(K[yy_ % n, xx_ % n], np.sqrt(np.clip(1 - d * d, 0, 1)) * R / 7)
        K = cv2.GaussianBlur(K, (0, 0), 1.1); print('Seen: Hoehe bei 20 Prozent', np.percentile(H, [5, 20, 50, 95]).round(3)); np.savez(f, v=(v * 255).astype(np.uint8), h=h.astype(np.float32), H=H.astype(np.float32), K=K)
    D = np.load(f); _N.update({k: np.ascontiguousarray(D[k]) for k in D.files})
def _kam(pos, yaw, pitch, fov, roll=0.):
    a, b = math.radians(yaw), math.radians(pitch); v = np.array([math.sin(a) * math.cos(b), math.cos(a) * math.cos(b), math.sin(b)]); r = np.array([math.cos(a), -math.sin(a), 0]); o = np.cross(r, v); c, s = math.cos(math.radians(roll)), math.sin(math.radians(roll)); return list(pos) + list(v) + list(r * c + o * s) + list(o * c - r * s) + [math.tan(math.radians(fov / 2))]
def sonne(yaw, hoch): a, b = math.radians(yaw), math.radians(hoch); return [math.sin(a) * math.cos(b), math.cos(a) * math.cos(b), math.sin(b)]
def punkt(pos, yaw, pitch, fov, q, roll=0.):
    """Ort q im Raum -> Szenen-Koordinaten (x, y, Abstand)"""
    k = _kam(pos, yaw, pitch, fov, roll); d = np.array(q, float) - np.array(pos, float); v, r, o = (np.array(k[i:i + 3]) for i in (3, 6, 9)); z = d @ v; f = S3.H / 2 / k[12]; return 540 + f * (d @ r) / max(z, 1e-3), 825 - f * (d @ o) / max(z, 1e-3), z
def _legen(P, B, k):
    import planeten_k2 as K2
    B = cv2.resize(B, (S3.W, S3.H), interpolation=cv2.INTER_CUBIC); dx, dy = K2.schieb(P); dx, dy = int(dx) * (abs(dx) > 26), int(dy) * (abs(dy) > 26); W, H = S3.W, S3.H
    if abs(dx) >= W or abs(dy) >= H: return
    a, b, c, d = max(0, dx), min(W, W + dx), max(0, dy), min(H, H + dy); s = B[c - dy:d - dy, a - dx:b - dx]; al = cv2.merge([s[..., 3]] * 3); z = P.img[c:d, a:b]
    if k < .995: al = cv2.convertScaleAbs(al, alpha=k); s = cv2.convertScaleAbs(s, alpha=k)
    P.img[c:d, a:b] = cv2.add(cv2.multiply(z, cv2.bitwise_not(al), scale=1 / 255), s[..., :3])
_f3 = lambda *c: np.array([v for q in c for v in q[::-1]], np.float32)
def wolken(P, pos, yaw=0., pitch=-8., fov=46., zeit=0., licht=(206, 142, 86), schatten=(176, 104, 74), dunst=(255, 216, 164), so=(35, 24), weite=30., hoch=1.9, roll=0., k=1., q=2, roh=False, bis=0.):
    _laden(); w, h = S3.W // q, S3.H // q; c = np.array(_kam(pos, yaw, pitch, fov, roll) + sonne(*so) + [zeit, weite, hoch, bis], np.float32); o = np.empty((h, w, 4), np.uint8); L_.wolken(_p(o), w, h, _p(c), _p(_f3(licht, schatten, dunst)), _p(_N["v"]), 128, _p(_N["h"]), 1024)
    if roh: return o
    k > .01 and _legen(P, o, k)
def duenen(P, pos, yaw=0., pitch=-6., fov=46., zeit=0., licht=(255, 164, 74), schatten=(76, 38, 44), dunst=(222, 142, 78), see_=(24, 20, 38), spiegel=(236, 168, 108), so=(-35, 17), weite=18., pegel=.13, roll=0., k=1., q=1, roh=False):
    _laden(); w, h = S3.W // q, S3.H // q; c = np.array(_kam(pos, yaw, pitch, fov, roll) + sonne(*so) + [zeit, weite, pegel, 0], np.float32); o = np.empty((h, w, 4), np.uint8); L_.duenen(_p(o), w, h, _p(c), _p(_f3(licht, schatten, dunst, see_, spiegel)), _p(_N["H"]), 1024, _p(_N["K"]), 1024)
    if roh: return o
    k > .01 and _legen(P, o, k)
