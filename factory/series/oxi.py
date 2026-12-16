"""Oxi in the story shorts (PIL frames). Rules: docs/OXI.md.
    from oxi import oxi
    im = oxi(im, V, t)                 # automatic pose from the current scene/line, default spot
    im = oxi(im, V, t, x=200, y=1000, s=0.7, pose="point", face="think", flip=True)
Pose logic (auto): while Oxi speaks (line speaker "oxi") -> excited pose, talking mouth; hook -> shock/wow for 1.2 s, then idle; 'end' scene -> wave/grin;
first 1.0 s of every other line -> point (alternating think/happy), otherwise idle/float.
Never place him over the captions (y 1250-1450)."""
import sys, math
sys.path.insert(0, "/home/claude/fx/long")
import cairocffi as cairo
from PIL import Image
import mascot as M

BOX = 560   # drawing box in px at s=1 (figure is ~450 px tall)

def _auto(V, t):
    sc = V.at(t); key = sc["key"]; lt = t - sc["start"]
    for L in sc["lines"]:                      # Oxi speaks: excited pose, mouth flaps (wow/grin) at ~7 Hz
        if L.get("speaker") == "oxi" and L["t0"] - 0.1 <= t < L["t1"] + 0.2:
            return ("shock" if (L["t0"] * 10) % 2 < 1 else "wave"), ("wow" if int(t * 7) % 2 else "grin")
    if key == "hook":
        return ("shock", "wow") if lt < 1.2 else ("idle", "happy")
    if key == "end":
        return ("wave", "grin")
    for i, L in enumerate(sc["lines"]):
        if L["t0"] <= t < L["t0"] + 1.0:
            return ("point", "think" if i % 2 else "happy")
    return ("float", "happy") if int(t / 6) % 2 else ("idle", "happy")

def draw_on(im, x, y, s, pose, face, t, flip=False, alpha=1.0):
    """draw Oxi centred at (x, y) on a PIL image; returns the (RGBA) image"""
    mode = im.mode
    if mode != "RGBA": im = im.convert("RGBA")
    size = int(BOX * s); ox, oy = int(x - size / 2), int(y - size / 2)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); c = cairo.Context(surf)
    M.draw(c, size / 2, size / 2 + 20 * s, s, pose, face, t, flip=flip)
    surf.flush()
    spr = Image.frombuffer("RGBa", (size, size), bytes(surf.get_data()), "raw", "BGRa", 0, 1).convert("RGBA")
    if alpha < 1: spr.putalpha(spr.getchannel("A").point(lambda a: int(a * alpha)))
    im.alpha_composite(spr, (max(0, ox), max(0, oy)), (max(0, -ox), max(0, -oy)))
    return im if mode == "RGBA" else im.convert(mode)

def oxi(im, V, t, x=880, y=1000, s=0.72, pose=None, face=None, flip=False, enter=0.4):
    ap, af = _auto(V, t)
    k = min(1.0, max(0.0, t / enter)) if enter else 1.0            # slide in at the start
    return draw_on(im, x + (1 - k) * 400, y, s, pose or ap, face or af, t, flip, alpha=1.0)
