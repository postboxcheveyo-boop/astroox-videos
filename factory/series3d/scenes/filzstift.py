"""Der abgebrochene Schalter auf dem Mond (Apollo 11, 22.12.2026): erstes Fabrik-Short in 3D, eine Geschichte ohne Fakten-Zaehler."""
import math, cv2, numpy as np
import bausteine
from stage3d import ss, back, eout, ein, lerp, track, cl, prop
sn, cs = math.sin, math.cos
HA = (-15, -17)      # Loch im Bild panel_apollo relativ zur Mitte (Pixel bei Groesse 1)
HL = (-28, -33)      # Loch im Bild panel_loch
TIP = -487           # Spitze des Filzstifts relativ zur Mitte (Bild felt)

def direct(V):
    w = V.wt; s0 = {c["key"]: c["start"] for c in V.scenes}; s1 = {c["key"]: c["end"] for c in V.scenes}; T = V.dur
    ab, heim, ret, etu = w("hook", 0, "bricht"), w("hook", 0, "Heimflug"), w("hook", 1, "Rettung"), w("hook", 1, "Etui"); snap = w("hook", 0, "Schalter") + .12; e0 = V.lt("hook", 1) - .12
    neil, buzz, kom, da, schw, stb, kl, has, ox1 = w("fund", 0, "Neil"), w("fund", 0, "Buzz"), w("fund", 0, "kommen"), V.lt("fund", 1), w("fund", 1, "Schwarzes"), w("fund", 1, "Staub"), w("fund", 1, "kleiner"), w("fund", 1, "Haselnuss"), V.lt("fund", 2)
    geh, sich, trw, ohne, kein, ver, eng, ein_, ruck = w("schalter", 0, "gehört"), w("schalter", 0, "Sicherung"), w("schalter", 0, "Triebwerk"), w("schalter", 0, "Ohne"), w("schalter", 0, "kein"), V.lt("schalter", 1), w("schalter", 1, "engen"), w("schalter", 1, "einer"), w("schalter", 1, "Rucksack")
    std, hou, loes, zwei, schl, ox2 = w("nacht", 0, "Stundenlang"), w("nacht", 0, "Houston"), w("nacht", 0, "Lösung"), w("nacht", 0, "Und"), w("nacht", 0, "schlafen"), V.lt("nacht", 1)
    mor, noch, rest, loch, fin, lieb, strom, etw, metall, schlecht = w("loch", 0, "Morgen"), w("loch", 0, "noch"), w("loch", 0, "Der"), w("loch", 0, "Loch"), V.lt("loch", 1), w("loch", 1, "Lieber"), w("loch", 1, "Strom"), w("loch", 1, "Etwas"), w("loch", 1, "Metall"), w("loch", 1, "Noch")
    schu, zieht, filz, ox3, ernst, vorn, met, passt, drk, klick = w("stift", 0, "Schultertasche"), w("stift", 0, "zieht"), w("stift", 0, "Filzstift"), V.lt("stift", 1), w("stift", 1, "Im"), V.lt("stift", 2), w("stift", 2, "Metall"), w("stift", 2, "passt"), w("stift", 2, "drückt"), w("stift", 2, "Klick")
    zu, erst, mut, haus = w("start", 0, "zündet"), w("start", 0, "Erst"), w("start", 0, "Mutterschiff"), w("start", 0, "nach")
    jahr, stf, kno, verst, fuer, geld, dab, trock, ox4, etu2 = w("preis", 0, "2026"), w("preis", 0, "Stift"), w("preis", 0, "Knopf"), w("preis", 0, "versteigert"), w("preis", 0, "für"), w("preis", 0, "850"), w("preis", 0, "Dabei"), w("preis", 0, "eingetrocknet"), V.lt("etui", 0), w("etui", 0, "Etui")
    CX = 1500       # Kamerafahrt in die Kabine

    def shadow(P, x, y, r, a=.35):      # weicher Bodenschatten
        X, Y, z = P.xy(x, y); s = prop("cabin")["spr"][0].shadow(); import stage3d as S3; S3.blit(P.img, s, X, Y, r / 550 * z * 4, 0, a)
    def floor(P, x=540, y=1300, sc=1., **k): P.p("moonfloor", x, y + 47, 1.08 * sc, None, sh=0, **k)
    def spark(P, x, y, t0, n=3, sd=1):        # Stromschlag: Blitze und Funken
        for i in range(n):
            u = P.t - t0 - i * .13
            if 0 < u < .34: a = sd * 1.7 + i * 2.1; P.p("bolt", x + 120 * cs(a), y - 90 + 80 * sn(a), .42 + .1 * i, None, rot=30 * sn(a * 3), a=1 - ss(.22, .34, u), sh=0)
        P.burst(x, y, t0, 34, "spark", 420, .7, sd + 40); P.halo(x, y, 330, (255, 220, 90), .9 * math.exp(-max(0, P.t - t0) * 5) if P.t > t0 else 0)
    def flame(P, x, y, L, th, a=1.):
        q = .82 + .18 * sn(P.t * 63); P.trail([(x, y + L * q * k) for k in (1., .8, .6, .4, .2, 0)], (80, 180, 255), th, a); P.halo(x, y + L * .3, th * 4.5, (255, 180, 90), .8 * a)

    # ------------------------------------------------ Hook: Mond, Schalter bricht ab, Etui
    def hook(P, t, oxi):
        P.planet("earth", 940, 455, 74, lon=t * 8 + 20, lat=12, sun=(-38, 24), glow=(120, 180, 255)); floor(P); shadow(P, 660, 1005, 200)
        P.p("lander", 660, 800 + 3 * sn(t * 1.5), .62, None, sh=0)
        P.word("KEIN HEIMFLUG?", 540, 240, 118, -.55, e0 - .30, "cream", .03, shine=heim)
        x, y, sc = track([(0, (640, 760, .02)), (.42, (540, 690, .80), .5, "back"), (e0 - .28, (-760, 690, .80), .4, "in")], t)
        if t > .42 and x > -650:
            P.halo(x, y, 520, (120, 140, 255), .35); P.p("panel_apollo", x, y, sc, None, rot=1.5 * sn(t * 2)); hx, hy = x + HA[0] * sc, y + HA[1] * sc
            if t < snap: P.p("knob", hx + (3 * sn(t * 90) if t > ab else 0), hy, .34 * sc, None, frame=0, sh=.3)
            P.halo(hx, hy, 170, (255, 60, 40), .75 * (.6 + .4 * sn(t * 13)) * ss(snap, snap + .1, t))
        P.burst(530, 676, snap, 46, "spark", 560, .8, 2)
        if snap <= t < e0 + .1: u = t - snap; P.p("knob", 528 + 170 * u, 676 - 520 * u + 640 * u * u, .30 + 1.05 * eout(u / .9, 2), None, fps=34, rot=70 * u, a=1 - ss(e0 - .2, e0 + .1, t))
        if t > e0:
            P.halo(540, 830, 560, (255, 190, 90), .5 * ss(e0, e0 + .3, t)); b = 1 + .07 * math.exp(-max(0, t - etu) * 6) * (t > etu); P.p("etui_ohne", 540, 1120, .84 * b, e0, anchor="foot", inn="drop", rot=2 * sn(t * 3)); P.word("?", 540, 400, 330, ret - .12, None, "gold", .0, "pop", wave=14); P.burst(540, 760, ret, 22, "star", 560, 1., 5, size=.8); P.burst(540, 760, etu, 30, "spark", 620, .8, 6)
        oxi()

    # ------------------------------------------------ Fund: Mondspaziergang -> Kabine -> Knopf neben Haselnuss
    def fund(P, t, oxi):
        s = s0["fund"]
        if t < da + .5:
            P.planet("earth", 890, 470, 84, lon=t * 8, lat=12, sun=(-38, 24), glow=(120, 180, 255)); floor(P, 560, 1310); shadow(P, 770, 965, 175); P.p("lander", 770, 785, .52, None, sh=0); P.word("Juli 1969", 540, 300, 160, V.lt("fund", 0) - .1, kom + .7, "gold", .035)
            for nm, d, x0, x1, tt in (("neil_hop", 0., -120, 520, neil), ("buzz_hop", .5, -420, 235, buzz)):
                x = lerp(x0, x1, ss(s - .3, da - .1, t) * .55 + .45 * eout((t - s) / 3.2, 2)); shadow(P, x, 1118, 80); P.p(nm, x, 1130, .72, None, anchor="foot", fps=22, phase=d, sh=.2)
                a = ss(tt, tt + .2, t); P.label("Neil Armstrong" if d == 0 else "Buzz Aldrin", max(250, x) - (20 if d else 0), 655 if d == 0 else 575, 50, (255, 240, 220) if d == 0 else (255, 214, 120), tt) if a > 0 else None
        X = CX + 540
        if t > da - .5:
            P.p("wall", X, 640, .80, None, sh=.3); P.halo(X, 960, 640, (150, 170, 255), .22); P.p("cabin", X, 1040, .92, None, sh=.3)
            up = ss(kl - .15, kl + .35, t); o3 = ss(ox1 - .2, ox1 + .3, t)
            P.p("buzz", X - 250 - 60 * up, 1000, .92 * (1 - .12 * up), None, anchor="foot", fps=20, sh=.25, a=1 - .0 * o3) if t < ox1 + .1 else None
            kx, ky, ks = track([(0, (X + 90, 985, .30)), (schw - .05, (X + 90, 960, .48), .3, "back"), (kl - .15, (X - 30, 790, .82), .5, "back"), (ox1 - .15, (X - 190, 760, 1.20), .5, "back")], t); P.halo(kx, ky, 300 * ks + 80, (255, 200, 110), .8 * ss(schw - .1, schw + .15, t) * (1 - .3 * up)); P.p("knob", kx, ky + 8 * sn(t * 2) * up, ks, None, fps=16 if t > kl else 0, sh=.35)
            P.burst(X + 90, 960, schw, 20, "star", 330, .8, 7, size=.7)
            P.p("hazelnut", X + 270, 780 + 8 * sn(t * 2 + 1), 1.08, kl + .12, ox1 - .2, inn="drop", rot=5 * sn(t * 2)); P.label("Haselnuss", X + 285, 505, 60, (255, 226, 190), has - .3, ox1 - .25); P.label("Knopf: 1,3 cm", X - 15, 600, 56, (255, 240, 220), kl + .2, ox1 - .25)
            for i, (dx, dy) in enumerate(((-380, 520), (20, 460), (-60, 1010))): P.word("?", X + dx, dy, 170, ox1 + .1 + i * .32, None, "gold", 0, "pop", wave=12)
        oxi()

    # ------------------------------------------------ Schalter: Knopf -> Sicherung -> Triebwerk; Rucksack in der engen Kabine
    def schalter(P, t, oxi):
        s = s0["schalter"]; PX, PY, Z = 540, 620, .66; hx, hy = PX + HA[0] * Z, PY + HA[1] * Z; X = CX + 540
        if t < ver + .4:
            k = ss(sich, trw + .1, t); dead = ss(ohne - .1, ohne + .2, t); path = [(hx, hy + 40), (hx, 880), (hx + 4, 905), (400, 960), (400, 1000)]; full = []
            for a, b in zip(path, path[1:]): full += [(lerp(a[0], b[0], i / 8), lerp(a[1], b[1], i / 8)) for i in range(8)]
            P.halo(PX, PY, 560, (255, 150, 110), .3); P.p("panel_apollo", PX, PY, Z * (1 + .02 * sn(t * 2)), s + .02, rot=1.2 * sn(t * 1.7))
            P.trail(full, (60, 110, 150), 16, .8 * ss(sich - .1, sich + .2, t))
            if k > 0 and dead < 1: n = max(2, int(len(full) * k)); P.trail(full[:n], (90, 205, 255), 15, 1 - dead); [P.halo(*full[int((t * 26 + j * 9) % n)], 60, (255, 240, 180), 1 - dead) for j in range(3)]
            P.p("ascent", 400, 1030, .52, sich + .25, fps=20, float_=5); flame(P, 400, 1085, 60, 26, ss(trw, trw + .15, t) * (1 - dead)) if trw < t < ohne + .3 else None
            if t < ohne - .05: x, y, q = track([(0, (hx - 330, 1250, .9)), (geh - .15, (hx, hy, .235), .55)], t); P.p("knob", x, y, q, None, fps=26, frame=None if t < geh + .4 else 0)
            elif t < ohne + .9: u = t - ohne + .05; P.p("knob", hx + 330 * u, hy - 300 * u + 1300 * u * u, .235 + .5 * u, None, fps=34, rot=160 * u)
            P.burst(hx, hy, geh + .38, 26, "spark", 380, .7, 9); P.halo(hx, hy, 150, (255, 60, 40), .8 * (.6 + .4 * sn(t * 14)) * dead)
            P.p("pill_sicherung", 540, 255, .98, sich - .06, kein - .25, rot=1.5 * sn(t * 2)); P.word("KEIN START!", 540, 265, 150, kein - .12, ver - .1, "cream", .03); P.burst(hx, hy, ohne, 24, "spark", 420, .7, 10)
        if t > ver - .5:
            hit = ruck + .12; f = 29 * ss(ein_ - .1, hit, t); P.p("wall", X, 640, .80, None, sh=.3); P.p("cabin", X, 1070, .92, None, sh=.3); P.p("panel_apollo", X + 285, 560, .36, None); sq = 1 - .10 * ss(eng - .1, eng + .3, t)
            P.p("neil", X - 330 * sq, 1010, .84, None, anchor="foot", fps=20, sh=.25); P.p("buzz_turn", X + 40 + 45 * ss(ein_, hit, t) - 26 * ss(hit, hit + .25, t), 1085, 1.0, None, anchor="foot", frame=f, sh=.3)
            kx, ky = X + 285 + HA[0] * .36, 560 + HA[1] * .36
            if t < hit: P.p("knob", kx, ky, .13, None, frame=0)
            else: u = t - hit; yy = ky - 190 * u + 900 * u * u; P.p("knob", kx - 170 * min(u, .85), min(yy, 1060), .13 + .30 * min(1, u * 1.6), None, fps=30 if yy < 1060 else 0, rot=300 * min(u, .85))
            P.burst(kx - 30, ky + 10, hit, 40, "spark", 430, .8, 12); P.burst(kx - 60, ky + 30, hit, 9, "star", 330, .8, 13, size=.8); P.word("RUMMS!", X - 60, 300, 170, hit, None, "gold", .02, "pop"); P.label("eng, eng, eng", X, 270, 60, (214, 226, 255), eng, hit - .1)
        oxi()

    # ------------------------------------------------ Nacht: Houston sucht, die beiden sollen schlafen
    def nacht(P, t, oxi):
        s = s0["nacht"]; X = CX + 540
        if t < zwei + .5:
            P.planet("moon", 850, 420, 128, lon=t * 6, lat=6, sun=(-38, 24), glow=(200, 210, 255)); P.planet("earth", 500, 1720, 900, lon=-100 + (t - s) * 2, lat=22, sun=(-30, 34), glow=(110, 170, 255)); P.p("dish", 230, 1010, .66, s + .05, anchor="foot", fps=14, inn="drop"); P.p("clyde", 850, 1090, .62, s + .25, anchor="foot", inn="drop")
            for i in range(4):
                u = ((t - s) * .75 + i / 4) % 1; x, y = lerp(270, 780, u), lerp(700, 470, u); r = 26 + 40 * sn(math.pi * u); P.trail([(x + r * cs(a), y + r * sn(a)) for a in np.linspace(-1.35, .55, 12)], (255, 215, 130), 9, sn(math.pi * u))
            P.p("clock", 265, 375 + 6 * sn(t * 2), .56 * (1 + .03 * sn(t * 19)), std - .05, fps=20, inn="pop"); bausteine.tag(P, "Houston, Texas", 245, 1112, 40, "blau", hou - .1, zwei - .1)
            for i, (dx, dy) in enumerate(((760, 690), (880, 610), (985, 700))): P.word("?", dx, dy, 120, loes - .7 + i * .22, zwei - .1, "gold", 0, "pop", wave=10)
        if t > zwei - .5:
            P.p("wall", X, 640, .80, None, sh=.3); P.p("cabin", X, 1050, .98, None, sh=.3); o = ss(ox2 - .15, ox2 + .3, t)
            P.p("neil_sleep", X - 215, 850 + 4 * sn(t * 2), .80, None, fps=12, rot=-74, sh=.3); P.p("buzz_sleep", X - 100, 985 + 4 * sn(t * 2 + 1), .82, None, fps=12, rot=-88, phase=.8, sh=.3)
            for i in range(7):
                u = t - schl + .7 - i * .42
                if 0 < u < 1.7: P.word("z", X - 330 + 130 * u + 40 * sn(u * 4 + i), 690 - 210 * u, 100 + 40 * u, t - 5, None, "cream", 0, "pop", wave=0, shine=-9)
            hx, hy = X + 325, 500; P.p("panel_apollo", hx + 5, hy + 6, .34, None); P.halo(hx, hy, 190, (255, 50, 40), .85 * (.5 + .5 * sn(t * 8)))
        oxi()

    # ------------------------------------------------ Loch: keine Loesung, Finger und Metall scheiden aus
    def loch_(P, t, oxi):
        s = s0["loch"]; HX, HY = 800, 650
        if t < rest + .3:
            q = 1 - ein((t - rest + .1) / .35, 2) if t > rest - .1 else 1; P.p("clock", 540, 610, .92 * q, s + .02, frame=15, sh=.4); P.word("Am Morgen", 540, 268, 140, mor - .12, rest - .2, "cream", .03, "pop"); P.p("strike", 540, 1040, .001, None)
            P.word("keine Lösung", 610, 985, 118, noch - .05, rest - .15, "gold", .025, "pop", maxw=760)
        if t > rest - .25:
            z, x, y = track([(0, (.02, 540, 700)), (rest - .25, (.78, 540, 730), .5, "back"), (fin - .2, (.80, HX - HL[0] * .8, HY), .45)], t); hx, hy = x + HL[0] * z, y + HL[1] * z; j = 6 * sn(t * 80) * (math.exp(-max(0, t - strom) * 5) * (t > strom) + math.exp(-max(0, t - metall - .1) * 5) * (t > metall + .1))
            P.halo(x, y, 640, (90, 190, 255), .28); P.p("panel_rund", x + j, y, z, None, rot=.8 * sn(t * 1.6))
            if t < fin: b = 1 + .08 * sn(t * 7); P.trail([(hx + 105 * b * cs(a), hy + 105 * b * sn(a)) for a in np.linspace(0, 6.4, 40)], (90, 210, 255), 12, ss(loch - .5, loch - .2, t)); P.word("Rest vom Knopf", 540, 262, 112, rest + .1, fin - .3, "cream", .02, "pop")
            P.halo(hx, hy, 150 + 20 * sn(t * 30), (255, 225, 90), .55 * ss(strom - .3, strom, t))
            for nm, a, b, bang, ln, sc, yo in (("glove", fin - .05, etw - .12, strom, 242, .85, -27), ("screwdriver", etw - .05, 99, metall + .12, 275, .72, 0)):
                if a < t < b + .4:
                    gx = track([(0, (-420.,)), (a, (hx - 200 - ln,), .55, "back"), (bang - .28, (hx - 20 - ln,), .24), (bang + .06, (hx - 190 - ln,), .3, "out"), (b, (-700.,), .35, "in")], t)[0]; e = max(0, t - bang) if t > bang else 9; P.p(nm, gx + 10 * sn(t * 70) * math.exp(-e * 5), hy - yo * 1.0 + 6 * sn(t * 3), sc, None, rot=-10 * math.exp(-e * 3) if e < 9 else 0)
            spark(P, hx, hy, strom, 4, 1); spark(P, hx, hy, metall + .12, 5, 2)
            P.word("STROM!", 540, 245, 160, strom - .05, etw - .1, "gold", .025, "pop"); [P.strike(330, 655, 480, q, strom + .45 + i * .12, etw - .1) for i, q in enumerate((-32, 32))]; P.word("ERST RECHT NICHT!", 540, 245, 112, schlecht - .05, None, "cream", .02, "pop"); [P.strike(310, 630, 500, q, schlecht + .35 + i * .12) for i, q in enumerate((-32, 32))]
        oxi()

    # ------------------------------------------------ Stift: Schultertasche -> Filzstift -> Klick
    def stift(P, t, oxi):
        s = s0["stift"]
        if t < ox3 + .1:
            out = ein((t - ox3 + .25) / .3, 2) * -900; P.halo(500, 760, 620, (255, 200, 110), .45); P.p("cabin", 500 + out, 1090, .80, None, sh=.3); pull = zieht + .1
            P.p("buzz", 500 + out, 1070, 1.03, None, anchor="foot", fps=20, sh=.3) if t < pull else P.p("buzz_stift", 500 + out, 1070, 1.03 * (1 + .10 * math.exp(-(t - pull) * 9)), None, anchor="foot", fps=20, sh=.3)
            P.halo(618, 700, 190, (255, 235, 150), ss(schu - .1, schu + .2, t) * (.7 + .3 * sn(t * 12)) * (1 - ss(pull, pull + .2, t))); P.burst(690, 610, pull, 26, "star", 460, 1., 15, size=.8); P.burst(690, 560, pull, 40, "spark", 520, .8, 16); P.halo(735, 540, 260, (255, 240, 170), .7 * ss(pull, pull + .2, t) * (t < ox3 - .2))
            P.label("Schultertasche", 815, 700, 52, (255, 232, 200), schu, pull); P.word("FILZSTIFT", 540, 268, 190, filz - .10, ox3 - .15, "gold", .03)
        elif t < vorn - .1 or t < vorn + .25:
            o = ein((t - vorn + .25) / .3, 2) * 1300; r = track([(0, (-60.,)), (ox3, (-14.,), .6, "back")], t)[0] + 3 * sn(t * 2.2); q = back((t - ox3 - .02) / .5, 1.6); P.halo(500, 560, 640, (255, 190, 90), .5); P.p("felt", 540 + o, 480 + 14 * sn(t * 2), .88 * max(.01, q), None, rot=r)
            u = t - ox3 - .45; cx, cy = 540 + (TIP + 90) * .88 * cs(math.radians(r)), 480 + (TIP + 90) * .88 * sn(math.radians(r))
            if u < .8: v = max(0, u); P.p("feltcap", cx - 60 * v + o, cy - 430 * v + 900 * v * v, .88 * max(.01, q), None, rot=r + 420 * v)
            P.burst(cx, cy, ox3 + .45, 18, "spark", 330, .6, 18); [P.word(c, x, y, 190, ernst + i * .12, vorn - .15, "cream", 0, "pop", wave=12) for i, (c, x, y) in enumerate((("?", 170, 270), ("!", 300, 235), ("?", 900, 250)))]
        if t > vorn - .2:
            x = lerp(-600, 405, eout((t - vorn + .2) / .5)); hx, hy = x + HL[0] * .70, 760 + HL[1] * .70; on = ss(klick, klick + .08, t); P.halo(x, 760, 560, (90, 190, 255) if not on else (110, 255, 160), .3 + .3 * on); P.p("panel_rund", x, 760 + 10 * math.exp(-max(0, t - klick) * 8) * sn((t - klick) * 50) * on, .70, None)
            P.halo(hx, hy, 220, (90, 255, 140), .9 * on * (.75 + .25 * sn(t * 9)))
            rr = -22; dst = track([(0, (900.,)), (vorn + .05, (330.,), .5, "back"), (passt - .05, (55.,), .5), (drk + .1, (-8.,), .28), (klick - .06, (-26.,), .10)], t)[0]; c, s_ = cs(math.radians(rr)), sn(math.radians(rr)); tx, ty = hx + dst * c, hy + dst * s_ + 5 * sn(t * 3) * (dst > 40); z = track([(0, (1.05,)), (passt - .1, (.92,), .5)], t)[0]; P.p("felt", tx - TIP * z * c, ty - TIP * z * s_, z, None, rot=rr)
            if met - .2 < t < passt + .3: P.trail([(tx + 74 * cs(a), ty + 74 * sn(a)) for a in np.linspace(0, 6.4, 40)], (90, 215, 255), 10, ss(met - .2, met, t) * (1 - ss(passt, passt + .3, t)))
            P.word("vorne nur Filz", 485, 285, 104, met - .15, drk - .1, "cream", .02, "pop"); P.word("KLICK!", 540, 285, 230, klick - .04, None, "gold", .02, "pop"); P.burst(hx, hy, klick, 60, "spark", 640, .9, 19); P.burst(hx, hy, klick, 16, "star", 560, 1., 20, size=.8)
        oxi()

    # ------------------------------------------------ Start: Aufstieg, Mutterschiff, Erde
    def start(P, t, oxi):
        s = s0["start"]; up = ein((t - zu - .02) / 1.0, 2.2); fl = ss(zu - .1, zu + .05, t)
        if t < erst + .05:
            dn = ein((t - erst + .45) / .5, 2) * 1300; P.planet("earth", 890, 510 + dn * .2, 80, lon=t * 8, lat=12, sun=(-38, 24), glow=(120, 180, 255)); floor(P, 540, 1310 + dn); P.p("descent", 540, 830 + dn, .74, None, sh=0); ax, ay = 540 + 3 * sn(t * 70) * fl, 750 - 620 * up + dn * .15
            P.p("pill_spaeter", 540, 250, .95, s + .08, zu - .15) ; P.label("nach 21 Std. 36 Min. auf dem Mond", 540, 352, 50, (255, 232, 200), s + .3, zu - .1)
            if fl > 0:
                flame(P, ax, ay + 88, 60 + 160 * up, 44, fl); R = np.random.default_rng(6)
                for i in range(16): u = (t - zu) * R.uniform(.7, 1.3); a = R.uniform(0, math.pi * 2); r = 270 * eout(u, 2) * R.uniform(.4, 1); P.halo(540 + r * cs(a), 838 + dn + r * sn(a) * .22 - 20 * u, 60 + 90 * u, (200, 195, 215), .20 * (1 - ss(.4, 1.3, u)) * (u > 0))
            P.p("ascent", ax, ay, .74 * .97, None, fps=0, frame=0, sh=0); P.burst(540, 840, zu, 60, "spark", 760, .8, 22) if t > zu else None; P.word("START!", 540, 300, 220, zu, erst - .35, "gold", .02, "pop") if t > zu else None
        else:
            m = mut + .36; e = ein((t - haus) / 1.1, 1.6); P.planet("earth", 250 - 40 * e, 480 + 60 * e, 90 + 260 * e, lon=t * 14 + 10, lat=14, sun=(-38, 24), glow=(120, 180, 255)); P.planet("moon", 760, 1560, 520, lon=t * 9, lat=8, sun=(-38, 24), glow=(180, 190, 235))
            cx, cy, cz = track([(0, (1500, 720, .78)), (erst - .05, (720, 720, .78), .85, "out"), (haus - .05, (330, 560, .16), 1.25, "in")], t); ax, ay, az = track([(0, (-250, 900, .62)), (erst - .05, (255, 735, .62), .85, "out"), (haus - .05, (-190, 1000, .55), 1.1)], t)
            P.trail([(cx + 300 * cz + k * 60, cy + k * 26) for k in (5, 4, 3, 2, 1, 0)], (90, 190, 255), 40 * cz + 4, ss(haus - .1, haus + .1, t)); P.p("ascent", ax, ay, az, None, rot=90 + 60 * e, fps=0, frame=0, sh=.3); P.p("csm", cx, cy + 6 * sn(t * 2), cz, None, fps=20, rot=-14 * ss(haus, haus + .4, t), sh=.3)
            P.p("pill_mutter", 560, 1010, .80, mut - .1, haus + .1); P.burst(420, 720, m, 16, "heart", 420, 1., 23, g=-60); P.burst(420, 720, m, 24, "spark", 380, .7, 24); P.word("HEIMFLUG!", 540, 262, 170, haus - .1, None, "gold", .025, "pop")
        oxi()

    # ------------------------------------------------ Preis: Versteigerung, eingetrocknet, Oxis Etui
    def preis(P, t, oxi):
        s = s0["preis"]
        if t < dab + .1:
            o = ein((t - dab + .22) / .3, 2) * 1300; P.halo(510 - o, 700, 640, (255, 190, 90), .5); P.p("podium", 510 - o, 1105, .84, s + .02, anchor="foot", inn="drop"); P.p("felt", 450 - o, 535 + 6 * sn(t * 2), .46, stf - .15, rot=-8, inn="drop"); P.p("knob", 705 - o, 535 + 6 * sn(t * 2 + 1), .30, kno - .12, fps=16, inn="drop")
            P.word("2026", 540, 290, 240, jahr - .12, verst - .15, "cream", .05); g0 = verst - .05; P.p("gavel", 885 + o, 975, .78, verst - .5, frame=(lambda u: 10 * (.5 - .5 * cs(2 * math.pi * u)) if u < 1 else 0)(max(0, (t - g0 + .16) / .42) % 1 if t < g0 + 1.2 else 1), sh=.3)
            [P.burst(825, 1050, g0 + .26 + i * .42, 16, "spark", 280, .5, 30 + i) for i in range(3)]
            v = int(857600 * eout((t - fuer + .1) / 1.35, 2.4)); P.count(f"{v // 1000}'{v % 1000:03d}" if v >= 1000 else f"{v}", 540, 275, 230, fuer - .15, dab - .1, "gold"); P.word("Dollar", 540, 415, 110, w("preis", 0, "Dollar") - .25, dab - .1, "cream", .03, "pop"); P.burst(470, 500, w("preis", 0, "Dollar"), 70, "confetti", 760, 1.6, 33, g=620)
        else:
            P.halo(540, 760, 620, (150, 170, 255), .35); P.p("paper", 510, 850, .92, dab - .02, inn="drop", rot=-3); k = cl((t - trock + .25) / .95); path = lambda u: (290 + 400 * u, 870 + 60 * sn(u * 15) - 40 * u); R = np.random.default_rng(3); n = int(70 * k)
            for i in range(n):
                if R.random() < .62 * (1 - i / 80) + .08: (x0, y0), (x1, y1) = P.xy(*path(i / 70))[:2], P.xy(*path((i + 1) / 70))[:2]; cv2.line(P.img, (int(x0), int(y0)), (int(x1), int(y1)), (150, 140, 140), 5, cv2.LINE_AA)
            x, y = path(k); r = -52 + 6 * sn(t * 24) * (0 < k < 1); z = .62; P.p("felt", x - TIP * z * cs(math.radians(r)), y - TIP * z * sn(math.radians(r)), z, dab, rot=r, sh=.4); P.word("eingetrocknet!", 540, 260, 128, trock - .08, s1["preis"] - .05, "gold", .02, "pop")
        oxi()
    def etui(P, t, oxi):       # gleiches Bild wie im Hook: Mond, Faehre, Etui - jetzt mit Filzstift
        P.planet("earth", 940, 455, 74, lon=t * 8 + 20, lat=12, sun=(-38, 24), glow=(120, 180, 255)); floor(P); shadow(P, 660, 1005, 200); P.p("lander", 660, 800, .62, None, sh=0); q = etu2 - .1; b = 1 + .08 * math.exp(-max(0, t - q) * 6) * (t > q)
        P.halo(345, 850, 480, (255, 190, 90), .5 * (1 - ss(T - .5, T - .25, t))); P.halo(310, 640, 230, (255, 240, 170), .9 * ss(q - .2, q, t) * (.8 + .2 * sn(t * 9)) * (1 - ss(T - .5, T - .25, t))); P.p("etui", 345, 1120, .80 * b, s0["etui"] + .05, T - .42, anchor="foot", inn="drop", rot=2 * sn(t * 3)); P.burst(310, 640, q, 22, "star", 520, 1., 35, size=.8); P.burst(310, 640, q, 40, "spark", 620, .9, 36)
        oxi()

    J = lambda **k: k; hit = ruck + .12
    return dict(
        counter=None, mood="suspense", theme=dict(hook="space", fund="cold", schalter="dusk", nacht="deep", loch="teal", stift="gold", start="space", preis="rose", etui="space"),
        trans=dict(fund="left", schalter="zoom", nacht="up", loch="zoom", stift="left", start="up", preis="left", etui="up"),
        scenes=dict(hook=hook, fund=fund, schalter=schalter, nacht=nacht, loch=loch_, stift=stift, start=start, preis=preis, etui=etui),
        cam=[(0, (0, 0, 1.0)), (ab, (0, 0, 1.05), .5), (e0 - .1, (0, 0, 1.0), .4), (s0["fund"], (0, 0, 1.0), .001), (da - .25, (CX, 0, 1.0), .6), (schw, (CX, 0, 1.06), .5), (kl - .2, (CX, 0, 1.0), .5), (s0["schalter"], (0, 0, 1.0), .001), (ver - .3, (CX, 0, 1.0), .55), (eng, (CX, 0, 1.08), .6), (hit + .25, (CX, 0, 1.02), .5), (s0["nacht"], (0, 0, 1.0), .001), (zwei - .25, (CX, 0, 1.0), .55), (schl, (CX, 0, 1.05), 1.2), (s0["loch"], (0, 0, 1.0), .001), (rest + .3, (0, 0, 1.08), 1.6), (fin - .2, (0, 0, 1.0), .4), (s0["stift"], (0, 0, 1.0), .001), (zieht, (0, 0, 1.06), .5), (ox3 - .2, (0, 0, 1.0), .3), (passt, (-60, 0, 1.10), .9), (klick, (0, 0, 1.0), .25), (s0["start"], (0, 0, 1.0), .001), (s0["preis"], (0, 0, 1.0), .001), (fuer, (0, 0, 1.05), 1.2), (dab - .1, (0, 0, 1.0), .3)],
        blur=[(da - .22, da + .2), (ver - .27, ver + .15), (zwei - .22, zwei + .2)], warp=[(.02, .5), (zu + .3, 1.3), (haus, 1.0), (da - .2, .3), (ver - .25, .3)],
        shake=[(snap, 20), (e0 + .32, 10), (ret, 6), (schw, 6), (geh + .38, 9), (ohne, 12), (hit, 22), (strom, 20), (metall + .12, 24), (zieht + .1, 8), (klick, 16), (verst + .2, 9), (verst + .62, 9), (verst + 1.04, 9), (w("preis", 0, "Dollar"), 8), (etu2 - .1, 8)], rumble=[(zu - .1, erst + .3, 9), (haus, s1["start"], 5)],
        flash=[(snap, .12), (strom, .16), (metall + .12, .18), (klick, .14), (zu, .14)],
        oxi=dict(
            keys=[(0, "shock", J(yaw=16, look=[22, 8])), (.6, "think", J(yaw=16, look=[22, 10])), (snap - .02, "shock", J(yaw=14, look=[18, 14])), (heim - .1, "sad", J(yaw=8, look=[14, 6])), (e0, "think", J(yaw=16, look=[20, 8], tilt=8)), (etu - .15, "up", J(yaw=14, look=[18, 8])),
                  (s0["fund"] - .1, "wave", J(yaw=-14, look=[-20, 4])), (neil, "sideL", J(yaw=-16, look=[-22, 4])), (da - .2, "fly", J(yaw=34, roll=16, legs="fly", fl=1.4, look=[18, 4])), (da + .5, "think", J(yaw=-16, look=[-22, -4])), (schw, "shock", J(yaw=-18, look=[-24, -6])), (kl, "sideL", J(yaw=-14, look=[-22, 8])), (ox1 - .15, "talk", J(yaw=-16, look=[-22, 6], tilt=10)), (w("fund", 2, "irgendwo") - .1, "shrug", J(yaw=-14, look=[-20, 6], tilt=-8)),
                  (s0["schalter"] - .1, "sideL", J(yaw=-14, look=[-20, 10])), (geh, "up", J(yaw=-12, look=[-18, 12])), (trw, "sideL", J(yaw=-18, look=[-24, 2])), (ohne, "shock", J(yaw=-14, look=[-20, 10])), (ver - .3, "fly", J(yaw=34, roll=16, legs="fly", fl=1.4, look=[18, 4])), (ver + .45, "think", J(yaw=18, look=[22, 8])), (hit, "shock", J(yaw=16, look=[22, 12])),
                  (s0["nacht"] - .1, "point", J(yaw=12, look=[14, 14])), (hou + .3, "think", J(yaw=12, look=[16, 10], tilt=8)), (zwei - .25, "fly", J(yaw=34, roll=16, legs="fly", fl=1.4, look=[18, 4])), (schl - .3, "hold", J(yaw=-14, look=[-20, 0])), (ox2 - .12, "shock", J(yaw=-10, look=[-14, 2])), (w("nacht", 1, "Jetzt") - .1, "shrug", J(yaw=-6, look=[-4, 4], tilt=8)),
                  (s0["loch"] - .1, "sad", J(yaw=14, look=[18, 12])), (rest, "think", J(yaw=16, look=[22, 10])), (loch - .1, "side", J(yaw=16, look=[22, 10])), (fin - .1, "hold", J(yaw=16, look=[22, 10])), (strom, "shock", J(yaw=14, look=[20, 12])), (etw, "think", J(yaw=14, look=[20, 10], tilt=8)), (metall + .1, "shock", J(yaw=14, look=[20, 12])), (schlecht + .2, "shrug", J(yaw=8, look=[8, 4], tilt=-8)),
                  (s0["stift"] - .1, "think", J(yaw=-16, look=[-22, 8])), (zieht, "shock", J(yaw=-16, look=[-22, 14])), (filz + .2, "up", J(yaw=-14, look=[-20, 14])), (ox3 - .15, "shock", J(yaw=-10, look=[-16, 16])), (ernst - .1, "shrug", J(yaw=-10, look=[-12, 12], tilt=10)), (vorn - .1, "sideL", J(yaw=-14, look=[-20, 12])), (passt, "hold", J(yaw=-16, look=[-22, 12])), (klick, "up", J(yaw=-10, look=[-16, 12])),
                  (s0["start"] - .1, "salute", J(yaw=16, look=[20, 10])), (zu, "shock", J(yaw=16, look=[18, 18])), (erst + .3, "fly", J(yaw=34, roll=20, legs="fly", fl=2.0, look=[18, 8])), (haus - .1, "up", J(yaw=-14, look=[-18, 16])),
                  (s0["preis"] - .1, "side", J(yaw=16, look=[22, 8])), (verst, "hips", J(yaw=14, look=[20, 8])), (geld, "shock", J(yaw=10, look=[14, 16])), (dab - .1, "think", J(yaw=-14, look=[-20, 8])), (trock, "sad", J(yaw=-14, look=[-20, 4])), (ox4 - .15, "up", J(yaw=-10, look=[-14, 6])), (etu2 - .3, "sideL", J(yaw=-18, look=[-24, 6])), (T - .75, "fly", J(yaw=24, roll=14, legs="fly", fl=1.6, look=[16, 6]))],
            hops=[snap + .02, etu, schw + .05, ox1, geh + .4, hit + .02, ox2, strom + .02, metall + .14, zieht + .12, ox3, klick + .02, w("preis", 0, "Dollar"), ox4, etu2], spins=[(klick + .35, .6), (haus + .3, .6)],
            pos=[(0, (205, 1165, .50)), (e0 - .1, (165, 1165, .48), .5), (s0["fund"] - .15, (945, 1165, .40), .6), (da - .25, (940, 1165, .44), .5), (kl - .2, (945, 1165, .42), .4), (ox1 - .25, (800, 1185, .80), .45, "back"), (s0["schalter"] - .15, (915, 1165, .46), .5), (ver - .3, (150, 1165, .38), .5),
                 (s0["nacht"] - .15, (555, 1165, .40), .5), (zwei - .25, (880, 1165, .46), .5), (ox2 - .25, (790, 1185, .82), .45, "back"), (s0["loch"] - .15, (150, 1165, .46), .5), (fin - .2, (165, 1168, .42), .5), (s0["stift"] - .15, (900, 1165, .52), .5), (ox3 - .25, (760, 1190, .72), .45, "back"), (vorn - .15, (890, 1175, .52), .5),
                 (s0["start"] - .15, (165, 1165, .48), .5), (erst + .2, (880, 1165, .44), .5), (s0["preis"] - .15, (150, 1165, .44), .5), (dab - .15, (900, 1170, .52), .5), (ox4 - .25, (800, 1185, .78), .45, "back"), (T - .50, (1320, 760, .55), .5, "in")],
            face=[(0, "wow"), (.6, "think"), (snap - .05, "wow"), (heim, "sad"), (e0 + .1, "think"), (etu - .1, "joy"), (s0["fund"], "joy"), (da, "think"), (schw, "wow"), (kl + .1, "happy"), (ox1 - .1, "think"), (s0["schalter"], "happy"), (geh, "joy"), (ohne - .05, "wow"), (ver, "think"), (hit, "wow"), (s0["nacht"], "think"), (zwei, "meh"), (ox2 - .1, "wow"), (s0["loch"], "sad"), (rest, "think"), (strom, "wow"), (etw, "think"), (metall + .1, "wow"), (schlecht + .2, "meh"), (s0["stift"], "think"), (zieht, "wow"), (filz + .1, "joy"), (ox3 - .1, "wow"), (vorn, "think"), (passt, "wow"), (klick, "joy"), (zu, "wow"), (mut, "joy"), (haus + .3, "love"), (s0["preis"], "happy"), (geld, "wow"), (dab, "think"), (trock, "sad"), (ox4 - .1, "joy")]),
        sfx=[(.02, "whoosh", .28), (.42, "whoosh", .20), (snap, "crack", .55), (snap, "impact", .50), (snap + .1, "glitch", .14), (e0 + .30, "hit", .32), (ret - .1, "pop", .35), (etu, "ding", .28),
             (V.lt("fund", 0), "hit", .26), (neil, "pop", .22), (buzz, "pop", .22), (da - .3, "whoosh", .24), (schw, "sparkle", .35), (kl + .4, "hit", .28), (has, "ding", .20), (ox1 + .1, "pop", .25), (ox1 + .42, "pop", .22), (ox1 + .74, "pop", .20),
             (geh - .1, "whoosh", .2), (geh + .38, "hit", .38), (sich, "pop", .32), (trw, "riser", .14), (ohne - .02, "crack", .4), (ohne, "wrong", .24), (kein + .12, "impact", .36), (ver - .3, "whoosh", .24), (ein_, "whoosh", .16), (hit, "impact", .60), (hit + .02, "crack", .4),
             (std - .1, "tick_loop", .26, zwei - std), (hou - .1, "radio", .20), (loes - .6, "pop", .22), (zwei - .25, "whoosh", .22), (ox2, "oxi_blip", .22), (mor - .1, "ding", .28), (noch, "wrong", .18), (rest - .2, "whoosh", .24), (loch - .3, "sting", .14), (fin, "whoosh", .16), (strom, "glitch", .34), (strom, "explosion", .14), (etw, "whoosh", .16), (metall + .12, "glitch", .40), (metall + .12, "explosion", .18), (schlecht, "hit", .3),
             (schu - .1, "riser", .16), (zieht + .1, "sparkle", .45), (zieht + .1, "hit", .3), (filz + .1, "impact", .36), (ox3 + .45, "pop", .4), (vorn - .1, "whoosh", .22), (met, "ding", .2), (passt, "riser", .20), (klick, "hit", .60), (klick + .04, "correct", .38),
             (s0["start"] + .1, "pop", .3), (zu - .1, "rocket", .50), (zu, "impact", .36), (mut + .35, "ding", .30), (mut + .42, "sparkle", .28), (haus, "whoosh", .3), (jahr + .1, "hit", .32), (stf, "pop", .22), (kno, "pop", .22), (verst + .2, "hit", .5), (verst + .62, "hit", .5), (verst + 1.04, "hit", .5), (fuer - .1, "drumroll", .22), (w("preis", 0, "Dollar"), "correct", .34), (dab, "whoosh", .2), (trock + .1, "wrong", .24), (ox4 + .25, "hit", .26), (etu2 - .1, "sparkle", .42), (T - .7, "whoosh", .2)])
