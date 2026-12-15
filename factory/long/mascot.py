"""astroox mascot «Oxi»: a small comic astronaut in astroox orange, drawn as vectors with cairo.
draw(c, x, y, s, pose, face, t) – c is a cairo Context, (x, y) the centre of the body, s the scale (1 = ~300 px tall).
poses: idle | wave | point | shock | float     faces: happy | wow | wink | think | grin
Kept dependency-free (only cairocffi) so the Shorts and long-video engines can both import it."""
import math
import cairocffi as cairo

NAVY = (11 / 255, 15 / 255, 38 / 255)
CREAM = (244 / 255, 233 / 255, 214 / 255)
ORANGE = (1.0, 138 / 255, 61 / 255)
ORANGE_D = (0.80, 0.40, 0.14)
WHITE = (0.97, 0.96, 0.93)
GREY = (0.70, 0.72, 0.78)
VISOR = (0.07, 0.10, 0.24)
GLOW = (0.55, 0.85, 1.0)
INK = (0.08, 0.07, 0.12)


def _rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def _fill_stroke(c, col, lw=6, a=1.0):
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


def _limb(c, pts, w, col):
    """thick rounded limb with outline"""
    for width, colr in ((w + 12, INK), (w, col)):
        c.move_to(*pts[0])
        if len(pts) == 3: c.curve_to(pts[0][0], pts[0][1], pts[1][0], pts[1][1], pts[2][0], pts[2][1])
        else: [c.line_to(*p) for p in pts[1:]]
        c.set_source_rgb(*colr); c.set_line_width(width); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def _glove(c, x, y, r=26):
    c.arc(x, y, r, 0, 2 * math.pi); _fill_stroke(c, WHITE)


def _boot(c, x, y):
    _rr(c, x - 34, y - 20, 68, 44, 18); _fill_stroke(c, WHITE)


def _face(c, face, t):
    """eyes/mouth glowing on the visor, visor centre at (0, -95)"""
    c.save(); c.translate(0, -100)
    blink = (t % 3.7) < 0.12
    c.set_source_rgb(*GLOW); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def eye(ex, kind):
        if blink and kind in ("dot", "big"): kind = "line"
        if kind == "dot": c.arc(ex, -6, 11, 0, 2 * math.pi); c.fill()
        elif kind == "big": c.arc(ex, -8, 17, 0, 2 * math.pi); c.fill(); c.set_source_rgb(*VISOR); c.arc(ex + 5, -13, 5, 0, 2 * math.pi); c.fill(); c.set_source_rgb(*GLOW)
        elif kind == "happy": c.arc(ex, 2, 13, math.pi * 1.1, math.pi * 1.9); c.stroke()
        elif kind == "line": c.move_to(ex - 11, -4); c.line_to(ex + 11, -4); c.stroke()
    if face == "happy": eye(-30, "dot"); eye(30, "dot"); c.arc(0, 18, 16, 0.15 * math.pi, 0.85 * math.pi); c.stroke()
    elif face == "grin": eye(-30, "happy"); eye(30, "happy"); c.arc(0, 14, 20, 0.1 * math.pi, 0.9 * math.pi); c.close_path(); c.fill()
    elif face == "wow": eye(-30, "big"); eye(30, "big"); c.arc(0, 30, 10, 0, 2 * math.pi); c.fill()
    elif face == "wink": eye(-30, "dot"); eye(30, "happy"); c.arc(0, 18, 16, 0.15 * math.pi, 0.85 * math.pi); c.stroke()
    elif face == "think": eye(-30, "dot"); eye(30, "dot"); c.move_to(-14, 26); c.line_to(16, 20); c.stroke()
    c.restore()


def draw(c, x, y, s=1.0, pose="idle", face="happy", t=0.0, flip=False):
    c.save(); c.translate(x, y + (math.sin(t * 2.2) * 8 if pose in ("idle", "float") else 0)); c.scale(-s if flip else s, s)
    if pose == "float": c.rotate(0.15 * math.sin(t * 1.3))
    if pose == "shock": c.translate(3 * math.sin(t * 40), 0)
    sw = math.sin(t * 6)

    # backpack + antenna with a little star
    _rr(c, -95, -40, 190, 150, 30); _fill_stroke(c, GREY)
    # legs
    lt = {"idle": (-8, 8), "float": (-30, 25), "shock": (-20, 20), "wave": (-8, 8), "point": (-8, 8)}[pose]
    _limb(c, [(-35, 95), (-40 + lt[0] / 2, 140), (-42 + lt[0], 175)], 46, ORANGE)
    _limb(c, [(35, 95), (40 + lt[1] / 2, 140), (42 + lt[1], 175)], 46, ORANGE)
    _boot(c, -44 + lt[0], 182); _boot(c, 44 + lt[1], 182)

    # body
    _rr(c, -80, -45, 160, 160, 55); _fill_stroke(c, ORANGE)
    _rr(c, -45, 0, 90, 60, 16); _fill_stroke(c, WHITE, 5)                      # chest panel
    c.select_font_face("Inter Display Black"); c.set_font_size(54)
    c.set_source_rgb(*ORANGE_D); c.move_to(-15, 48); c.show_text("a")         # astroox «a»
    c.arc(26, 14, 7, 0, 2 * math.pi); c.set_source_rgb(*GLOW); c.fill()       # status light
    c.move_to(-80, 75); c.line_to(80, 75); c.set_source_rgb(*ORANGE_D); c.set_line_width(5); c.stroke()  # belt line

    # arms by pose
    if pose == "wave":
        _limb(c, [(-70, -5), (-105, 40), (-110, 80)], 40, ORANGE); _glove(c, -110, 90)
        a = 0.35 * sw; hx, hy = 165 + 25 * math.sin(a), -95 + 15 * math.cos(a)
        _limb(c, [(70, -5), (140, -20), (hx, hy)], 40, ORANGE); _glove(c, hx, hy)
    elif pose == "point":
        _limb(c, [(-70, -5), (-100, 40), (-105, 80)], 40, ORANGE); _glove(c, -105, 90)
        _limb(c, [(70, -5), (130, -30), (175, -40)], 40, ORANGE); _glove(c, 182, -42)
        c.move_to(200, -48); c.line_to(232, -56); c.set_source_rgb(*INK); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.move_to(200, -48); c.line_to(232, -56); c.set_source_rgb(*WHITE); c.set_line_width(14); c.stroke()
    elif pose == "shock":
        _limb(c, [(-70, -5), (-140, -40), (-165, -105)], 40, ORANGE); _glove(c, -168, -115)
        _limb(c, [(70, -5), (140, -40), (165, -105)], 40, ORANGE); _glove(c, 168, -115)
    elif pose == "float":
        _limb(c, [(-70, -5), (-130, 10), (-160, -15)], 40, ORANGE); _glove(c, -165, -20)
        _limb(c, [(70, -5), (130, 25), (165, 5)], 40, ORANGE); _glove(c, 170, 0)
    else:  # idle
        _limb(c, [(-70, -5), (-100, 40), (-105, 80)], 40, ORANGE); _glove(c, -105, 90)
        _limb(c, [(70, -5), (100, 40), (105, 80)], 40, ORANGE); _glove(c, 105, 90)

    # helmet
    c.arc(0, -105, 105, 0, 2 * math.pi); _fill_stroke(c, WHITE, 7)
    _rr(c, -82, -170, 164, 128, 58); c.set_source_rgb(*VISOR); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.save(); _rr(c, -82, -170, 164, 128, 58); c.clip()
    g = cairo.LinearGradient(-80, -170, 40, -60); g.add_color_stop_rgba(0, 1, 1, 1, 0.28); g.add_color_stop_rgba(0.45, 1, 1, 1, 0.0)
    c.set_source(g); c.paint(); c.restore()
    c.arc(-48, -142, 10, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.75); c.fill()       # visor shine
    c.move_to(50, -198); c.line_to(80, -255); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.save(); c.translate(82, -262); c.rotate(t * 1.5)
    c.move_to(0, -16)
    for i in range(1, 10): a = i * math.pi / 5; r = 16 if i % 2 == 0 else 7; c.line_to(r * math.sin(a), -r * math.cos(a))
    c.close_path(); _fill_stroke(c, ORANGE, 4); c.restore()

    _face(c, face, t)
    for sx in (-1, 1):                                                                     # ear bolts
        c.arc(sx * 103, -105, 15, 0, 2 * math.pi); _fill_stroke(c, ORANGE, 5)
    c.restore()


if __name__ == "__main__":
    # character sheet
    W, H = 2400, 1500
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(*NAVY); c.paint()
    import random
    rnd = random.Random(3)
    for _ in range(300):
        c.arc(rnd.random() * W, rnd.random() * H, 1 + 2 * rnd.random() ** 4, 0, 2 * math.pi); c.set_source_rgba(*CREAM, 0.5 * rnd.random() + 0.2); c.fill()
    def txt(t_, x, y, size, col, face="Inter Display Black", center=True):
        c.select_font_face(face); c.set_font_size(size); w = c.text_extents(t_)[4]
        c.move_to(x - (w / 2 if center else 0), y); c.set_source_rgb(*col); c.show_text(t_)
    txt("OXI", 200, 150, 110, CREAM, center=False)
    txt("Das astroox-Maskottchen  ·  Character Sheet", 200, 215, 44, ORANGE, "Inter Display ExtraBold", center=False)
    poses = [("idle", "happy", "Normal"), ("wave", "grin", "Begrüssung"), ("point", "think", "Erklärt / zeigt"), ("shock", "wow", "Wow-Moment"), ("float", "wink", "Schwebt")]
    for i, (p, f, lab) in enumerate(poses):
        x = 300 + i * 450
        draw(c, x, 640, 1.0, p, f, t=0.4)
        txt(lab, x, 930, 40, CREAM, "Inter Display ExtraBold")
        txt(f"{p} · {f}", x, 980, 28, GREY, "Inter Display Medium")
    # faces row
    for i, f in enumerate(["happy", "grin", "wow", "wink", "think"]):
        x = 300 + i * 450
        c.save(); c.translate(x, 1230); c.scale(0.75, 0.75); c.translate(0, 105)
        c.arc(0, -105, 105, 0, 2 * math.pi); c.set_source_rgb(*WHITE); c.fill()
        _rr(c, -82, -170, 164, 128, 58); c.set_source_rgb(*VISOR); c.fill(); _face(c, f, 0.4); c.restore()
        txt(f, x, 1390, 30, GREY, "Inter Display Medium")
    # palette + rules
    for i, (col, name) in enumerate(((ORANGE, "Orange #FF8A3D"), (WHITE, "Weiss #F7F5ED"), (VISOR, "Visier #121A3D"), (GLOW, "Augen #8CD9FF"), (NAVY, "Hintergrund #0B0F26"))):
        c.rectangle(1150 + i * 240, 100, 56, 56); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*CREAM); c.set_line_width(2); c.stroke()
        txt(name.split(' ')[0], 1150 + i * 240 + 66, 125, 26, CREAM, "Inter Display ExtraBold", center=False); txt(name.split(' ')[1], 1150 + i * 240 + 66, 155, 22, GREY, "Inter Display Medium", center=False)
    s.write_to_png("/home/claude/fx/long/Oxi Character Sheet.png")
    print("ok")
