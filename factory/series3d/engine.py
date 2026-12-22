"""astroox 3D-Engine (Dez. 2026): baut ein Short im 3D-Look aus der 3D-Bibliothek.

    python3 engine.py <name> [--preview t1,t2,...] [--noaudio]

Erwartet das Projekt wie bei den bisherigen Shorts unter /home/claude/fx/series/<name>/
(vo/meta.json mit Wortzeiten von vo_split.py, pace.json, dur7.txt oder dur.txt von mkdur.py)
und die Szenen-Datei series3d/scenes/<name>.py (siehe scenes/README.md).
Bausteine: Oxi-Clips (assets/3d/oxi), Planeten (planets.py, C-Raytracer), 3D-Schrift und Objekte
(Blender, werden pro Video einmal gerendert und zwischengespeichert), Gesicht in 2D (face.py).
Ausgabe: /home/claude/fx/series/<name>/<name>-3d.mp4 (1080x1920, 24 fps), Vorschaubilder in prev3d/.
"""
import sys, os, json, math, importlib, subprocess, hashlib, re
import numpy as np, cv2, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "scenes"))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
import planets as PL
from face import draw_face, blink_at
sys.path.insert(0, os.path.join(REPO, "factory", "assets")); import soundlib as SL

W, H, FPS = 1080, 1920, 24
BASE = "/home/claude/fx/series"
OXI_SRC = os.path.join(REPO, "factory", "assets", "3d", "oxi")        # <clip>.webm + <clip>.json
OXI_CACHE = "/home/claude/olib"                                          # entpackte PNGs
CACHE3D = "/home/claude/cache3d"; os.makedirs(CACHE3D, exist_ok=True)
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
BLENDER = os.path.join(REPO, "factory", "blender")

def ss(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))) if b != a else float(x >= a); return x * x * (3 - 2 * x)
def back(x):
    x = min(1.0, max(0.0, x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, k): return a + (b - a) * k

# ------------------------------------------------------------------ timeline (gleich wie common.Video)
class Timeline:
    def __init__(self, name):
        d = f"{BASE}/{name}"; self.meta = json.load(open(f"{d}/vo/meta.json"))
        L0, L, G, T = json.load(open(f"{d}/pace.json")) if os.path.exists(f"{d}/pace.json") else (.35, .6, .5, .95)
        for f in ("dur7.txt", "dur.txt"):
            if os.path.exists(f"{d}/{f}"): self.dur = float(open(f"{d}/{f}").read()); break
        hold = float(open(f"{d}/end.txt").read()) if os.path.exists(f"{d}/end.txt") else 1.2
        keys = []
        for m in self.meta:
            if m["key"] not in keys: keys.append(m["key"])
        need = sum(m["dur"] for m in self.meta) + L0 + L * (len(keys) - 1) + G * (len(self.meta) - len(keys)) + T * (len(keys) - 1)
        extra = min(1.6, max(0.0, (self.dur - hold - need) / max(1, len(keys) - 1)))
        self.scenes, t = [], 0.0
        for k in keys:
            ls = [m for m in self.meta if m["key"] == k]; st = t; t += L0 if k == "hook" else L; out = []
            for i, m in enumerate(ls):
                if i: t += G
                out.append(dict(m, t0=t, t1=t + m["dur"])); t += m["dur"]
            t += T + extra; self.scenes.append(dict(key=k, start=st, end=t, lines=out))
        self.scenes[-1]["end"] = self.dur
    def S(self, key): return next(s for s in self.scenes if s["key"] == key)
    def at(self, t):
        for s in self.scenes:
            if s["start"] <= t < s["end"]: return s
        return self.scenes[-1]
    def wt(self, key, line, word):
        L = self.S(key)["lines"][line]
        if isinstance(word, str):
            idx = next(i for i, w in enumerate(L["words"]) if re.sub(r"[^\w'äöüÄÖÜß]", "", w[0]).lower().startswith(word.lower()))
        else: idx = word
        return L["t0"] + L["words"][idx][1]
    def lt(self, key, line=0, end=False):
        L = self.S(key)["lines"][line]; return L["t1"] if end else L["t0"]

# ------------------------------------------------------------------ Oxi clips
_clips = {}
def clip(name):
    if name in _clips: return _clips[name]
    d = f"{OXI_CACHE}/{name}"
    if not os.path.exists(f"{d}/visor.json") and not os.path.exists(f"{OXI_SRC}/{name}.webm"):
        print("WARNUNG: Oxi-Clip fehlt:", name, "-> idle", flush=True); _clips[name] = clip("idle"); return _clips[name]
    if not os.path.exists(f"{d}/visor.json"):
        os.makedirs(d, exist_ok=True); src = f"{OXI_SRC}/{name}.webm"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-c:v", "libvpx-vp9", "-i", src, f"{d}/%04d.png", "-start_number", "0"], check=True)
        # ffmpeg numeriert ab 1 -> auf 0 verschieben
        for f in sorted(os.listdir(d)):
            if f.endswith(".png"): os.rename(f"{d}/{f}", f"{d}/{int(f[:4]) - 1:04d}.png")
        json.dump(json.load(open(f"{OXI_SRC}/{name}.json")), open(f"{d}/visor.json", "w"))
    v = json.load(open(f"{d}/visor.json")); _clips[name] = dict(dir=d, n=v["frames"], data=v["frames_data"], dur=v["frames"] / v["fps"]); return _clips[name]
_png = {}
def clip_frame(name, i):
    k = (name, i)
    if k not in _png:
        if len(_png) > 400: _png.clear()
        _png[k] = cv2.imread(f"{_clips[name]['dir']}/{i:04d}.png", -1)
    return _png[k]

# ------------------------------------------------------------------ Blender-Sprites (einmal pro Text/Objekt, zwischengespeichert)
def text3d(items):
    """items: [{"id","text","color","side","size"}] -> dict id -> RGBA-Bild"""
    todo = []; out = {}
    for it in items:
        h = hashlib.md5(json.dumps(it, sort_keys=True).encode()).hexdigest()[:10]; p = f"{CACHE3D}/txt_{h}.png"; it2 = dict(it, id=f"txt_{h}")
        if not os.path.exists(p): todo.append(it2)
        out[it["id"]] = p
    if todo: subprocess.run([sys.executable, f"{BLENDER}/text3d.py", CACHE3D, json.dumps(todo), "16"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return {k: cv2.imread(p, -1) for k, p in out.items()}
def object3d(name, frames=48):
    d = f"{CACHE3D}/obj/{name}"
    if not os.path.exists(f"{d}/{frames-1:04d}.png"):
        lib = os.path.join(REPO, "factory", "assets", "3d", "objects", f"{name}.webm")
        if os.path.exists(lib):
            os.makedirs(d, exist_ok=True); subprocess.run(["ffmpeg", "-v", "error", "-y", "-c:v", "libvpx-vp9", "-i", lib, "-start_number", "0", f"{d}/%04d.png"], check=True)
        else:
            subprocess.run([sys.executable, f"{BLENDER}/objects3d.py", f"{CACHE3D}/obj", name, str(frames), "560", "10"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return [cv2.imread(f"{d}/{i:04d}.png", -1) for i in range(frames)]

# ------------------------------------------------------------------ drawing helpers
def over(img, spr, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    """RGBA-Sprite zentriert bei (cx,cy) einblenden"""
    if spr is None or scale <= 0.01 or alpha <= 0.01: return img
    h, w = spr.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, scale)
    nw, nh = int(w * scale) + 4, int(h * scale) + 4; M[0, 2] += nw / 2 - w / 2; M[1, 2] += nh / 2 - h / 2
    p = cv2.warpAffine(spr, M, (nw, nh), flags=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR)
    x0, y0 = int(round(cx - nw / 2)), int(round(cy - nh / 2)); a, b, c, d = max(0, x0), max(0, y0), min(W, x0 + nw), min(H, y0 + nh)
    if a >= c or b >= d: return img
    q = p[b - y0:d - y0, a - x0:c - x0].astype(np.float32); al = q[..., 3:] / 255 * alpha
    img[b:d, a:c] = np.clip(img[b:d, a:c] * (1 - al) + q[..., :3] * al, 0, 255).astype(np.uint8); return img
def shadow_under(img, spr, cx, cy, scale, alpha=.45, off=(18, 26), blur=18):
    if spr is None: return img
    a = spr[..., 3]; h, w = a.shape; sm = cv2.resize(a, (max(1, int(w * scale / 4)), max(1, int(h * scale / 4))), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), blur / 4); sm = cv2.resize(sm, (int(w * scale), int(h * scale)))
    sh = np.zeros(sm.shape + (4,), np.uint8); sh[..., 3] = (sm * alpha).astype(np.uint8)
    return over(img, sh, cx + off[0], cy + off[1], 1.0)
_pfont = {}
def pfont(sz):
    from PIL import ImageFont
    if sz not in _pfont: _pfont[sz] = ImageFont.truetype(FONT, sz)
    return _pfont[sz]

# ------------------------------------------------------------------ captions (oben, 2-4 Woerter, Hervorhebung)
ORANGE_C = (61, 138, 255); BLUE_C = (255, 190, 79)     # BGR
def chunks_for(line, hl):
    words = line["words"]; out = []; cur = []
    for i, (w, a, b) in enumerate(words):
        cur.append((w, a, b))
        n = len(" ".join(x[0] for x in cur))
        end = w[-1] in ".,!?:;" or n >= 20 or len(cur) >= 4
        if end or i == len(words) - 1:
            out.append(cur); cur = []
    res = []
    for k, c in enumerate(out):
        a = line["t0"] + c[0][1]; b = line["t0"] + (out[k + 1][0][1] if k + 1 < len(out) else c[-1][2] + .35)
        toks = [(w, (re.sub(r"[^\w'äöüÄÖÜß]", "", w).lower() in hl) or bool(re.search(r"\d", w))) for w, _, _ in c]
        res.append((a, b, toks, line["speaker"] == "oxi"))
    return res
def caption_sprite(toks, oxi):
    from PIL import Image, ImageDraw
    F = pfont(84); d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    txt = " ".join(w for w, _ in toks); wd = d0.textlength(txt, F)
    if wd > 980: F = pfont(int(84 * 980 / wd))
    im = Image.new("RGBA", (W, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = (W - d.textlength(txt, F)) / 2
    for i, (w, h) in enumerate(toks):
        col = ((79, 190, 255) if oxi else (255, 138, 61)) if h else (255, 255, 255)
        s = w + (" " if i < len(toks) - 1 else "")
        d.text((x, 120), s, font=F, anchor="lm", fill=col + (255,), stroke_width=10, stroke_fill=(9, 11, 28, 255)); x += d.textlength(s, F)
    a = np.array(im); bgr = a[..., [2, 1, 0, 3]].copy()
    sh = cv2.GaussianBlur(a[..., 3], (0, 0), 14)
    return bgr, sh

# ------------------------------------------------------------------ background renderers
def ease(k): return k * k * (3 - 2 * k)
def bg_planet(spec, k, t):
    c0, c1 = spec["cam0"], spec.get("cam1", spec["cam0"]); kk = ease(k)
    cam = {key: lerp(c0[key], c1.get(key, c0[key]), kk) for key in c0}
    sc = spec.get("scale", .75); w, h = int(W * sc) // 2 * 2, int(H * sc) // 2 * 2
    im = PL.render_planet(spec["planet"], cam_dist=cam["dist"], cam_lon=cam["lon"], cam_lat=cam["lat"], fov=cam.get("fov", 34), roll=cam.get("roll", 0),
                          target=(cam.get("tx", 0), cam.get("ty", 0), cam.get("tz", 0)), sun_lon=spec.get("sun", (-60, 12))[0], sun_lat=spec.get("sun", (-60, 12))[1],
                          spin=spec.get("spin0", 0) + (spec.get("spin1", spec.get("spin0", 0)) - spec.get("spin0", 0)) * k, size=(w, h), stars=spec.get("stars", .8))
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC) if sc < 1 else im
_skycache = {}
def bg_sky(spec, k, t):
    lon = lerp(spec.get("lon0", 0), spec.get("lon1", spec.get("lon0", 0) + 3), ease(k)); key = round(lon, 2)
    if key not in _skycache:
        if len(_skycache) > 3: _skycache.clear()
        im = PL.render_planet("moon", pos=PL.sph(lon + 180, 0, 5000), target=PL.sph(lon + 180, 0, 6000) * 2, fov=40, size=(W // 4 * 3, H // 4 * 3), stars=spec.get("stars", 1.0))
        _skycache[key] = cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC)
    return _skycache[key].copy()
_spr = {}
def planet_sprite(name, px, sun=(-60, 12), view=(0, 8), spin=0.0, dist=6.0):
    """Planet als RGBA-Sprite mit Durchmesser px"""
    key = (name, int(px), sun, view, round(spin, 3))
    if key in _spr: return _spr[key]
    if len(_spr) > 60: _spr.clear()
    fov = 2 * math.degrees(math.atan(1.15 / dist)); S_ = int(px * 1.15) // 2 * 2 + 2
    im = PL.render_planet(name, cam_dist=dist, cam_lon=view[0], cam_lat=view[1], fov=fov, sun_lon=sun[0], sun_lat=sun[1], spin=spin, size=(S_, S_), stars=0, rings=False)
    r = math.tan(math.asin(1 / dist)) / math.tan(math.radians(fov / 2)) * S_ / 2
    m = np.zeros((S_ * 4, S_ * 4), np.uint8); cv2.circle(m, (S_ * 2, S_ * 2), int(r * 4), 255, -1, cv2.LINE_AA)
    m = cv2.resize(m, (S_, S_), interpolation=cv2.INTER_AREA)
    if name == "sun":
        g = cv2.GaussianBlur(m, (0, 0), S_ / 10); m = np.maximum(m, (g * .9).astype(np.uint8))
    out = np.dstack([im, m]); _spr[key] = out; return out

# ------------------------------------------------------------------ main
class Engine:
    def __init__(self, name):
        self.name = name; self.V = Timeline(name); self.mod = importlib.import_module(name.replace("-", "_"))
        self.dir = f"{BASE}/{name}"; self.N = int(self.V.dur * FPS)
        self.spec = self.mod.SCENES
        self.mod.setup(self) if hasattr(self.mod, "setup") else None
        self.hl = set(w.lower() for w in getattr(self.mod, "HIGHLIGHT", []))
        self.caps = []
        for sc in self.V.scenes:
            for L in sc["lines"]: self.caps += chunks_for(L, self.hl)
        self.capspr = [(a, b, *caption_sprite(t, o)) for a, b, t, o in self.caps]
        self.oxi_track = self.build_oxi_track(); self.mouth = self.build_mouth()
    # Oxi: an jedem Szenenwechsel der gewuenschte Clip, dann Schleifen; geschnitten wird nur an Clip-Enden
    def build_oxi_track(self):
        tr = []
        for i, sc in enumerate(self.V.scenes):
            sp = self.spec.get(sc["key"], {}); want = list(sp.get("oxi_clips", ["idle"]))
            t = sc["start"]; end = sc["end"]; j = 0
            if i == 0: tr.append((0.0, "enter")); t = clip("enter")["dur"]
            while t < end - 0.05:
                c = want[j] if j < len(want) else ("talk" if any(L["speaker"] == "oxi" and L["t0"] - .3 < t + clip("talk")["dur"] and L["t1"] > t for L in sc["lines"]) else sp.get("oxi_loop", "idle"))
                tr.append((t, c)); t += clip(c)["dur"]; j += 1
        return tr
    def oxi_at(self, t):
        st, c = self.oxi_track[0]
        for a, cc in self.oxi_track:
            if a <= t: st, c = a, cc
            else: break
        cl = clip(c); i = min(cl["n"] - 1, int((t - st) * FPS)); return c, i
    def build_mouth(self):
        env = np.zeros(self.N + 2)
        for sc in self.V.scenes:
            for L in sc["lines"]:
                if L["speaker"] != "oxi": continue
                a, sr = sf.read(L["file"]); a = a if a.ndim == 1 else a.mean(1)
                for f in range(int(L["t0"] * FPS), min(self.N, int(L["t1"] * FPS) + 1)):
                    i = int((f / FPS - L["t0"]) * sr)
                    if 0 <= i < len(a): env[f] = np.sqrt(np.mean(a[max(0, i - sr // 40): i + sr // 40] ** 2))
        nz = env[env > .005]; p = np.percentile(nz, 85) if len(nz) else 1
        return np.clip(env / p, 0, 1) ** .8
    def oxi_speaking(self, t):
        sc = self.V.at(t)
        return next((L for L in sc["lines"] if L["speaker"] == "oxi" and L["t0"] - .05 <= t <= L["t1"] + .1), None)
    def frame(self, f):
        t = f / FPS; V = self.V; sc = V.at(t); sp = self.spec.get(sc["key"], {}); k = (t - sc["start"]) / max(.01, sc["end"] - sc["start"])
        bgs = sp.get("bg", {"type": "sky"})
        img = bg_planet(bgs, k, t) if bgs["type"] == "planet" else bg_sky(bgs, k, t)
        ctx = dict(t=t, k=k, sc=sc, V=V, E=self, lt=t - sc["start"])
        for fn in sp.get("under", []): fn(img, ctx)          # Objekte hinter Oxi
        # Oxi
        o = sp.get("oxi", (760, 1500, .62)); c, i = self.oxi_at(t); fr = clip_frame(c, i)
        if fr is not None and sp.get("show_oxi", True):
            x, y, s = o; d = clip(c)["data"][str(i)]; foot = d["foot"]
            cx, cy = x + (fr.shape[1] / 2 - foot[0]) * s, y + (fr.shape[0] / 2 - foot[1]) * s
            spr = fr.copy(); L = self.oxi_speaking(t)
            expr = sp.get("face", "happy")
            if L is not None: expr = L.get("face", sp.get("oxi_face", "talk"))
            if c == "shock": expr = "wow"
            mo = self.mouth[f] if L is not None else 0.0
            bgr = np.ascontiguousarray(spr[..., :3]); draw_face(bgr, d["grid"], expr, mo, blink_at(t, 3), facing=d["facing"]); spr[..., :3] = bgr
            shadow_under(img, spr, cx, cy, s, .35)
            over(img, spr, cx, cy, s)
        for fn in sp.get("over", []): fn(img, ctx)           # Grafiken vor Oxi
        # Bloom (wie im Ringe-Video)
        small = cv2.resize(cv2.subtract(img, (150, 150, 150, 0)), (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        img = cv2.addWeighted(img, 1, cv2.resize(cv2.GaussianBlur(small, (0, 0), 9), (W, H)), .5, 0)
        # weicher Schnitt-Zoom
        lt = t - sc["start"]
        if sc is not V.scenes[0]:
            z = 1 + .035 * math.exp(-lt * FPS / 3.2)
            if z > 1.002: img = cv2.warpAffine(img, cv2.getRotationMatrix2D((W / 2, H / 2), 0, z), (W, H))
        # Untertitel
        for a, b, rgb, sh in self.capspr:
            if a <= t < b:
                s = 1 + .12 * max(0, 1 - (t - a) / .13); M = cv2.getRotationMatrix2D((W / 2, 120), 0, s); y = 225
                R = img[y:y + 240].astype(np.float32); R *= (1 - sh[..., None] / 255 * .45)
                sp_ = cv2.warpAffine(rgb, M, (W, 240)); al = sp_[..., 3:] / 255
                img[y:y + 240] = np.clip(R * (1 - al) + sp_[..., :3] * al, 0, 255).astype(np.uint8)
        # leichte Vignette
        return img
    def audio(self):
        SR = 44100; N = int(self.V.dur * SR) + SR; vo = np.zeros((N, 2), np.float32); fx = np.zeros((N, 2), np.float32)
        SL.seed(sum(map(ord, self.name)))
        for sc in self.V.scenes:
            for L in sc["lines"]:
                v, sr = sf.read(L["file"], dtype="float32"); assert sr == SR; v = v if v.ndim == 1 else v.mean(1)
                v = v / (np.abs(v).max() + 1e-9) * .85; SL.add(vo, v, L["t0"], 1.0)
        for sc in self.V.scenes[1:]: SL.add(fx, SL.sfx("whoosh"), sc["start"] - .3, .10)
        SL.add(fx, SL.sfx("oxi_jump"), 0.1, .25)
        for (tt, cat, g) in getattr(self.mod, "sfx", lambda E: [])(self): SL.add(fx, SL.sfx(cat), tt, g)
        mus = SL.music_bed(getattr(self.mod, "MOOD", "mysterious"), N / SR)[:N]
        mus *= .75 * SL.rms(vo) / max(1e-6, SL.rms(mus, active=False))
        env = np.convolve(np.abs(vo.mean(1)), np.ones(12000) / 12000, "same"); env /= env.max() + 1e-9
        duck = (1 - .78 * np.clip(env * 5, 0, 1))[:, None]; fduck = (1 - .55 * np.clip(env * 4, 0, 1))[:, None]
        mix = np.tanh(mus * duck * .9 + fx * fduck * .75 + vo)
        sf.write(f"{self.dir}/mix3d.wav", mix[: int(self.V.dur * SR)], SR, subtype="PCM_24")
    def run(self, preview=None, noaudio=False):
        if preview:
            os.makedirs(f"{self.dir}/prev3d", exist_ok=True)
            for t in preview: cv2.imwrite(f"{self.dir}/prev3d/p_{t:05.2f}.jpg", self.frame(int(t * FPS)), [cv2.IMWRITE_JPEG_QUALITY, 88])
            return
        if not noaudio: self.audio()
        tmp = f"{self.dir}/v3d.tmp.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        import time; t0 = time.time()
        for f in range(self.N):
            p.stdin.write(self.frame(f).tobytes())
            if f % 120 == 0: print(self.name, "frame", f, "/", self.N, round(time.time() - t0), "s", flush=True)
        p.stdin.close(); p.wait()
        out = f"{self.dir}/{self.name}-3d.mp4"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-i", f"{self.dir}/mix3d.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                        "-ar", "44100", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", out + ".tmp.mp4"], check=True)
        os.replace(out + ".tmp.mp4", out); os.remove(tmp); print("FINAL", out, flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]; name = a[0]; pv = None
    if "--preview" in a: pv = [float(x) for x in a[a.index("--preview") + 1].split(",")]
    Engine(name).run(pv, "--noaudio" in a)
