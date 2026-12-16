"""Find a free spot for Oxi in every scene of an existing short (renders frames WITHOUT Oxi,
never changes the video). Writes oxi_layout.json {name: {scene_key: [x, y, s, flip]}} and a
contact sheet /tmp/oxs_<name>.jpg with Oxi drawn in for checking.
    python oxi_place.py <series_root> <name> [<name> ...]
series_root: folder with the video's code and vo/ (original: /home/claude/series)."""
import sys, os, json, importlib, math
import numpy as np, cv2
ROOT = sys.argv[1]; NAMES = sys.argv[2:]
sys.path.insert(0, ROOT)
from PIL import Image
import oxi as OX                        # factory oxi.py (draws with the mascot)

LAYOUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "oxi_layout.json")
lay = json.load(open(LAYOUT)) if os.path.exists(LAYOUT) else {}
W, H = 1080, 1920
# figure box relative to centre at s=1 (mascot ~ x -180..+185, y -270..+215 incl. antenna/boots)
BX0, BX1, BY0, BY1 = -185, 190, -275, 215

def content_mask(frames):
    """content = pixels that differ from the row's typical colour (backgrounds are vertical
    gradients, so the per-row median is the background), stars removed, margin added"""
    m = np.zeros((H, W), np.uint8)
    for im in frames:
        a = np.asarray(im.convert("RGB")).astype(np.int16)
        rowbg = np.median(a, axis=1, keepdims=True)
        diff = np.abs(a - rowbg).max(2)
        mk = (diff > 38).astype(np.uint8)
        mk = cv2.morphologyEx(mk, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))   # drop stars
        mk = cv2.dilate(mk, np.ones((31, 31), np.uint8))                         # keep a margin
        m |= mk
    m[1235:, :] = 1                                     # captions + platform UI below
    m[:200, :] = 1                                      # progress bar / top UI
    return m

def best_spot(m):
    ii = cv2.integral(m)
    def area(x0, y0, x1, y1):
        x0, y0, x1, y1 = [int(max(0, v)) for v in (x0, y0, x1, y1)]
        x1, y1 = min(W, x1), min(H, y1)
        if x1 <= x0 or y1 <= y0: return 1e9
        return ii[y1, x1] - ii[y0, x1] - ii[y1, x0] + ii[y0, x0]
    ys, xs = np.nonzero(m[200:1235]); cy = (ys.mean() + 200) if len(ys) else 800; cx = xs.mean() if len(xs) else 540
    best = None
    for s in (0.62, 0.56, 0.5, 0.45, 0.4):
        for y in range(300, 1240, 20):
            for x in range(110, 980, 20):
                x0, x1, y0, y1 = x + BX0 * s, x + BX1 * s, y + BY0 * s, y + BY1 * s
                if x0 < 15 or x1 > W - 15 or y0 < 205 or y1 > 1232: continue
                if x1 > 960 and y1 > 900: continue      # right-hand app buttons
                ov = area(x0, y0, x1, y1) / ((x1 - x0) * (y1 - y0))
                near = math.hypot(x - cx, y - cy) / 1000    # stay close to the action
                score = ov * 10 + near * 0.6 - s * 0.8
                if best is None or score < best[0]: best = (score, x, y, s, ov)
        if best and best[4] < 0.02: break               # good enough at this size
    return best

for name in NAMES:
    sys.argv = [sys.argv[0], name]
    for k in [k for k in list(sys.modules) if k in ("common",) or k.startswith("vid_") or k.startswith("kit")]: del sys.modules[k]
    import common
    importlib.reload(common)
    mod = importlib.import_module("vid_" + name.replace("-", "_"))
    if hasattr(mod, "post"): mod.post = None
    V = common.Video(name); fr = common.Frame(V, mod)
    res, sheet = {}, []
    for sc in V.scenes:
        a, b = sc["start"], sc["end"]
        ts = [a + 0.7, (a + b) / 2, max(a + 0.8, b - 0.35)]
        frames = []
        for t in ts:
            fr.reset_for(t); frames.append(fr.render(int(t * common.FPS)).copy())
        m = content_mask(frames)
        sc_, x, y, s, ov = best_spot(m)
        flip = x > 540                                     # face toward the centre
        res[sc["key"]] = [x, y, round(s, 2), flip]
        im = frames[1].convert("RGBA")
        im = OX.draw_on(im, x, y, s, "point", "happy", 0.4, flip=flip)
        sheet.append((sc["key"], ov, im.convert("RGB").resize((270, 480))))
        print(f"{name} {sc['key']:10s} x{x} y{y} s{s} overlap {ov:.3f}", flush=True)
    lay[name] = res
    json.dump(lay, open(LAYOUT, "w"), indent=1)
    n = len(sheet); cols = min(n, 6); rows = math.ceil(n / cols)
    o = Image.new("RGB", (270 * cols, 500 * rows), (0, 0, 0))
    from PIL import ImageDraw
    d = ImageDraw.Draw(o)
    for i, (k, ov, im) in enumerate(sheet):
        o.paste(im, ((i % cols) * 270, (i // cols) * 500))
        d.text(((i % cols) * 270 + 6, (i // cols) * 500 + 482), f"{k} {ov:.2f}", fill=(255, 200, 80))
    o.save(f"/tmp/oxs_{name}.jpg", quality=80)
