"""3D-Planeten fuer die astroox-Fabrik: schneller C-Raytracer (c/planet.c) + Texturen.

    from planets import render_planet, texture
    img = render_planet("mars", cam_dist=3.2, cam_lon=20, cam_lat=10, sun_lon=-60, fov=34, size=(1080,1920))

Texturen: Erde aus factory/blender/textures (three-globe, Lizenz dort), alle anderen werden hier
prozedural erzeugt (keine KI, keine fremden Bilder) und in factory/assets/3d/planets/ zwischengespeichert.
Der Sternenhimmel kommt aus sky.npy (aus factory/blender/textures/sky.exr, siehe README).
"""
import os, math, ctypes, subprocess
import numpy as np, cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
TEX = os.path.join(REPO, "factory", "blender", "textures")
CACHE = os.path.join(REPO, "factory", "assets", "3d", "planets")
SO = os.path.join(HERE, "c", "planet.so")
if not os.path.exists(SO):
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-shared", "-fPIC", os.path.join(HERE, "c", "planet.c"), "-o", SO, "-lm"], check=True)
L = ctypes.CDLL(SO)
c_ = np.ascontiguousarray

_sky = None
def sky():
    global _sky
    if _sky is None:
        p = "/home/claude/v2/sky.npy"
        if not os.path.exists(p):
            os.environ["OPENCV_IO_ENABLE_OPENEXR"] = "1"
            s = cv2.imread(os.path.join(TEX, "sky.exr"), cv2.IMREAD_UNCHANGED)[..., 2::-1].astype(np.float32)
            os.makedirs(os.path.dirname(p), exist_ok=True); np.save(p, s)
        s = np.load(p, mmap_mode="r")
        s = s[::2, ::2]   # 4096x2048 reicht fuer 1080x1920
        _sky = c_((s * .30 + np.clip(s - .22, 0, None) * 1.1).astype(np.float32))
    return _sky

# ------------------------------------------------------------------ procedural textures
TW, TH = 4096, 2048
_la = np.linspace(np.pi / 2, -np.pi / 2, TH)[:, None]; _lo = np.linspace(-np.pi, np.pi, TW, endpoint=False)[None]
_P = np.stack([np.cos(_la) * np.cos(_lo), np.cos(_la) * np.sin(_lo), np.sin(_la) * np.ones_like(_lo)], -1).astype(np.float32)

def fbm(seed, oct=7, base=2.0, gain=.55, warp=0.0):
    rng = np.random.default_rng(seed); n = np.zeros((TH, TW), np.float32); amp = 1; fr = base
    for o in range(oct):
        for _ in range(7):
            k = rng.normal(size=3).astype(np.float32); k /= np.linalg.norm(k)
            n += amp * np.sin((_P @ k) * fr * (1.5 + rng.random()) + rng.random() * 6.28 + warp * n) / 5
        amp *= gain; fr *= 2.0
    n -= n.min(); n /= n.max(); return n

def crater_field(seed, count=260, rmin=.006, rmax=.09, keep=None):
    """Hoehenfeld (-1..1) und helle Strahlen-Krater; nur lokale Fenster, darum schnell"""
    rng = np.random.default_rng(seed); h = np.zeros((TH, TW), np.float32); ray = np.zeros((TH, TW), np.float32)
    for i in range(count):
        c = rng.normal(size=3); c /= np.linalg.norm(c); r = rmin * (rmax / rmin) ** (rng.random() ** 2.6); la0 = math.asin(c[2]); lo0 = math.atan2(c[1], c[0])
        y0 = int((np.pi / 2 - la0 - 3 * r) / np.pi * TH); y1 = int((np.pi / 2 - la0 + 3 * r) / np.pi * TH) + 1; y0, y1 = max(0, y0), min(TH, y1); half = min(TW // 2, int(3 * r / max(.05, math.cos(la0)) / (2 * np.pi) * TW) + 2)
        xs = (np.arange(-half, half) + int((lo0 + np.pi) / (2 * np.pi) * TW)) % TW; P = _P[y0:y1][:, xs]; d = np.arccos(np.clip(P @ c.astype(np.float32), -1, 1)) / r
        if keep is not None and not keep(lo0, la0): continue
        bowl = np.where(d < 1, -(1 - d ** 2) * .9, 0); rim = np.exp(-((d - 1.0) / .16) ** 2) * .55; peak = np.exp(-(d / .16) ** 2) * .35 * (r > .035)
        h[np.ix_(range(y0, y1), xs)] += (bowl + rim + peak) * r * 12; ray[np.ix_(range(y0, y1), xs)] += np.exp(-(np.maximum(0, d - .9)) * 1.6) * (rng.random() < .16)
    return h, np.clip(ray, 0, 1)
def craters(img, seed, count=260, rmin=.006, rmax=.09, depth=.35, keep=None):
    h, ray = crater_field(seed, count, rmin, rmax, keep); img = img * (1 + .10 * np.clip(h, -1, 1)[..., None]) * (1 + .22 * ray[..., None]); craters.h = h; return np.clip(img, 0, 255), h

def ramp(v, stops):
    xs = [s[0] for s in stops]; out = np.zeros(v.shape + (3,), np.float32)
    for k in range(3): out[..., k] = np.interp(v, xs, [s[1][k] for s in stops])
    return out

def bands(seed, nb=26, turb=.08):
    rng = np.random.default_rng(seed); n = fbm(seed + 1, 6, 3.0, .55)
    lat = (_la / (np.pi / 2)) * np.ones_like(_lo) + turb * (n - .5) * 2 + .02 * np.sin(_lo * 6 + n * 8)
    prof = np.interp(np.linspace(-1, 1, 400), np.linspace(-1, 1, nb), rng.random(nb))
    return np.interp(lat, np.linspace(-1, 1, 400), prof), n

def make(name):
    if name == "earth":
        return None
    if name == "moon":
        n = fbm(3, 7, 2.0); base = ramp(n, [(0, (70, 70, 74)), (.45, (128, 126, 124)), (.62, (150, 148, 145)), (1, (190, 188, 184))])
        mare = np.clip((fbm(4, 4, 1.4) - .58) * 6, 0, 1)[..., None]; base = base * (1 - .45 * mare)
        img, _ = craters(base, 5, 420); return img
    if name == "mercury":
        n = fbm(13, 7, 2.2); base = ramp(n, [(0, (80, 72, 66)), (.5, (140, 128, 118)), (1, (190, 178, 165))])
        img, _ = craters(base, 15, 520, depth=.45); return img
    if name == "mars":
        n = fbm(23, 8, 2.0, warp=.6); dark = np.clip((fbm(24, 5, 1.6) - .55) * 4, 0, 1)
        base = ramp(n, [(0, (120, 50, 28)), (.5, (178, 86, 46)), (.75, (205, 120, 72)), (1, (226, 160, 112))]) * (1 - .38 * dark[..., None])
        img, _ = craters(base, 25, 160, rmax=.06, depth=.25)
        cap = np.clip((np.abs(np.sin(_la)) - .93 + .03 * fbm(26, 4)) * 30, 0, 1)[..., None] * np.ones((1, TW, 1))
        return img * (1 - cap) + 238 * cap
    if name == "venus":
        b, n = bands(33, 12, .35); n2 = fbm(34, 6, 2.5, warp=1.2)
        v = .55 * b + .45 * n2; return ramp(v, [(0, (196, 150, 90)), (.5, (226, 196, 140)), (1, (246, 228, 190))])
    if name == "jupiter":
        b, n = bands(43, 30, .07)
        img = ramp(b, [(0, (120, 82, 60)), (.35, (186, 140, 104)), (.55, (226, 206, 178)), (.75, (240, 228, 210)), (1, (176, 120, 84))])
        c = np.array([math.cos(math.radians(-22)) * math.cos(math.radians(40)), math.cos(math.radians(-22)) * math.sin(math.radians(40)), math.sin(math.radians(-22))], np.float32)
        d = np.arccos(np.clip(_P @ c, -1, 1)); e = np.clip(1 - d / .075, 0, 1) ** .7   # Grosser Roter Fleck
        return img * (1 - e[..., None]) + np.array([150, 70, 48]) * e[..., None]
    if name == "saturn":
        b, n = bands(53, 22, .04)
        return ramp(b, [(0, (170, 140, 100)), (.4, (208, 182, 136)), (.7, (232, 214, 172)), (1, (196, 166, 120))])
    if name == "uranus":
        b, n = bands(63, 8, .03); return ramp(.3 * b + .7 * n, [(0, (140, 206, 212)), (1, (176, 228, 230))])
    if name == "neptune":
        b, n = bands(73, 10, .06)
        img = ramp(.5 * b + .5 * n, [(0, (40, 78, 190)), (.6, (62, 110, 222)), (1, (120, 160, 240))])
        c = np.array([math.cos(math.radians(-20)), 0, math.sin(math.radians(-20))], np.float32)
        d = np.arccos(np.clip(_P @ c, -1, 1)); e = np.clip(1 - d / .06, 0, 1) ** .8
        return img * (1 - .6 * e[..., None]) + np.array([20, 30, 90]) * .6 * e[..., None]
    if name == "pluto":
        lo_, la_ = _lo * np.ones_like(_la), _la * np.ones_like(_lo); n = fbm(83, 8, 2.2, warp=.5); n2 = fbm(84, 7, 5.0)
        img = ramp(.65 * n + .35 * n2, [(0, (118, 70, 48)), (.35, (164, 110, 76)), (.6, (200, 152, 112)), (.8, (222, 186, 150)), (1, (238, 214, 186))])
        belt = np.clip(1 - np.abs(la_ + .12 + .12 * (n2 - .5)) / .34, 0, 1) ** .6 * np.clip((np.abs(lo_) - .75) / .35, 0, 1) * np.clip((n - .2) * 3, 0, 1)
        img = img * (1 - .58 * belt[..., None]) + np.array([92, 44, 34]) * .25 * belt[..., None]     # dunkler Guertel
        pole = np.clip((la_ - .95 + .1 * (n2 - .5)) * 4, 0, 1)[..., None]; img = img * (1 - .45 * pole) + np.array([226, 178, 110]) * .45 * pole
        def inheart(lo, la): x, z = lo / .043, (la - .16) / .043; t = np.linspace(0, 2 * np.pi, 80); return cv2.pointPolygonTest(np.float32(np.stack([16 * np.sin(t) ** 3, 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)], 1)), (float(x), float(z)), False) > 0
        img, h = craters(img, 85, 420, rmax=.055, keep=lambda lo, la: not inheart(lo, la))
        t = np.linspace(0, 2 * np.pi, 400); hx = 16 * np.sin(t) ** 3 * .043; hz = (13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)) * .043 + .16     # Herz: ca. 1600 von 2377 km breit
        poly = np.stack([(hx / np.cos(hz * .8) + np.pi) / (2 * np.pi) * TW, (np.pi / 2 - hz) / np.pi * TH], 1); m = np.zeros((TH, TW), np.uint8); cv2.fillPoly(m, [np.int32(poly * 16)], 255, cv2.LINE_AA, 4)
        m = m.astype(np.float32) / 255; dist = cv2.GaussianBlur(m, (0, 0), 7) + .16 * (n2 - .5) + .10 * (fbm(88, 5, 24.0) - .5); m = np.clip((dist - .5) * 9 + .5, 0, 1); soft = cv2.GaussianBlur(m, (0, 0), 16)
        rng = np.random.default_rng(9); pts = np.stack([rng.uniform(TW / 2 - 560, TW / 2 + 560, 260), rng.uniform(TH / 2 - 560, TH / 2 + 420, 260)], 1)     # Eis-Zellen (Sputnik Planitia)
        yy, xx = np.mgrid[TH // 2 - 600:TH // 2 + 460, TW // 2 - 600:TW // 2 + 600].astype(np.float32); d1 = np.full(xx.shape, 1e9, np.float32); d2 = d1.copy()
        for px, py in pts: d = np.hypot(xx - px, yy - py); d2 = np.where(d < d1, d1, np.minimum(d2, d)); d1 = np.minimum(d1, d)
        cell = np.zeros((TH, TW), np.float32); cell[TH // 2 - 600:TH // 2 + 460, TW // 2 - 600:TW // 2 + 600] = np.exp(-((d2 - d1) / 5.0) ** 2); cell = cv2.GaussianBlur(cell, (0, 0), 1.6)
        ice = ramp(n2, [(0, (226, 212, 196)), (.5, (246, 236, 222)), (1, (255, 250, 242))]) * (1 - .13 * cell[..., None]); ice = ice * (1 - .10 * np.clip((lo_ + .1) * 1.6, 0, 1)[..., None])
        img = img * (1 - m[..., None]) + ice * m[..., None]; edge = np.clip(1 - np.abs(soft - .5) * 3.2, 0, 1) * (1 - m); mount = fbm(89, 6, 14.0)
        make.h = h * (1 - m) + (n2 - .5) * .9 * (1 - m) + edge * (mount - .25) * 2.6 - .55 * soft - .10 * cell * m; return img
    if name == "oxi":     # Oxis eigener kleiner Planet
        b, n = bands(103, 14, .16); return ramp(.75 * b + .25 * n, [(0, (226, 92, 24)), (.4, (255, 142, 52)), (.7, (255, 206, 128)), (1, (255, 240, 214))])
    if name == "sun":
        n = fbm(93, 8, 6.0); g = fbm(94, 4, 40.0)
        return ramp(.6 * n + .4 * g, [(0, (220, 90, 10)), (.5, (255, 160, 40)), (1, (255, 230, 150))])
    raise KeyError(name)

PLANETS = {  # atmosphere colour, strength, flattening, rings, emissive
    "earth": dict(atm=(.22, .50, 1.15), a=1.0), "moon": dict(atm=(0, 0, 0), a=0, e=.42), "mercury": dict(atm=(0, 0, 0), a=0, e=.42),
    "mars": dict(atm=(.9, .45, .25), a=.25, e=.55), "venus": dict(atm=(1.0, .85, .5), a=.6, e=.38), "jupiter": dict(atm=(.8, .7, .55), a=.3, flat=.935, e=.42),
    "saturn": dict(atm=(.8, .7, .5), a=.25, flat=.902, rings=True, e=.45), "uranus": dict(atm=(.5, .9, 1.0), a=.5, e=.45), "neptune": dict(atm=(.3, .5, 1.2), a=.6, e=.55),
    "pluto": dict(atm=(.4, .55, 1.0), a=.15, e=.5), "oxi": dict(atm=(1.0, .6, .3), a=.4, e=.5), "sun": dict(atm=(1.6, .9, .3), a=1.4, emit=1.25),
}

_tex = {}
def texture(name):
    if name in _tex: return _tex[name]
    if name == "earth":
        day = c_(np.array(Image.open(os.path.join(TEX, "earth-blue-marble.jpg")).convert("RGB")))
        ngt = c_(np.array(Image.open(os.path.join(TEX, "earth-night.jpg")).convert("RGB")))
        a = np.array(Image.open(os.path.join(TEX, "clouds.png")).convert("RGBA")); cld = c_(a[..., 3] if a[..., 3].min() < 250 else a[..., 0])
        wat = c_(np.array(Image.open(os.path.join(TEX, "earth-water.png")).convert("L"))); top = c_(np.array(Image.open(os.path.join(TEX, "earth-topology.png")).convert("L")))
        _tex[name] = (day, ngt, cld, wat, top); return _tex[name]
    os.makedirs(CACHE, exist_ok=True); f = os.path.join(CACHE, f"{name}.jpg")
    if not os.path.exists(f):
        make.h = None; craters.h = None; im = make(name); Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(f, quality=92); h = make.h if make.h is not None else craters.h
        if h is not None: cv2.imwrite(os.path.join(CACHE, f"{name}_h.png"), np.clip(cv2.GaussianBlur(h.astype(np.float32), (0, 0), .8) * 60 + 128, 0, 255).astype(np.uint8))
    day = c_(np.array(Image.open(f).convert("RGB")))
    gray = cv2.cvtColor(day, cv2.COLOR_RGB2GRAY); hf = os.path.join(CACHE, f"{name}_h.png"); top = c_(cv2.imread(hf, 0)) if os.path.exists(hf) else c_(cv2.GaussianBlur(gray, (0, 0), 1.5))
    z1 = c_(np.zeros((8, 16), np.uint8))
    _tex[name] = (day, day, z1, c_(np.zeros_like(gray)), top); return _tex[name]

def _ringprof(seed=5, N=1400):
    x = np.linspace(0, 1, N); rng = np.random.default_rng(seed); nz = np.zeros(N)
    for o in range(4, 10): nz += np.interp(x, np.linspace(0, 1, 2 ** o), rng.normal(size=2 ** o)) / (1 + .55 * (o - 4))
    nz = (nz - nz.min()) / np.ptp(nz)
    A = [(0, 0), (.02, .2), (.24, .32), (.27, .85), (.64, .97), (.685, .95), (.692, .04), (.735, .04), (.742, .82), (.925, .74), (.93, .1), (.94, .7), (.985, .6), (1, 0)]
    al = np.interp(x, *zip(*A)) * (.45 + .55 * np.clip((nz - .25) * 2.2, 0, 1)); m = np.clip((nz - .3) * 2.2, 0, 1)[:, None]
    rc = np.array([.36, .27, .19]) * (1 - m) + np.array([.95, .84, .68]) * m
    return c_(np.concatenate([rc, al[:, None]], 1).astype(np.float32))
RP = _ringprof()

def nm(a): a = np.asarray(a, float); return a / np.linalg.norm(a)
def sph(lon, lat, r=1.0):
    lon, lat = map(math.radians, (lon, lat)); return np.array([math.cos(lat) * math.cos(lon), math.cos(lat) * math.sin(lon), math.sin(lat)]) * r
def look(pos, tgt, roll=0.0, up=(0, 0, 1)):
    f = nm(np.subtract(tgt, pos)); r = nm(np.cross(f, up)); u = np.cross(r, f); q = math.radians(roll)
    return f, r * math.cos(q) + u * math.sin(q), u * math.cos(q) - r * math.sin(q)

def render_planet(name, cam_dist=3.0, cam_lon=0.0, cam_lat=10.0, sun_lon=-60.0, sun_lat=12.0, fov=34.0, target=(0, 0, 0), roll=0.0,
                  spin=0.0, size=(1080, 1920), stars=.8, expo=1.0, rings=None, ring_alpha=1.0, pos=None):
    """BGR uint8 Bild. Planet hat Radius 1 im Ursprung; spin = Drehung in Umdrehungen (0..1)."""
    W, H = size; P = PLANETS[name]; day, ngt, cld, wat, top = texture(name)
    p = np.asarray(pos, float) if pos is not None else sph(cam_lon, cam_lat, cam_dist)
    b = look(p, target, roll); sun = nm(sph(sun_lon, sun_lat))
    ring = P.get("rings", False) if rings is None else rings
    pf = np.array([*p, *b[0], *b[1], *b[2], *sun, math.tan(math.radians(fov / 2)), spin, spin * 1.15, 0, 9, ring_alpha if ring else 0, stars,
                   1.0 if name == "earth" else 0.0, 0, 0, expo * P.get("e", 1.0), *P["atm"], P["a"], P.get("flat", 1.0), P.get("emit", 0.0),
                   1.0 if name == "earth" else 0.0, 1.0 if name == "earth" else 0.0, 1.24, 2.27], np.float32)
    out = np.empty((H, W, 3), np.uint8); g = lambda a: a.ctypes.data_as(ctypes.c_void_p); s = sky()
    L.render(g(pf), g(day), day.shape[1], day.shape[0], g(cld), cld.shape[1], cld.shape[0], g(wat), wat.shape[1], wat.shape[0], g(top), top.shape[1], top.shape[0],
             g(ngt), g(s), s.shape[1], s.shape[0], g(RP), RP.shape[0], W, H, g(out))
    return out

def project(P3, cam_dist=3.0, cam_lon=0.0, cam_lat=10.0, fov=34.0, target=(0, 0, 0), roll=0.0, size=(1080, 1920), pos=None):
    W, H = size; p = np.asarray(pos, float) if pos is not None else sph(cam_lon, cam_lat, cam_dist); b = look(p, target, roll)
    q = np.asarray(P3, float) - p; z = q @ b[0]; k = 1 / np.maximum(z, 1e-4) / math.tan(math.radians(fov / 2))
    return (q @ b[1]) * k * H / 2 + W / 2, H / 2 - (q @ b[2]) * k * H / 2, z
