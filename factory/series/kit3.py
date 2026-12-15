"""Helpers for the third batch: suns, stars, moons, auroras, galaxies."""
from kit import *
from vid_sonne import sun
from vid_schwarze_loecher import blackhole
from vid_jupiter import jup
from vid_mars import mars

# ---------- moon textures
_n = fbm((4, 8), 4, 1101)
TEX_EUROPA = palette_map(np.clip(_n, 0, 1), [[200, 180, 160], [220, 205, 185], [235, 225, 210], [245, 240, 230], [250, 248, 242]])
_rng = np.random.default_rng(1102)
_yy, _xx = np.mgrid[0:TH, 0:TW]
for _ in range(40):   # reddish crack lines
    x0, y0, a = _rng.random() * TW, _rng.random() * TH, _rng.random() * 3.14
    dist = np.abs((_xx - x0) * math.sin(a) - (_yy - y0) * math.cos(a))
    along = np.abs((_xx - x0) * math.cos(a) + (_yy - y0) * math.sin(a))
    m = (dist < 1.6) & (along < 40 + _rng.random() * 120)
    TEX_EUROPA[m] = TEX_EUROPA[m] * 0.4 + np.array([150, 80, 50]) * 0.6
TEX_ENCEL = palette_map(np.clip(fbm((6, 12), 4, 1201), 0, 1), [[200, 210, 220], [220, 228, 235], [235, 240, 245], [245, 248, 250], [252, 253, 255]])
_stripe = (np.abs(LAT + 0.75) < 0.05) & (np.sin(np.linspace(0, 40, TW))[None, :] > 0)
TEX_ENCEL[np.broadcast_to(_stripe, (TH, TW))] = np.array([120, 170, 210])
TEX_TITAN = band_tex([[190, 130, 50], [205, 145, 60], [215, 160, 75], [225, 175, 90], [232, 190, 110]], 1301, 6, 0.8, 0.15)
TEX_GANY = palette_map(np.clip(fbm((4, 8), 4, 1401), 0, 1), [[90, 80, 70], [120, 108, 95], [150, 140, 125], [185, 178, 165], [215, 210, 200]])
TEX_EXO = {
    "blue": band_tex([[20, 40, 120], [30, 70, 170], [50, 100, 200], [80, 140, 230], [120, 180, 250]], 1501, 10, 2.0, 0.3),
    "lava": palette_map(np.clip(fbm((6, 12), 4, 1502), 0, 1), [[30, 10, 5], [80, 20, 5], [180, 60, 10], [250, 140, 30], [255, 220, 120]]),
    "green": palette_map(np.clip(fbm((4, 8), 5, 1503), 0, 1), [[30, 70, 120], [40, 110, 150], [60, 140, 90], [120, 160, 90], [200, 200, 170]]),
    "dark": palette_map(np.clip(fbm((4, 8), 3, 1504), 0, 1), [[8, 8, 10], [14, 12, 14], [20, 16, 18], [28, 22, 22], [40, 30, 28]]),
    "diamond": palette_map(np.clip(fbm((8, 16), 3, 1505), 0, 1), [[60, 70, 90], [110, 130, 160], [170, 190, 220], [220, 235, 250], [255, 255, 255]]),
    "red": crater_tex([[100, 40, 30], [140, 60, 40], [170, 85, 55], [195, 110, 75], [215, 140, 100]], 1506, 120),
}
def europa(r, rot, glow=90): return planet(TEX_EUROPA, r, rot, glow_col=(220, 210, 200), rim_col=(240, 235, 225), rim_amt=0.15, glow_amt=glow)
def enceladus(r, rot, glow=110): return planet(TEX_ENCEL, r, rot, glow_col=(200, 225, 255), rim_col=(240, 248, 255), rim_amt=0.3, glow_amt=glow)
def titan(r, rot, glow=150): return planet(TEX_TITAN, r, rot, glow_col=(230, 160, 70), rim_col=(240, 190, 110), rim_amt=0.5, glow_amt=glow)
def ganymede(r, rot, glow=90): return planet(TEX_GANY, r, rot, glow_col=(190, 180, 170), rim_col=(210, 205, 195), rim_amt=0.15, glow_amt=glow)
def exo(kind, r, rot, glow=110):
    gc = {"blue": (90, 140, 255), "lava": (255, 120, 40), "green": (120, 200, 160), "dark": (60, 50, 50), "diamond": (200, 225, 255), "red": (230, 120, 90)}[kind]
    return planet(TEX_EXO[kind], r, rot, glow_col=gc, rim_col=gc, rim_amt=0.25, glow_amt=glow)

# ---------- glowing star (cached sprite)
_st = {}
def star(r, col=(255, 230, 160), core=(255, 255, 240)):
    key = (int(r), col, core)
    if key not in _st:
        S = int(r * 6); c = S / 2
        yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
        d = np.sqrt((xx - c) ** 2 + (yy - c) ** 2) / r
        glow = np.exp(-np.maximum(d - 1, 0) * 1.6) * (d >= 1) * 0.85 * np.clip((3.0 - d) / 1.2, 0, 1) ** 2
        inside = d < 1
        out = np.zeros((S, S, 4), np.float32)
        mix = np.clip(d, 0, 1)[..., None] ** 2
        out[..., :3] = np.where(inside[..., None], np.array(core) * (1 - mix) + np.array(col) * mix, np.array(col))
        out[..., 3] = np.where(inside, 255, glow * 255)
        _st[key] = Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")
    return _st[key]

def twinkle_star(d, x, y, s, col, k):
    """four-point sparkle"""
    d.polygon([(x, y - s), (x + s * 0.18, y - s * 0.18), (x + s, y), (x + s * 0.18, y + s * 0.18), (x, y + s), (x - s * 0.18, y + s * 0.18), (x - s, y), (x - s * 0.18, y - s * 0.18)], fill=A(col, k))

def aurora(im, d, t, k, y0=250, h=520, cols=((90, 255, 150), (60, 200, 255)), n=90, seed=1, x0=0, x1=W):
    """soft curtain of rays: drawn at quarter size, blurred, then scaled up onto the frame"""
    if k <= 0.01: return
    q = 4; L = Image.new("RGBA", (W // q, H // q), (0, 0, 0, 0)); dl = ImageDraw.Draw(L, "RGBA")
    rng = np.random.default_rng(seed)
    for i in range(n):
        u = i / (n - 1); x = (x0 + (x1 - x0) * u) / q
        base = (y0 + h + 60 * math.sin(u * 7 + t * 0.9) + 30 * math.sin(u * 17 - t * 1.3)) / q
        ln = h * (0.55 + 0.45 * math.sin(u * 11 + t * 0.6 + rng.random())) / q
        c = lerpc(cols[0], cols[1], 0.5 + 0.5 * math.sin(u * 5 + t * 0.4))
        a = min(1.0, 0.75 + 0.25 * math.sin(u * 23 + t * 2 + rng.random() * 6))
        w = (x1 - x0) / n / q * 1.4
        for j in range(8):
            yy = base - ln * j / 8
            dl.rectangle([x - w / 2, yy - ln / 8, x + w / 2, yy], fill=A(c, a * (1 - j / 8) ** 0.9))
    L = L.filter(ImageFilter.GaussianBlur(2.2)).resize((W, H), Image.BILINEAR)
    if k < 1: L.putalpha(L.getchannel("A").point(lambda v: int(v * k)))
    im.alpha_composite(L) if im.mode == "RGBA" else im.paste(L, (0, 0), L)

def streak(d, x, y, ang, length, k, col=(255, 250, 220), width=5):
    for j in range(8):
        u0, u1 = j / 8, (j + 1) / 8
        d.line([x - math.cos(ang) * length * u0, y - math.sin(ang) * length * u0, x - math.cos(ang) * length * u1, y - math.sin(ang) * length * u1],
               fill=A(col, k * (1 - u0)), width=max(1, int(width * (1 - u0 * 0.7))))
    glow_disc(d, x, y, width * 0.9, col, k, rings=((2.5, 60), (1.6, 140)))

def ground_line(d, k, y=1080, col=(12, 10, 20)):
    pts = [(0, y)] + [(x_, y - 30 * math.exp(-((x_ - 260) / 220) ** 2) - 50 * math.exp(-((x_ - 820) / 160) ** 2) + 8 * math.sin(x_ / 40)) for x_ in range(0, W + 1, 30)] + [(W, 1250), (0, 1250)]
    d.polygon(pts, fill=A(col, k))

def mountains(d, k, y=1080, col=(15, 15, 30)):
    pts = [(0, y)]
    for x_ in range(0, W + 1, 60): pts.append((x_, y - 120 - 90 * abs(math.sin(x_ / 170)) - 40 * math.sin(x_ / 53)))
    pts += [(W, 1250), (0, 1250)]
    d.polygon(pts, fill=A(col, k))

def moon_sprite(r, rot=0.1): return moon(r, rot)

def lander(d, cx, cy, s, k):
    """simple lunar module"""
    gold, grey = (220, 175, 60), (200, 200, 205)
    d.polygon([(cx - 70 * s, cy), (cx + 70 * s, cy), (cx + 55 * s, cy - 70 * s), (cx - 55 * s, cy - 70 * s)], fill=A(gold, k))
    d.polygon([(cx - 45 * s, cy - 70 * s), (cx + 45 * s, cy - 70 * s), (cx + 55 * s, cy - 150 * s), (cx - 40 * s, cy - 160 * s)], fill=A(grey, k))
    d.ellipse([cx - 14 * s, cy - 130 * s, cx + 14 * s, cy - 102 * s], fill=A((40, 40, 50), k))
    for sx in (-1, 1):
        d.line([cx + sx * 60 * s, cy - 10 * s, cx + sx * 100 * s, cy + 60 * s], fill=A(grey, k), width=max(2, int(8 * s)))
        d.ellipse([cx + sx * 100 * s - 18 * s, cy + 52 * s, cx + sx * 100 * s + 18 * s, cy + 66 * s], fill=A(grey, k))

def flag(d, x, y, s, k, wave=0.0, tilt=0.0):
    top = (x + math.sin(tilt) * 220 * s, y - math.cos(tilt) * 220 * s)
    d.line([x, y, top[0], top[1]], fill=A((220, 220, 225), k), width=max(2, int(7 * s)))
    pts = []
    for i in range(11):
        u = i / 10; px = top[0] + 150 * s * u * math.cos(tilt); py = top[1] + 150 * s * u * math.sin(tilt) + wave * 10 * s * math.sin(u * 6)
        pts.append((px, py))
    bot = [(px - 90 * s * math.sin(tilt) * 0, py + 90 * s * math.cos(tilt)) for px, py in pts[::-1]]
    d.polygon(pts + bot, fill=A((240, 240, 245), k))
    for j in range(4):
        q = [(px, py + (j * 22 + 4) * s) for px, py in pts]
        d.line(q, fill=A(RED, k), width=max(2, int(8 * s)))
    d.rectangle([top[0], top[1], top[0] + 60 * s, top[1] + 48 * s], fill=A((40, 60, 150), k))

def tv(d, cx, cy, w, h, k, t=0.0, noise=True):
    d.rounded_rectangle([cx - w / 2 - 30, cy - h / 2 - 30, cx + w / 2 + 30, cy + h / 2 + 60], 40, fill=A((90, 60, 40), k))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 30, fill=A((30, 30, 30), k))
    if noise:
        rng = np.random.default_rng(int(t * 30))
        for _ in range(900):
            x, y = cx - w / 2 + 10 + rng.random() * (w - 20), cy - h / 2 + 10 + rng.random() * (h - 20)
            g = int(80 + rng.random() * 175)
            d.rectangle([x, y, x + 7, y + 5], fill=(g, g, g, int(255 * k)))
    d.line([cx - 60, cy - h / 2 - 30, cx - 160, cy - h / 2 - 170], fill=A((180, 180, 180), k), width=6)
    d.line([cx + 60, cy - h / 2 - 30, cx + 160, cy - h / 2 - 170], fill=A((180, 180, 180), k), width=6)

def phone(d, cx, cy, s, k):
    d.rounded_rectangle([cx - 90 * s, cy - 180 * s, cx + 90 * s, cy + 180 * s], 30 * s, fill=A((30, 30, 36), k), outline=A((200, 200, 210), k), width=5)
    d.rounded_rectangle([cx - 76 * s, cy - 160 * s, cx + 76 * s, cy + 160 * s], 20 * s, fill=A((60, 120, 220), k))
    for i in range(4):
        for j in range(5):
            x, y = cx - 54 * s + i * 36 * s, cy - 130 * s + j * 50 * s
            d.rounded_rectangle([x - 12 * s, y - 12 * s, x + 12 * s, y + 12 * s], 6 * s, fill=A(((i * 70 + 80) % 255, 200, (j * 60 + 90) % 255), k))

def magnifier(d, cx, cy, r, k):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=A((220, 220, 230), k), width=14)
    d.line([cx + r * 0.7, cy + r * 0.7, cx + r * 1.6, cy + r * 1.6], fill=A((150, 100, 60), k), width=30)

def soft_glow(d, cx, cy, r, col, alpha=1.0, rings=None, spread=3.2, steps=14):
    """smooth radial glow (many faint rings) instead of glow_disc's visible bands"""
    for j in range(steps, 0, -1):
        rr = r * (1 + (spread - 1) * j / steps)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=A(col, alpha * 0.11 * (1 - j / (steps + 1)) ** 0.6))

def txt(d, xy, s, font=None, fill=(255, 255, 255, 255), anchor=None):
    """d.text that honours the fill alpha (Pillow here ignores it when drawing text)"""
    a = fill[3] if len(fill) == 4 else 255
    if a <= 2: return
    if a >= 250: d.text(xy, s, font=font, fill=tuple(fill[:3]) + (255,), anchor=anchor); return
    bb = d.textbbox(xy, s, font=font, anchor=anchor)
    x0, y0 = int(math.floor(bb[0])) - 2, int(math.floor(bb[1])) - 2
    w, h = int(bb[2]) - x0 + 4, int(bb[3]) - y0 + 4
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).text((xy[0] - x0, xy[1] - y0), s, font=font, fill=255, anchor=anchor)
    mask = mask.point(lambda v: v * a // 255)
    d._image.paste(Image.new("RGB", (w, h), tuple(fill[:3])), (x0, y0), mask)

def pill_k(d, cx, cy, s, font, bg_, fg, **kw):
    if bg_[3] <= 3: return
    pill(d, cx, cy, s, font, bg_, tuple(fg[:3]) + (255,), **kw)
