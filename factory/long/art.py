"""Reusable artwork for the long videos: astronaut and spaceship (vector, cairo), planets and stars
(numpy sprites), galaxy, EHT-style rings, space backgrounds and cached black-hole views."""
import math, os, sys
import numpy as np, cv2, cairocffi as cairo
sys.path.insert(0, "/home/claude/fx/long"); sys.path.insert(0, "/home/claude/fx/long/bh")
from engine import W, H, Canvas, to_surface, rgb_to_bgra, clamp, lerp, eo, eio, GOLD, ORANGE, CREAM, RED, CYAN, WHITE
CACHE = "/home/claude/fx/long/cache"; os.makedirs(CACHE, exist_ok=True)

def _noise(h, w, ch, cw, seed):
    r = np.random.default_rng(seed).random((ch + 1, cw + 1)).astype(np.float32); r[:, -1] = r[:, 0]
    return cv2.resize(r, (w, h), interpolation=cv2.INTER_CUBIC)
def fbm(h, w, ch, cw, oct_, seed):
    return sum(_noise(h, w, ch * 2 ** o, cw * 2 ** o, seed + o) / 2 ** o for o in range(oct_)) / (2 - 2 ** (1 - oct_))

def cached(name, fn):
    p = f"{CACHE}/{name}.png"
    if os.path.exists(p): return cv2.cvtColor(cv2.imread(p, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    img = fn(); cv2.imwrite(p, cv2.cvtColor(img, cv2.COLOR_RGBA2BGRA)); return img

_surf = {}
def surf(name, fn):
    if name not in _surf: _surf[name] = to_surface(cached(name, fn))
    return _surf[name]

# ------------------------------------------------------------------ spheres
def sphere(size, tex_fn, glow_col, glow=0.25, lit=True, light=(-0.55, -0.45, 0.70), glow_amt=0.8, limb=0.35):
    r = size / 2 / (1 + glow); S = size
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    nx, ny = (xx - S / 2) / r, (yy - S / 2) / r; d2 = nx ** 2 + ny ** 2; inside = d2 < 1
    nz = np.sqrt(np.clip(1 - d2, 0, 1))
    lat = np.arcsin(np.clip(-ny, -1, 1)); lon = np.arctan2(nx, nz + 1e-6)
    col = tex_fn(lat, lon)  # HxWx3 0..1
    L = np.array(light, np.float32); L /= np.linalg.norm(L)
    if lit:
        lam = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1); col = col * ((0.06 + 1.0 * lam ** 0.9)[..., None])
    else:
        col = col * ((1 - limb) + limb * nz)[..., None]
    d = np.sqrt(d2); a = np.where(inside, 1.0, np.clip(1 - (d - 1) / glow, 0, 1) ** 2.2 * glow_amt)
    rgb = np.where(inside[..., None], col, np.array(glow_col, np.float32)[None, None])
    # antialiased edge
    edge = np.clip((1 - d) * r + 0.5, 0, 1); a = np.where(d < 1 + 1 / r, np.maximum(a, edge), a)
    return np.dstack([np.clip(rgb, 0, 1) * 255, a[..., None] * 255]).astype(np.uint8)

def tex_earth(lat, lon):
    u = ((lon / (2 * np.pi) + 0.5) * 1023).astype(int) % 1024; v = ((0.5 - lat / np.pi) * 511).astype(int).clip(0, 511)
    land = fbm(512, 1024, 3, 6, 6, 21)[v, u]; cl = fbm(512, 1024, 4, 8, 5, 77)[v, u]
    ocean = np.dstack([0.05 + 0.05 * land, 0.22 + 0.12 * land, 0.55 + 0.15 * land])
    green = np.dstack([0.18 + 0.25 * land, 0.42 + 0.2 * land, 0.16 + 0.05 * land])
    m = np.clip((land - 0.53) * 14, 0, 1)[..., None]; col = ocean * (1 - m) + green * m
    ice = np.clip((np.abs(lat) - 1.15) * 6, 0, 1)[..., None]; col = col * (1 - ice) + 0.95 * ice
    c = np.clip((cl - 0.55) * 3, 0, 0.85)[..., None]; return col * (1 - c) + 0.97 * c
def tex_star(pal):
    def f(lat, lon):
        u = ((lon / (2 * np.pi) + 0.5) * 1023).astype(int) % 1024; v = ((0.5 - lat / np.pi) * 511).astype(int).clip(0, 511)
        g = fbm(512, 1024, 8, 16, 6, 5)[v, u]
        p = np.array(pal, np.float32); x = np.clip(g, 0, 1) * (len(p) - 1); i0 = np.floor(x).astype(int).clip(0, len(p) - 2); fr = (x - i0)[..., None]
        return p[i0] * (1 - fr) + p[i0 + 1] * fr
    return f
def earth_s(): return surf("earth", lambda: sphere(700, tex_earth, (0.35, 0.6, 1.0), glow=0.08, glow_amt=0.7))
def giant_s(): return surf("giant", lambda: sphere(1000, tex_star([(0.55, 0.08, 0.02), (0.9, 0.25, 0.05), (1.0, 0.55, 0.15), (1.0, 0.8, 0.45)]), (1.0, 0.35, 0.1), glow=0.45, lit=False, glow_amt=0.75, limb=0.55))
def sun_s(): return surf("sun", lambda: sphere(700, tex_star([(0.95, 0.45, 0.05), (1.0, 0.7, 0.2), (1.0, 0.88, 0.5), (1.0, 0.97, 0.8)]), (1.0, 0.7, 0.25), glow=0.5, lit=False, glow_amt=0.8, limb=0.45))

# ------------------------------------------------------------------ galaxy
def _galaxy():
    S = 1600; yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); x, y = (xx - S / 2) / (S / 2), (yy - S / 2) / (S / 2)
    r = np.sqrt(x * x + y * y) + 1e-5; th = np.arctan2(y, x)
    n = fbm(S, S, 12, 12, 6, 31); n2 = fbm(S, S, 30, 30, 4, 47)
    arms = np.zeros_like(r)
    for k in range(2):
        ph = th - (np.log(r + 0.02) / 0.32) + k * np.pi
        arms += np.exp(-((np.angle(np.exp(1j * ph))) / 0.55) ** 2)
    disk = np.exp(-r / 0.38) * (0.35 + 1.25 * arms * (0.6 + 0.8 * n)) * np.clip(1.05 - r, 0, 1)
    dust = np.clip((n2 - 0.5) * 2.5, 0, 1) * np.exp(-((np.angle(np.exp(1j * (th - np.log(r + 0.02) / 0.32 + 0.45)))) / 0.35) ** 2) * (r > 0.12)
    bulge = np.exp(-(r / 0.10) ** 2) * 2.2 + np.exp(-(r / 0.22) ** 2) * 0.6
    I = disk * (1 - 0.65 * dust) + bulge
    col = np.dstack([0.55 + 0.45 * np.exp(-r / 0.25), 0.62 + 0.25 * np.exp(-r / 0.25), 0.95 - 0.45 * np.exp(-r / 0.2)]) * I[..., None]
    rng = np.random.default_rng(4)
    for _ in range(9000):
        rr = abs(rng.normal(0, 0.38)); tt = rng.uniform(0, 2 * np.pi); px, py = int(S / 2 + rr * S / 2 * math.cos(tt)), int(S / 2 + rr * S / 2 * math.sin(tt))
        if 0 <= px < S and 0 <= py < S: col[py, px] += rng.uniform(0.2, 1.2) * np.array([0.8, 0.85, 1.0])
    col = 1 - np.exp(-col * 1.6)
    a = np.clip(col.max(axis=2) * 1.6, 0, 1)
    return np.dstack([np.clip(col, 0, 1) * 255, a[..., None] * 255]).astype(np.uint8)
def galaxy_s(): return surf("galaxy", _galaxy)

# ------------------------------------------------------------------ EHT-like rings (illustrations)
def _ring(seed, asym_ang, knots):
    S = 520; yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); x, y = xx - S / 2, yy - S / 2
    r = np.sqrt(x * x + y * y); th = np.arctan2(y, x)
    ring = np.exp(-((r - 150) / 34) ** 2) * (1 + 0.85 * np.cos(th - asym_ang))
    if knots:
        for a0 in knots: ring += 0.9 * np.exp(-((r - 150) / 30) ** 2) * np.exp(-(np.angle(np.exp(1j * (th - a0))) / 0.35) ** 2)
    ring *= 0.85 + 0.3 * fbm(S, S, 6, 6, 3, seed)
    ring = cv2.GaussianBlur(ring, (0, 0), 9); ring /= ring.max()
    pal = np.array([(0, 0, 0), (0.45, 0.06, 0.0), (0.85, 0.32, 0.02), (1.0, 0.65, 0.15), (1.0, 0.95, 0.7)], np.float32)
    x_ = ring * 4; i0 = np.floor(x_).astype(int).clip(0, 3); f = (x_ - i0)[..., None]
    col = pal[i0] * (1 - f) + pal[i0 + 1] * f
    a = np.clip(ring * 2.2, 0, 1)[..., None]
    return np.dstack([col * 255, a * 255]).astype(np.uint8)
def m87_s(): return surf("ring_m87", lambda: _ring(5, math.pi / 2 + 0.2, None))
def sgra_s(): return surf("ring_sgra", lambda: _ring(9, 2.2, (0.2, 1.9, 3.6)))

# ------------------------------------------------------------------ backgrounds
_sky = None
def sky():
    global _sky
    if _sky is None:
        fn = "/home/claude/fx/long/bh/sky_8192.png"
        if not os.path.exists(fn):                    # fresh session: build the star texture once
            sys.path.insert(0, "/home/claude/fx/long/bh"); import bhrender; bhrender.sky_texture()
        _sky = cv2.imread(fn)   # BGR
    return _sky
_bgc = {}
def space_bg(t, region=0, drift=(6, 2), dim=1.0, tint=None):
    """star field crop of the sky texture (BGRA), slowly drifting"""
    if region not in _bgc:
        S = sky(); TH, TW = S.shape[:2]
        x0, y0 = [(5200, 1500), (300, 1800), (2600, 900), (6900, 2300)][region]
        crop = S[y0:y0 + 1300, x0:x0 + 2300].astype(np.float32)
        crop = cv2.resize(crop, (2300 * 1, 1300 * 1))
        crop = np.clip(crop * 1.25, 0, 255).astype(np.uint8)
        _bgc[region] = cv2.cvtColor(crop, cv2.COLOR_BGR2BGRA)
    b = _bgc[region]
    ox = int(150 + math.sin(t * 0.05) * 0 + (t * drift[0]) % 200); oy = int(100 + (t * drift[1]) % 100)
    out = b[oy:oy + H, ox:ox + W].copy()
    if dim != 1.0: cv2.multiply(out, (dim, dim, dim, 1.0), dst=out)
    if tint is not None:
        ov = np.full_like(out, 0); ov[..., 0], ov[..., 1], ov[..., 2] = tint[2] * 255, tint[1] * 255, tint[0] * 255
        cv2.addWeighted(out, 1, ov, 0.12, 0, dst=out); out[..., 3] = 255
    return out

def gradient_bg(top, bot):
    g = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    img = np.empty((H, W, 4), np.uint8)
    for c, (a, b) in enumerate(zip(top[::-1], bot[::-1])): img[..., c] = np.broadcast_to(((a + (b - a) * g) * 255).astype(np.uint8), (H, W))
    img[..., 3] = 255
    return img

_views = {}
VIEWS = {"far": (40, 6, 38, 0, 0, 0), "wide": (60, 9, 34, -9, 1, 0), "near": (16, 4, 64, 0, 0, 0),
         "edge": (6.5, 3, 92, 0, 6, 0), "top": (34, 62, 40, 0, 0, 0), "tilt": (26, 14, 50, 12, -2, -14)}
def bhview(name):
    if name not in _views:
        from bhrender import BHView
        _views[name] = BHView(name, W, H, *VIEWS[name])
    return _views[name]
def bh_bg(name, t, zoom=1.0, cx=0.5, cy=0.5, exposure=1.25, disk_gain=1.0, spin=6.0, sky_gain=1.0, rot=0.0):
    img = bhview(name).render(t, exposure=exposure, disk_gain=disk_gain, spin=spin, sky_gain=sky_gain)
    if zoom != 1.0 or rot != 0.0 or cx != 0.5 or cy != 0.5:
        M = cv2.getRotationMatrix2D((W * cx, H * cy), rot, zoom); M[0, 2] += W * (0.5 - cx); M[1, 2] += H * (0.5 - cy)
        img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return rgb_to_bgra(img)

# ------------------------------------------------------------------ astronaut (vector)
SUIT, SUIT2, VIS1, VIS2 = (0.95, 0.95, 0.97), (0.74, 0.76, 0.82), (1.0, 0.78, 0.30), (0.55, 0.30, 0.08)
def astronaut(cv, x, y, s=1.0, rot=0.0, sx=1.0, sy=1.0, wave=0.0, a=1.0, tint=None, tint_k=0.0, legs=0.0):
    """centre of the torso at (x, y); about 340*s px tall. sx/sy stretch (spaghetti) in the body frame."""
    if a <= 0.01: return
    c = cv.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * sx, s * sy)
    c.push_group()
    def col(rgb_):
        if tint is None or tint_k <= 0: return rgb_
        return tuple(lerp(rgb_[i], rgb_[i] * tint[i], tint_k) for i in range(3))
    def limb(x0, y0, x1, y1, w, cc):
        cv.line([(x0, y0), (x1, y1)], col(cc), w)
    # backpack
    cv.rrect(-62, -78, 62, 58, 18, fill=col(SUIT2))
    # legs
    for sgn in (-1, 1):
        kx = sgn * (24 + 6 * legs)
        limb(sgn * 22, 50, kx + sgn * 4, 112, 40, SUIT); limb(kx + sgn * 4, 112, sgn * 26, 150, 38, SUIT)
        cv.rrect(sgn * 26 - 24, 140, sgn * 26 + 24, 172, 12, fill=col((0.35, 0.36, 0.42)))
    # arms: left arm static, right arm waves
    limb(-50, -42, -84, 10, 34, SUIT); limb(-84, 10, -92, 52, 32, SUIT)
    cv.circle(-92, 60, 19, fill=col((0.82, 0.83, 0.88)))
    wa = -0.2 - 1.8 * wave
    ex, ey = 50 + 40 * math.sin(0.7 + wa * 0.4), -42 + 50 * math.cos(0.7 + wa * 0.4)
    hx, hy = ex + 44 * math.sin(1.0 + wa), ey + 44 * math.cos(1.0 + wa)
    limb(50, -42, ex, ey, 34, SUIT); limb(ex, ey, hx, hy, 32, SUIT); cv.circle(hx, hy, 19, fill=col((0.82, 0.83, 0.88)))
    # torso
    cv.rrect(-52, -66, 52, 70, 26, fill=col(SUIT))
    cv.rrect(-30, -30, 30, 14, 8, fill=col((0.82, 0.84, 0.9)))
    for i, cc in enumerate([(1, 0.3, 0.25), (0.3, 0.9, 0.5), (0.35, 0.7, 1.0)]): cv.circle(-16 + i * 16, -8, 5.5, fill=col(cc))
    cv.rrect(-52, 40, 52, 56, 6, fill=col((0.84, 0.86, 0.92)))
    # helmet
    cv.circle(0, -118, 62, fill=col(SUIT))
    g = cairo.LinearGradient(-40, -150, 30, -85)
    v1, v2 = col(VIS1), col(VIS2)
    g.add_color_stop_rgb(0, *v1); g.add_color_stop_rgb(1, *v2)
    cv.rrect(-44, -148, 44, -88, 28, fill=(0, 0, 0))
    cv.rrect(-41, -145, 41, -91, 26); c.set_source(g); c.fill()
    cv.line([(-26, -134), (-8, -140)], (1, 1, 1), 7, 0.75)
    # soft shading over the whole figure
    sh = cairo.LinearGradient(-90, -180, 90, 170)
    sh.add_color_stop_rgba(0, 1, 1, 1, 0.0); sh.add_color_stop_rgba(1, 0.1, 0.12, 0.25, 0.30)
    c.set_operator(cairo.OPERATOR_ATOP); c.set_source(sh); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def spaceship(cv, x, y, s=1.0, a=1.0, t=0.0):
    c = cv.c; c.save(); c.translate(x, y); c.scale(s, s); c.push_group()
    cv.glow(-215, 0, 90, (0.4, 0.8, 1.0), 0.8 * (0.85 + 0.15 * math.sin(t * 9)))
    c.new_path(); c.move_to(190, 0); c.curve_to(140, -58, 0, -70, -170, -52); c.line_to(-200, -30); c.line_to(-200, 30); c.line_to(-170, 52)
    c.curve_to(0, 70, 140, 58, 190, 0); c.close_path()
    g = cairo.LinearGradient(0, -70, 0, 70); g.add_color_stop_rgb(0, 0.9, 0.92, 0.98); g.add_color_stop_rgb(1, 0.45, 0.48, 0.58)
    c.set_source(g); c.fill()
    for sgn in (-1, 1):
        c.new_path(); c.move_to(-60, sgn * 45); c.line_to(-150, sgn * 120); c.line_to(-185, sgn * 118); c.line_to(-140, sgn * 40); c.close_path()
        cv.src((0.6, 0.63, 0.72)); c.fill()
    for i in range(4): cv.circle(40 + i * 34, -8, 11, fill=(1.0, 0.85, 0.45)); cv.glow(40 + i * 34, -8, 26, (1, 0.8, 0.4), 0.35)
    cv.rrect(-200, -24, -186, 24, 4, fill=(0.3, 0.32, 0.4))
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def clock(cv, x, y, r, ang, label, col=CREAM, a=1.0, sec_ang=None):
    cv.circle(x, y, r, fill=(0.06, 0.06, 0.12), a=0.85 * a, stroke=col, lw=6)
    for k in range(12):
        an = k / 12 * 2 * math.pi; r0 = r * (0.80 if k % 3 else 0.72)
        cv.line([(x + r0 * math.sin(an), y - r0 * math.cos(an)), (x + r * 0.9 * math.sin(an), y - r * 0.9 * math.cos(an))], col, 5 if k % 3 == 0 else 3, a)
    cv.line([(x, y), (x + r * 0.5 * math.sin(ang / 12), y - r * 0.5 * math.cos(ang / 12))], col, 9, a)
    cv.line([(x, y), (x + r * 0.75 * math.sin(ang), y - r * 0.75 * math.cos(ang))], col, 6, a)
    if sec_ang is not None: cv.line([(x, y), (x + r * 0.82 * math.sin(sec_ang), y - r * 0.82 * math.cos(sec_ang))], RED, 3, a)
    cv.circle(x, y, 9, fill=col, a=a)
    cv.text(label, x, y + r + 50, 38, "xb", col, a)
