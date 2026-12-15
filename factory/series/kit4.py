"""Helpers for batch 4: rockets, telescope, rovers, debris, dinos."""
from kit3 import *

def rocket(d, cx, cy, s, k, flame=0.0, t=0.0, col=(235, 235, 240)):
    """vertical rocket, nose up; (cx, cy) = base centre"""
    w, h = 46 * s, 300 * s
    if flame > 0:
        fl = 120 * s * flame * (0.85 + 0.15 * math.sin(t * 40))
        d.polygon([(cx - w * 0.8, cy), (cx + w * 0.8, cy), (cx, cy + fl * 1.6)], fill=A((255, 160, 40), k * 0.9))
        d.polygon([(cx - w * 0.45, cy), (cx + w * 0.45, cy), (cx, cy + fl)], fill=A((255, 240, 180), k))
    d.rectangle([cx - w, cy - h * 0.82, cx + w, cy], fill=A(col, k))
    d.polygon([(cx - w, cy - h * 0.82), (cx + w, cy - h * 0.82), (cx, cy - h)], fill=A((220, 60, 50), k))
    for sx in (-1, 1):
        d.polygon([(cx + sx * w, cy - 70 * s), (cx + sx * (w + 40 * s), cy + 10 * s), (cx + sx * w, cy)], fill=A((220, 60, 50), k))
    d.ellipse([cx - 16 * s, cy - h * 0.62 - 16 * s, cx + 16 * s, cy - h * 0.62 + 16 * s], fill=A((90, 160, 230), k), outline=A((60, 60, 70), k), width=max(2, int(4 * s)))
    for y in (0.3, 0.5):
        d.line([cx - w, cy - h * y, cx + w, cy - h * y], fill=A((170, 170, 180), k), width=max(1, int(3 * s)))

def smoke(d, cx, cy, t, k, spread=1.0):
    rng = np.random.default_rng(1)
    for i in range(40):
        ph = (t * 0.6 + rng.random()) % 1
        x = cx + (rng.random() - 0.5) * 300 * spread * ph * 2; y = cy + 40 + 120 * ph
        r = 30 + 60 * ph
        d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=A((210, 210, 215), k * 0.35 * (1 - ph)))

def hexmirror(d, cx, cy, R, k, t=0.0, lit=None):
    """18 gold hexagons in two rings around a missing centre"""
    hs = R / 2.6
    centres = []
    for q in range(-2, 3):
        for r in range(-2, 3):
            if abs(q + r) > 2 or (q == 0 and r == 0): continue
            x = cx + hs * 1.5 * q; y = cy + hs * math.sqrt(3) * (r + q / 2)
            centres.append((x, y))
    for i, (x, y) in enumerate(centres):
        kk = k if lit is None else k * clamp(lit * 18 - i)
        g = 0.8 + 0.2 * math.sin(t * 2 + i)
        pts = [(x + hs * 0.95 * math.cos(a), y + hs * 0.95 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
        d.polygon(pts, fill=A(lerpc((150, 100, 20), (255, 200, 70), g), kk), outline=A((255, 230, 150), kk), width=2)
    return len(centres)

def sunshield(d, cx, cy, s, k):
    for j in range(5):
        o = j * 10 * s
        d.polygon([(cx - 260 * s + o, cy + o * 0.4), (cx + 260 * s - o, cy + o * 0.4), (cx + 180 * s - o, cy + 90 * s), (cx - 180 * s + o, cy + 90 * s)],
                  fill=A(lerpc((200, 170, 220), (150, 120, 190), j / 4), k), outline=A((240, 230, 250), k), width=2)

def satellite(d, cx, cy, s, k, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (cx + px * ca - py * sa, cy + px * sa + py * ca)
    d.polygon([R(-22 * s, -22 * s), R(22 * s, -22 * s), R(22 * s, 22 * s), R(-22 * s, 22 * s)], fill=A((210, 190, 120), k))
    for sx in (-1, 1):
        d.polygon([R(sx * 26 * s, -12 * s), R(sx * 90 * s, -12 * s), R(sx * 90 * s, 12 * s), R(sx * 26 * s, 12 * s)], fill=A((50, 80, 160), k))

def debris(d, t, k, n=60, seed=5, cx=540, cy=760, rx=470, ry=180, sp=0.4):
    rng = np.random.default_rng(seed)
    for i in range(n):
        a = rng.random() * 6.283 + t * sp * (0.5 + rng.random())
        r = 0.7 + rng.random() * 0.35
        x, y = cx + rx * r * math.cos(a), cy + ry * r * math.sin(a) + (rng.random() - 0.5) * 60
        s = 3 + rng.random() * 9
        kind = i % 3
        c = [(180, 180, 190), (210, 170, 100), (140, 150, 170)][kind]
        if kind == 0: d.rectangle([x - s, y - s * 0.5, x + s, y + s * 0.5], fill=A(c, k))
        elif kind == 1: d.polygon([(x - s, y), (x, y - s), (x + s * 0.7, y + s * 0.6)], fill=A(c, k))
        else: d.ellipse([x - s * 0.6, y - s * 0.6, x + s * 0.6, y + s * 0.6], fill=A(c, k))

def rover(d, cx, cy, s, k, t=0.0, small=False):
    """side view rover; (cx, cy) = ground under its middle"""
    body = (225, 225, 230)
    w = 150 * s
    d.rectangle([cx - w, cy - 120 * s, cx + w, cy - 70 * s], fill=A(body, k), outline=A((120, 120, 130), k), width=2)
    for i, x in enumerate((-w * 0.8, 0, w * 0.8)):
        r = 26 * s
        d.ellipse([cx + x - r, cy - 2 * r, cx + x + r, cy], fill=A((60, 60, 65), k))
        a = t * 3 + i
        d.line([cx + x, cy - r, cx + x + r * 0.8 * math.cos(a), cy - r + r * 0.8 * math.sin(a)], fill=A((150, 150, 155), k), width=max(2, int(4 * s)))
        d.line([cx + x, cy - r, cx + x * 0.6, cy - 80 * s], fill=A((160, 160, 165), k), width=max(2, int(6 * s)))
    if not small:
        d.line([cx + w * 0.55, cy - 120 * s, cx + w * 0.55, cy - 230 * s], fill=A((200, 200, 205), k), width=max(2, int(8 * s)))
        d.rectangle([cx + w * 0.55 - 30 * s, cy - 260 * s, cx + w * 0.55 + 30 * s, cy - 225 * s], fill=A((200, 200, 205), k))
        d.ellipse([cx + w * 0.55 + 6 * s, cy - 252 * s, cx + w * 0.55 + 22 * s, cy - 236 * s], fill=A((40, 40, 60), k))
        d.ellipse([cx - w * 0.7 - 40 * s, cy - 175 * s, cx - w * 0.7 + 40 * s, cy - 130 * s], outline=A((230, 230, 235), k), width=max(2, int(5 * s)))

def mars_ground(d, k, y=1060):
    pts = [(0, y)] + [(x_, y - 18 * math.sin(x_ / 120) - 9 * math.sin(x_ / 37)) for x_ in range(0, W + 1, 20)] + [(W, 1250), (0, 1250)]
    d.polygon(pts, fill=A((175, 85, 50), k))
    rng = np.random.default_rng(3)
    for i in range(30):
        x, yy = rng.random() * W, y + 20 + rng.random() * 160; r = 4 + rng.random() * 14
        d.ellipse([x - r, yy - r * 0.6, x + r, yy + r * 0.6], fill=A((130, 60, 35), k))

def helicopter(d, cx, cy, s, k, t=0.0):
    d.ellipse([cx - 30 * s, cy - 24 * s, cx + 30 * s, cy + 24 * s], fill=A((200, 200, 205), k))
    d.line([cx, cy - 24 * s, cx, cy - 70 * s], fill=A((180, 180, 185), k), width=max(2, int(4 * s)))
    for j, yy in enumerate((-70, -55)):
        a = t * 30 + j
        L = 110 * s * abs(math.cos(a))
        d.line([cx - L, cy + yy * s, cx + L, cy + yy * s], fill=A((90, 90, 100), k), width=max(2, int(5 * s)))
    for sx in (-1, 1):
        d.line([cx + sx * 20 * s, cy + 20 * s, cx + sx * 50 * s, cy + 60 * s], fill=A((180, 180, 185), k), width=max(2, int(3 * s)))

def tardigrade(d, cx, cy, s, k, t=0.0):
    col = (205, 185, 160)
    for i in range(5):
        x = cx - 120 * s + i * 60 * s
        d.ellipse([x - 55 * s, cy - 50 * s, x + 55 * s, cy + 45 * s], fill=A(col, k))
    for i in range(4):
        x = cx - 100 * s + i * 66 * s; a = math.sin(t * 4 + i) * 6 * s
        d.ellipse([x - 16 * s + a, cy + 25 * s, x + 16 * s + a, cy + 75 * s], fill=A(lerpc(col, (0, 0, 0), 0.1), k))
    d.ellipse([cx + 150 * s, cy - 30 * s, cx + 210 * s, cy + 25 * s], fill=A(col, k))
    d.ellipse([cx + 182 * s, cy - 14 * s, cx + 192 * s, cy - 4 * s], fill=A((30, 20, 20), k))
    d.ellipse([cx + 195 * s, cy + 4 * s, cx + 210 * s, cy + 16 * s], fill=A((150, 110, 100), k))

def record(d, cx, cy, r, k, t=0.0):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((210, 170, 60), k))
    for j in range(1, 8):
        rr = r * (0.35 + j * 0.08)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=A((170, 130, 40), k), width=2)
    d.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3], fill=A((240, 210, 120), k))
    a = t * 2
    d.line([cx + r * 0.4 * math.cos(a), cy + r * 0.4 * math.sin(a), cx + r * 0.95 * math.cos(a), cy + r * 0.95 * math.sin(a)], fill=A((255, 240, 200), k * 0.6), width=4)

def dino(d, cx, cy, s, k, col=(70, 130, 70)):
    """long-neck silhouette, facing right; (cx, cy) = ground under the body"""
    d.ellipse([cx - 140 * s, cy - 170 * s, cx + 120 * s, cy - 50 * s], fill=A(col, k))
    d.polygon([(cx + 60 * s, cy - 150 * s), (cx + 110 * s, cy - 130 * s), (cx + 200 * s, cy - 330 * s), (cx + 170 * s, cy - 340 * s)], fill=A(col, k))
    d.ellipse([cx + 160 * s, cy - 370 * s, cx + 240 * s, cy - 320 * s], fill=A(col, k))
    d.polygon([(cx - 120 * s, cy - 140 * s), (cx - 120 * s, cy - 90 * s), (cx - 330 * s, cy - 60 * s)], fill=A(col, k))
    for x in (-100, -40, 30, 80):
        d.rectangle([cx + x * s - 16 * s, cy - 80 * s, cx + x * s + 16 * s, cy], fill=A(col, k))

def bird(d, cx, cy, s, k, t=0.0, col=(240, 240, 245)):
    f = math.sin(t * 8) * 30 * s
    d.line([(cx - 60 * s, cy - f), (cx, cy), (cx + 60 * s, cy - f)], fill=A(col, k), width=max(2, int(8 * s)), joint="curve")

def magnet(d, cx, cy, s, k):
    d.arc([cx - 80 * s, cy - 80 * s, cx + 80 * s, cy + 80 * s], 180, 360, fill=A((210, 50, 50), k), width=int(46 * s))
    for sx, c in ((-1, (210, 50, 50)), (1, (60, 90, 200))):
        d.rectangle([cx + sx * 80 * s - 23 * s, cy, cx + sx * 80 * s + 23 * s, cy + 90 * s], fill=A(c, k))
        d.rectangle([cx + sx * 80 * s - 23 * s, cy + 70 * s, cx + sx * 80 * s + 23 * s, cy + 100 * s], fill=A((200, 200, 205), k))

def paperclip(d, cx, cy, s, k):
    d.rounded_rectangle([cx - 18 * s, cy - 60 * s, cx + 18 * s, cy + 60 * s], 18 * s, outline=A((200, 200, 210), k), width=max(2, int(6 * s)))
    d.rounded_rectangle([cx - 9 * s, cy - 40 * s, cx + 9 * s, cy + 50 * s], 9 * s, outline=A((200, 200, 210), k), width=max(2, int(6 * s)))

def clock(d, cx, cy, r, k, t=0.0, rate=1.0):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((245, 240, 230), k), outline=A((60, 60, 70), k), width=6)
    for i in range(12):
        a = i * math.pi / 6
        d.line([cx + r * 0.82 * math.cos(a), cy + r * 0.82 * math.sin(a), cx + r * 0.95 * math.cos(a), cy + r * 0.95 * math.sin(a)], fill=A((60, 60, 70), k), width=4)
    a = t * rate * 2 - math.pi / 2
    d.line([cx, cy, cx + r * 0.8 * math.cos(a), cy + r * 0.8 * math.sin(a)], fill=A(RED, k), width=4)
    a2 = t * rate * 2 / 12 - math.pi / 2
    d.line([cx, cy, cx + r * 0.5 * math.cos(a2), cy + r * 0.5 * math.sin(a2)], fill=A((40, 40, 50), k), width=8)

def scale_bathroom(d, cx, cy, s, k, value="", t=0.0):
    d.rounded_rectangle([cx - 110 * s, cy - 30 * s, cx + 110 * s, cy + 30 * s], 20 * s, fill=A((235, 235, 240), k), outline=A((150, 150, 160), k), width=3)
    d.rounded_rectangle([cx - 50 * s, cy - 20 * s, cx + 50 * s, cy + 12 * s], 6 * s, fill=A((40, 60, 50), k))
    if value: txt(d, (cx, cy - 4 * s), value, font=F("black", int(26 * s)), fill=A(LIME, k), anchor="mm")

def diamond_gem(d, cx, cy, s, k):
    d.polygon([(cx - 90 * s, cy - 40 * s), (cx - 50 * s, cy - 80 * s), (cx + 50 * s, cy - 80 * s), (cx + 90 * s, cy - 40 * s), (cx, cy + 80 * s)], fill=A((200, 235, 255), k))
    d.line([(cx - 90 * s, cy - 40 * s), (cx + 90 * s, cy - 40 * s)], fill=A(WHITE, k), width=4)
    for x_ in (-50, 0, 50): d.line([(cx + x_ * 0.6 * s, cy - 80 * s), (cx, cy + 80 * s)], fill=A(WHITE, k * 0.7), width=3)

def glasses(d, cx, cy, s, k):
    for sx in (-1, 1):
        d.rounded_rectangle([cx + sx * 70 * s - 60 * s, cy - 35 * s, cx + sx * 70 * s + 60 * s, cy + 35 * s], 20 * s, fill=A((20, 20, 25), k), outline=A((230, 230, 235), k), width=6)
    d.line([cx - 10 * s, cy - 10 * s, cx + 10 * s, cy - 10 * s], fill=A((230, 230, 235), k), width=6)
