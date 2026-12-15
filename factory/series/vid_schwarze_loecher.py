from common import *

# ---------------- black hole sprite: shadow + glowing accretion disk + lensed ring
_bh = {}
def blackhole(R, t, k=1.0):
    key = R
    if key not in _bh:
        S = int(R * 5.2)
        yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
        x, y = (xx - S / 2) / R, (yy - S / 2) / R
        r = np.sqrt(x ** 2 + y ** 2)
        ang = np.arctan2(y, x)
        # thin tilted disk (ellipse) + lensed photon ring
        ed = np.sqrt(x ** 2 + (y / 0.22) ** 2)
        disk = np.exp(-((ed - 1.9) / 0.55) ** 2) * (ed > 1.15)
        ring = np.exp(-((r - 1.18) / 0.10) ** 2)
        halo = np.exp(-((r - 1.25) / 0.5) ** 2) * 0.45
        _bh[key] = (S, x, y, r, ang, disk, ring, halo)
    S, x, y, r, ang, disk, ring, halo = _bh[key]
    swirl = 0.75 + 0.25 * np.sin(ang * 3 - t * 2.5 + r * 2)
    bright = (disk * swirl * (1 + 0.6 * np.tanh(x)) + ring * 1.2 + halo) * k
    col = np.stack([255 * np.clip(bright * 1.1, 0, 1), 170 * np.clip(bright, 0, 1.2), 70 * np.clip(bright * 0.8, 0, 1)], -1)
    # front part of the disk passes in front of the shadow
    front = (y > 0) & (np.abs(y / 0.22) < 3.5)
    shadow = (r < 1.0) & ~(front & (disk > 0.15))
    alpha = np.clip(bright * 255, 0, 255)
    alpha = np.where(shadow, 255 * k, alpha)
    col = np.where(shadow[..., None], 0, col)
    out = np.dstack([col, alpha]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")

THEMES = {"space": ((5, 3, 12), (30, 10, 35)), "void": ((0, 0, 0), (8, 4, 14)), "galaxy": ((10, 6, 30), (40, 20, 60))}
STAR_WEIGHT = {"space": 1.0, "galaxy": 1.0, "void": 0.6}
MUSIC = dict(root=45, bpm=84, seed=41)

def theme_for(V, t):
    k = V.at(t)["key"]
    if k == "sun" and t > V.wt("sun", 1, "dunkel") - 0.2: return "void"
    if k == "sgr": return "galaxy"
    return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def hook(V, im, d, t, sc):
    draw_hook_common(V, im, d, t, sc, "SCHWARZE LÖCHER", lambda im, d, t, x, y, k: paste_c(im, blackhole(115, t, k), x, y, 1.0))

def light(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 620, 760
    paste_c(im, blackhole(110, t, kin), cx, cy)
    tl = V.wt("light", 0, "Licht")
    for k in range(7):
        y0 = 520 + k * 80
        g = clamp((t - tl - k * 0.12) / 1.6)
        if g <= 0: continue
        pts = []
        for j in range(40):
            u = j / 39 * g
            x = lerp(60, cx, u)
            pull = (1 - abs(y0 - cy) / 300)
            y = lerp(y0, cy, u ** 3 * (0.6 + 0.4 * pull))
            pts.append((x, y))
        d.line(pts, fill=(255, 245, 160, 220), width=6)
        if g >= 1: continue
        hx, hy = pts[-1]; d.ellipse([hx - 9, hy - 9, hx + 9, hy + 9], fill=(255, 255, 220, 255))
    stamp(im, "KEIN ENTKOMMEN", RED, 540, 420, clamp((t - V.wt("light", 0, "entkommen")) / 0.35), rot=-5, size=80)

def clock(d, cx, cy, r, hours, col, k, label):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(15, 8, 20, int(230 * k)), outline=A(col, k), width=10)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        d.line([cx + (r - 14) * math.cos(a), cy + (r - 14) * math.sin(a), cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a)], fill=A(WHITE, k), width=6)
    am = math.radians(hours * 360 - 90); ah = math.radians(hours * 30 - 90)
    d.line([cx, cy, cx + (r - 60) * math.cos(am), cy + (r - 60) * math.sin(am)], fill=A(col, k), width=9)
    d.line([cx, cy, cx + (r - 100) * math.cos(ah), cy + (r - 100) * math.sin(ah)], fill=A(WHITE, k), width=13)
    d.text((cx, cy + r + 50), label, font=F("black", 46), fill=A(col, k), anchor="mm")

def time(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, blackhole(90, t, kin), 760, 820)
    tz = V.wt("time", 0, "Zeit") - 0.6
    run_ = max(0, t - tz)
    clock(d, 280, 560, 170, run_ * 0.9, CYAN, kin, "weit weg")
    clock(d, 760, 560 + 0, 120, run_ * 0.12, ORANGE, kin, "")
    d.text((760, 410), "nah dran", font=F("black", 46), fill=A(ORANGE, kin), anchor="mm")
    pop_text(im, "LANGSAMER", F("black", 110), CREAM, 540, 1080, clamp((t - V.wt("time", 0, "langsamer")) / 0.35))

def astronaut(im, cx, cy, sx, sy, k):
    sp = Image.new("RGBA", (200, 300), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
    ds.rounded_rectangle([55, 90, 145, 230], 30, fill=(235, 235, 240))
    ds.ellipse([60, 20, 140, 100], fill=(235, 235, 240)); ds.ellipse([75, 38, 125, 80], fill=(60, 120, 200))
    ds.rounded_rectangle([20, 100, 60, 200], 18, fill=(225, 225, 230)); ds.rounded_rectangle([140, 100, 180, 200], 18, fill=(225, 225, 230))
    ds.rounded_rectangle([62, 220, 96, 295], 14, fill=(225, 225, 230)); ds.rounded_rectangle([104, 220, 138, 295], 14, fill=(225, 225, 230))
    ds.rectangle([80, 130, 120, 160], fill=(255, 140, 50))
    sp = sp.resize((max(4, int(200 * sx)), max(4, int(300 * sy))), Image.BILINEAR)
    paste_c(im, sp, cx, cy, k)

def spaghetti(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, blackhole(120, t, kin), 540, 1000)
    g = eio((t - V.wt("spaghetti", 0, "Länge") + 0.4) / 2.0)
    y = lerp(420, 760, g)
    astronaut(im, 540, y, lerp(0.9, 0.22, g), lerp(0.9, 2.2, g), kin * (1 - clamp((g - 0.95) / 0.05) * 0.0))
    pop_text(im, "SPAGHETTI!", F("black", 120), GOLD, 540, 330, clamp((t - V.wt("spaghetti", 0, "Spaghetti")) / 0.35))

def sgr(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 740
    zoom = 1 + 2.2 * eio((t - V.wt("sgr", 0, "Zentrum")) / 1.6)
    rng = np.random.default_rng(2)
    for k in range(900):
        arm = k % 2; rr = rng.random() ** 0.7 * 420
        a = arm * math.pi + rr / 90 + rng.normal(0, 0.25) + t * 0.08
        x, y = cx + rr * math.cos(a) * zoom, cy + rr * math.sin(a) * 0.5 * zoom
        if not (0 < x < W and 250 < y < 1180): continue
        s = 2 + rng.random() * 2.5
        col = (200 + int(55 * rng.random()), 190, 255) if rr > 150 else (255, 220, 160)
        d.ellipse([x - s, y - s, x + s, y + s], fill=col + (int(220 * kin),))
    glow_disc(d, cx, cy, 30 * zoom ** 0.5, (255, 220, 160), kin)
    kb = eo((t - V.wt("sgr", 0, "Schwarzes") + 0.1) / 0.5)
    if kb > 0: paste_c(im, blackhole(70, t, kb), cx, cy)
    if kb > 0: d.text((cx, cy - 210), "Sagittarius A*", font=F("black", 56), fill=A(WHITE, kb), anchor="mm")
    m = int(4 * eio((t - V.wt("sgr", 0, "4")) / 1.0))
    pop_text(im, f"{m} Mio. Sonnen", F("black", 104), CREAM, 540, 1040, clamp((t - V.wt("sgr", 0, "4")) / 0.35))

def marble(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    g = eio((t - V.wt("marble", 0, "pressen") + 0.3) / 1.6)
    r = int(lerp(260, 18, g))
    if g < 0.98:
        e = earth(max(10, r)); paste_c(im, e, 540, 720, kin)
        if g > 0.5: d.ellipse([540 - r - 2, 720 - r - 2, 540 + r + 2, 720 + r + 2], fill=(0, 0, 0, int(255 * (g - 0.5) * 2)))
    else:
        glow_disc(d, 540, 720, 18, (255, 170, 80), 1.0, rings=((2.2, 40), (1.6, 90)))
        d.ellipse([540 - 18, 720 - 18, 540 + 18, 720 + 18], fill=(0, 0, 0, 255))
    for k in range(10):
        a = k * 36 + t * 30; R0 = lerp(420, 120, g)
        x0, y0 = 540 + R0 * math.cos(math.radians(a)), 720 + R0 * math.sin(math.radians(a))
        arrow(d, x0, y0, 540 + (R0 - 70) * math.cos(math.radians(a)), 720 + (R0 - 70) * math.sin(math.radians(a)), A(WHITE, kin * 0.6 * (1 - g)), 6, 22)
    pop_text(im, "≈ 9 mm", F("black", 130), CREAM, 540, 380, clamp((t - V.wt("marble", 0, "Murmel")) / 0.35))
    pop_text(im, "so klein wie eine Murmel", F("bold", 52), ORANGE, 540, 1000, clamp((t - V.wt("marble", 0, "Murmel") - 0.2) / 0.35))

def photo(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tf = V.wt("photo", 0, "Foto")
    k = eo((lt - 0.15) / 0.5); kf = eo((t - tf) / 0.6)
    if k > 0:
        sp = Image.new("RGBA", (560, 660), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
        ds.rectangle([0, 0, 560, 660], fill=(245, 242, 235))
        ds.rectangle([40, 40, 520, 520], fill=(10, 5, 5))
        ring = Image.new("RGBA", (480, 480), (0, 0, 0, 0)); dr = ImageDraw.Draw(ring)
        dr.ellipse([90, 90, 390, 390], outline=(255, 150, 40), width=70)
        dr.ellipse([120, 100, 300, 380], outline=(255, 210, 120), width=40)
        ring = ring.filter(ImageFilter.GaussianBlur(26))
        if kf > 0:
            ring.putalpha(ring.getchannel("A").point(lambda v: int(v * kf))); sp.paste(ring, (40, 40), ring)
        ds.text((280, 590), "M87*", font=F("black", 56), fill=(40, 30, 30), anchor="mm")
        sp = sp.rotate(-4 + 4 * (1 - k), expand=True, resample=Image.BICUBIC)
        sc_ = lerp(1.3, 1.0, k); sp = sp.resize((int(sp.width * sc_), int(sp.height * sc_)), Image.BILINEAR)
        paste_c(im, sp, 540, 700, k)
    stamp(im, "2019", RED, 820, 1010, clamp((t - V.wt("photo", 0, "2019")) / 0.35), rot=-10, size=110)
    if 0 <= t - tf < 0.25: d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(200 * (1 - (t - tf) / 0.25))))

def sun(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    cx, cy = 540, 720
    tb = V.wt("sun", 0, "Schwarzes")
    kb = eio((t - tb) / 0.6)
    if kb < 1:
        glow_disc(d, cx, cy, 110, (255, 190, 60), kin * (1 - kb))
        d.ellipse([cx - 110, cy - 110, cx + 110, cy + 110], fill=(255, 220, 110, int(255 * kin * (1 - kb))))
    if kb > 0: paste_c(im, blackhole(30, t, kb), cx, cy)
    d.ellipse([cx - 380, cy - 160, cx + 380, cy + 160], outline=A(WHITE, 0.3 * kin), width=3)
    a = t * 0.9; ex, ey = cx + 380 * math.cos(a), cy + 160 * math.sin(a)
    dark = clamp((t - V.wt("sun", 1, "dunkel")) / 0.5)
    e = earth(46).copy()
    if dark > 0: e = Image.blend(e, Image.new("RGBA", e.size, (10, 10, 20, 0)), 0)
    paste_c(im, e, ex, ey, kin * (1 - 0.65 * dark))
    pop_text(im, "...kreist weiter", F("black", 90), CREAM, 540, 380, clamp((t - V.wt("sun", 0, "kreisen")) / 0.35))
    if dark > 0: d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(120 * dark)))
    pop_text(im, "DUNKEL.", F("black", 130), (160, 160, 190), 540, 1060, dark)

def outro(V, im, d, t, sc):
    draw_outro_common(V, im, d, t, sc, lambda im, d, t, x, y, k: paste_c(im, blackhole(85, t, k), x, y, 1.0))

DRAW = dict(hook=hook, light=light, time=time, spaghetti=spaghetti, sgr=sgr, marble=marble, photo=photo, sun=sun, outro=outro)

def sfx(V, fx):
    fx.drone(0.0, V.S("hook")["end"] + 0.5, 50, 0.07)
    tl = V.wt("light", 0, "Licht")
    for k in range(7): fx.whistle_down(tl + k * 0.12, 1.4, 0.025)
    fx.impact(V.wt("light", 0, "entkommen"), 0.5)
    tz = V.wt("time", 0, "Zeit") - 0.6
    for k in range(14): fx.tick(tz + k * 0.25, 0.05)
    for k in range(3): fx.tick(tz + k * 1.4 + 0.1, 0.1)
    fx.whistle_down(V.wt("spaghetti", 0, "Länge") - 0.4, 2.0, 0.07); fx.boing(V.wt("spaghetti", 0, "Spaghetti"), 0.14)
    fx.whoosh(V.wt("sgr", 0, "Zentrum"), 1.6, 0.3); fx.drone(V.lt("sgr"), 5.0, 40, 0.07)
    fx.rumble(V.wt("marble", 0, "pressen") - 0.3, 1.8, 0.35); fx.pop(V.wt("marble", 0, "Murmel"), 1500, 0.2)
    fx.shutter(V.wt("photo", 0, "Foto"), 0.35); fx.impact(V.wt("photo", 0, "2019"), 0.4)
    fx.whoosh(V.wt("sun", 0, "Schwarzes") - 0.2, 0.8, 0.3, rev=True); fx.heartbeat(V.wt("sun", 1, "dunkel"), 0.5); fx.heartbeat(V.wt("sun", 1, "dunkel") + 0.9, 0.4)
