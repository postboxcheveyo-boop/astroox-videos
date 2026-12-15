"""Oxi test clip: 1080x1920, 10 s, 30 fps. python oxi_test.py [still t1 t2 ...]"""
import sys, math, random, subprocess
import cairocffi as cairo
import mascot as M

W, H, FPS, DUR = 1080, 1920, 30, 10.0
rnd = random.Random(7)
STARS = [(rnd.random() * W, rnd.random() * H, 1 + 2.5 * rnd.random() ** 4, rnd.random() * 6) for _ in range(260)]

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)

def bg(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.05, 0.07, 0.17); g.add_color_stop_rgb(1, 0.02, 0.03, 0.10)
    c.set_source(g); c.paint()
    rg = cairo.RadialGradient(W * 0.75, H * 0.25, 0, W * 0.75, H * 0.25, 700)
    rg.add_color_stop_rgba(0, 0.25, 0.30, 0.75, 0.35); rg.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(rg); c.paint()
    for x, y, r, ph in STARS:
        a = 0.45 + 0.4 * math.sin(t * 2 + ph)
        c.arc(x, (y + t * 12 * r) % H, r, 0, 2 * math.pi); c.set_source_rgba(*M.CREAM, a); c.fill()

def text(c, s, y, size, col, alpha=1.0, scale=1.0):
    c.save(); c.select_font_face("Inter Display Black"); c.set_font_size(size)
    w = c.text_extents(s)[4]; c.translate(W / 2, y); c.scale(scale, scale)
    c.move_to(-w / 2, 0); c.text_path(s)
    c.set_source_rgba(*M.INK, alpha); c.set_line_width(14); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgba(*col, alpha); c.fill(); c.restore()

def bubble(c, s, x, y, alpha):
    if alpha <= 0: return
    c.save(); c.select_font_face("Inter Display ExtraBold"); c.set_font_size(58)
    w = c.text_extents(s)[4] + 80
    M._rr(c, x - w / 2, y - 70, w, 110, 36)
    c.move_to(x - 20, y + 38); c.line_to(x - 60, y + 90); c.line_to(x + 20, y + 38)
    c.set_source_rgba(*M.CREAM, alpha); c.fill()
    c.move_to(x - w / 2 + 40, y + 6); c.set_source_rgba(*M.NAVY, alpha); c.show_text(s); c.restore()

def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    bg(c, t)
    # 0-2 s: fly in floating; 2-4.5 wave; 4.5-7 wow; 7-10 point at a fact card
    if t < 2.0:
        k = ease(t / 2.0); x = -250 + (W / 2 + 250) * k; y = 1050 - 200 * math.sin(k * math.pi)
        M.draw(c, x, y, 1.6, "float", "happy", t)
    elif t < 4.5:
        M.draw(c, W / 2, 1050, 1.6, "wave", "grin", t)
        bubble(c, "Hallo! Ich bin Oxi", W / 2, 520, ease((t - 2.2) / 0.3))
    elif t < 7.0:
        pop = 1 + 0.12 * math.exp(-8 * (t - 4.5)) * math.sin((t - 4.5) * 30)
        M.draw(c, W / 2, 1050, 1.6 * pop, "shock", "wow", t)
        text(c, "WUSSTEST DU …", 520, 110, M.ORANGE, ease((t - 4.6) / 0.25), 0.8 + 0.2 * ease((t - 4.6) / 0.25))
    else:
        k = ease((t - 7.0) / 0.5)
        M.draw(c, W / 2 - 230 * k, 1150, 1.4, "point", "think", t)
        a = ease((t - 7.4) / 0.4)
        c.save(); c.translate(W * 0.68, 640)
        M._rr(c, -250, -170, 500, 340, 40); c.set_source_rgba(0.08, 0.11, 0.27, 0.92 * a); c.fill_preserve()
        c.set_source_rgba(*M.ORANGE, a); c.set_line_width(6); c.stroke()
        for i, (s_, sz, col) in enumerate((("1 Tag auf", 54, M.CREAM), ("der Venus", 54, M.CREAM), ("= 243 Erdtage", 60, M.ORANGE))):
            c.select_font_face("Inter Display Black"); c.set_font_size(sz); w = c.text_extents(s_)[4]
            c.move_to(-w / 2, -60 + i * 85); c.set_source_rgba(*col, a); c.show_text(s_)
        c.restore()
    # brand
    c.select_font_face("Inter Display Black"); c.set_font_size(52); w = c.text_extents("astroox")[4]
    c.move_to(W / 2 - w / 2, 1760); c.set_source_rgba(*M.CREAM, 0.85); c.show_text("astroox")
    return s

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "still":
        for a in sys.argv[2:]:
            frame(float(a)).write_to_png(f"/tmp/oxi_{a}.png")
        sys.exit()
    out = "/home/claude/fx/long/Oxi Test Clip.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
                          "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(bytes(frame(i / FPS).get_data()))
    p.stdin.close(); p.wait()
    import os; os.rename(out, "/home/claude/fx/long/Oxi Test Clip.mp4") if p.returncode == 0 else None
    print("rc", p.returncode)
