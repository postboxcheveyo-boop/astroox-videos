"""Der Mann, dessen Land verschwand, während er im All war (Fabrik-Short 9, Helmut + Oxi): Sergei Krikaljow auf der Mir 1991/92"""
from kit6 import *
from oxi import draw_on, _auto

THEMES = {"space": ((4, 8, 26), (20, 26, 66)), "map": ((8, 14, 40), (26, 36, 84)), "launch": ((20, 34, 80), (180, 110, 90)),
          "board": ((26, 22, 44), (70, 50, 90)), "city": ((40, 90, 160), (150, 190, 220)), "cold": ((10, 12, 30), (44, 40, 70)),
          "steppe": ((70, 120, 190), (220, 190, 130)), "red": ((30, 8, 16), (90, 24, 36))}
STAR_WEIGHT = {"space": 1.0, "map": 0.5, "cold": 0.9, "red": 0.4}
MUSIC = {"mood": "mysterious"}

def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "start": return "launch" if t < V.lt("start", 1) - 0.1 else "red"
    if k == "bleiben": return "board" if t < V.lt("bleiben", 1) - 0.1 else "space"
    if k == "unten": return "city" if t < V.lt("unten", 2) - 0.1 else "map"
    if k == "dezember": return "cold" if t < V.lt("dezember", 1) - 0.1 else "space"
    if k == "landung":
        if t < V.lt("landung", 1) - 0.1: return "steppe"
        if t < V.lt("landung", 2) - 0.1: return "space"
        return "red"
    return dict(hook="map", end="map")[k]
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

INK, STEEL, PALE, GOLDF = (16, 16, 30), (150, 160, 176), (236, 238, 244), (214, 170, 70)
SOV, RUS, PANEL = (196, 36, 40), (120, 24, 40), (44, 70, 150)
Q = 3
_c = {}
def put(im, spr, x, y, s=1.0, rot=0.0, a=1.0):
    if a <= 0.01 or s <= 0.01: return
    spr = spr.resize((max(2, int(spr.width * s / Q)), max(2, int(spr.height * s / Q))), Image.LANCZOS)
    if rot: spr = spr.rotate(rot, expand=True, resample=Image.BICUBIC)
    paste_c(im, spr, x, y, a)

# ---------------------------------------------------------------- sprites
def mir():
    """Mir side view with docked Soyuz on the right; 680 x 360 (Soyuz centre at +250, 0 from sprite centre)"""
    if "mir" in _c: return _c["mir"]
    im = Image.new("RGBA", (680 * Q, 360 * Q), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = lambda x0, y0, x1, y1, c, w=5, r=0: d.rounded_rectangle([x0 * Q, y0 * Q, x1 * Q, y1 * Q], r * Q, fill=c, outline=INK, width=w * Q)
    def wing(x0, y0, x1, y1):
        R(x0, y0, x1, y1, PANEL, 4, 4)
        for x in range(x0 + 14, x1, 14): d.line([x * Q, (y0 + 3) * Q, x * Q, (y1 - 3) * Q], fill=(110, 140, 210), width=2 * Q)
        d.line([x0 * Q, (y0 + y1) / 2 * Q, x1 * Q, (y0 + y1) / 2 * Q], fill=(110, 140, 210), width=2 * Q)
    # big solar wings on the core module
    d.line([300 * Q, 40 * Q, 300 * Q, 320 * Q], fill=STEEL, width=6 * Q)
    wing(262, 20, 338, 150); wing(262, 210, 338, 340)
    R(150, 170 - 18, 450, 170 + 18, (230, 230, 236), 5, 16)                               # core module
    R(410, 160, 470, 180, (200, 202, 210), 4, 6)
    d.ellipse([132 * Q, 146 * Q, 172 * Q, 194 * Q], fill=(220, 220, 228), outline=INK, width=5 * Q)   # docking node
    R(140, 40, 164, 150, (226, 226, 232), 5, 10); R(140, 190, 164, 300, (226, 226, 232), 5, 10)       # Kvant-2 / Kristall
    wing(60, 60, 138, 100); wing(166, 230, 244, 270)
    R(60, 156, 132, 184, (214, 216, 222), 5, 10)                                                       # Kvant-1 (left)
    # Soyuz on the right
    R(470, 164, 500, 176, STEEL, 3, 2)
    d.ellipse([496 * Q, 150 * Q, 536 * Q, 190 * Q], fill=(110, 150, 90), outline=INK, width=5 * Q)     # orbital module
    d.polygon([(534 * Q, 156 * Q), (566 * Q, 148 * Q), (566 * Q, 192 * Q), (534 * Q, 184 * Q)], fill=(120, 160, 100), outline=INK)
    R(566, 150, 620, 190, (200, 200, 206), 5, 6)                                                       # service module
    wing(586, 96, 604, 146); wing(586, 194, 604, 244)
    _c["mir"] = im; return im
SOYUZ_DX = 220

def passport(kind="sov", grey=0.0):
    key = ("pp", kind, round(grey, 2))
    if key in _c: return _c[key]
    col = SOV if kind == "sov" else RUS
    col = lerpc(col, (110, 108, 112), grey)
    im = Image.new("RGBA", (300 * Q, 420 * Q), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6 * Q, 6 * Q, 294 * Q, 414 * Q], 22 * Q, fill=col, outline=INK, width=6 * Q)
    d.line([30 * Q, 10 * Q, 30 * Q, 410 * Q], fill=lerpc(col, INK, 0.3), width=4 * Q)
    g = lerpc(GOLDF, (170, 170, 170), grey)
    d.text((158 * Q, 90 * Q), "UdSSR" if kind == "sov" else "RUSSLAND", font=F("black", (54 if kind == "sov" else 40) * Q), fill=g, anchor="mm")
    d.ellipse([98 * Q, 150 * Q, 218 * Q, 270 * Q], outline=g, width=7 * Q)
    if kind == "sov":
        d.polygon([(158 * Q, 172 * Q), (170 * Q, 202 * Q), (200 * Q, 204 * Q), (176 * Q, 222 * Q), (186 * Q, 252 * Q), (158 * Q, 234 * Q), (130 * Q, 252 * Q), (140 * Q, 222 * Q), (116 * Q, 204 * Q), (146 * Q, 202 * Q)], fill=g)
    else:
        for j in range(3): d.rounded_rectangle([(120 + j * 26) * Q, 178 * Q, (138 + j * 26) * Q, 242 * Q], 6 * Q, fill=g)
    d.text((158 * Q, 330 * Q), "PASS", font=F("black", 48 * Q), fill=g, anchor="mm")
    _c[key] = im; return im

# ---------------------------------------------------------------- map with the 15 republics (texture from mond-weg, read only)
LON0, LON1, LAT0, LAT1 = 18.0, 180.0, 80.0, 34.0
MW, MH = 1000, 440
USSR = [(22, 54.5), (21, 56), (23.5, 57.5), (24, 59.4), (28, 59.6), (30, 60.2), (29.5, 61.5), (31, 62.8), (29.8, 67.5), (28.5, 69.2), (31, 69.8), (33, 69.4),
        (40, 67.8), (44, 68.5), (53, 68.6), (60, 69.5), (68, 68.6), (73, 72.5), (80, 73.5), (87, 75.2), (100, 77.6), (107, 77), (113, 73.6), (128, 72.6),
        (140, 72.6), (150, 71.6), (160, 70), (170, 69.8), (180, 68.6), (180, 65), (177, 64.5), (172, 61), (163, 59.6), (163, 57.6), (156, 51), (156, 57.6),
        (152, 59.2), (143, 59.3), (137, 54), (140, 48), (135, 43), (131, 42.5), (130.5, 44), (133, 45), (135, 48.3), (127.5, 49.8), (120, 53.3), (116, 50),
        (111, 49.4), (106, 50.3), (98, 50), (88, 49), (87, 49.2), (83, 47), (80, 45), (80, 42.5), (75, 40.5), (73.5, 39.5), (71, 36.7), (67, 37.3), (62, 35.5),
        (61, 36.6), (56, 38), (53.5, 37.3), (48.5, 38.4), (46, 38.9), (44.5, 39.7), (43.5, 41.1), (41.5, 41.5), (40, 43.4), (37, 45), (36.5, 45.4),
        (33.5, 44.5), (32.5, 45.4), (31, 46.6), (30, 45.8), (28.2, 45.5), (27, 48.4), (24, 47.9), (22.5, 48.2), (22.2, 49.2), (24, 50.5), (23.5, 52),
        (23.5, 53.9)]
# republic seeds (Russia gets several, so the nearest-seed split gives roughly the right shapes)
SEEDS = [("Estland", 25.8, 58.8), ("Lettland", 25.2, 56.9), ("Litauen", 23.9, 55.3), ("Belarus", 28, 53.4), ("Ukraine", 31, 49), ("Moldau", 28.6, 47.2),
         ("Georgien", 43.5, 42.2), ("Armenien", 45, 40.2), ("Aserbaidschan", 48, 40.4), ("Kasachstan", 67, 48), ("Usbekistan", 64, 41.6),
         ("Turkmenistan", 59, 39), ("Kirgistan", 74.5, 41.4), ("Tadschikistan", 70.8, 38.6),
         ("Russland", 40, 58), ("Russland", 39, 52.5), ("Russland", 55, 62), ("Russland", 85, 64), ("Russland", 110, 64), ("Russland", 140, 64), ("Russland", 160, 66),
         ("Russland", 45, 46), ("Russland", 84, 54), ("Russland", 115, 56)]
REP = []
for n, _, _ in SEEDS:
    if n not in REP: REP.append(n)
TINT = [(255, 170, 60), (240, 110, 80), (250, 210, 90), (150, 200, 110), (90, 170, 230), (230, 120, 170), (120, 210, 190), (200, 140, 230),
        (240, 150, 110), (255, 196, 80), (130, 190, 240), (210, 230, 120), (250, 130, 130), (170, 150, 240), (220, 60, 60)]
def mxy(lon, lat): return ((lon - LON0) / (LON1 - LON0) * MW, (LAT0 - lat) / (LAT0 - LAT1) * MH)
CENTER = mxy(75, 55)

def basemap():
    if "base" not in _c:
        src = Image.open("/home/claude/fx/long/mond-weg/erde_2048.jpg").convert("RGB"); w, h = src.size
        box = (int((LON0 + 180) / 360 * w), int((90 - LAT0) / 180 * h), int((LON1 + 180) / 360 * w), int((90 - LAT1) / 180 * h))
        m = src.crop(box).resize((MW, MH), Image.LANCZOS)
        _c["base"] = np.asarray(m).astype(np.float32)
    return _c["base"]

def pieces():
    """per republic: (sprite_red, sprite_colour, x0, y0, drift_dx, drift_dy)"""
    if "pieces" in _c: return _c["pieces"]
    base = basemap()
    mask = Image.new("L", (MW, MH), 0); ImageDraw.Draw(mask).polygon([mxy(*p) for p in USSR], fill=255)
    mask = np.asarray(mask) > 0
    yy, xx = np.mgrid[0:MH, 0:MW]
    sp = np.array([mxy(lo, la) for _, lo, la in SEEDS])
    dist = (xx[None] - sp[:, 0, None, None]) ** 2 + (yy[None] - sp[:, 1, None, None]) ** 2
    near = np.argmin(dist, axis=0); rep = np.array([REP.index(n) for n, _, _ in SEEDS])[near]
    out = []
    for i, n in enumerate(REP):
        m = mask & (rep == i)
        ys, xs = np.nonzero(m)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        sub = m[y0:y1, x0:x1]
        # thin white border: pixels of the piece whose neighbour is outside
        edge = sub & ~(np.roll(sub, 1, 0) & np.roll(sub, -1, 0) & np.roll(sub, 1, 1) & np.roll(sub, -1, 1))
        sprs = []
        lum = base[y0:y1, x0:x1].mean(axis=2, keepdims=True) / 255.0
        for col in (SOV, TINT[i]):
            rgb = np.array(col, np.float32) * (0.85 + 0.3 * (lum - 0.3))
            rgb[edge] = (255, 246, 230)
            a = (sub * 255).astype(np.uint8)
            sprs.append(Image.fromarray(np.dstack([rgb.clip(0, 255).astype(np.uint8), a]), "RGBA"))
        cx, cy = xs.mean(), ys.mean()
        dx, dy = cx - CENTER[0], cy - CENTER[1]; L = math.hypot(dx, dy) or 1
        drift = 0 if n == "Russland" else 1
        out.append((sprs[0], sprs[1], x0, y0, drift * dx / L, drift * dy / L, (cx, cy)))
    _c["pieces"] = out; return out

def ussr_map(im, ox, oy, k, split=0.0, colour=0.0, back=0.35, hi=None, t=0.0):
    """draw the map at (ox, oy) top-left; split 0..1 pushes the republics apart, colour 0..1 fades red -> own colours; hi = republic to highlight"""
    if k <= 0.01: return
    if "bg" not in _c:
        b = Image.fromarray(basemap().astype(np.uint8)).convert("RGBA")
        mask = Image.new("L", (MW, MH), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, MW - 1, MH - 1], 28, fill=255)
        b.putalpha(mask); _c["bg"] = b
    paste_c(im, _c["bg"], ox + MW / 2, oy + MH / 2, k * back)
    for i, (sr, sc_, x0, y0, dx, dy, _) in enumerate(pieces()):
        jit = math.sin(t * 7 + i) * 3 * split * (1 - split)
        px, py = ox + x0 + dx * 46 * split + jit, oy + y0 + dy * 30 * split
        a = k * (0.55 if hi and REP[i] != hi else 1.0)
        if colour < 1: paste_c(im, sr, px + sr.width / 2, py + sr.height / 2, a * (1 - colour))
        if colour > 0: paste_c(im, sc_, px + sc_.width / 2, py + sc_.height / 2, a * colour)

def map_pt(ox, oy, lon, lat, rep=None, split=0.0):
    x, y = mxy(lon, lat)
    if rep:
        p = pieces()[REP.index(rep)]; x += p[4] * 46 * split; y += p[5] * 30 * split
    return ox + x, oy + y

# ---------------------------------------------------------------- small drawings
def city_sign(d, cx, cy, k, text, s=1.0, cross=0.0):
    w = 400 * s
    d.rectangle([cx - 8 * s, cy + 60 * s, cx + 8 * s, cy + 300 * s], fill=A(STEEL, k))
    d.rounded_rectangle([cx - w, cy - 80 * s, cx + w, cy + 80 * s], 16 * s, fill=A((250, 250, 250), k), outline=A((30, 70, 160), k), width=int(12 * s))
    fs = 86
    while fs > 30 and d.textlength(text, font=F("black", int(fs * s))) > 2 * w - 60 * s: fs -= 4
    txt(d, (cx, cy), text, font=F("black", int(fs * s)), fill=A((30, 50, 120), k), anchor="mm")
    if cross > 0:
        d.line([cx - w + 30 * s, cy + 50 * s, lerp(cx - w + 30 * s, cx + w - 30 * s, cross), lerp(cy + 50 * s, cy - 50 * s, cross)], fill=A(RED, k), width=int(18 * s))

def suitcase(d, cx, cy, s, k, rot=0.0):
    d.rounded_rectangle([cx - 30 * s, cy - 150 * s, cx + 30 * s, cy - 110 * s], 12 * s, outline=A(INK, k), width=int(10 * s))
    d.rounded_rectangle([cx - 120 * s, cy - 120 * s, cx + 120 * s, cy + 60 * s], 22 * s, fill=A((200, 110, 60), k), outline=A(INK, k), width=int(6 * s))
    for x in (-70, 70): d.rectangle([cx + (x - 8) * s, cy - 118 * s, cx + (x + 8) * s, cy + 58 * s], fill=A((150, 76, 40), k))
    d.ellipse([cx - 60 * s, cy - 40 * s, cx + 10 * s, cy + 20 * s], fill=A((90, 180, 230), k), outline=A(INK, k), width=int(4 * s))
    d.ellipse([cx + 20 * s, cy - 90 * s, cx + 90 * s, cy - 40 * s], fill=A((250, 220, 90), k), outline=A(INK, k), width=int(4 * s))

def person(d, x, y, r, col, k):
    d.ellipse([x - r * 0.42, y - r, x + r * 0.42, y - r * 0.16], fill=A(col, k)); d.pieslice([x - r * 0.7, y - r * 0.1, x + r * 0.7, y + r * 1.3], 180, 360, fill=A(col, k))

def flight_card(d, cx, cy, k, title, sub, col=(90, 150, 255)):
    d.rounded_rectangle([cx - 180, cy - 70, cx + 180, cy + 70], 20, fill=A((250, 248, 240), k), outline=A(INK, k), width=5)
    d.rounded_rectangle([cx - 180, cy - 70, cx - 130, cy + 70], 20, fill=A(col, k))
    txt(d, (cx + 25, cy - 20), title, font=F("black", 46), fill=A(INK, k), anchor="mm")
    txt(d, (cx + 25, cy + 30), sub, font=F("black", 30), fill=A((110, 100, 110), k), anchor="mm")

def capsule(d, cx, cy, s, k, t=0.0):
    sway = 4 * math.sin(t * 1.6)
    pc = (cx + sway, cy - 330 * s)
    for j in range(8):
        a0, a1 = 180 + j * 22.5, 180 + (j + 1) * 22.5
        d.pieslice([pc[0] - 210 * s, pc[1] - 150 * s, pc[0] + 210 * s, pc[1] + 150 * s], a0, a1, fill=A((240, 120, 40) if j % 2 == 0 else (250, 250, 250), k))
    for x in (-200, -100, 0, 100, 200): d.line([pc[0] + x * s, pc[1], cx, cy - 60 * s], fill=A((230, 230, 230), k * 0.9), width=max(2, int(3 * s)))
    d.polygon([(cx - 40 * s, cy - 60 * s), (cx + 40 * s, cy - 60 * s), (cx + 75 * s, cy + 30 * s), (cx - 75 * s, cy + 30 * s)], fill=A((110, 90, 70), k), outline=A(INK, k))
    d.chord([cx - 75 * s, cy + 5 * s, cx + 75 * s, cy + 55 * s], 0, 180, fill=A((70, 56, 46), k), outline=A(INK, k))
    d.ellipse([cx - 14 * s, cy - 30 * s, cx + 14 * s, cy - 2 * s], fill=A((140, 190, 230), k), outline=A(INK, k), width=max(2, int(3 * s)))

def steppe(d, k, y=1080):
    d.rectangle([0, y, W, 1180], fill=A((196, 170, 100), k))
    for j in range(24):
        x = (j * 97) % W; d.line([x, y + 12 + (j % 4) * 18, x + 40, y + 12 + (j % 4) * 18], fill=A((170, 140, 80), k), width=5)

def cosmonaut(d, cx, cy, s, k):
    d.pieslice([cx - 200 * s, cy + 60 * s, cx + 200 * s, cy + 440 * s], 180, 360, fill=A((236, 236, 240), k), outline=A(INK, k), width=int(6 * s))
    d.ellipse([cx - 130 * s, cy - 150 * s, cx + 130 * s, cy + 110 * s], fill=A((236, 236, 240), k), outline=A(INK, k), width=int(6 * s))
    d.ellipse([cx - 95 * s, cy - 100 * s, cx + 95 * s, cy + 60 * s], fill=A((30, 40, 70), k), outline=A(INK, k), width=int(5 * s))
    d.ellipse([cx - 60 * s, cy - 80 * s, cx - 20 * s, cy - 40 * s], fill=A((120, 150, 210), k * 0.7))
    d.rounded_rectangle([cx - 70 * s, cy + 150 * s, cx - 10 * s, cy + 190 * s], 6 * s, fill=A(SOV, k))
    txt(d, (cx - 40 * s, cy + 170 * s), "CCCP", font=F("black", int(22 * s)), fill=A(WHITE, k), anchor="mm")

def counter(d, cx, cy, k, value, label, col=GOLD):
    txt(d, (cx, cy), value, font=F("black", 150), fill=A(col, k), anchor="mm")
    txt(d, (cx, cy + 100), label, font=F("black", 48), fill=A(CREAM, k), anchor="mm")

# ---------------------------------------------------------------- scenes
MAP_X, MAP_Y = 40, 680
def hook_picture(im, d, t, split, colour=0.0, k=1.0):
    ussr_map(im, MAP_X, MAP_Y, k, split, colour, t=t)
    put(im, mir(), 300 + 40 * math.sin(t * 0.25), 620 + 6 * math.sin(t * 1.1), 0.62, -6, k)
    return ImageDraw.Draw(im, "RGBA")

def hook(V, im, d, t, sc):
    t1 = V.lt("hook", 1) - 0.1
    split = eio((t - V.wt("hook", 0, "weg") + 0.1) / 1.2) * 0.35 + eio((t - V.wt("hook", 1, "löst")) / 1.4) * 0.65
    d = hook_picture(im, d, t, split, eio((t - V.wt("hook", 1, "löst")) / 1.4))
    if t < t1:
        head(im, d, clamp((t + 0.15) / 0.25), "SEIN LAND IST WEG", "während er im All war", subk=kw(V, t, "hook", 0, "Landung"))
    else:
        kq = clamp((t - t1) / 0.3)
        head(im, d, kq, "KEIN KRIEG. KEIN UNFALL.", "Es löst sich einfach auf", subk=kw(V, t, "hook", 1, "löst"), subcol=GOLD)

def start(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("start", 1) - 0.1
    if t < t1:
        u = clamp((t - V.wt("start", 0, "startet")) / 2.5)
        d.rectangle([0, 1110, W, 1180], fill=A((60, 50, 60), k))
        d.rectangle([660, 640, 690, 1110], fill=A((120, 90, 70), k))
        for j in range(8): d.line([660, 660 + j * 56, 690, 690 + j * 56], fill=A((90, 70, 50), k), width=4)
        ry = 1110 - 560 * eio(u) ** 1.6
        if u > 0:
            for j in range(10):
                r = 40 + j * 16; d.ellipse([560 - r, 1110 - r * 0.5, 560 + r, 1110 + r * 0.3], fill=A((230, 226, 220), k * 0.25 * (1 - u * 0.6)))
        rocket(d, 560, ry, 1.15, k, flame=1.0 if u > 0 else 0.0, t=t)
        date_card(d, 250, 860, kw(V, t, "start", 0, "1991"), "MAI", "1991", 0.6)
        head(im, d, k, "MAI 1991", "Sergei Krikaljow fliegt zur Mir", subk=kw(V, t, "start", 0, "Sergei"), subcol=CYAN)
    else:
        kk = eo((t - t1) / 0.35)
        put(im, passport("sov"), 320, 860 + 6 * math.sin(t * 1.4), 1.25, -6, kk); d = ImageDraw.Draw(im, "RGBA")
        kc = kw(V, t, "start", 1, "Geplant")
        if kc > 0:
            cx, cy = 770, 880
            for j in range(10):
                c, r = j % 2, j // 2; x, y = cx - 70 + c * 140, cy - 220 + r * 100
                on = j < 5 and kc * 10 > j * 2
                d.rounded_rectangle([x - 58, y - 38, x + 58, y + 38], 12, fill=A(GOLD if on else (60, 40, 50), kc), outline=A(WHITE, kc * 0.6), width=3)
                txt(d, (x, y), ["MAI", "JUN", "JUL", "AUG", "SEP", "OKT", "NOV", "DEZ", "JAN", "FEB"][j], font=F("black", 34), fill=A(INK if on else (150, 130, 140), kc), anchor="mm")
            pill_k(d, cx, cy + 270, "ca. 5 Monate", F("black", 44), A(WHITE, kc), (20, 20, 40, int(230 * kc)))
        head(im, d, kk, "PASS: SOWJETUNION", "geplant: rund 5 Monate", subk=kw(V, t, "start", 1, "Geplant"), subcol=GOLD)

def bleiben(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("bleiben", 1) - 0.1
    if t < t1:
        m = eio((t - V.wt("bleiben", 0, "zusammengelegt")) / 0.8)
        flight_card(d, 300, lerp(700, 790, m), k, "FLUG 1", "Sommer 1991")
        flight_card(d, 300, lerp(880, 790, m), k * (1 - m * 0.8), "FLUG 2", "Herbst 1991", (255, 170, 60))
        kx = kw(V, t, "bleiben", 0, "Ersatzmann")
        if True:
            person(d, 790, 880, 120, (200, 206, 220), k)
            pill_k(d, 790, 1080, "Ersatzmann", F("black", 42), A(WHITE, k), (20, 20, 40, int(230 * k)))
            if kx > 0:
                d.line([690, 740, lerp(690, 890, kx), lerp(740, 1000, kx)], fill=A(RED, 1), width=22)
                if kx > 0.5: d.line([890, 740, lerp(890, 690, (kx - 0.5) * 2), lerp(740, 1000, (kx - 0.5) * 2)], fill=A(RED, 1), width=22)
        head(im, d, k, "2 FLÜGE → 1 FLUG", "sein Ersatzmann fliegt nicht", subk=kw(V, t, "bleiben", 0, "Ersatzmann"), subcol=RED)
    else:
        kk = eo((t - t1) / 0.35)
        paste_c(im, earthp(420, 0.4 + t * 0.01), 540, 1560, kk); d = ImageDraw.Draw(im, "RGBA")
        mx, my = 470 + 20 * math.sin(t * 0.4), 850 + 6 * math.sin(t * 1.1)
        put(im, mir(), mx, my, 1.25, 0, kk); d = ImageDraw.Draw(im, "RGBA")
        kr = kw(V, t, "bleiben", 1, "Rückkehrkapsel")
        if kr > 0:
            sx, sy = mx + SOYUZ_DX * 1.25, my
            r = 90 + 8 * math.sin(t * 5)
            d.ellipse([sx - r, sy - r, sx + r, sy + r], outline=A(LIME, kr), width=8)
            pill_k(d, sx - 150, sy + 150, "Rückkehrkapsel", F("black", 42), A(LIME, kr), (20, 30, 20, int(240 * kr)))
        head(im, d, kk, "ER BLEIBT OBEN", "freiwillig", subk=kw(V, t, "bleiben", 1, "bleibt"), subcol=LIME)

def unten(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("unten", 1) - 0.1; t2 = V.lt("unten", 2) - 0.1
    if t < t2:
        d.rectangle([0, 1120, W, 1180], fill=A((70, 90, 70), k))
        for j in range(7):
            x = 60 + j * 150; h = 140 + (j * 53) % 120
            d.rectangle([x, 1120 - h, x + 110, 1120], fill=A((80, 96, 130), k * 0.6))
        sw = eio((t - V.wt("unten", 0, "plötzlich")) / 0.7)
        if t < t1:
            city_sign(d, 540, lerp(820, 700, sw), k * (1 - 0.4 * sw), "LENINGRAD", 1.0 if sw < 0.01 else lerp(1.0, 0.7, sw), cross=sw)
            if sw > 0: city_sign(d, 540, 940, sw, "SANKT PETERSBURG", lerp(0.6, 1.0, sw))
            head(im, d, k, "SEPTEMBER 1991", "seine Heimatstadt bekommt einen neuen Namen", subk=kw(V, t, "unten", 0, "Heimatstadt"), subcol=GOLD)
        else:
            kk = eo((t - t1) / 0.35)
            city_sign(d, 540, 760, 1, "SANKT PETERSBURG", 1.0)
            suitcase(d, lerp(-200, 330, kk), 1060, 1.0, 1, 4 * math.sin(t * 3))
            kq = kw(V, t, "unten", 1, "neuen")
            if kq > 0: txt(d, (760, 1000), "?", font=F("black", 200), fill=A(GOLD, kq), anchor="mm")
            head(im, d, kk, "ZURÜCK AUS DEN FERIEN …", "und die Stadt heisst anders", subk=kw(V, t, "unten", 1, "Stadt"), subcol=GOLD)
    else:
        kk = eo((t - t2) / 0.35); hi = "Kasachstan" if kw(V, t, "unten", 2, "Kasachstan") > 0 else None
        split = 0.3 * eio((t - t2) / 1.2)
        ussr_map(im, MAP_X, MAP_Y, kk, split, 0.6 * eio((t - t2) / 1.2), hi=hi, t=t); d = ImageDraw.Draw(im, "RGBA")
        bx, by = map_pt(MAP_X, MAP_Y, 63.3, 45.9, "Kasachstan", split)
        kb = kw(V, t, "unten", 2, "Baikonur")
        if kb > 0:
            r = 18 + 6 * math.sin(t * 6); d.ellipse([bx - r, by - r, bx + r, by + r], fill=A(RED, kb), outline=A(WHITE, kb), width=5)
            pill_k(d, bx, by - 70, "Baikonur", F("black", 40), A(WHITE, kb), (20, 20, 40, int(230 * kb)))
        if hi:
            kh = kw(V, t, "unten", 2, "Kasachstan")
            pill_k(d, bx + 40, by + 90, "KASACHSTAN", F("black", 46), A(GOLD, kh), (40, 20, 10, int(240 * kh)))
        if t > V.lt("unten", 3) - 0.1:
            kq = clamp((t - V.lt("unten", 3) + 0.1) / 0.3)
            txt(d, (bx - 260, by - 40), "?", font=F("black", 170), fill=A(GOLD, kq), anchor="mm")
        head(im, d, kk, "BAIKONUR: AUSLAND", "der Startplatz liegt bald in Kasachstan", subk=kw(V, t, "unten", 2, "Kasachstan"), subcol=GOLD)

def dezember(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35); t1 = V.lt("dezember", 1) - 0.1
    if t < t1:
        u = eio((t - V.wt("dezember", 0, "gibt")) / 1.4)
        ussr_map(im, MAP_X, 700, k, 0.3 + 0.7 * u, 0.6 + 0.4 * u, t=t); d = ImageDraw.Draw(im, "RGBA")
        date_card(d, 820, 760, kw(V, t, "dezember", 0, "26"), "DEZ 1991", "26", 0.5)
        head(im, d, k, "26. DEZEMBER 1991", "die Sowjetunion gibt es nicht mehr", subk=kw(V, t, "dezember", 0, "Sowjetunion"), subcol=RED)
    else:
        kk = eo((t - t1) / 0.35)
        ex, ey = 450, 940
        paste_c(im, earthp(250, 1.0 + t * 0.03), ex, ey, kk); d = ImageDraw.Draw(im, "RGBA")
        for j in range(0, 72, 2):
            a0, a1 = j / 72 * 2 * math.pi, (j + 1) / 72 * 2 * math.pi
            d.line([ex + 360 * math.cos(a0), ey + 110 * math.sin(a0), ex + 360 * math.cos(a1), ey + 110 * math.sin(a1)], fill=A(WHITE, kk * 0.5), width=4)
        a = t * 0.9; mx, my = ex + 360 * math.cos(a), ey + 110 * math.sin(a)
        put(im, mir(), mx, my, 0.3, 0, kk); d = ImageDraw.Draw(im, "RGBA")
        if math.sin(a) < 0: paste_c(im, earthp(250, 1.0 + t * 0.03), ex, ey, kk); d = ImageDraw.Draw(im, "RGBA")
        g = eio((t - V.wt("dezember", 1, "nicht")) / 1.0)
        put(im, passport("sov", g), 880, 760, 0.62, 8, kk); d = ImageDraw.Draw(im, "RGBA")
        if g > 0.5: stamp(im, "UNGÜLTIG?", RED, 880, 760, clamp((g - 0.5) * 2), rot=-14, size=46)
        head(im, d, kk, "BÜRGER VON NIRGENDWO", "eines Landes, das es nicht mehr gibt", subk=kw(V, t, "dezember", 1, "Landes"), subcol=GOLD)

def landung(V, im, d, t, sc):
    k = eo((t - sc["start"]) / 0.35)
    t1, t2, t4 = V.lt("landung", 1) - 0.1, V.lt("landung", 2) - 0.1, V.lt("landung", 4) - 0.1
    if t < t1:
        steppe(d, k)
        u = clamp((t - sc["start"]) / (t1 - sc["start"]))
        capsule(d, 420, lerp(900, 1050, eio(u)), 0.8, k, t)
        date_card(d, 840, 760, kw(V, t, "landung", 0, "25"), "MÄRZ 1992", "25", 0.5)
        kc = kw(V, t, "landung", 0, "311")
        if kc > 0: pill_k(d, 840, 1000, "311 Tage", F("black", 56), A(GOLD, kc), (40, 20, 10, int(240 * kc)))
        head(im, d, k, "LANDUNG IN KASACHSTAN", "25. März 1992", subk=kw(V, t, "landung", 0, "25"), subcol=GOLD)
    elif t < t2:
        kk = eo((t - t1) / 0.35)
        ex, ey = 540, 900
        paste_c(im, earthp(230, 0.5 + t * 0.4), ex, ey, kk); d = ImageDraw.Draw(im, "RGBA")
        u = eio((t - V.lt("landung", 1)) / 2.4); a = t * 6
        d.ellipse([ex - 330, ey - 330, ex + 330, ey + 330], outline=A(WHITE, kk * 0.4), width=4)
        mx, my = ex + 330 * math.cos(a), ey + 330 * math.sin(a)
        d.ellipse([mx - 14, my - 14, mx + 14, my + 14], fill=A(WHITE, kk))
        n = int(4900 * u)
        txt(d, (ex, ey), f"{n:,}".replace(",", "'"), font=F("black", 110), fill=A(GOLD, kk * clamp(u * 5)), anchor="mm")
        head(im, d, kk, "FAST 5000 RUNDEN", "um die Erde", subk=kw(V, t, "landung", 1, "5000"), subcol=CYAN)
    elif t < t4:
        kk = eo((t - t2) / 0.35)
        sw = eio((t - V.wt("landung", 2, "gelandet")) / 0.6)
        put(im, passport("sov"), lerp(540, 300, eio((t - V.wt("landung", 2, "Gestartet")) / 0.6)), 870, 1.05, -6, kk); d = ImageDraw.Draw(im, "RGBA")
        if sw > 0:
            put(im, passport("rus"), lerp(1100, 780, sw), 870, 1.05, 6, sw); d = ImageDraw.Draw(im, "RGBA")
            txt(d, (540, 880), "→", font=F("black", 120), fill=A(GOLD, sw), anchor="mm")
        head(im, d, kk, "GESTARTET ALS SOWJETBÜRGER", "gelandet als Russe", subk=kw(V, t, "landung", 2, "gelandet"), subcol=GOLD)
    else:
        kk = eo((t - t4) / 0.35)
        cosmonaut(d, 540, 820, 1.0, kk)
        for j in range(14):
            a = j / 14 * 2 * math.pi + t * 0.2; r = 360
            d.line([540 + (r - 20) * math.cos(a), 880 + (r - 20) * math.sin(a) * 0.8, 540 + r * math.cos(a), 880 + r * math.sin(a) * 0.8], fill=A(GOLD, kk * 0.7), width=6)
        head(im, d, kk, "DER LETZTE SOWJETBÜRGER", "so nennt man ihn bis heute", subk=kw(V, t, "landung", 4, "letzten"), subcol=GOLD)

def end(V, im, d, t, sc):
    # same picture as the first frame of the hook: intact map and Mir (seamless loop)
    d = hook_picture(im, d, t, 0.0, 0.0)
    end_cta(V, im, d, t, "WÄRST DU OBEN GEBLIEBEN?", "JA oder NEIN?", "Schreib es in die Kommentare")

DRAW = dict(hook=hook, start=start, bleiben=bleiben, unten=unten, dezember=dezember, landung=landung, end=end)

def sfx(V, fx):
    story_sfx(V, fx); W_ = V.wt
    fx.lib("space_ambience_loop", 0.0, 0.05); fx.impact(W_("hook", 0, "weg"), 0.45); fx.lib("crack", W_("hook", 1, "löst"), 0.14)
    fx.lib("rocket", W_("start", 0, "startet"), 0.12); fx.ding(W_("start", 0, "1991"), 1319, 0.1)
    for j in range(5): fx.tick(W_("start", 1, "Geplant") + j * 0.12, 0.05)
    fx.whoosh(W_("bleiben", 0, "zusammengelegt"), 0.6, 0.1); fx.lib("wrong", W_("bleiben", 0, "Ersatzmann"), 0.1)
    fx.lib("correct", W_("bleiben", 1, "Rückkehrkapsel"), 0.1)
    fx.lib("glitch", W_("unten", 0, "plötzlich"), 0.08); fx.whoosh(V.lt("unten", 1), 0.8, 0.1)
    fx.lib("sting", W_("unten", 2, "Kasachstan"), 0.1); fx.lib("oxi_blip", V.lt("unten", 3), 0.12)
    fx.impact(W_("dezember", 0, "26"), 0.4); fx.lib("crack", W_("dezember", 0, "gibt"), 0.12); fx.lib("oxi_jump", V.lt("dezember", 2), 0.12)
    fx.whoosh(V.lt("landung"), 1.2, 0.1); fx.ding(W_("landung", 0, "311"), 1568, 0.1)
    fx.lib("tick_loop", V.lt("landung", 1), 0.05); fx.impact(W_("landung", 2, "gelandet"), 0.35)
    fx.chime(V.lt("landung", 4))

# Oxi: (x, y, size, flip); glides between spots
def spot(V, t):
    k = V.at(t)["key"]
    if k == "start": return (930, 1110, 0.4, True) if t < V.lt("start", 1) - 0.1 else (110, 1120, 0.36, False)
    if k == "bleiben": return (960, 1110, 0.36, True) if t < V.lt("bleiben", 1) - 0.1 else (920, 1120, 0.4, True)
    if k == "unten":
        if t < V.lt("unten", 2) - 0.1: return (930, 1080, 0.44, True)
        if t < V.lt("unten", 3) - 0.1: return (950, 1140, 0.36, True)
        return (880, 1080, 0.52, True)
    if k == "dezember": return (950, 1140, 0.36, True) if t < V.lt("dezember", 2) - 0.1 else (860, 1050, 0.52, True)
    if k == "landung":
        if t < V.lt("landung", 1) - 0.1: return (900, 1110, 0.42, True)
        if t < V.lt("landung", 2) - 0.1: return (930, 1110, 0.4, True)
        if t < V.lt("landung", 4) - 0.1: return (540, 1110, 0.44, False) if t < V.lt("landung", 3) - 0.1 else (540, 1080, 0.52, False)
        return (900, 1110, 0.42, True)
    return (950, 1140, 0.36, True)
def post(V, im, t, i):
    x = y = s = 0.0; n = 8
    for j in range(n): a, b, c, fl = spot(V, max(0, t - 0.3 * j / n)); x += a / n; y += b / n; s += c / n
    fl = spot(V, t)[3]
    if t < 0.4: x += 300 * (1 - eo(t / 0.4))
    pose, face = _auto(V, t)
    if V.wt("dezember", 0, "gibt") < t < V.lt("dezember", 1): pose, face = "shock", "wow"
    return draw_on(im, x, y, s, pose, face, t, fl)
