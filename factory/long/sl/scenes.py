"""Scenes for long video 1: Was passiert, wenn du in ein Schwarzes Loch fällst?"""
import math, sys
import numpy as np, cv2, cairocffi as cairo
sys.path.insert(0, "/home/claude/fx/long")
from engine import (W, H, Canvas, to_surface, clamp, lerp, eo, eio, back, GOLD, ORANGE, CREAM, RED, CYAN, WHITE, DIM, rgb)
import art
from art import astronaut, spaceship, clock, space_bg, bh_bg, gradient_bg

INK = (0.07, 0.05, 0.10)
def C(img): return Canvas(img)

def panel(cv, img, x0, y0, x1, y1, r=28, a=1.0, border=None):
    w, h = int(x1 - x0), int(y1 - y0)
    small = np.ascontiguousarray(cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA))
    s = cairo.ImageSurface.create_for_data(memoryview(small).cast("B"), cairo.FORMAT_ARGB32, w, h, w * 4)
    c = cv.c; c.save(); cv.rrect(x0, y0, x1, y1, r); c.clip()
    c.set_source_surface(s, x0, y0); c.paint_with_alpha(a); c.restore()
    if border: cv.rrect(x0, y0, x1, y1, r, stroke=border, lw=4, a=a)

def stamp(cv, s, x, y, k, col=RED, size=78, rot=-0.12):
    if k <= 0: return
    c = cv.c; c.save(); c.translate(x, y); c.rotate(rot); sc = 1.7 - 0.7 * eo(k); c.scale(sc, sc)
    tw = cv.tw(s, size); a = clamp(k * 2.5)
    cv.rrect(-tw / 2 - 34, -size * 0.85, tw / 2 + 34, size * 0.85, 22, stroke=col, lw=9, a=a)
    cv.text(s, 0, 0, size, "black", col, a, shadow=0.3); c.restore()

def rays_cache():
    """light rays past a black hole (M = 1), Newtonian analogue of the Schwarzschild photon orbit: a = -3 h^2 r / r^5"""
    if hasattr(rays_cache, "v"): return rays_cache.v
    out = []
    for b in [-11, -8, -6.3, -4.8, -3.6, -2.2, -0.8, 0.8, 2.2, 3.6, 4.8, 6.3, 8, 11]:
        p = np.array([-17.0, b]); v = np.array([1.0, 0.0]); h = abs(b); pts = [p.copy()]; cap = False
        for _ in range(6000):
            def acc(q): r = np.hypot(*q); return -3 * h * h * q / r ** 5
            dt = 0.01
            k1v = acc(p); k1p = v
            k2v = acc(p + dt / 2 * k1p); k2p = v + dt / 2 * k1v
            k3v = acc(p + dt / 2 * k2p); k3p = v + dt / 2 * k2v
            k4v = acc(p + dt * k3p); k4p = v + dt * k3v
            p = p + dt / 6 * (k1p + 2 * k2p + 2 * k3p + k4p); v = v + dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            if len(pts) == 0 or np.hypot(*(p - pts[-1])) > 0.08: pts.append(p.copy())
            if np.hypot(*p) < 2.02: cap = True; break
            if abs(p[0]) > 19 or abs(p[1]) > 12.5: break
        out.append((b, np.array(pts), cap))
    rays_cache.v = out; return out

def kepler(e, Mmean):
    E = Mmean
    for _ in range(8): E = E - (E - e * math.sin(E) - Mmean) / (1 - e * math.cos(E))
    return math.cos(E) - e, math.sqrt(1 - e * e) * math.sin(E)

def particles(seed, n):
    r = np.random.default_rng(seed); return r.random((n, 6))

# ====================================================================== intro
def sc_hook(S, tl):
    z = lerp(1.0, 1.22, eio(S.lt / (S.dur + 3)))
    img = bh_bg("far", S.t, zoom=z, cy=0.5); cv = C(img)
    ax = 470 - 30 * eio(S.lt / S.dur); ay = 640 + 12 * math.sin(S.t * 0.6)
    astronaut(cv, ax, ay, 0.42, rot=-0.35 + 0.08 * math.sin(S.t * 0.35), wave=0.0, a=eo((S.lt - 0.6) / 1.5))
    cv.fade((0, 0, 0), 1 - eo(S.lt / 2.2))
    cv.done(); return img

def two_panels(S, tl, left_lab, right_lab, kl, kr, title=None, kt=0):
    img = space_bg(S.t, 0, dim=0.6); cv = C(img)
    b1 = bh_bg("near", S.t, exposure=1.1); b2 = bh_bg("far", S.t, zoom=1.6, exposure=1.1)
    y0, y1 = 210, 770
    for k, (x0, x1, b) in enumerate(((110, 930, b1), (990, 1810, b2))):
        kk = eo((S.lt - 0.2 - 0.25 * k) / 0.7)
        if kk <= 0: continue
        panel(cv, b, x0, y0 + (1 - kk) * 40, x1, y1 + (1 - kk) * 40, 30, kk, border=(1, 1, 1, 0.25))
    if S.lt > 0.3:
        st = eio((S.lt - 0.8) / 4.0)
        astronaut(cv, 520, 470, 0.5, rot=0.05, sx=lerp(1, 0.45, st), sy=lerp(1, 2.6, st), a=eo((S.lt - 0.4) / 0.6), )
        astronaut(cv, 1400, 480 + 8 * math.sin(S.t), 0.5, rot=-0.15, a=eo((S.lt - 0.6) / 0.6), wave=0.5 + 0.5 * math.sin(S.t * 2))
    cv.pill(520, 840, left_lab, 44, RED, WHITE, a=kl, scale=back(kl) if kl < 1 else 1)
    cv.pill(1400, 840, right_lab, 44, GOLD, INK, a=kr, scale=back(kr) if kr < 1 else 1)
    if title: cv.text(title, W / 2, 130, 56, "black", CREAM, kt, track=4)
    cv.done(); return img

def sc_teaser1(S, tl):
    return two_panels(S, tl, "ZERREISST DICH", "SPÜRST DU KAUM", S.k(S.w(1, "Einer"), 0.4), S.k(S.w(1, "anderen"), 0.4), "ZWEI STÜRZE", S.k(S.w(0, "zwei"), 0.5))

def sc_teaser2(S, tl):
    img = bh_bg("near", S.t, zoom=lerp(1.05, 1.12, S.lt / S.dur), exposure=1.15); cv = C(img)
    spaceship(cv, 300, 250, 0.55, a=eo(S.lt / 0.8), t=S.t)
    fr = eio(S.lt / 3.0)
    astronaut(cv, lerp(1250, 1170, fr), lerp(560, 600, fr), 0.3, rot=0.6, a=1 - 0.6 * fr, tint=(1, 0.25, 0.2), tint_k=fr, wave=0.3)
    cv.line([(380, 270), (1160, 590)], CYAN, 3, 0.5 * eo((S.lt - 0.8) / 0.6), dash=[14, 12])
    cv.pill(W / 2, 140, "WARUM KOMMST DU NIE AN?", 44, CYAN, INK, a=S.k(S.w(0, "Freunde"), 0.4))
    cv.done(); return img

def sc_teaser3(S, tl):
    img = bh_bg("far", S.t, zoom=1.35, exposure=0.95); cv = C(img)
    k = S.k(S.w(0, "Frage"), 0.6)
    cv.glow(W / 2, 520, 260, GOLD, 0.25 * k)
    cv.text("?", W / 2, 520, 300, "black", GOLD, k, scale=lerp(1.3, 1.0, k) * (1 + 0.03 * math.sin(S.t * 3)))
    cv.text("DAS GRÖSSTE RÄTSEL", W / 2, 150, 46, "black", CREAM, S.k(S.w(0, "Physik"), 0.5), track=6)
    cv.done(); return img

def sc_title(S, tl):
    img = bh_bg("far", S.t, zoom=lerp(1.6, 1.45, eo(S.lt / S.dur)), exposure=0.75); cv = C(img)
    cv.fade((0, 0, 0), 0.25)
    k1, k2, k3 = S.k(0.15, 0.7), S.k(0.45, 0.7), S.k(1.1, 0.6)
    cv.text("WAS PASSIERT, WENN DU", W / 2, 420 + 30 * (1 - k1), 86, "black", WHITE, k1, track=2)
    cv.text("IN EIN SCHWARZES LOCH FÄLLST?", W / 2, 530 + 30 * (1 - k2), 96, "black", GOLD, k2, track=2)
    cv.line([(W / 2 - 330 * k3, 620), (W / 2 + 330 * k3, 620)], CREAM, 3, 0.7 * k3)
    cv.text("astroox", W / 2, 680, 40, "xb", CREAM, k3 * 0.9, track=8)
    cv.fade((0, 0, 0), eio((S.lt - S.dur + 0.5) / 0.5))
    cv.done(); return img

def sc_card(S, tl):
    k = S.d["chapter"]
    img = space_bg(S.t, k % 4, drift=(30, 6), dim=0.75); cv = C(img)
    cv.fade((0, 0, 0), 0.35 + 0.65 * (1 - eo(S.lt / 0.5)))
    k1, k2, k3 = S.k(0.2, 0.6), S.k(0.4, 0.7), S.k(0.5, 1.0)
    sc = lerp(1.0, 1.04, S.lt / S.dur)
    cv.text(f"KAPITEL {k}", W / 2, 440, 38, "black", GOLD, k1, track=10, scale=sc)
    cv.text(S.d["title"], W / 2, 540, 96, "black", WHITE, k2, scale=sc * lerp(0.96, 1, k2))
    cv.line([(W / 2 - 280 * k3, 620), (W / 2 + 280 * k3, 620)], GOLD, 3, 0.8 * k3)
    cv.fade((0, 0, 0), eio((S.lt - S.dur + 0.45) / 0.45))
    cv.done(); return img

# ====================================================================== chapter 1
def sc_stern(S, tl):
    img = space_bg(S.t, 1, dim=0.8); cv = C(img)
    g = art.giant_s()
    t_die = S.w(1, "stirbt"); t_col = S.w(2, "Kern"); t_small = S.w(2, "Kleiner")
    swell = 1 + 0.08 * eio((S.lt - t_die + 0.8) / 1.2) + 0.015 * math.sin(S.t * 5)
    col = eio((S.lt - t_col) / (t_small - t_col + 1.6))     # collapse progress
    sc = 0.82 * swell * lerp(1, 0.015, col ** 0.6)
    if col > 0:   # outer layers blown away
        cv.glow(W / 2, 500, 380 + 1200 * eo(col), (1, 0.45, 0.15), 0.5 * (1 - col))
        cv.circle(W / 2, 500, 380 + 900 * eo(col), stroke=(1, 0.75, 0.4), lw=30 * (1 - col) + 2, a=0.5 * (1 - col))
    cv.image(g, W / 2, 500, sc, a=1 - 0.7 * clamp((col - 0.85) / 0.15))
    if col > 0.85:
        kk = clamp((col - 0.85) / 0.15)
        cv.glow(W / 2, 500, 120, (1, 0.8, 0.5), 0.6 * kk); cv.circle(W / 2, 500, 26 * kk, fill=(0, 0, 0))
        cv.circle(W / 2, 500, 26 * kk + 2, stroke=(1, 0.8, 0.5), lw=3, a=kk)
    # compression arrows for "viel Masse auf winzigem Raum"
    ka = S.kio(S.w(0, "Masse") - 0.2, S.l1(0) + 0.3)
    for i in range(12):
        an = i / 12 * 2 * math.pi + 0.13; r0, r1 = 560, 470 - 30 * math.sin(S.t * 4)
        cv.arrow(W / 2 + r0 * math.cos(an), 500 + r0 * math.sin(an), W / 2 + r1 * math.cos(an), 500 + r1 * math.sin(an), CREAM, 7, 26, ka * 0.9)
    cv.pill(W / 2, 110, "SEHR VIEL MASSE · WINZIGER RAUM", 40, GOLD, INK, a=ka)
    cv.pill(W / 2, 110, "EIN RIESENSTERN STIRBT", 40, ORANGE, INK, a=S.kio(S.w(1, "riesiger"), S.l0(2) - 0.1, 0.35))
    cv.pill(W / 2, 110, "DER KERN STÜRZT ZUSAMMEN", 40, RED, WHITE, a=S.k(S.w(2, "Kern"), 0.35))
    cv.done(); return img

def sc_horizont(S, tl):
    img = space_bg(S.t, 2, dim=0.55); cv = C(img)
    cx, cy, sc = W / 2, 470, 52.0
    for b, pts, cap in rays_cache():
        P = [(cx + x * sc, cy + y * sc) for x, y in pts]
        delay = 0.25 + abs(b) * 0.07
        prog = clamp((S.lt - delay) / 2.6)
        n = max(2, int(len(P) * prog))
        hl = S.k(S.w(1, "Licht"), 0.5) if cap else 0
        col = tuple(lerp(a, b_, 0.0) for a, b_ in zip(CYAN, CYAN)) if not cap else (1, 0.55 + 0.2 * (1 - hl), 0.25)
        cv.line(P[:n], col, 4 + 3 * hl, 0.85)
        if cap and hl > 0: cv.line(P[:n], RED, 14, 0.25 * hl)
        if 0 < prog < 1 and len(P) >= n: cv.circle(*P[n - 1], 7, fill=WHITE, a=0.9)
    cv.glow(cx, cy, 2.6 * sc * 2, (1, 0.6, 0.3), 0.18)
    cv.circle(cx, cy, 2 * sc, fill=(0, 0, 0))
    kh = S.k(S.w(2, "Ereignishorizont"), 0.5)
    cv.circle(cx, cy, 2 * sc + 3, stroke=GOLD, lw=4 + 3 * math.sin(S.t * 5) * kh, a=0.4 + 0.6 * kh, dash=[12, 9])
    if kh > 0:
        cv.line([(cx + 2 * sc * 0.72, cy - 2 * sc * 0.72), (cx + 260, cy - 250), (cx + 300, cy - 250)], GOLD, 3, kh)
        cv.text("EREIGNISHORIZONT", cx + 315, cy - 250, 40, "black", GOLD, kh, anchor="l")
    cv.pill(W / 2, 120, "NICHT EINMAL LICHT", 44, RED, WHITE, a=S.kio(S.w(1, "Licht") - 0.1, S.l0(2) - 0.2, 0.3))
    kw = S.kio(S.w(3, "keine"), S.l0(4) - 0.1, 0.3)
    cv.pill(W / 2 - 230, 120, "KEINE WAND", 40, WHITE, INK, a=kw); cv.pill(W / 2 + 230, 120, "KEINE OBERFLÄCHE", 40, WHITE, INK, a=S.kio(S.w(3, "Oberfl") , S.l0(4) - 0.1, 0.3))
    stamp(cv, "KEIN ZURÜCK", W / 2, 120, S.k(S.w(4, "Punkt"), 0.4), RED, 60)
    cv.done(); return img

def sc_dichte(S, tl):
    img = space_bg(S.t, 3, dim=0.7); cv = C(img)
    e = art.earth_s()
    t_sh = S.w(1, "klein"); sh = eio((S.lt - t_sh + 0.6) / 1.6)
    part2 = S.k(S.l0(2) - 0.3, 0.6)
    a1 = 1 - part2
    if a1 > 0.01:
        cv.image(e, 620, 500, lerp(0.85, 0.02, sh), a=a1)
        if sh > 0.5:
            km = clamp((sh - 0.5) * 2)
            # glass marble
            g = cairo.RadialGradient(1300 - 30, 470, 10, 1300, 500, 120)
            g.add_color_stop_rgba(0, 0.8, 0.95, 1, 0.95 * km * a1); g.add_color_stop_rgba(0.6, 0.2, 0.5, 0.9, 0.85 * km * a1); g.add_color_stop_rgba(1, 0.05, 0.15, 0.4, 0.9 * km * a1)
            cv.c.set_source(g); cv.c.arc(1300, 500, 120, 0, 2 * math.pi); cv.c.fill()
            cv.line([(1250, 440), (1280, 425)], WHITE, 8, 0.7 * km * a1)
            cv.text("Ø ≈ 1,8 cm", 1300, 690, 54, "black", CREAM, km * a1)
            cv.text("ERDE ALS SCHWARZES LOCH", 1300, 760, 32, "xb", DIM, km * a1, track=2)
        cv.pill(W / 2, 120, "WIE STARK ZUSAMMENPRESSEN?", 42, GOLD, INK, a=S.kio(0.2, S.l0(1), 0.3) * a1)
    if part2 > 0:
        cv.c.save(); cv.c.translate(0, (1 - part2) * 40)
        k1 = S.k(S.w(2, "11"), 0.8); k2 = S.k(S.w(3, "schneller"), 1.2)
        cv.text("FLUCHTGESCHWINDIGKEIT", 200, 300, 42, "black", CREAM, part2, anchor="l", track=3)
        cv.text("ERDE", 200, 420, 38, "xb", DIM, part2, anchor="l")
        cv.rrect(200, 450, 200 + 60 * k1, 500, 14, fill=CYAN, a=part2)
        cv.text("11 km/s", 280 + 60 * k1, 476, 40, "black", CYAN, k1 * part2, anchor="l")
        cv.text("EREIGNISHORIZONT", 200, 600, 38, "xb", DIM, part2 * S.k(S.l0(3) - 0.2, 0.5), anchor="l")
        cv.rrect(200, 630, 200 + 1520 * k2, 680, 14, fill=RED, a=part2 * S.k(S.l0(3) - 0.2, 0.5))
        cv.line([(1560, 600), (1560, 720)], WHITE, 4, part2 * k2, dash=[10, 8])
        cv.text("LICHT: 299'792 km/s", 1560, 750, 34, "xb", WHITE, part2 * k2)
        stamp(cv, "UNMÖGLICH", 1400, 880, S.k(S.w(3, "geht"), 0.4), RED, 64)
        cv.c.restore()
    cv.done(); return img

def sc_linse(S, tl):
    img = bh_bg("far", S.t, zoom=lerp(1.0, 1.06, S.lt / S.dur)); cv = C(img)
    k1 = S.kio(S.w(1, "Sterne"), S.l0(2) - 0.1, 0.4)
    cv.circle(W / 2, 545, 470, stroke=CYAN, lw=4, a=0.8 * k1, dash=[16, 12])
    cv.pill(W / 2, 110, "UMGELENKTES STERNENLICHT", 38, CYAN, INK, a=k1)
    k2 = S.k(S.w(2, "Bogen"), 0.5) * (1 - S.k(S.l1(3) + 0.2, 0.4))
    cv.arrow(1500, 130, 1170, 200, GOLD, 7, 28, k2); cv.text("ÜBER DEM LOCH: DIE RÜCKSEITE", 1520, 120, 34, "black", GOLD, k2, anchor="l" if False else "c")
    k3 = S.k(S.w(3, "Umweg"), 0.6)
    if k3 > 0:   # side-view inset: a ray from the back of the disk bent over the hole to the eye
        x0, y0, x1, y1 = 1300, 640, 1840, 940
        cv.rrect(x0, y0, x1, y1, 24, fill=(0.03, 0.03, 0.07), a=0.88 * k3, stroke=(1, 1, 1, 0.3))
        bx, by = 1640, 800
        cv.line([(bx - 150, by), (bx + 150, by)], ORANGE, 10, k3)
        cv.circle(bx, by, 40, fill=(0, 0, 0), a=k3, stroke=(1, 0.7, 0.4), lw=2)
        pts = [(bx + 110, by - 4)] + [(bx + 70 * math.cos(a_), by - 30 - 60 * math.sin(a_)) for a_ in np.linspace(0.2, 2.6, 20)] + [(1370, 760)]
        n = int(len(pts) * clamp((S.lt - S.w(3, "Umweg")) / 1.2))
        cv.line(pts[:max(2, n)], GOLD, 4, k3, dash=[10, 7])
        cv.circle(1360, 762, 14, fill=WHITE, a=k3); cv.circle(1360, 762, 6, fill=INK, a=k3)
        cv.text("SEITENANSICHT", x0 + 24, y0 + 36, 26, "xb", DIM, k3, anchor="l", track=2)
    cv.done(); return img

def sc_mythos(S, tl):
    img = space_bg(S.t, 0, dim=0.8); cv = C(img)
    cx, cy, R, ry = W / 2, 520, 560, 0.36
    t_bh = S.w(1, "Sonne"); bh = eio((S.lt - t_bh) / 1.4)
    dark = S.k(S.l0(3), 1.4)
    cv.c.save(); cv.c.translate(cx, cy); cv.c.scale(1, ry); cv.circle(0, 0, R, stroke=(1, 1, 1), lw=3 / ry * 0.6, a=0.35, dash=[10, 10]); cv.c.restore()
    ang = S.t * 0.32 + 1.0
    ex, ey = cx + R * math.cos(ang), cy + R * ry * math.sin(ang)
    front = math.sin(ang) > 0
    def sun():
        if bh < 1: cv.image(art.sun_s(), cx, cy, 0.42 * (1 - bh) + 0.01, a=1 - bh * 0.6)
        if bh > 0.3:
            kk = clamp((bh - 0.3) / 0.7)
            cv.glow(cx, cy, 70, (1, 0.6, 0.3), 0.4 * kk); cv.circle(cx, cy, 9 * kk, fill=(0, 0, 0), stroke=(1, 0.8, 0.5), lw=2, a=kk)
    if not front: cv.image(art.earth_s(), ex, ey, 0.09)
    sun()
    if front: cv.image(art.earth_s(), ex, ey, 0.11)
    k6 = S.kio(S.w(1, "6"), S.l1(1) + 1.2, 0.4)
    cv.line([(cx + 20, cy - 20), (cx + 140, cy - 140)], GOLD, 3, k6); cv.text("Ø ≈ 6 km", cx + 150, cy - 150, 46, "black", GOLD, k6, anchor="l")
    k_orbit = S.kio(S.w(2, "weiter"), S.l1(2) + 0.6, 0.4)
    cv.pill(W / 2, 960 - 120, "DIE ERDE KREIST WEITER", 40, CYAN, INK, a=k_orbit)
    m = S.kio(0.2, S.l0(1) + 0.4, 0.3)
    cv.pill(W / 2, 120, "MYTHOS: «SAUGT ALLES EIN»", 44, WHITE, INK, a=m)
    if m > 0.5: cv.line([(W / 2 - 330, 120), (W / 2 + 330, 120)], RED, 8, clamp((S.lt - S.w(0, "saugen")) / 0.4) * m)
    cv.fade((0.01, 0.02, 0.06), 0.55 * dark)
    cv.pill(W / 2, 120, "DUNKEL UND EISKALT", 44, (0.75, 0.88, 1.0), INK, a=S.k(S.w(3, "kalt") - 0.2, 0.4))
    cv.done(); return img

def sc_eht(S, tl):
    img = gradient_bg((0.01, 0.01, 0.03), (0.04, 0.03, 0.06)); cv = C(img)
    flash = S.kio(0.05, 0.25, 0.08)
    k1, k2 = S.k(S.w(1, "2019") - 0.1, 0.6), S.k(S.w(2, "2022") - 0.1, 0.6)
    zoom = 0.0
    for x, s_, k, lab, yr in ((620, art.m87_s(), k1, "M87*", "2019"), (1300, art.sgra_s(), k2, "SAGITTARIUS A*", "2022")):
        if k <= 0: continue
        sc = 0.9 * (1 + (6 * zoom ** 2 if x == 1300 else 0))
        xx = lerp(x, W / 2, zoom) if x == 1300 else x
        cv.image(s_, xx, 470, sc, a=k * (1 - (zoom if x == 620 else 0)))
        cv.text(lab, x, 760, 46, "black", CREAM, k * (1 - zoom)); cv.text(yr, x, 815, 36, "xb", GOLD, k * (1 - zoom))
    cv.text("Illustration nach den Aufnahmen des Event Horizon Telescope", W / 2, 875, 26, "med", DIM, max(k1, k2) * (1 - zoom) * 0.9)
    cv.pill(W / 2, 110, "FOTOGRAFIERT!", 44, GOLD, INK, a=S.kio(S.w(0, "fotografiert") - 0.2, S.l1(2) + 0.6, 0.3))
    cv.fade((1, 1, 1), flash * 0.7)
    cv.done(); return img

def sc_arten(S, tl):
    img = space_bg(S.t, 2, dim=0.5); cv = C(img)
    zin = eio((S.lt - S.w(5, "Jetzt")) / 1.8)
    z = lerp(0.95, 1.05, S.lt / S.dur) * lerp(1, 9, zin ** 2)
    cv.c.save(); cv.c.translate(W / 2, 540); cv.c.scale(z, z * 0.62); cv.c.rotate(S.t * 0.02)
    cv.c.set_source_surface(art.galaxy_s(), -800, -800); cv.c.paint_with_alpha(S.k(0, 0.8)); cv.c.restore()
    t1 = S.w(1, "100") - 0.3; nshow = int(160 * clamp((S.lt - t1) / 2.0))
    for i, p in enumerate(particles(5, 160)[:nshow]):
        rr = 0.12 + 0.75 * p[0] ** 0.8; an = p[1] * 2 * math.pi + S.t * 0.02
        x, y = W / 2 + rr * 800 * z * math.cos(an), 540 + rr * 800 * z * 0.62 * math.sin(an)
        cv.circle(x, y, 6, fill=(0, 0, 0), stroke=(1, 0.6, 0.3), lw=2, a=(1 - zin))
    k1 = S.kio(t1, S.l0(3) - 0.1, 0.3)
    if k1 > 0:
        n = int(100_000_000 * eo((S.lt - t1) / 1.8))
        cv.pill(W / 2, 110, f"≈ {n:,}".replace(",", "'"), 50, GOLD, INK, a=k1)
    k3 = S.k(S.w(3, "Riese") - 0.3, 0.5) * (1 - zin)
    cv.glow(W / 2, 540, 90, GOLD, 0.5 * k3); cv.circle(W / 2, 540, 26, fill=(0, 0, 0), stroke=GOLD, lw=4, a=k3)
    cv.pill(W / 2, 110, "IM ZENTRUM: EIN RIESE", 44, GOLD, INK, a=S.kio(S.w(3, "Zentrum") - 0.2, S.l0(4), 0.3))
    k4 = S.kio(S.w(4, "beiden") - 0.2, S.l0(5), 0.3)
    cv.pill(W / 2 - 220, 110, "KLEIN", 46, RED, WHITE, a=k4); cv.pill(W / 2 + 220, 110, "RIESIG", 46, GOLD, INK, a=k4)
    cv.fade((0, 0, 0), eio((S.lt - S.dur + 0.6) / 0.6))
    cv.done(); return img

# ====================================================================== chapter 2: small hole
def sc_klein(S, tl):
    img = bh_bg("wide", S.t, zoom=lerp(1.0, 1.08, S.lt / S.dur)); cv = C(img)
    cv.rrect(70, 250, 760, 760, 30, fill=(0.02, 0.02, 0.05), a=0.6 * S.k(0.3, 0.6))
    k1, k2, k3 = S.k(S.w(1, "zehnmal"), 0.5), S.k(S.w(2, "60"), 0.5), S.k(S.w(3, "Bodensee"), 0.5)
    cv.text("DAS KLEINE LOCH", 415, 320, 44, "black", WHITE, S.k(0.3, 0.6), track=3)
    cv.text("MASSE", 130, 420, 30, "xb", DIM, k1, anchor="l"); cv.text("10 × SONNE", 130, 470, 54, "black", GOLD, k1, anchor="l")
    cv.text("DURCHMESSER", 130, 560, 30, "xb", DIM, k2, anchor="l"); cv.text("≈ 60 km", 130, 610, 54, "black", GOLD, k2, anchor="l")
    if k3 > 0:
        cv.c.save(); cv.c.translate(560, 590); cv.c.rotate(-0.12); cv.c.scale(1, 0.38)
        cv.circle(0, 0, 120 * k3, fill=(0.25, 0.55, 0.95), a=0.9 * k3); cv.c.restore()
        cv.text("≈ Bodensee (63 km)", 130, 700, 34, "xb", CYAN, k3, anchor="l")
    cv.done(); return img

def falling_scene(S, tl, stretch, squeeze_arrows=0.0, arrows=0.0, pills=()):
    img = gradient_bg((0.0, 0.0, 0.02), (0.10, 0.03, 0.02)); cv = C(img)
    st = space_bg(S.t, 3, drift=(0, -60), dim=0.6)
    cv2.addWeighted(img, 0.0, st, 1.0, 0, dst=img); cv = C(img)
    cx, cy, R = W / 2, 1650, 900
    cv.glow(cx, cy, R + 260, (1, 0.45, 0.15), 0.55)
    cv.circle(cx, cy, R + 14, fill=(1, 0.75, 0.4), a=0.8)
    cv.circle(cx, cy, R, fill=(0, 0, 0))
    ay = 400 + 25 * math.sin(S.t * 0.8)
    sy = lerp(1, 2.5, stretch); sx = lerp(1, 0.45, stretch)
    if stretch > 0.05: cv.glow(cx, ay + 30 * (sy - 1), 260 * sy ** 0.6, RED, 0.35 * stretch)
    astronaut(cv, cx, ay + 30 * (sy - 1), 0.62, sx=sx, sy=sy, wave=0.1)
    if arrows > 0:
        top, bot = ay + 30 * (sy - 1) - 110 * 0.62 * sy - 50, ay + 30 * (sy - 1) + 120 * 0.62 * sy
        cv.arrow(cx + 230, top - 10, cx + 230, top + 60, GOLD, 9, 28, arrows)
        cv.arrow(cx + 230, bot - 40, cx + 230, bot + 140, RED, 14, 40, arrows)
        cv.text("KOPF", cx + 280, top + 20, 36, "black", GOLD, arrows, anchor="l")
        cv.text("FÜSSE", cx + 280, bot + 50, 36, "black", RED, arrows, anchor="l")
    if squeeze_arrows > 0:
        for sg in (-1, 1): cv.arrow(cx + sg * 300, ay + 30 * (sy - 1), cx + sg * 110, ay + 30 * (sy - 1), CYAN, 10, 30, squeeze_arrows)
    for txt, k, col, fg in pills: cv.pill(W / 2, 110, txt, 42, col, fg, a=k)
    return img, cv

def sc_fall1(S, tl):
    arrows = S.k(S.w(2, "Füsse"), 0.5)
    st = 0.18 * eio((S.lt - S.l0(5)) / 3)
    img, cv = falling_scene(S, tl, st, 0, arrows,
                            pills=[("FÜSSE ZUERST", S.kio(0.3, S.l0(1), 0.3), GOLD, INK),
                                   ("AUF DER ERDE: EGAL", S.kio(S.w(3, "Erde"), S.l0(4), 0.3), CYAN, INK),
                                   ("FÜSSE: VIEL STÄRKER GEZOGEN", S.kio(S.w(4, "Füsse"), S.l0(5), 0.3), RED, WHITE),
                                   ("1000 KM VOR DEM HORIZONT", S.kio(S.w(5, "1000") - 0.1, S.w(5, "hunderte"), 0.3), WHITE, INK),
                                   ("HUNDERTE MALE DIE ERDANZIEHUNG", S.k(S.w(5, "hunderte"), 0.4), RED, WHITE)])
    cv.done(); return img

def sc_spaghetti(S, tl):
    t_end = S.l0(7)
    st = clamp(0.18 + 0.82 * eio((S.lt + 0.2) / (S.l1(2) + 0.5)))
    calm = S.k(t_end - 0.2, 1.2)
    stretch = lerp(st, 0.0, calm)
    pills = [("SPAGHETTIFIZIERUNG", S.kio(S.w(3, "Spaghetti") - 0.15, S.l0(4), 0.3), GOLD, INK),
             ("LANGE VOR DEM HORIZONT", S.kio(S.w(4, "lange"), S.l0(5), 0.3), WHITE, INK),
             ("BRUCHTEIL EINER SEKUNDE", S.kio(S.w(5, "Bruchteil"), S.l0(6), 0.3), CYAN, INK)]
    img, cv = falling_scene(S, tl, stretch, S.kio(S.w(1, "Seiten"), S.l0(3), 0.3), S.kio(0.0, S.l0(2), 0.3) * (1 - calm), pills)
    k_nu = S.kio(S.w(2, "Nudel"), S.l0(3), 0.3)
    if k_nu > 0:   # a single wavy noodle next to the astronaut
        pts = [(1340 + 26 * math.sin(i * 0.5 + S.t * 3), 250 + i * 18) for i in range(40)]
        cv.line(pts, (1.0, 0.85, 0.45), 22, k_nu); cv.text("NUDEL", 1340, 220, 40, "black", GOLD, k_nu)
    stamp(cv, "NIE HEIL", 1450, 560, S.kio(S.w(6, "nie"), t_end - 0.3, 0.3) and S.k(S.w(6, "nie"), 0.4) * (1 - S.k(t_end - 0.3, 0.3)), RED, 70)
    if calm > 0:
        cv.fade((0.02, 0.05, 0.12), 0.45 * calm)
        cv.text("?", 1450, 520, 240, "black", GOLD, S.k(S.w(7, "überraschend") - 0.3, 0.5))
        cv.pill(W / 2, 110, "ES GIBT EINEN WEG …", 42, GOLD, INK, a=S.k(S.w(7, "Weg"), 0.4))
    cv.done(); return img

# ====================================================================== chapter 3: the giant
def sc_galaxie(S, tl):
    img = space_bg(S.t, 2, dim=0.5); cv = C(img)
    z = lerp(0.62, 1.0, eio(S.lt / (S.l1(1) + 1))) * lerp(1, 2.2, eio((S.lt - S.l0(3)) / 4))
    rot = S.t * 0.025
    cv.c.save(); cv.c.translate(W / 2, 520); cv.c.scale(z, z * 0.52); cv.c.rotate(rot)
    g = art.galaxy_s(); cv.c.set_source_surface(g, -800, -800); cv.c.paint(); cv.c.restore()
    k1 = S.k(S.w(1, "Sagittarius"), 0.5)
    cv.circle(W / 2, 520, 22, stroke=GOLD, lw=4, a=k1); cv.glow(W / 2, 520, 50, GOLD, 0.3 * k1)
    cv.text("SAGITTARIUS A*", W / 2, 455, 46, "black", GOLD, k1)
    k2 = S.kio(S.w(2, "27"), S.l0(3) + 0.3, 0.4)
    ang = rot + 2.3; sx_, sy_ = W / 2 + 0.55 * 800 * z * math.cos(ang), 520 + 0.55 * 800 * z * 0.52 * math.sin(ang)
    if k2 > 0:
        cv.line([(sx_, sy_), (W / 2, 520)], CYAN, 4, k2, dash=[12, 9]); cv.circle(sx_, sy_, 10, fill=CYAN, a=k2)
        cv.text("WIR", sx_, sy_ + 40, 34, "black", CYAN, k2); cv.text("27'000 LICHTJAHRE", (sx_ + W / 2) / 2, (sy_ + 520) / 2 - 40, 40, "black", WHITE, k2)
    k3 = S.k(S.w(3, "4"), 0.4)
    if k3 > 0:
        n = int(4_000_000 * eo((S.lt - S.w(3, "4")) / 1.6))
        cv.pill(W / 2, 120, f"{n:,} × SONNE".replace(",", "'"), 48, GOLD, INK, a=k3)
    cv.done(); return img

def sc_s2(S, tl):
    img = gradient_bg((0.0, 0.0, 0.03), (0.03, 0.02, 0.07)); cv = C(img)
    st = space_bg(S.t, 1, dim=0.4); cv2.addWeighted(img, 0.0, st, 1.0, 0, dst=img); cv = C(img)
    cx, cy = W / 2, 520
    ks = S.k(S.l0(1) - 0.2, 0.8)
    orbits = [(330, 0.88, 0.3, "S2"), (250, 0.55, 1.6, ""), (400, 0.7, 2.6, ""), (200, 0.75, 4.0, ""), (300, 0.4, 5.1, ""), (420, 0.83, 0.9, "")]
    for k, (a_, e, om, nm) in enumerate(orbits):
        hl = nm == "S2"; kk = ks * (S.k(S.w(2, "Einer"), 0.5) if hl else 1)
        b_ = a_ * math.sqrt(1 - e * e)
        cv.c.save(); cv.c.translate(cx, cy); cv.c.rotate(om); cv.c.translate(-a_ * e, 0); cv.c.scale(1, b_ / a_)
        cv.circle(0, 0, a_, stroke=GOLD if hl else (0.6, 0.7, 1.0), lw=(4 if hl else 2) / (b_ / a_) ** 0.5, a=(0.9 if hl else 0.35) * ks)
        cv.c.restore()
        Mm = S.t * (0.9 if hl else 0.5 + 0.13 * k) + k
        x, y = kepler(e, Mm)
        px, py = x * a_, y * b_
        X, Y = cx + px * math.cos(om) - py * math.sin(om), cy + px * math.sin(om) + py * math.cos(om)
        cv.glow(X, Y, 30, (0.8, 0.9, 1) if not hl else GOLD, 0.6 * ks); cv.circle(X, Y, 7 if not hl else 10, fill=WHITE, a=ks)
        if hl and kk > 0: cv.text("S2 · 16 JAHRE", X + 30, Y - 30, 36, "black", GOLD, kk, anchor="l")
    cv.line([(cx - 16, cy), (cx + 16, cy)], WHITE, 3, 0.8); cv.line([(cx, cy - 16), (cx, cy + 16)], WHITE, 3, 0.8)
    cv.pill(W / 2, 110, "UNSICHTBAR", 44, WHITE, INK, a=S.kio(S.w(0, "Sehen"), S.l0(1), 0.3))
    kn = S.k(S.w(3, "Nobelpreis") - 0.3, 0.5)
    if kn > 0:
        cv.circle(1640, 860, 105, fill=(0.85, 0.65, 0.2), a=kn, stroke=(1, 0.9, 0.5), lw=6)
        cv.text("2020", 1640, 845, 44, "black", INK, kn, shadow=0); cv.text("NOBEL", 1640, 893, 26, "black", INK, kn, shadow=0, track=2)
        cv.text("PHYSIK-NOBELPREIS", 1640, 1000 - 240, 34, "black", GOLD, kn)
    cv.done(); return img

def sc_riese(S, tl):
    img = space_bg(S.t, 0, dim=0.6); cv = C(img)
    cx, cy, R = W / 2, 560, 830
    kk = S.k(0.1, 1.2)
    cv.glow(cx, cy, R * 1.25 * kk, (1, 0.5, 0.2), 0.35); cv.circle(cx, cy, R * kk, fill=(0, 0, 0), stroke=(1, 0.7, 0.35), lw=5)
    k1 = S.kio(S.w(0, "25"), S.l0(1) + 0.2, 0.4)
    cv.arrow(cx, cy - 80, cx - R + 20, cy - 80, GOLD, 6, 26, k1); cv.arrow(cx, cy - 80, cx + R - 20, cy - 80, GOLD, 6, 26, k1)
    cv.text("Ø ≈ 25'000'000 km", cx, cy - 150, 60, "black", GOLD, k1)
    t1 = S.w(1, "18"); n = int(clamp((S.lt - t1 + 0.3) / 2.2) * 18 + 0.999) if S.lt > t1 - 0.3 else 0
    d = 2 * R / 18
    for i in range(n):
        cv.image(art.sun_s(), cx - R + d * (i + 0.5), cy, d / 700 * 1.95, a=1)
    if n: cv.text(f"× {n}", cx, cy + 140, 80, "black", WHITE, 1)
    cv.done(); return img

def sc_sanft(S, tl):
    img = space_bg(S.t, 3, dim=0.55); cv = C(img)
    kp = S.kio(0.1, S.l0(1) + 0.2, 0.3)
    cv.pill(W / 2, 110, "DAS PARADOX", 46, GOLD, INK, a=kp)
    k = S.k(S.w(1, "grösser") - 0.2, 0.6)
    if k > 0:
        cv.rrect(110, 210, 930, 860, 30, fill=(0.02, 0.02, 0.05), a=0.7 * k, stroke=(1, 1, 1, 0.2))
        cv.rrect(990, 210, 1810, 860, 30, fill=(0.02, 0.02, 0.05), a=0.7 * k, stroke=(1, 1, 1, 0.2))
        cv.c.save(); cv.rrect(110, 210, 930, 860, 30); cv.c.clip()
        cv.glow(520, 840, 160, (1, 0.5, 0.2), 0.6 * k); cv.circle(520, 840, 70, fill=(0, 0, 0), a=k)
        cv.glow(520, 540, 220, RED, 0.35 * k); astronaut(cv, 520, 540, 0.42, sx=0.55, sy=2.2, a=k)
        cv.arrow(700, 330, 700, 380, GOLD, 8, 24, k); cv.arrow(700, 640, 700, 790, RED, 14, 36, k)
        cv.c.restore()
        cv.c.save(); cv.rrect(990, 210, 1810, 860, 30); cv.c.clip()
        cv.glow(1400, 2350, 1700, (1, 0.5, 0.2), 0.5 * k); cv.circle(1400, 2350, 1600, fill=(0, 0, 0), a=k)
        astronaut(cv, 1400, 520 + 8 * math.sin(S.t), 0.42, a=k, wave=0.5 + 0.5 * math.sin(S.t * 2))
        cv.arrow(1580, 360, 1580, 392, GOLD, 8, 22, k); cv.arrow(1580, 640, 1580, 676, GOLD, 8, 22, k)
        cv.c.restore()
        cv.text("KLEIN: TÖDLICH", 520, 250 + 10, 40, "black", RED, k)
        cv.text("RIESIG: KAUM SPÜRBAR", 1400, 250 + 10, 40, "black", GOLD, S.k(S.w(1, "sanfter"), 0.5))
    k3 = S.k(S.w(3, "kaum"), 0.4)
    cv.pill(1400, 800, "WINZIGER UNTERSCHIED", 34, GOLD, INK, a=S.k(S.w(2, "winzig"), 0.4))
    cv.done(); return img

def sc_photon(S, tl):
    img = space_bg(S.t, 2, dim=0.55); cv = C(img)
    cx, cy, sc = W / 2, 500, 85.0
    cv.glow(cx, cy, 6 * sc, (1, 0.5, 0.2), 0.25)
    cv.circle(cx, cy, 2 * sc, fill=(0, 0, 0), stroke=(1, 0.65, 0.35), lw=3)
    k1 = S.k(S.w(0, "Zone") - 0.3, 0.6)
    cv.circle(cx, cy, 3 * sc, stroke=GOLD, lw=3, a=0.8 * k1, dash=[12, 10])
    cv.text("PHOTONENSPHÄRE", cx + 3 * sc * 0.75 + 20, cy - 3 * sc * 0.75 - 20, 36, "black", GOLD, k1, anchor="l")
    k2 = S.k(S.w(1, "Kreis") - 0.4, 0.5)
    for i in range(7):
        a0 = S.t * 1.4 + i * 2 * math.pi / 7
        trail = [(cx + 3 * sc * math.cos(a0 - j * 0.03), cy + 3 * sc * math.sin(a0 - j * 0.03)) for j in range(25)]
        cv.line(trail, (1, 0.95, 0.7), 5, 0.65 * k2); cv.circle(*trail[0], 7, fill=WHITE, a=k2)
    k3 = S.k(S.w(2, "Hinterkopf") - 0.6, 0.6)
    if k3 > 0:
        ax, ay = cx - 3 * sc - 20, cy
        astronaut(cv, ax - 40, ay, 0.28, rot=-math.pi / 2 + 0.05, a=k3)
        n = int(80 * clamp((S.lt - S.w(2, "Hinterkopf") + 0.4) / 2.0))
        pts = [(cx + 3 * sc * math.cos(math.pi - 0.08 - j * (2 * math.pi - 0.16) / 80), cy + 3 * sc * math.sin(math.pi - 0.08 - j * (2 * math.pi - 0.16) / 80)) for j in range(n)]
        if len(pts) > 1: cv.line(pts, CYAN, 5, k3, dash=[10, 8])
        cv.pill(ax - 40, ay + 160, "MEIN HINTERKOPF?", 32, CYAN, INK, a=k3)
    cv.done(); return img

def sc_crossing(S, tl):
    t_cross = S.w(0, "überquerst")
    img = bh_bg("near", S.t, zoom=lerp(1.0, 2.7, eio((S.lt + 0.5) / (t_cross + 2.0))) * lerp(1, 1.08, eio((S.lt - t_cross - 2) / 10)), exposure=1.15); cv = C(img)
    p = eio((S.lt - t_cross + 1.2) / 2.4)
    # horizon line sweeping under the astronaut
    hy = lerp(1200, -200, p)
    cv.c.save(); cv.c.translate(W / 2, hy); cv.c.scale(1, 0.18)
    cv.circle(0, 0, 1300, stroke=GOLD, lw=10 / 0.18 ** 0.5, a=0.8 * (1 - abs(p - 0.5) * 1.6) if 0 < p < 1 else 0); cv.c.restore()
    jet = S.k(S.w(4, "Raketenantrieb") - 0.2, 0.4)
    ax, ay = 1280 - 160 * eio(S.lt / S.dur), 520 + 10 * math.sin(S.t * 0.7)
    if jet > 0:
        cv.glow(ax + 90, ay + 40, 140, (0.5, 0.8, 1.0), 0.8 * jet * (0.85 + 0.15 * math.sin(S.t * 30)))
    astronaut(cv, ax, ay, 0.45, rot=0.35, a=1)
    ys = [380, 480, 580]
    for i, (w_, lab) in enumerate((("Knall", "KEIN KNALL"), ("Ruck", "KEIN RUCK"), ("Warnung", "KEINE WARNUNG"))):
        k = S.kio(S.w(2, w_) - 0.15, S.l0(3) - 0.1, 0.3)
        cv.pill(330, ys[i], lab, 40, WHITE, INK, a=k)
    stamp(cv, "KEIN ZURÜCK", W / 2, 140, S.k(S.w(3, "keinen"), 0.4), RED, 64)
    cv.text("…NICHTS.", W / 2, 140, 64, "black", CREAM, S.kio(S.w(1, "nichts"), S.l0(2) - 0.2, 0.4), track=6)
    cv.done(); return img

def sc_gas(S, tl):
    img = bh_bg("top", S.t, zoom=1.05, exposure=1.55, disk_gain=lerp(1.0, 1.7, S.k(S.l0(1), 1.5)), spin=12); cv = C(img)
    cv.pill(W / 2, 110, "EHRLICHER HINWEIS", 42, WHITE, INK, a=S.kio(0.1, S.l0(1), 0.3))
    cv.pill(W / 2, 110, "GLÜHEND HEISSES GAS", 42, ORANGE, INK, a=S.kio(S.w(1, "glühend"), S.l0(2), 0.3))
    k = S.k(S.w(2, "Strahlung") - 0.1, 0.4)
    if k > 0:
        c = cv.c; c.save(); c.translate(W / 2, 110); c.scale(back(k), back(k))
        c.new_path(); c.move_to(-470, 34); c.line_to(-430, -36); c.line_to(-390, 34); c.close_path(); cv.src(GOLD, k); c.fill()
        cv.text("!", -430, 8, 44, "black", INK, k, shadow=0)
        cv.pill(40, 0, "STRAHLUNG: TÖDLICH", 42, RED, WHITE, a=k); c.restore()
    cv.done(); return img

# ====================================================================== chapter 4: friends
def sc_freunde(S, tl):
    img = bh_bg("wide", S.t, zoom=1.02); cv = C(img)
    spaceship(cv, 330, 300, 0.75, a=1, t=S.t)
    ax = lerp(800, 1000, eio(S.lt / S.dur)); ay = 620
    astronaut(cv, ax, ay, 0.26, rot=0.5, wave=0.5 + 0.5 * math.sin(S.t * 2.2))
    k = S.k(S.w(1, "sehen"), 0.5)
    for i in range(4): cv.line([(440 + i * 34 * 0.75, 294), (ax, ay)], (1, 0.85, 0.45), 2, 0.4 * k, dash=[8, 10])
    cv.pill(W / 2, 110, "WAS SEHEN SIE?", 44, GOLD, INK, a=S.kio(S.w(1, "Was"), S.l0(2), 0.3))
    cv.pill(W / 2, 110, "ETWAS GANZ ANDERES", 44, CYAN, INK, a=S.k(S.w(2, "völlig"), 0.3))
    cv.done(); return img

def sc_uhren(S, tl):
    img = space_bg(S.t, 1, dim=0.55); cv = C(img)
    slow = math.exp(-max(0.0, S.lt - 0.5) / 3.0)
    # integral of exp-slowing tick rate
    ph_you = 0.5 * 6 + 3.0 * (1 - slow) * 6 if S.lt > 0.5 else S.lt * 6
    k = S.k(0.2, 0.6)
    clock(cv, 560, 470, 200, S.t * 0.12, "RAUMSCHIFF", CREAM, k, sec_ang=S.t * 2 * math.pi / 6)
    clock(cv, 1360, 470, 200, ph_you * 0.02, "DU, NAHE AM HORIZONT", GOLD, k, sec_ang=ph_you * 2 * math.pi / 6 / 6)
    cv.pill(W / 2, 110, "ZEIT VERGEHT LANGSAMER", 42, GOLD, INK, a=S.kio(S.w(1, "Zeit"), S.l0(2), 0.3))
    cv.pill(W / 2, 110, "EINSTEIN 1915 · LÄNGST GEMESSEN", 42, CYAN, INK, a=S.k(S.w(2, "Einstein"), 0.3))
    cv.done(); return img

def satellite(cv, x, y, s, a=1):
    c = cv.c; c.save(); c.translate(x, y); c.scale(s, s)
    cv.rrect(-14, -14, 14, 14, 3, fill=(0.85, 0.85, 0.9), a=a)
    for sg in (-1, 1): cv.rrect(sg * 18 - (40 if sg < 0 else 0), -9, sg * 18 + (40 if sg > 0 else 0), 9, 2, fill=(0.25, 0.45, 0.9), a=a)
    c.restore()

def sc_gps(S, tl):
    img = space_bg(S.t, 2, dim=0.6); cv = C(img)
    cx, cy = 760, 540
    for k in range(4):
        om = k * 0.8; R = 380; ry = 0.35 + 0.1 * k
        cv.c.save(); cv.c.translate(cx, cy); cv.c.rotate(om); cv.c.scale(1, ry); cv.circle(0, 0, R, stroke=(1, 1, 1), lw=2 / ry ** 0.5, a=0.25); cv.c.restore()
    back_ = []
    for k in range(4):
        om = k * 0.8; R = 380; ry = 0.35 + 0.1 * k; an = S.t * 0.4 + k * 1.7
        px, py = R * math.cos(an), R * ry * math.sin(an)
        X, Y = cx + px * math.cos(om) - py * math.sin(om), cy + px * math.sin(om) + py * math.cos(om)
        back_.append((math.sin(an) < 0, X, Y))
    for b_, X, Y in back_:
        if b_: satellite(cv, X, Y, 0.9)
    cv.image(art.earth_s(), cx, cy, 0.55)
    for b_, X, Y in back_:
        if not b_: satellite(cv, X, Y, 1.0)
    k1 = S.k(S.w(0, "Uhren"), 0.5)
    cv.rrect(1250, 300, 1800, 470, 26, fill=(0.03, 0.03, 0.08), a=0.8 * k1, stroke=(1, 1, 1, 0.25))
    cv.text("SATELLITENUHR", 1525, 345, 30, "xb", DIM, k1, track=2); cv.text("+38 µs pro Tag", 1525, 410, 52, "black", GOLD, k1)
    k2 = S.k(S.w(1, "kilometerweit") - 0.3, 0.5)
    cv.rrect(1250, 520, 1800, 690, 26, fill=(0.03, 0.03, 0.08), a=0.8 * k2, stroke=(1, 1, 1, 0.25))
    cv.text("OHNE KORREKTUR", 1525, 565, 30, "xb", DIM, k2, track=2); cv.text("≈ 10 km daneben", 1525, 630, 52, "black", RED, k2)
    cv.done(); return img

def sc_einfrieren(S, tl):
    img = bh_bg("near", S.t, zoom=1.12, exposure=1.15); cv = C(img)
    spaceship(cv, 240, 180, 0.4, t=S.t)
    t_fade = S.w(4, "ganz"); red = eio(S.lt / (S.l1(1) + 0.5)); fade = eio((S.lt - S.l0(3)) / (t_fade - S.l0(3) + 1.0))
    om = 2.4 * math.exp(-S.lt / 1.6)
    ph = 2.4 * 1.6 * (1 - math.exp(-S.lt / 1.6))
    ax, ay = 1180 - 30 * eio(S.lt / 3), 600
    astronaut(cv, ax, ay, 0.3, rot=0.55, wave=0.5 + 0.5 * math.sin(ph * 2.5), a=1 - fade, tint=(0.9, 0.15, 0.08), tint_k=clamp(red * 0.85 + fade * 0.3))
    cv.pill(W / 2, 110, "ZEITLUPE", 44, GOLD, INK, a=S.kio(0.2, S.l0(1), 0.3))
    cv.pill(W / 2, 110, "RÖTER UND DUNKLER", 44, RED, WHITE, a=S.kio(S.w(1, "röter"), S.l0(2), 0.3))
    cv.pill(W / 2, 110, "FÜR SIE: NIE ANGEKOMMEN", 44, CYAN, INK, a=S.kio(S.w(2, "nie"), S.l0(5) - 0.2, 0.3))
    k5 = S.k(S.w(5, "längst") - 0.3, 0.5)
    if k5 > 0:
        cv.pill(W / 2, 110, "FÜR DICH: LÄNGST HINDURCH", 44, GOLD, INK, a=k5 * (1 - S.k(S.l0(6) - 0.1, 0.3)))
        astronaut(cv, 980, 680, 0.24, rot=0.9, a=k5 * 0.9)
    k6 = S.k(S.w(6, "beide"), 0.4)
    cv.pill(W / 2, 110, "BEIDES STIMMT", 48, WHITE, INK, a=k6)
    cv.done(); return img

# ====================================================================== chapter 5: inside
_inside = {}
def sc_innen(S, tl):
    if "bg" not in _inside:
        g = gradient_bg((0.03, 0.0, 0.0), (0.0, 0.0, 0.0)); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt((xx - W / 2) ** 2 + (yy - 560) ** 2) / 900
        red = (np.exp(-d * 2.2) * 70).astype(np.uint8)
        g[..., 2] = cv2.add(g[..., 2], red); g[..., 1] = cv2.add(g[..., 1], (red * 0.25).astype(np.uint8))
        _inside["bg"] = g
        sky = art.sky(); crop = sky[1500:2300, 5400:6200]; crop = cv2.resize(crop, (700, 700))
        m = np.zeros((700, 700), np.uint8); cv2.circle(m, (350, 350), 340, 255, -1, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 8)
        cf = crop.astype(np.float32) * 2.6; cf[..., 0] += 38; cf[..., 1] += 14; cf[..., 2] += 6
        rgba = np.dstack([cv2.cvtColor(np.clip(cf, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB), m])
        _inside["sky"] = to_surface(rgba)
    img = _inside["bg"].copy(); cv = C(img)
    rng = particles(3, 140)
    for p in rng:   # streaks rushing past (falling inward)
        an = p[0] * 2 * math.pi; ph = (p[1] + S.t * (0.15 + 0.2 * p[2])) % 1
        r0 = 40 + ph ** 2 * 1300; r1 = r0 + 30 + 200 * ph ** 2
        cv.line([(W / 2 + r0 * math.cos(an), 560 + r0 * math.sin(an)), (W / 2 + r1 * math.cos(an), 560 + r1 * math.sin(an))], (1, 0.5, 0.35), 2 + 2 * ph, 0.35 * ph)
    k = S.k(S.w(1, "Universum") - 0.4, 0.8); sq = eio((S.lt - S.l0(2)) / 3.0)
    cv.glow(W / 2, 430, 420 * lerp(0.9, 0.7, sq), (0.6, 0.8, 1.0), 0.35 * k)
    cv.image(_inside["sky"], W / 2, 430, sx=lerp(0.75, 0.95, sq), sy=lerp(0.75, 0.22, sq), a=k)
    cv.circle(W / 2, 430, 0.75 * 350, stroke=(0.6, 0.8, 1), lw=3, a=0.3 * k * (1 - sq))
    cv.pill(W / 2, 110, "DAS UNIVERSUM HINTER DIR", 42, CYAN, INK, a=S.kio(S.w(1, "Universum"), S.l0(2), 0.3))
    cv.pill(W / 2, 110, "VERZERRT UND GEQUETSCHT", 42, GOLD, INK, a=S.k(S.w(2, "verzerrt"), 0.3))
    cv.done(); return img

def sc_zukunft(S, tl):
    img = space_bg(S.t, 3, dim=0.4); cv = C(img)
    y0 = 560; xs = np.linspace(260, 1700, 9); xh = 980
    k = S.k(0.2, 0.6)
    cv.line([(200, y0), (1760, y0)], (1, 1, 1), 3, 0.5 * k)
    cv.line([(xh, 300), (xh, 820)], GOLD, 4, k, dash=[14, 10])
    cv.text("ZENTRUM", 200, 860, 32, "black", RED, k, anchor="l"); cv.text("HORIZONT", xh, 860, 32, "black", GOLD, k); cv.text("DRAUSSEN", 1760, 860, 32, "black", CYAN, k, anchor="r")
    tilt_k = eio((S.lt - S.w(1, "alle")) / 1.6)
    for x in xs:
        frac = (x - 260) / (1700 - 260)     # 0 at the centre, 1 far out
        tilt = lerp(0, -(1 - frac) * 1.25, tilt_k) if frac < 0.55 else lerp(0, -(0.55 - frac) * 0.6, tilt_k) * 0 + (-(1 - frac) * 0.45 * tilt_k)
        c = cv.c; c.save(); c.translate(x, y0); c.rotate(tilt)
        c.new_path(); c.move_to(0, 0); c.line_to(-62, -170); c.line_to(62, -170); c.close_path()
        cv.src(GOLD if frac < 0.5 else CYAN, 0.35 * k); c.fill_preserve(); cv.src(GOLD if frac < 0.5 else CYAN, 0.9 * k); c.set_line_width(3); c.stroke()
        c.restore()
    cv.pill(W / 2, 110, "ALLE WEGE FÜHREN NACH INNEN", 42, GOLD, INK, a=S.kio(S.w(1, "alle") - 0.2, S.l0(3) - 0.1, 0.3))
    kc = S.k(S.w(3, "morgige") - 0.3, 0.5)
    if kc > 0:
        cv.fade((0, 0, 0), 0.55 * kc)
        c = cv.c; c.save(); c.translate(W / 2, 520); c.scale(back(kc), back(kc))
        cv.rrect(-230, -230, 230, 230, 30, fill=(0.97, 0.95, 0.92)); cv.rrect(-230, -230, 230, -120, 30, fill=RED); cv.c.rectangle(-230, -150, 460, 30); cv.src(RED); cv.c.fill()
        cv.text("MORGEN", 0, -170, 50, "black", WHITE, 1, shadow=0)
        cv.text("?", 0, 50, 220, "black", INK, 1, shadow=0)
        c.restore()
    cv.pill(W / 2, 110, "UNAUSWEICHLICH", 44, RED, WHITE, a=S.k(S.w(4, "ausweichen"), 0.3))
    cv.done(); return img

def sc_countdown(S, tl):
    img = bh_bg("near", S.t, zoom=1.3, exposure=0.6, sky_gain=0.6); cv = C(img)
    cv.fade((0, 0, 0), 0.45)
    t1 = S.w(1, "Sagittarius") - 0.2; t2 = S.w(2, "grössten") - 0.2
    k1 = S.kio(t1, t2 - 0.1, 0.35)
    if k1 > 0:
        rem = max(0, 60 - (S.lt - t1) * 1.0)
        cv.text(f"00:{int(rem):02d}", W / 2, 470, 260, "black", WHITE, k1, track=6)
        cv.text("SAGITTARIUS A* · HÖCHSTENS ≈ 1 MINUTE", W / 2, 660, 44, "black", GOLD, k1)
    t3 = S.l0(3) - 0.2
    k2 = S.kio(t2, t3, 0.35)
    if k2 > 0:
        cv.text("EINIGE TAGE", W / 2, 470, 200, "black", WHITE, k2, scale=lerp(1.2, 1, k2))
        cv.text("DIE GRÖSSTEN BEKANNTEN SCHWARZEN LÖCHER", W / 2, 660, 44, "black", GOLD, k2)
    k3 = S.k(t3, 0.4)
    if k3 > 0:
        jet = S.k(S.w(3, "Rakete") - 0.2, 0.4)
        astronaut(cv, 1500, 560, 0.42, rot=-0.4, a=k3)
        cv.glow(1500 + 120, 560 + 100, 170, (0.5, 0.8, 1.0), 0.9 * jet * (0.85 + 0.15 * math.sin(S.t * 30)))
        rem = max(0, 60 - (S.lt - t1) * 1.0) * (1 - 0.35 * jet)
        cv.text(f"00:{int(rem):02d}", 760, 470, 220, "black", RED if jet > 0.5 else WHITE, k3, track=6)
        cv.text("FLIEHEN = WENIGER ZEIT", 760, 650, 44, "black", RED, S.k(S.w(3, "weniger") - 0.2, 0.4))
    cv.pill(W / 2, 130, "WIE VIEL ZEIT BLEIBT DIR?", 44, RED, WHITE, a=S.kio(0.1, t1, 0.3))
    cv.done(); return img

# ====================================================================== chapter 6: the end
FORMULAS = ["E = mc²", "G  = 8πT", "F = m·a", "∇·E = ρ/ε₀", "iħ ∂ψ/∂t = Ĥψ", "ds² = −c²dt² + …", "S = k·ln W", "F = G·m₁m₂/r²"]
def sc_singular(S, tl):
    img = gradient_bg((0.0, 0.0, 0.0), (0.02, 0.0, 0.03)); cv = C(img)
    end = eio((S.lt - S.l0(3)) / 3.5)
    for p in particles(7, 160):
        an = p[0] * 2 * math.pi; ph = (p[1] + S.t * (0.25 + 0.25 * p[2])) % 1
        r0 = (1 - ph) ** 1.5 * 1100; r1 = r0 + 60 * (1 - ph)
        cv.line([(W / 2 + r0 * math.cos(an), 520 + r0 * math.sin(an)), (W / 2 + r1 * math.cos(an), 520 + r1 * math.sin(an))], (1, 0.7, 0.5), 2, 0.5 * ph * (1 - end))
    k0 = S.k(S.w(0, "Singularität") - 0.3, 0.6)
    cv.glow(W / 2, 520, 140 * (1 + 0.1 * math.sin(S.t * 6)), (1, 0.85, 0.6), 0.7 * k0 * (1 - end * 0.7)); cv.circle(W / 2, 520, 5, fill=WHITE, a=k0)
    cv.text("SINGULARITÄT", W / 2, 680, 44, "black", CREAM, k0 * (1 - S.k(S.l0(2), 0.4)), track=6)
    kf = S.k(S.w(1, "Gesetze") - 0.5, 0.5); br = eio((S.lt - S.w(1, "versagen")) / 1.6)
    for i, f in enumerate(FORMULAS):
        an = i / len(FORMULAS) * 2 * math.pi + 0.3; r = lerp(430, 30, br)
        jit = 8 * br * math.sin(S.t * 40 + i)
        cv.text(f, W / 2 + r * math.cos(an) * 1.5 + jit, 520 + r * math.sin(an) + jit, 40, "xb", CREAM, kf * (1 - br) * 0.9)
    cv.text("?", W / 2, 520, 220, "black", GOLD, S.kio(S.w(2, "weiss"), S.l0(3) + 0.5, 0.4))
    cv.text("ENDE DES WISSENS", W / 2, 520, 64, "black", (0.55, 0.55, 0.62), S.k(S.w(4, "Wissen"), 1.0), track=10)
    cv.done(); return img

def sc_hawking(S, tl):
    t_shr = S.l0(6); t_fl = S.w(7, "Blitz"); t_big = S.l0(8)
    shrink = eio((S.lt - t_shr) / (t_fl - t_shr + 0.1)); flash = S.kio(t_fl - 0.05, t_fl + 0.35, 0.15)
    big = S.k(t_big - 0.3, 0.8)
    if big > 0 and shrink >= 1: img = bh_bg("far", S.t, zoom=1.0, exposure=1.0)
    else:
        img = bh_bg("far", S.t, zoom=lerp(1.1, 1.1, 0), exposure=0.9)
        if shrink > 0:
            z = max(0.02, 1 - shrink)
            M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z); sm = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_CONSTANT)
            bgs = space_bg(S.t, 0, dim=0.7)
            m = np.zeros((H, W), np.float32); cv2.circle(m, (W // 2, H // 2), int(720 * z) + 2, 1.0, -1, cv2.LINE_AA)
            m = cv2.GaussianBlur(m, (0, 0), max(2, 120 * z))[..., None]
            img = (sm.astype(np.float32) * m + bgs.astype(np.float32) * (1 - m)).astype(np.uint8)
    cv = C(img)
    kp = S.k(S.w(1, "verdampfen") - 0.2, 1.0) * (1 - shrink) * (1 - big)
    for p in particles(11, 90):   # faint Hawking particles leaving the hole
        an = p[0] * 2 * math.pi; ph = (p[1] + S.t * (0.12 + 0.1 * p[2])) % 1
        r = (330 + ph * 650) * (1 - shrink * 0.97)
        cv.circle(W / 2 + r * math.cos(an), 545 + r * math.sin(an), 3 + 3 * p[3], fill=(0.7 + 0.3 * p[4], 0.85, 1), a=0.7 * kp * (1 - ph))
    cv.pill(W / 2, 110, "SCHWARZE LÖCHER VERDAMPFEN", 42, GOLD, INK, a=S.kio(S.w(1, "verdampfen"), S.l0(2), 0.3))
    cv.pill(W / 2, 110, "STEPHEN HAWKING · 1974", 42, WHITE, INK, a=S.kio(S.w(2, "Hawking") - 0.2, S.l0(3) + 0.3, 0.3))
    k4 = S.kio(S.w(4, "10"), S.l0(6) - 0.1, 0.4)
    if k4 > 0:
        cv.fade((0, 0, 0), 0.6 * k4)
        cv.text("10", W / 2 - 60, 450, 200, "black", WHITE, k4, scale=lerp(1.15, 1, k4)); cv.text("67", W / 2 + 120, 360, 110, "black", GOLD, k4)
        cv.text("JAHRE", W / 2, 600, 60, "black", CREAM, k4, track=10)
        kz = clamp((S.lt - S.w(5, "Eins")) / 2.2)
        if kz > 0:
            zs = "1" + "0" * int(67 * kz)
            rows = [zs[i:i + 34] for i in range(0, len(zs), 34)]
            for r_, row in enumerate(rows): cv.text(row, W / 2, 740 + r_ * 60, 48, "xb", GOLD, k4 * 0.95, track=3)
    cv.fade((1, 0.95, 0.85), flash)
    cv.pill(W / 2, 110, "KLEINER = SCHNELLER", 42, CYAN, INK, a=S.kio(S.w(6, "kleiner"), S.l0(7), 0.3))
    cv.pill(W / 2, 110, "DIE LETZTEN DINGE IM UNIVERSUM", 42, GOLD, INK, a=S.k(S.w(8, "letzten"), 0.4))
    if big > 0 and shrink >= 1: cv.fade((0, 0, 0), 1 - big)
    cv.done(); return img

def sc_paradox(S, tl):
    img = space_bg(S.t, 1, dim=0.6); cv = C(img)
    gone = eio((S.lt - 0.2) / 1.5)
    cx, cy = 1200, 520
    if gone < 1:
        cv.glow(cx, cy, 150 * (1 - gone), (1, 0.5, 0.2), 0.5); cv.circle(cx, cy, 70 * (1 - gone), fill=(0, 0, 0))
    cv.glow(cx, cy, 80, (1, 1, 1), 0.4 * S.kio(1.2, 1.7, 0.2))
    k1 = S.k(S.l0(2) - 0.4, 0.6); dis = eio((S.lt - S.l0(2)) / 3.5)
    if k1 > 0:
        astronaut(cv, 620, 520, 0.6, a=k1 * (1 - dis))
        for p in particles(21, 220):
            px, py = 620 + (p[0] - 0.5) * 220, 520 + (p[1] - 0.5) * 420
            d = dis * (0.5 + p[2])
            x = lerp(px, px + (p[3] - 0.5) * 900, d); y = lerp(py, py + (p[4] - 0.5) * 600 - 100 * d, d)
            cv.circle(x, y, 3 + 2 * p[5], fill=(1, 0.95, 0.8), a=clamp(dis * 3) * (1 - d * 0.7) * k1)
    cv.text("?", cx, cy, 240, "black", GOLD, S.kio(S.w(1, "Was"), S.l0(4), 0.4))
    cv.text("FÜR IMMER VERLOREN?", cx, cy + 230, 44, "black", CREAM, S.kio(S.w(3, "verloren") - 0.3, S.l0(4), 0.4))
    k4 = S.k(S.w(4, "Informationsparadoxon") - 0.2, 0.5)
    if k4 > 0:
        cv.fade((0, 0, 0), 0.5 * k4)
        cv.text("INFORMATIONS-", W / 2, 470, 110, "black", WHITE, k4, scale=lerp(1.1, 1, k4)); cv.text("PARADOXON", W / 2, 590, 110, "black", GOLD, k4, scale=lerp(1.1, 1, k4))
    cv.done(); return img

# ====================================================================== wrap-up
def sc_fazit(S, tl):
    img = two_panels(S, tl, "KLEIN: NUDEL", "RIESIG: SANFTER ABSCHIED", S.k(S.w(1, "Kleines"), 0.4), S.k(S.w(2, "Riesiges"), 0.4), "FASSEN WIR ZUSAMMEN", S.kio(0.1, S.l0(1), 0.3))
    cv = C(img)
    k = S.k(S.w(3, "Kommentare") - 0.4, 0.5)
    if k > 0:
        c = cv.c; c.save(); c.translate(W / 2, 135); c.scale(back(k), back(k))
        cv.rrect(-470, -50, 470, 50, 50, fill=WHITE, a=k); c.new_path(); c.move_to(-380, 40); c.line_to(-410, 90); c.line_to(-330, 45); cv.src(WHITE, k); c.fill()
        cv.text("WELCHE REISE WÄHLST DU?", 0, 0, 44, "black", INK, k, shadow=0); c.restore()
    cv.done(); return img

def sc_ende(S, tl):
    img = bh_bg("far", S.t, zoom=1.5, exposure=0.7); cv = C(img)
    cv.fade((0, 0, 0), 0.45)
    k = S.k(0.2, 0.8)
    cv.text("astroox", W / 2, 140, 64, "black", WHITE, k, track=10)
    cv.text("JEDEN TAG EIN WELTALL-FAKT", W / 2, 205, 30, "xb", GOLD, k, track=6)
    # end-screen layout: a video on the left, the subscribe button on the right (placed in YouTube Studio)
    k2 = S.k(S.l0(0) + 0.6, 0.8)
    cv.rrect(240, 360, 1000, 788, 24, stroke=(1, 1, 1, 0.45), lw=3, a=k2)
    cv.text("NÄCHSTES VIDEO", 620, 840, 34, "black", CREAM, k2, track=4)
    cv.circle(1450, 574, 160, stroke=(1, 1, 1, 0.45), lw=3, a=k2)
    cv.text("ABONNIEREN", 1450, 840, 34, "black", GOLD, k2, track=4)
    cv.fade((0, 0, 0), eio((S.lt - S.dur + 1.2) / 1.2))
    cv.done(); return img

def sc_default(S, tl):
    img = space_bg(S.t, 0); cv = C(img); cv.text(S.d["scene"], W / 2, H / 2, 60); cv.done(); return img

SCENES = {"hook": sc_hook, "teaser1": sc_teaser1, "teaser2": sc_teaser2, "teaser3": sc_teaser3, "__title": sc_title, "__card": sc_card,
          "stern": sc_stern, "horizont": sc_horizont, "dichte": sc_dichte, "linse": sc_linse, "mythos": sc_mythos, "eht": sc_eht, "arten": sc_arten,
          "klein": sc_klein, "fall1": sc_fall1, "spaghetti": sc_spaghetti, "galaxie": sc_galaxie, "s2": sc_s2, "riese": sc_riese,
          "sanft": sc_sanft, "photon": sc_photon, "crossing": sc_crossing, "gas": sc_gas, "freunde": sc_freunde, "uhren": sc_uhren,
          "gps": sc_gps, "einfrieren": sc_einfrieren, "innen": sc_innen, "zukunft": sc_zukunft, "countdown": sc_countdown,
          "singular": sc_singular, "hawking": sc_hawking, "paradox": sc_paradox, "fazit": sc_fazit, "ende": sc_ende, "__default": sc_default}

def overlay(cv, tl, t):
    seg = max((s for s in tl["segs"] if s["start"] <= t), key=lambda s: s["start"], default=None)
    if seg and seg["scene"] in ("__title", "__card", "ende"): return
    cv.text("astroox", W - 60, H - 46, 26, "black", WHITE, 0.35, anchor="r", shadow=0.4, track=3)
