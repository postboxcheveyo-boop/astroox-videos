"""Szenen: Was wäre, wenn der Mond heute Nacht verschwindet?"""
import math, sys, json, os
import numpy as np, cv2, cairocffi as cairo
sys.path.insert(0, "/home/claude/fx/long"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
KARTE = json.load(open(f"{HERE}/karte.json"))
def sp(S, region=0, dim=.6): return space_bg(S.t, region, drift=(3, 1), dim=dim)
def jahre(m): return "HEUTE" if m < .5 else f"+{m:.0f} MIO. JAHRE"

# ====================================================================== Einstieg
def lake(S, full, blink=0.0):
    """Nachtsee mit Dorf; full: 1 = Vollmond, 0 = weg"""
    img = mix(starnight(S.t), moonnight(), full); cv = Canvas(img)
    moon(cv, 960, 350, 170, full, glow=1.3)
    hills(cv, 700, 60, (.05 + .05 * full, .07 + .06 * full, .12 + .10 * full), .6); hills(cv, 745, 30, (.03 + .03 * full, .045 + .04 * full, .08 + .06 * full), 2.2)
    for j in range(9): house(cv, 260 + j * 62 + (j % 3) * 9, 762, 50, 44 + 14 * (j % 3))
    poly(cv, [(395, 762), (395, 660), (412, 590), (429, 660), (429, 762)], (.05, .06, .1))
    cv.c.rectangle(0, 760, W, H - 760); cv.src((.03 + .07 * full, .05 + .10 * full, .10 + .17 * full)); cv.c.fill()
    for j in range(34):      # Spiegelung
        y = 772 + j * 9; w = (26 + 5 * j) * (.6 + .4 * math.sin(j * 2.1 + S.t * 2.2)); cv.line([(960 - w + 14 * math.sin(j * 1.7 + S.t), y), (960 + w + 14 * math.sin(j * 1.7 + S.t), y)], (.95, .95, .85), 4, .62 * full)
        if j < 9: cv.line([(285 + j * 62, 770), (285 + j * 62 + 4 * math.sin(S.t * 2 + j), 800)], (1, .8, .4), 8, .25)
    return img, cv
def sc_hook(S, tl):
    tb, t2 = S.w(0, "blinzelst") + .1, S.l0(2) - .3
    if S.lt < t2:
        b = eio((S.lt - tb) / .28) * (1 - eio((S.lt - tb - .42) / .35)); img, cv = lake(S, 0.0 if S.lt > tb + .35 else 1.0)
        for q in (-1, 1):
            c = cv.c; c.new_path(); e = H / 2 + q * (H / 2 + 260) * (1 - b)
            c.move_to(0, 540 + q * 800); c.line_to(0, e); c.curve_to(W * .3, e - q * 150 * (1 - b), W * .7, e - q * 150 * (1 - b), W, e); c.line_to(W, 540 + q * 800); c.close_path(); cv.src((.015, .012, .02)); c.fill()
        k = S.kio(S.l0(1) + .2, t2 - .2, .4); cv.circle(960, 350, 170, stroke=(.8, .85, 1), lw=4, a=.6 * k, dash=[14, 14]); cv.text("?", 960, 350, 170, "black", (.8, .85, 1), .7 * k)
    else:
        u = S.lt - t2; off = S.w(2, "ruhig") + 0.45 - t2; g = 1 - eio((u - off) / .6); img = sp(S, 0); cv = Canvas(img)
        wob = (1 - g) * 13 * math.sin((u - off) * 2.0) if u > off else 0
        globe(cv, 800, 520, 235, "erde", 10 + S.t * 9, 23.5 + wob); axis(cv, 800, 520, 235, 23.5 + wob)
        for j in range(5): cv.circle(800, 520, 320 + j * 85 + 10 * math.sin(S.t * 2 - j), stroke=(.6, .75, 1), lw=3, a=.22 * g * S.k(t2, .6))
        moon(cv, 1420, 360, 80, g, glow=.8); cv.line([(1340, 385), (1060, 470)], CREAM, 4, .6 * g, dash=[16, 12])
        pill(cv, "DER MOND HÄLT DIE ERDE RUHIG", S.kio(t2 + .4, t2 + off, .3)); pill(cv, "UND JETZT?", S.k(t2 + off + .5, .3), RED)
    cv.done(); return img
def sc_teaser(S, tl):
    t1, t2, t3 = S.l0(1) - .2, S.l0(2) - .2, S.l0(3) - .2; img = sp(S, 2); cv = Canvas(img)
    if S.lt < t3:
        k = eio((S.lt - .6) / (t1 + 2.6 - .6)); tl_ = lerp(23.5, 85, k)
        sun(cv, 1900, 520, 250); globe(cv, 820, 520, 250, "erde", 20 + S.t * 10, tl_, light=(1, 0, .25)); axis(cv, 820, 520, 250, tl_, label=None); cv.text("NORDPOL", 820 + math.sin(math.radians(tl_)) * 340 + 10, 520 - math.cos(math.radians(tl_)) * 340 - 44, 32, "black", GOLD)
        cv.arrow(1600, 520, 1290, 520, (1, .85, .4), 8, 30, S.k(t1 + 1.8, .5))
        box(cv, 300, 330, "ZEIT", jahre(400 * eio((S.lt - .6) / (t1 + 2))), a=S.k(.5, .4), w=470, size=50)
        pill(cv, "HAT DAS LEBEN DANN EINE CHANCE?", S.k(t2 + .2, .3), WHITE)
    else:
        x0, x1, y = 260, 1660, 520; k = eio((S.lt - t3 - .2) / 2.2); bk = eio((S.lt - S.w(3, "Los")) / 1.2); u = k * (1 - bk)
        cv.line([(x0, y), (x1, y)], CREAM, 6, S.k(t3, .4))
        for j, s in enumerate(("HEUTE NACHT", "100 JAHRE", "1 MIO. JAHRE", "500 MIO. JAHRE")):
            x = lerp(x0, x1, j / 3); cv.circle(x, y, 13, fill=CREAM, a=S.k(t3 + .1 * j, .3)); cv.text(s, x, y + 70, 32, "black", GOLD if j == 0 and bk > .5 else WHITE, S.k(t3 + .1 * j, .3))
        x = lerp(x0, x1, u); cv.glow(x, y, 120, CYAN, .7); globe(cv, x, y, 62, "erde", S.t * 60 + u * 900, 23.5 + 15 * math.sin(u * 9))
    cv.done(); return img
def sc_title(S, tl):
    img = sp(S, 1, .7); cv = Canvas(img); g = 1 - eio((S.lt - .9) / 1.8)
    moon(cv, W / 2, 530, 310, .9 * g + .04, glow=g); cv.circle(W / 2, 530, 310, stroke=DIM, lw=3, a=.5 * (1 - g), dash=[12, 12])
    k1, k2, k3 = S.k(.5, .7), S.k(.8, .7), S.k(1.3, .6); cv.fade((0, 0, 0), .25)
    cv.text("WAS WÄRE, WENN DER MOND", W / 2, 450 + 30 * (1 - k1), 86, "black", WHITE, k1, track=2); cv.text("HEUTE NACHT VERSCHWINDET?", W / 2, 565 + 30 * (1 - k2), 100, "black", GOLD, k2, track=2)
    cv.line([(W / 2 - 330 * k3, 650), (W / 2 + 330 * k3, 650)], CREAM, 3, .7 * k3); cv.text("astroox", W / 2, 710, 40, "xb", CREAM, k3 * .9, track=8)
    cv.fade((0, 0, 0), eio((S.lt - S.dur + .5) / .5)); cv.done(); return img
def sc_card(S, tl):
    k = S.d["chapter"]; img = space_bg(S.t, k % 4, drift=(30, 6), dim=.7); cv = Canvas(img)
    cv.fade((0, 0, 0), .35 + .65 * (1 - eo(S.lt / .5))); k1, k2, k3 = S.k(.2, .6), S.k(.4, .7), S.k(.5, 1.0)
    for j in range(7):       # der Mond nimmt von Kapitel zu Kapitel ab
        ph = .5 + .46 * j / 6; moon(cv, W / 2 + (j - 3) * 120, 300, 40, k1 * (1 if j == k - 1 else .28), phase=ph, glow=.8 if j == k - 1 else 0)
    cv.text(f"KAPITEL {k}", W / 2, 440, 38, "black", GOLD, k1, track=10); cv.text(S.d["title"], W / 2, 545, 96, "black", WHITE, k2, scale=lerp(.96, 1.02, k2 * .6 + .4 * S.lt / S.dur))
    cv.line([(W / 2 - 280 * k3, 630), (W / 2 + 280 * k3, 630)], GOLD, 3, .8 * k3); cv.fade((0, 0, 0), eio((S.lt - S.dur + .45) / .45)); cv.done(); return img

# ====================================================================== 1 Die erste Nacht
def feldweg(S, full, walk):
    img = mix(starnight(S.t, .7), moonnight(), full); cv = Canvas(img); L = .25 + .75 * full
    moon(cv, 1500, 240, 85, full, glow=1.4)
    hills(cv, 640, 35, tuple(v * L for v in (.13, .20, .22)), 1.0); poly(cv, [(0, 660), (W, 640), (W, H), (0, H)], tuple(v * L for v in (.15, .23, .20)))
    poly(cv, [(930, 655), (985, 655), (1400, H), (350, H)], tuple(v * L for v in (.42, .40, .34)))
    if full > .02:
        for pts in ([(520, 800), (552, 800), (200, 960), (90, 950)], [(1000, 845), (1024, 845), (800, 985), (755, 975)]): poly(cv, pts, (.02, .04, .06), .55 * full)
        cv.c.save(); cv.c.translate(110, 960); cv.c.scale(1.5, .45); cv.circle(0, 0, 100, fill=(.02, .04, .06), a=.55 * full); cv.c.restore()
        cv.circle(772, 987, 20, fill=(.02, .04, .06), a=.55 * full)
    dk = tuple(v * L for v in (.07, .11, .13)); tree(cv, 536, 800, 1.35, dk); person(cv, 1012, 846, 1.1, tuple(v * L for v in (.10, .12, .20)), walk=S.t * 5 if walk else 0)
    return img, cv
def sc_nacht(S, tl):
    t1, t2, t3 = S.l0(1) - .3, S.l0(2) - .3, S.l0(3) - .3
    if S.lt < t1: img, cv = feldweg(S, 1 - eio((S.lt - S.w(0, "Richtig")) / 1.0), True)
    elif S.lt < t2:
        img = sp(S, 3); cv = Canvas(img); u = S.lt - t1 - .9; ph = clamp(u / 2.56); x0, x1, y = 420, 1500, 500; g = 1 if u < 0 else 0
        globe(cv, x1, y, 120, "erde", 10 + S.t * 8, 23.5, light=(-1, .1, .3)); moon(cv, x0, y, 70, 1.0 * g, glow=1); cv.circle(x0, y, 70, stroke=DIM, lw=3, a=.6 * (1 - g), dash=[10, 10])
        xs = lerp(x0 + 75, x1 - 125, ph)
        if ph < 1:
            for j in range(26):
                x = lerp(x0 + 75, x1 - 125, (j / 26 + S.t * .4) % 1)
                if x > xs or u < 0: cv.circle(x, y + 22 * math.sin(j * 1.9), 5, fill=(1, .97, .8), a=.85)
            cv.glow(xs, y, 60, (1, .95, .8), .6 if u > 0 else 0)
        box(cv, W / 2, 270, "LICHT VOM MOND ZUR ERDE", f"{1.28 * ph:.1f} SEKUNDEN".replace(".", ","), a=S.k(t1 + .2, .3), w=560); note(cv, "384'400 KM  ·  NICHT MASSSTABSGETREU", y=700, a=S.k(t1 + .5, .4))
    elif S.lt < t3:
        img = starnight(S.t, .5); cv = Canvas(img); k = S.k(t2, .4); cv.text("VOLLMOND", 560, 270, 40, "black", WHITE, k); cv.text("KEIN MOND", 1360, 270, 40, "black", WHITE, k); moon(cv, 560, 170, 42, k)
        n = eo((S.lt - S.w(2, "hundertmal") + 1.0 if False else S.lt - t2 - .6) / 2.2) * 100
        for j in range(100):
            x, y = 560 + (j % 10 - 4.5) * 46, 350 + (j // 10) * 46; cv.circle(x, y, 17, stroke=DIM, lw=2, a=.4 * k)
            if j < n: cv.circle(x, y, 17, fill=(1, .95, .75)); cv.glow(x, y, 34, (1, .95, .7), .25)
        cv.circle(1360, 557, 17, fill=(1, .95, .75), a=k); pill(cv, "RUND 100-MAL HELLER", S.k(S.w(2, "100") - .1, .3), x=960, y=160)
    else: img, cv = feldweg(S, 1 - eio((S.lt - S.w(3, "Jetzt") + .2) / .5), S.lt < S.l0(4) - .2)
    cv.done(); return img
def sc_sterne(S, tl):
    t1, t2, t3 = S.l0(1) - .3, S.l0(2) - .3, S.l0(3) - .3
    if S.lt < t1 or S.lt >= t3:
        k = eio((S.lt - .5) / 3.0) if S.lt < t1 else 1.0; img = mix(grad((.03, .04, .09), (.07, .09, .17)), starnight(S.t, 1.15), k); cv = Canvas(img)
        if S.lt < t1: hills(cv, 830, 40, NIGHT, .4); person(cv, 760, 830, .9, (.01, .012, .03)); person(cv, 850, 834, .62, (.01, .012, .03)); pill(cv, "TAUSENDE STERNE", S.k(S.w(0, "Tausende"), .4), WHITE)
        else:
            km = S.k(S.w(3, "Aber") - .3, .8); hills(cv, 850, 40, NIGHT, .4, 1 - km); person(cv, 760, 830, .9, (.01, .012, .03), 1 - km)
            c = cv.c; c.save(); c.translate(W / 2, 720); c.rotate(.10 * km * math.sin((S.lt - S.w(3, "Aber")) * 1.5)); c.translate(-W / 2, -720); water(cv, 690 + 420 * (1 - km), S.t, (.04, .11, .20), 1, 26, -200, W + 200, 1500, .7); c.restore()
    elif S.lt < t2:
        img = starnight(S.t, .35); cv = Canvas(img); k = S.k(t1, .4); off = eio((S.lt - t2 + 1.4) / .5)
        poly(cv, [(330, 520), (1960, 180), (1960, 900), (330, 600)], (1, .96, .8), .34 * k * (1 - off)); cv.glow(340, 560, 420, (1, .96, .8), .9 * k * (1 - off)); cv.rrect(210, 480, 345, 640, 22, fill=(.35, .37, .42), a=k); cv.line([(270, 640), (270, 850)], (.35, .37, .42), 22, k); cv.circle(345, 560, 62, fill=(1, .98, .88), a=k * (1 - .8 * off))
        x, y = 1240 + 40 * math.sin(S.t * 1.3), 520 + 30 * math.sin(S.t * 2.1); g = .25 + .75 * off; cv.glow(x, y, 110, (.75, 1, .3), .8 * g * k); cv.circle(x - 10, y, 13, fill=(.15, .12, .1), a=k); cv.circle(x + 8, y, 13, fill=(.8, 1, .35), a=k * g)
        for q in (-1, 1): cv.line([(x - 8, y - 8), (x - 20 + q * 6, y - 34 - 8 * math.sin(S.t * 40))], WHITE, 5, .5 * k)
        cv.text("VOLLMOND", 300, 410, 36, "black", WHITE, k); cv.text("STERN", 1240, 640, 36, "black", WHITE, k)
    else:
        img = mix(grad((.03, .04, .12), (.50, .30, .28)), space_bg(S.t, 1, drift=(0, 0), dim=.7), .35); cv = Canvas(img); hills(cv, 840, 40, NIGHT, 1.4); tree(cv, 330, 850, .9, NIGHT)
        x, y = 700, 600; cv.glow(x, y, 90, (1, 1, .9), .9); cv.circle(x, y, 9, fill=WHITE); cv.line([(x - 45, y), (x + 45, y)], WHITE, 2, .7); cv.line([(x, y - 45), (x, y + 45)], WHITE, 2, .7); cv.text("VENUS", x, y + 85, 42, "black", WHITE, S.k(S.w(2, "Venus") - .1, .3))
        k = S.k(S.w(2, "Und") - .1, .4); cv.rrect(1110, 250, 1650, 720, 26, fill=(.02, .02, .06), a=.75 * k, stroke=(1, 1, 1, .25)); moon(cv, 1250, 440, 92, k, glow=.6); cv.circle(1500, 440, 4, fill=WHITE, a=k); cv.text("2000", 1250, 620, 70, "black", GOLD, k); cv.text(":", 1375, 620, 70, "black", WHITE, k); cv.text("1", 1500, 620, 70, "black", GOLD, k); cv.text("HELLIGKEIT", 1380, 300, 30, "black", DIM, k, track=3)
    cv.done(); return img

# ====================================================================== 2 Das Meer
def tideearth(cv, S, x, y, r, m, s, spin, mang=0.0):
    """Erde von oben auf den Nordpol, zwei Wasserberge: m Anteil Mond (Richtung mang), s Anteil Sonne (Richtung links)"""
    pts = []
    for j in range(121):
        an = j / 120 * 2 * math.pi; h = .085 + .23 * m * math.cos(an - mang) ** 2 + .105 * s * math.cos(an - math.pi) ** 2 + .006 * math.sin(an * 9 + S.t * 3); pts.append((x + r * (1 + h) * math.cos(an), y - r * (1 + h) * math.sin(an)))
    poly(cv, pts, (.16, .50, .85), .85); cv.line(pts, (.75, .92, 1), 4, .7); globe(cv, x, y, r, "erde", spin, 0, 90, light=(-1, 0, .7), atmo=False)
    an = math.radians(spin); px, py = x + r * math.cos(an), y - r * math.sin(an); c = cv.c; c.save(); c.translate(px, py); c.rotate(math.pi / 2 - an); person(cv, 0, 4, .42, ORANGE); c.restore()
def sc_meer(S, tl):
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4))
    if S.lt < t1:
        u = eio((S.lt - S.w(0, "Nachmittag") + .8) / 2.0); img = day(); cv = Canvas(img); sun(cv, lerp(420, 1350, u), lerp(330, 270, u), 60); lev = lerp(850, 706, u)
        cv.c.rectangle(0, 560, W, 60); water(cv, 560, S.t, (.12, .42, .66), 1, 3, foam=.3); poly(cv, [(0, 640 + 0), (W, 600), (W, H), (0, H)], (.12, .42, .66))
        poly(cv, [(0, 900), (350, 850), (900, 745), (1300, 690), (W, 640), (W, H), (0, H)], (.90, .80, .58))
        xw = lerp(330, 1010, u) + 14 * math.sin(S.t * 1.6); poly(cv, [(0, lev - 40), (xw - 160, lev - 14), (xw, lev), (xw - 60, lev + 70), (xw - 330, H), (0, H)], (.14, .47, .70), .95); cv.line([(0, lev - 40), (xw - 160, lev - 14), (xw, lev), (xw - 60, lev + 70), (xw - 330, H)], WHITE, 9, .85)
        c = cv.c; c.save(); c.translate(1190, 770); c.transform(cairo.Matrix(1, 0, -.5, .42, 0, 0)); cv.rrect(-150, -90, 150, 90, 8, fill=(.9, .3, .3)); [cv.rrect(-150, -90 + q * 60, 150, -60 + q * 60, 0, fill=WHITE) for q in range(3)]; c.restore()
        cv.line([(1400, 780), (1400, 480)], (.5, .35, .2), 10); poly(cv, [(1230, 500), (1290, 425), (1400, 395), (1510, 425), (1570, 500)], (.95, .65, .15)); poly(cv, [(1340, 500), (1365, 415), (1400, 395), (1435, 415), (1460, 500)], WHITE)
        pill(cv, "AM MORGEN: EBBE", S.kio(S.w(0, "Morgen") - .2, S.w(0, "Nachmittag") - .5, .3), WHITE); pill(cv, "AM NACHMITTAG: FLUT", S.k(S.w(0, "Nachmittag") - .1, .3), CYAN)
    else:
        img = sp(S, 1, .5); cv = Canvas(img); gone = S.w(3, "sacken") - .3 if S.lt >= t3 else 1e9; g = 1 - eio((S.lt - gone) / .4); m = 1 - eio((S.lt - gone - .2) / 2.0); m *= eio((S.lt - S.w(1, "Schwerkraft") + .2) / 1.6) if S.lt < t2 + 1 else 1
        spin = 0 if S.lt < t2 else (S.lt - t2) * 42; tideearth(cv, S, 900, 520, 190, m, 1, spin)
        moon(cv, 1500, 520, 70, g, glow=.8); cv.text("MOND", 1500, 630, 34, "black", WHITE, g)
        for q in (-1, 1): cv.arrow(1400, 520 + q * 40, 1240, 520 + q * 28, MOONC, 6, 24, .7 * g * S.k(S.w(1, "Schwerkraft") - .2, .5))
        ks = S.k(t4 + .2, .6); sun(cv, 60, 520, 190, ks); [cv.arrow(360 + q * 0, 520 + q * 55, 620, 520 + q * 40, (1, .8, .35), 6, 24, .8 * ks) for q in (-1, 1)]; cv.text("SONNE", 330, 420, 34, "black", GOLD, ks)
        pill(cv, "2 WASSERBERGE = 2-MAL FLUT", S.kio(S.w(2, "zweimal") - .2, t3, .3), CYAN); pill(cv, "ÜBRIG: RUND 1/3 DER FLUT", S.k(S.w(4, "Drittel") - .5, .3))
        if S.lt > t4:
            k = S.k(S.w(4, "Darum"), .4)
            for q in range(3): cv.rrect(1420 + q * 110, 420, 1520 + q * 110, 620, 12, fill=CYAN if q == 0 else (.15, .2, .3), a=k * (1 if q == 0 else .8), stroke=(1, 1, 1, .4))
        note(cv, "VON OBEN AUF DEN NORDPOL  ·  WASSERBERGE STARK ÜBERTRIEBEN")
    cv.done(); return img
def abbey(cv, x, y, s):
    c = cv.c; c.save(); c.translate(x, y); c.scale(s, s); rk, st, dk = (.33, .33, .30), (.72, .64, .52), (.50, .44, .38)
    poly(cv, [(-330, 60), (-290, -20), (-200, -70), (-110, -150), (110, -150), (210, -60), (290, -15), (330, 60)], rk)
    for j in range(11): house(cv, -260 + j * 48, -8 - 34 * math.sin((j + .5) / 11 * math.pi), 42, 40 + 8 * (j % 3), col=(.55 - .04 * (j % 2), .48, .42), lit=.4, cols=1)
    cv.rrect(-150, -240, 150, -120, 2, fill=dk); cv.rrect(-95, -310, 95, -180, 2, fill=st); poly(cv, [(-105, -305), (0, -350), (105, -305)], dk)
    for j in range(8): cv.rrect(-138 + j * 37, -215, -122 + j * 37, -150, 7, fill=(.22, .2, .2))
    cv.rrect(-26, -400, 26, -300, 2, fill=st); poly(cv, [(-28, -400), (0, -540), (28, -400)], (.30, .36, .40)); cv.line([(0, -540), (0, -562)], GOLD, 5); c.restore()
def sc_michel(S, tl):
    img = grad((.36, .52, .74), (.93, .82, .68)); cv = Canvas(img); t1 = S.l0(1) - .2; top, low = 480, 800; mid = 640      # 15 m = 320 px
    f = eio((S.lt - 1.0) / 2.8) if S.lt < t1 else 1; sh = eio((S.lt - t1 - .2) / 1.6); hi, lo_ = lerp(top, mid - 53, sh), lerp(low, mid + 53, sh)
    lev = lerp(low, top, f) if S.lt < t1 else lerp(hi, lo_, .5 - .5 * math.cos((S.lt - t1) * 1.5))
    abbey(cv, 640, 560, .86); poly(cv, [(330, 590), (950, 590), (1080, 830), (200, 830)], (.33, .33, .30)); k = S.k(S.w(0, "Haus") - .3, .5)
    house(cv, 1140, 800, 190, 320, 5, (.78, .50, .40), .3, True, 3, a=k); cv.rrect(0, 800, W, H, 0, fill=(.72, .64, .48))
    water(cv, lev, S.t, (.16, .42, .56), .78, 7)
    kk = S.k(S.w(0, "15") - .4, .4); x = 1480; cv.line([(x, hi), (x, lo_)], WHITE, 8, kk); [cv.line([(x - 26, yy), (x + 26, yy)], WHITE, 8, kk) for yy in (hi, lo_)]; cv.text("15 m" if sh < .5 else "≈ 5 m", x + 40, (hi + lo_) / 2, 78, "black", INK if False else WHITE, kk, anchor="l")
    cv.text("FLUT", x - 44, hi, 30, "black", WHITE, kk, anchor="r"); cv.text("EBBE", x - 44, lo_, 30, "black", WHITE, kk, anchor="r")
    pill(cv, "MONT-SAINT-MICHEL, FRANKREICH", S.kio(.3, t1, .3), WHITE, x=1310); pill(cv, "OHNE MOND", S.k(t1 + .1, .3), x=1310)
    cv.done(); return img
def star5(cv, x, y, r, col, rot=0.0, a=1.0):
    for j in range(5): an = rot + j * 2 * math.pi / 5; cv.line([(x, y), (x + r * math.cos(an), y + r * math.sin(an))], col, r * .48, a)
    cv.circle(x, y, r * .3, fill=tuple(min(1, v * 1.25) for v in col), a=a)
def crab(cv, x, y, s, t, a=1.0):
    col = (.86, .30, .18)
    for q in (-1, 1):
        for j in range(3): cv.line([(x + q * 22 * s, y + 4 * s), (x + q * (46 + 10 * j) * s, y + (-8 + 12 * j) * s), (x + q * (54 + 10 * j) * s, y + (26 + 3 * math.sin(t * 8 + j)) * s)], col, 7 * s, a)
        cv.line([(x + q * 28 * s, y - 8 * s), (x + q * 54 * s, y - 40 * s)], col, 10 * s, a); cv.circle(x + q * 58 * s, y - 50 * s, 17 * s, fill=col, a=a); cv.line([(x + q * 9 * s, y - 18 * s), (x + q * 10 * s, y - 36 * s)], col, 5 * s, a); cv.circle(x + q * 10 * s, y - 38 * s, 7 * s, fill=WHITE, a=a); cv.circle(x + q * 10 * s, y - 38 * s, 3.5 * s, fill=INK, a=a)
    c = cv.c; c.save(); c.translate(x, y); c.scale(1.5, 1); cv.circle(0, 0, 26 * s, fill=col, a=a); c.restore()
def mussel(cv, x, y, s, rot, a=1.0):
    c = cv.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(.55, 1); cv.circle(0, 0, 24 * s, fill=(.16, .18, .34), a=a, stroke=(.45, .5, .75), lw=4); c.restore()
def bird(cv, x, y, s, peck=0.0, a=1.0):
    col = (.95, .95, .93); cv.line([(x - 6 * s, y - 40 * s), (x - 6 * s, y)], (.95, .6, .2), 5 * s, a); cv.line([(x + 8 * s, y - 40 * s), (x + 8 * s, y)], (.95, .6, .2), 5 * s, a); c = cv.c; c.save(); c.translate(x, y - 58 * s); c.rotate(peck * .55); c.save(); c.scale(1.7, 1); cv.circle(0, 0, 27 * s, fill=col, a=a); c.restore(); poly(cv, [(-30 * s, -14 * s), (-78 * s, 4 * s), (-20 * s, 16 * s)], (.35, .38, .45), a); cv.circle(44 * s, -28 * s, 18 * s, fill=col, a=a); cv.line([(58 * s, -28 * s), (94 * s, -18 * s)], (.95, .5, .15), 8 * s, a); cv.circle(49 * s, -32 * s, 4 * s, fill=INK, a=a); c.restore()
def lion(cv, x, y, s, col, t, a=1.0, flip=False, walk=True):
    c = cv.c; c.save(); c.translate(x, y); c.scale(-s if flip else s, s); w = math.sin(t * 3.2) * (1 if walk else 0)
    for dx, ph in ((-88, 1), (-66, -1), (62, -1), (86, 1)): cv.line([(dx, -78), (dx + 9 * w * ph, -38), (dx + 15 * w * ph, 0)], col, 20, a); cv.line([(dx + 15 * w * ph, -2), (dx + 15 * w * ph + 12, -2)], col, 13, a)
    cv.line([(-90, -105), (-30, -112), (40, -112), (80, -108)], col, 58, a); cv.line([(-108, -115), (-150, -80), (-165, -110 + 8 * math.sin(t * 2))], col, 9, a); cv.circle(-165, -113 + 8 * math.sin(t * 2), 12, fill=col, a=a)
    cv.circle(112, -138, 52, fill=col, a=a); [cv.circle(112 + 47 * math.cos(q), -138 + 47 * math.sin(q), 18, fill=col, a=a) for q in np.linspace(0, 6.28, 12)]; cv.line([(130, -130), (166, -120)], col, 34, a); cv.circle(128, -186, 13, fill=col, a=a); c.restore()
def savanna(cv, col=NIGHT, y=830):
    hills(cv, y, 14, col, .3); tx = 1480; cv.line([(tx, y + 10), (tx + 10, y - 170), (tx - 60, y - 270)], col, 20); cv.line([(tx + 10, y - 170), (tx + 90, y - 280)], col, 16)
    for dx, dy, w in ((-60, -290, 190), (90, -305, 170), (10, -335, 200)): c = cv.c; c.save(); c.translate(tx + dx, y + dy); c.scale(1, .22); cv.circle(0, 0, w, fill=col); c.restore()
    for j in range(60): x = (j * 137) % W; cv.line([(x, y + 25), (x + 10 * math.sin(j), y - 14 - (j * 7) % 26)], col, 4)
def sc_watt(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3))
    if S.lt >= t3:
        img = starnight(S.t, 1.0); cv = Canvas(img); savanna(cv); lion(cv, lerp(250, 800, (S.lt - t3) / 5.6), 832, 1.25, (.01, .012, .03), S.t); cv.done(); return img
    img = grad((.35, .62, .88), (.80, .90, .96)); cv = Canvas(img); sh = eio((S.lt - t2 - .2) / 1.8); hi, lo_ = lerp(430, 573, sh), lerp(800, 697, sh)
    lev = lerp(hi, lo_, .5 + .5 * math.cos(S.lt * 1.25)); rock = [(W, H), (W, 330), (1700, 335), (1500, 400), (1330, 470), (1150, 530), (960, 600), (760, 690), (560, 770), (340, 830), (0, 850), (0, H)]
    poly(cv, rock, (.42, .38, .34)); cv.line(rock[1:-1], (.55, .50, .44), 10)
    c = cv.c; c.save(); c.rectangle(0, hi, W, lo_ - hi); c.clip(); poly(cv, rock, (.36, .50, .30)); c.restore()
    for yy, s in ((hi, "FLUT"), (lo_, "EBBE")): cv.line([(120, yy), (1700, yy)], WHITE, 4, .8, dash=[18, 14]); cv.text(s, 110, yy - 26, 30, "black", INK, .9, anchor="l", shadow=0)
    def al(y): return clamp((y - hi + 25) / 30) * clamp((lo_ + 25 - y) / 30)
    for j, (x, y) in enumerate(((1370, 450), (1230, 500), (1105, 545), (1000, 582), (905, 620), (815, 662), (690, 715), (590, 755))): [mussel(cv, x + 24 * q, y - 8 - 6 * q, 1.0, .5 * q + j, al(y)) for q in (-1, 0, 1)]
    crab(cv, 1170 + 25 * math.sin(S.t), 498, 1.0, S.t, al(520)); star5(cv, 860, 628, 36, (.95, .50, .20), .3, al(640)); star5(cv, 640, 722, 32, (.80, .25, .45), 1, al(735)); bird(cv, 1410, 428, 1.15, max(0, math.sin(S.t * 2.2)) if sh < .5 else 0, 1 - .6 * sh)
    water(cv, lev, S.t, (.15, .45, .70), .55, 8)
    if t1 < S.lt < t2 + 1:
        for j in range(26): x = 100 + (j * 211 + S.t * 130) % 1200; y = lev + 40 + (j * 67) % 330; cv.circle(x, y, 6, fill=(.75, 1, .55), a=.8 * S.kio(t1, t2, .5))
    pill(cv, "LEBEN ZWISCHEN EBBE UND FLUT", S.kio(.3, t1, .3), WHITE); pill(cv, "LIEFERDIENST: WASSER + FUTTER", S.kio(t1 + .1, t2, .3), CYAN); pill(cv, "IHR ZUHAUSE SCHRUMPFT", S.k(t2 + .2, .3), RED); cv.done(); return img
from scenes2 import *
from scenes2 import SCENES2
SCENES = {"hook": sc_hook, "teaser": sc_teaser, "__title": sc_title, "__card": sc_card, "nacht": sc_nacht, "sterne": sc_sterne, "meer": sc_meer, "michel": sc_michel, "watt": sc_watt}
SCENES.update(SCENES2)
def overlay(cv, tl, t):
    seg = max((s for s in tl["segs"] if s["start"] <= t), key=lambda s: s["start"], default=None)
    if seg and seg["scene"] in ("__title", "__card", "ende"): return
    cv.text("astroox", W - 60, H - 46, 26, "black", WHITE, .35, anchor="r", shadow=.4, track=3)
