"""sonne-planeten-3d: Nachtwaechter Oxi darf erst schlafen, wenn alle Planeten aus sind (31.12.2026, Umbau von sonne-planeten).
Zum Wiederverwenden: pl() Planet als Lampe (an/aus, samt Ringen) · turm() Wachturm in der Bergnacht · bett() Oxi im Bett (zwei Schichten) · tafel() Wachtafel mit Haken · zeit() Uhr mit laufenden Zeigern · weg() Lichtweg als Bahn im echten Verhaeltnis · schein() Lichtkegel."""
import math, numpy as np, cv2, bausteine, ablaeufe, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, W, H
from gewicht_3d import tp, himmel, ruhig, nachhall, linie, flirren, schnuppe, sterne
from sonnenfahrt_3d import oxi_an, poly
from neptun_3d import okular
from sonne_820_3d import kurve, ell, licht_, oxi_g, erde, mix
from tunnel_erde_3d import zzz
sn, cs, pi, rad = math.sin, math.cos, math.pi, math.radians
GOLD, EIS = (255, 206, 92), (150, 200, 255)
S3.THEMES.update(sp_ring=((60, 10, 40), (150, 30, 60), (220, 90, 60), (110, 20, 60), (255, 170, 90)))

# ------------------------------------------------------------------ Helfer
def pl(P, name, x, y, R, an=1., mood="happy", look=(0, 0), lon=None, glut=1., rest=1.):
    """Planet als Lampe: an = 1 leuchtet, 0 erloschen (rest = wie gut man die dunkle Kugel noch ahnt)"""
    X, Y, z = P.xy(x, y); r = R * z
    if r < 2 or X + r * 2.6 < 0 or X - r * 2.6 > W: return
    c = dict(moon=(214, 224, 255), mercury=(220, 210, 200), venus=(255, 232, 160), mars=(255, 130, 80), jupiter=(255, 200, 140), saturn=(255, 222, 150), uranus=(150, 240, 250), neptune=(90, 150, 255)).get(name, (200, 210, 255))
    an > .02 and P.halo(x, y, R * 2.3, c, .62 * an * glut); sp = S3.planet_img(name, r, P.t * 9 if lon is None else lon, 8 if name != "saturn" else 14, (-26, 20)); k = lerp(.055 * rest, 1.10, an)
    S3.blit(P.img, sp, X, Y, r / sp.R, 0, 1. if an > .5 else lerp(.90 * rest + .08, 1., an * 2), tint=(k, k, k))
    if an < .98: ov = P.img.copy(); cv2.circle(ov, (int(X * 16), int(Y * 16)), int(r * 16), (104, 62, 56) if rest > 1 else (60, 32, 28), -1, cv2.LINE_AA, 4); cv2.addWeighted(ov, .86 * (1 - an) * min(1, rest), P.img, 1 - .86 * (1 - an) * min(1, rest), 0, P.img)
    if an < .98: kurve(P, ell(x, y, R * .99, R * .99), (120, 130, 220), 4, .60 * (1 - an) * rest)
    if mood and R > 15: P.eyes(x, y, R, mood, P.t, look, 1. if an > .5 or rest > 1 else .45 + .55 * an)
def klick(P, x, y, R, t0):      # Lampe geht aus: Funken und Ring
    e = P.t - t0
    if 0 < e < .7: P.burst(x, y, t0, 22, "spark", R * 2.6 + 90, .6, 3); kurve(P, ell(x, y, R * (1.05 + .45 * eout(e / .6)), R * (1.05 + .45 * eout(e / .6))), (190, 210, 255), 8 * (1 - e / .7) + 1, .8 * (1 - e / .7))
def aus(t, t0): return float(np.interp(t, (t0 - .34, t0 - .22, t0 - .12, t0 + .16), (1., .72, .92, 0.)))      # flackert kurz, dann aus (weich genug fuer check3d)
def rand(f):      # beim Hereinfahren nichts ausserhalb des eigenen Abschnitts zeichnen
    def g(P, *a, **k):
        x0, x1 = int(P.xy(-120, 0)[0]), int(P.xy(1200, 0)[0]); alt = P.img.copy() if x0 > 0 or x1 < W else None; f(P, *a, **k)
        if alt is not None and x0 > 0: P.img[:, :min(W, x0)] = alt[:, :min(W, x0)]
        if alt is not None and x1 < W: P.img[:, max(0, x1):] = alt[:, max(0, x1):]
    return g
@rand
def nacht(P, y=1060, hell=1.):
    himmel(P, (5, 7, 26), (30, 44, 104), 1., -100, 1050); sterne(P, 1., 150, 940, 7)
    tp(P, "almnacht", 540, y, .80, (1.15, 1.1, 1.1)); sp = prop("almnacht")["spr"][0]; X, Y, z = P.xy(540, y); k = int(Y + (sp.h / 2 - 5) * .8 * z); x0, x1 = max(0, int(X - sp.w / 2 * .8 * z)), min(W, int(X + sp.w / 2 * .8 * z))
    if 0 < k < H and x1 > x0 + 4: c = P.img[k - 3:k, x0:x1].astype(np.float32).mean((0, 1)); P.img[k - 1:, x0:x1] = (c * np.linspace(1, .45, H - k + 1)[:, None, None]).astype(np.uint8)
@rand
def turm(P, x=540, y=1385, s=.84, licht=1.):      # Oxis Fuesse stehen bei y - 250 * s / .82
    P.halo(x, y - 330, 520, (255, 170, 80), .32 * licht); tp(P, "wachturm", x, y, s, (.86, .84, .92))
def rohr(P, x, y, s, rot=0., flip=False): tp(P, "zeitfernrohr", x, y, s, (.92, .90, .96), rot, 0, flip=flip, sh=.35)
def laterne(P, x, y, s, a=1.): P.halo(x, y, 330 * s / .4 * (1 + .04 * sn(P.t * 9)), (255, 180, 80), .60 * a); tp(P, "nachtlaterne", x, y, s, sh=.3)
def bett(P, x, y, s, oxi=0., hoch=0., tint=(1, 1, 1)):
    """Oxis Bett von vorn; oxi > 0: er sitzt darin (oxi = Groesse im Verhaeltnis), hoch = faehrt hinein"""
    tp(P, "oxibett_h", x, y, s, tint, sh=.4); oxi and oxi_an(P, x, y + 215 * s - hoch, 1.20 * s * oxi); tp(P, "oxibett_v", x, y, s, tint)
ZEILEN = [("Mond", "3 s"), ("Venus", "15 min"), ("Mars", "30 min"), ("Jupiter", "1 h"), ("Saturn", "2,5 h"), ("Uranus", "5 h"), ("Neptun", "8 h")]
VOR = ("< ", "< ", "< ", "> ", "", "", "")
def tafel(P, x, y, s, zeiten, rot=0., ab=0, bis=7):
    """Wachtafel: zeiten[i] = Zeit, zu der Zeile i abgehakt wird (99 = noch nicht)"""
    tp(P, "wachtafel", x, y, s * 1.257, rot=rot, sh=.45); n = bis - ab; h = 890 * s / max(n, 5)
    for j, i in enumerate(range(ab, bis)):
        yy = y + (j - (n - 1) / 2) * h; da = P.t > zeiten[i]; sz = int(78 * s) if n < 6 else int(72 * s); nm, w = ZEILEN[i]; b = S3.F(sz).getlength(nm) / 2; P.label(nm, x - 325 * s + b, yy, sz, (255, 255, 255) if not da else (170, 186, 214)); 
        if da: w_ = VOR[i] + w; b2 = S3.F(int(sz * .86)).getlength(w_) / 2; P.label(w_, x + 235 * s - b2, yy, int(sz * .86), GOLD, zeiten[i])
        if da: k = cl((P.t - zeiten[i]) / .22); X, Y = x + 292 * s, yy; q = [(X - 34 * s, Y), (X - 8 * s, Y + 26 * s), (X + 42 * s, Y - 36 * s)]; kurve(P, [q[0], (lerp(q[0][0], q[1][0], min(1, k * 2)), lerp(q[0][1], q[1][1], min(1, k * 2)))], (96, 240, 130), 15 * s + 2); k > .5 and kurve(P, [q[1], (lerp(q[1][0], q[2][0], k * 2 - 1), lerp(q[1][1], q[2][1], k * 2 - 1))], (96, 240, 130), 15 * s + 2)
        else: kurve(P, [(x + 262 * s, yy), (x + 322 * s, yy)], (110, 128, 160), 6 * s + 1)
def kreis(P, x, y, r, col): X, Y, z = P.xy(x, y); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(r * z * 16), tuple(col[::-1]), -1, cv2.LINE_AA, 4)
def zeit(P, x, y, R, h):
    """Uhr, h = Stunden (Zeiger laufen)"""
    P.halo(x, y, R * 1.8, (255, 190, 110), .4); kreis(P, x + 6, y + 14, R * 1.13, (10, 8, 26)); kreis(P, x, y, R * 1.13, (255, 122, 38)); kreis(P, x, y, R * 1.02, (200, 84, 20)); kreis(P, x, y, R * .97, (255, 248, 232))
    for i in range(12): a = i * pi / 6; r0 = .74 if i % 3 == 0 else .82; kurve(P, [(x + R * r0 * sn(a), y - R * r0 * cs(a)), (x + R * .90 * sn(a), y - R * .90 * cs(a))], (43, 47, 69), R * (.07 if i % 3 == 0 else .035))
    for a, l, th in ((h * pi / 6, .48, .085), (h * 2 * pi, .72, .055)): kurve(P, [(x - R * .10 * sn(a), y + R * .10 * cs(a)), (x + R * l * sn(a), y - R * l * cs(a))], (43, 47, 69), R * th)
    kreis(P, x, y, R * .08, (255, 90, 42))
def schein(P, a, b, w0, w1, col=(255, 236, 170), k=.5):      # Lichtkegel von a nach b
    d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d; [poly(P, [(a[0] + nx * w0 * q, a[1] + ny * w0 * q), (b[0] + nx * w1 * q, b[1] + ny * w1 * q), (b[0] - nx * w1 * q, b[1] - ny * w1 * q), (a[0] - nx * w0 * q, a[1] - ny * w0 * q)], col, k / 2, True) for q in (1., .6)]
def leer_(P, x, y, R): [kurve(P, ell(x, y, R, R, P.t * .3 + i * pi / 7, P.t * .3 + (i + .58) * pi / 7, 7), (232, 222, 255), 6, .8) for i in range(14)]
def roter_stern(P, x, y, r): P.halo(x, y, r * 3.6, (255, 70, 50), .9); P.sonne(x, y, r, "stern_rot")

@rand
def ufer(P):      # Ufer auf Proxima b
    tp(P, "proximaufer", 540, 1070, .92); sp = prop("proximaufer")["spr"][0]; X, Y, z = P.xy(540, 1070); k = int(Y + (sp.h / 2 - 6) * .92 * z); x0, x1 = max(0, int(X - sp.w * .46 * z)), min(W, int(X + sp.w * .46 * z))
    if 0 < k < H and x1 > x0 + 4: c = P.img[k - 3:k, x0:x1].astype(np.float32).mean((0, 1)); P.img[k - 1:, x0:x1] = (c * np.linspace(1, .5, H - k + 1)[:, None, None]).astype(np.uint8)
# ------------------------------------------------------------------ Regie
def direct(V):
    Z = worte(V); T = V.dur; HK, WA, NA, JU, SA, NE, EN = (Z[k] for k in ("hook", "warum", "nah", "jupiter", "saturn", "neptun", "ende"))
    tS = .14; tM = HK("aus") + .06; tL = WA("zurück") + 1.36; tME = NA("Viertelstunde") - .1; tV = NA("durch") - .02; tMA = NA("Stunde") + .02; tJ = JU("weiter") + .18; tSA = SA("Stunden") + .02; tU = NE("aus") - .02; tN = NE("durch") + .06
    HAK = [HK.a - 9, tV + .15, tMA + .15, tJ, tSA, tU, tN]
    def reihe(P, t, y=0, gr=1., mood=None, an=(1, 1, 1, 1, 1)):      # die fuenf Planeten, die man von Auge sieht
        for i, (n, x, yy, R) in enumerate((("mercury", 120, 640, 28), ("venus", 262, 520, 58), ("mars", 418, 660, 44), ("jupiter", 640, 500, 124), ("saturn", 880, 650, 68))): pl(P, n, x, yy + y + 9 * sn(t * 1.7 + i), R * gr, an[i], mood[i] if mood else "happy")

    def hook(P, t, oxi):
        h = HK; c1 = h[1] - .14; c2 = h("Wie") - .14; Q = P.teil(0, c1, None, "links")
        if Q:      # der Vollmond geht aus
            himmel(Q, (6, 6, 24), (30, 26, 74), 1., -100, 1300); sterne(Q, 1., 160, 1250); a = aus(t, tM); x, y, R = 610, 690, 238
            pl(Q, "moon", x, y, R, a, "happy" if t < tS else "wow", (-5, 5), lon=-4 + t * 2); klick(Q, x, y, R, tM); t < tS + .1 and Q.halo(x, y, 520, (255, 246, 220), .3)
            tp(Q, "lichtschalter", 900, 972, .56, frame=19 * cl((t - tS) / .12) * .65, sh=.45); Q.tag("Sonne", 900, 784, 52, "gold", -9); Q.tag("AUS", 900, 1145, 46, "rot", tS + .1); s_ = 2.6 * cl((t - tS) / (tM - tS))
            Q.word("MOND AUS!", 540, 270, 170, tM, None, "eis", .02, "pop"); t < tM + .02 and Q.word("VOLLMOND", 540, 270, 160, -.6, None, "cream", 0, "pop"); t > tS and Q.count(f"{s_:.1f} s".replace(".", ","), 205, 505, 120, tS, None, "gold"); Q.tag("Gedankenexperiment", 540, 385, 40, "dunkel", -9)
            schnuppe(Q, 2.2, 130, 420, 330, 120); schnuppe(Q, 3.0, 640, 900, 300, 100); oxi_an(Q, 230, 1165, .70)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # Oxi auf seinem Turm
            nacht(Q); reihe(Q, t); turm(Q); bett(Q, 868, 985, .33); rohr(Q, 215, 1000, .40); oxi_an(Q, 510, 1140, .60)
            Q.word("NACHTWÄCHTER", 540, 270, 128, h("Nachtwächter") - .05, h("alle") - .1, "gold", .014, "pop"); Q.word("ALLE MÜSSEN AUS!", 540, 270, 118, h("alle"), None, "eis", .012, "pop"); [t > h("alle") + .1 * i and Q.pfeil(x, y - 60, x, y, 11, (255, 226, 150), .9, h("alle") + .1 * i) for i, (x, y) in enumerate(((262, 440), (640, 350), (905, 540)))]
        Q = P.teil(c2, None, "rechts")
        if Q:      # nah: muede Augen, Fernrohr mit rotem Stern
            nacht(Q, 1090); turm(Q, 560, 1500, 1.15); bett(Q, 930, 930, .52); rohr(Q, 235, 940, .62); oxi_an(Q, 600, 1180, .88); k = back((t - h("lange") + .1) / .4, 1.5) if t > h("lange") - .1 else 0
            if k > .05:
                def blick(q): sterne(q, 1., 60, 900, 12); roter_stern(q, 225, 560, 40)
                okular(Q, 225, 560, 130 * k, blick); 
            Q.word("WIE LANGE WACH?", 540, 270, 130, h("Wie") - .05, None, "cream", .012, "pop"); pl(Q, "jupiter", 830, 470, 88, 1, "happy"); pl(Q, "venus", 560, 420, 34, 1, None); schnuppe(Q, h("muss"), 500, 420, 340, 120)
        ruhig(P, .74); nachhall(P)

    def warum(P, t, oxi):
        h = WA; c1 = h("Sie") - .14; c2 = h("wie") + .75; c3 = h[1] - .16; Q = P.teil(h.a, c1, None, "links")
        if Q:      # kein eigenes Licht: keine Birne drin
            himmel(Q, (34, 18, 84), (120, 60, 130), 1., -100, 1300); sterne(Q, .9, 110, 1200, 5); Q.strahlen(540, 620, 900, (200, 160, 255), 14, .13, 9); tn = h("nicht") - .06
            for i, (n, x, y, R) in enumerate((("moon", 230, 560, 128), ("mars", 540, 760, 118), ("venus", 850, 560, 128))):
                k = 1 - ss(tn + .08 * i, tn + .08 * i + .25, t); pl(Q, n, x, y + 10 * sn(t * 2 + i), R, .22 + .78 * k, "happy" if t < tn else "sad"); tb = h("leuchten") - .1 + .08 * i
                if t > tb: e = back((t - tb) / .35); tp(Q, "birne_alt", x + 70, y + R + 70, .27 * e, (1.6, 1.6, 1.6), 8 * sn(t * 3 + i), frame=0, sh=.3); t > tn + .1 * i and Q.strike(x + 70, y + R + 70, 190, -40, tn + .1 * i)
            Q.word("KEIN EIGENES LICHT", 540, 270, 112, h("leuchten") - .12, None, "gold", .010, "pop"); oxi_an(Q, 160, 1165, .52)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # Fahrrad im Dunkeln, Taschenlampe trifft den Reflektor
            himmel(Q, (6, 8, 26), (26, 32, 72), 1., -100, 1000); sterne(Q, .9, 90, 700, 9); poly(Q, [(-200, 985), (1300, 985), (1300, 2100), (-200, 2100)], (30, 32, 52)); [poly(Q, [(x - 60, 1120), (x + 90, 1120), (x + 80, 1140), (x - 75, 1140)], (214, 214, 226), .8) for x in range(-40, 1300, 300)]
            zl = h("werfen") - .1; L = ss(zl, zl + .12, t); rx, ry = 777, 745; tp(Q, "fahrrad", 400, 730, .74, mix((.50, .42, .38), (.86, .82, .80), L), sh=.5); lx, ly = 985, 560
            if L > .02: schein(Q, (lx - 70, ly + 62), (rx, ry), 34, 62, (255, 240, 190), .75 * L); schein(Q, (rx + 10, ry), (rx + 330, ry + 330), 14, 150, (255, 60, 50), .75 * L); Q.halo(rx, ry, 230 * (1 + .06 * sn(t * 22)), (255, 60, 50), 1. * L); Q.halo(rx, ry, 90, (255, 220, 200), L); [linie(Q, (rx - 120 * cs(b), ry - 120 * sn(b)), (rx + 120 * cs(b), ry + 120 * sn(b)), 5, (255, 200, 190), .7 * L) for b in (.4, 1.97)]
            tp(Q, "taschenlampe", lx, ly, .50, rot=-41, flip=True, sh=.3); Q.word("NUR ZURÜCKGEWORFEN", 540, 270, 108, h("Sonnenlicht") - .05, None, "cream", .010, "pop"); Q.tag("Reflektor", 600, 930, 56, "rot", h("Sonnenlicht") - .05); Q.pfeil(690, 885, 755, 800, 13, (255, 200, 190), 1., h("Sonnenlicht")); oxi_an(Q, 925, 1168, .44)
        Q = P.teil(c2, c3, "rechts", "links")
        if Q:      # Reflektor und Mars: Licht an, Licht aus
            a = aus(t, tL); himmel(Q, mix((12, 10, 34), (46, 24, 84), a), mix((22, 20, 56), (150, 74, 110), a), 1., -100, 1300); sterne(Q, .9, 110, 1200, 3); sx, sy = 540, 420
            if a > .02: [schein(Q, (sx, sy), (x, 760), 40, 190, (255, 232, 150), .55 * a) for x in (285, 795)]; Q.halo(sx, sy, 250, (255, 190, 80), .8 * a); Q.planet("sun", sx, sy, 88, lon=t * 14); Q.eyes(sx, sy, 88, "happy", t)
            else: leer_(Q, sx, sy, 84)
            Q.halo(285, 760, 340, (255, 60, 50), .85 * a); tp(Q, "reflektor", 285, 760, .44, mix((.40, .30, .36), (1.25, 1.2, 1.15), a), sh=.4); pl(Q, "mars", 795, 760, 172, a, "happy" if t < tL else "sad"); klick(Q, sx, sy, 90, tL); [klick(Q, x, 760, 170, tL) for x in (285, 795)]
            Q.word("=", 540, 770, 170, c2 + .1, None, "gold", 0, "pop"); Q.tag("Reflektor", 235, 1000, 52, "rot", c2 + .1); Q.tag("Planet", 825, 1000, 52, "orange", c2 + .2); Q.word("LICHT WEG!", 540, 268, 150, tL, None, "eis", .014, "pop"); oxi_an(Q, 540, 1172, .42)
        Q = P.teil(c3, None, "rechts")
        if Q:      # ertappt
            himmel(Q, (120, 40, 90), (230, 110, 80), 1., -100, 1300); Q.strahlen(700, 600, 1000, (255, 210, 150), 16, .20, 10); ts = h("Schummler") - .05
            for i, (n, x, y, R) in enumerate((("moon", 640, 520, 150), ("mars", 905, 760, 112), ("venus", 640, 880, 96))): pl(Q, n, x + (5 * sn(t * 30 + i) if t > ts else 0), y + 8 * sn(t * 2 + i), R, .75, "wow" if t < ts else "sad", (-6, 4), glut=.4)
            Q.stempel("SCHUMMLER!", 600, 270, ts, sz=112, rot=-6); Q.blase("Ertappt!", 905, 500, 50, ts + .45); oxi_an(Q, 265, 1178, .86)
        ruhig(P, .74); nachhall(P)

    def nah(P, t, oxi):
        h = NA; c1 = h[1] - .14; tA, tZ = h("ankommt") + .12, h("zurückkehrt") + .62; Q = P.teil(h.a, c1, None, "links")
        if Q:      # der Weg des letzten Lichts
            himmel(Q, (8, 14, 46), (26, 60, 120), 1., -100, 1300); sterne(Q, 1., 150, 1250, 11); A, B, C = (190, 500), (835, 585), (330, 985); lt = h("letzte") - .05; leer_(Q, *A, 92); Q.tag("Hier war die Sonne", 250, 640, 40, "dunkel", h.a + .1)
            pl(Q, "jupiter", *B, 150, aus(t, tZ + .3) if t > tA else 1, "happy" if t < tA else "wow", (-6, 2)); erde(Q, *C, 112, "happy", .12, t * 14, (30, 20), (6, -4)); kurve(Q, [A, (B[0] - 150, B[1] - 6)], (140, 150, 220), 5, .5); kurve(Q, [(B[0] - 110, B[1] + 110), (C[0] + 100, C[1] - 60)], (140, 150, 220), 5, .5)
            k1 = cl((t - lt) / (tA - lt)); k2 = ss(tA + .05, tZ, t); p = (lerp(A[0], B[0] - 175, k1), lerp(A[1], B[1] - 8, k1)) if t < tA + .05 else (lerp(B[0] - 175, C[0] + 125, k2), lerp(B[1] + 60, C[1] - 75, k2)); p0 = A if t < tA + .05 else (B[0] - 150, B[1] + 50)
            t > lt and k2 < .999 and (Q.trail([(lerp(p0[0], p[0], i / 9), lerp(p0[1], p[1], i / 9)) for i in range(10)], (90, 206, 255), 20, .7), licht_(Q, *p, 46, "happy" if t < tA else "joy", (5 if t < tA else -5, 0))); klick(Q, B[0] - 150, B[1], 60, tA)
            Q.word("LETZTES LICHT", 540, 268, 138, h("letzte") - .05, h("Zeit") - .05, "gold", .012, "pop"); Q.word("HIN …", 400, 240, 140, h("Zeit") + .05, None, "cream", .012, "pop"); Q.word("UND ZURÜCK!", 540, 372, 112, tA + .1, None, "gold", .012, "pop"); oxi_an(Q, 900, 1168, .50)
        Q = P.teil(c1, None, "rechts")
        if Q:      # Wachtafel: Venus und Mars gehen aus
            nacht(Q, 1100); turm(Q, 540, 1500, 1.0); tafel(Q, 285, 800, .56, HAK, bis=5); k = ss(h("Mars") - .3, h("Mars") + .1, t); av, am = aus(t, tV), aus(t, tMA); pl(Q, "mercury", 965, 420, 30, aus(t, tME), None); klick(Q, 965, 420, 30, tME)
            pl(Q, "venus", 790, 560 - 60 * k, lerp(140, 84, k), av, "happy" if t < tV - .3 else "wow", (-4, 4)); klick(Q, 790, 540, 130, tV); pl(Q, "mars", lerp(960, 835, k), lerp(840, 745, k), lerp(56, 130, k), am, "happy" if t < tMA - .3 else "wow", (-4, 2)); klick(Q, 835, 745, 130, tMA)
            Q.word("UNTER 15 MINUTEN", 540, 268, 116, h("Viertelstunde") - .1, h("Mars") - .1, "gold", .010, "pop"); Q.word("UNTER 30 MINUTEN", 540, 268, 116, h("keine"), None, "rot", .010, "pop"); schnuppe(Q, c1 + .4, 560, 340, 330, 100); oxi_an(Q, 615, 1172, .46)
        ruhig(P, .74); nachhall(P)

    def arme(P, x, y, R, k, g=1.):      # Boxarme links und rechts an Jupiter, k = 1 angespannt, 0 schlaff
        s = R / 235 * g; f = int(29 * cl(k)); pxu = 760 / 5.2; dx, dy = (-1.3 - .15) * pxu * s, 0.; [tp(P, "muskelarm", x + q * (R * .88 - dx), y + R * .02 - dy, s, frame=f, flip=q < 0, sh=.3) for q in (-1, 1)]
    def jupiter(P, t, oxi):
        h = JU; c1, c2, c3, c4 = h[1] - .14, h[2] - .16, h[3] - .16, h("Es") - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Jupiter im Boxring
            himmel(Q, (60, 14, 60), (214, 70, 60), 1., -100, 1300); Q.strahlen(540, 640, 1100, (255, 200, 120), 18, .28, 14); [schein(Q, (x, -40), (540 + (540 - x) * .25 + 90 * sn(t * 1.6 + x), 900), 20, 190, (255, 240, 200), .20) for x in (90, 990)]
            tj = h("Jupiter") - .1; k = back((t - tj + .25) / .5, 1.4) if t > tj - .25 else .001; pu = 1 + .025 * sn(t * 9); g = h("Grösste") - .1; y = 690 + 900 * (1 - min(1, k)); arme(Q, 540, y, 215 * pu, ss(g - .1, g + .35, t) - .10 * (sn(t * 8) * .5 + .5) * (t > g + .4)); pl(Q, "jupiter", 540, y, 215 * pu, 1, "happy")
            for q, th in ((955, 15), (1035, 15), (1115, 15)): linie(Q, (-150, q), (1250, q), th, ((232, 48, 63), (255, 248, 236), (63, 127, 224))[(q - 955) // 80])
            [poly(Q, [(x - 26, 915), (x + 26, 915), (x + 26, 1900), (x - 26, 1900)], (40, 84, 190)) for x in (20, 1060)]; Q.word("JUPITER", 540, 262, 170, tj + .1, h("Gewinnt") - .15, "gold", .014, "pop"); Q.word("GEWINNT ER?", 540, 262, 150, h("Gewinnt") - .05, None, "cream", .012, "pop"); Q.tag("Der Grösste!", 540, 392, 56, "rot", g + .1, h("Gewinnt") - .1); Q.burst(540, 520, g + .3, 50, "confetti", 700, 1.4, 5); oxi_an(Q, 190, 1172, .56)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # er haelt lange durch
            nacht(Q); a = aus(t, tJ); x, y, R = 660, 620, 180; hh = 1.2 * ss(c1 + .1, tJ - .1, t) ** .9; pl(Q, "jupiter", x, y + 8 * sn(t * 2), R, a, "happy" if t < tJ - .5 else "wow"); klick(Q, x, y, R, tJ); turm(Q); bett(Q, 868, 985, .33); zeit(Q, 235, 560, 118, hh)
            for i in range(9): u = (t * .5 + i / 9) % 1; a > .5 and Q.halo(x - 60 - 260 * u, y + 90 + 400 * u, 26, (255, 214, 150), .8 * sn(pi * u))
            Q.word("ÜBER 1 STUNDE", 540, 268, 138, h("über") - .05, None, "gold", .012, "pop"); oxi_an(Q, 470, 1140, .60)
        Q = P.teil(c2, c3, "rechts", "links")
        if Q:      # Oxis Favorit ist aus
            himmel(Q, (14, 14, 46), (60, 40, 100), 1., -100, 1300); sterne(Q, .9, 120, 1200, 8); arme(Q, 770, 600, 165, .03 + .03 * sn(t * 2), .72); pl(Q, "jupiter", 770, 600, 165, 0., "sad", (-5, 5), rest=1.8); [Q.halo(770 + 40 * i, 420, 10, (150, 180, 255), .5) for i in (-1, 0, 1)]
            Q.word("AUS!", 540, 268, 190, c2 + .15, None, "eis", .02, "pop"); schnuppe(Q, h("Mein"), 480, 380, 380, 120); oxi_an(Q, 250, 1180, .84)
        Q = P.teil(c3, c4, "rechts", "links")
        if Q:      # Saturn leuchtet noch und grinst
            himmel(Q, (30, 20, 80), (150, 90, 90), 1., -100, 1300); sterne(Q, .9, 110, 1200, 8); Q.strahlen(730, 620, 760, (255, 220, 150), 12, .22, 12); arme(Q, 245, 700, 120, 0., .75); pl(Q, "jupiter", 245, 700, 120, 0., "sad", rest=1.8); pl(Q, "saturn", 730, 620 - 24 * abs(sn(t * 6)), 142, 1, "happy", (-5, 4)); Q.word("VERLOREN!", 540, 268, 170, h("Verloren") - .04, None, "rot", .014, "pop"); Q.tag("Noch an!", 835, 880, 54, "gold", h("Verloren") + .25); oxi_an(Q, 560, 1172, .44)
        Q = P.teil(c4, None, "rechts")
        if Q:      # Lichtwege im echten Verhaeltnis: Sonne-Planet und zurueck
            himmel(Q, (10, 18, 44), (24, 76, 104), 1., -100, 1300); sterne(Q, .8, 110, 1200, 14); x0 = 190; AE = 25.; tw = h("Weg") - .1; Q.word("GRÖSSE EGAL", 540, 268, 140, h("Grösse") - .3, h("nur") - .05, "cream", .012, "pop"); Q.word("DER WEG ZÄHLT!", 540, 268, 138, h("nur"), None, "gold", .012, "pop")
            for i, (n, d, R, nm) in enumerate((("mars", 1.5, 26, "Mars"), ("jupiter", 5.2, 74, "Jupiter"), ("saturn", 9.5, 48, "Saturn"), (None, 19.2, 40, "?"), (None, 30.1, 40, "?"))):
                y = 1010 - 148 * i; x1 = x0 + d * AE; kurve(Q, [(x0, y), (x1, y)], (110, 150, 200), 7, .7); leer_(Q, x0 - 70, y, 34); u = cl((t - c4 - .1) * 2.71 / d); v = u * 2 if u < .5 else 2 - 2 * u; k = 1 if u < 1 else 0
                if n: pl(Q, n, x1 + R * .5, y, R, 1. if u < 1 else 0., None)
                else: Q.halo(x1, y, 70, EIS, .5); kreis(Q, x1, y, 40, (60, 74, 130)); Q.label("?", x1, y - 2, 56)
                k and u > 0 and licht_(Q, lerp(x0, x1 - R * .4, v), y, 20); Q.label(nm, x1 + R * 1.5 + 34 + 13 * len(nm) + (46 if n == 'saturn' else 0), y, 44, (255, 255, 255)) if n else None
            Q.label("Sonne", x0 - 70, 1072, 40, (232, 222, 255)); oxi_an(Q, 900, 1168, .46)
        ruhig(P, .74); nachhall(P)

    def saturn(P, t, oxi):
        h = SA; c1, c2 = h[1] - .14, h("Darf") - .14; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Saturn riesig ueber den Bergen
            nacht(Q, 1130); a = aus(t, tSA); x, y, R = 640, 680, 170; Q.halo(x, y, 620, (255, 214, 140), .35 * a); pl(Q, "saturn", x, y + 8 * sn(t * 2), R, a, "happy" if t < tSA - .5 else "wow", (0, 2), rest=1.5); klick(Q, x, y, R * 1.3, tSA); hh = lerp(1.2, 2.5, ss(h.a + .3, h("Stunden"), t)); zeit(Q, 145, 440, 90, hh)
            Q.word("SATURN", 540, 268, 170, h("Saturn") - .1, h("etwa") - .05, "gold", .012, "pop"); Q.word("2,5 STUNDEN", 540, 268, 150, h("2,5") - .05, None, "gold", .012, "pop"); schnuppe(Q, h("verschwindet"), 480, 400, 400, 110); turm(Q, 540, 1560, 1.15); oxi_an(Q, 240, 1172, .62)
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # leerer Himmel; Schild
            nacht(Q); tk = h("kein") - .08; [leer_(Q, x, y, R) for x, y, R in ((120, 640, 28), (262, 520, 58), (418, 660, 44), (640, 500, 118), (905, 640, 74))]; Q.word("ALLE AUS?", 540, 268, 160, tk, None, "eis", .014, "pop"); Q.tag("von blossem Auge", 540, 385, 44, "dunkel", tk + .25); turm(Q); bett(Q, 890, 985, .33); rohr(Q, 150, 1010, .34); schnuppe(Q, c1 + .3, 200, 420, 400, 110); schnuppe(Q, c1 + 1.5, 520, 420, 380, 120); oxi_an(Q, 360, 1140, .58); Q.folge_schild(615, 905, c1 + .28, 2.05)
        Q = P.teil(c2, None, "rechts")
        if Q:      # Oxi springt ins Bett
            nacht(Q, 1090); turm(Q, 540, 1560, 1.2); tb = h("ins") - .15; k = ss(tb, tb + .35, t); laterne(Q, 150, 985, .44, 1 - .6 * ss(tb + .5, tb + .8, t)); bett(Q, 590, 895, .72, 1. if t > tb else 0, 420 * (1 - k) * 0 + 190 * sn(pi * k) * (k < 1)); t < tb and oxi_an(Q, 250, 1165, .74); Q.word("FEIERABEND?", 540, 268, 150, h("Darf") - .02, None, "gold", .012, "pop"); Q.burst(590, 870, tb + .32, 22, "star", 420, .8, 4); zzz(Q, 790, 680, tb + .5)
        ruhig(P, .74); nachhall(P)

    def neptun(P, t, oxi):
        h = NE; c1, c2, c3, c4 = h("Im") - .14, h("Uranus") - .10, h[1] - .14, h[2] - .16; Q = P.teil(h.a, c1, None, "links")
        if Q:      # Wecker
            himmel(Q, (120, 14, 40), (220, 60, 50), 1., -100, 1300); Q.strahlen(540, 700, 1100, (255, 190, 130), 16, .28, 40); tp(Q, "uhr", 800 + 7 * sn(t * 60), 560, .62, rot=8 * sn(t * 50), frame=0, sh=.4); [kurve(Q, [(800 + s * (200 + 34 * i) * cs(b), 560 + (200 + 34 * i) * sn(b)) for b in np.linspace(-.5, .5, 9)], (255, 240, 200), 10, .8 * (.5 + .5 * sn(t * 30 + i))) for s in (-1, 1) for i in range(2)]; bett(Q, 370, 905, .68, 1., 26 * abs(sn(t * 14))); Q.word("NEIN!", 540, 262, 220, h("Nein") - .06, None, "cream", .02, "pop")
        Q = P.teil(c1, c2, "rechts", "links")
        if Q:      # im Fernrohr leuchten noch zwei
            nacht(Q); turm(Q); rohr(Q, 260, 985, .56); tz = h("zwei") - .08; k = back((t - c1) / .45, 1.3) if t > c1 else .001
            schein(Q, (372, 905), (620, 640), 26, 240, (150, 200, 255), .35 * cl(k))
            def blick(q): himmel(q, (6, 10, 40), (18, 30, 84), 1., -100, 1300); sterne(q, 1., 110, 1000, 17); pl(q, "uranus", 530, 640 + 6 * sn(t * 2), 66, 1, "happy", (3, 0)); pl(q, "neptune", 740, 560 + 6 * sn(t * 2 + 1), 54, 1, "happy", (-3, 0))
            okular(Q, 640, 610, 262 * k, blick); Q.word("NOCH ZWEI!", 540, 262, 160, tz, None, "gold", .014, "pop"); oxi_an(Q, 860, 1140, .52)
        Q = P.teil(c2, c3, "rechts", "links")
        if Q:      # Uranus
            nacht(Q, 1130); a = aus(t, tU); hh = lerp(2.5, 5.1, ss(c2 + .2, h("Stunden") + .1, t))
            def blick(q): himmel(q, (4, 22, 50), (12, 64, 96), 1., -100, 1300); sterne(q, 1., 120, 1100, 19); pl(q, "uranus", 600, 660 + 8 * sn(t * 2), 156, a, "happy" if t < tU - .4 else "wow", (-3, 3)); klick(q, 600, 660, 156, tU); pl(q, "neptune", 800, 480, 34, 1, None)
            turm(Q, 540, 1545, 1.08); okular(Q, 655, 650, 296, blick); zeit(Q, 150, 440, 94, hh); Q.word("URANUS", 540, 236, 140, h("Uranus") - .05, h("gut") - .1, "eis", .012, "pop"); Q.word("GUT 5 STUNDEN", 540, 236, 130, h("gut"), None, "gold", .012, "pop"); oxi_an(Q, 200, 1172, .56)
        Q = P.teil(c3, c4, "rechts", "links")
        if Q:      # Neptun, Kaffee stapelt sich
            nacht(Q, 1130); a = aus(t, tN); hh = lerp(5.1, 8.1, ss(c3 + .5, h("Stunden", 2) + .3, t)); ka = ss(h("hält"), h("Stunden", 2), t)
            def blick(q): himmel(q, (4, 8, 46), (14, 26, 110), 1., -100, 1300); sterne(q, 1., 120, 1100, 23); pl(q, "neptune", 640, 620 + 8 * sn(t * 2), 176, a, "happy" if t < tN - .4 else "wow", (-3, 3)); klick(q, 640, 620, 176, tN)
            turm(Q, 540, 1545, 1.08); okular(Q, 655, 620, 290, blick); zeit(Q, 150, 440, 94, hh); [t > c3 + .5 + .42 * i and tp(Q, "kaffeetasse", 610 + 150 * (i % 3) + 75 * (i // 3), 1105 - 104 * (i // 3) - 260 * (1 - eout((t - c3 - .5 - .42 * i) / .25)), .135, flip=i % 2 == 1, sh=.35) for i in range(5)]
            Q.word("NEPTUN", 540, 236, 150, h("Neptun") - .1, h("rund") - .1, "blau", .012, "pop"); Q.word("8 STUNDEN!", 540, 236, 160, h("8") - .05, None, "gold", .012, "pop"); oxi_an(Q, 240, 1172, .60)
        Q = P.teil(c4, None, "rechts")
        if Q:      # alles abgehakt
            nacht(Q, 1100); turm(Q, 540, 1530, 1.08); tafel(Q, 750, 745, .57, [min(q, c4 - .3) for q in HAK]); Q.word("8 STUNDEN WACH!", 540, 262, 124, c4 + .2, None, "gold", .012, "pop"); Q.burst(270, 640, h("Nachtschicht"), 34, "confetti", 420, 1.3, 6); [tp(Q, "kaffeetasse", 560 + 95 * i, 1135, .125, flip=i % 2 == 1, sh=.35) for i in range(5)]; oxi_an(Q, 270, 1180, .86)
        ruhig(P, .74); nachhall(P)

    def ende(P, t, oxi):
        h = EN; c1, c2 = h("Die", 2) - .14, h[1] - .14; Q = P.teil(h.a, c2, None, "links")
        if Q:      # nur noch Sterne, sie leuchten selbst
            himmel(Q, (6, 6, 28), (44, 30, 92), 1., -100, 1100); Q.galaxie("galaxie", 540, 560, 520, a=.55); sterne(Q, 1., 260, 1000, 27); ns = h("selbst") - .1; pu = 1 + .22 * math.exp(-max(0, t - ns) * 3) * (t > ns)
            for i, (n, x, y, R) in enumerate((("stern_weiss", 215, 520, 50), ("stern_blau", 520, 430, 64), ("stern_orange", 855, 560, 58), ("stern_rot", 900, 790, 38), ("stern_weiss", 380, 700, 34))): k = back((t - h("Sterne") + .5 - .1 * i) / .4, 1.6) if t > h("Sterne") - .5 + .1 * i else 0; k > .05 and (Q.halo(x, y, R * 3.2 * pu, ((255, 250, 235), (150, 200, 255), (255, 190, 110), (255, 120, 90), (255, 250, 235))[i], .8), Q.sonne(x, y, R * k * pu, n), Q.eyes(x, y, R * k * pu, "happy", t))
            tp(Q, "wachturm", 540, 1480, 1.0, (.80, .78, .86)); bett(Q, 540, 985, .50, 1.); zzz(Q, 700, 800, h.a + .3); laterne(Q, 190, 1085, .32); schnuppe(Q, h("bleiben"), 140, 380, 400, 140); schnuppe(Q, h("leuchten"), 560, 330, 380, 120); Q.word("NUR NOCH STERNE", 540, 262, 122, h("nur") - .05, c1, "cream", .010, "pop"); Q.word("EIGENES LICHT!", 540, 262, 136, h("leuchten") - .1, None, "gold", .012, "pop")
        Q = P.teil(c2, None, "rechts")
        if Q:      # der andere Nachtwaechter
            himmel(Q, (22, 8, 40), (150, 50, 70), 1., -100, 1000); sterne(Q, .9, 130, 800, 31); so = h("Dort") - .1; Q.halo(215, 460, 420, (255, 80, 50), .6); Q.sonne(215, 460, 88, "stern_rot"); Q.tag("Nächster Stern", 235, 596, 44, "rot", h("nächsten") - .1); ufer(Q)
            sx, sy = 735, 455; pu = .8 + .2 * sn(t * 5)
            if t > so: Q.halo(sx, sy, 170 * pu + 40, (255, 236, 160), 1.); kreis(Q, sx, sy, 15, (255, 252, 230)); [linie(Q, (sx - l * cs(b), sy - l * sn(b)), (sx + l * cs(b), sy + l * sn(b)), 5, (255, 244, 200), .8) for b, l in ((0, 80 * pu), (pi / 2, 80 * pu), (pi / 4, 40), (-pi / 4, 40))]; Q.tag("Unsere Sonne!", 735, 600, 52, "gold", h("unsere") - .1)
            laterne(Q, 690, 1040, .46); f = "alien_wacht_wave" if t < h("Stern") else "alien_wacht_point" if t < h("noch", 2) else "alien_wacht_shock" if t < h("4") else "alien_wacht_sad"; tp(Q, f, 500, 1165, 1.0, foot=True, sh=.4); t > h("noch", 2) - .1 and (tp(Q, "abreisskalender_tag", 905, 900, .40 * back((t - h("noch", 2) + .1) / .4), frame=0, sh=.4), Q.word(str(min(4, 1 + int((t - h("noch", 2) + .1) / .22))), 905, 930, 150, -9, None, "rot", 0, "pop", 1., False, 0., shine=-9), poly(Q, [(832, 797), (978, 797), (978, 846), (832, 846)], (226, 38, 48)), Q.label("JAHR", 905, 820, 40))
            Q.word("PECH GEHABT!", 540, 262, 142, h("Pech") - .05, h("Dort") - .1, "rot", .012, "pop"); Q.word("ÜBER 4 JAHRE!", 540, 262, 146, h("über") - .05, None, "gold", .012, "pop")
            def blick(q): himmel(q, (8, 8, 34), (40, 34, 90), 1., -100, 1300); bett(q, 150, 880, .27, 1.); zzz(q, 195, 850, c2 + .6)
            k = back((t - c2 - .5) / .4, 1.3) if t > c2 + .5 else 0; k > .05 and (okular(Q, 150, 860, 116 * k, blick), None, Q.tag("Oxi schläft", 165, 1012, 40, "orange", c2 + .7))
        ruhig(P, .74); nachhall(P)

    M_ = (540, 640)
    return dict(
        mood="playful", counter=None, theme=dict(hook="space", warum="dusk", nah="cold", jupiter="rose", saturn="space", neptun="deep", ende="dusk"), trans=dict(warum="left", nah="left", jupiter="left", saturn="right", neptun="left", ende="left"),
        scenes=dict(hook=hook, warum=warum, nah=nah, jupiter=jupiter, saturn=saturn, neptun=neptun, ende=ende),
        cam=[(0, (0, 0, 1.0)), (HK[1] - .3, (0, 0, 1.03)), (HK[1], (0, 0, 1.0)), (EN.a, (0, 0, 1.0)), (EN[1] - .4, (0, 0, 1.03)), (EN[1], (0, 0, 1.0)), (T, (0, 0, 1.04))], shake=[(tM, 10), (tL, 8), (tJ, 10), (NE("Nein"), 14), (tN, 8)], blur=[], warp=[], flash=[(tM, .12)],
        oxi=oxi_plan(V, [(0, (230, 1165, .70), "point", "happy", dict(zu=(575, 640))), (tM - .05, None, "shock", "wow", dict(zu=(575, 640), huepf=True)), (HK[1] - .1, (510, 1140, .60), "hips", "happy", dict(zu=(640, 560))), (HK("alle") - .1, None, "point", "wow", dict(zu=(700, 480))), (HK("Wie") - .1, (600, 1180, .88), "think", "think", dict(zu=(200, 560))), (HK("bleiben") - .1, None, "shrug", "meh", dict(zu=(540, 700))),
                         (WA.a, (160, 1165, .52), "point", "think", dict(zu=(540, 640))), (WA("nicht"), None, "shock", "wow", dict(zu=(540, 640), huepf=True)), (WA("Sie") - .1, (925, 1168, .44), "sideL", "happy", dict(zu=(760, 740))), (WA("wie") + .7, (540, 1172, .42), "up", "joy", dict(zu=(540, 600))), (tL, None, "shock", "wow", dict(zu=(540, 500), huepf=True)), (WA[1] - .1, (265, 1178, .86), "side", "wow", dict(zu=(700, 600))), (WA("Schummler") - .05, None, "point", "talk", dict(zu=(700, 600), huepf=True)),
                         (NA.a, (900, 1168, .50), "pointL", "happy", dict(zu=(560, 540))), (NA("ankommt"), None, "sideL", "wow", dict(zu=(500, 800))), (NA[1] - .1, (615, 1172, .46), "point", "happy", dict(zu=(800, 600))), (tV, None, "thumbs", "joy", dict(zu=(800, 560), huepf=True)), (tMA, None, "up", "joy", dict(zu=(800, 740), huepf=True)),
                         (JU.a, (190, 1172, .56), "up", "joy", dict(zu=(540, 690), huepf=True)), (JU("Gewinnt"), None, "thumbs", "love", dict(zu=(540, 690))), (JU[1] - .1, (470, 1140, .60), "point", "love", dict(zu=(660, 620))), (tJ, None, "shock", "wow", dict(zu=(660, 620), huepf=True)), (JU[2] - .1, (250, 1180, .84), "sad", "sad", dict(zu=(600, 620))), (JU("Mein"), None, "shrug", "sad", dict(zu=(700, 620))), (JU[3] - .1, (560, 1172, .44), "sad", "sad", dict(zu=(700, 700))), (JU("Es") - .1, (900, 1168, .46), "pointL", "think", dict(zu=(500, 700))),
                         (SA.a, (240, 1172, .62), "point", "happy", dict(zu=(600, 660))), (tSA, None, "thumbs", "joy", dict(zu=(600, 660), huepf=True)), (SA[1] - .1, (360, 1140, .58), "side", "happy", dict(zu=(620, 900))), (SA("Darf") - .1, (590, 1005, .88), "up", "joy", dict(zu=(560, 500), huepf=True)), (SA("Bett") + .1, None, "down", "happy", dict(zu=(560, 900))),
                         (NE.a, (420, 1010, .84), "shock", "wow", dict(zu=(700, 560))), (NE("Im") - .1, (860, 1140, .52), "pointL", "wow", dict(zu=(640, 610))), (NE("Uranus") - .1, (200, 1172, .56), "side", "think", dict(zu=(600, 660))), (tU, None, "thumbs", "happy", dict(zu=(600, 660), huepf=True)), (NE[1] - .1, (240, 1172, .60), "think", "meh", dict(zu=(640, 620))), (tN, None, "up", "joy", dict(zu=(640, 620), huepf=True)), (NE[2] - .1, (270, 1180, .86), "hips", "wow", dict(zu=(700, 700))), (NE("Nachtschicht") - .3, None, "shrug", "meh", dict(zu=(700, 800))),
                         (EN.a, (540, 1080, .60), "down", "happy", dict(zu=(540, 900)))],
                     hops=[], spins=[], props=[["schlafmuetze", -1, T + 1], ["laterne", -1, SA("Darf") - .05], ["laterne", NE("Im") - .1, EN.a - .02]]),
        sfx=ton("sonne-planeten-3d", dazu=[(tS, "click", .5)] if 0 else [(tS, "pop", .5), (tM, "impact", .4)]))
