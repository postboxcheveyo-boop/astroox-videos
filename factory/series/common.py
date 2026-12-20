"""Shared look of the series: fonts, helpers, planet renderer, background, captions,
progress bar, timeline and the frame loop. Each video module only supplies its scenes."""
import math, random, json, re, subprocess, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
_NM = sys.argv[1] if len(sys.argv) > 1 else ""
_DF = f"/home/claude/fx/series/{_NM}/dur.txt"
STORY = os.path.exists(_DF)            # story shorts: own length, no fact counter, no outro card
_D7 = f"/home/claude/fx/series/{_NM}/dur7.txt"   # 7-Fakten videos longer than 60 s (Helmut speaks slower)
LOOK2 = bool(_NM) and os.path.exists(f"/home/claude/fx/series/{_NM}/look2.txt")   # Look 2.0 (21.12.2026), only new shorts
DUR = float(open(_DF).read()) if STORY else (float(open(_D7).read()) if os.path.exists(_D7) else 60.0)
N = int(DUR * FPS)
FD = "/usr/share/fonts/opentype/inter/"
_fc = {}
def F(w, s):
    k = (w, s)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FD + {"black": "InterDisplay-Black.otf", "bold": "InterDisplay-Bold.otf",
                                          "xb": "InterDisplay-ExtraBold.otf", "med": "InterDisplay-Medium.otf"}[w], s)
    return _fc[k]

ORANGE, GOLD, CREAM, RED, CYAN, LIME, PINK, BLUE = (255, 140, 50), (255, 200, 80), (255, 236, 200), (255, 70, 60), (90, 210, 255), (170, 240, 90), (255, 90, 170), (90, 150, 255)
WHITE = (255, 255, 255)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def eio(t): t = clamp(t); return t * t * (3 - 2 * t)
def back(t):
    t = clamp(t); c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def lerp(a, b, t): return a + (b - a) * t
def lerpc(a, b, t): return tuple(int(lerp(x, y, t)) for x, y in zip(a, b))
def A(c, a): return tuple(c[:3]) + (int(clamp(a) * 255),)

# ------------------------------------------------------------------ textures
def value_noise(h, w, cells, seed):
    r = np.random.default_rng(seed).random((cells[0] + 1, cells[1] + 1)); r[:, -1] = r[:, 0]
    return np.asarray(Image.fromarray((r * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
TH, TW = 512, 1024
def fbm(cells, octaves, seed):
    return sum(value_noise(TH, TW, (cells[0] * 2 ** o, cells[1] * 2 ** o), seed + o) / 2 ** o for o in range(octaves))
def palette_map(v, pal):
    pal = np.array(pal, np.float32); v = np.clip(v, 0, 1)
    x = v * (len(pal) - 1); i0 = np.floor(x).astype(int).clip(0, len(pal) - 2); f = (x - i0)[..., None]
    return pal[i0] * (1 - f) + pal[i0 + 1] * f
LAT = np.linspace(-1, 1, TH)[:, None]

# ------------------------------------------------------------------ sphere renderer
_geo = {}
def sphere_geom(r):
    if r in _geo: return _geo[r]
    pad = int(r * 0.35); S = 2 * (r + pad)
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    nx, ny = (xx - S / 2) / r, (yy - S / 2) / r
    d2 = nx ** 2 + ny ** 2; inside = d2 < 1
    nz = np.sqrt(np.clip(1 - d2, 0, 1))
    latg = np.arcsin(np.clip(-ny, -1, 1)); lon = np.arctan2(nx, nz)
    u0 = lon / (2 * np.pi) + 0.5
    vi = ((0.5 - latg / np.pi) * (TH - 1)).astype(np.int32).clip(0, TH - 1)
    L = np.array([-0.55, -0.45, 0.70]); L /= np.linalg.norm(L)
    lam = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
    shade = (0.10 + 0.95 * lam ** 0.8) * (0.75 + 0.25 * nz)
    d = np.sqrt(d2)
    glow = np.clip(1 - (d - 1) / 0.33, 0, 1) ** 2 * (d >= 1)
    rim = np.clip((d - 0.85) / 0.15, 0, 1) * inside
    _geo[r] = (S, inside, u0, vi, shade, glow, rim, nz)
    return _geo[r]

def planet(tex, r, rot, glow_col=(255, 170, 90), rim_col=(255, 200, 130), rim_amt=0.35, lit=True, glow_amt=150):
    S, inside, u0, vi, shade, glow, rim, nz = sphere_geom(r)
    ui = (((u0 + rot) % 1.0) * (TW - 1)).astype(np.int32)
    col = tex[vi, ui]
    if lit: col = col * shade[..., None]
    else: col = col * (0.75 + 0.35 * nz[..., None])    # self-luminous (sun): limb darkening only
    col = col * (1 - rim[..., None] * rim_amt) + np.array(rim_col) * (rim[..., None] * rim_amt)
    out = np.zeros((S, S, 4), np.float32)
    out[..., :3] = np.where(inside[..., None], col, np.array(glow_col))
    out[..., 3] = np.where(inside, 255, glow * glow_amt)
    return Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")

def paste_c(im, sprite, cx, cy, alpha=1.0):
    if alpha <= 0.01: return
    if alpha < 1:
        sprite = sprite.copy(); sprite.putalpha(sprite.getchannel("A").point(lambda v: int(v * alpha)))
    im.paste(sprite, (int(cx - sprite.width / 2), int(cy - sprite.height / 2)), sprite)

_earth = {}
def earth(r):
    if r in _earth: return _earth[r]
    S = 2 * r + 20
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([10, 10, S - 10, S - 10], fill=(40, 110, 210))
    for (a, b, c) in [(0.3, 0.35, 0.28), (0.62, 0.55, 0.22), (0.45, 0.75, 0.18)]:
        d.ellipse([S * a - S * c / 2, S * b - S * c / 2.6, S * a + S * c / 2, S * b + S * c / 2.6], fill=(70, 170, 90))
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse([10, 10, S - 10, S - 10], fill=255)
    im.putalpha(m); _earth[r] = im
    return im

# ------------------------------------------------------------------ drawing helpers
_ext = {}
def pop_text(im, txt, font, color, cx, cy, k, shadow=True):
    if k <= 0.01: return
    if LOOK2 and font.size >= 70:
        import look2 as L2
        key = (txt, font.size, color)
        if key not in _ext: _ext[key] = L2.extruded(txt, font, color, depth=max(8, font.size // 11))[0]
        sp = _ext[key]; sc = back(k)
        if abs(sc - 1) > 0.01: sp = sp.resize((max(1, int(sp.width * sc)), max(1, int(sp.height * sc))), Image.BILINEAR)
        paste_c(im, sp, cx + 4, cy + 6, clamp(k * 3)); return
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    bb = tmp.textbbox((0, 0), txt, font=font)
    w, h = bb[2] - bb[0] + 40, bb[3] - bb[1] + 40
    sp = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
    if shadow: ds.text((20 - bb[0] + 4, 20 - bb[1] + 6), txt, font=font, fill=(0, 0, 0, 150))
    ds.text((20 - bb[0], 20 - bb[1]), txt, font=font, fill=color)
    sc = back(k)
    if abs(sc - 1) > 0.01: sp = sp.resize((max(1, int(w * sc)), max(1, int(h * sc))), Image.BILINEAR)
    paste_c(im, sp, cx, cy, clamp(k * 3))

def pill(d, cx, cy, txt, font, bg_, fg, padx=34, h=None):
    tw = d.textlength(txt, font=font); h = h or font.size + 40
    d.rounded_rectangle([cx - tw / 2 - padx, cy - h / 2, cx + tw / 2 + padx, cy + h / 2], h / 2, fill=bg_)
    d.text((cx, cy), txt, font=font, fill=fg, anchor="mm")

def arrow_arc(d, cx, cy, r, a0, a1, color, width=14, head=36):
    pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, 40)]
    d.line(pts, fill=color, width=width, joint="curve")
    ex, ey = pts[-1]; px, py = pts[-3]; ang = math.atan2(ey - py, ex - px)
    tip = (ex + head * 0.6 * math.cos(ang), ey + head * 0.6 * math.sin(ang))
    l = (ex + head * 0.6 * math.cos(ang + 2.5), ey + head * 0.6 * math.sin(ang + 2.5))
    r_ = (ex + head * 0.6 * math.cos(ang - 2.5), ey + head * 0.6 * math.sin(ang - 2.5))
    d.polygon([tip, l, r_], fill=color)

def arrow(d, x0, y0, x1, y1, color, width=10, head=34):
    d.line([x0, y0, x1, y1], fill=color, width=width)
    ang = math.atan2(y1 - y0, x1 - x0)
    d.polygon([(x1 + head * 0.5 * math.cos(ang), y1 + head * 0.5 * math.sin(ang)),
               (x1 + head * 0.6 * math.cos(ang + 2.5), y1 + head * 0.6 * math.sin(ang + 2.5)),
               (x1 + head * 0.6 * math.cos(ang - 2.5), y1 + head * 0.6 * math.sin(ang - 2.5))], fill=color)

def glow_disc(d, cx, cy, r, col, alpha=1.0, rings=((2.0, 30), (1.5, 60), (1.2, 110))):
    for k, a in rings:
        d.ellipse([cx - r * k, cy - r * k, cx + r * k, cy + r * k], fill=A(col, a / 255 * alpha))

def stamp(im, txt, col, cx, cy, k, rot=-8, size=104):
    if k <= 0: return
    f = F("black", size); tw = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(txt, font=f)
    w, h = int(tw + 110), int(size * 1.85)
    sp = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
    ds.rounded_rectangle([8, 8, w - 8, h - 8], 30, outline=col, width=12)
    ds.text((w / 2, h / 2 + 4), txt, font=f, fill=col, anchor="mm")
    sp = sp.rotate(rot, expand=True, resample=Image.BICUBIC)
    s_ = 1.6 - 0.75 * eo(k)
    sp = sp.resize((int(sp.width * s_), int(sp.height * s_)), Image.BILINEAR)
    paste_c(im, sp, cx, cy, clamp(k * 2))

def de_num(n, dec=0):
    """Swiss number formatting: 1'300 / 15'000'000 / 99,8"""
    if dec: return f"{n:.{dec}f}".replace(".", ",")
    return f"{int(round(n)):,}".replace(",", "'")

# ------------------------------------------------------------------ timeline
LEAD0, LEAD, GAP, TAIL = 0.35, 0.60, 0.50, 0.95
_PF = f"/home/claude/fx/series/{_NM}/pace.json"      # optional per video: [LEAD0, LEAD, GAP, TAIL] (written by mkdur.py --tight)
if _NM and os.path.exists(_PF): LEAD0, LEAD, GAP, TAIL = json.load(open(_PF))
class Video:
    def __init__(self, name):
        self.name = name
        self.meta = json.load(open(f"/home/claude/fx/series/{name}/vo/meta.json"))
        keys = []
        for m in self.meta:
            if m["key"] not in keys: keys.append(m["key"])
        # spread spare time over the scene tails so the closing card stays ~3.6 s long
        need = sum(m["dur"] for m in self.meta) + LEAD0 + LEAD * (len(keys) - 1) + GAP * (len(self.meta) - len(keys)) + TAIL * (len(keys) - 1)
        # closing card: 3.0 s (story) / 3.6 s (7 Fakten); new shorts since 17.12.2026 get end.txt from mkdur.py (~1.2 s)
        _EF = f"/home/claude/fx/series/{name}/end.txt"
        hold = float(open(_EF).read()) if os.path.exists(_EF) else (3.0 if STORY else 3.6)
        extra = clamp((DUR - hold - need) / (len(keys) - 1), 0, 1.6)
        self.scenes, t = [], 0.0
        for k in keys:
            lines = [m for m in self.meta if m["key"] == k]
            st = t; t += LEAD0 if k == "hook" else LEAD
            ls = []
            for i, m in enumerate(lines):
                if i: t += GAP
                ls.append(dict(m, t0=t, t1=t + m["dur"])); t += m["dur"]
            t += TAIL + (extra if k != "outro" else 0)
            self.scenes.append(dict(key=k, start=st, end=t, lines=ls))
        self.scenes[-1]["end"] = DUR
        self.fact_keys = [] if STORY else [s["key"] for s in self.scenes if s["key"] not in ("hook", "outro")]
        self.speech_end = self.scenes[-1]["lines"][-1]["t1"]
    def S(self, key): return next(s for s in self.scenes if s["key"] == key)
    def at(self, t):
        for s in self.scenes:
            if s["start"] <= t < s["end"]: return s
        return self.scenes[-1]
    def wt(self, key, line, word):
        """start time of a caption word; word may be an index or the word text (first match)"""
        L = self.S(key)["lines"][line]
        if isinstance(word, str):
            idx = next(i for i, w in enumerate(L["words"]) if re.sub(r"[^\wäöüÄÖÜß']", "", w[0]).lower().startswith(word.lower()))
        else: idx = word
        return L["t0"] + L["words"][idx][1]
    def lt(self, key, line=0, end=False):
        L = self.S(key)["lines"][line]; return L["t1"] if end else L["t0"]

# ------------------------------------------------------------------ background & frame
yv = np.linspace(0, 1, H)[:, None, None]
def bg(top, bot):
    g = (np.array(top) * (1 - yv) + np.array(bot) * yv)
    return Image.fromarray(np.broadcast_to(g, (H, 1, 3)).astype(np.uint8)).resize((W, H), Image.NEAREST)
random.seed(11)
STARS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(0.6, 2.6), random.uniform(0, 6.28), random.uniform(0.2, 1.0)) for _ in range(260)]

def captions(V, d, t):
    sc = V.at(t); lines = sc["lines"]; cur = None
    for i, L in enumerate(lines):
        nxt = lines[i + 1]["t0"] if i + 1 < len(lines) else sc["end"]
        if L["t0"] - 0.12 <= t < nxt - 0.05: cur = L
    if cur is None: return
    if sc["key"] in ("outro", "end") and t > cur["t1"] + 0.4: return
    font = F("black", 64); words = cur["words"]
    rows, row, wsum = [], [], 0; sp = d.textlength(" ", font=font)
    for wi, (w, a, b) in enumerate(words):
        wl = d.textlength(w, font=font)
        if row and wsum + sp + wl > 900: rows.append(row); row, wsum = [], 0
        row.append((wi, w, wl)); wsum += (sp if len(row) > 1 else 0) + wl
    rows.append(row)
    lh = 84; top = 1325 - len(rows) * lh / 2
    kin = eo((t - cur["t0"] + 0.12) / 0.2)
    maxw = max(sum(x[2] for x in r) + sp * (len(r) - 1) for r in rows)
    oxi_line = cur.get("speaker") == "oxi"          # Oxi's interjections: orange speech box
    d.rounded_rectangle([540 - maxw / 2 - 36, top - 22, 540 + maxw / 2 + 36, top + len(rows) * lh + 14], 32,
                        fill=(255, 138, 61, int(235 * kin)) if oxi_line else (10, 4, 12, int(150 * kin)))
    lt = t - cur["t0"]; active = -1
    for wi, (w, a, b) in enumerate(words):
        if lt >= a - 0.03: active = wi
    for ri, r in enumerate(rows):
        rw = sum(x[2] for x in r) + sp * (len(r) - 1); x = 540 - rw / 2
        y = top + ri * lh + lh / 2 + (1 - kin) * 20
        for wi, w, wl in r:
            if LOOK2 and wi == active and not oxi_line:
                import look2 as L2; L2.stack_caption_glow(d, x, y, wl, font, GOLD)
            col = GOLD + (255,) if wi == active else (255, 255, 255, int((255 if wi < active else 150) * kin))
            if oxi_line: col = (11, 15, 38, int(255 * kin)) if wi <= active else (11, 15, 38, int(150 * kin))
            if not oxi_line: d.text((x + 3, y + 5), w, font=font, fill=(0, 0, 0, int(160 * kin)), anchor="lm")
            d.text((x, y), w, font=font, fill=col, anchor="lm"); x += wl + sp

def draw_hook_common(V, im, d, t, sc, title, sprite_fn, title_col=CREAM, pill_col=ORANGE):
    lt = t - sc["start"]; k = eo(lt / 0.8)
    sprite_fn(im, d, t, 540, lerp(1000, 890, k), k)
    pop_text(im, title, F("black", 190 if len(title) <= 7 else (130 if len(title) <= 10 else 98)), title_col, 540, 360, clamp((lt - 0.1) / 0.5))
    k2 = clamp((lt - 0.55) / 0.4)
    if k2 > 0: pill(d, 540, 520, "7 UNGLAUBLICHE FAKTEN", F("black", 50), A(pill_col, k2), (30, 10, 10, int(255 * k2)))

def draw_outro_common(V, im, d, t, sc, sprite_fn, sub="Mehr Weltall-Fakten"):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    tend = sc["lines"][0]["t1"]; tkom = V.wt("outro", 0, "Schreib")
    k1 = 1 - eio((t - tend - 0.1) / 0.35)
    if k1 > 0:
        sp = Image.new("RGBA", (640, 520), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
        ds.rounded_rectangle([10, 10, 630, 400], 80, fill=(255, 255, 255))
        ds.polygon([(150, 390), (130, 510), (260, 395)], fill=(255, 255, 255))
        for x0 in (170, 290, 410): ds.ellipse([x0, 165, x0 + 60, 225], fill=ORANGE)
        sc_ = back(clamp(lt / 0.5))
        sp2 = sp.resize((int(640 * sc_), int(520 * sc_)), Image.BILINEAR) if abs(sc_ - 1) > 0.01 else sp
        paste_c(im, sp2, 540, 650 + 10 * math.sin(t * 3), kin * k1)
        kk = clamp((t - tkom) / 0.3)
        if kk > 0: pill(d, 540, 1000, "KOMMENTIERE!", F("black", 56), A(ORANGE, kk * k1), (30, 10, 10, int(255 * kk * k1)))
    k2 = eo((t - tend - 0.2) / 0.5)
    if k2 > 0:
        sprite_fn(im, d, t, 540, lerp(1100, 880, k2), k2)
        pop_text(im, "Folge für mehr!", F("black", 112), CREAM, 540, 400, clamp((t - tend - 0.3) / 0.4))
        pop_text(im, sub, F("bold", 56), ORANGE, 540, 520, clamp((t - tend - 0.5) / 0.4))

class Frame:
    """Generic frame composer; the video module supplies THEMES, theme_for, backdrop, DRAW."""
    def __init__(self, V, mod):
        self.V, self.m = V, mod
        self.th = {k: (1.0 if k == "space" else 0.0) for k in mod.THEMES}
        self.bd = 0.0
    def reset_for(self, t):
        self.th = {k: (1.0 if k == self.m.theme_for(self.V, t) else 0.0) for k in self.m.THEMES}
        self.bd = 1.0 if self.m.backdrop_wanted(self.V, t) else 0.0
    def render(self, i):
        if LOOK2: return self.render2(i)
        V, m = self.V, self.m; t = i / FPS
        want = m.theme_for(V, t)
        for k in self.th: self.th[k] += ((1.0 if k == want else 0.0) - self.th[k]) * 0.18
        tot = sum(self.th.values())
        top = tuple(sum(m.THEMES[k][0][c] * w for k, w in self.th.items()) / tot for c in range(3))
        bot = tuple(sum(m.THEMES[k][1][c] * w for k, w in self.th.items()) / tot for c in range(3))
        im = bg(top, bot); d = ImageDraw.Draw(im, "RGBA")
        star_a = sum(self.th.get(k, 0) * w for k, w in m.STAR_WEIGHT.items())
        if star_a > 0.03:
            for (x, y, r, ph, b) in STARS:
                yy = (y + t * 12 * b) % H
                d.ellipse([x - r, yy - r, x + r, yy + r], fill=(255, 240, 225, int(255 * star_a * b * (0.6 + 0.4 * math.sin(t * 2.5 + ph)))))
        self.bd += ((1.0 if m.backdrop_wanted(V, t) else 0.0) - self.bd) * 0.12
        if self.bd > 0.02:
            m.backdrop(im, t, 2060 + (1 - self.bd) * 500); d = ImageDraw.Draw(im, "RGBA")
        sc = V.at(t)
        m.DRAW[sc["key"]](V, im, d, t, sc)
        d = ImageDraw.Draw(im, "RGBA")
        gx0, gw, gap = 60, W - 120, 12; nf = len(V.fact_keys); segw = (gw - gap * (nf - 1)) / max(1, nf)
        for k, key in enumerate(V.fact_keys):
            s_ = V.S(key); p = clamp((t - s_["start"]) / (s_["end"] - s_["start"])); x0 = gx0 + k * (segw + gap)
            d.rounded_rectangle([x0, 130, x0 + segw, 142], 6, fill=(255, 255, 255, 70))
            if p > 0: d.rounded_rectangle([x0, 130, x0 + max(12, segw * p), 142], 6, fill=(255, 255, 255, 235))
        if sc["key"] in V.fact_keys:
            n = V.fact_keys.index(sc["key"]) + 1; k = clamp((t - sc["start"]) / 0.3)
            pill(d, 540, 215, f"FAKT {n} / {nf}", F("black", 46), (255, 255, 255, int(235 * k)), (25, 10, 15, int(255 * k)))
        captions(V, d, t)
        for s_ in V.scenes[1:]:
            dt = t - s_["start"]
            if 0 <= dt < 0.18: d.rectangle([0, 0, W, H], fill=(255, 240, 220, int(90 * (1 - dt / 0.18))))
        if hasattr(m, "post"): im = m.post(V, im, t, i)
        return im

    def render2(self, i):
        """Look 2.0: background, 3D content plane, calm overlay, grading (see look2.py)"""
        import look2 as L2
        V, m = self.V, self.m; t = i / FPS
        want = m.theme_for(V, t)
        for k in self.th: self.th[k] += ((1.0 if k == want else 0.0) - self.th[k]) * 0.18
        tot = sum(self.th.values())
        top = tuple(sum(m.THEMES[k][0][c] * w for k, w in self.th.items()) / tot for c in range(3))
        bot = tuple(sum(m.THEMES[k][1][c] * w for k, w in self.th.items()) / tot for c in range(3))
        base = bg(top, bot)
        star_a = sum(self.th.get(k, 0) * w for k, w in m.STAR_WEIGHT.items())
        self.bd += ((1.0 if m.backdrop_wanted(V, t) else 0.0) - self.bd) * 0.12
        if self.bd > 0.02: m.backdrop(base, t, 2060 + (1 - self.bd) * 500)
        sc = V.at(t); idx = V.scenes.index(sc)
        rx, ry, s_, tx, ty, alpha, boost = L2.camera(V, t, sc, idx)
        bgu = L2.background(np.asarray(base.convert("RGB")), t, top, bot, star_a, boost)
        planes = []
        for fillc in ((0, 0, 0), (255, 255, 255)):
            c = Image.new("RGB", (W, H), fillc); dc = ImageDraw.Draw(c, "RGBA")
            m.DRAW[sc["key"]](V, c, dc, t, sc); planes.append(np.asarray(c))
        content = L2.plastic(L2.matte(planes[0], planes[1]))
        out = L2.composite(bgu, content, L2.plane_homography(rx, ry, s_, tx, ty), alpha)
        im = Image.fromarray(out); d = ImageDraw.Draw(im, "RGBA")
        gx0, gw, gap = 60, W - 120, 12; nf = len(V.fact_keys); segw = (gw - gap * (nf - 1)) / max(1, nf)
        for k, key in enumerate(V.fact_keys):
            s2 = V.S(key); p = clamp((t - s2["start"]) / (s2["end"] - s2["start"])); x0 = gx0 + k * (segw + gap)
            d.rounded_rectangle([x0, 130, x0 + segw, 142], 6, fill=(255, 255, 255, 70))
            if p > 0: d.rounded_rectangle([x0, 130, x0 + max(12, segw * p), 142], 6, fill=(255, 255, 255, 235))
        if sc["key"] in V.fact_keys:
            n = V.fact_keys.index(sc["key"]) + 1; k = clamp((t - sc["start"]) / 0.3)
            pill(d, 540, 215, f"FAKT {n} / {nf}", F("black", 46), (255, 255, 255, int(235 * k)), (25, 10, 15, int(255 * k)))
        captions(V, d, t)
        if hasattr(m, "post"):                                   # Oxi: own layer, also shaded (plastic), not tilted
            ox = []
            for fillc in ((0, 0, 0), (255, 255, 255)):
                ox.append(np.asarray(m.post(V, Image.new("RGB", (W, H), fillc), t, i).convert("RGB")))
            im = Image.fromarray(L2.over(np.asarray(im.convert("RGB")), L2.plastic(L2.matte(ox[0], ox[1]), 0.8)))
        return Image.fromarray(L2.grade(np.asarray(im.convert("RGB")), i))

def run(name, mod, mode, times=()):
    V = Video(name); fr = Frame(V, mod)
    base = f"/home/claude/fx/series/{name}"
    if mode == "preview":
        os.makedirs(f"{base}/prev", exist_ok=True)
        for tt in times:
            fr.reset_for(tt); fr.render(int(tt * FPS)).save(f"{base}/prev/p_{tt:05.2f}.jpg", quality=88)
        return
    tmp = f"{base}/video_only.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "20" if LOOK2 else "18", "-preset", "medium" if LOOK2 else "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(fr.render(i).convert("RGB").tobytes())
        if i % 300 == 0: print(name, "frame", i, flush=True)
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, f"{base}/video_only.mp4")
    print(name, "video done", flush=True)
