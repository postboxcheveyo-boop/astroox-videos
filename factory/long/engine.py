"""Engine for the long 16:9 videos: timeline from the voice files, cairo canvas on numpy, captions,
chapter cards, scene cross-fades and the render loop (one process per frame range)."""
MISSING = set()
import json, math, os, re, subprocess, sys, importlib.util
import numpy as np, cv2, cairocffi as cairo, soundfile as sf
from num2words import num2words

W, H, FPS = 1920, 1080, 30
ROOT = "/home/claude/fx/long"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3
def eio(t): t = clamp(t); return t * t * (3 - 2 * t)
def back(t):
    t = clamp(t); c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def lerp(a, b, t): return a + (b - a) * t
def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

GOLD, ORANGE, CREAM, RED, CYAN, WHITE, DIM = rgb("ffc850"), rgb("ff8c32"), rgb("ffecc8"), rgb("ff4a3c"), rgb("5ad2ff"), (1, 1, 1), (0.62, 0.66, 0.78)
FONT = {"black": "Inter Display Black", "xb": "Inter Display ExtraBold", "bold": "Inter Display", "med": "Inter Display Medium"}

# ------------------------------------------------------------------ canvas
class Canvas:
    def __init__(self, bgra):
        self.a = bgra
        self.s = cairo.ImageSurface.create_for_data(memoryview(bgra).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4)
        self.c = cairo.Context(self.s)
    def done(self): self.s.flush()
    def src(self, col, a=1.0):
        self.c.set_source_rgba(col[0], col[1], col[2], (col[3] if len(col) > 3 else 1) * a)
    def font(self, w, size):
        wt = cairo.FONT_WEIGHT_BOLD if w == "bold" else cairo.FONT_WEIGHT_NORMAL
        self.c.select_font_face(FONT[w], cairo.FONT_SLANT_NORMAL, wt); self.c.set_font_size(size)
    def tw(self, s, size, w="black"):
        self.font(w, size); return self.c.text_extents(s)[4]
    def text(self, s, x, y, size, w="black", col=WHITE, a=1.0, anchor="c", shadow=0.55, scale=1.0, track=0):
        if a <= 0.005: return
        c = self.c; self.font(w, size)
        ext = c.text_extents(s); fe = c.font_extents()
        width = ext[4] + track * max(0, len(s) - 1)
        ox = {"c": -width / 2, "l": 0, "r": -width}[anchor]
        c.save(); c.translate(x, y); c.scale(scale, scale)
        base = (fe[0] - fe[1]) / 2   # vertical centre on the cap height
        def draw():
            if track:
                xx = ox
                for ch in s:
                    c.move_to(xx, base); c.show_text(ch); xx += c.text_extents(ch)[4] + track
            else:
                c.move_to(ox, base); c.show_text(s)
        if shadow > 0:
            c.save(); c.translate(size * 0.03, size * 0.05); self.src((0, 0, 0), a * shadow); draw(); c.restore()
        self.src(col, a); draw(); c.restore()
        return width * scale
    def rrect(self, x0, y0, x1, y1, r, fill=None, a=1.0, stroke=None, lw=2):
        c = self.c; r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        c.new_path(); c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
        c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()
        if fill is not None:
            self.src(fill, a)
            if stroke is not None: c.fill_preserve()
            else: c.fill()
        if stroke is not None: self.src(stroke, a); c.set_line_width(lw); c.stroke()
    def pill(self, x, y, s, size=40, bg=GOLD, fg=(0.08, 0.05, 0.1), a=1.0, w="black", padx=None, scale=1.0):
        if a <= 0.005: return
        c = self.c; c.save(); c.translate(x, y); c.scale(scale, scale)
        tw = self.tw(s, size, w); px = padx if padx is not None else size * 0.7; h = size * 1.7
        self.rrect(-tw / 2 - px, -h / 2, tw / 2 + px, h / 2, h / 2, fill=bg, a=a)
        self.text(s, 0, 0, size, w, fg, a, shadow=0); c.restore()
    def circle(self, x, y, r, fill=None, a=1.0, stroke=None, lw=2, dash=None):
        c = self.c; c.new_path(); c.arc(x, y, max(0.1, r), 0, 2 * math.pi)
        if fill is not None:
            self.src(fill, a)
            if stroke is not None: c.fill_preserve()
            else: c.fill()
        if stroke is not None:
            self.src(stroke, a); c.set_line_width(lw)
            if dash: c.set_dash(dash)
            c.stroke(); c.set_dash([])
    def glow(self, x, y, r, col, a=1.0, inner=0.0):
        if a <= 0.005 or r <= 1: return
        g = cairo.RadialGradient(x, y, r * inner, x, y, r)
        g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(0.35, col[0], col[1], col[2], a * 0.45)
        g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
        self.c.set_source(g); self.c.arc(x, y, r, 0, 2 * math.pi); self.c.fill()
    def line(self, pts, col, lw=4, a=1.0, dash=None, cap=cairo.LINE_CAP_ROUND):
        if a <= 0.005 or len(pts) < 2: return
        c = self.c; c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        self.src(col, a); c.set_line_width(lw); c.set_line_cap(cap); c.set_line_join(cairo.LINE_JOIN_ROUND)
        if dash: c.set_dash(dash)
        c.stroke(); c.set_dash([])
    def arrow(self, x0, y0, x1, y1, col, lw=8, head=26, a=1.0):
        if a <= 0.005: return
        ang = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
        if L < 2: return
        hx, hy = x1 - math.cos(ang) * head * 0.8, y1 - math.sin(ang) * head * 0.8
        self.line([(x0, y0), (hx, hy)], col, lw, a)
        c = self.c; c.new_path(); c.move_to(x1, y1)
        c.line_to(x1 - head * math.cos(ang - 0.45), y1 - head * math.sin(ang - 0.45))
        c.line_to(x1 - head * math.cos(ang + 0.45), y1 - head * math.sin(ang + 0.45)); c.close_path()
        self.src(col, a); c.fill()
    def image(self, surf, x, y, scale=1.0, a=1.0, anchor_c=True, sx=None, sy=None, rot=0.0):
        """paint a cairo ImageSurface (see to_surface) centred at x, y"""
        if a <= 0.005: return
        c = self.c; c.save(); c.translate(x, y)
        if rot: c.rotate(rot)
        c.scale(sx if sx is not None else scale, sy if sy is not None else scale)
        if anchor_c: c.translate(-surf.get_width() / 2, -surf.get_height() / 2)
        c.set_source_surface(surf, 0, 0)
        c.get_source().set_filter(cairo.FILTER_GOOD)
        c.paint_with_alpha(a) if a < 1 else c.paint(); c.restore()
    def fade(self, col, a):
        if a <= 0.005: return
        self.src(col, a); self.c.rectangle(0, 0, W, H); self.c.fill()

def to_surface(rgba):
    """numpy RGBA uint8 (straight alpha) -> premultiplied cairo ImageSurface (keeps a reference to the buffer)"""
    a = rgba[..., 3:4].astype(np.float32) / 255
    bgra = np.empty(rgba.shape, np.uint8)
    bgra[..., :3] = (rgba[..., 2::-1].astype(np.float32) * a).astype(np.uint8); bgra[..., 3] = rgba[..., 3]
    bgra = np.ascontiguousarray(bgra)
    s = cairo.ImageSurface.create_for_data(memoryview(bgra).cast("B"), cairo.FORMAT_ARGB32, bgra.shape[1], bgra.shape[0], bgra.shape[1] * 4)
    s._keep = bgra
    return s

def rgb_to_bgra(img_rgb):
    return cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGRA)

# ------------------------------------------------------------------ timeline
def word_timing(m):
    """split caption into clauses at punctuation, match clauses to audio pauses, spread words by spoken length"""
    def spoken_len(w):
        w = re.sub(r"(\d+)", lambda mm: num2words(int(mm.group(1)), lang="de"), w.lower().replace("'", ""))
        return max(2, len(re.sub(r"[^a-zäöüß]", "", w)))
    toks = m["shown"].split()
    breaks = sorted({i for i, w in enumerate(toks[:-1]) if w[-1] in ",.:?!"})
    wav, sr = sf.read(m["raw"]); hop = int(0.01 * sr)
    e = np.sqrt(np.convolve(wav ** 2, np.ones(hop) / hop, "same")[::hop])
    sil = e < e.max() * 0.04
    gaps, i = [], 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]: j += 1
            if i > 5 and j < len(sil) - 5 and j - i >= 6: gaps.append((j - i, i, j))
            i = j
        else: i += 1
    gaps = sorted(sorted(gaps, reverse=True)[:len(breaks)], key=lambda g: g[1])
    nz = np.where(~sil)[0]; s0, s1 = nz[0] * 0.01, (nz[-1] + 1) * 0.01
    bounds, st = [], s0
    for g in gaps: bounds.append((st, g[1] * 0.01)); st = g[2] * 0.01
    bounds.append((st, s1))
    if len(bounds) != len(breaks) + 1: breaks, bounds = [], [(s0, s1)]
    clauses, cur = [], []
    for i, w in enumerate(toks):
        cur.append(w)
        if i in breaks: clauses.append(cur); cur = []
    clauses.append(cur)
    words = []
    for (a, b), cl in zip(bounds, clauses):
        L = [spoken_len(w) for w in cl]; tot = sum(L); t = a
        for w, l in zip(cl, L):
            d = (b - a) * l / tot; words.append([w, round(t, 3), round(t + d, 3)]); t += d
    return words

def load_script(proj):
    spec = importlib.util.spec_from_file_location("script", f"{ROOT}/{proj}/script.py")
    S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S); return S

def build_timeline(proj, gap=0.42, scene_gap=0.85, card=3.3, title=4.6, tail=19.0, extra=None, lead=1.2):
    S = load_script(proj); extra = extra or {}
    meta = {}
    for f in os.listdir(f"{ROOT}/{proj}/vo"):
        if f.startswith("meta_") and f.endswith(".json"):
            for m in json.load(open(f"{ROOT}/{proj}/vo/{f}")): meta[m["idx"]] = m   # *_re files overwrite (sorted later)
    for f in sorted(x for x in os.listdir(f"{ROOT}/{proj}/vo") if x.endswith("_re.json")):
        for m in json.load(open(f"{ROOT}/{proj}/vo/{f}")): meta[m["idx"]] = m
    chap_first = {c[0]: (k, c[1], c[2]) for k, c in enumerate(S.CHAPTERS)}
    segs, lines, t = [], [], lead
    cur = None
    for idx in range(len(S.LINES)):
        m = meta[idx]; sc = m["scene"]
        if cur is None or sc != cur["scene"]:
            if cur is not None:
                cur["end"] = t + (0.25 if sc not in chap_first else 0.6)
            if sc in chap_first and idx > 0:
                k, ctitle, _ = chap_first[sc]
                t = cur["end"] if cur else t
                if S.CHAPTERS[k][1] is not None:
                    if k == 1:   # the title card comes right before chapter 1
                        segs.append(dict(scene="__title", start=t, end=t + title, lines=[])); t += title
                    segs.append(dict(scene="__card", start=t, end=t + card, lines=[], chapter=k, title=ctitle)); t += card
                t += 0.35
            elif cur is not None:
                t = cur["end"] + scene_gap - 0.25
            cur = dict(scene=sc, start=t - 0.35 if idx else 0.0, lines=[], chapter=max(k for k, c in enumerate(S.CHAPTERS) if [x[0] for x in S.LINES].index(c[0]) <= idx))
            segs.append(cur)
        else:
            t += gap
        words = word_timing(m)
        spk = S.LINES[idx][3] if len(S.LINES[idx]) > 3 else m.get("speaker", "helmut")
        L = dict(idx=idx, file=m["file"], shown=m["shown"], t0=t, t1=t + m["dur"], dur=m["dur"], words=words, speaker=spk)
        cur["lines"].append(L); lines.append(L)
        t += m["dur"] + extra.get(idx, 0.0)
    cur["end"] = t + tail
    for a, b in zip(segs, segs[1:]): a["end"] = b["start"]
    total = cur["end"]
    chapters = []
    for k, c in enumerate(S.CHAPTERS):
        first = next(s for s in segs if s.get("chapter") == k and (s["scene"] == "__card" or s["scene"] == c[0]))
        chapters.append(dict(k=k, label=c[2], title=c[1], start=first["start"]))
    tl = dict(segs=segs, lines=lines, total=total, chapters=chapters)
    json.dump(tl, open(f"{ROOT}/{proj}/timeline.json", "w"), indent=1, ensure_ascii=False)
    return tl

class Seg:
    """what a scene function sees: its own start/end, its lines, and word/line time lookups"""
    def __init__(self, d, t):
        self.d = d; self.t = t; self.start, self.end = d["start"], d["end"]
        self.lt = t - self.start; self.dur = self.end - self.start; self.lines = d["lines"]
    def l0(self, i): return self.lines[i]["t0"] - self.start
    def l1(self, i): return self.lines[i]["t1"] - self.start
    def w(self, i, word):  # word cue; unknown words fall back to line start and are reported
        L = self.lines[i]
        if isinstance(word, int): return L["t0"] + L["words"][word][1] - self.start
        k = next((j for j, x in enumerate(L["words"]) if re.sub(r"[^\wäöüÄÖÜß']", "", x[0]).lower().startswith(word.lower())), None)
        if k is None:
            k = next((j for j, x in enumerate(L["words"]) if word.lower() in x[0].lower()), None)
        if k is None:
            MISSING.add((self.d["scene"], i, word)); return L["t0"] - self.start
        return L["t0"] + L["words"][k][1] - self.start
    def k(self, t0, d=0.6, f=eo): return f((self.lt - t0) / d) if d > 0 else float(self.lt >= t0)
    def kio(self, t0, t1, d=0.5):   # fade in at t0, out at t1
        return eio((self.lt - t0) / d) * (1 - eio((self.lt - t1) / d))

# ------------------------------------------------------------------ overlays
def captions(cv, tl, t, a_scale=1.0):
    cur = None
    for L in tl["lines"]:
        if L["t0"] - 0.1 <= t < L["t1"] + 0.35: cur = L
    if cur is None: return
    k = eo((t - cur["t0"] + 0.1) / 0.18) * (1 - eio((t - cur["t1"] - 0.15) / 0.2)) * a_scale
    if k <= 0.01: return
    size, maxw = 46, 1380
    words = cur["words"]; sp = cv.tw(" ", size, "xb")
    rows, row, wsum = [], [], 0
    for wi, (w, a, b) in enumerate(words):
        wl = cv.tw(w, size, "xb")
        if row and wsum + sp + wl > maxw: rows.append(row); row, wsum = [], 0
        row.append((wi, w, wl)); wsum += (sp if len(row) > 1 else 0) + wl
    rows.append(row)
    if len(rows) == 2 and len(rows[1]) <= 2 and len(rows[0]) > 4:   # avoid orphan words on the second row
        rows = [rows[0][:-2], rows[0][-2:] + rows[1]]
    lh = 62; top = 1000 - len(rows) * lh
    maxr = max(sum(x[2] for x in r) + sp * (len(r) - 1) for r in rows)
    oxi_line = cur.get("speaker") == "oxi"          # Oxi's interjections: orange box, dark text
    cv.rrect(W / 2 - maxr / 2 - 30, top - 14, W / 2 + maxr / 2 + 30, top + len(rows) * lh + 10, 20,
             fill=ORANGE if oxi_line else (0.02, 0.02, 0.05), a=(0.95 if oxi_line else 0.7) * k)
    lt = t - cur["t0"]; active = -1
    for wi, (w, a, b) in enumerate(words):
        if lt >= a - 0.03: active = wi
    for ri, r in enumerate(rows):
        rw = sum(x[2] for x in r) + sp * (len(r) - 1); x = W / 2 - rw / 2; y = top + ri * lh + lh / 2 - 2
        for wi, w, wl in r:
            col = GOLD if wi == active else WHITE
            if oxi_line: col = (0.04, 0.06, 0.15)
            cv.text(w, x, y, size, "xb", col, k * (1.0 if wi <= active else 0.62), anchor="l", shadow=0 if oxi_line else 0.5); x += wl + sp

# ------------------------------------------------------------------ Oxi (mascot) in the long videos
OXI_HOME = (1795, 835, 0.5, True)    # bottom right, beside the captions, facing the picture
def oxi_overlay(cv, tl, t, mod):
    """Oxi is on screen almost all the time. Per-scene spots: mod.OXI = {scene: (x, y, s, flip)}."""
    if getattr(mod, "NO_OXI", False): return
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import mascot as M
    segs = tl["segs"]
    cur = max((s for s in segs if s["start"] <= t), key=lambda s: s["start"], default=segs[0])
    spots = getattr(mod, "OXI", {})
    x, y, sc, flip = spots.get(cur["scene"], OXI_HOME)
    i = segs.index(cur); lt = t - cur["start"]
    if i > 0 and lt < 0.5:                               # glide from the previous spot
        px, py, ps, _ = spots.get(segs[i - 1]["scene"], OXI_HOME); k = eio(lt / 0.5)
        x, y, sc = lerp(px, x, k), lerp(py, y, k), lerp(ps, sc, k)
    pose, face = ("float", "happy") if int(t / 7) % 2 else ("idle", "happy")
    for L in tl["lines"]:
        if L["t0"] - 0.1 <= t < L["t1"] + 0.2:
            if L.get("speaker") == "oxi":
                pose, face = ("shock" if int(L["t0"] * 10) % 2 else "wave"), ("wow" if int(t * 7) % 2 else "grin")
            elif t < L["t0"] + 1.0 and L["idx"] % 3 == 0:
                pose, face = "point", ("think" if L["idx"] % 2 else "happy")
            break
    if cur["scene"] == "__title": pose, face = "wave", "grin"
    k = eio(t / 0.6)
    if k <= 0.01: return
    cv.c.save(); cv.c.push_group()
    M.draw(cv.c, x + (1 - k) * 300, y, sc, pose, face, t, flip=flip)
    cv.c.pop_group_to_source(); cv.c.paint_with_alpha(k); cv.c.restore()

def chapter_label(cv, tl, t):
    ch = [c for c in tl["chapters"] if c["start"] <= t]
    if not ch: return
    c = ch[-1]
    if c["title"] is None: return
    lt = t - c["start"] - 3.3
    a = eo(lt / 0.6) * (1 - eio((lt - 7) / 1.2)) * 0.95 + (0.0 if lt < 8.2 else 0.0)
    if a <= 0.01: return
    s = f"KAPITEL {c['k']}  ·  {c['title'].upper()}"
    cv.text(s, 70, 66, 26, "xb", CREAM, a * 0.9, anchor="l", shadow=0.6, track=1.5)
    cv.line([(70, 92), (70 + lerp(0, cv.tw(s, 26, "xb") + 1.5 * len(s), eo(lt / 1.0)), 92)], GOLD, 3, a * 0.8)

_vig = None
def vignette(bgra):
    global _vig
    if _vig is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.70)) ** 2)
        v = (1 - 0.42 * np.clip(d - 0.55, 0, 1) ** 1.6) * 255
        _vig = cv2.merge([v.astype(np.uint8)] * 3 + [np.full((H, W), 255, np.uint8)])
    cv2.multiply(bgra, _vig, dst=bgra, scale=1 / 255)

# ------------------------------------------------------------------ render loop
XF = 0.55   # scene cross-fade

def frame(mod, tl, t):
    segs = tl["segs"]
    cur = max((s for s in segs if s["start"] <= t), key=lambda s: s["start"], default=segs[0])
    i = segs.index(cur)
    def draw(seg):
        fn = mod.SCENES[seg["scene"]] if seg["scene"] in mod.SCENES else mod.SCENES["__default"]
        return fn(Seg(seg, t), tl)
    img = draw(cur)
    if i > 0 and t - cur["start"] < XF and cur["scene"] != "__card" and segs[i - 1]["scene"] != "__title":
        prev = draw(segs[i - 1]); k = eio((t - cur["start"]) / XF)
        img = cv2.addWeighted(prev, 1 - k, img, k, 0)
    vignette(img)
    cv = Canvas(img)
    oxi_overlay(cv, tl, t, mod)
    captions(cv, tl, t)
    chapter_label(cv, tl, t)
    if hasattr(mod, "overlay"): mod.overlay(cv, tl, t)
    cv.done()
    return img

def render_range(proj, mod, f0, f1, out):
    tl = json.load(open(f"{ROOT}/{proj}/timeline.json"))
    tmp = out[:-4] + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-g", "60", tmp], stdin=subprocess.PIPE)
    import time; t0 = time.time()
    for fi in range(f0, f1):
        p.stdin.write(frame(mod, tl, fi / FPS).tobytes())
        if (fi - f0) % 300 == 0: print(f"{out}: {fi - f0}/{f1 - f0}  {(fi - f0) / max(1e-3, time.time() - t0):.1f} fps", flush=True)
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out); print("SEGDONE", out, flush=True)
