"""Extra textures and drawing helpers for the second batch of videos."""
from common import *

def crater_tex(base_pal, seed, n_craters=220, crater_dark=0.75, scale=(6, 12)):
    v = np.clip(fbm(scale, 5, seed) * 0.6 + fbm((3, 6), 3, seed + 50) * 0.4, 0, 1)
    tex = palette_map(v, base_pal)
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:TH, 0:TW]
    for _ in range(n_craters):
        cx, cy, r = rng.random() * TW, rng.random() * TH, 3 + rng.random() ** 3 * 40
        d = np.sqrt(((xx - cx) * 0.5) ** 2 + (yy - cy) ** 2) / r
        m = (d < 1)
        if not m.any(): continue
        tex[m] *= (crater_dark + (1 - crater_dark) * d[m])[:, None]
        rim = (d > 0.9) & (d < 1.15)
        tex[rim] = np.minimum(tex[rim] * 1.12, 255)
    return tex

def band_tex(pal, seed, freq=18, turb=1.5, fine=0.2):
    n1 = fbm((3, 12), 4, seed); n2 = fbm((6, 12), 3, seed + 20)
    bands = np.sin(LAT * freq + n1 * turb) * 0.5 + 0.5
    f = np.sin(LAT * freq * 3 + n2 * 3) * 0.5 + 0.5
    return palette_map(np.clip(bands * (1 - fine) + f * fine, 0, 1), pal)

# ---------- textures
TEX_MOON = crater_tex([[70, 70, 74], [120, 120, 124], [160, 160, 162], [195, 195, 196], [220, 220, 220]], 401)
mare = fbm((3, 6), 3, 420) > 0.95
TEX_MOON[mare] *= 0.7
TEX_MERCURY = crater_tex([[70, 60, 55], [110, 98, 90], [150, 138, 128], [180, 170, 160], [205, 195, 185]], 501, 300, 0.7)
TEX_SATURN = band_tex([[170, 135, 85], [205, 170, 115], [225, 200, 150], [240, 222, 180], [248, 236, 205]], 601, 16, 1.2, 0.25)
TEX_URANUS = band_tex([[120, 200, 210], [140, 215, 222], [160, 225, 230], [175, 232, 236], [190, 238, 240]], 701, 8, 0.6, 0.1)
TEX_NEPTUNE = band_tex([[25, 50, 150], [40, 75, 190], [60, 105, 215], [90, 140, 235], [140, 185, 250]], 801, 12, 1.5, 0.2)
yy, xx = np.mgrid[0:TH, 0:TW]
_ds = ((xx - TW * 0.62) / 60) ** 2 + ((yy - TH * 0.62) / 30) ** 2
TEX_NEPTUNE[_ds < 1] *= 0.45
n = fbm((4, 8), 4, 901)
TEX_PLUTO = palette_map(np.clip(n, 0, 1), [[110, 70, 50], [160, 110, 80], [200, 160, 120], [225, 195, 160], [240, 220, 195]])
_hx, _hy = (xx - TW * 0.5) / (TW * 0.09), (yy - TH * 0.58) / (TH * 0.2)
_heart = ((_hx ** 2 + (-_hy) ** 2 - 1) ** 3 - _hx ** 2 * (-_hy) ** 3) < 0
TEX_PLUTO[_heart] = TEX_PLUTO[_heart] * 0.15 + np.array([245, 240, 235]) * 0.85
# Earth: oceans, continents, ice, clouds
land = fbm((4, 8), 5, 1001) > 1.0
TEX_EARTH = np.zeros((TH, TW, 3), np.float32)
TEX_EARTH[:] = np.array([30, 90, 190])
TEX_EARTH[land] = palette_map(np.clip(fbm((8, 16), 3, 1010)[land] - 0.3, 0, 1), [[60, 130, 60], [90, 150, 70], [150, 140, 90], [170, 150, 110], [190, 175, 140]])
ice = np.abs(LAT) > 0.82
TEX_EARTH[np.broadcast_to(ice, (TH, TW))] = np.array([240, 245, 250])
clouds = np.clip((fbm((6, 12), 4, 1030) - 1.05) * 2.5, 0, 0.85)[..., None]
TEX_EARTH = TEX_EARTH * (1 - clouds) + 255 * clouds

def moon(r, rot, glow=90): return planet(TEX_MOON, r, rot, glow_col=(200, 200, 210), rim_col=(220, 220, 225), rim_amt=0.1, glow_amt=glow)
def mercury(r, rot, glow=90): return planet(TEX_MERCURY, r, rot, glow_col=(200, 180, 160), rim_col=(210, 195, 180), rim_amt=0.12, glow_amt=glow)
def uranus(r, rot, glow=120): return planet(TEX_URANUS, r, rot, glow_col=(150, 230, 240), rim_col=(200, 245, 248), rim_amt=0.3, glow_amt=glow)
def neptune(r, rot, glow=130): return planet(TEX_NEPTUNE, r, rot, glow_col=(80, 130, 255), rim_col=(140, 180, 255), rim_amt=0.3, glow_amt=glow)
def pluto(r, rot, glow=80): return planet(TEX_PLUTO, r, rot, glow_col=(220, 190, 160), rim_col=(230, 210, 190), rim_amt=0.15, glow_amt=glow)
def earthp(r, rot, glow=140): return planet(TEX_EARTH, r, rot, glow_col=(110, 170, 255), rim_col=(150, 200, 255), rim_amt=0.35, glow_amt=glow)

def saturn(r, rot, tilt=0.28, ring_alpha=1.0):
    """Saturn with rings (back half behind the planet, front half in front)."""
    body = planet(TEX_SATURN, r, rot, glow_col=(240, 210, 160), rim_col=(250, 230, 190), rim_amt=0.25, glow_amt=110)
    S = int(r * 4.8); im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = S / 2
    rings = [(2.25, 2.05, (200, 180, 140)), (2.0, 1.62, (230, 210, 170)), (1.55, 1.3, (190, 170, 130))]
    def draw_rings(front):
        for ro, ri, col in rings:
            for k in range(14):
                rr = ri + (ro - ri) * k / 13
                bb = [c - rr * r, c - rr * r * tilt, c + rr * r, c + rr * r * tilt]
                a0, a1 = (0, 180) if front else (180, 360)
                d.arc(bb, a0, a1, fill=col + (int(200 * ring_alpha),), width=max(2, int(r * 0.03)))
    draw_rings(False)
    im.paste(body, (int(c - body.width / 2), int(c - body.height / 2)), body)
    d = ImageDraw.Draw(im); draw_rings(True)
    return im

# ---------- helpers
def stick(d, x, ground, h, col, k, arms_up=False, scale=1.0):
    y = ground - h; s = scale
    d.ellipse([x - 26 * s, y - 160 * s, x + 26 * s, y - 108 * s], fill=A(col, k))
    d.line([x, y - 108 * s, x, y - 40 * s], fill=A(col, k), width=int(14 * s))
    ay = -130 if arms_up else -60
    d.line([x, y - 90 * s, x - 40 * s, y + ay * s], fill=A(col, k), width=int(12 * s)); d.line([x, y - 90 * s, x + 40 * s, y + ay * s], fill=A(col, k), width=int(12 * s))
    d.line([x, y - 40 * s, x - 26 * s, y], fill=A(col, k), width=int(12 * s)); d.line([x, y - 40 * s, x + 26 * s, y], fill=A(col, k), width=int(12 * s))

def astronaut(im, cx, cy, scale, k, rot=0):
    sp = Image.new("RGBA", (220, 320), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
    W_ = (240, 240, 245)
    ds.rounded_rectangle([60, 100, 160, 240], 30, fill=W_)
    ds.ellipse([62, 20, 158, 116], fill=W_); ds.ellipse([80, 40, 140, 96], fill=(40, 90, 170)); ds.ellipse([92, 48, 112, 64], fill=(150, 200, 255))
    ds.rounded_rectangle([20, 110, 62, 215], 18, fill=(228, 228, 234)); ds.rounded_rectangle([158, 110, 200, 215], 18, fill=(228, 228, 234))
    ds.rounded_rectangle([66, 230, 104, 315], 14, fill=(228, 228, 234)); ds.rounded_rectangle([116, 230, 154, 315], 14, fill=(228, 228, 234))
    ds.rectangle([90, 140, 130, 172], fill=ORANGE)
    if rot: sp = sp.rotate(rot, expand=True, resample=Image.BICUBIC)
    sp = sp.resize((max(4, int(sp.width * scale)), max(4, int(sp.height * scale))), Image.BILINEAR)
    paste_c(im, sp, cx, cy, k)

def iss(im, cx, cy, scale, k, rot=0):
    sp = Image.new("RGBA", (520, 260), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
    ds.rectangle([60, 120, 460, 140], fill=(200, 200, 210))
    for x0 in (20, 120, 330, 430):
        ds.rectangle([x0, 20, x0 + 70, 110], fill=(40, 70, 150), outline=(150, 170, 220), width=3)
        ds.rectangle([x0, 150, x0 + 70, 240], fill=(40, 70, 150), outline=(150, 170, 220), width=3)
    ds.rounded_rectangle([200, 95, 320, 165], 20, fill=(225, 225, 230)); ds.rounded_rectangle([235, 60, 285, 200], 14, fill=(210, 210, 220))
    if rot: sp = sp.rotate(rot, expand=True, resample=Image.BICUBIC)
    sp = sp.resize((max(4, int(sp.width * scale)), max(4, int(sp.height * scale))), Image.BILINEAR)
    paste_c(im, sp, cx, cy, k)

def clock_analog(d, cx, cy, r, hours, col, k, label=""):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(15, 8, 20, int(230 * k)), outline=A(col, k), width=10)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        d.line([cx + (r - 14) * math.cos(a), cy + (r - 14) * math.sin(a), cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a)], fill=A(WHITE, k), width=6)
    am = math.radians(hours * 360 - 90); ah = math.radians(hours * 30 - 90)
    d.line([cx, cy, cx + (r - 60) * math.cos(am), cy + (r - 60) * math.sin(am)], fill=A(col, k), width=9)
    d.line([cx, cy, cx + (r - 100) * math.cos(ah), cy + (r - 100) * math.sin(ah)], fill=A(WHITE, k), width=13)
    if label: d.text((cx, cy + r + 50), label, font=F("black", 46), fill=A(col, k), anchor="mm")

def box(d, cx, cy, txt, col, k, w=460, h=180, size=96, label=None):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 30, fill=(20, 10, 15, int(220 * k)), outline=A(col, k), width=6)
    d.text((cx, cy), txt, font=F("black", size), fill=A(col, k), anchor="mm")
    if label: d.text((cx, cy - h / 2 - 40), label, font=F("black", 48), fill=A(WHITE, k), anchor="mm")

def thermometer(d, tx, ty0, ty1, g, col, k):
    a = int(255 * k)
    d.rounded_rectangle([tx - 48, ty0 - 48, tx + 48, ty1], 48, fill=(255, 255, 255, int(60 * k)), outline=(255, 255, 255, a), width=8)
    d.ellipse([tx - 95, ty1 - 40, tx + 95, ty1 + 150], fill=(255, 255, 255, a)); d.ellipse([tx - 78, ty1 - 23, tx + 78, ty1 + 133], fill=col + (a,))
    lvl = lerp(ty1 - 20, ty0 - 10, clamp(g))
    d.rounded_rectangle([tx - 30, lvl, tx + 30, ty1 + 10], 30, fill=col + (a,))

def comet(d, x, y, r, ang, length, k, col=(200, 230, 255)):
    """comet head at (x,y), tail pointing in direction ang (radians)"""
    for i in range(30, 0, -1):
        u = i / 30
        px, py = x + math.cos(ang) * length * u, y + math.sin(ang) * length * u
        rr = r * (1 + 2.5 * u)
        d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=A(col, k * 0.06 * (1 - u) + 0.01))
    glow_disc(d, x, y, r, (230, 245, 255), k, rings=((2.2, 50), (1.5, 120)))
    d.ellipse([x - r, y - r, x + r, y + r], fill=A((250, 252, 255), k))

def asteroid(d, x, y, r, seed, k, col=(140, 125, 110)):
    rng = np.random.default_rng(seed)
    pts = [(x + r * (0.75 + 0.35 * rng.random()) * math.cos(a), y + r * (0.75 + 0.35 * rng.random()) * math.sin(a)) for a in np.linspace(0, 6.28, 11)[:-1]]
    d.polygon(pts, fill=A(col, k))
    for _ in range(3):
        cx_, cy_, cr = x + (rng.random() - 0.5) * r, y + (rng.random() - 0.5) * r, r * 0.2
        d.ellipse([cx_ - cr, cy_ - cr, cx_ + cr, cy_ + cr], fill=A(tuple(int(c * 0.75) for c in col), k))

def galaxy(d, cx, cy, R, t, k, flat=0.45, n=1200, seed=2, rot=0.08, zoom=1.0):
    rng = np.random.default_rng(seed)
    for i in range(n):
        arm = i % 2; rr = rng.random() ** 0.7 * R
        a = arm * math.pi + rr / (R / 4.6) + rng.normal(0, 0.28) + t * rot
        x, y = cx + rr * math.cos(a) * zoom, cy + rr * math.sin(a) * flat * zoom
        if not (0 < x < W and 0 < y < H): continue
        s = 1.6 + rng.random() * 2.4
        col = (200 + int(55 * rng.random()), 200, 255) if rr > R * 0.35 else (255, 225, 170)
        d.ellipse([x - s, y - s, x + s, y + s], fill=col + (int(220 * k),))
    glow_disc(d, cx, cy, R * 0.09 * zoom, (255, 225, 170), k)

def wind_lines(d, t, k, y0=300, y1=1150, n=60, speed=900, col=(230, 240, 255), seed=9):
    rng = np.random.default_rng(seed)
    for i in range(n):
        y = y0 + rng.random() * (y1 - y0); sp = speed * (0.6 + rng.random() * 0.8)
        x = (rng.random() * W + t * sp) % (W + 300) - 150; L = 60 + rng.random() * 120
        d.line([x, y, x - L, y + 4], fill=A(col, k * 0.55), width=4)
