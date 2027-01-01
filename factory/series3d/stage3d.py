"""astroox 3D-Buehne v2 (22.12.2026): fluessige, dichte 3D-Shorts aus vorgerenderten 3D-Bausteinen.

    python3 stage3d.py <name> --oxi                 Oxis durchgehende Animation rendern (Blender, ca. 60-90 Min., zwischengespeichert)
    python3 stage3d.py <name> --preview 1.2,3,...   Einzelbilder nach prev3d/
    python3 stage3d.py <name> --range 4 8           Ausschnitt mit Ton als clip.mp4 (Bewegung pruefen)
    python3 stage3d.py <name>                       ganzes Video <name>-3d.mp4 (1080x1920, 30 fps)

Szenen-Datei: scenes/<name>.py (Anleitung: scenes/README.md). Aufbau eines Bildes:
Farbthema mit Nebel -> 3D-Sterne (rasen bei Uebergaengen) -> Szene (Planeten, Figuren, Requisiten, 3D-Schrift)
-> Oxi -> Vordergrund -> Leuchten -> Fakten-Zaehler -> Untertitel-Kasten mit aktivem Wort.
"""
import os; os.environ["OPENCV_IO_ENABLE_OPENEXR"] = "1"
import sys, os, json, math, importlib, subprocess, re, ctypes
if __name__ == "__main__": sys.modules["stage3d"] = sys.modules["__main__"]     # sonst gaebe es zwei Stifte, und bausteine.py haengt am falschen
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (HERE, os.path.join(HERE, "scenes"), os.path.join(REPO, "factory", "assets")): sys.path.insert(0, p)
import planets as PL, soundlib as SL
from face import draw_face, blink_at
BASE = "/home/claude/fx/series"; FPS = 30
QUER = any(os.path.exists(f"{BASE}/{a}/long3d.json") for a in sys.argv[1:])     # Teil eines langen Videos: 1920x1080
W, H = (1920, 1080) if QUER else (1080, 1920); OX, OY = (420, -285) if QUER else (0, 0)     # quer gelten dieselben Koordinaten: Mitte (540, 760), sichtbar x -420..1500, y 285..1365
UTK = 1190 if QUER else 1215     # ab hier (Szenen-Koordinaten) liegt der Untertitel
PROPS = "/home/claude/props3d"; PLIB = os.path.join(REPO, "factory", "assets", "3d", "props"); BL = os.path.join(REPO, "factory", "blender")
from cbuild import lib
FX = ctypes.CDLL(lib("fx")); _p = lambda a: a.ctypes.data_as(ctypes.c_void_p); _f = ctypes.c_float

# ------------------------------------------------------------------ Kurven
def cl(x, a=0., b=1.): return a if x < a else b if x > b else x
def ss(a, b, x): x = cl((x - a) / (b - a)) if b != a else float(x >= a); return x * x * (3 - 2 * x)
def back(x, c=1.7): x = cl(x); return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def eout(x, n=3): return 1 - (1 - cl(x)) ** n
def ein(x, n=3): return cl(x) ** n
def spring(x, f=2.2, d=5.0): return 0. if x <= 0 else 1 - math.exp(-d * x) * math.cos(2 * math.pi * f * x)     # schwingt weich nach
def lerp(a, b, k): return a + (b - a) * k
def track(keys, t):
    """keys: [(t, wert oder tupel, dauer), ...] -> weich gefahrener Wert"""
    v = np.array(keys[0][1], float)
    for k in keys[1:]:
        if t <= k[0]: break
        d = k[2] if len(k) > 2 else .6; e = k[3] if len(k) > 3 else "io"; x = (t - k[0]) / d
        q = back(x, 1.3) if e == "back" else eout(x) if e == "out" else ein(x) if e == "in" else ss(0, 1, x); v = v + (np.array(k[1], float) - v) * q
    return v

# ------------------------------------------------------------------ Sprites
class Spr:
    """vorgerendertes 3D-Bild (premultiplizierte BGRA) mit Verkleinerungsstufen und Schatten"""
    def __init__(s, img, premult=False):
        im = img.astype(np.float32)
        if not premult: im[..., :3] *= im[..., 3:] / 255
        s.m = [np.ascontiguousarray(np.clip(im + .5, 0, 255).astype(np.uint8))]; s.h, s.w = img.shape[:2]; s.sh = None
    def level(s, sc):
        i = 0
        while sc < .5 and min(s.m[-1].shape[:2]) > 8 or i < 0:
            i += 1; sc *= 2
            if len(s.m) <= i: s.m.append(cv2.resize(s.m[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
            if min(s.m[i].shape[:2]) <= 8: break
        return s.m[i], 2 ** i
    def shadow(s):
        if s.sh is None:
            pad = 60; a = cv2.resize(s.m[0][..., 3], (max(1, s.w // 4), max(1, s.h // 4)), interpolation=cv2.INTER_AREA); a = cv2.copyMakeBorder(a, pad // 4, pad // 4, pad // 4, pad // 4, cv2.BORDER_CONSTANT); a = cv2.GaussianBlur(a, (0, 0), max(3, min(s.w, s.h) / 4 * .035))
            z = np.zeros(a.shape + (4,), np.uint8); z[..., 3] = a; s.sh = Spr(z, True)
        return s.sh
def blit(img, sp, cx, cy, sc=1., rot=0., a=1., ax=None, ay=None, sx=1., tint=(1, 1, 1), add=0.):
    """Sprite mit Ankerpunkt (ax,ay in Sprite-Pixeln, Standard Mitte) nach (cx,cy)"""
    if a <= .004 or sc <= .004 or abs(sx) < .01: return
    ax = sp.w / 2 if ax is None else ax; ay = sp.h / 2 if ay is None else ay; tex, dv = sp.level(sc * min(1, abs(sx)))
    r = math.radians(rot); c, s = math.cos(r), math.sin(r); q = [((x - ax) * sc * sx * c - (y - ay) * sc * s + cx, (x - ax) * sc * sx * s + (y - ay) * sc * c + cy) for x, y in ((0, 0), (sp.w, 0), (0, sp.h), (sp.w, sp.h))]
    x0, x1 = min(p[0] for p in q), max(p[0] for p in q); y0, y1 = min(p[1] for p in q), max(p[1] for p in q)
    if x1 < 0 or y1 < 0 or x0 > W or y0 > H: return
    i = 1 / sc; M = np.array([c * i / sx, s * i / sx, 0, -s * i, c * i, 0], np.float32); M[2] = ax - M[0] * cx - M[1] * cy; M[5] = ay - M[3] * cx - M[4] * cy; M = M / dv; M[2] += .5 / dv - .5; M[5] += .5 / dv - .5
    FX.blit(_p(img), W, H, _p(tex), tex.shape[1], tex.shape[0], _p(M), int(x0) - 1, int(y0) - 1, int(x1) + 2, int(y1) + 2, _f(a), _p(np.array(tint, np.float32)), _f(add))

PRUEF = None
_props = {}
def prop(name):
    """Requisite laden (entpackt aus assets/3d/props oder /home/claude/props3d)"""
    if name in _props: return _props[name]
    d = f"{PROPS}/{name}"
    if not os.path.exists(f"{d}/meta.json"):
        if not os.path.exists(f"{PLIB}/{name}.webm") and not os.path.exists(f"{PLIB}/{name}.png"): 
            if "--preview" not in sys.argv: raise FileNotFoundError(f"Requisite {name} fehlt (props3d.py)")
            print("WARNUNG: Requisite fehlt noch:", name, flush=True); _props[name] = dict(meta={}, spr=[Spr(np.zeros((8, 8, 4), np.uint8))], n=1); return _props[name]
        os.makedirs(d, exist_ok=True); m = json.load(open(f"{PLIB}/{name}.json"))
        if os.path.exists(f"{PLIB}/{name}.webm"): subprocess.run(["ffmpeg", "-v", "error", "-y", "-c:v", "libvpx-vp9", "-i", f"{PLIB}/{name}.webm", "-start_number", "0", f"{d}/%04d.png"], check=True)
        else: cv2.imwrite(f"{d}/0000.png", cv2.imread(f"{PLIB}/{name}.png", -1))
        json.dump(m, open(f"{d}/meta.json", "w"))
    m = json.load(open(f"{d}/meta.json")); fs = sorted(f for f in os.listdir(d) if f.endswith(".png")); _props[name] = P = dict(meta=m, spr=[Spr(cv2.imread(f"{d}/{f}", -1)) for f in fs], n=len(fs)); return P
_gl = {}
GL_FARBE = dict(rot=(1.0, .30, .27), blau=(.36, .68, 1.12), gruen=(.36, .92, .46), lila=(.72, .52, 1.12), eis=(.74, .95, 1.18), weiss=(1.03, 1.07, 1.22))     # aus dem hellen Satz eingefaerbt
def glyphs(style):
    if style in GL_FARBE and style not in _gl:
        m, G = glyphs("cream"); r, g, b = GL_FARBE[style]; _gl[style] = (m, {k: Spr(np.dstack([np.minimum(v.m[0][..., :3] * np.float32([b, g, r]), v.m[0][..., 3:]), v.m[0][..., 3:]]), True) for k, v in G.items()})
    if style not in _gl:
        d = f"{PROPS}/gl_{style}"
        if not os.path.exists(f"{d}/meta.json"): subprocess.run(["tar", "xf", f"{PLIB}/gl_{style}.tar", "-C", PROPS], check=True)
        m = json.load(open(f"{d}/meta.json")); _gl[style] = (m, {int(k): Spr(cv2.imread(f"{d}/{int(k):05d}.png", -1)) for k in m["adv"]})
    return _gl[style]

_pc = {}
def planet_img(name, R, lon=0., lat=8., sun=(-52, 24), spin=0., rings=None):
    """live gerenderter Planet als Sprite; R = Radius in Pixeln. sun = Lichtrichtung relativ zur Kamera"""
    Rq = int(math.ceil(R / 40.) * 40); Rq = min(Rq, 560); ring = PL.PLANETS[name].get("rings", False) if rings is None else rings; k = (name, Rq, round(lon * 4) / 4, round(lat * 2) / 2, sun, round(spin * 1440) / 1440, ring)
    if k not in _pc:
        if len(_pc) > 90: _pc.clear()
        D = 6.; fov = 2 * math.degrees(math.atan((2.45 if ring else 1.10) / math.sqrt(D * D - 1))); S_ = int(Rq * (2.45 if ring else 1.10) * 2) // 2 * 2; f = 1. if S_ <= 760 else 760 / S_; n = int(S_ * f) // 2 * 2
        im = PL.render_planet(name, cam_dist=D, cam_lon=k[2], cam_lat=k[3], fov=fov, sun_lon=k[2] + sun[0], sun_lat=sun[1], spin=k[5], size=(n, n), stars=0, rings=ring); r = n / 2 / (2.45 if ring else 1.10); m = np.zeros((n, n), np.uint8); fl = PL.PLANETS[name].get("flat", 1.)
        cv2.ellipse(m, (n * 8, n * 8), (int(r * 16), int(r * fl * 16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4); lum = im.max(2); a = np.maximum(m, np.clip(lum.astype(np.int32) * (3 if ring else 1), 0, 255).astype(np.uint8)); a[a < 6] = 0
        im = np.minimum(im, a[..., None]); s = Spr(np.dstack([im, a]), True); s.R = r; _pc[k] = s
    return _pc[k]
def planet(img, name, x, y, R, lon=0., lat=8., sun=(-52, 24), spin=0., a=1., rings=None, glow=None):
    if R < 1.5 or x + R * 2.6 < 0 or x - R * 2.6 > W: return
    if glow: halo(img, x, y, R * 1.9, glow, .5 * a)
    s = planet_img(name, R, lon, lat, sun, spin, rings); blit(img, s, x, y, R / s.R, 0, a)

_halo = None
def halo(img, x, y, r, col, a=1.):
    """weicher Lichtschein (addiert)"""
    global _halo
    if _halo is None:
        yy, xx = np.mgrid[0:256, 0:256].astype(np.float32); d = np.hypot(xx - 127.5, yy - 127.5) / 127.5; v = np.clip(1 - d, 0, 1) ** 2.2 * 255; _halo = Spr(np.dstack([v, v, v, np.zeros_like(v)]).astype(np.uint8), True)
    blit(img, _halo, x, y, r / 128, 0, a, tint=(col[2] / 255, col[1] / 255, col[0] / 255), add=1)

_txt = {}
def F(sz):
    if sz not in _txt: _txt[sz] = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", sz)
    return _txt[sz]
_lab = {}
def label(img, txt, x, y, sz=46, col=(255, 255, 255), a=1., sc=1.):
    """kleine saubere Beschriftung"""
    k = (txt, sz, col)
    if k not in _lab:
        w = int(F(sz).getlength(txt)) + 60; h = int(sz * 1.9); im = Image.new("RGBA", (w, h)); ImageDraw.Draw(im).text((w / 2, h / 2), txt, font=F(sz), anchor="mm", fill=(0, 0, 0, 255)); s = cv2.GaussianBlur(np.array(im)[..., 3], (0, 0), 7); d = ImageDraw.Draw(im); b = np.zeros((h, w, 4), np.float32); b[..., 3] = np.clip(s * 1.3, 0, 200)
        t = Image.new("RGBA", (w, h)); ImageDraw.Draw(t).text((w / 2, h / 2), txt, font=F(sz), anchor="mm", fill=col[::-1] + (255,)); t = np.array(t).astype(np.float32); al = t[..., 3:] / 255; o = np.zeros_like(b); o[..., :3] = t[..., :3] * al; o[..., 3] = 255 * al[..., 0] + b[..., 3] * (1 - al[..., 0]); _lab[k] = Spr(o, True)
    blit(img, _lab[k], x, y, sc, 0, a)

# ------------------------------------------------------------------ Szenen-Werkzeuge (haengen an der Buehne, damit Kamera und Uebergaenge fuer alles gelten)
class Pen:
    """zeichnet in Szenen-Koordinaten: Kamera (Schwenk, Zoom, Wackeln) wird je Tiefe angewendet; depth 1 = Inhalt, <1 weiter weg, >1 naeher"""
    def __init__(s, st, img, t, cam): s.st, s.img, s.t, s.cam = st, img, t, cam
    def xy(s, x, y, d=1.): cx, cy, z, rx, ry = s.cam; zz = 1 + (z - 1) * d; return (x - 540 - cx * d) * zz + 540 + OX + rx * d, (y - 760 - cy * d) * zz + 760 + OY + ry * d, zz
    def p(s, name, x, y, sc=1., t0=None, t1=None, rot=0., a=1., d=1., sh=.42, fps=30, float_=0., phase=0., flip=False, anchor=None, inn="pop", frame=None):
        """Requisite; t0/t1 = auf-/abtreten; sc 1 = 1 Bildpixel pro Renderpixel; anchor 'foot' = unten stehend"""
        t = s.t; k = 1.
        if t0 is not None:
            if t < t0: return
            k = back((t - t0) / .42, 2.2) if inn == "pop" else 1.
        if t1 is not None:
            if t > t1 + .28: return
            if t > t1: k *= 1 - ein((t - t1) / .28, 2)
        if k < .01: return
        P = prop(name); i = int(((t if frame is None else 0) + phase) * fps) % P["n"] if frame is None else int(frame) % P["n"]; sp = P["spr"][i]; y += float_ * math.sin(t * 1.9 + phase * 3)
        if t0 is not None and inn == "drop": e = t - t0; y -= 900 * (1 - eout(e / .32, 2)) if e < .32 else 26 * math.exp(-(e - .32) * 7) * abs(math.sin((e - .32) * 13));
        if t0 is not None and inn == "pop": rot += (1 - k) * 14
        X, Y, z = s.xy(x, y, d); ay = sp.h * .985 if anchor == "foot" else None
        if PRUEF is not None:     # --pruef: was liegt halb ausserhalb oder hinter dem Untertitel?
            w_, h_ = sp.w * sc * z * k, sp.h * sc * z * k; y1 = Y + (h_ * .015 if anchor == "foot" else h_ / 2); y0 = y1 - h_; aus = 1 - max(0, min(W, X + w_ / 2) - max(0, X - w_ / 2)) * max(0, min(H, y1) - max(0, y0)) / max(1, w_ * h_); PRUEF.append((round(t, 2), name, aus, max(0, y1 - UTK - OY) / max(1, h_)))
        if sh: S = sp.shadow(); blit(s.img, S, X + 14 * sc * z * 1.2, Y + 26 * sc * z * 1.2, sc * z * k * 4, rot, sh * a * min(1, k), None if ay is None else S.w / 2, None if ay is None else (ay + 60) / 4)
        blit(s.img, sp, X, Y, sc * z * k, rot, a, None, ay, -1 if flip else 1)
    def planet(s, name, x, y, R, d=1., **k): X, Y, z = s.xy(x, y, d); planet(s.img, name, X, Y, R * z, **k)
    def halo(s, x, y, r, col, a=1., d=1.): X, Y, z = s.xy(x, y, d); halo(s.img, X, Y, r * z, col, a)
    def label(s, txt, x, y, sz=46, col=(255, 255, 255), t0=None, t1=None, d=1.):
        a = 1. if t0 is None else ss(t0, t0 + .25, s.t); a *= 1. if t1 is None else 1 - ss(t1, t1 + .2, s.t); X, Y, z = s.xy(x, y + 18 * (1 - a), d); label(s.img, txt, X, Y, sz, col, a, z)
    def word(s, txt, x, y, em, t0, t1=None, style="cream", stag=.045, inn="drop", d=1., fixed=False, wave=5., maxw=1000, shine=None):
        """echte 3D-Schrift: jeder Buchstabe faellt einzeln ein und schwingt nach. em = Schriftgroesse in Pixeln"""
        t = s.t
        if t < t0 or (t1 is not None and t > t1 + .35): return
        m, G = glyphs(style); adv = m["adv"]; dg = max(adv[str(c)] for c in range(48, 58)); wd = [(.4 * dg + .6 * adv[str(ord(ch))] if fixed and ch.isdigit() else adv.get(str(ord(ch)), .28)) for ch in txt]; tot = sum(wd)
        em = min(em, maxw / max(.1, tot)); sc = em / m["px"]; pos = x - tot * em / 2; ox, oy = m["origin"]; shine = t0 + .9 if shine is None else shine
        for pas in (0, 1):
            q = pos
            for i, ch in enumerate(txt):
                w = wd[i]; g = G.get(ord(ch)); ti = t0 + i * stag; e = t - ti
                if g is not None and e > 0:
                    k = 1.; dy = 0.; r = 0.; a = 1.; off = (w - adv[str(ord(ch))]) / 2 * em
                    if inn == "drop": f = .24; dy = -620 * (1 - e / f) ** 1.6 if e < f else -30 * math.exp(-(e - f) * 6) * math.sin((e - f) * 15) ; r = 16 * (1 - cl(e / f)) * (-1) ** i; a = cl(e / .1); k = 1. if e < f else 1 + .16 * math.exp(-(e - f) * 9) * math.cos((e - f) * 18)
                    elif inn == "pop": k = back(e / .32, 2.4); r = (1 - cl(e / .3)) * -20
                    if t1 is not None and t > t1: o = cl((t - t1 - i * .012) / .25); dy -= 420 * o * o; a *= 1 - o
                    dy += wave * math.sin(t * 2.4 - i * .55); X, Y, z = s.xy(q + off + w * em / 2, y + dy, d); gx = ox + adv[str(ord(ch))] / 2 * m["px"]; gy = oy - .35 * m["px"]
                    if pas == 0: S = g.shadow(); blit(s.img, S, X + em * .05, Y + em * .10, sc * z * k * 4, r, .5 * a, (gx + 60) / 4, (gy + 60) / 4)
                    else:
                        gl = math.exp(-((t - shine - (q - pos) / max(1, tot * em) * .5) / .07) ** 2) * .55; blit(s.img, g, X, Y, sc * z * k, r, a, gx, gy, tint=(1 + gl, 1 + gl, 1 + gl))
                q += w * em
    def count(s, val, x, y, em, t0, t1=None, style="gold", d=1., maxw=1000):
        """laufender Zaehler (feste Ziffernbreite), kurzer Ruck beim Erscheinen"""
        s.word(val, x, y, em * (1 + .10 * math.exp(-max(0, s.t - t0) * 8)), t0, t1, style, 0, "pop", d, True, 2., maxw, shine=-9)
    def strike(s, x, y, w, rot, t0, t1=None):
        k = eout((s.t - t0) / .16)
        if s.t < t0 or (t1 is not None and s.t > t1): return
        sp = prop("strike")["spr"][0]; X, Y, z = s.xy(x, y); L = w / sp.w; r = math.radians(rot); blit(s.img, sp, X - w / 2 * z * (1 - k) * math.cos(r), Y - w / 2 * z * (1 - k) * math.sin(r), L * z, rot, 1., sx=max(.02, k))
    def dim(s, x0, x1, y, t0, t1=None, th=1.):
        """3D-Massband: Pfeil waechst von der Mitte nach aussen"""
        if s.t < t0 or (t1 is not None and s.t > t1 + .2): return
        k = back((s.t - t0) / .5, 1.1); a = 1. if t1 is None else 1 - ss(t1, t1 + .2, s.t); m = (x0 + x1) / 2; h = (x1 - x0) / 2 * k; A, Sh = prop("arrowhead")["spr"][0], prop("shaft")["spr"][0]; X, Y, z = s.xy(m, y); hs = .52 * th; aw = 62 * hs
        blit(s.img, Sh, X, Y, .30 * th * z, 0, a, sx=max(.01, (2 * h - aw * 1.7) / (Sh.w * .30 * th)))
        for q in (-1, 1): blit(s.img, A, X + q * (h - aw * .85) * z, Y, hs * z, 0, a, sx=q)
    def eyes(s, x, y, R, mood, t, look=(0, 0), a=1.):
        """niedliches Gesicht auf einen Planeten: happy, sad, love, wow, sleep; glaenzende Knopfaugen"""
        if a < .02 or R < 4: return     # winzige Planeten beim Ein-/Ausblenden
        X, Y, z = s.xy(x, y); r = R * z; S = 3; n = int(r * 1.5); c = np.zeros((n * 2, int(n * 2), 4), np.uint8); L = np.zeros_like(c); ln = lambda im, pts, th, col: cv2.polylines(im, [np.int32(np.array(pts) * 16)], False, col, max(1, int(th)), cv2.LINE_AA, 4); m = n
        dk = (38, 22, 34, 255); bl = blink_at(t, 11)
        for q in (-1, 1):
            ex, ey = m + q * r * .30 + look[0] * r * .05, m + r * (.02 + .05 * look[1]); ew, eh = r * .085, r * .125 * (1 - .92 * bl)
            if mood == "happy": ln(c, [(ex + r * .10 * math.cos(b), ey - r * .10 * math.sin(b) + r * .03) for b in np.linspace(.15, math.pi - .15, 20)], r * .05, dk)
            elif mood == "love":
                h = np.array([(16 * math.sin(b) ** 3, -(13 * math.cos(b) - 5 * math.cos(2 * b) - 2 * math.cos(3 * b) - math.cos(4 * b))) for b in np.linspace(0, 6.283, 60)]) * r * .0088 * (1 + .12 * math.sin(t * 11)); cv2.fillPoly(c, [np.int32((h + [ex, ey]) * 16)], (72, 36, 250, 255), cv2.LINE_AA, 4); cv2.circle(c, (int((ex - r * .05) * 16), int((ey - r * .05) * 16)), int(r * .02 * 16), (235, 225, 255, 255), -1, cv2.LINE_AA, 4)
            else:
                cv2.ellipse(c, (int(ex * 16), int(ey * 16)), (int(ew * 16), int(max(eh, r * .012) * 16)), 0, 0, 360, dk, -1, cv2.LINE_AA, 4)
                if bl < .4: cv2.circle(c, (int((ex - ew * .3) * 16), int((ey - eh * .38) * 16)), int(ew * .36 * 16), (255, 255, 255, 255), -1, cv2.LINE_AA, 4); cv2.circle(c, (int((ex + ew * .3) * 16), int((ey + eh * .35) * 16)), int(ew * .18 * 16), (255, 255, 255, 255), -1, cv2.LINE_AA, 4)
                if mood == "sad": ln(c, [(ex - q * r * .10, ey - r * .20), (ex + q * r * .09, ey - r * .15)], r * .03, dk)
            cv2.ellipse(L, (int(m + q * r * .47), int(m + r * .17)), (int(r * .12), int(r * .075)), 0, 0, 360, (120, 90, 255, 150 if mood in ("love", "happy") else 70), -1, cv2.LINE_AA)
        my = m + r * .20
        if mood in ("happy", "love"): ln(c, [(m + r * .10 * math.cos(b), my + r * .07 * math.sin(b)) for b in np.linspace(.1, math.pi - .1, 18)], r * .035, dk)
        elif mood == "sad": ln(c, [(m + r * .09 * math.cos(b), my + r * .07 - r * .06 * math.sin(b)) for b in np.linspace(.1, math.pi - .1, 18)], r * .035, dk)
        elif mood == "wow": cv2.ellipse(c, (int(m), int(my + r * .03)), (int(r * .05), int(r * .07)), 0, 0, 360, dk, -1, cv2.LINE_AA)
        L[..., :3] = np.array([120, 90, 255]); L[..., 3] = cv2.GaussianBlur(L[..., 3], (0, 0), max(1, r * .03)); blit(s.img, Spr(L), X, Y, 1, 0, a); blit(s.img, Spr(c), X, Y, 1, 0, a)
        if mood == "sad":     # Traene
            u = (t * .55) % 1; tx, ty = X - r * .32, Y + r * (.16 + .55 * u * u); f = a * ss(0, .12, u) * (1 - ss(.8, 1, u)); T_ = np.zeros((60, 60, 4), np.uint8); cv2.fillPoly(T_, [np.int32([(30 * 16, 6 * 16), (17 * 16, 34 * 16), (43 * 16, 34 * 16)])], (255, 214, 130, 255), cv2.LINE_AA, 4); cv2.circle(T_, (30, 38), 14, (255, 214, 130, 255), -1, cv2.LINE_AA); cv2.circle(T_, (26, 34), 4, (255, 255, 255, 255), -1, cv2.LINE_AA); blit(s.img, Spr(T_), tx, ty, r / 230, 0, f)
    def burst(s, x, y, t0, n=26, kind="spark", spread=420, life=.9, seed=1, col=((90, 200, 255), (255, 255, 255)), g=300, size=1.):
        """Partikel-Explosion: spark (Funken), heart, star, confetti, ice"""
        t = s.t - t0
        if t < 0 or t > life * 1.6: return
        R = np.random.default_rng(seed); X, Y, z = s.xy(x, y); an = R.uniform(0, 6.283, n); sp = R.uniform(.35, 1, n) * spread; lf = life * R.uniform(.7, 1.5, n); ph = R.uniform(0, 1, n); sz = R.uniform(.5, 1.2, n) * size
        for i in range(n):
            u = t / lf[i]
            if u >= 1: continue
            e = 1 - math.exp(-3.6 * u); px = X + math.cos(an[i]) * sp[i] * e * z; py = Y + math.sin(an[i]) * sp[i] * e * z + g * u * u * lf[i] * .6 * z; a = 1 - ss(.65, 1, u)
            if kind == "spark": c = col[i % len(col)]; q = max(1.5, 7 * sz[i] * (1 - u)); d = 16 * (1 - u) ** 2 + 2; cv2.line(s.img, (int((px - math.cos(an[i]) * d) * 8), int((py - math.sin(an[i]) * d) * 8)), (int(px * 8), int(py * 8)), c, max(1, int(q)), cv2.LINE_AA, 3)
            elif kind == "confetti":
                c = np.array([(60, 90, 255), (60, 200, 255), (255, 170, 60), (120, 220, 90), (230, 110, 255), (255, 255, 255)][i % 6], float); w1 = t * (5 + 7 * ph[i]) + ph[i] * 9; b = 11 * sz[i]; h_ = 7 * sz[i]; q = np.array([[-b, -h_], [b, -h_], [b, h_], [-b, h_]]); q[:, 1] *= math.cos(w1); co, si = math.cos(w1 * .6), math.sin(w1 * .6); q = q @ np.array([[co, si], [-si, co]]) + [px + 22 * math.sin(t * 4 + i), py]; cv2.fillPoly(s.img, [np.int32(q * 16)], tuple(float(v) for v in c * (.55 + .45 * abs(math.cos(w1)))), cv2.LINE_AA, 4)
            elif kind == "ice":
                r = 15 * sz[i] * (1 - .5 * u); c = (255, 246, 226)
                for b in range(3): q = b * math.pi / 3 + t * 2 * (ph[i] - .5) + ph[i]; dx, dy = r * math.cos(q), r * math.sin(q); cv2.line(s.img, (int((px - dx) * 8), int((py - dy) * 8)), (int((px + dx) * 8), int((py + dy) * 8)), c, 3, cv2.LINE_AA, 3)
                halo(s.img, px, py, r * 2.6, (190, 220, 255), .35 * a)
            else: P = prop("heart_spin" if kind == "heart" else "star"); blit(s.img, P["spr"][int((t + ph[i]) * 28) % P["n"]], px, py, .62 * sz[i] * z * min(1, u * 8), 14 * math.sin(t * 3 + i), a)
    def trail(s, pts, col=(120, 220, 255), th=10, a=1.):
        """leuchtende Spur entlang Punkten (alt -> neu)"""
        n = len(pts)
        if n < 2: return
        q = [s.xy(*p)[:2] for p in pts]; pd = int(40 + th * 2.6); x0, y0 = int(min(p[0] for p in q) - pd), int(min(p[1] for p in q) - pd); x1, y1 = int(max(p[0] for p in q) + pd), int(max(p[1] for p in q) + pd); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if x1 <= x0 or y1 <= y0: return
        L = np.zeros((y1 - y0, x1 - x0, 3), np.uint8)
        for i in range(1, n): k = i / n; cv2.line(L, (int((q[i - 1][0] - x0) * 8), int((q[i - 1][1] - y0) * 8)), (int((q[i][0] - x0) * 8), int((q[i][1] - y0) * 8)), tuple(float(c * k * a) for c in col), max(1, int(th * k)), cv2.LINE_AA, 3)
        G = cv2.GaussianBlur(L, (0, 0), th * .9); r = s.img[y0:y1, x0:x1]; s.img[y0:y1, x0:x1] = cv2.add(cv2.add(r, G), L)

# ------------------------------------------------------------------ Hintergrund und Sterne
_N = 420
def _noise(seed):
    r = np.random.default_rng(seed); n = np.zeros((_N * 2, _N), np.float32)
    for o in range(1, 7):
        c = 2 ** o; g = r.random((c * 2, c)).astype(np.float32); g = np.pad(g, ((1, 2), (1, 2)), mode="wrap"); b = cv2.resize(g, (int(_N * (c + 3) / c), int(_N * 2 * (c * 2 + 3) / (c * 2))), interpolation=cv2.INTER_CUBIC); s0, s1 = int(b.shape[0] / (c * 2 + 3) * 1.5), int(b.shape[1] / (c + 3) * 1.5); n += b[s0:s0 + _N * 2, s1:s1 + _N] / 1.75 ** o
    n -= n.min(); n /= n.max(); return np.ascontiguousarray(np.clip((n - .38) * 2.1, 0, 1) ** 1.6)
N1, N2 = _noise(3), _noise(8); GR = np.ascontiguousarray((np.random.default_rng(1).random((512, 512)) * 255).astype(np.uint8))
THEMES = {   # oben, unten, Nebel 1, Nebel 2, Licht (RGB 0..255)
    "space": ((12, 10, 38), (34, 20, 66), (62, 40, 150), (24, 66, 140), (60, 44, 110)), "rose": ((62, 14, 52), (112, 26, 74), (190, 50, 120), (120, 40, 150), (150, 54, 96)),
    "dusk": ((40, 20, 84), (150, 58, 92), (200, 84, 90), (110, 50, 160), (170, 92, 84)), "cold": ((8, 24, 62), (18, 56, 104), (30, 110, 180), (60, 60, 170), (34, 96, 150)),
    "teal": ((6, 26, 48), (10, 60, 84), (20, 130, 140), (30, 70, 160), (30, 110, 120)), "deep": ((6, 6, 26), (22, 12, 54), (44, 40, 140), (110, 34, 120), (40, 40, 110)), "mars": ((96, 44, 34), (176, 92, 58), (210, 120, 80), (140, 60, 60), (200, 120, 80)), "marsabend": ((58, 40, 52), (120, 84, 88), (80, 130, 190), (110, 60, 60), (120, 180, 230)), "venus": ((110, 62, 14), (190, 120, 36), (240, 170, 60), (180, 90, 30), (230, 160, 70)), "schnee": ((20, 34, 70), (78, 110, 160), (120, 160, 210), (70, 90, 170), (120, 160, 210)), "abend": ((24, 22, 70), (210, 96, 60), (240, 130, 70), (150, 60, 120), (240, 140, 80)), "tag": ((60, 130, 210), (150, 200, 240), (220, 236, 250), (110, 170, 230), (170, 210, 240)),
    "gold": ((48, 20, 84), (150, 60, 92), (255, 146, 70), (170, 60, 160), (240, 150, 90))}
_R = np.random.default_rng(21); ST = np.stack([_R.uniform(-1.5, 1.5, 620), _R.uniform(-2.4, 2.4, 620), _R.uniform(0, 1, 620)], 1); SB = _R.uniform(.35, 1, 620); SC = _R.choice(3, 620)

QF, YS = (W / 1080 if QUER else 1), (H / 2 if QUER else 830)
class Stage:
    def __init__(s, name):
        s.name, s.dir = name, f"{BASE}/{name}"; import engine_time as ET; s.V = ET.Timeline(name); s.mod = importlib.import_module(name.replace("-", "_")); s.dur = s.V.dur; s.N = int(s.dur * FPS); s.mod.V = s.V; s.mod.st = s
        s.D = s.mod.direct(s.V); s.keys = [c["key"] for c in s.V.scenes]; s.facts = [k for k in s.keys if k not in ("hook", "end")]; s.cap = s.captions(); s.oxi = None; s.ox_sp = {}
        s.warp_t = [(c["start"], .55) for c in s.V.scenes[1:]] + list(s.D.get("warp", [])); d = np.zeros(s.N + 90)
        for f in range(len(d)): t = f / FPS; d[f] = .055 + sum(1.5 * math.exp(-((t - a) / (.18 + b * .3)) ** 2) for a, b in s.warp_t if b < 1) + sum(1.3 * ss(a, a + .4, t) * (1 - ss(a + b - .5, a + b, t)) for a, b in s.warp_t if b >= 1)
        s.zpos = np.cumsum(d) / FPS; s.zv = d
    # ---- Oxi
    def oxi_json(s):
        tk = [[L["t0"], L["t1"]] for c in s.V.scenes for L in c["lines"] if L["speaker"] == "oxi"]; O = s.D["oxi"]; json.dump(dict(fps=FPS, dur=s.dur, keys=O["keys"], hops=O.get("hops", []), spins=O.get("spins", []), props=O.get("props", []), talk=tk), open(f"{s.dir}/oxi_track.json", "w"))
    def load_oxi(s):
        p = f"{s.dir}/oxi3d/index.json"; q = f"{s.dir}/oxi3d/test.json"; s.oxi = json.load(open(p if os.path.exists(p) else q)) if os.path.exists(p) or os.path.exists(q) else None; env = np.zeros(s.N + 4)
        for c in s.V.scenes:
            for L in c["lines"]:
                if L["speaker"] != "oxi": continue
                a, sr = sf.read(L["file"]); a = a if a.ndim == 1 else a.mean(1)
                for f in range(int(L["t0"] * FPS), min(s.N, int(L["t1"] * FPS) + 1)): i = int((f / FPS - L["t0"]) * sr); env[f] = np.sqrt(np.mean(a[max(0, i - sr // 50): i + sr // 50] ** 2)) if 0 <= i < len(a) else 0
        nz = env[env > .005]; s.mouth = np.clip(env / (np.percentile(nz, 88) if len(nz) else 1), 0, 1) ** .75
    def draw_oxi(s, img, t, pen, alpha=1.):
        f = min(s.N - 1, int(t * FPS)); O = s.D["oxi"]; x, y, sc = track(O["pos"], t); fc = "happy"; tf = -9
        for a, e in O["face"]:
            if a <= t: fc, tf = e, a
        y += 9 * math.sin(t * 2.1) * (sc / .5);
        for h in O.get("hops", []): u = (t - h - .06) / .36; y -= 4 * u * (1 - u) * 120 * sc / .5 if 0 < u < 1 else 0
        X, Y, z = pen.xy(x, y, .35); sc *= z
        for ka, kb in s.D.get("kapsel", []):     # Lichtkapsel (ablaeufe.py)
            if ka <= t < kb:
                import ablaeufe as AB; r_ = 6 * math.sin(t * 1.3); AB.kapsel_hinten(img, X, Y, sc, t); s._oxi_bild(img, t, f, X, Y - 175 * sc, sc * .92, fc, tf, alpha); AB.kapsel_vorn(img, X, Y, sc, t); return
        s._oxi_bild(img, t, f, X, Y, sc, fc, tf, alpha)
    def _oxi_bild(s, img, t, f, X, Y, sc, fc, tf, alpha=1.):
        if s.oxi is None or str(f) not in s.oxi: cv2.ellipse(img, (int(X), int(Y - 390 * sc)), (int(130 * sc), int(390 * sc)), 0, 0, 360, (60, 140, 255), -1, cv2.LINE_AA); return
        d = s.oxi[str(f)]; mo = s.mouth[f]; bl = max(blink_at(t, 3), 1 - abs(t - tf) / .07 if abs(t - tf) < .07 else 0); talk = any(L["speaker"] == "oxi" and L["t0"] - .05 < t < L["t1"] + .12 for c in s.V.scenes for L in c["lines"]); e = fc if not talk or fc in ("love", "sad", "joy", "wow") else "talk"
        im = cv2.imread(f"{s.dir}/oxi3d/{d['img']}", -1); b = np.ascontiguousarray(im[..., :3]); draw_face(b, d["grid"], e, mo, bl, facing=d["facing"]); im = np.dstack([b, im[..., 3]]); sp = Spr(im); fx, fy = d["foot"]; S = sp.shadow(); o_ = sc; sc *= 900 / s.oxi.get("h", 900); blit(img, S, X + 20 * o_, Y + 30 * o_, sc * 4, 0, .38 * alpha, (fx + 60) / 4, (fy + 60) / 4); blit(img, sp, X, Y, sc, 0, alpha, fx, fy)
    # ---- Untertitel: Satz-Kasten wie in Video 2, aktives Wort hervorgehoben
    def captions(s):
        C = []
        for c in s.V.scenes:
            for L in c["lines"]:
                w = L["words"]; cut = [0]
                if len(w) > 10:
                    for i in range(3, len(w) - 2):
                        if w[i][0][-1] in ",.;!?" and i + 1 - cut[-1] >= 4: cut.append(i + 1)
                cut.append(len(w))
                for a, b in zip(cut, cut[1:]): C.append(dict(w=[(q[0], L["t0"] + q[1], L["t0"] + q[2]) for q in w[a:b]], oxi=L["speaker"] == "oxi", t0=L["t0"] + w[a][1] - (.12 if a == 0 else 0), t1=L["t0"] + (w[b][1] if b < len(w) else L["dur"] + .10)))
        for i, c in enumerate(C[:-1]): c["t1"] = min(C[i + 1]["t0"], c["t1"] + .25)
        return C
    def cap_img(s, c, k):
        q = c.setdefault("img", {})
        if k in q: return q[k]
        f = F(42 if QUER else 56); sp = f.getlength(" ") * 1.55; ws = [f.getlength(q_[0]) for q_ in c["w"]]
        def wrap(mw):
            L = [[]]; x = 0
            for i, l in enumerate(ws):
                if x + l > mw and L[-1]: L.append([]); x = 0
                L[-1].append((i, c["w"][i][0], x, l)); x += l + sp
            return L
        L = wrap(1420 if QUER else 850); mw = 1420 if QUER else 850     # gleiche Zeilenzahl, aber moeglichst gleich lange Zeilen
        while mw > max(ws) and len(wrap(mw - 15)) == len(L): mw -= 15
        L = wrap(mw)
        bw = max(l[-1][2] + l[-1][3] for l in L) + 90; bh = 78 * len(L) + (30 if QUER else 54); P = 40; wd, ht = int(bw + 2 * P), int(bh + 2 * P); S = 2; im = Image.new("RGBA", (wd * S, ht * S)); d = ImageDraw.Draw(im); R = lambda a, b, c_, e, r, fl: d.rounded_rectangle([a * S, b * S, c_ * S, e * S], r * S, fill=fl)
        if c["oxi"]: R(P, P + 7, P + bw, P + bh + 7, 34, (150, 58, 10, 255)); R(P, P, P + bw, P + bh, 34, (255, 146, 56, 255)); R(P + 4, P + 4, P + bw - 4, P + bh * .5, 30, (255, 162, 78, 255))
        else: R(P, P + 7, P + bw, P + bh + 7, 34, (4, 3, 14, 225)); R(P, P, P + bw, P + bh, 34, (22, 15, 42, 226)); R(P + 3, P + 3, P + bw - 3, P + bh * .5, 31, (34, 25, 60, 226))
        im = im.resize((wd, ht), Image.LANCZOS); d = ImageDraw.Draw(im)
        for r, l in enumerate(L):
            lw = l[-1][2] + l[-1][3]; ox = P + (bw - lw) / 2; y = P + (15 if QUER else 27) + 78 * r + 39
            for i, w, x, ln in l:
                if i == k: d.rounded_rectangle([ox + x - 11, y - 36, ox + x + ln + 11, y + 38], 18, fill=(60, 22, 40, 255) if c["oxi"] else (255, 138, 40, 255))
                d.text((ox + x, y), w, font=f, anchor="lm", fill=((255, 224, 160) if i == k else (46, 16, 26)) if c["oxi"] else (255, 255, 255))
        a = np.array(im)[..., [2, 1, 0, 3]].copy(); q[k] = Spr(a); return q[k]
    def ui(s, img, t):
        c = s.V.at(t)
        if QUER: s.ui_quer(img, t); s.ui_text(img, t); return
        k0 = s.V.scenes[0]["end"]; n = len(s.facts); ov = img[70:112].copy(); gap, x0, wt = 12, 70, 940; sw = (wt - gap * (n - 1)) / n
        for i, key in enumerate(s.facts):
            q = s.V.S(key); x = x0 + i * (sw + gap); v = cl((t - q["start"]) / (q["end"] - q["start"])); cv2.line(ov, (int(x) + 4, 20), (int(x + sw) - 4, 20), (150, 130, 150), 8, cv2.LINE_AA)
            if v > 0: cv2.line(ov, (int(x) + 4, 20), (int(x + 4 + (sw - 8) * v), 20), (90, 180, 255) if v < 1 else (255, 255, 255), 8, cv2.LINE_AA)
        img[70:112] = cv2.addWeighted(img[70:112], .15, ov, .85, 0)
        cnt = s.D.get("counter", "FAKT")     # "FAKT" = «FAKT 2 / 7», anderes Wort moeglich (z. B. "KAPITEL"), None = kein Zaehler (Geschichten)
        if cnt and c["key"] in s.facts:
            i = s.facts.index(c["key"]) + 1; key = ("fp", i)
            if key not in _lab:
                w, h = 330, 100; S = 3; im = Image.new("RGBA", (w * S, h * S)); d = ImageDraw.Draw(im); d.rounded_rectangle([20 * S, 18 * S, (w - 20) * S, (h - 12) * S], 34 * S, fill=(170, 160, 190, 255)); d.rounded_rectangle([20 * S, 12 * S, (w - 20) * S, (h - 20) * S], 34 * S, fill=(255, 255, 255, 255)); im = im.resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im); a, b = cnt + " ", f"{i}"; r = f" / {n}"; lw = F(42).getlength(a + b + r); x = w / 2 - lw / 2
                for tx, co in ((a, (40, 22, 52)), (b, (240, 96, 16)), (r, (40, 22, 52))): d.text((x, 46), tx, font=F(42), anchor="lm", fill=co); x += F(42).getlength(tx)
                _lab[key] = Spr(np.array(im)[..., [2, 1, 0, 3]].copy())
            e = t - c["start"] - .12; k = back(e / .35, 2.2); blit(img, _lab[key], 540, 180, max(0, k), 0, 1.);
            if 0 < e < .5: Pen(s, img, t, (0, 0, 1, 0, 0)).burst(540, 180, c["start"] + .2, 14, "spark", 220, .5, i, g=60)
        s.ui_text(img, t)
    def ui_quer(s, img, t):
        """lange Videos: Reise-Uhr oben links. D["uhr"] = [(zeit, "8 min"), ...] oder Funktion t -> Text (oder None); D["uhr_titel"] = kleine Zeile darueber"""
        u = s.D.get("uhr"); tx = u(t) if callable(u) else next((b for a, b in reversed(u or []) if a <= t), None)
        if not tx: return
        ti = s.D.get("uhr_titel", "REISE-UHR"); ro = next((a for a, b in s.D.get("uhr_rot", []) if a <= t < b), None); k = ("uhr", tx, ti, ro is not None); a0 = (ro or 0) if callable(u) else max(a for a, b in u if a <= t); e = t - a0      # uhr_rot = [(von, bis), ...]: Uhr steht, rot mit Ruck
        if k not in _lab:
            if len(_lab) > 900: _lab.clear()
            f, g = F(54), F(24); w = int(max(f.getlength(tx), g.getlength(ti)) + 80); w += -w % 40; h = 136; q = 2; im = Image.new("RGBA", (w * q, h * q)); d = ImageDraw.Draw(im); d.rounded_rectangle([8 * q, 14 * q, (w - 8) * q, (h - 6) * q], 30 * q, fill=(4, 3, 14, 200)); d.rounded_rectangle([8 * q, 6 * q, (w - 8) * q, (h - 14) * q], 30 * q, fill=(176, 26, 34, 245) if ro is not None else (22, 15, 42, 232), outline=(255, 236, 220, 255) if ro is not None else (255, 146, 56, 255), width=4 * q); d.text((w * q / 2, 34 * q), ti, font=F(24 * q), anchor="mm", fill=(255, 226, 200) if ro is not None else (255, 176, 96)); d.text((w * q / 2, 78 * q), tx, font=F(54 * q), anchor="mm", fill=(255, 255, 255)); _lab[k] = Spr(np.array(im)[..., [2, 1, 0, 3]].copy())
        sp = _lab[k]; z = .5 * (1 + ((.28 if ro is not None else .10) * math.exp(-e * (6 if ro is not None else 9)) if a0 else 0)); blit(img, sp, 48 + sp.w * .25, 44 + sp.h * .25, z)
    def ui_text(s, img, t):
        for c in s.cap:
            if c["t0"] <= t < c["t1"]:
                k = max([i for i, w in enumerate(c["w"]) if w[1] - .03 <= t] or [0]); sp = s.cap_img(c, k); e = t - c["t0"]; q = back(e / .22, 1.6); wt = t - c["w"][k][1]; blit(img, sp, W / 2, (H - 26 - sp.h / 2 if QUER else 1165 + sp.h / 2) + 40 * (1 - q), .9 + .1 * q + .012 * math.exp(-max(0, wt) * 14), 0, cl(e / .10)); break
    # ---- ein Bild
    def stars(s, img, t, cx, cy):
        f = min(len(s.zpos) - 2, max(0, t * FPS)); i = int(f); z0 = lerp(s.zpos[i], s.zpos[i + 1], f - i); v = lerp(s.zv[i], s.zv[i + 1], f - i); z = (ST[:, 2] - z0 * .55) % 1 + .03; X = W / 2 + QF * (ST[:, 0] - cx * .0002) / z * 420; Y = YS + (ST[:, 1] - cy * .0002) / z * 420; z2 = z + min(.5, v * .040); X2 = W / 2 + QF * (ST[:, 0] - cx * .0002) / z2 * 420; Y2 = YS + (ST[:, 1] - cy * .0002) / z2 * 420; a = SB * np.clip(1.08 - z, 0, 1) * np.clip(z * 9, 0, 1); col = np.array([(255, 235, 225), (200, 225, 255), (255, 210, 235)], float)
        for j in np.nonzero((X > -60) & (X < W + 60) & (Y > -60) & (Y < H + 60) & (a > .06))[0]:
            r = max(1., 3.6 * (1 - z[j]) * SB[j] + .4); q = tuple(col[SC[j]] * a[j] * (.75 + .25 * math.sin(t * 3 + j)))
            if math.hypot(X[j] - X2[j], Y[j] - Y2[j]) > 5: cv2.line(img, (int(X2[j] * 8), int(Y2[j] * 8)), (int(X[j] * 8), int(Y[j] * 8)), q, max(1, int(r * 1.3)), cv2.LINE_AA, 3)
            else: cv2.circle(img, (int(X[j] * 16), int(Y[j] * 16)), int(r * 16), q, -1, cv2.LINE_AA, 4)
    def camera(s, t):
        cx, cy, z = track(s.D["cam"], t); cx += 7 * math.sin(t * .9); cy += 6 * math.sin(t * .7 + 1); rx = ry = 0
        for a, g in s.D.get("shake", []):
            e = t - a
            if 0 <= e < .7: q = g * math.exp(-e * 7); rx += q * math.sin(e * 71); ry += q * math.cos(e * 83)
        for a, b, g in s.D.get("rumble", []): q = g * ss(a, a + .3, t) * (1 - ss(b - .3, b, t)); rx += q * math.sin(t * 61) + q * .6 * math.sin(t * 97); ry += q * math.cos(t * 73)
        return cx, cy, z, rx, ry
    def three(s, t):      # Three.js-Hoehepunkt zu dieser Zeit? (three3d.py, nur wenn direct() «three» liefert)
        if not s.D.get("three"): return None
        import three3d; q = three3d.finde(s, t); return q and three3d.bild(s, *q)
    def raw(s, t):
        d3 = s.three(t)
        if d3 is not None: return d3
        c = s.V.at(t); i = s.keys.index(c["key"]); th = THEMES[s.D["theme"][c["key"]]]; col = np.array(th, float); k = ss(-.05, .55, t - c["start"])
        if i and k < 1: col = np.array(THEMES[s.D["theme"][s.keys[i - 1]]], float) * (1 - k) + col * k
        cam = s.camera(t); img = np.empty((H, W, 3), np.uint8); C_ = col[:, ::-1].astype(np.float32).copy(); C_[0] *= .8; C_[1] *= .8; C_[2] *= .36; C_[3] *= .32; C_[4] *= .42; off = np.array([cam[0] * .25 + t * 14 + 300, cam[1] * .25 + t * 9, cam[0] * .4 - t * 20, cam[1] * .4 + 900 + t * 6, W / 2 + 90 * math.sin(t * .4), 470 if QUER else 760, 1100 if QUER else 760], np.float32); FX.backdrop(_p(img), W, H, _p(C_), _p(N1), _p(N2), _N, _N * 2, _p(off), _p(GR), 512, int(t * FPS)); s.stars(img, t, cam[0], cam[1])
        tr = s.D.get("trans", {}); dx = dy = 0.; zt = 1.; E = .24; I = .42      # Uebergang: Inhalt wischt weg / herein, Oxi und Hintergrund laufen durch
        for sc, a, sg in ((c, c["end"] - t, 1), (c, t - c["start"], -1)):
            j = i + (1 if sg == 1 else 0); m = tr.get(s.keys[j], "left") if 0 < j < len(s.keys) else None
            if m and m != "none" and a < (E if sg == 1 else I): q = ein(1 - a / E, 3) if sg == 1 else -(1 - eout(a / I, 3)); v = {"left": (-1250, 0), "right": (1250, 0), "up": (0, -1700), "down": (0, 1700), "zoom": (0, 0)}[m]; dx += v[0] * q * (1.75 if QUER else 1); dy += v[1] * q; zt *= (1 + 1.6 * q if q > 0 else 1 + .75 * q) if m == "zoom" else 1
        P = Pen(s, img, t, (cam[0] - dx, cam[1] - dy, cam[2] * zt, cam[3], cam[4])); PO = Pen(s, img, t, (7 * math.sin(t * .9), 6 * math.sin(t * .7 + 1), cam[2], cam[3], cam[4])); P.fixed = PO; fn = s.D["scenes"][c["key"]]; fn(P, t, lambda: s.draw_oxi(img, t, PO)); return img
    def frame(s, f):
        t = f / FPS; d3 = s.three(t)
        if d3 is not None: s.ui(d3, t); return s.blitz(d3, t)
        c = s.V.at(t); fast = min([abs(t - q["start"]) for q in s.V.scenes[1:]] + [9]) < .24 or any(a <= t <= b for a, b in s.D.get("blur", []))
        if fast: img = np.zeros((H, W, 3), np.uint16); [np.add(img, s.raw(max(0, min(s.dur - .01, c["start"] + .001 if t + d < c["start"] else c["end"] - .001 if t + d >= c["end"] else t + d))), out=img, casting="unsafe") for d in (0, .004, .008, .012, .016)]; img = np.ascontiguousarray((img // 5).astype(np.uint8))
        else: img = s.raw(t)
        sm = cv2.resize(cv2.subtract(img, (168, 168, 168, 0)), (W // 4, H // 4), interpolation=cv2.INTER_AREA); sm = cv2.addWeighted(cv2.GaussianBlur(sm, (0, 0), 5), .9, cv2.GaussianBlur(sm, (0, 0), 17), .9, 0); FX.addscaled(_p(img), W, H, _p(np.ascontiguousarray(sm)), W // 4, H // 4, _f(.85)); s.ui(img, t); return s.blitz(img, t)
    def blitz(s, img, t):
        for a, g in s.D.get("flash", []):
            if 0 <= t - a < .4: img = cv2.addWeighted(img, 1, np.full_like(img, 255), g * min(1, (t - a + .034) / .12) * math.exp(-max(0, t - a - .09) * 12), 0)
        return img
    def audio(s):
        SR = 44100; n = int(s.dur * SR) + SR; vo = np.zeros((n, 2), np.float32); fx = np.zeros((n, 2), np.float32); SL.seed(sum(map(ord, s.name)))
        for c in s.V.scenes:
            for L in c["lines"]: v, sr = sf.read(L["file"], dtype="float32"); v = v if v.ndim == 1 else v.mean(1); r = np.sqrt(np.mean(v[np.abs(v) > .02] ** 2)); v = v * (.17 / r); SL.add(vo, np.clip(v, -.95, .95), L["t0"], 1.)
        for c in s.V.scenes[1:]: SL.add(fx, SL.sfx("whoosh"), c["start"] - .28, .15); SL.add(fx, SL.sfx("pop"), c["start"] + .14, .20)
        for q in s.D.get("sfx", []):     # (zeit, kategorie, lautstaerke[, dauer])
            x = SL.sfx(q[1])
            if len(q) > 3: x = x[: int(q[3] * SR)].copy(); k = min(len(x), SR // 6); x[-k:] *= np.linspace(1, 0, k)[:, None]
            SL.add(fx, x, max(0, q[0]), q[2])
        if QUER:     # lange Videos: Stimmen und Effekte getrennt, Musik kommt erst beim Verbinden dazu (long3d.py)
            q = int(s.dur * SR); sf.write(f"{s.dir}/vo3d.wav", vo[:q], SR, subtype="PCM_24"); sf.write(f"{s.dir}/fx3d.wav", fx[:q], SR, subtype="PCM_24"); m = s.D.get("mood"); json.dump(dict(szenen={c["key"]: c["start"] for c in s.V.scenes}, musik=m if isinstance(m, list) else None, zeilen=[(L["t0"], L["t1"] + .2, ("Oxi: " if L["speaker"] == "oxi" else "") + L["shown"]) for c in s.V.scenes for L in c["lines"]]), open(f"{s.dir}/teil.json", "w"), ensure_ascii=False)
        m = s.D.get("mood", "playful"); mus = (SL.music_bed(m, n / SR) if isinstance(m, str) else SL.music_plan(m, n / SR))[:n]; mus = np.pad(mus, ((0, max(0, n - len(mus))), (0, 0))); mus *= .75 * SL.rms(vo) / max(1e-6, SL.rms(mus, active=False)); env = np.convolve(np.abs(vo.mean(1)), np.ones(9000) / 9000, "same"); env /= env.max() + 1e-9; dk = (1 - .74 * np.clip(env * 5, 0, 1))[:, None]; fd = (1 - .40 * np.clip(env * 4, 0, 1))[:, None]
        sf.write(f"{s.dir}/mix3d.wav", np.tanh(mus * dk * .95 + fx * fd * .9 + vo * 1.15)[: int(s.dur * SR)], SR, subtype="PCM_24")
    def render(s, f0, f1, out, crf=18):
        import time; tmp = out + ".v.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", str(crf), "-preset", "medium", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE); t0 = time.time()
        for f in range(f0, f1):
            p.stdin.write(s.frame(f).tobytes())
            if (f - f0) % 150 == 0: print(s.name, f, "/", f1, round(time.time() - t0), "s", flush=True)
        p.stdin.close(); assert p.wait() == 0
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-ss", str(f0 / FPS), "-i", f"{s.dir}/mix3d.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-2:LRA=11,aresample=44100,alimiter=limit=.80:level=0:attack=2:release=60", "-ar", "44100", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", out], check=True); os.remove(tmp); print("FINAL", out, flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]; S = Stage(a[0])
    if "--oxi" in a: S.oxi_json(); sys.exit(subprocess.run([sys.executable, f"{BL}/oxi_track.py", f"{S.dir}/oxi_track.json", f"{S.dir}/oxi3d", "5"] + ([a[a.index("--only") + 1]] if "--only" in a else [])).returncode)
    S.load_oxi()
    if "--preview" in a:
        os.makedirs(f"{S.dir}/prev3d", exist_ok=True)
        for t in [float(x) for x in a[a.index("--preview") + 1].split(",")]: cv2.imwrite(f"{S.dir}/prev3d/p_{t:05.2f}.jpg", S.frame(int(round(t * FPS))), [cv2.IMWRITE_JPEG_QUALITY, 90])
    elif "--pruef" in a:     # Regie-Pruefung ohne Render: python3 stage3d.py <name> --pruef
        PRUEF = []; ZT = [i * .25 + .1 for i in range(int(S.dur * 4) - 1)]; leer = []
        for t in ZT: n0 = len(PRUEF); S.raw(t)
        G = {}
        for t, n, aus, tief in PRUEF:
            if .22 < aus < .97: G.setdefault((n, "ragt aus dem Bild"), []).append(t)
            if tief > .35 and not n.startswith(("boden", "platform")): G.setdefault((n, "liegt hinter dem Untertitel"), []).append(t)
        for (n, w_), ts in sorted(G.items()):
            ts = sorted(set(ts))
            if len(ts) >= 4: print(f"ANSEHEN  {n} {w_}: {len(ts) * .25:.1f} s, zuerst bei {ts[0]:.1f} s")
        print("Regie-Pruefung fertig")
    elif "--range" in a: i = a.index("--range"); S.audio(); S.render(int(float(a[i + 1]) * FPS), min(S.N, int(float(a[i + 2]) * FPS)), f"{S.dir}/clip.mp4", 23)
    else: S.audio(); S.render(0, S.N, f"{S.dir}/{S.name}-3d.mp4")
