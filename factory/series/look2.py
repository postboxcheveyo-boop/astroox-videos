"""astroox Look 2.0 (Entscheid Nutzer 21.12.2026): hochwertiger, mit Tiefe und 3D.
Nur fuer NEUE Shorts (Datei <projekt>/look2.txt, von mkdur.py geschrieben). Fertige Videos rendern unveraendert.

Ebenen pro Bild:
  1. Hintergrund: Farbverlauf des Themas + langsam ziehender Nebel + echtes 3D-Sternfeld (Perspektive, Kamera fliegt)
     + schwebende Staub-/Lichtpartikel (Tiefe auch ohne Sterne) + weiches Licht hinter dem Motiv
  2. Inhalt: alles, was die Szene zeichnet, liegt auf einer eigenen Ebene. Diese Ebene ist eine 3D-Flaeche:
     sie kippt beim Szenenstart aus der Tiefe herein, die Kamera faehrt langsam heran, am Szenenende
     zoomt sie durch (Uebergang). Dazu ein weicher Schatten auf dem Hintergrund (schwebt).
  3. Oben drauf, ruhig: Fortschritt, Untertitel (Wort-im-Takt mit Glow), Oxi.
  4. Grading: Vignette + feine Koernung.
"""
import math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
_rng = np.random.default_rng(2026)

def _clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def _eo(t): t = _clamp(t); return 1 - (1 - t) ** 3
def _eio(t): t = _clamp(t); return t * t * (3 - 2 * t)
def _back(t, c=1.4):
    t = _clamp(t); return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

# ---------------------------------------------------------------- precomputed layers
def _noise(h, w, cells, seed):
    r = np.random.default_rng(seed).random((cells + 1, cells + 1)).astype(np.float32)
    return cv2.resize(r, (w, h), interpolation=cv2.INTER_CUBIC)
_NH, _NW = H // 4 + 160, W // 4 + 160                       # quarter size + room to pan
NEB = np.clip(sum(_noise(_NH, _NW, 3 * 2 ** o, 40 + o) / 2 ** o for o in range(4)) / 1.9, 0, 1)
NEB = np.clip((NEB - 0.35) / 0.65, 0, 1) ** 1.6              # patchy clouds
NEB2 = np.clip(sum(_noise(_NH, _NW, 2 * 2 ** o, 90 + o) / 2 ** o for o in range(3)) / 1.75, 0, 1) ** 2

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.47) / (H * 0.52)) ** 2)
VIGNETTE = (1 - 0.42 * np.clip(_r - 0.35, 0, 1) ** 1.5)[..., None].astype(np.float32)
_rr = np.sqrt(((xx - W / 2) / 520) ** 2 + ((yy - 900) / 560) ** 2)
SPOT = np.clip(1 - _rr, 0, 1) ** 2.2                          # soft light behind the subject
GRAIN = [(_rng.normal(0, 2.2, (H // 3, W // 3))).astype(np.float32) for _ in range(4)]   # light, so the files stay small
del yy, xx, _r, _rr

# 3D star field: points in a box in front of the camera (x, y in [-1, 1] * spread, z in (0.2, 4])
NS = 900
SX = _rng.uniform(-1.6, 1.6, NS); SY = _rng.uniform(-2.6, 2.6, NS); SZ = _rng.uniform(0.25, 4.0, NS)
SB = _rng.uniform(0.35, 1.0, NS); SP = _rng.uniform(0, 6.28, NS)
SC = np.where(_rng.random(NS) < 0.15, 1, 0)                 # 15 % slightly blue stars
# floating dust / bokeh particles (always, low alpha)
ND = 46
DX = _rng.uniform(0, W, ND); DY = _rng.uniform(0, H, ND); DZ = _rng.uniform(0.3, 1.0, ND); DR = _rng.uniform(3, 16, ND)

# ---------------------------------------------------------------- background
_starz = [0.0, None]
def star_offset(t, boost):
    """camera z travel: slow constant drift + extra speed around scene changes (warp)"""
    last = _starz[1]
    dt = 1 / 30 if last is None else max(0.0, min(0.2, t - last))
    _starz[0] += dt * (0.10 + 1.6 * boost); _starz[1] = t
    return _starz[0]

def background(base_rgb, t, top, bot, star_a, boost):
    """base_rgb: uint8 HxWx3 (theme gradient incl. backdrop). Returns uint8."""
    img = base_rgb.astype(np.float32)
    # nebula: two cloud layers panning in opposite directions, tinted by the theme
    ox = int(80 + 70 * math.sin(t * 0.05)); oy = int(80 + 70 * math.cos(t * 0.037))
    n1 = NEB[oy:oy + H // 4, ox:ox + W // 4]
    ox2 = int(80 - 60 * math.sin(t * 0.031)); oy2 = int(80 + 60 * math.sin(t * 0.043))
    n2 = NEB2[oy2:oy2 + H // 4, ox2:ox2 + W // 4]
    n1 = cv2.resize(n1, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    n2 = cv2.resize(n2, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    c1 = np.array(bot, np.float32) * 1.7 + 40; c2 = np.array(top, np.float32) * 0.6 + np.array([60, 30, 90], np.float32)
    img += n1 * (c1 - img) * (0.18 + 0.22 * star_a) + n2 * c2 * (0.10 + 0.15 * star_a)
    img += SPOT[..., None] * (np.array(bot, np.float32) * 0.55 + 28)
    # 3D stars
    if star_a > 0.03:
        z = (SZ - star_offset(t, boost) % 3.75)
        z = np.where(z < 0.25, z + 3.75, z)
        f = 520.0
        px = W / 2 + SX * f / z + 30 * math.sin(t * 0.11); py = H / 2 + SY * f / z
        vis = (px > -10) & (px < W + 10) & (py > -10) & (py < H + 10)
        size = np.clip(2.6 / z, 0.6, 5.0)
        bright = star_a * SB * np.clip(1.4 - z / 3.4, 0.15, 1.0) * (0.75 + 0.25 * np.sin(t * 2.2 + SP))
        layer = np.zeros((H, W, 3), np.float32)
        streak = 1 + 10 * boost
        for i in np.nonzero(vis)[0]:
            c = (255, 240, 225) if not SC[i] else (190, 215, 255)
            b = float(bright[i]); r = float(size[i])
            x, y = int(px[i]), int(py[i])
            if streak > 1.5:                                    # motion streaks during the warp
                dx, dy = (px[i] - W / 2) / max(z[i], 0.3) * 0.03 * streak, (py[i] - H / 2) / max(z[i], 0.3) * 0.03 * streak
                cv2.line(layer, (x, y), (int(x - dx), int(y - dy)), tuple(v * b for v in c), max(1, int(r)), cv2.LINE_AA)
            else:
                cv2.circle(layer, (x, y), max(1, int(round(r))), tuple(v * b for v in c), -1, cv2.LINE_AA)
        small = cv2.resize(layer, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        glow = cv2.resize(cv2.GaussianBlur(small, (0, 0), 2.2), (W, H), interpolation=cv2.INTER_LINEAR)
        img = img + layer + glow * 1.6
    # dust / bokeh (depth everywhere)
    dl = np.zeros((H // 4, W // 4, 3), np.float32)
    for i in range(ND):
        x = (DX[i] + t * 14 * DZ[i] + 40 * math.sin(t * 0.3 + i)) % W; y = (DY[i] - t * 22 * DZ[i]) % H
        cv2.circle(dl, (int(x / 4), int(y / 4)), max(1, int(DR[i] * DZ[i] / 4 + 1)), (255, 235, 210), -1, cv2.LINE_AA)
    dl = cv2.GaussianBlur(dl, (0, 0), 1.6)
    img += cv2.resize(dl, (W, H), interpolation=cv2.INTER_LINEAR) * (0.10 + 0.05 * (1 - star_a))
    return np.clip(img, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- 3D content plane
def plane_homography(rx, ry, s, tx=0.0, ty=0.0, cx=W / 2, cy=H * 0.47, f=2200.0):
    """homography that shows the content plane rotated by rx/ry (degrees) around (cx, cy), scaled by s"""
    a, b = math.radians(rx), math.radians(ry)
    R = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]]) @ \
        np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    src = np.array([[0, 0], [W, 0], [W, H], [0, H]], np.float32)
    dst = []
    for (x, y) in src:
        p = R @ np.array([(x - cx) * s, (y - cy) * s, 0.0])
        z = f + p[2]
        dst.append([cx + tx + p[0] * f / z, cy + ty + p[1] * f / z])
    return cv2.getPerspectiveTransform(src, np.array(dst, np.float32))

def camera(V, t, sc, idx):
    """3D pose of the content plane for this moment: entry tilt, slow push-in, exit zoom-through"""
    st, en = sc["start"], sc["end"]
    ke = _clamp((t - st) / 0.55); kx = _clamp((en - t) / 0.28) if idx < len(V.scenes) - 1 else 1.0
    prog = _clamp((t - st) / max(0.5, en - st))
    side = -1 if idx % 2 else 1
    ry = side * 16 * (1 - _eo(ke)) + 1.6 * math.sin(t * 0.45)
    rx = 9 * (1 - _eo(ke)) + 0.9 * math.sin(t * 0.33 + 1)
    s = (0.88 + 0.12 * _back(ke, 1.1)) * (1 + 0.045 * _eio(prog))
    s *= 1 + 0.16 * (1 - _eio(kx)) ** 2                       # exit: fly through
    alpha = _clamp((t - st) / 0.16) * (0.15 + 0.85 * _eio(kx / 0.8))
    tx = 10 * math.sin(t * 0.21); ty = 8 * math.cos(t * 0.17)
    boost = max(1 - _eo(ke / 0.8), (1 - _eio(kx)) if idx < len(V.scenes) - 1 else 0.0)
    return rx, ry, s, tx, ty, alpha, boost

def matte(black_rgb, white_rgb):
    """the scene is drawn twice (on black and on white, PIL blends correctly on RGB); from the difference we get
    the premultiplied colour and the alpha of everything the scene drew -> a clean, transparent content plane"""
    A = black_rgb.astype(np.float32); B = white_rgb.astype(np.float32)
    alpha = np.clip(1 - (B - A).mean(axis=2, keepdims=True) / 255, 0, 1)
    return np.concatenate([np.minimum(A, alpha * 255), alpha * 255], axis=2)   # premultiplied RGB + alpha, float32

def composite(bg_u8, content_pm, Hm, alpha):
    """warp the (premultiplied) content plane, drop a soft shadow on the background, blend"""
    warped = cv2.warpPerspective(content_pm, Hm, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = warped[..., 3:4] / 255 * alpha
    sh = cv2.resize(warped[..., 3], (W // 4, H // 4), interpolation=cv2.INTER_AREA) / 255
    sh = cv2.GaussianBlur(sh, (0, 0), 5)
    M = np.float32([[1, 0, 5], [0, 1, 9]])                    # shadow offset (quarter px)
    sh = cv2.warpAffine(sh, M, (W // 4, H // 4))
    sh = cv2.resize(sh, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * (0.42 * alpha)
    out = bg_u8.astype(np.float32) * (1 - sh)
    out = out * (1 - a) + warped[..., :3] * alpha
    return np.clip(out, 0, 255).astype(np.uint8)

def grade(rgb_u8, i):
    img = rgb_u8.astype(np.float32) * VIGNETTE
    # (film grain removed 21.12.2026: it made the files 5-7x bigger, over the 100 MB GitHub limit)
    # gentle contrast curve
    img = 255 * (np.clip(img, 0, 255) / 255) ** 1.04
    return np.clip(img, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- 3D extruded titles
def extruded(txt, font, face, depth=14, angle=(1.0, 1.25), side=(150, 90, 60)):
    """title sprite with a real-looking extrusion (stacked, darkened), top-lit face gradient and soft shadow"""
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    bb = tmp.textbbox((0, 0), txt, font=font)
    w, h = bb[2] - bb[0] + 60 + depth * 2, bb[3] - bb[1] + 70 + depth * 2
    ox, oy = 30 - bb[0], 26 - bb[1]
    sp = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
    ds.text((ox + depth * angle[0] + 6, oy + depth * angle[1] + 12), txt, font=font, fill=(0, 0, 0, 120))
    for k in range(depth, 0, -1):                             # extrusion, darker towards the back
        q = 0.45 + 0.4 * (1 - k / depth)
        ds.text((ox + k * angle[0], oy + k * angle[1]), txt, font=font, fill=tuple(int(c * q) for c in side) + (255,))
    mask = Image.new("L", (w, h), 0); ImageDraw.Draw(mask).text((ox, oy), txt, font=font, fill=255)
    grad = np.zeros((h, w, 4), np.uint8)
    yv = np.linspace(0, 1, h)[:, None]
    top = np.array([255, 252, 240]); bot = np.array(face[:3])
    grad[..., :3] = (top * (1 - yv[..., None] * 1.1).clip(0, 1) + bot * (yv[..., None] * 1.1).clip(0, 1)).astype(np.uint8)
    grad[..., 3] = 255
    sp.paste(Image.fromarray(grad, "RGBA"), (0, 0), mask)
    return sp, (ox, oy)

def stack_caption_glow(d, x, y, w, font, col):
    """soft glow behind the active caption word"""
    for r, a in ((16, 26), (9, 42)):
        d.rounded_rectangle([x - r, y - font.size * 0.62 - r * 0.4, x + w + r, y + font.size * 0.55 + r * 0.4], 18 + r, fill=col[:3] + (a,))

# ---------------------------------------------------------------- plastic shading of flat drawings (21.12.2026)
_LD = np.array([-0.52, -0.62, 0.59], np.float32); _LD /= np.linalg.norm(_LD)
def plastic(content_pm, strength=1.0):
    """Turns flat vector drawings into rounded, lit objects: a height field is built from the drawing's
    coverage (rounded towards the inside of every shape) and its dark outlines (grooves), lit from the
    top left with a soft highlight. Works on the premultiplied content plane, so every scene gets it."""
    h2, w2 = H // 2, W // 2
    a = cv2.resize(content_pm[..., 3], (w2, h2), interpolation=cv2.INTER_AREA) / 255
    lum = cv2.resize(content_pm[..., :3].mean(axis=2), (w2, h2), interpolation=cv2.INTER_AREA) / 255
    ink = np.clip((0.22 - lum / np.maximum(a, 1e-3)) / 0.22, 0, 1) * a          # dark outline strokes
    hgt = (0.42 * cv2.GaussianBlur(a, (0, 0), 2.5) + 0.30 * cv2.GaussianBlur(a, (0, 0), 9)
           + 0.35 * cv2.GaussianBlur(a, (0, 0), 26) - 0.20 * cv2.GaussianBlur(ink, (0, 0), 1.2))
    gx = cv2.Sobel(hgt, cv2.CV_32F, 1, 0, ksize=3) * 9.0
    gy = cv2.Sobel(hgt, cv2.CV_32F, 0, 1, ksize=3) * 9.0
    nz = 1.0 / np.sqrt(gx * gx + gy * gy + 1.0)
    lam = np.clip((-gx * _LD[0] - gy * _LD[1] + _LD[2]) * nz, 0, 1)
    fac = 1 + strength * 1.05 * (lam - _LD[2])                                  # flat areas keep their colour
    spec = strength * 0.30 * np.clip((lam - 0.86) / 0.14, 0, 1) ** 2            # soft highlight on the lit rims
    fac = cv2.resize(fac, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    spec = cv2.resize(spec * a, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    out = content_pm.copy()
    out[..., :3] = np.minimum(content_pm[..., :3] * fac + spec * 255 * (content_pm[..., 3:4] / 255), content_pm[..., 3:4])
    return out

def over(rgb_u8, layer_pm):
    """put a premultiplied layer (e.g. Oxi) on top without moving it"""
    a = layer_pm[..., 3:4] / 255
    return np.clip(rgb_u8.astype(np.float32) * (1 - a) + layer_pm[..., :3], 0, 255).astype(np.uint8)
