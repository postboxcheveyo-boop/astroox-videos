"""Scenes for long video 3: Was passiert, wenn die Sonne plötzlich verschwindet?"""
import math, sys
import numpy as np, cv2, cairocffi as cairo
sys.path.insert(0, "/home/claude/fx/long")
from engine import (W, H, Canvas, clamp, lerp, eo, eio, back, GOLD, ORANGE, CREAM, RED, CYAN, WHITE, DIM)
import art
from art import space_bg, gradient_bg, sphere, tex_star, surf, astronaut, clock

INK = (0.07, 0.05, 0.10)
ICE = (0.75, 0.88, 1.0)
def C(img): return Canvas(img)
def bg(S, region=0, dim=0.6): return space_bg(S.t, region, drift=(3, 1), dim=dim)

# ------------------------------------------------------------------ sprites
def tex_moon(lat, lon):
    n = art.fbm(512, 1024, 4, 8, 5, 31)[((0.5 - lat / np.pi) * 511).astype(int).clip(0, 511), ((lon / (2 * np.pi) + 0.5) * 1023).astype(int) % 1024]
    v = 0.45 + 0.4 * n
    return np.stack([v, v, v * 1.02], -1)
def moon_s(): return surf("moon", lambda: sphere(500, tex_moon, (0.8, 0.8, 0.85), glow=0.04, glow_amt=0.3))
def tex_ice(lat, lon):
    n = art.fbm(512, 1024, 4, 8, 5, 12)[((0.5 - lat / np.pi) * 511).astype(int).clip(0, 511), ((lon / (2 * np.pi) + 0.5) * 1023).astype(int) % 1024]
    v = 0.55 + 0.35 * n
    return np.stack([v * 0.8, v * 0.9, v * 1.0], -1)
def iceearth_s(): return surf("iceearth", lambda: sphere(700, tex_ice, (0.4, 0.55, 0.8), glow=0.05, glow_amt=0.3))
def planet_s(name, c1, c2, seed):
    def tex(lat, lon):
        n = art.fbm(256, 512, 4, 8, 4, seed)[((0.5 - lat / np.pi) * 255).astype(int).clip(0, 255), ((lon / (2 * np.pi) + 0.5) * 511).astype(int) % 512]
        b = np.sin(lat * 7) * 0.5 + 0.5
        t = np.clip(0.5 * b + 0.6 * n - 0.1, 0, 1)[..., None]
        return np.array(c1) * (1 - t) + np.array(c2) * t
    return surf("pl_" + name, lambda: sphere(400, tex, c1, glow=0.05, glow_amt=0.4))
SUN_R = 350 / 1.5   # sun sprite: px radius of disk at scale 1 (as used in video 2)
EARTH_R = 350 / 1.08

def sun(cv, x, y, r, a=1.0):
    if a > 0.01: cv.image(art.sun_s(), x, y, r / SUN_R * (1 + 0.01 * math.sin(cv_t[0] * 2)), a=a)
def earth(cv, x, y, r, a=1.0, dark=0.0):
    cv.image(art.earth_s(), x, y, r / EARTH_R, a=a)
    if dark > 0: cv.circle(x, y, r * 1.01, fill=(0.0, 0.0, 0.02), a=dark * 0.92 * a)
cv_t = [0.0]

def thermo(cv, x, y, h, temp, tmin=-250, tmax=40, a=1.0, label=True):
    """vertical thermometer, temp in °C"""
    if a <= 0.01: return
    cv.rrect(x - 28, y - h, x + 28, y, 28, fill=(0.06, 0.06, 0.1), a=0.85 * a, stroke=(1, 1, 1, 0.4), lw=3)
    cv.circle(x, y + 30, 50, fill=(0.06, 0.06, 0.1), a=0.9 * a, stroke=(1, 1, 1, 0.4), lw=3)
    u = clamp((temp - tmin) / (tmax - tmin))
    col = (lerp(0.3, 1.0, u), lerp(0.6, 0.35, u), lerp(1.0, 0.15, u))
    cv.circle(x, y + 30, 38, fill=col, a=a)
    cv.rrect(x - 16, y - 20 - (h - 40) * u, x + 16, y + 10, 16, fill=col, a=a)
    if label: cv.text(f"{temp:+.0f} °C".replace("+-", "−").replace("-", "−"), x + 70, y - 20 - (h - 40) * u, 64, "black", WHITE, a, anchor="l")

def counter_box(cv, x, y, top, val, col=GOLD, a=1.0, wbox=420):
    if a <= 0.01: return
    cv.rrect(x - wbox / 2, y - 70, x + wbox / 2, y + 70, 24, fill=(0.03, 0.03, 0.08), a=0.85 * a, stroke=(1, 1, 1, 0.3))
    cv.text(top, x, y - 32, 28, "xb", DIM, a, track=3)
    cv.text(val, x, y + 22, 60, "black", col, a)

def mmss(sec): return f"{int(sec // 60)}:{int(sec % 60):02d}"

def night_sky(cv, k, seed=4, n=900, ymax=1080):
    if k <= 0.01: return
    for j in range(26):   # milky way band
        u = j / 25
        cv.glow(lerp(-100, W + 100, u), lerp(820, 80, u) + 40 * math.sin(j * 1.3), 260, (0.55, 0.6, 0.85), 0.10 * k)
        cv.glow(lerp(-100, W + 100, u) + 30, lerp(820, 80, u) + 20, 120, (0.85, 0.8, 0.75), 0.07 * k)
    for p in np.random.default_rng(seed).random((n, 4)):
        tw = 0.7 + 0.3 * math.sin(cv_t[0] * (1 + p[3] * 3) + p[3] * 20)
        cv.circle(p[0] * W, p[1] * ymax, 0.9 + 2.4 * p[2] ** 4, fill=WHITE, a=k * tw * (0.5 + 0.5 * p[2]))

def landscape(cv, y0=820, col=(0.07, 0.08, 0.12), lights=0.0, snow=0.0):
    cv.glow(W / 2, y0 + 40, 1100, (0.25, 0.3, 0.5), 0.18)
    c = cv.c; c.new_path(); c.move_to(0, H)
    for x in range(0, W + 41, 40):
        y = y0 - 60 * math.sin(x / 260) - 30 * math.sin(x / 97 + 1)
        c.line_to(x, y)
    c.line_to(W, H); c.close_path()
    cs = (lerp(col[0], 0.75, snow), lerp(col[1], 0.8, snow), lerp(col[2], 0.88, snow))
    cv.src(cs); c.fill()
    if lights > 0:   # a small town
        rng = np.random.default_rng(2)
        for j in range(22):
            bx = 1050 + j * 38; bh = 60 + rng.random() * 140
            cv.rrect(bx, y0 + 40 - bh, bx + 34, y0 + 80, 2, fill=(0.03, 0.03, 0.05))
            for q in range(int(bh // 22)):
                if rng.random() < 0.6: cv.rrect(bx + 8, y0 + 48 - bh + q * 22, bx + 24, y0 + 58 - bh + q * 22, 1, fill=(1, 0.85, 0.5), a=lights)
        cv.glow(1480, y0 + 10, 520, (1, 0.7, 0.35), 0.28 * lights)

def sky_day(img_mix):
    pass

def daynight_bg(S, night):
    day = gradient_bg((0.25, 0.5, 0.88), (0.68, 0.82, 0.96))
    nt = space_bg(S.t, 1, drift=(0, 0), dim=1.0)
    return cv2.addWeighted(day, 1 - night, nt, night, 0)

# ====================================================================== intro
def sc_hook(S, tl):
    cv_t[0] = S.t
    img = bg(S, 0); cv = C(img)
    t_gone = S.w(0, "Jetzt") + 0.1
    gone = S.lt > t_gone
    sx, ex = 420, 1500
    kin = eo(S.lt / 1.0)
    if not gone:
        sun(cv, sx, 540, 220, kin)
    else:
        f = clamp((S.lt - t_gone) / 0.6)
        cv.circle(sx, 540, 220 + 300 * f, stroke=(1, 0.9, 0.7), lw=10 * (1 - f) + 1, a=1 - f)
        cv.glow(sx, 540, 260, (1, 0.8, 0.5), 0.6 * (1 - f))
        cv.circle(sx, 540, 220, stroke=DIM, lw=3, a=0.5 * S.k(t_gone + 0.8, 0.6), dash=[10, 10])
    # light stream: the front of the last light moves towards the Earth (slowly, for drama)
    front = sx + 240 + (S.lt - t_gone) * 120 if gone else 1e9
    for j in range(40):
        ph = ((S.t * 0.25 + j / 40) % 1)
        x = lerp(sx + 240, ex - 120, ph)
        if x < front and gone: continue
        cv.circle(x, 540 + 25 * math.sin(j * 1.7), 3, fill=(1, 0.95, 0.7), a=0.6 * kin)
    earth(cv, ex, 540, 110, kin)
    cv.glow(ex - 60, 540, 160, (1, 0.9, 0.6), 0.15 * kin)
    cv.pill(W / 2, 120, "DAS LETZTE LICHT IST NOCH UNTERWEGS", 42, GOLD, INK, a=S.k(S.l0(2) - 0.2, 0.4))
    cv.done(); return img

def sc_teaser(S, tl):
    cv_t[0] = S.t
    img = bg(S, 2); cv = C(img)
    t = [S.l0(i) - 0.25 for i in range(5)]
    if S.lt < t[1]:
        cv.text("?", W / 2, 540, 300, "black", GOLD, S.k(0.2, 0.6))
    elif S.lt < t[2]:
        k = clamp((S.lt - t[1]) / (t[2] - t[1]))
        clock(cv, W / 2, 520, 220, k * 2 * math.pi * 1.6, "", CREAM)
        cv.text(mmss(min(500, k * 520)), W / 2, 830, 80, "black", GOLD, 1)
    elif S.lt < t[3]:
        for j, (nm, c1, c2) in enumerate((("Venus", (0.9, 0.8, 0.6), (1, 0.9, 0.7)), ("Mars", (0.8, 0.35, 0.2), (0.6, 0.25, 0.15)), ("Jupiter", (0.85, 0.72, 0.55), (0.65, 0.45, 0.3)), ("Saturn", (0.9, 0.8, 0.55), (0.75, 0.65, 0.45)))):
            a = 1 - clamp((S.lt - t[2] - 0.4 - j * 0.6) / 0.4)
            x = 380 + j * 390
            cv.image(planet_s(nm, c1, c2, 40 + j), x, 540, 90 / 190, a=a)
            cv.text(nm.upper(), x, 680, 34, "black", WHITE, a)
    elif S.lt < t[4]:
        k = eio((S.lt - t[3]) / 2.4)
        thermo(cv, W / 2 - 60, 740, 520, lerp(15, -73, k), tmin=-100, tmax=40)
    else:
        img2 = vent_bg(S); img[:] = img2; cv = C(img)
        draw_vent(cv, S, 1.0)
    cv.done(); return img

def sc_title(S, tl):
    cv_t[0] = S.t
    img = bg(S, 1, 0.7); cv = C(img)
    k0 = 1 - eio((S.lt - 0.3) / 1.4)
    sun(cv, W / 2, 540, 260 * (0.6 + 0.4 * k0), k0)
    cv.circle(W / 2, 540, 260, stroke=DIM, lw=3, a=0.4 * (1 - k0), dash=[12, 12])
    k1, k2, k3 = S.k(0.9, 0.7), S.k(1.2, 0.7), S.k(1.7, 0.6)
    cv.text("WAS PASSIERT, WENN DIE SONNE", W / 2, 460 + 30 * (1 - k1), 82, "black", WHITE, k1, track=2)
    cv.text("PLÖTZLICH VERSCHWINDET?", W / 2, 570 + 30 * (1 - k2), 100, "black", GOLD, k2, track=3)
    cv.line([(W / 2 - 330 * k3, 650), (W / 2 + 330 * k3, 650)], CREAM, 3, 0.7 * k3)
    cv.text("astroox", W / 2, 710, 40, "xb", CREAM, k3 * 0.9, track=8)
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
def sc_acht(S, tl):
    cv_t[0] = S.t
    img = bg(S, 3); cv = C(img)
    sx, ex = 300, 1640
    sun(cv, sx, 520, 160); earth(cv, ex, 520, 60)
    kd = S.k(0.3, 0.6)
    cv.line([(sx, 760), (ex, 760)], CREAM, 3, kd); cv.line([(sx, 740), (sx, 780)], CREAM, 3, kd); cv.line([(ex, 740), (ex, 780)], CREAM, 3, kd)
    cv.text("150 MILLIONEN KM", W / 2, 810, 40, "black", CREAM, kd)
    t1 = S.l0(1) - 0.2
    if S.lt > t1:
        dur = 6.0; ph = clamp((S.lt - t1) / dur)
        x = lerp(sx + 170, ex - 70, ph)
        cv.line([(sx + 170, 520), (x, 520)], (1, 0.95, 0.7), 5, 0.8)
        cv.glow(x, 520, 40, (1, 0.95, 0.7), 1); cv.circle(x, 520, 8, fill=WHITE)
        counter_box(cv, W / 2, 250, "LICHT UNTERWEGS", mmss(ph * 500), a=1 - S.k(S.w(2, "siehst") - 0.4, 0.3) * 0)
    cv.pill(W / 2, 110, "DU SIEHST DIE SONNE VON VOR 8 MINUTEN", 40, GOLD, INK, a=S.kio(S.w(2, "siehst") - 0.2, S.l0(3) + 0.5, 0.3))
    cv.done(); return img

def sc_schwer(S, tl):
    cv_t[0] = S.t
    img = bg(S, 1, 0.5); cv = C(img)
    t2, t3, t6 = S.l0(2) - 0.3, S.l0(3) - 0.3, S.l0(6) - 0.3
    if S.lt < t3:   # spacetime grid dented by the Sun, Earth orbiting
        grid(cv, W / 2, 560, 1.0, S.t, ripple=S.k(t2 + 0.5, 1.0) * (S.lt - t2))
        sun(cv, W / 2, 500, 90)
        ang = S.t * 0.6
        earth(cv, W / 2 + 420 * math.cos(ang), 560 + 140 * math.sin(ang) - 40, 32)
        cv.pill(W / 2, 110, "SOFORT ÜBERALL?", 44, WHITE, INK, a=S.kio(S.l0(1) - 0.2, t2, 0.3))
        cv.pill(W / 2, 110, "EINSTEIN: MIT LICHTGESCHWINDIGKEIT", 42, GOLD, INK, a=S.k(t2 + 0.3, 0.3))
    elif S.lt < t6:   # 2017: two neutron stars collide, waves + light race together
        k = clamp((S.lt - t3) / 2.5)
        cx, cy = 360, 540
        if k < 1:
            r = 70 * (1 - k)
            for s_ in (1, -1):
                ang = S.lt * (4 + 30 * k) * s_ if False else S.lt * (4 + 30 * k) + (0 if s_ > 0 else math.pi)
                cv.glow(cx + r * math.cos(ang), cy + r * math.sin(ang), 40, (0.6, 0.8, 1), 1)
                cv.circle(cx + r * math.cos(ang), cy + r * math.sin(ang), 10, fill=WHITE)
        else:
            cv.glow(cx, cy, 120, (1, 0.8, 0.6), clamp(1.5 - (S.lt - t3 - 2.5) / 2))
        ph = clamp((S.lt - t3 - 2.5) / 5.0)
        for j in range(6):
            rr = (ph * 1400 - j * 60)
            if rr > 0: cv.circle(cx, cy, rr, stroke=(0.5, 0.75, 1), lw=4, a=0.5 * (1 - j / 6))
        if ph > 0:
            x = cx + ph * 1400
            cv.glow(x, cy, 30, (1, 1, 0.8), 1); cv.circle(x, cy, 6, fill=WHITE)
        earth(cv, 1720, 540, 40)
        cv.text("NEUTRONENSTERNE", cx, 380, 34, "black", CYAN, S.k(t3, 0.4))
        cv.pill(W / 2, 110, "2017: GRAVITATIONSWELLEN + LICHT", 42, GOLD, INK, a=S.k(t3 + 0.2, 0.3))
        cv.pill(W / 2, 980, "130 MILLIONEN JAHRE UNTERWEGS · FAST GLEICHZEITIG", 36, WHITE, INK, a=S.k(S.l0(5) - 0.2, 0.3))
    else:   # Earth keeps circling an empty point
        cv.circle(W / 2, 540, 420, stroke=DIM, lw=3, a=0.6, dash=[14, 12])
        cv.circle(W / 2, 540, 90, stroke=DIM, lw=3, a=0.5, dash=[8, 8])
        cv.text("?", W / 2, 540, 90, "black", DIM, S.k(S.l0(7) - 0.2, 0.5))
        ang = S.t * 0.5
        earth(cv, W / 2 + 420 * math.cos(ang), 540 + 420 * math.sin(ang), 40)
        el = S.lt - t6
        counter_box(cv, 260, 200, "SEIT DEM VERSCHWINDEN", mmss(min(500, 60 + el * 50)))
    cv.done(); return img

def grid(cv, cx, cy, depth, t, ripple=0.0):
    def warp(x, y):
        d = math.hypot((x - cx) / 1.0, (y - cy) * 2.6)
        dip = 160 * depth * math.exp(-(d / 330) ** 2)
        if ripple > 0: dip += 14 * math.sin(d / 50 - ripple * 6) * math.exp(-d / 900) * clamp(ripple)
        return x, y + dip
    for gy in range(260, 900, 50):
        pts = [warp(x, gy) for x in range(-40, W + 41, 30)]
        cv.line(pts, (0.4, 0.55, 0.9), 2, 0.35, cap=cairo.LINE_CAP_BUTT)
    for gx in range(-40, W + 41, 90):
        pts = [warp(gx + (gy - 560) * (gx - cx) / 1400, gy) for gy in range(260, 901, 20)]
        cv.line(pts, (0.4, 0.55, 0.9), 2, 0.35, cap=cairo.LINE_CAP_BUTT)

# ====================================================================== chapter 2
def sc_dunkel(S, tl):
    cv_t[0] = S.t
    t_off = S.w(0, "aus") - 0.1
    night = eio((S.lt - t_off) / 1.6)
    img = daynight_bg(S, night); cv = C(img)
    if night < 1: sun(cv, 1500, 230, 70, 1 - night)
    night_sky(cv, S.k(S.l0(1), 3.0) * 0.5 + S.k(S.l0(3) - 0.2, 2.0) * 0.5, ymax=800)
    landscape(cv, lights=S.k(t_off + 1.5, 1.0) * 0.9)
    counter_box(cv, 260, 180, "SEIT DEM VERSCHWINDEN", mmss(min(500, 480 + S.lt * 5)) if S.lt < t_off else "8:20", a=S.kio(0.2, t_off + 2.5, 0.4))
    cv.pill(W / 2, 110, "EWIGE SONNENFINSTERNIS", 44, WHITE, INK, a=S.kio(S.l0(2) - 0.2, S.l0(3), 0.3))
    cv.pill(W / 2, 110, "STERNE AM MITTAG", 44, GOLD, INK, a=S.kio(S.l0(3) + 0.3, S.l0(5) - 0.2, 0.3))
    cv.pill(W / 2, 110, "VÖGEL VERSTUMMEN · GRILLEN ZIRPEN", 42, CREAM, INK, a=S.k(S.l0(5) - 0.2, 0.3))
    kb = S.kio(S.l0(4) - 0.2, S.l0(5) + 3, 0.5)
    for j in range(5):   # birds flying to the trees
        bx = 300 + j * 150 + (S.lt - S.l0(4)) * 60; by = 500 + 30 * math.sin(j * 2)
        fl = 18 * math.sin(S.t * 9 + j)
        cv.line([(bx - 24, by - fl), (bx, by), (bx + 24, by - fl)], (0.02, 0.02, 0.04), 5, kb)
    cv.done(); return img

def sc_mond(S, tl):
    cv_t[0] = S.t
    img = bg(S, 0, 0.7); cv = C(img)
    k = eio((S.lt - S.l0(1) - 0.3) / 1.3)
    cv.image(moon_s(), W / 2, 520, 300 / (250 / 1.04))
    c = cv.c; c.save(); c.new_path(); c.arc(W / 2, 520, 302, 0, 2 * math.pi); c.clip()
    g = cairo.LinearGradient(W / 2 + 350 - 1000 * k, 0, W / 2 + 650 - 1000 * k, 0)
    g.add_color_stop_rgba(0, 0, 0, 0.02, 0.0); g.add_color_stop_rgba(1, 0, 0, 0.02, 0.0)
    c.restore()
    cv.circle(W / 2, 520, 303, fill=(0.0, 0.0, 0.02), a=0.93 * k)
    cv.pill(W / 2, 110, "LICHT VOM MOND: ≈ 1,3 SEKUNDEN", 42, CREAM, INK, a=S.k(S.l0(1) - 0.2, 0.3))
    cv.done(); return img

PLAN = [("Venus", (0.9, 0.8, 0.6), (1, 0.9, 0.7), 330, 280, 0.2), ("Mars", (0.8, 0.35, 0.2), (0.6, 0.25, 0.15), 700, 420, 0.3),
        ("Jupiter", (0.85, 0.72, 0.55), (0.65, 0.45, 0.3), 1080, 250, 1.3), ("Saturn", (0.9, 0.8, 0.55), (0.75, 0.65, 0.45), 1420, 380, 2.5),
        ("Neptun", (0.35, 0.5, 0.9), (0.25, 0.35, 0.8), 1700, 230, 8.0)]
def sc_planeten(S, tl):
    cv_t[0] = S.t
    img = bg(S, 1, 0.8); cv = C(img)
    landscape(cv, y0=900, lights=0.5)
    # planet i fades when its line is spoken (Venus+Mars line 2, Jupiter 3, Saturn 4, Neptun 5)
    fades = [S.w(2, "verschwinden") + 0.3, S.w(2, "ersten") + 0.3, S.w(3, "Stunde") + 0.2, S.w(4, "zweieinhalb") + 0.3, S.w(5, "acht") + 0.3]
    hours = 0.0
    for j, (nm, c1, c2, x, y, hrs) in enumerate(PLAN):
        a = (1 - clamp((S.lt - fades[j]) / 0.8)) * S.k(0.2 + j * 0.15, 0.5)
        if a > 0.01:
            cv.glow(x, y, 90, c2, 0.6 * a); cv.image(planet_s(nm, c1, c2, 40 + j), x, y, 40 / 190, a=a)
        cv.text(nm.upper(), x, y + 80, 36, "black", WHITE, S.k(0.2 + j * 0.15, 0.5) * (0.35 + 0.65 * a))
        if S.lt > fades[j]: hours = hrs
    counter_box(cv, W / 2, 620, "ZEIT NACH DEM DUNKELWERDEN", ("≈ " + (f"{hours:.1f}".replace(".", ",").replace(",0", "") + " Std.")) if hours else "0 Std.", a=S.k(S.l0(2) - 0.4, 0.4) * (1 - S.k(S.l0(6) - 0.2, 0.4)), wbox=560)
    night_sky(cv, S.k(S.l0(6) - 0.2, 1.0), seed=9, n=300, ymax=800)
    cv.done(); return img

def sc_strom(S, tl):
    cv_t[0] = S.t
    img = bg(S, 2, 0.8); cv = C(img)
    t1, t2 = S.l0(1) - 0.2, S.l0(2) - 0.2
    if S.lt < t1:   # solar panel showing 0 W
        k = S.k(0.2, 0.5)
        c = cv.c; c.save(); c.translate(W / 2, 600); c.transform(cairo.Matrix(1, 0, -0.35, 0.8, 0, 0))
        for i in range(4):
            for j in range(3):
                cv.rrect(-300 + i * 150, -180 + j * 120, -160 + i * 150, -70 + j * 120, 6, fill=(0.08, 0.12, 0.25), a=k, stroke=(0.4, 0.5, 0.8, 0.8))
        c.restore()
        counter_box(cv, W / 2, 200, "LEISTUNG", "0 WATT", RED, k)
    elif S.lt < t2:   # ISS on batteries
        k = S.k(t1, 0.5)
        cx, cy = W / 2, 480
        cv.rrect(cx - 30, cy - 160, cx + 30, cy + 160, 8, fill=(0.8, 0.8, 0.85), a=k)
        for s_ in (-1, 1):
            for q in (0, 1):
                x0 = cx + s_ * (80 + q * 230)
                cv.rrect(min(x0, x0 + s_ * 200), cy - 60, max(x0, x0 + s_ * 200), cy + 60, 4, fill=(0.15, 0.2, 0.45), a=k, stroke=(0.5, 0.6, 0.9, 0.7))
        cv.line([(cx - 520, cy), (cx + 520, cy)], (0.8, 0.8, 0.85), 8, k)
        cv.text("ISS", cx, cy + 220, 50, "black", WHITE, k)
        lvl = 1 - 0.3 * clamp((S.lt - t1) / 4)
        cv.rrect(cx - 120, 850, cx + 120, 930, 14, stroke=(1, 1, 1, 0.8), lw=4, a=k)
        cv.rrect(cx - 110, 860, cx - 110 + 220 * lvl, 920, 8, fill=(0.4, 0.9, 0.4) if lvl > 0.75 else ORANGE, a=k)
        cv.rrect(cx + 124, 875, cx + 136, 905, 3, fill=WHITE, a=k)
    else:
        img2 = space_bg(S.t, 1, drift=(0, 0), dim=0.6); img[:] = img2; cv = C(img)
        night_sky(cv, 1.0, ymax=800)
        landscape(cv, lights=1.0)
        cv.pill(W / 2, 110, "NOCH BRENNEN DIE LICHTER", 44, GOLD, INK, a=S.k(t2 + 0.2, 0.3))
    cv.done(); return img

# ====================================================================== chapter 3
def sc_bahn(S, tl):
    cv_t[0] = S.t
    img = bg(S, 3, 0.6); cv = C(img)
    t1, t3, t5, t6 = (S.l0(i) - 0.3 for i in (1, 3, 5, 7))
    cx, cy, R = W / 2, 560, 330
    if t1 <= S.lt < t3:   # hammer thrower analogy
        k = S.k(t1, 0.4)
        t_rel = S.l0(2) + 0.3
        ang = (S.lt - t1) * 5.0
        hx, hy = W / 2, 620
        cv.circle(hx, hy - 120, 34, fill=CREAM, a=k)
        cv.line([(hx, hy - 85), (hx, hy + 60)], CREAM, 18, k); cv.line([(hx, hy + 60), (hx - 40, hy + 200)], CREAM, 16, k); cv.line([(hx, hy + 60), (hx + 40, hy + 200)], CREAM, 16, k)
        if S.lt < t_rel:
            bx, by = hx + 300 * math.cos(ang), hy - 30 + 110 * math.sin(ang)
            cv.line([(hx, hy - 40), (bx, by)], WHITE, 3, k)
            rel_ang = ang
        else:
            ang0 = (t_rel - t1) * 5.0
            x0, y0 = hx + 300 * math.cos(ang0), hy - 30 + 110 * math.sin(ang0)
            vx, vy = -300 * math.sin(ang0) * 5.0, 110 * math.cos(ang0) * 5.0
            dt = S.lt - t_rel
            bx, by = x0 + vx * dt * 0.5, y0 + vy * dt * 0.5
            cv.line([(x0, y0), (bx, by)], GOLD, 4, 0.6, dash=[12, 10])
        cv.circle(bx, by, 26, fill=(0.6, 0.6, 0.65), a=k)
        cv.done(); return img
    # top-down orbit: before t3 still orbiting, from t3 released along the tangent
    cv.circle(cx, cy, 60, stroke=DIM, lw=3, a=0.5, dash=[8, 8])
    planets = [(0.55, (0.8, 0.35, 0.2), 1.7), (1.0, None, 1.0), (1.55, (0.85, 0.72, 0.55), 0.6), (2.1, (0.9, 0.8, 0.55), 0.4)]
    rel = t3 if S.lt >= t3 else None
    for rr_, col, sp in planets:
        r = R * rr_
        cv.circle(cx, cy, r, stroke=(1, 1, 1), lw=2, a=0.18, dash=[10, 10])
        ang0 = (min(S.lt, t3) if True else S.lt) * 0.4 * sp + rr_ * 3
        if S.lt < t3:
            px, py = cx + r * math.cos(ang0), cy + r * math.sin(ang0)
        else:
            dt = S.lt - t3
            v = r * 0.4 * sp * 0.3
            tx, ty = -math.sin(ang0), math.cos(ang0)
            x0, y0 = cx + r * math.cos(ang0), cy + r * math.sin(ang0)
            px, py = x0 + tx * v * dt, y0 + ty * v * dt
            if col is None or S.lt > t5: cv.line([(x0, y0), (px, py)], CYAN if col is None else col, 3, 0.5, dash=[10, 10])
        if col is None:
            earth(cv, px, py, 34)
            ma = S.t * 2.5
            cv.image(moon_s(), px + 70 * math.cos(ma), py + 70 * math.sin(ma), 10 / (250 / 1.04))
            if S.lt > t6: cv.text("ERDE + MOND", px, py - 70, 30, "black", WHITE, S.k(t6, 0.4))
        elif S.lt < t3 or S.lt > t5 - 0.6:
            cv.circle(px, py, 14, fill=col, a=1 if S.lt < t3 else S.k(t5 - 0.6, 0.4))
    cv.pill(W / 2, 110, "≈ 30 KM/S · ÜBER 100'000 KM/H", 42, GOLD, INK, a=S.kio(S.w(3, "30") - 0.3, t5, 0.3))
    cv.pill(W / 2, 110, "JEDER IN SEINE RICHTUNG", 42, WHITE, INK, a=S.kio(t5 + 0.2, t6, 0.3))
    cv.pill(W / 2, 110, "DER MOND BLEIBT BEI UNS", 42, CYAN, INK, a=S.k(t6 + 0.2, 0.3))
    cv.done(); return img

def sc_spuer(S, tl):
    cv_t[0] = S.t
    img = bg(S, 0, 0.7); cv = C(img)
    t3 = S.l0(3) - 0.3
    if S.lt < t3:
        rot = S.t * 0.4
        cv.image(art.earth_s(), W / 2, 540, 300 / EARTH_R, rot=rot * 0.05)
        cv.circle(W / 2, 540, 303, fill=(0.0, 0.0, 0.03), a=0.55)
        cv.glow(W / 2 + 120, 440, 40, (1, 0.8, 0.4), 0.4); cv.glow(W / 2 - 80, 600, 30, (1, 0.8, 0.4), 0.35)
        cv.pill(W / 2, 110, "KEIN RUCK · TAG = 24 STUNDEN", 42, WHITE, INK, a=S.kio(0.2, S.l0(2), 0.3))
        cv.pill(W / 2, 110, "NUR NIE WIEDER HELL", 44, GOLD, INK, a=S.k(S.l0(2) - 0.2, 0.3))
    else:
        k = S.k(t3, 0.5)
        x0, x1 = 200, 1720
        earth(cv, x0, 540, 40, k, dark=0.5)
        cv.glow(x1, 540, 60, (1, 0.6, 0.4), k); cv.circle(x1, 540, 14, fill=(1, 0.75, 0.6), a=k)
        cv.text("PROXIMA CENTAURI", x1, 470, 32, "black", WHITE, k, anchor="r")
        cv.line([(x0 + 60, 540), (x1 - 40, 540)], CREAM, 3, k, dash=[14, 10])
        ph = clamp((S.lt - S.l0(4)) / 6)
        cv.circle(lerp(x0 + 60, x1 - 40, ph * 0.6), 540, 8, fill=CYAN, a=k * S.k(S.l0(4), 0.3))
        cv.text("≈ 4,2 LICHTJAHRE", W / 2, 610, 38, "black", CREAM, k)
        counter_box(cv, W / 2, 260, "REISEZEIT DER ERDE", "≈ 40'000 JAHRE", GOLD, S.k(S.w(4, "zehntausende") - 0.2, 0.4), wbox=560)
    cv.done(); return img

# ====================================================================== chapter 4
def sc_woche(S, tl):
    cv_t[0] = S.t
    img = bg(S, 2, 0.5); cv = C(img)
    t2, t3 = S.l0(2) - 0.3, S.l0(3) - 0.3
    if t2 <= S.lt < t3:   # tea cup in a fridge
        k = S.k(t2, 0.4)
        cv.rrect(660, 180, 1260, 940, 30, fill=(0.85, 0.9, 0.95), a=0.95 * k)
        cv.rrect(690, 210, 1230, 910, 18, fill=(0.6, 0.75, 0.85), a=k)
        cv.line([(690, 560), (1230, 560)], (0.9, 0.95, 1), 6, k)
        cx, cy = W / 2, 470
        cv.rrect(cx - 90, cy - 70, cx + 90, cy + 80, 30, fill=WHITE, a=k); cv.circle(cx + 110, cy, 40, stroke=WHITE, lw=14, a=k)
        steam = 1 - clamp((S.lt - t2) / 4)
        for j in range(3):
            pts = [(cx - 40 + j * 40 + 12 * math.sin(S.t * 3 + yy / 18 + j), cy - 90 - yy) for yy in range(0, 120, 8)]
            cv.line(pts, WHITE, 6, 0.6 * steam * k)
        thermo(cv, 1500, 720, 400, lerp(70, 20, clamp((S.lt - t2) / 4)), tmin=-20, tmax=90, a=k)
    else:
        days = 0.0 if S.lt < t3 else 7 * eio((S.lt - t3) / 3.0)
        temp = lerp(15, -18, days / 7)
        thermo(cv, 760, 740, 540, temp, tmin=-100, tmax=40, a=S.k(0.3, 0.5))
        counter_box(cv, 1300, 400, "TAGE OHNE SONNE", f"{days:.0f}", a=S.k(0.3, 0.5))
        cv.pill(W / 2, 110, "OZEANE SPEICHERN WÄRME", 42, CYAN, INK, a=S.kio(S.l0(1) - 0.2, t2, 0.3))
        cv.pill(W / 2, 110, "WIE EINE SONNENFINSTERNIS – OHNE ENDE", 40, WHITE, INK, a=S.k(S.l0(4) - 0.2, 0.3))
    cv.done(); return img

def plant(cv, x, y, s, wilt, a=1.0):
    col = (lerp(0.25, 0.4, wilt), lerp(0.7, 0.3, wilt), lerp(0.3, 0.15, wilt))
    top = (x + 60 * wilt * s, y - 200 * s * (1 - 0.45 * wilt))
    cv.line([(x, y), ((x + top[0]) / 2, (y + top[1]) / 2 - 20 * s), top], col, 10 * s, a)
    for j, (dx, dy) in enumerate(((-1, 0.4), (1, 0.6), (-1, 0.8))):
        bx, by = lerp(x, top[0], dy), lerp(y, top[1], dy)
        c = cv.c; c.save(); c.translate(bx, by); c.rotate(dx * (0.5 + 1.0 * wilt)); c.scale(1, 0.45)
        cv.circle(dx * 50 * s, 0, 50 * s, fill=col, a=a); c.restore()

def sc_pflanzen(S, tl):
    cv_t[0] = S.t
    img = space_bg(S.t, 1, drift=(0, 0), dim=0.5); cv = C(img)
    t1, t2, t4 = S.l0(1) - 0.3, S.l0(2) - 0.3, S.l0(4) - 0.3
    landscape(cv, y0=800, col=(0.05, 0.07, 0.07))
    if S.lt < t4:
        wilt = eio((S.lt - t1) / 3)
        for j in range(5): plant(cv, 330 + j * 170, 820, 1.25 + 0.15 * math.sin(j), wilt)
        # tree
        k = S.k(t2, 0.5)
        tx = 1450
        cv.rrect(tx - 34, 520, tx + 34, 830, 10, fill=(0.35, 0.22, 0.12), a=k)
        tw = eio((S.lt - t2 - 3) / 3)
        cv.circle(tx, 420, 210, fill=(lerp(0.15, 0.35, tw), lerp(0.45, 0.3, tw), lerp(0.2, 0.2, tw)), a=k)
        for p in np.random.default_rng(1).random((40, 2)):
            cv.circle(tx - 180 + p[0] * 360, 250 + p[1] * 320, 6, fill=(0.9, 0.95, 1), a=k * tw * 0.8)
        cv.pill(W / 2, 110, "KEINE FOTOSYNTHESE", 44, RED, WHITE, a=S.kio(0.2, t2, 0.3))
        cv.pill(W / 2, 110, "ZUCKERVORRAT, ABER KALT", 42, WHITE, INK, a=S.kio(t2 + 0.3, S.l0(3) - 0.2, 0.3))
        cv.pill(W / 2, 110, "DIE NAHRUNGSKETTE ZERFÄLLT", 42, GOLD, INK, a=S.k(S.l0(3) - 0.2, 0.3))
    else:
        k = S.k(t4, 0.5)
        cv.text("O₂", W / 2, 440, 220, "black", CYAN, k)
        cv.pill(W / 2, 640, "REICHT FÜR VIELE TAUSEND JAHRE", 44, CYAN, INK, a=S.k(S.w(4, "tausend") - 0.3, 0.3))
    cv.done(); return img

def sc_wetter(S, tl):
    cv_t[0] = S.t
    img = space_bg(S.t, 3, drift=(0, 0), dim=0.4); cv = C(img)
    t1, t2 = S.l0(1) - 0.3, S.l0(2) - 0.3
    snow_amt = S.k(0.3, 1.0) * (1 - 0.85 * S.k(S.w(1, "Schnee") + 0.5, 2.0))
    landscape(cv, y0=760, snow=S.k(0.8, 4.0) * 0.7)
    for p in np.random.default_rng(6).random((260, 3)):
        y = (p[1] * 1200 + S.lt * (60 + 60 * p[2])) % 1100 - 20
        x = p[0] * W + 20 * math.sin(S.t + p[2] * 10)
        cv.circle(x, y, 2 + 3 * p[2], fill=WHITE, a=0.8 * snow_amt)
    if S.lt > t2:   # pond freezing
        k = S.k(t2, 0.5); f = eio((S.lt - t2 - 0.8) / 2.5)
        c = cv.c; c.save(); c.translate(W / 2, 800); c.scale(1, 0.22)
        cv.circle(0, 0, 420, fill=(lerp(0.05, 0.7, f), lerp(0.15, 0.85, f), lerp(0.3, 0.95, f)), a=k); c.restore()
        cv.text("TEICH: TAGE · SEE: WOCHEN BIS MONATE", W / 2, 120, 40, "black", ICE, k)
    else:
        cv.pill(W / 2, 110, "NUR NOCH SCHNEE", 44, WHITE, INK, a=S.kio(S.w(0, "schneit") - 0.3, t1 + 0.6, 0.3))
        cv.pill(W / 2, 110, "KAUM NOCH VERDUNSTUNG", 42, CYAN, INK, a=S.kio(t1 + 0.8, t2, 0.3))
    cv.done(); return img

# ====================================================================== chapter 5
def sc_jahr(S, tl):
    cv_t[0] = S.t
    img = space_bg(S.t, 0, drift=(0, 0), dim=0.5); cv = C(img)
    landscape(cv, y0=900, snow=0.75)
    k = eio((S.lt - S.l0(1) + 0.3) / 2.5)
    thermo(cv, 760, 740, 520, lerp(-18, -73, k), tmin=-100, tmax=40, a=S.k(0.2, 0.5))
    counter_box(cv, 1300, 380, "OHNE SONNE", "1 JAHR", a=S.k(0.3, 0.5))
    cv.pill(1300, 560, "KÄLTER ALS DER ANTARKTISCHE WINTER", 34, ICE, INK, a=S.k(S.l0(2) - 0.2, 0.3))
    cv.done(); return img

def vent_bg(S):
    return gradient_bg((0.01, 0.03, 0.08), (0.0, 0.01, 0.03))

def draw_vent(cv, S, k, vx=W / 2, vy=640):
    c = cv.c; c.new_path(); c.move_to(0, H)
    for x in range(0, W + 41, 40): c.line_to(x, vy + 140 + 25 * math.sin(x / 150))
    c.line_to(W, H); c.close_path(); cv.src((0.08, 0.07, 0.07), k); c.fill()
    c = cv.c; c.new_path(); c.move_to(vx - 160, vy + 200); c.line_to(vx - 40, vy); c.line_to(vx + 40, vy); c.line_to(vx + 160, vy + 200); c.close_path(); cv.src((0.15, 0.12, 0.1), k); c.fill()
    for j in range(30):
        ph = (S.t * 0.25 + j / 30) % 1
        cv.glow(vx + 30 * math.sin(j * 2 + S.t) * ph, vy - ph * 500, 40 + 80 * ph, (0.95, 0.5, 0.2) if ph < 0.3 else (0.4, 0.4, 0.45), 0.35 * (1 - ph) * k)
    for j in range(14):   # tube worms
        x = vx - 260 + j * 38
        if abs(x - vx) < 60: continue
        y0_ = vy + 170 + 10 * math.sin(j)
        cv.line([(x, y0_ + 40), (x + 6 * math.sin(S.t + j), y0_ - 60)], (0.9, 0.9, 0.85), 10, k)
        cv.circle(x + 6 * math.sin(S.t + j), y0_ - 64, 12, fill=(0.9, 0.2, 0.15), a=k)
    cx = vx + 280 + 30 * math.sin(S.t * 0.7)   # a crab
    cv.circle(cx, vy + 175, 26, fill=(0.95, 0.85, 0.8), a=k)
    for s_ in (-1, 1): cv.line([(cx + s_ * 20, vy + 175), (cx + s_ * 50, vy + 155)], (0.95, 0.85, 0.8), 6, k)

def sc_ozean(S, tl):
    cv_t[0] = S.t
    img = vent_bg(S); cv = C(img)
    k = S.k(0.2, 0.6)
    # ice layer + snow surface
    ice_h = lerp(40, 150, eio(S.lt / 4))
    cv.rrect(-10, 0, W + 10, ice_h, 0, fill=(0.75, 0.86, 0.95), a=k)
    for x in range(0, W, 120): cv.line([(x, ice_h), (x + 60, ice_h * 0.6)], (0.9, 0.95, 1), 3, 0.5 * k)
    cv.text("EIS", 140, ice_h / 2 + 10, 40, "black", (0.1, 0.2, 0.35), k, shadow=0)
    cv.pill(W / 2, ice_h + 80, "WIE EINE DECKE", 42, ICE, INK, a=S.kio(S.l0(1) - 0.2, S.l0(3) - 0.2, 0.3))
    cv.text("FLÜSSIGES WASSER", 420, 420, 46, "black", CYAN, S.kio(S.l0(2) - 0.2, S.l0(3), 0.4))
    kv = S.k(S.l0(3) - 0.3, 0.8)
    draw_vent(cv, S, kv)
    cv.pill(W / 2, ice_h + 80, "LEBEN OHNE SONNE", 42, GOLD, INK, a=S.k(S.l0(3) - 0.2, 0.3))
    cv.done(); return img

def sc_menschen(S, tl):
    cv_t[0] = S.t
    t2, t3 = S.l0(2) - 0.3, S.l0(3) - 0.3
    img = space_bg(S.t, 1, drift=(0, 0), dim=0.5); cv = C(img)
    night_sky(cv, 0.8, ymax=800)
    landscape(cv, y0=860, snow=0.7)
    if S.lt < t2:
        astronaut(cv, W / 2, 700, 1.2, a=S.k(0.2, 0.5))
        cv.pill(W / 2, 110, "EXTREM SCHWER", 44, RED, WHITE, a=S.k(S.l0(1) - 0.2, 0.3))
    elif S.lt < t3:   # geothermal Iceland
        k = S.k(t2, 0.5)
        for j in range(3):
            x = 700 + j * 260
            for q in range(20):
                ph = (S.t * 0.3 + q / 20) % 1
                cv.glow(x + 20 * math.sin(q + S.t), 820 - ph * 400, 40 + 60 * ph, (0.85, 0.85, 0.9), 0.25 * (1 - ph) * k)
        c = cv.c; c.save(); c.translate(1400, 840); c.scale(1, 0.75); cv.circle(0, 0, 160, fill=(0.85, 0.9, 0.95), a=0.4 * k); c.restore()
        cv.glow(1400, 800, 200, (1, 0.8, 0.5), 0.5 * k)
        cv.pill(W / 2, 110, "ERDWÄRME · ISLAND", 44, GOLD, INK, a=k)
    else:   # bunker with grow lamps
        k = S.k(t3, 0.5)
        cv.rrect(460, 380, 1460, 800, 30, fill=(0.08, 0.08, 0.1), a=0.95 * k, stroke=(0.5, 0.5, 0.55, 0.8), lw=4)
        for j in range(5):
            lx = 580 + j * 190
            cv.rrect(lx - 60, 420, lx + 60, 440, 6, fill=(0.9, 0.3, 0.9), a=k)
            cv.glow(lx, 500, 120, (0.9, 0.4, 0.9), 0.35 * k)
            plant(cv, lx, 780, 0.9, 0.0, k)
        cv.pill(W / 2, 110, "ATOMSTROM + PFLANZENLAMPEN", 42, WHITE, INK, a=k)
    cv.done(); return img

# ====================================================================== chapter 6
def sc_ferne(S, tl):
    cv_t[0] = S.t
    img = bg(S, 2, 0.7); cv = C(img)
    t2, t4, t6, t8 = S.l0(2) - 0.3, S.l0(4) - 0.3, S.l0(7) - 0.3, S.l0(9) - 0.3
    if S.lt < t8:
        fr = eio((S.lt - 0.3) / 6)
        cv.image(art.earth_s(), 760, 540, 300 / EARTH_R, a=1 - fr)
        cv.image(iceearth_s(), 760, 540, 300 / EARTH_R, a=fr)
        cv.circle(760, 540, 303, fill=(0, 0, 0.03), a=0.5)
        if S.lt > t2:
            ks = S.k(t2, 0.6) * (1 - S.k(t6, 0.5))
            for p in np.random.default_rng(3).random((120, 3)):
                y = (p[1] * 900 + S.lt * 50 * (0.5 + p[2])) % 900 + 90
                cv.circle(400 + p[0] * 720, y, 2 + 3 * p[2], fill=(0.85, 0.95, 1), a=0.6 * ks)
            cv.pill(760, 110, "SAUERSTOFF + STICKSTOFF ALS SCHNEE", 38, ICE, INK, a=S.kio(S.l0(3) - 0.3, t4, 0.3))
        if S.lt > t4:
            thermo(cv, 1450, 720, 500, lerp(-73, -240, eio((S.lt - t4) / 2.5)), a=S.k(t4, 0.5))
        cv.pill(760, 110, "ERDINNERES: ≈ 5000 °C", 42, ORANGE, INK, a=S.kio(S.l0(6) - 0.2, t6, 0.3))
        cv.pill(760, 110, "ALLEIN IM WELTALL", 44, WHITE, INK, a=S.kio(t6 + 0.2, t8, 0.3))
    else:   # rogue planets drifting
        k = S.k(t8, 0.6)
        for p in np.random.default_rng(12).random((14, 4)):
            x = (p[0] * W + (S.lt - t8) * (20 + 40 * p[2])) % (W + 200) - 100
            y = 150 + p[1] * 780; r = 14 + 50 * p[3] ** 2
            cv.circle(x, y, r, fill=(0.12 + 0.1 * p[2], 0.14, 0.2 + 0.1 * p[3]), a=k, stroke=(0.5, 0.6, 0.8, 0.5), lw=2)
        cv.pill(W / 2, 110, "EINZELGÄNGER-PLANETEN", 44, GOLD, INK, a=k)
        cv.pill(W / 2, 980, "MILLIARDEN IN DER MILCHSTRASSE?", 40, WHITE, INK, a=S.k(S.l0(10) - 0.2, 0.3))
    cv.done(); return img

# ====================================================================== wrap-up
def sc_fazit(S, tl):
    cv_t[0] = S.t
    k = eio((S.lt - 0.2) / 2.0)
    img = bg(S, 1, 0.6); cv = C(img)
    sun(cv, 640, 540, 230 * (0.4 + 0.6 * k), k)
    earth(cv, 1450, 540, 90)
    cv.glow(1400, 540, 200, (1, 0.9, 0.6), 0.15 * k)
    cv.pill(W / 2, 110, "NOCH ≈ 5 MILLIARDEN JAHRE", 44, GOLD, INK, a=S.kio(S.l0(2) - 0.2, S.l0(4) - 0.2, 0.3))
    kb = S.k(S.w(6, "Kommentare") - 0.4, 0.5)
    if kb > 0:
        c = cv.c; c.save(); c.translate(W / 2, 135); c.scale(back(kb), back(kb))
        cv.rrect(-560, -50, 560, 50, 50, fill=WHITE, a=kb); c.new_path(); c.move_to(-460, 40); c.line_to(-490, 90); c.line_to(-410, 45); cv.src(WHITE, kb); c.fill()
        cv.text("WAS MACHST DU IN DEN LETZTEN 8 MINUTEN?", 0, 0, 40, "black", INK, kb, shadow=0); c.restore()
    cv.done(); return img

def sc_ende(S, tl):
    cv_t[0] = S.t
    img = bg(S, 0, 0.5); cv = C(img)
    sun(cv, W / 2, 1500, 700, 0.9)
    k = S.k(0.2, 0.8)
    cv.text("astroox", W / 2, 140, 64, "black", WHITE, k, track=10)
    cv.text("JEDEN TAG EIN WELTALL-FAKT", W / 2, 205, 30, "xb", GOLD, k, track=6)
    cv.fade((0, 0, 0), eio((S.lt - S.dur + 1.2) / 1.2))
    cv.done(); return img

def sc_default(S, tl):
    img = bg(S, 0); cv = C(img); cv.text(S.d["scene"], W / 2, H / 2, 60); cv.done(); return img

SCENES = {"hook": sc_hook, "teaser": sc_teaser, "__title": sc_title, "__card": sc_card, "acht": sc_acht, "schwer": sc_schwer,
          "dunkel": sc_dunkel, "mond": sc_mond, "planeten": sc_planeten, "strom": sc_strom, "bahn": sc_bahn, "spuer": sc_spuer,
          "woche": sc_woche, "pflanzen": sc_pflanzen, "wetter": sc_wetter, "jahr": sc_jahr, "ozean": sc_ozean, "menschen": sc_menschen,
          "ferne": sc_ferne, "fazit": sc_fazit, "ende": sc_ende, "__default": sc_default}

def overlay(cv, tl, t):
    seg = max((s for s in tl["segs"] if s["start"] <= t), key=lambda s: s["start"], default=None)
    if seg and seg["scene"] in ("__title", "__card", "ende"): return
    cv.text("astroox", W - 60, H - 46, 26, "black", WHITE, 0.35, anchor="r", shadow=0.4, track=3)
