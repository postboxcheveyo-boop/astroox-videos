"""Kapitel 3–7 und Fazit."""
from kit import *
KARTE = json.load(open(f"{HERE}/karte.json"))
def sp(S, region=0, dim=.6): return space_bg(S.t, region, drift=(3, 1), dim=dim)

# ====================================================================== 3 Jäger im Dunkeln
def sc_tiere(S, tl):
    import scenes as A
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4))
    if S.lt < t1 or S.lt >= t4:
        d = eio((S.lt - t4) / 1.2) if S.lt >= t4 else 0; img = starnight(S.t, 1.0 - .55 * d); cv = Canvas(img)
        if S.lt < t1: moon(cv, 420, 290, 60, 1, phase=.80, glow=.5)
        A.savanna(cv, (.006, .008, .02)); A.lion(cv, 700 + 60 * S.lt if S.lt < t1 else 620 + 34 * (S.lt - t4), 832, 1.3, (.006, .008, .02), S.t)
        if S.lt >= t4: A.lion(cv, 1010 + 34 * (S.lt - t4), 838, 1.05, (.006, .008, .02), S.t + 1); pill(cv, "JEDER ABEND STOCKDUNKEL", S.k(t4 + .2, .3), WHITE)
    elif S.lt < t2:
        img = grad((.10, .13, .20), (.05, .07, .12)); cv = Canvas(img); k = S.k(t1, .5); z = 9.0; cv.rrect(230, 120, 900, 830, 24, fill=(.07, .20, .32), a=k, stroke=(1, 1, 1, .35), lw=4); c = cv.c; c.save(); c.rectangle(232, 122, 666, 706); c.clip()
        def P(r): return [(250 + (x + 20) * z, 150 + (38 - y) * z * .98) for x, y in r]
        poly(cv, P(KARTE["afrika"]), (.62, .52, .34), k); pu = .5 + .5 * math.sin(S.t * 5); poly(cv, P(KARTE["tansania"]), tuple(lerp(a, b, pu) for a, b in zip(RED, GOLD)), k); cv.line(P(KARTE["tansania"]), WHITE, 4, k); c.restore()
        x, y = 250 + (35 + 20) * z, 150 + 44 * z * .98; cv.line([(x + 40, y), (1000, y)], WHITE, 4, k); cv.text("TANSANIA", 1020, y, 46, "black", WHITE, k, anchor="l"); box(cv, 1330, 360, "UNTERSUCHTE LÖWENANGRIFFE", f"{int(450 * eo((S.lt - t1 - .4) / 1.6))}", a=k, w=560, size=76); cv.text("1988 – 2009", 1330, 465, 30, "xb", DIM, k)
    elif S.lt < t3:
        img = grad((.05, .07, .14), (.03, .04, .09)); cv = Canvas(img); k = S.k(t2, .4); x0 = 330; dx = 62; b0 = 730
        for j in range(21):
            x = x0 + j * dx; ph = .5 + (j - 10) / 29.5; moon(cv, x, 250, 23 if j != 10 else 34, k, phase=ph, glow=.7 if j == 10 else 0)
        cv.text("VOLLMOND", x0 + 10 * dx, 180, 30, "black", WHITE, k); k1, k2 = S.k(S.w(2, "davor") - .6, .6), S.k(S.w(2, "Vollmond") - .2, .7)
        cv.rrect(x0 - 25, b0 - 110 * max(k1, .001) - 2, x0 + 9 * dx + 25, b0, 10, fill=CYAN, a=k1); cv.text("10 TAGE DAVOR", x0 + 4.5 * dx, b0 + 45, 34, "black", WHITE, k1); cv.text("1 ×", x0 + 4.5 * dx, b0 - 150, 60, "black", CYAN, k1)
        a0, a1 = x0 + 11 * dx - 25, x0 + 20 * dx + 25; cv.rrect(a0, b0 - 440 * max(k2, .001) * .9 - 2, a1, b0, 10, fill=RED, a=.35 * k2); cv.rrect(a0, b0 - 220 * max(k2, .001), a1, b0, 10, fill=RED, a=k2); cv.text("10 TAGE DANACH", (a0 + a1) / 2, b0 + 45, 34, "black", WHITE, k2); cv.text("2 – 4 ×", (a0 + a1) / 2, b0 - 290, 84, "black", WHITE, S.k(S.w(2, "2") - .1, .4)); cv.line([(x0 - 60, b0), (x0 + 20 * dx + 60, b0)], WHITE, 4, k)
    else:
        img = grad((.05, .07, .14), (.03, .04, .09)); cv = Canvas(img); k = S.k(t3, .4); X = lambda h: 420 + (h - 17.5) * 190; pill(cv, "ABENDE NACH VOLLMOND", S.k(t3 + .1, .3), WHITE)
        for h in (18, 19, 20, 21, 22, 23): cv.text(f"{h} UHR", X(h), 250, 28, "xb", DIM, k); cv.line([(X(h), 275), (X(h), 800)], WHITE, 2, .15 * k)
        for j in range(5):
            y = 340 + j * 100; a = S.k(t3 + .3 + j * .45, .4); mr = 18.75 + .8 * (j + .6); cv.text(f"TAG {j + 1}", 370, y, 32, "black", WHITE, a, anchor="r"); cv.rrect(X(17.5), y - 34, X(18.5), y + 34, 8, fill=(1, .72, .30), a=a); cv.rrect(X(18.5), y - 34, X(mr), y + 34, 0, fill=(.01, .01, .02), a=a, stroke=(1, .3, .25), lw=3); cv.rrect(X(mr), y - 34, X(23.6), y + 34, 8, fill=(.32, .40, .60), a=a); moon(cv, X(mr) + 34, y, 24, a, phase=.5 + (j + 1) / 29.5, glow=0)
            if X(mr) - X(18.5) > 230: cv.text("STOCKDUNKEL", (X(18.5) + X(mr)) / 2, y, 28, "black", RED, S.k(S.w(3, "stockdunkel") - .3, .4))
        cv.text("SONNE", X(18), 800, 26, "black", (1, .72, .3), k)
    cv.done(); return img
def coral(cv, x, y, s, kind, col, a=1.0):
    if kind == 0:
        def br(x, y, an, L, w, d):
            x2, y2 = x + L * math.cos(an), y - L * math.sin(an); cv.line([(x, y), (x2, y2)], col, w, a)
            if d: br(x2, y2, an + .45, L * .74, w * .72, d - 1); br(x2, y2, an - .4, L * .78, w * .72, d - 1)
        br(x, y, math.pi / 2, 62 * s, 22 * s, 3)
    elif kind == 1:
        cv.circle(x, y - 10 * s, 78 * s, fill=col, a=a); [cv.circle(x + q * 24 * s, y - (20 + p * 24) * s, 6 * s, fill=tuple(v * .65 for v in col), a=a) for q in range(-2, 3) for p in range(0, 2 + (abs(q) < 2))]
    else: cv.line([(x, y), (x, y - 70 * s)], col, 26 * s, a); cv.rrect(x - 110 * s, y - 100 * s, x + 110 * s, y - 70 * s, 14 * s, fill=col, a=a)
REEF = [(160, 785, 1.1, 0, (.95, .45, .50)), (390, 775, 1.0, 1, (.75, .50, .85)), (620, 790, 1.2, 2, (.95, .65, .30)), (860, 780, 1.25, 0, (.95, .40, .65)), (1110, 785, 1.1, 1, (.90, .70, .35)), (1330, 787, 1.0, 2, (.45, .70, .85)), (1540, 781, 1.1, 0, (.98, .60, .35))]
def sc_korallen(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3))
    if S.lt >= t3:
        img = day(); cv = Canvas(img); sun(cv, 960, 470, 130); k = S.k(S.w(3, "Minuten") - .5, .5); hills(cv, 860, 40, (.22, .42, .25), .5)
        cv.circle(lerp(1500, 1120, eio((S.lt - t3) / 5)), lerp(250, 400, eio((S.lt - t3) / 5)), 128, stroke=WHITE, lw=6, a=.9, dash=[18, 16]); cv.text("?", lerp(1500, 1120, eio((S.lt - t3) / 5)), lerp(250, 400, eio((S.lt - t3) / 5)), 130, "black", WHITE, .95); pill(cv, "NUR WENIGE MINUTEN LANG", k, WHITE); cv.done(); return img
    off = eio((S.lt - t2) / .8); img = mix(grad((.05, .20, .38), (.02, .09, .20)), grad((.015, .05, .11), (.01, .03, .07)), off); cv = Canvas(img)
    for j in range(6): x = 420 + j * 60; poly(cv, [(x + 120, 0), (x + 170, 0), (x - 180 + j * 110, 900), (x - 300 + j * 110, 900)], (.7, .85, 1), .06 * (1 - off) * (1 + .4 * math.sin(S.t + j)))
    moon(cv, 590, 120, 62, 1 - off, phase=.60, glow=1); cv.c.rectangle(0, 800, W, 300); cv.src((.10, .13, .17)); cv.c.fill()
    for (x, y, s, kd, col) in REEF: coral(cv, x, y + 20, s, kd, tuple(v * (1 - .35 * off) for v in col))
    if S.lt < t2:
        cv.text("?" if False else "", 0, 0, 10)
        kc = S.kio(.2, t1 + .2, .3)
        if kc > 0: pill(cv, "DER MOND ALS WECKER", kc, WHITE, x=1150)
        u0 = S.lt - S.w(1, "alle") + 1.2
        for j, (x, y, s, kd, col) in enumerate(REEF):
            for q in range(26):
                u = u0 - (q % 13) * .12
                if u > 0: cv.circle(x + ((q * 53) % 150 - 75) * s + 16 * math.sin(S.t * 1.5 + q), y - 120 - 105 * u - (q * 31) % 60, 8, fill=(1, .62, .72), a=.95 * clamp(u * 3)); 
        pill(cv, "ALLE ZUSAMMEN", S.k(S.w(1, "alle") - .2, .3), (1, .62, .72), x=1150)
    else:
        for j, (x, y, s, kd, col) in enumerate(REEF):
            d = (3, 19, 8, 27, 12, 1, 22)[j]; tt = t2 + 1.2 + (2, 5, 3, 6, 1, 0, 4)[j] * .55; k = S.k(tt, .3); cv.rrect(x - 55, 420, x + 55, 520, 12, fill=WHITE, a=k); cv.rrect(x - 55, 420, x + 55, 448, 8, fill=RED, a=k); cv.text(str(d), x, 486, 50, "black", INK, k, shadow=0); u = S.lt - tt
            for q in range(6):
                if u > 0: cv.circle(x + (q * 37) % 90 - 45, y - 120 - 60 * u - q * 14, 8, fill=(1, .62, .72), a=.8 * clamp(u * 3) * clamp(3.2 - u))
        pill(cv, "JEDE AN EINEM ANDEREN TAG?", S.k(S.w(2, "anderen") - .5, .3), RED)
    cv.done(); return img

# ====================================================================== 4 Sonnenfinsternis
def sc_finsternis(S, tl):
    t2, t3 = S.l0(2) - .3, S.l0(3) - .3
    if S.lt < t2:
        img = mix(space_bg(S.t, 1, drift=(0, 0), dim=.8), grad((.03, .05, .13), (.45, .28, .22)), .55); cv = Canvas(img); corona(cv, 960, 420, 150, 1, S.t); hills(cv, 800, 45, NIGHT, .9)
        for j in range(7): person(cv, 300 + j * 95 + (j % 3) * 14, 818 + (j % 2) * 10, .62 + .1 * (j % 3), (.01, .012, .03))
        pill(cv, "TOTALE SONNENFINSTERNIS", S.kio(.2, S.w(0, "Ohne") - .2, .3), WHITE, y=110 + 50); pill(cv, "OHNE MOND: NIE WIEDER", S.k(S.w(0, "nie") - .4, .3), RED)
    elif S.lt < t3:
        img = sp(S, 3); cv = Canvas(img); x0, xm, xe, y = 330, 1280, 1560, 480; k = S.k(t2, .4)
        poly(cv, [(x0, y - 230), (xm, y - 44), (xe, y), (xm, y + 44), (x0, y + 230)], (1, .85, .4), .12 * k); [cv.line([(x0, y + q * 230), (xe, y)], (1, .85, .5), 3, .6 * k, dash=[14, 10]) for q in (-1, 1)]
        sun(cv, x0, y, 230, k); moon(cv, xm, y, 42, k, glow=.3); globe(cv, xe + 50, y, 40, "erde", S.t * 10, 23.5, light=(-1, .1, .4), a=k)
        k1, k2 = S.k(S.w(2, "400") - .2, .4), S.k(S.w(2, "weit") - .6, .4); cv.text("400 × SO BREIT", x0, 760, 46, "black", GOLD, k1); cv.line([(x0 + 260, 620), (x0 + 260 + 960 * k2, 620)], CYAN, 6, k2); cv.text("400 × SO WEIT WEG", 940, 670, 46, "black", CYAN, k2); cv.text("MOND", xm, 400, 30, "black", WHITE, k); cv.text("ERDE", xe + 50, 400, 30, "black", WHITE, k); note(cv, "NICHT MASSSTABSGETREU")
    else:
        img = mix(starnight(S.t, .6), moonnight(), .6); cv = Canvas(img); moon(cv, 1180, 380, 60, 1, glow=1); k = eio((S.lt - S.w(3, "Erbse") + .8) / .9); x = lerp(760, 1180, k); y = lerp(760, 380, k); skin, sk2 = (.93, .72, .56), (.82, .58, .44)
        cv.line([(x - 640, y + 560), (x - 150, y + 140)], (.25, .40, .70), 130); cv.line([(x - 230, y + 208), (x - 96, y + 92)], skin, 84); cv.line([(x - 100, y + 60), (x - 8, y + 76)], skin, 34); cv.line([(x - 120, y + 118), (x - 60, y + 110), (x + 14, y + 80)], sk2, 34); cv.circle(x, y, 63, fill=(.42, .78, .25)); cv.circle(x - 20, y - 22, 16, fill=(.75, .95, .55), a=.7)
        pill(cv, "ERBSE AM AUSGESTRECKTEN ARM = VOLLMOND", S.k(S.w(3, "Arm") - .3, .3), size=38); cv.text("ACHTUNG: NIE DIREKT IN DIE SONNE SCHAUEN!", W / 2, 240, 32, "black", RED, S.k(S.w(3, "Arm"), .3))
    cv.done(); return img
def cadiz(S, dark):
    img = mix(day(), mix(space_bg(S.t, 1, drift=(0, 0), dim=.7), grad((.03, .05, .13), (.50, .30, .22)), .6), dark); cv = Canvas(img); L = 1 - .86 * dark
    f = lambda c: tuple(v * L for v in c)
    poly(cv, [(0, 720), (W, 720), (W, H), (0, H)], f((.12, .42, .62)))
    for j in range(17):
        h = 90 + (j * 53) % 90; x = 60 + j * 84; cv.rrect(x, 730 - h, x + 80, 735, 2, fill=f(((.96, .93, .86), (.95, .85, .68), (.90, .90, .92))[j % 3])); [cv.rrect(x + 14 + q * 30, 748 - h + p * 38, x + 30 + q * 30, 770 - h + p * 38, 2, fill=(1, .8, .4) if dark > .5 and (j + p + q) % 2 else f((.35, .45, .55))) for q in range(2) for p in range(int(h // 45))]
    cx = 560; cv.rrect(cx - 130, 560, cx + 130, 735, 3, fill=f((.93, .86, .70)))
    for q in (-1, 1): cv.rrect(cx + q * 165 - 28, 440, cx + q * 165 + 28, 735, 3, fill=f((.95, .90, .78))); cv.circle(cx + q * 165, 440, 28, fill=f((.85, .70, .35)))
    c = cv.c; c.save(); c.translate(cx, 560); c.scale(1, 1.1); cv.circle(0, 0, 95, fill=f((.90, .70, .25))); c.restore(); cv.rrect(cx - 130, 560, cx + 130, 735, 3, fill=f((.93, .86, .70))); cv.line([(cx, 456), (cx, 420)], f((.9, .7, .25)), 8); cv.rrect(0, 735, W, 775, 0, fill=f((.70, .62, .50))); water(cv, 780, S.t, f((.10, .38, .58)), 1, 5)
    return img, cv
def sc_cadiz(S, tl):
    t1, t2 = S.l0(1) - .3, S.l0(2) - .3; td = S.w(0, "dunkel") - 2.0
    if S.lt < t2:
        p = eio((S.lt - td) / 2.2) if S.lt < t1 else 1 - eio((S.lt - t1 - .3) / .5); dark = clamp((p - .55) / .45); img, cv = cadiz(S, dark); sx, sy, r = 1230, 330, 78
        if dark > .97: corona(cv, sx, sy, r, 1, S.t)
        else:
            sun(cv, sx, sy, r, 1); mx = lerp(sx + 260, sx, p) if S.lt < t1 else sx
            if S.lt < t1 and abs(mx - sx) < 230: cv.c.save(); cv.c.new_path(); cv.c.arc(sx, sy, r + 2, 0, 7); cv.c.clip(); cv.circle(mx, sy, r + 2, fill=tuple(lerp(a, b, dark) for a, b in zip((.36, .60, .90), (.02, .03, .07)))); cv.c.restore()
        k = S.k(.3, .4); cv.rrect(180, 190, 470, 410, 20, fill=WHITE, a=k); cv.rrect(180, 190, 470, 250, 16, fill=RED, a=k); cv.text("AUGUST 2027", 325, 221, 32, "black", WHITE, k, shadow=0); cv.text("2.", 325, 330, 130, "black", INK, k, shadow=0)
        box(cv, 820, 240, "DUNKEL IN CÁDIZ", "FAST 3 MIN.", a=S.kio(S.w(0, "3") - .2, t1, .3), w=440, size=54)
        if S.lt > t1 + .6: kx = S.k(t1 + .9, .3); cross(cv, 325, 320, 260, a=kx); pill(cv, "FÄLLT AUS", kx, RED, size=54, x=960)
    else:
        img = sp(S, 1); cv = Canvas(img); globe(cv, 900, 500, 230, "erde", -S.t * 70, 0); k = S.k(S.w(2, "Bremse") - .4, .4); u = 1 - .12 * math.sin(S.t * 3)
        for q in (-1, 1): x = 900 + q * 285 * u; cv.rrect(x - 30, 390, x + 30, 610, 14, fill=RED, a=k); cv.rrect(x - 30 + (44 if q > 0 else -24), 430, x + 50 + (4 if q > 0 else -64), 570, 8, fill=(.6, .62, .68), a=k)
        pill(cv, "DER MOND BREMST DIE ERDE", k)
    cv.done(); return img

# ====================================================================== 5 Der 6-Stunden-Tag
def sc_bremse(S, tl):
    t1, t2 = S.l0(1) - .3, S.l0(2) - .3; img = sp(S, 2, .7); cv = Canvas(img); x, y = 860, 500
    if S.lt < t1:
        u = eio((S.lt - .3) / 2.8); globe(cv, x, y, 230, "erde", S.t * 10 - 900 * u, 23.5, a=1 - clamp(u * 1.6 - .5)); globe(cv, x, y, 230, "jung", S.t * 10 - 900 * u, 10, a=clamp(u * 1.6 - .4), amb=.35)
        for j in range(3): k = (S.t * 1.2 + j / 3) % 1; poly(cv, [(420 - j * 60, y), (470 - j * 60, y - 45), (470 - j * 60, y + 45)], CREAM, .35 + .5 * k)
        box(cv, 1420, 420, "VOR", "HEUTE" if u < .02 else f"{4.5 * u:.1f} MRD. JAHREN".replace(".", ",", 1), a=S.k(.2, .4), w=520, size=50)
    elif S.lt < t2:
        th = S.w(1, "kracht"); u = S.lt - th; d = clamp((S.lt - t1) / max(.1, th - t1)); globe(cv, x, y, 200, "jung", S.t * 25, 10, amb=.35)
        if u < 0: globe(cv, lerp(1800, x + 190, d ** 1.5), lerp(80, y - 110, d ** 1.5), 106, "mars", S.t * 40, 0)
        else:
            fl = clamp(1 - u / .7); cv.glow(x + 130, y - 90, 700, (1, .75, .4), fl); form = eio((S.lt - S.w(1, "entsteht") + .2) / 1.6); R = lerp(230, 470, eo(u / 2.5))
            for q in np.random.default_rng(3).random((240, 4)):
                an = q[0] * 6.283 + u * (.6 + .5 * q[1]); rr = R * (.8 + .45 * q[1]); tx, ty = x + 470 * math.cos(u * .35 - .6), y + 150 * math.sin(u * .35 - .6); px, py = x + rr * math.cos(an), y + rr * .32 * math.sin(an); f = form * (.75 + .25 * q[2]); px, py = lerp(px, tx, f), lerp(py, ty, f)
                if math.sin(an) > 0 or abs(px - x) > 200: cv.circle(px, py, 3 + 7 * q[3], fill=(1, .55 + .3 * q[2], .25), a=.9 * clamp(u * 3))
            globe(cv, x + 470 * math.cos(u * .35 - .6), y + 150 * math.sin(u * .35 - .6), 56 * form, "mond", 0, light=(-.4, .3, .8), amb=.2)
        pill(cv, "ETWA SO GROSS WIE DER MARS", S.kio(S.w(1, "Mars") - .2, th + .2, .25), RED); pill(cv, "SO ENTSTAND WOHL DER MOND", S.k(S.w(1, "Mond") - .4, .3), WHITE)
    else:
        globe(cv, 640, y, 220, "erde", -S.t * 260, 10, light=(-1, .1, .35)); kk = S.k(t2, .4); hr = ((S.lt - t2) * 2.4) % 6
        for j in range(4): a0 = -60 + j * 8; arc_deg(cv, 640, y, 262 + j * 16, 40 + S.t * 160 % 360, 110 + S.t * 160 % 360, CYAN, 5, .5 - .1 * j)
        cx = 1250; cv.circle(cx, y, 190, fill=(.05, .06, .12), a=kk, stroke=CREAM, lw=8)
        c = cv.c; c.save(); c.new_path(); c.move_to(cx, y); c.arc(cx, y, 182, -math.pi / 2, math.pi / 2); c.close_path(); cv.src((1, .78, .35), .55 * kk); c.fill(); c.restore()
        for h in range(6): an = h / 6 * 2 * math.pi; cv.text(str(h if h else 6), cx + 150 * math.sin(an), y - 150 * math.cos(an), 38, "black", WHITE, kk)
        an = hr / 6 * 2 * math.pi; cv.line([(cx, y), (cx + 112 * math.sin(an), y - 112 * math.cos(an))], RED, 9, kk); cv.circle(cx, y, 13, fill=RED, a=kk); pill(cv, "1 TAG = VIELLEICHT 6 STUNDEN", S.k(S.w(2, "6") - .4, .3))
    cv.done(); return img
def shell(cv, x, y, s, k=1.0, a=1.0):
    n = 15
    for j in range(n, 0, -1):
        if j / n > k + .001: continue
        r = 300 * s * j / n; c = cv.c; c.save(); c.translate(x, y); pts = [(r * math.sin(t) * 1.06, -r * math.cos(t) * (1 + .03 * math.cos(13 * t)) ) for t in np.linspace(-1.12, 1.12, 40)]; poly(cv, [(0, 0)] + pts, (.86 - .10 * (j % 2), .70 - .10 * (j % 2), .54 - .06 * (j % 2)), a); cv.line(pts, (.45, .30, .22), 3.5 * s, a); c.restore()
    for q in np.linspace(-1.0, 1.0, 11): cv.line([(x, y), (x + 300 * s * k * math.sin(q), y - 300 * s * k * math.cos(q))], (.50, .35, .26), 2.5 * s, .5 * a)
    cv.rrect(x - 62 * s, y - 24 * s, x + 62 * s, y + 24 * s, 20 * s, fill=(.62, .46, .34), a=a)
def sc_muschel(S, tl):
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4)); img = sp(S, 3, .5); cv = Canvas(img)
    if S.lt < t1:
        import scenes as A
        k = S.k(S.w(0, "Bremsklötze") - .4, .5); sp_ = 180 * S.lt - 14 * S.lt ** 2; A.tideearth(cv, S, 560, 500, 170, 1, .3, sp_); moon(cv, 960, 500, 50); cx, cy = 1390, 500; cv.circle(cx, cy, 200, stroke=(.22, .23, .27), lw=34, a=k); cv.circle(cx, cy, 178, stroke=(.75, .77, .82), lw=10, a=k)
        for j in range(12): an = math.radians(sp_ + j * 30); cv.line([(cx, cy), (cx + 176 * math.cos(an), cy - 176 * math.sin(an))], (.7, .72, .78), 4, k)
        cv.circle(cx, cy, 22, fill=(.6, .62, .68), a=k)
        for q in (-1, 1): cv.rrect(cx + q * 236 - 24, cy - 62, cx + q * 236 + 24, cy + 62, 10, fill=RED, a=k); cv.arrow(cx + q * 330, cy, cx + q * 268, cy, RED, 8, 26, k)
        pill(cv, "FLUTBERGE BREMSEN DIE ERDE", S.k(.4, .3))
    elif S.lt < t2:
        img = grad((.06, .16, .24), (.03, .08, .13)); cv = Canvas(img); g = eio((S.lt - S.w(1, "Ihre")) / 2.2); shell(cv, 620, 730, 1.35, .6 + .4 * g); k = S.k(S.w(1, "Linie") - .5, .4)
        cv.circle(1300, 470, 230, fill=(.82, .66, .50), a=k, stroke=WHITE, lw=8); c = cv.c; c.save(); c.new_path(); c.arc(1300, 470, 226, 0, 7); c.clip()
        for j in range(12): r = 330 + j * 40; arc_deg(cv, 1300, 950, r, -50, 50, (.42, .27, .20), 6, k)
        for j, nm in enumerate(("MO", "DI", "MI", "DO", "FR")): cv.text(nm, 1300, 950 - (410 + j * 40) + 20 - 20 + 0, 30, "black", INK, S.k(S.w(1, "Linie") + j * .15, .2) , shadow=0)
        c.restore(); cv.line([(880, 480), (1070, 470)], WHITE, 5, k, dash=[12, 10]); pill(cv, "1 LINIE = 1 TAG", k)
    elif S.lt < t3:
        x0, x1, y = 300, 1600, 600; k = S.k(t2, .4); cv.line([(x0, y), (x1, y)], CREAM, 6, k)
        for x, s1, s2, kk in ((x0, "VOR 4,5 MRD. JAHREN", "≈ 6 STD.", S.k(t2 + .2, .4)), (1330, "VOR 70 MIO. JAHREN", "23,5 STD.", S.k(S.w(2, "70") - .2, .4)), (x1, "HEUTE", "24 STD.", S.k(S.w(2, "halbe") - .2, .4))):
            cv.circle(x, y, 15, fill=GOLD, a=kk); up = x == 1330; cv.text(s2, x, y - (110 if up else 60), 58 if up else 46, "black", GOLD, kk); cv.text(s1, x, y + (110 if up else 55), 28, "xb", WHITE, kk)
            if up: cv.line([(x, y - 75), (x, y + 85)], GOLD, 4, kk)
        kd = S.k(S.w(2, "Dinosauriern") - .4, .5); dx, dy, g = 900, 520, (.35, .65, .35)
        cv.line([(dx - 10, dy - 130), (dx + 50, dy - 100), (dx + 150, dy - 60)], g, 44, kd); cv.line([(dx + 60, dy - 95), (dx - 10, dy - 130), (dx - 70, dy - 215)], g, 34, kd); cv.line([(dx - 70, dy - 218), (dx - 118, dy - 205)], g, 30, kd); cv.line([(dx + 150, dy - 60), (dx + 270, dy - 95)], g, 18, kd); [cv.line([(dx + q, dy - 95), (dx + q, dy)], g, 26, kd) for q in (0, 34, 112, 144)]; cv.line([(dx, dy - 118), (dx + 144, dy - 75)], g, 74, kd); cv.circle(dx - 84, dy - 222, 5, fill=INK, a=kd); cv.text("NICHT MASSSTABSGETREU", W / 2, 800, 24, "xb", DIM, .8 * k)
    elif S.lt < t4:
        k = S.k(t3, .4); X = lambda h: 480 + h * 40
        for y, nm, h0, h1, col, kk in ((380, "MIT MOND", 24, 24, GOLD, k), (580, "NIE EIN MOND", 6, 12, CYAN, S.k(S.w(3, "wäre"), .5))):
            cv.text(nm, 440, y, 36, "black", WHITE, kk, anchor="r"); cv.rrect(X(0), y - 50, X(0) + (h1 * 40) * max(.01, kk), y + 50, 14, fill=col, a=(.4 if h0 != h1 else 1) * kk); cv.rrect(X(0), y - 50, X(0) + h0 * 40 * max(.01, kk), y + 50, 14, fill=col, a=kk); cv.text("24 STUNDEN" if h0 == h1 else "6 – 12 STUNDEN", X(h1) + 28 if h0 != h1 else X(12), y, 46, "black", WHITE if h0 != h1 else INK, kk, anchor="l" if h0 != h1 else "c", shadow=0)
        pill(cv, "SO LANG WÄRE DEIN TAG", S.k(t3 + .2, .3), WHITE)
    else:
        tw = S.w(4, "Aber") - .2; d = eio((S.lt - tw) / 1.8); globe(cv, 900, 500, 240, "erde", S.t * 20, 23.5 + 18 * d * math.sin((S.lt - tw) * 2.4)); axis(cv, 900, 500, 240, 23.5 + 18 * d * math.sin((S.lt - tw) * 2.4), RED if d > .1 else GOLD); pill(cv, "ES BLEIBT BEI 24 STUNDEN", S.kio(t4 + .4, tw, .3), GREEN, y=90); pill(cv, "ACHTUNG, ACHSE!", S.k(tw + .3, .3), RED, y=90)
        if d < .5: check(cv, 1420, 480, 130, a=S.kio(S.w(4, "Glück"), tw, .3))
    cv.done(); return img

# ====================================================================== 6 Die Achse
def top(cv, x, y, s, tilt, t, a=1.0):
    c = cv.c; c.save(); c.translate(x, y); c.rotate(math.radians(tilt)); c.scale(s, s); cv.line([(0, 0), (0, -250)], (.85, .75, .55), 14, a); poly(cv, [(0, 0), (-125, -120), (-125, -150), (125, -150), (125, -120)], (.85, .25, .22), a); c.save(); c.translate(0, -150); c.scale(1, .24); cv.circle(0, 0, 125, fill=(.98, .80, .30), a=a); [cv.line([(0, 0), (120 * math.cos(t * 9 + q * 1.047), 120 * math.sin(t * 9 + q * 1.047))], (.85, .25, .22), 12, a) for q in range(6)]; c.restore(); cv.line([(0, -150), (0, -250)], (.85, .75, .55), 14, a); c.restore()
def hand(cv, x, y, a=1.0):
    sk, dk = (.95, .75, .60), (.80, .58, .45); cv.line([(x + 360, y - 190), (x + 130, y - 70)], (.25, .40, .70), 110, a); cv.line([(x + 170, y - 92), (x + 90, y - 45)], sk, 88, a); cv.line([(x + 80, y - 62), (x + 6, y - 26)], sk, 30, a); cv.line([(x + 85, y - 22), (x + 10, y + 12)], dk, 30, a)
def jup(cv, x, y, r, a=1.0):
    cv.glow(x, y, r * 1.3, (.9, .7, .5), .4 * a); c = cv.c; c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip()
    for j in range(11): cv.rrect(x - r, y - r + j * 2 * r / 11, x + r, y - r + (j + 1.1) * 2 * r / 11, 0, fill=((.92, .82, .68), (.74, .52, .38), (.95, .88, .76), (.82, .64, .48))[j % 4], a=a)
    c.save(); c.translate(x + r * .3, y + r * .35); c.scale(1.7, 1); cv.circle(0, 0, r * .13, fill=(.80, .32, .22), a=a); c.restore(); g = cairo.RadialGradient(x - r * .4, y - r * .4, r * .3, x, y, r); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .65 * a); c.set_source(g); c.paint(); c.restore()
def sc_achse(S, tl):
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4)); img = sp(S, 1, .6); cv = Canvas(img)
    if S.lt < t1:
        k = S.k(S.w(0, "Um") - .2, .5); globe(cv, 900, 500, 240, "erde", S.t * 18, 23.5); cv.line([(900, 160), (900, 840)], WHITE, 3, .5, dash=[12, 12]); axis(cv, 900, 500, 240, 23.5); arc_deg(cv, 900, 500, 320, 0, 23.5 * k, RED, 9, k); cv.text("23,5°", 1120, 180, 80, "black", RED, k)
    elif S.lt < t2:
        x, y, R = 900, 480, 520; c = cv.c; c.save(); c.translate(x, y); c.scale(1, .34); cv.circle(0, 0, R, stroke=WHITE, lw=4, a=.35, dash=[16, 14]); c.restore(); u = eio((S.lt - S.w(1, "Winter") + 1.2) / 1.6); an = math.pi + math.pi * u
        px, py = x + R * math.cos(an), y + .34 * R * -math.sin(an) * -1; front = math.sin(an) < 0
        def E(): globe(cv, px, py, 92, "erde", 15 + S.t * 25, 23.5, light=(x - px, (py - y) * .3, 40)); axis(cv, px, py, 92, 23.5)
        if front: E()
        sun(cv, x, y, 92)
        if not front: E()
        pill(cv, "SOMMER BEI UNS", S.kio(S.w(1, "Sommer") - .2, S.w(1, "Winter") - .8, .3)); pill(cv, "WINTER BEI UNS", S.k(S.w(1, "Winter") - .1, .3), ICE); note(cv, "DIE ACHSE ZEIGT IMMER IN DIESELBE RICHTUNG  ·  NICHT MASSSTABSGETREU")
    elif S.lt < t3:
        sw = math.sin((S.lt - t2) * 1.7); tl_ = 23.3 + 1.2 * sw; ki = S.k(S.w(2, "Eiszeiten") - .8, .8); globe(cv, 760, 500, 230, "erde", S.t * 12, 23.3 + 4 * sw); axis(cv, 760, 500, 230, 23.3 + 4 * sw); cv.line([(760, 180), (760, 820)], WHITE, 3, .4, dash=[12, 12]); arc_deg(cv, 760, 500, 330, 17, 30, CYAN, 12, .9); box(cv, 1330, 360, "NEIGUNG DER ACHSE", f"{tl_:.1f}°".replace(".", ","), w=460, size=72); cv.text("22,1° BIS 24,5°  ·  IN RUND 41'000 JAHREN", 1330, 470, 26, "xb", DIM)
        for q in np.random.default_rng(5).random((90, 3)): cv.circle(q[0] * W + 20 * math.sin(S.t + q[2] * 9), (q[1] * H + S.lt * 90 * (.5 + q[2])) % 850, 3 + 4 * q[2], fill=ICE, a=.8 * ki)
        pill(cv, "HILFT MIT BEI EISZEITEN", ki, ICE)
    else:
        r = eio((S.lt - t4 - .1) / .8) if S.lt > t4 else 0; tl_ = 12 + 16 * r * math.sin((S.lt - t4) * 2.0); top(cv, 620, 780, 1.45, tl_, S.t); tx, ty = 620 + 362 * math.sin(math.radians(12)), 780 - 362 * math.cos(math.radians(12)); hand(cv, tx + 500 * r, ty - 260 * r, 1 - r)
        ks = S.k(t3 + .3, .5) * (1 - S.k(t4, .3)); cv.text("KREISEL = ERDACHSE", 1330, 600, 42, "black", WHITE, ks); cv.text("HAND = MOND", 1330, 660, 42, "black", GOLD, ks); kj = S.k(S.w(4, "Jupiter") - .3, .6); jup(cv, 1400, 420, 130, kj); cv.circle(1640, 620, 34, fill=(.90, .78, .52), a=kj); cv.line([(1580, 632), (1700, 608)], (.95, .88, .70), 7, kj); cv.circle(1150, 250, 22, fill=(.95, .85, .65), a=kj)
        for q in range(3): u = (S.t * .7 + q / 3) % 1; cv.circle(1400, 420, 170 + 500 * u, stroke=(1, .8, .55), lw=4, a=.4 * kj * (1 - u))
        pill(cv, "DIE PLANETEN ZERREN AN DER ACHSE", kj, RED, size=40)
    cv.done(); return img
def skala(cv, x, y, r, hi, k):
    arc_deg(cv, x, y, r, 0, hi, RED, 14, .85 * k)
    for d in range(0, 91, 15 if hi > 80 else 10):
        if d <= hi: s, c = math.sin(math.radians(d)), math.cos(math.radians(d)); cv.line([(x + (r - 18) * s, y - (r - 18) * c), (x + (r + 18) * s, y - (r + 18) * c)], WHITE, 4, k)
    s, c = math.sin(math.radians(hi)), math.cos(math.radians(hi)); cv.text("0°", x, y - r - 46, 44, "black", WHITE, k); cv.text(f"{hi:.0f}°", x + (r + 62) * s, y - (r + 62) * c, 50, "black", RED, k)
def sc_kipp(S, tl):
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4)); x, y = 800, 560
    if S.lt < t1:
        img = grad((.08, .14, .13), (.05, .09, .09)); cv = Canvas(img); k = S.k(.1, .4); cv.rrect(330, 190, 1590, 800, 26, fill=(.03, .07, .07), a=.95, stroke=(.4, .35, .25), lw=10); u = clamp((S.lt - .8) / 3.6); v = [(400 + j * 5.6, 500 - 200 * (.62 * math.sin(j * .031) + .25 * math.sin(j * .083 + 1) + .13 * math.sin(j * .19)) * min(1, j / 30)) for j in range(int(200 * u) + 2)]
        cv.line([(400, 250), (400, 745), (1540, 745)], WHITE, 4, .7); cv.line(v, (1, .9, .6), 6, .95); cv.text("NEIGUNG DER ACHSE", 430, 275, 28, "xb", WHITE, .8, anchor="l"); cv.text("ZEIT", 1520, 775, 26, "xb", WHITE, .8, anchor="r"); cv.text("SCHEMA", 1520, 240, 24, "xb", DIM, .8, anchor="r"); pill(cv, "1993  ·  PARIS", k, WHITE, y=130); pill(cv, "EIN SCHOCK", S.k(S.w(0, "Schock") - .2, .25), RED, size=72, y=480)
    elif S.lt < t4:
        img = sp(S, 0, .6); cv = Canvas(img)
        if S.lt < t2: g = lerp(23.5, 42.5 - 42.5 * math.cos((S.lt - t1) * 1.35), eio((S.lt - t1) / 1.2))
        elif S.lt < t3: g = lerp(42.5 - 42.5 * math.cos((t2 - t1) * 1.35), 0, eio((S.lt - t2) / .9))
        else: g = 85 * eio((S.lt - t3) / 1.6)
        sun(cv, 1960, 560, 210, S.k(t2, .5)); globe(cv, x, y, 225, "erde", 15 + S.t * 14, g, light=(1, 0, .55)); axis(cv, x, y, 225, g); skala(cv, x, y, 345, 85, 1); cv.text(f"{g:.0f}°", 330, 300, 110, "black", GOLD)
        cv.text("MILLIONEN JAHRE SPÄTER", 330, 385, 26, "xb", DIM); pill(cv, "0° = KEINE JAHRESZEITEN", S.kio(t2 + .6, t3, .3), WHITE, y=110, x=1330); pill(cv, "85° = AUF DER SEITE", S.k(t3 + .8, .3), RED, y=110, x=1330)
        if S.lt > t3: cv.line([(150, 745), (520, 745)], DIM, 5, S.k(S.w(3, "wie") - .6, .3)); top(cv, 330, 740, .8, lerp(0, 72, eio((S.lt - S.w(3, "wie") + .3) / .9)), S.t * .4, S.k(S.w(3, "wie") - .6, .3))
    else:
        img = grad((.06, .08, .16), (.03, .04, .09)); cv = Canvas(img); k = S.k(t4, .4); x0, x1, yb = 300, 1620, 470; mo = "JFMAMJJASOND"; pill(cv, "ZÜRICH BEI 85° NEIGUNG", k)
        for m in range(12):
            a, b = lerp(x0, x1, m / 12), lerp(x0, x1, (m + 1) / 12); ty = "T" if m in (4, 5, 6) else "N" if m in (10, 11, 0) else "W"; kk = S.k(S.w(4, "Sommer") - .2, .4) if ty == "T" else S.k(S.w(4, "Winter") - .2, .4) if ty == "N" else k
            cv.rrect(a + 3, yb - 110, b - 3, yb + 110, 10, fill=(.25, .28, .38), a=.7 * k)
            if ty == "T": cv.rrect(a + 3, yb - 110, b - 3, yb + 110, 10, fill=(1, .80, .30), a=kk)
            elif ty == "N": cv.rrect(a + 3, yb - 110, b - 3, yb + 110, 10, fill=(.01, .01, .04), a=kk, stroke=(.5, .6, 1, .7), lw=3)
            else: cv.rrect(a + 3, yb - 110, b - 3, yb, 10, fill=(.62, .72, .86), a=.55 * k)
            cv.text(mo[m], (a + b) / 2, yb + 150, 36, "black", WHITE, k)
        dx = (x1 - x0) / 12; ks, kw = S.k(S.w(4, "Tag") - .3, .4), S.k(S.w(4, "Nacht") - .3, .4); cv.text("3 MONATE TAG", x0 + 5.5 * dx, yb - 160, 44, "black", GOLD, ks); cv.text("3 MONATE NACHT", x0 + 11 * dx - 50, yb - 160, 44, "black", (.65, .75, 1), kw); cv.text("DAZWISCHEN: TAG UND NACHT WECHSELN", W / 2, 720, 32, "xb", DIM, ks)
    cv.done(); return img
def sc_mars(S, tl):
    t1, t2 = S.l0(1) - .3, S.l0(2) - .3; img = sp(S, 2, .7); cv = Canvas(img); x, y = 820, 530; g = 25 + (8 * math.sin(S.lt * 1.2) if S.lt < t1 else 0)
    if S.lt >= t1: g = 30 - 30 * math.cos((S.lt - t1) * 1.5 + .6)
    globe(cv, x, y, 220, "mars", S.t * 14, g); axis(cv, x, y, 220, g)
    for j, (R, w, s) in enumerate(((330, 1.1, 11), (430, .5, 7))):
        an = S.t * w + j * 2; px, py = x + R * math.cos(an), y + R * .28 * math.sin(an)
        if S.lt < t1: cv.circle(px, py, s, fill=(.75, .68, .60)); cv.text(("PHOBOS", "DEIMOS")[j], px, py - 34, 24, "xb", WHITE, S.k(S.w(0, "2") - .2, .4))
    k = S.k(t1, .4) * (1 - S.k(t2, .3)); skala(cv, x, y, 345, 60, k); cv.text("MARS", 400, 300, 60, "black", (1, .65, .45), S.k(.2, .4)); pill(cv, "KEIN GROSSER MOND = KEIN HÖHERES LEBEN?", S.k(S.w(2, "ohne") - .2, .3), RED, size=40); cv.done(); return img

# ====================================================================== 7 Die Wendung
_c = None
def kurve():
    global _c
    if _c is None:
        u = np.linspace(0, 1, 400); w = 7.0 * np.sin(u * 21 + .4) * (.5 + .5 * np.sin(u * 7)) + 4 * np.sin(u * 47) + 2.0 * np.sin(u * 93 + 1); w = w - w[0]; _c = 23.5 + w / np.abs(w).max() * 10
    return _c
def tanker(cv, x, y, s, a=1.0):
    poly(cv, [(x - 260 * s, y - 40 * s), (x + 280 * s, y - 40 * s), (x + 230 * s, y + 30 * s), (x - 240 * s, y + 30 * s)], (.60, .20, .16), a); cv.rrect(x - 250 * s, y - 52 * s, x + 285 * s, y - 36 * s, 3, fill=(.20, .24, .30), a=a); cv.rrect(x - 235 * s, y - 140 * s, x - 150 * s, y - 50 * s, 4, fill=(.92, .92, .90), a=a); cv.rrect(x - 225 * s, y - 125 * s, x - 160 * s, y - 108 * s, 2, fill=(.15, .25, .40), a=a); cv.rrect(x - 205 * s, y - 175 * s, x - 180 * s, y - 140 * s, 3, fill=(.85, .45, .15), a=a); [cv.rrect(x + (-110 + q * 95) * s, y - 72 * s, x + (-40 + q * 95) * s, y - 50 * s, 6, fill=(.70, .55, .35), a=a) for q in range(4)]
def sc_wendung(S, tl):
    import scenes as A
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4))
    if S.lt < t1:
        img = grad((.04, .07, .13), (.02, .03, .07)); cv = Canvas(img); k = S.k(.1, .4)
        for j in range(7):
            x = 240 + j * 190; cv.rrect(x, 280, x + 160, 780, 10, fill=(.10, .12, .17), a=k, stroke=(.35, .42, .55), lw=3)
            for q in range(11): cv.rrect(x + 16, 305 + q * 42, x + 144, 333 + q * 42, 4, fill=(.04, .05, .08), a=k); [cv.circle(x + 30 + p * 22, 319 + q * 42, 5, fill=(GREEN, CYAN, GOLD)[(j + q + p) % 3], a=k * (.25 + .75 * ((math.sin(S.t * (3 + (j * 7 + q * 3 + p) % 5) + j + q * 2 + p)) > 0))) for p in range(5)]
        pill(cv, "2011  ·  USA", k, WHITE); pill(cv, "VIEL LÄNGER GERECHNET", S.k(S.w(0, "länger") - .5, .3), GOLD, y=250)
    elif S.lt < t2:
        img = sp(S, 1, .6); cv = Canvas(img); tg = S.w(1, "weg") - .2; u = clamp((S.lt - tg) / .7); globe(cv, 760, 520, 210, "erde", S.t * 22, 23.5); axis(cv, 760, 520, 210, 23.5); moon(cv, 1330 + 900 * u * u, 380 - 500 * u * u, 62, 1, glow=.6); cv.circle(1330, 380, 62, stroke=DIM, lw=3, a=.6 * u, dash=[10, 10]); kw = S.k(S.w(1, "warten") + .1, .3); [cv.circle(1290 + q * 42, 560, 11, fill=WHITE, a=kw * (.3 + .7 * (int(S.t * 3) % 3 == q))) for q in range(3)]
    elif S.lt < t4:
        img = grad((.04, .06, .12), (.02, .03, .07)); cv = Canvas(img); x0, x1, y0, y1 = 360, 1580, 790, 260; Y = lambda d: lerp(y0, y1, d / 90); u = clamp((S.lt - t2 - .2) / 4.4); n = max(2, int(400 * u)); pts = [(lerp(x0, x1, j / 399), Y(kurve()[j])) for j in range(n)]
        cv.rrect(x0, Y(85), x1, Y(0), 0, fill=RED, a=.13); cv.text("ALTE BEFÜRCHTUNG: 0° BIS 85°", (x0 + x1) / 2, Y(74), 34, "black", (1, .5, .45), .9); kb = S.k(S.w(3, "schwankt") - .2, .5); cv.rrect(x0, Y(34), x1, Y(13), 0, fill=GREEN, a=.30 * kb); cv.line([(x0, y1 - 10), (x0, y0), (x1 + 20, y0)], WHITE, 4); [cv.text(f"{d}°", x0 - 24, Y(d), 30, "black", WHITE, 1, anchor="r") for d in (0, 30, 60, 90)]; cv.line([(x0, Y(23.5)), (x1, Y(23.5))], WHITE, 2, .4, dash=[10, 10]); cv.line(pts, GOLD, 7); cv.circle(*pts[-1], 13, fill=WHITE)
        cv.text("HEUTE", x0, 825, 26, "xb", WHITE); cv.text("+500 MIO. JAHRE", x1, 825, 26, "xb", WHITE, anchor="r"); cv.text("VEREINFACHTES SCHEMA", (x0 + x1) / 2, 825, 22, "xb", DIM, .8); pill(cv, "NICHT UMGEFALLEN!", S.kio(S.w(2, "Aber") - .1, t3 + .2, .3), GREEN, y=150); pill(cv, "SCHWANKUNG: NUR 10 – 20 GRAD", S.k(S.w(3, "10") - .3, .3), GREEN, y=150)
    else:
        img = grad((.30, .48, .66), (.85, .80, .72)); cv = Canvas(img); u = eio((S.lt - S.w(4, "Öltanker") + .4) / 1.0); cv.c.rectangle(0, 600, W, 500); cv.src((.12, .36, .50)); cv.c.fill(); v = clamp((S.lt - S.w(4, "Er")) / 3); x = lerp(-400, 760, u) + 60 * v; tanker(cv, x, 610, 1.5); water(cv, 640, S.t, (.10, .32, .46), 1, 7); pts = [(x + 420 + j * 14, 720 - 90 * (j / 40) ** 2.4) for j in range(41)]; cv.line(pts, WHITE, 6, .8 * v, dash=[18, 14]); pill(cv, "KIPPEN? MÖGLICH, ABER SEHR LANGSAM", S.k(t4 + .3, .3), WHITE, size=40)
    cv.done(); return img
def sc_zehn(S, tl):
    t1, t2, t3 = (S.l0(i) - .3 for i in (1, 2, 3))
    if S.lt < t2:
        dark = eio((S.lt - t1) / .8); tg = S.w(0, "10") - .2; img = sp(S, 3, .6); cv = Canvas(img); x, y, r = 640, 500, 330; pc = lerp(66.5, 56.5, eio((S.lt - tg) / 1.8)); globe(cv, x, y, r, "erde", 14, 0, 52, light=(.1, .5, .9), dark=.45 * dark, amb=.2)
        def P(la, lo): la, lo = math.radians(la), math.radians(lo - 14); X, Y0, Z = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo); p = math.radians(52); return x + r * X, y - r * (Y0 * math.cos(p) - Z * math.sin(p)), Y0 * math.sin(p) + Z * math.cos(p)
        ring = [P(pc, q) for q in range(0, 361, 6)]; poly(cv, [p[:2] for p in ring], (1, .85, .35) if dark < .5 else (.05, .05, .25), .38); cv.line([p[:2] for p in ring], GOLD, 5); gx, gy, _ = P(57.7, 12); cv.circle(gx, gy, 13, fill=RED, stroke=WHITE, lw=4); cv.text("GÖTEBORG", gx + 24, gy + 34, 32, "black", WHITE, S.k(S.w(0, "Göteborg") - .3, .3), anchor="l"); cv.text("POLARKREIS", x, y - r - 34, 28, "black", GOLD)
        k = S.k(S.w(0, "Göteborg"), .5); a0, b0, a1, b1 = 1080, 290, 1650, 690; c = cv.c; c.save(); c.rectangle(a0, b0, a1 - a0, b1 - b0); c.clip(); g = cairo.LinearGradient(0, b0, 0, b1); top_, bt = ((.35, .45, .75), (1, .62, .30)) if dark < .5 else ((.10, .14, .28), (.55, .36, .32)); g.add_color_stop_rgba(0, *top_, k); g.add_color_stop_rgba(1, *bt, k); c.set_source(g); c.paint()
        if dark < .5: u = (S.lt * .22) % 1; sun(cv, lerp(a0, a1, u), 560 - 40 * math.sin(u * math.pi), 38, k)
        cv.rrect(a0, 625, a1, b1, 0, fill=(.08, .12, .22) if dark < .5 else (.02, .03, .06), a=k); [house(cv, a0 + 30 + j * 66, 630, 52, 46 + (j * 17) % 30, col=((.55, .18, .15), (.75, .55, .25), (.35, .40, .50))[j % 3] if dark < .5 else (.06, .06, .10), lit=dark, a=k) for j in range(8)]; c.restore(); cv.rrect(a0, b0, a1, b1, 10, stroke=WHITE, lw=5, a=k); cv.text("SOMMER, 0 UHR" if dark < .5 else "WINTER, 12 UHR", (a0 + a1) / 2, 250, 38, "black", GOLD if dark < .5 else ICE, k); pill(cv, "10 GRAD MEHR NEIGUNG", S.k(tg, .3), WHITE, y=160, x=1365)
    elif S.lt < t3:
        img = sp(S, 3, .6); cv = Canvas(img); u = eio((S.lt - t2 - .2) / 2.2); g = 23.5 + 10 * u; globe(cv, 860, 500, 290, "erde", S.t * 15, g); axis(cv, 860, 500, 290, g, ext=1.2)
        for j, (s, col) in enumerate((("EIS", ICE), ("WÄLDER", GREEN), ("WÜSTEN", (.95, .78, .45)))): k = S.k(S.w(2, ("Eis", "Wälder", "Wüsten")[j]) - .1, .3); cv.pill(1440, 330 + j * 130, s, 44, col, INK, a=k); cv.arrow(1290, 300 + j * 130, 1290, 360 + j * 130, col, 8, 26, k)
    else:
        tb = S.w(3, "Nur") - .2; img = sp(S, 0, .6); cv = Canvas(img)
        if S.lt < tb: x0, x1, y = 300, 1620, 480; u = clamp((S.lt - t3) / 2.6); cv.line([(x0, y), (x1, y)], CREAM, 6); cv.line([(x0, y), (lerp(x0, x1, u), y)], GREEN, 10); cv.text("HEUTE", x0, y + 60, 34, "black", WHITE); cv.text("MILLIONEN JAHRE", x1, y + 60, 34, "black", WHITE, anchor="r"); globe(cv, lerp(x0, x1, u), y, 70, "erde", S.t * 120, 23.5 + 10 * u); pill(cv, "ZEIT ZUM ANPASSEN", S.k(t3 + .3, .3), GREEN)
        else: k = S.k(tb, .6); moon(cv, 960, 470, 210, k, glow=1); pill(cv, "GANZ ERFUNDEN? NEIN!", S.k(S.w(3, "Ganz"), .3), RED)
    cv.done(); return img

# ====================================================================== Fazit
def sc_fazit(S, tl):
    img = sp(S, 1, .6); cv = Canvas(img); t1 = S.l0(1) - .3; globe(cv, 700, 500, 270, "erde", S.t * 12, 25); tj = S.w(0, "Ja") - .1; cv.text("?", 1290, 480, 330, "black", GOLD, S.kio(.4, tj - .15, .25)); k = S.k(tj, .35); check(cv, 1290, 430, 260 * back(k) if k > 0 else 1, a=k * (1 - S.k(t1, .3))); pill(cv, "JA!", S.kio(tj, t1, .25), GREEN, size=72, x=1290, y=660)
    for j, (s, w) in enumerate((("DUNKLE NÄCHTE", "dunklen"), ("KLEINE FLUTEN", "kleinen"), ("ANDERE JAHRESZEITEN", "anderen"))): kk = S.k(S.w(1, w) - .1, .35); cv.pill(1370, 330 + j * 150, s, 44, (WHITE, CYAN, GOLD)[j], INK, a=kk, scale=lerp(.8, 1, kk))
    cv.done(); return img
def sc_echt(S, tl):
    t1, t2, t3, t4 = (S.l0(i) - .3 for i in (1, 2, 3, 4)); img = sp(S, 3, .6); cv = Canvas(img)
    if S.lt < t1: u = clamp(S.lt / t1); x = lerp(1080, 1440, u); globe(cv, 560, 520, 200, "erde", S.t * 14, 23.5); moon(cv, x, 420, lerp(96, 74, u), glow=.9); cv.circle(1080, 420, 96, stroke=DIM, lw=3, a=.7, dash=[12, 12]); cv.arrow(x + 120, 420, x + 230, 420, RED, 12, 40, S.k(S.w(0, "haut") - .2, .3)); pill(cv, "KEIN WITZ: ER ENTFERNT SICH", S.k(S.w(0, "haut") - .1, .3), RED); note(cv, "BEWEGUNG STARK ÜBERTRIEBEN")
    elif S.lt < t2:
        img = grad((.10, .13, .22), (.05, .07, .12)); cv = Canvas(img); k = S.k(t1, .4); u = eio((S.lt - t1 - .4) / 2.0); x0 = 420; cm = 210; cv.rrect(x0 - 30, 560, x0 + 5 * cm + 40, 690, 10, fill=(.96, .82, .42), a=k)
        for j in range(51): L = 60 if j % 10 == 0 else 42 if j % 5 == 0 else 26; cv.line([(x0 + j * cm / 10, 560), (x0 + j * cm / 10, 560 + L)], INK, 4 if j % 10 == 0 else 2, k)
        [cv.text(str(j), x0 + j * cm, 655, 38, "black", INK, k, shadow=0) for j in range(6)]
        kf = S.k(S.w(1, "Fingernägel") - 1.0, .5); sk = (.94, .74, .58); cv.line([(-80, 450), (x0 - 10, 432)], sk, 200, kf); [arc_deg(cv, x0 - 190 - q * 26, 440, 60, 60, 120, (.80, .58, .44), 6, kf) for q in range(2)]; nl = 95 + 3.8 * cm * u; cv.rrect(x0 - 95, 358, x0 + 3.8 * cm * u, 502, 60, fill=(.99, .86, .82), a=kf, stroke=(.85, .62, .58), lw=4); cv.line([(x0, 540), (x0 + 3.8 * cm * u, 540)], RED, 10, k); cv.text("3,8 cm PRO JAHR", x0 + 1.9 * cm, 280, 72, "black", RED, S.k(S.w(1, "3") - .2, .4)); cv.text("DEIN NAGEL NACH 1 JAHR (UNGESCHNITTEN)", x0 + 1.9 * cm, 740, 26, "xb", DIM, kf)
    elif S.lt < t3:
        img = starnight(S.t, .8); cv = Canvas(img); hills(cv, 820, 30, NIGHT, .8); moon(cv, 1330, 300, 150, glow=.8); px, py = 1270, 330; cv.rrect(430, 690, 620, 830, 4, fill=(.30, .33, .40)); cv.circle(525, 690, 92, fill=(.62, .66, .72)); cv.line([(525, 690), (600, 640)], (.10, .11, .15), 44); u = ((S.lt - t2 - .4) / 1.6) % 2
        if S.lt > t2 + .4: f = min(u, 1); cv.line([(610, 634), (lerp(610, px, f), lerp(634, py, f))], (.3, 1, .45), 6, .95); cv.line([(610, 634), (lerp(610, px, f), lerp(634, py, f))], (.3, 1, .45), 20, .22); cv.glow(px, py, 50, (.4, 1, .5), 1 if u > 1 else 0)
        k = S.k(S.w(2, "Spiegel") - .3, .4); cv.circle(1480, 630, 118, fill=(.45, .46, .48), a=k, stroke=WHITE, lw=6); cv.line([(1300, 370), (1420, 528)], WHITE, 4, k, dash=[10, 8]); c = cv.c; c.save(); c.translate(1480, 630); c.rotate(-.18); cv.rrect(-66, -52, 66, 52, 6, fill=(.15, .17, .22), a=k); [cv.circle(-48 + q * 19, -34 + p * 23, 7.5, fill=(.75, .95, 1), a=k) for q in range(6) for p in range(4)]; c.restore(); cv.text("SPIEGEL", 1480, 785, 30, "black", WHITE, k)
    elif S.lt < t4:
        img = grad((.10, .13, .22), (.05, .07, .12)); cv = Canvas(img); u = eio((S.lt - t3 - .2) / 1.6); b = 790; m = 245; x = 900; cv.rrect(x, b - 2.2 * m * u, x + 90, b, 4, fill=(.96, .82, .42)); [cv.line([(x, b - j * m / 10), (x + (46 if j % 10 == 0 else 24), b - j * m / 10)], INK, 4) for j in range(int(22 * u) + 1)]; person(cv, 720, b, 1.75 * m / 170, CREAM); cv.text("2,2 m", x + 130, b - 2.2 * m * u + 20, 90, "black", GOLD, S.k(S.w(3, "2") - .2, .4), anchor="l"); cv.text("SEIT 1969", x + 130, b - 2.2 * m * u + 95, 40, "xb", WHITE, S.k(t3 + .3, .4), anchor="l"); cv.line([(400, b), (1500, b)], WHITE, 4, .6)
    else:
        u = eio((S.lt - S.w(4, "Vorher")) / 3.2); cv.image(art.giant_s(), lerp(200, 560, u), 500, lerp(.14, 1.55, u)); X = lerp(1350, 1400, u); globe(cv, X, 480, 60, "erde", S.t * 14, 23.5, light=(-1, 0, .4)); an = S.t * 1.1; globe(cv, X + 130 * math.cos(an), 480 + 46 * math.sin(an), 17, "mond", 0, light=(-1, 0, .4)); pill(cv, "ERST IN RUND 5 MILLIARDEN JAHREN", S.k(S.w(4, "Vorher"), .3), WHITE, size=40)
    cv.done(); return img
def sc_frage(S, tl):
    import scenes as A
    img, cv = A.lake(S, 1.0); k = S.k(.3, .5); kb = back(k) if k > 0 else 0
    if k > 0: c = cv.c; c.save(); c.translate(W / 2, 640); c.scale(kb, kb); cv.rrect(-620, -62, 620, 62, 60, fill=WHITE); poly(cv, [(480, 50), (560, 120), (545, 40)], WHITE); cv.text("WAS WÜRDEST DU OHNE MOND VERMISSEN?", 0, 0, 46, "black", INK, shadow=0); c.restore()
    cv.done(); return img
def sc_ende(S, tl):
    img = sp(S, 0, .55); cv = Canvas(img); moon(cv, W / 2, 1480, 700, .9, glow=.5); k = S.k(.2, .8); cv.text("astroox", W / 2, 130, 64, "black", WHITE, k, track=10); cv.text("JEDEN TAG EIN WELTALL-FAKT", W / 2, 195, 30, "xb", GOLD, k, track=6); cv.fade((0, 0, 0), eio((S.lt - S.dur + 1.2) / 1.2)); cv.done(); return img
def sc_default(S, tl): img = sp(S); cv = Canvas(img); cv.text(S.d["scene"], W / 2, H / 2, 60); cv.done(); return img
SCENES2 = {"tiere": sc_tiere, "korallen": sc_korallen, "finsternis": sc_finsternis, "cadiz": sc_cadiz, "bremse": sc_bremse, "muschel": sc_muschel, "achse": sc_achse, "kipp": sc_kipp, "mars": sc_mars, "wendung": sc_wendung, "zehn": sc_zehn, "fazit": sc_fazit, "echt": sc_echt, "frage": sc_frage, "ende": sc_ende, "__default": sc_default}
