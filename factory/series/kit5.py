"""Helpers for the story shorts: car, road, speedometer, calendar, probe, teaspoon, city, crane."""
from kit4 import *

def road(d, k, horizon=1010, t=0.0):
    d.polygon([(0, horizon), (1080, horizon), (1080, 1920), (0, 1920)], fill=A((25, 18, 35), k))
    d.polygon([(470, horizon), (610, horizon), (1080, 1600), (0, 1600)], fill=A((55, 50, 65), k))
    for i in range(7):                                   # moving centre dashes
        p = ((i + t * 1.6) % 7) / 7
        y0 = horizon + (1600 - horizon) * p ** 1.8; y1 = horizon + (1600 - horizon) * min(1, (p + 0.06)) ** 1.8
        w0, w1 = 3 + 14 * p, 3 + 14 * min(1, p + 0.06)
        d.polygon([(540 - w0, y0), (540 + w0, y0), (540 + w1, y1), (540 - w1, y1)], fill=A((255, 220, 120), k))

def car(d, cx, cy, s, k, t=0.0, col=(220, 60, 60)):
    """rear view of a small car, bobbing slightly"""
    cy = cy + 3 * math.sin(t * 18)
    d.rounded_rectangle([cx - 150 * s, cy - 150 * s, cx + 150 * s, cy - 40 * s], 40 * s, fill=A(lerpc(col, (0, 0, 0), 0.15), k))
    d.rounded_rectangle([cx - 110 * s, cy - 135 * s, cx + 110 * s, cy - 80 * s], 18 * s, fill=A((40, 60, 90), k))
    d.rounded_rectangle([cx - 185 * s, cy - 80 * s, cx + 185 * s, cy + 20 * s], 30 * s, fill=A(col, k))
    for sx in (-1, 1):
        d.rounded_rectangle([cx + sx * 140 * s - 30 * s, cy - 55 * s, cx + sx * 140 * s + 30 * s, cy - 25 * s], 8 * s, fill=A((255, 70, 60), k))
        d.rounded_rectangle([cx + sx * 130 * s - 32 * s, cy + 5 * s, cx + sx * 130 * s + 32 * s, cy + 60 * s], 10 * s, fill=A((20, 20, 25), k))
    d.rounded_rectangle([cx - 55 * s, cy - 40 * s, cx + 55 * s, cy - 10 * s], 6 * s, fill=A((240, 240, 230), k))

def speedometer(d, cx, cy, r, val, vmax, k, label="km/h"):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=A((20, 20, 30), k), outline=A((200, 200, 210), k), width=8)
    for i in range(11):
        a = math.radians(150 + 240 * i / 10)
        d.line([cx + r * 0.78 * math.cos(a), cy + r * 0.78 * math.sin(a), cx + r * 0.92 * math.cos(a), cy + r * 0.92 * math.sin(a)], fill=A(WHITE, k), width=6)
    a = math.radians(150 + 240 * clamp(val / vmax))
    d.line([cx, cy, cx + r * 0.75 * math.cos(a), cy + r * 0.75 * math.sin(a)], fill=A(RED, k), width=10)
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=A(RED, k))
    txt(d, (cx, cy + r * 0.5), f"{int(val)} {label}", font=F("black", int(r * 0.26)), fill=A(WHITE, k), anchor="mm")

def calendar(d, cx, cy, s, k, year, rot=0.0):
    sp = Image.new("RGBA", (int(260 * s), int(300 * s)), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
    ds.rounded_rectangle([0, 0, sp.width - 1, sp.height - 1], int(24 * s), fill=(250, 248, 240, 255))
    ds.rounded_rectangle([0, 0, sp.width - 1, int(80 * s)], int(24 * s), fill=(230, 70, 60, 255))
    ds.rectangle([0, int(50 * s), sp.width - 1, int(80 * s)], fill=(230, 70, 60, 255))
    ds.text((sp.width / 2, int(40 * s)), "JAHR", font=F("black", int(40 * s)), fill=WHITE, anchor="mm")
    ds.text((sp.width / 2, int(190 * s)), str(year), font=F("black", int(90 * s)), fill=(40, 30, 40), anchor="mm")
    if rot: sp = sp.rotate(rot, expand=True, resample=Image.BICUBIC)
    paste_c(d._image, sp, cx, cy, k)

def probe(d, cx, cy, s, k, ang=0.0):
    """Parker Solar Probe: white heat shield (towards the sun = left) with the body behind it"""
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (cx + (px * ca - py * sa) * s, cy + (px * sa + py * ca) * s)
    d.polygon([R(10, -50), R(110, -50), R(110, 50), R(10, 50)], fill=A((150, 150, 165), k))      # body
    d.polygon([R(40, -50), R(70, -50), R(70, -150), R(40, -150)], fill=A((50, 80, 170), k))      # solar panels
    d.polygon([R(40, 50), R(70, 50), R(70, 150), R(40, 150)], fill=A((50, 80, 170), k))
    d.line([R(110, 0), R(170, 0)], fill=A((200, 200, 210), k), width=max(2, int(5 * s)))         # antenna
    d.ellipse([R(160, -10)[0] - 10 * s, R(160, -10)[1], R(160, -10)[0] + 20 * s, R(160, -10)[1] + 20 * s], fill=A((200, 200, 210), k))
    x0, y0 = R(-30, -120); d.rounded_rectangle([x0, y0, x0 + 30 * s, y0 + 240 * s], int(10 * s), fill=A((245, 245, 250), k))   # heat shield

def teaspoon(d, cx, cy, s, k, glow=0.0, t=0.0):
    """spoon seen from above: oval bowl on the left, tapered handle to the right"""
    bx = cx - 120 * s
    if glow > 0: soft_glow(d, bx, cy, 90 * s, (140, 200, 255), glow)
    d.polygon([(bx + 110 * s, cy - 14 * s), (cx + 330 * s, cy - 26 * s), (cx + 345 * s, cy), (cx + 330 * s, cy + 26 * s), (bx + 110 * s, cy + 14 * s)], fill=A((205, 210, 220), k))
    d.line([bx + 120 * s, cy - 6 * s, cx + 330 * s, cy - 14 * s], fill=A((245, 248, 252), k), width=max(2, int(6 * s)))
    d.ellipse([bx - 135 * s, cy - 72 * s, bx + 135 * s, cy + 72 * s], fill=A((210, 215, 225), k))
    d.ellipse([bx - 120 * s, cy - 58 * s, bx + 120 * s, cy + 58 * s], fill=A((150, 160, 175), k))
    if glow > 0:
        d.ellipse([bx - 108 * s, cy - 48 * s, bx + 108 * s, cy + 48 * s], fill=A((170, 220, 255), k * glow))
        for j in range(8):
            a = t * 3 + j * 0.785; rr = (50 + 18 * math.sin(t * 5 + j)) * s
            x, y = bx + rr * math.cos(a), cy + rr * 0.45 * math.sin(a)
            d.ellipse([x - 4 * s, y - 4 * s, x + 4 * s, y + 4 * s], fill=A(WHITE, k * glow * 0.8))
    d.ellipse([bx - 90 * s, cy - 40 * s, bx - 40 * s, cy - 24 * s], fill=A(WHITE, k * 0.7))

def city(d, cx, cy, w, h, k, seed=3):
    rng = random.Random(seed)
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 20, fill=A((40, 48, 60), k))
    x = cx - w / 2 + 10
    while x < cx + w / 2 - 30:
        bw = rng.uniform(20, 46); y = cy - h / 2 + 10
        while y < cy + h / 2 - 30:
            bh = rng.uniform(20, 46)
            d.rectangle([x, y, x + bw - 8, y + bh - 8], fill=A(lerpc((90, 100, 120), (150, 160, 180), rng.random()), k))
            y += bh
        x += bw
    d.line([cx - w / 2, cy, cx + w / 2, cy], fill=A((200, 190, 120), k), width=10)
    d.line([cx, cy - h / 2, cx, cy + h / 2], fill=A((200, 190, 120), k), width=10)

def crane(d, x, ground, s, k, lift=0.0):
    col = (255, 190, 40)
    d.rectangle([x - 18 * s, ground - 520 * s, x + 18 * s, ground], fill=A(col, k))
    for i in range(10):
        y = ground - i * 52 * s
        d.line([x - 18 * s, y, x + 18 * s, y - 52 * s], fill=A((180, 120, 20), k), width=4)
    d.rectangle([x - 120 * s, ground - 560 * s, x + 380 * s, ground - 520 * s], fill=A(col, k))
    d.rectangle([x - 140 * s, ground - 560 * s, x - 70 * s, ground - 480 * s], fill=A((90, 90, 100), k))
    hook_y = ground - 520 * s + (220 - 40 * lift) * s
    d.line([x + 340 * s, ground - 520 * s, x + 340 * s, hook_y], fill=A((200, 200, 210), k), width=5)
    return x + 340 * s, hook_y

def mixer(d, cx, cy, s, k, t=0.0):
    d.rounded_rectangle([cx - 70 * s, cy + 60 * s, cx + 70 * s, cy + 150 * s], 20 * s, fill=A((70, 70, 80), k))
    d.polygon([(cx - 90 * s, cy - 150 * s), (cx + 90 * s, cy - 150 * s), (cx + 60 * s, cy + 60 * s), (cx - 60 * s, cy + 60 * s)], fill=A((200, 230, 255), k * 0.5))
    a = t * 40
    for j in range(2):
        aa = a + j * math.pi
        d.line([cx, cy + 40 * s, cx + 55 * s * math.cos(aa), cy + 40 * s + 12 * s * math.sin(aa)], fill=A((230, 230, 240), k), width=8)
