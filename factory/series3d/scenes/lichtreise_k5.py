"""lichtreise-k5 «Proxima b» + «Millionen Jahre»: Augapfel-Planet auf der Wippe, echte Abstaende, 11-Tage-Jahr mit Torte, Zone mit fluessigem Wasser, Ufer unter rotem Stern,
Strahlungsausbruch, Sternkarte der Nachbarn, Haustuer im All, Lebens-Spirale in der Uhr, Flug quer durch die Milchstrasse, Sternenmeer, Mammuts, Andromeda, Alpnacht, Savanne, Tresor, Lokale Gruppe."""
import math, os, re, json, numpy as np, cv2, bausteine, ablaeufe as AB, stage3d as S3
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, blit
sn, cs, pi = math.sin, math.cos, math.pi

# ------------------------------------------------ kleine Werkzeuge
def leuchten(P, stuecke, col=(255, 214, 120), th=9, a=1., gl=7):
    """viele gleichmaessig helle Lichtlinien auf einmal (col RGB); stuecke = [[(x, y), ...], ...]"""
    Q = [np.array([P.xy(*p)[:2] for p in s]) for s in stuecke if len(s) > 1]
    if not Q or a < .02: return
    L = np.zeros((S3.H // 2, S3.W // 2, 3), np.uint8); [cv2.polylines(L, [np.int32(np.clip(q, -9000, 9000) / 2 * 16)], False, tuple(float(c * a) for c in col[::-1]), max(1, int(th / 2)), cv2.LINE_AA, 4) for q in Q]
    G = cv2.GaussianBlur(L, (0, 0), gl); cv2.add(P.img, cv2.resize(cv2.add(G, L), (S3.W, S3.H), interpolation=cv2.INTER_LINEAR), P.img)
def schleier(P, col, a):
    if a > .01: ov = np.empty_like(P.img); ov[:] = col[::-1]; cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)
def spur(P, pts, col=(255, 214, 120), th=10, a=1.): P.trail(pts, col[::-1], th, a)
def himmel(P, farben, sterne=0, seed=3, y1=1400, dunst=None):
    """eigener Himmel hinter einer Landschaft (faehrt mit); farben = [(anteil, (r, g, b)), ...] von oben nach unten"""
    X0, Y0, _ = P.xy(-560, 200); X1, Y1, _ = P.xy(1640, y1); a, b, c, d = max(0, int(X0)), min(S3.W, int(X1)), max(0, int(Y0)), min(S3.H, int(Y1))
    if b <= a or d <= c: return
    v = (np.arange(c, d) - Y0) / (Y1 - Y0); g = np.stack([np.interp(v, [f[0] for f in farben], [f[1][i] for f in farben]) for i in (2, 1, 0)], 1); r = np.random.default_rng(7).uniform(-.8, .8, (d - c, 1, 1)); P.img[c:d, a:b] = np.clip(g[:, None] + r, 0, 255).astype(np.uint8)
    r = np.random.default_rng(seed); t = P.t
    for i in range(sterne):
        x, y, s, q = r.uniform(-520, 1600), 240 + 760 * r.uniform(0, 1) ** 1.25, r.uniform(1.2, 3.4) if r.random() < .9 else 5.2, r.uniform(0, 6.3); X, Y, z = P.xy(x, y)
        if a < X < b and c < Y < d: k = (.55 + .45 * sn(t * 2.6 + q)) * cl((1050 - y) / 260); c_ = ((255, 244, 230), (215, 228, 255), (255, 226, 205))[i % 3]; cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(s * z * 8), tuple(int(v_ * k) for v_ in c_[::-1]), -1, cv2.LINE_AA, 4); s > 5 and P.halo(x, y, 20, c_, .7 * k)
def land(P, name, dy=0., sc=.87, tint=(1, 1, 1)): X, Y, z = P.xy(540, 1368 + dy); sp = prop(name)["spr"][0]; blit(P.img, sp, X, Y, sc * z, 0, 1., None, sp.h, tint=tint[::-1])
def photon(P, x, y, r, mood="happy", a=1.):      # das Licht als kleine Figur (wie in k1)
    P.halo(x, y, r * 4.2, (255, 215, 110), .85 * a); P.halo(x, y, r * 2.2, (255, 250, 220), .7 * a); X, Y, z = P.xy(x, y); sp = prop("kugel")["spr"][0]; blit(P.img, sp, X, Y, r * z / (sp.w / 2.1), 0, a, tint=(92 / 255, 216 / 255, 1)); P.eyes(x, y, r * 1.18, mood, P.t, (0, 0), a)
def pb(P, x, y, R, st=-1, dreh=0., **k):
    """Proxima b (Kuenstlerbild «Augapfel-Planet»): das Auge schaut immer zum Stern (st = -1: Stern links, 1: rechts, 0: hinter der Kamera)"""
    s = {-1: -58, 1: 58, 0: -10}[st]; P.planet("exo_auge", x, y, R, lon=20 - s * .62 + dreh, lat=4, sun=(s, 6), glow=(255, 120, 90), **k)
def zwerg(P, x, y, R, a=1.):
    """Proxima: roter Zwerg mit brodelnden Bogen"""
    P.sonne(x, y, R, "stern_rot", a=a); t = P.t; B = []
    for i in range(5): w = i * 1.31 + .4 + .06 * t; h = R * (.18 + .12 * sn(t * 1.3 + i * 2.1)); q = .16; B.append([(x + (R * .985 + h * sn(pi * j / 14)) * cs(w + q * (j / 7 - 1)), y + (R * .985 + h * sn(pi * j / 14)) * sn(w + q * (j / 7 - 1))) for j in range(15)])
    leuchten(P, B, (255, 120, 60), max(4, R * .035), .8 * a)
def zeiger(P, x, y, sc, w, a=1.): X, Y, z = P.xy(x, y); sp = prop("zeituhr_zeiger")["spr"][0]; blit(P.img, sp, X, Y, sc * z, w, a)
def uhrwerk(P, x, y, sc, w, v, innen=None):
    """grosse Uhr; w = Winkel des grossen Zeigers, v = Tempo 0..1 (verwischt)"""
    P.p("zeituhr", x, y, sc, None, sh=.4); innen and innen(); n = 1 + int(7 * v)
    if v > .15:      # Lichtschweif hinter dem Zeiger
        R = 1.45 * 250 * sc; leuchten(P, [[(x + R * q * sn(math.radians(w - j * 9 * (1 + 2 * v))), y - R * q * cs(math.radians(w - j * 9 * (1 + 2 * v)))) for j in range(12)] for q in (.72, .86, 1.)], (255, 150, 60), 9 * sc + 3, .55 * v)
    zeiger(P, x, y, sc * .66, w / 12, 1.)
    for j in range(n - 1, -1, -1): zeiger(P, x, y, sc, w - j * 13 * v * 1.6, 1. if j == 0 else .30 * (1 - j / n))
NACHB = None
def galaxienfeld(P, x, y, k, a=1., n=130, frei=None):
    """Feld aus Galaxien rund um (x, y); k = Massstab (klein = weit draussen)"""
    global NACHB
    if NACHB is None: r = np.random.default_rng(11); NACHB = [(r.uniform(0, 6.283), 260 + 3400 * r.uniform(0, 1) ** .62, r.uniform(26, 74), ("galaxie", "galaxie_blau", "galaxie_gold", "galaxie_andromeda")[r.integers(4)], r.uniform(20, 78), r.uniform(0, 180)) for _ in range(n)]
    for w, d, R, nm, ti, ro in NACHB:
        X, Y = x + d * k * 1.45 * cs(w), y + d * k * .9 * sn(w); r_ = max(5., R * k ** .30)
        if -500 < X < 1580 and 220 < Y < 1430: P.galaxie(nm, X, Y, r_, ti, ro, 5, a) if r_ > 9 else P.halo(X, Y, r_ * 2, (220, 215, 255), .8 * a)

def wortzeiten(V):
    """echte Wortzeiten aus den Aufnahmen (Tempo 1.1) statt der geschaetzten; aendert Untertitel und Z(...) gemeinsam"""
    E = os.path.join(S3.REPO, "factory/long/lichtreise/el"); ch = json.load(open(f"{E}/chunks.json")); bu = lambda s: len(re.sub(r"[^a-zäöüß]", "", s.lower())); sp = {}
    import importlib.util as iu; q = iu.spec_from_file_location("lr_script", f"{E}/../script.py"); m = iu.module_from_spec(q); q.loader.exec_module(m)
    for nm, idxs, te in [(f"helmut_{i + 1}", x, 1.1) for i, x in enumerate(ch["helmut"])] + [("oxi", ch["oxi"], 1.)]:
        f = f"{E}/{nm}.words.json"
        if not os.path.exists(f): continue
        w = json.load(open(f)); w = w if isinstance(w, list) else w["words"]; w = [x for x in w if x.get("type", "word") == "word" and x["text"].strip() and not x["text"].startswith("[")]; p = 0; ende = -9.
        for i in idxs:
            need, got, a = bu(m.LINES[i][1]), 0, p
            while p < len(w) and got < need: got += bu(w[p]["text"]); p += 1
            W_ = [x for x in w[a:p] if bu(x["text"])]
            if W_: lo = max((ende + W_[0]["start"]) / 2 if a else 0., W_[0]["start"] - .08); sp[i] = [((x["start"] - lo) / te, (x["end"] - lo) / te) for x in W_]; ende = W_[-1]["end"]
    for c in V.scenes:
        for L in c["lines"]:
            s = sp.get(L["idx"]); k = [i for i, x in enumerate(L["words"]) if re.search(r"\w", x[0])]
            if s and len(s) == len(k):
                for i, (a, b) in zip(k, s): L["words"][i] = [L["words"][i][0], a, b]
                for i in range(1, len(L["words"])):
                    if i not in k: L["words"][i] = [L["words"][i][0], L["words"][i - 1][2], L["words"][i - 1][2] + .05]
            else: print("Wortzeiten geschaetzt:", L["idx"], len(s or []), len(k))

def direct(V):
    wortzeiten(V); Z = worte(V); T = V.dur; H, G, A = Z["planet"], Z["galaxie"], Z["andromeda"]
    # ---- Zeiten
    kreist, plan_, prox, mind, erde_ = H("kreist"), H("Planet"), H("Proxima", 2), H("Mindestens"), H("Erde"); P1 = mind; P2 = H[1] - .02; nah, stern, jahr, elf = H("nah"), H("Stern"), H("Jahr"), H("11"); P3 = jahr - .55; P4 = H[2] - .02; zone, wass, doch, hef, ausb = H("Zone"), H("Wasser"), H("Doch"), H("heftige"), H("Strahlungsausbrüche"); P5 = H("flüssiges") - .15; P6 = hef - .12; P7 = H[3] - .06; leb, weiss, niem = H("Leben"), H("weiss"), H("niemand"); P8 = H("Und", 2) - .08; erst, naech = H("erst"), H("nächster"); P9 = H[4] - .22; hallo, nachb, jem = H("Hallo"), H("Nachbarn"), H("Jemand")
    dreh, uhr_, weit, vorn, verschw = G("drehen"), G("Uhr"), G("weit"), G("vorne"), G.ende(0); G1 = weit - .15; G2 = G[1] - .02; rand, and_, dq, hund = G("Rand"), G("anderen"), G("durchqueren"), G("100"); G3 = G[2] - .02; hu, mil, ste, G3b, kre = G("Hunderte"), G("Milliarden"), G("Sterne"), G("Und") - .06, G("kreisen"); G4 = G[3] - .02; seite, flog, mam = G("Seite"), G("flog"), G("Mammuts"); G5 = flog + .32
    andr, z25, weg = A("Andromeda"), A("2,5"), A("weg"); A2 = z25 - .22; A3 = A[1] - .04; ohne, klein, fleck = A("ohne"), A("kleinen"), A("Fleck"); A4 = A[2] - .04; fl2, mensch, dich = A("flog"), A("Menschen"), A("dich"); A5 = A[3] - .04; m25, und3, deine, verr, schl = A("2,5", 2), A("Und", 3), A("deiner"), A("verrate"), A("Schluss"); A6 = A("Dabei") - .10; nab, ox2, bald = A("Nachbarschaft"), A[4], A("bald")

    # ================================================= Proxima b
    def planet(P, t, oxi):
        # 1: roter Zwerg, ein Planet zieht seine Bahn und kommt ganz nah
        Q = P.teil(-1, P1, None, "links")
        if Q:
            sx, sy = 420, 690; k = ss(plan_ - .12, prox + .05, t); Rb = 520; w = 2 * pi * (.62 + .13 * max(0, t - .2)); bx, by = sx + Rb * cs(w), sy + Rb * .30 * sn(w); kb = back((t - kreist + .1) / .4, 1.6); x, y, R = lerp(bx, 1130, k), lerp(by, 730, k), lerp(34, 300, k) * max(0, kb)
            Q.halo(sx, sy, 900, (255, 70, 40), .40); hinten = sn(w) < 0 and k < .1
            if t > kreist - .3: Q.bahn(sx, sy, Rb, .30, (255, 170, 130), .7 * (1 - k), ss(kreist - .3, kreist + .5, t))
            hinten and R > 2 and pb(Q, x, y, R, -1 if x > sx else 1); zwerg(Q, sx - 560 * k, sy + 20 * k, 165 + 70 * k); not hinten and R > 2 and pb(Q, x, y, R, -1 if x > sx else 1)
            Q.tag("Proxima, roter Zwerg", sx, sy + 270, 44, "rot", H("Proxima") - .05, plan_ - .15); Q.word("PROXIMA b", 680, 430, 190, prox - .10, None, "cream", .03, "pop", maxw=1100); Q.label("Künstlerbild", 1130, 1085, 34, (255, 220, 220), prox + .2)
        # 2: Wippe: mindestens so schwer wie die Erde
        Q = P.teil(P1, P2, "rechts", "oben")
        if Q:
            e = t - erde_ + .18; w = 12 if e < 0 else 3 + 9 * math.exp(-e * 3.4) * cs(e * 11); c, s = cs(math.radians(w)), sn(math.radians(w)); L = 440; mx, my = 560, 905
            Q.halo(560, 640, 800, (255, 120, 120), .30); f = prop("wippe_fuss")["spr"][0]; X, Y, z = Q.xy(mx, my - 20); blit(P.img, f, X, Y, .62 * z, 0, 1., f.w / 2, f.h * .19); b = prop("wippe_brett")["spr"][0]; X, Y, z = Q.xy(mx, my - 26); blit(P.img, b, X, Y, 1130 / b.w * z, w, 1.); pl = lambda d, R: (mx + d * c + (R + 24) * s, my - 26 + d * s - (R + 24) * c)
            x, y = pl(L, 170); pb(Q, x, y, 170 * back((t - P1 + .1) / .4, 1.5), 1); Q.tag("Proxima b", x, y - 250, 48, "rot", mind); fall = 0 if t > erde_ - .06 else 760 * ein((erde_ - .06 - t) / .55, 1.6)
            if t > erde_ - .62: x, y = pl(-L, 160); Q.planet("earth", x, y - fall, 160, lon=10 + 14 * t, lat=20, glow=(90, 160, 255)); Q.tag("Erde", x, y - 240, 48, "blau", erde_ + .05); Q.burst(x, y + 160, erde_ - .02, 22, "spark", 420, .6, 3)
            Q.tag("mindestens\nso schwer!", 560, 600, 56, "gold", H("schwer") - .05)
        # 3: Abstaende im echten Massstab: Merkur-Sonne gegen Proxima-b (8 zu 1)
        Q = P.teil(P2, P3, "unten", "links")
        if Q:
            x0, L = -250, 1560
            Q.halo(x0, 560, 420, (255, 180, 80), .5); Q.sonne(x0, 560, 92); k = eout((t - P2 - .02) / .55); leuchten(Q, [[(x0 + 110, 560), (x0 + 110 + (L - 110) * k, 560)]], (255, 200, 120), 8, .7); Q.planet("mercury", x0 + L * k, 560, 34, lon=t * 20, sun=(-60, 6)); Q.tag("Sonne – Merkur: 58 Millionen km", 560, 460, 46, "orange", P2 + .12)
            zwerg(Q, x0, 880, 62); k = eout((t - nah + .08) / .4)
            if t > nah - .1: x = lerp(1400, x0 + L / 8, eout((t - nah + .1) / .55, 2)); leuchten(Q, [[(x0 + 70, 880), (max(x0 + 71, x), 880)]], (255, 120, 90), 8, .8); pb(Q, x, 880, 40, -1); Q.halo(x, 880, 130, (255, 90, 60), .5); Q.tag("Proxima – Proxima b: 7 Millionen km", 470, 880, 46, "rot", nah + .30); Q.label("Abstände massstäblich, Kugeln vergrössert", 560, 1010, 34, (255, 215, 215), nah + .5)
        # 4: ein Jahr = 11 Tage
        Q = P.teil(P3, P4, "rechts", "zoom")
        if Q:
            u = ss(P3 - .05, elf + .02, t); tag_ = min(11, 1 + int(u * 10.999)); sx, sy, R = 80, 760, 370; w = -pi / 2 + 2 * pi * u + max(0, t - elf) * .5; bx, by = sx + R * cs(w), sy + R * .62 * sn(w); Q.halo(sx, sy, 700, (255, 70, 40), .35); Q.bahn(sx, sy, R, .62, (255, 150, 120), .5); leuchten(Q, [[(sx + R * cs(-pi / 2 + 2 * pi * u * j / 60), sy + R * .62 * sn(-pi / 2 + 2 * pi * u * j / 60)) for j in range(61)]], (255, 220, 120), 12, .9)
            v = sn(w) < 0; v and pb(Q, bx, by, 58, -1 if bx > sx else 1); zwerg(Q, sx, sy, 120); v or pb(Q, bx, by, 58, -1 if bx > sx else 1)
            for i in range(3): e = (t - P3) * 7.5 - i * 2.4; 0 < e < 6 and Q.p("kalenderblatt_leer", 1010 + 90 * e, 640 - 70 * e + 26 * e * e, .34, None, rot=20 * e, sh=.2, a=1 - e / 6)
            kx = 990 - 190 * ss(elf + .10, elf + .4, t); Q.p("abreisskalender_tag", kx, 790, 1.0, None, rot=1.5 * sn(t * 30) * (1 - ss(elf, elf + .1, t)), sh=.4); Q.count(str(tag_), kx, 850, 260, P3, None, "rot", maxw=360); Q.word("NUR 11 TAGE!", 820, 410, 170, elf - .06, None, "gold", .015, "pop", maxw=1150); Q.p("torte", 1270, 880, .62, elf + .22, None, inn="drop", sh=.4); Q.burst(1270, 700, elf + .45, 40, "confetti", 560, 1.2, 5, g=240)
        # 5: die Zone mit fluessigem Wasser
        Q = P.teil(P4, P5, "zoom", "zoom")
        if Q:
            sx, sy = 540, 760; kz = ss(zone - .12, zone + .25, t); X, Y, z = Q.xy(sx, sy)
            for r1, col, a_ in ((900, (60, 120, 255), .30), (610, (70, 235, 130), .30 + .32 * kz * (.8 + .2 * sn(t * 8))), (330, (255, 80, 40), .55)): m = P.img.copy(); cv2.ellipse(m, (int(X), int(Y)), (int(r1 * z), int(r1 * .56 * z)), 0, 0, 360, col[::-1], -1, cv2.LINE_AA); cv2.addWeighted(m, a_, P.img, 1 - a_, 0, P.img)
            Q.bahn(sx, sy, 330, .56, (255, 150, 90), .9); Q.bahn(sx, sy, 610, .56, (150, 255, 180), .9, 1, 6); w = -.5 + .55 * (t - P4); bx, by = sx + 470 * cs(w), sy + 470 * .56 * sn(w); Q.bahn(sx, sy, 470, .56, (255, 255, 255), .5); hint = sn(w) < 0; hint and pb(Q, bx, by, 78, -1 if bx > sx else 1); zwerg(Q, sx, sy, 105); hint or pb(Q, bx, by, 78, -1 if bx > sx else 1); Q.halo(bx, by, 190, (90, 255, 150), .7 * kz)
            Q.tag("zu heiss", 330, 830, 44, "rot", H("liegt")); Q.tag("zu kalt", 1330, 640, 44, "blau", H("liegt") + .35); Q.tag("genau richtig", bx, by - 150, 50, "gruen", zone - .04); Q.label("nicht massstäblich", 1290, 1120, 32, (220, 220, 255), P4 + .3)
        # 6: am Ufer von Proxima b
        Q = P.teil(P5, P6, "unten", None)
        if Q:
            fl = ss(doch + .3, P6, t); himmel(Q, [(0, (56, 12, 52)), (.35, (150, 34, 62)), (.62, (255, 120, 84)), (.75, (255, 170, 120))], 46, 5); Q.halo(540, 730, 1150, (255, 80, 40), .55 + .4 * fl); zwerg(Q, 540, 640, 175 * (1 + .06 * fl)); land(Q, "proximaufer")
            r = np.random.default_rng(4); G_ = []
            for i in range(26): y = 905 + 200 * (i / 26) ** 1.2; b = (30 + 150 * i / 26) * r.uniform(.5, 1.2); x = 540 + r.uniform(-70, 70) + 14 * sn(t * 3 + i); G_.append([(x - b, y), (x + b, y)])
            leuchten(Q, G_[::2], (255, 170, 110), 8, .55 + .3 * sn(t * 5)); leuchten(Q, G_[1::2], (255, 130, 90), 6, .55 - .3 * sn(t * 5))
            Q.p("tropfen", 1010, 640, .62, wass - .10, None, inn="drop", float_=8); Q.tag("flüssiges Wasser?", 1010, 850, 52, "blau", wass + .05); Q.burst(1010, 760, wass + .2, 18, "ice", 380, .8, 3); Q.label("Künstlerbild", 1320, 330, 34, (255, 230, 225), P5)
            fl > .4 and leuchten(Q, [[(540 + (185 + 150 * fl * sn(pi * j / 16)) * cs(-2.2 + .5 * (j / 8 - 1) * .8), 640 + (180 + 150 * fl * sn(pi * j / 16)) * sn(-2.2 + .5 * (j / 8 - 1) * .8)) for j in range(17)]], (255, 220, 150), 16, fl)
        # 7: Strahlungsausbruch trifft den Planeten
        Q = P.teil(P6, P7, None, "links")
        if Q:
            sx, sy, px, py = -330, 740, 1080, 740; k = cl((t - ausb + .05) / .34); Q.halo(sx, sy, 1300, (255, 80, 40), .5); zwerg(Q, sx, sy, 430); r = np.random.default_rng(6); B1, B2 = [], []
            for i in range(64):      # Teilchenstrom, um den Planeten herum gedrueckt
                q = r.uniform(-1, 1); v = r.uniform(.8, 1.35); u = ((t - ausb) * 1.5 * v + r.uniform(0, 1)) % 1; x = sx + 400 + 1750 * u
                if x > sx + 400 + 1750 * k * 1.05 or k <= 0: continue
                def yy(x_): y_ = sy + q * (130 + .20 * (x_ - sx)); d = (x_ - px) / 260; return y_ + (1 if q > 0 else -1) * 130 * math.exp(-d * d) * (1 - min(1, abs(y_ - py) / 420))
                (B1 if i % 2 else B2).append([(x - 34 * j, yy(x - 34 * j)) for j in range(5)])
            leuchten(Q, B1, (255, 190, 110), 11, .85); leuchten(Q, B2, (255, 110, 60), 8, .85)
            for q in (-.16, .10): e = ss(ausb - .3, ausb + .25, t); leuchten(Q, [[(sx + (425 + 260 * e * sn(pi * j / 18)) * cs(q + .26 * (j / 9 - 1)), sy + (425 + 260 * e * sn(pi * j / 18)) * sn(q + .26 * (j / 9 - 1))) for j in range(19)]], (255, 225, 160), 20, e)
            tr = ss(ausb + .2, ausb + .6, t); ru = 7 * tr * sn(t * 70); S_ = [[(px + 150 + 46 * j, py + q * (120 + 9 * j) + 12 * sn(t * 14 + j + q * 5)) for j in range(1, 11)] for q in np.linspace(-1, 1, 9)]; leuchten(Q, S_, (110, 190, 255), 8, .34 * tr, 12); pb(Q, px + ru, py, 175, -1); Q.halo(px - 130 + ru, py, 330, (255, 200, 130), .95 * tr); Q.halo(px + 150, py, 420, (90, 170, 255), .4 * tr); Q.eyes(px, py, 175, "wow" if t > ausb + .2 else "happy", t, (-1, 0))
            Q.word("STRAHLUNGSAUSBRUCH", 690, 415, 150, ausb - .06, None, "rot", .012, "pop", maxw=1300)
        # 8: Leben? drei Schattenrisse
        Q = P.teil(P7, P8, "rechts", "zoom")
        if Q:
            pb(Q, 560, 1500, 620, 0); Q.halo(560, 900, 900, (255, 90, 90), .25)
            for i, (nm, x, s, tx, q) in enumerate((("fisch", 110, .95, "Fische?", H("dort") - .05), ("alien_think", 560, 1.0, "Nachbarn?", leb - .05), ("baum", 1010, .95, "Pflanzen?", H("möglich") - .05))):
                k = back((t - q) / .4, 1.8)
                if k > .02: Q.silhouette(nm, x, 640 + 8 * sn(t * 2 + i), s * k, 0, (255, 130, 150)); Q.tag(tx, x, 900, 48, "dunkel", q + .1)
            for i, (x, y) in enumerate(((-190, 480), (330, 450), (800, 470), (1290, 500))): Q.p("fragezeichen", x, y + 10 * sn(t * 3 + i), .42, P7 + .3 + i * .28, None, rot=12 * sn(t * 3 + i * 2), sh=.3)
            Q.stempel("WEISS NIEMAND", 560, 680, weiss + .06, None, "rot", 100, -8)
        # 9: Karte der Nachbarsterne (Entfernungen massstaeblich)
        Q = P.teil(P8, P9, "zoom", "links")
        if Q:
            sx, sy, m = -190, 800, 88.; D = [("Barnards Stern", 5.96, "stern_rot", -36, 20), ("Wolf 359", 7.86, "stern_rot", 12, 17), ("Sirius", 8.6, "stern_weiss", -22, 34), ("Epsilon Eridani", 10.5, "stern_orange", 2, 26), ("Prokyon", 11.5, "stern_weiss", -14, 31), ("Tau Ceti", 11.9, "sun", 8, 26), ("Teegardens Stern", 12.5, "stern_rot", -5, 16), ("Kapteyns Stern", 12.8, "stern_rot", -17, 17), ("Lacaille 9352", 10.7, "stern_rot", 14, 18), ("Gliese 1", 14.2, "stern_rot", -8, 18), ("Van Maanens Stern", 14.1, "stern_weiss", 11, 12), ("Altair", 16.7, "stern_weiss", -13, 33), ("70 Ophiuchi", 16.7, "stern_orange", 4, 26)]
            for i, d in enumerate((4.24, 8, 12, 16)): q = P8 + .15 + i * .16; t > q and Q.bahn(sx, sy, d * m, 1., (150, 160, 255) if i else (255, 150, 110), .35 if i else .8 * (.7 + .3 * sn(t * 6)), eout((t - q) / .5), 4)
            pw = math.radians(-14); px, py = sx + 4.24 * m * cs(pw), sy + 4.24 * m * sn(pw); Q.sonne(sx, sy, 58); Q.tag("Sonne", sx, sy + 110, 42, "gold", P8 + .1); k = eout((t - erst + .1) / .4); t > erst - .1 and leuchten(Q, [[(sx + 60, sy + 60 * math.tan(pw)), (lerp(sx + 61, px - 30, k), lerp(sy + 61 * math.tan(pw), py - 30 * math.tan(pw), k))]], (255, 220, 130), 12, 1); zwerg(Q, px, py, 30); Q.halo(px, py, 150, (255, 90, 60), .8); Q.tag("Proxima: 4,2 Lichtjahre", px + 130, py + 95, 46, "rot", erst - .02)
            for i, (n, d, tx, w, R) in enumerate(D):
                q = H("unser") + .05 + i * .10; k = back((t - q) / .35, 1.8); x, y = sx + d * m * cs(math.radians(w)), sy + d * m * sn(math.radians(w)) * 1.
                if k > .02: Q.sonne(x, y, R * k, tx); i < 6 and Q.label(n, x, y + R + 36, 38, (235, 238, 255), q + .15)
            Q.word("DER NÄCHSTE!", 700, 385, 140, naech - .05, None, "gold", .015, "pop", maxw=900)
        # 10: Jemand zu Hause?
        if t > P9 - .35:
            Q = P.teil(P9, None, "rechts", None); himmel(Q, [(0, (30, 8, 44)), (.5, (96, 22, 70)), (1, (190, 60, 84))], 90, 9) if Q else None
            if Q:
                zwerg(Q, 1330, 470, 74); pb(Q, 940, 2150, 900, 1); Q.halo(960, 760, 560, (255, 170, 120), .32); kl = [hallo - .10, hallo + .12, nachb + .05, jem - .02, jem + .20]; f = max([0] + [int((t - q) * 30) + 1 for q in kl if t > q and (t - q) < .5]); ru = 5 * sn(t * 90) * max([0] + [1 - (t - q) / .16 for q in kl if 0 < t - q < .16]); Q.p("nachbartuer", 960 + ru, 778, .92, None, sh=.35, frame=min(29, f))
                for q in kl:
                    u = (t - q) / .30
                    if 0 < u < 1: leuchten(Q, [[(870 + (60 + 90 * u) * cs(b), 610 + (60 + 90 * u) * sn(b)), (870 + (105 + 110 * u) * cs(b), 610 + (105 + 110 * u) * sn(b))] for b in (2.4, 3.0, 3.6, 4.2)], (255, 225, 140), 12, 1 - u)
                for i, q in enumerate((jem + .35, jem + .55, jem + .75)): Q.p("fragezeichen", 1290 + 60 * (i - 1), 760 - 110 * i, .30 + .05 * i, q, None, rot=12 * sn(t * 4 + i), sh=.3)
        oxi()

    # ================================================= Millionen Jahre: Milchstrasse
    LEB = [("kinderwagen", "0 Jahre", .50), ("junge_wave", "10 Jahre", .62), ("frau_cheer", "40 Jahre", .70), ("oma_wave", "85 Jahre", .66)]
    def galaxie(P, t, oxi):
        if t < G1 + .3:
            for i in range(14): w = i * .449 + .3; r0 = 260 + 1300 * ((t * .7 + i * .37) % 1); leuchten(P, [[(540 + r0 * cs(w) * 1.3, 700 + r0 * sn(w)), (540 + (r0 + 120) * cs(w) * 1.3, 700 + (r0 + 120) * sn(w))]], (150, 150, 255), 6, .35) if i % 2 else None
            P.kapitel(G.a + .16, "MILLIONEN JAHRE", d=G1 - G.a - .42, unter="Die Reise-Uhr dreht auf")
        # 1: die Uhr dreht auf, ein ganzes Leben verschwindet darin
        Q = P.teil(G1, G2, "unten", "zoom")
        if Q:
            e = max(0, t - G1); w = 60 * e + 330 * max(0, t - weit) ** 2.1; v = cl((t - weit) / 1.2); cx, cy = 540, 735; so = ss(verschw - .75, verschw - .1, t); Q.halo(cx, cy, 760, (150, 90, 255), .45); Q.strahlen(cx, cy, 900, (150, 120, 255), 14, .35 * v, 60); tr = np.random.default_rng(3)
            def innen(): Q.halo(cx, cy, 190 + 60 * so, (120, 80, 255), .7 + .6 * so); leuchten(Q, [[(cx + (118 - 9 * j) * cs(b + j * .32 - t * 5), cy + (118 - 9 * j) * sn(b + j * .32 - t * 5)) for j in range(12)] for b in (0, 1.57, 3.14, 4.71)], (170, 140, 255), 7, .5 + .4 * so)
            uhrwerk(Q, cx, cy, .82, w, v, innen)
            for i, (nm, tx, s) in enumerate(LEB):
                a0 = G1 + .12 + i * .24; x0, y0 = ((-60, 560), (-60, 900), (1130, 520), (1130, 870))[i]; u = cl((t - (verschw - .95 + i * .13)) / .52); k = back((t - a0) / .4, 1.8)
                if k < .02 or u >= 1: continue
                r0 = math.hypot(x0 - cx, y0 - cy); w0 = math.atan2(y0 - cy, x0 - cx); q = ein(u, 1.7); r_ = r0 * (1 - q); w_ = w0 + 4.2 * q; x, y = cx + r_ * cs(w_), cy + r_ * sn(w_); sz = k * (1 - q) ** .8
                u > 0 and leuchten(Q, [[(cx + r0 * (1 - max(0, q - j * .03)) * cs(w0 + 4.2 * max(0, q - j * .03)), cy + r0 * (1 - max(0, q - j * .03)) * sn(w0 + 4.2 * max(0, q - j * .03))) for j in range(9)]], (200, 170, 255), 12, .7)
                Q.p(nm, x, y, s * sz, None, rot=300 * q, sh=.35); u <= 0 and Q.tag(tx, x0 + (-215 if x0 < 540 else 215), y0 + 10, 44, "dunkel", a0 + .1)
            t > verschw - .3 and Q.burst(cx, cy, verschw - .30, 40, "star", 520, .8, 3, g=0, size=.7)
        # 2: Milchstrasse kippt ins Bild, die Kapsel fliegt von Rand zu Rand
        Q = P.teil(G2, G3, "zoom", None)
        if Q:
            ti = lerp(86, 62, eout((t - G2) / 2.2, 2)); R = lerp(560, 860, eout((t - G2) / 2.6, 2)); Q.halo(540, 760, 1000, (110, 110, 255), .35); Q.galaxie("galaxie", 540, 760, R, ti, MR, 4); Q.halo(540, 760, 260, (255, 226, 170), .35)
            for q, x, y, tx in ((rand, *bahnp(0), "ein Rand"), (and_, *bahnp(1), "anderer Rand")): u = (t - q) / .6; 0 < u and (Q.halo(x, y, 90, (255, 190, 90), .9), Q.tag(tx, x + (40 if q == rand else -30), y + (120 if q == rand else 130), 44, "blau", q)); 0 < u < 1 and Q.bahn(x, y, 40 + 120 * u, 1., (255, 210, 120), 1 - u)
            k = fahrt(t)
            if k > .005: spur(Q, [bahnp(k * j / 30) for j in range(31)], (255, 214, 120), 22, .95); Q.halo(*bahnp(k), 150, (255, 226, 150), .9)
            Q.word("100'000 JAHRE", 800, 410, 190, hund - .08, None, "gold", .02, "pop", maxw=1150); t > hund and Q.burst(*bahnp(1), G("Jahre") - .05, 40, "star", 480, .9, 6, g=0, size=.7)
        # 3: hinein ins Sternenmeer
        if G3 - .02 < t < G4 + .02:
            Q = P.teil(G3 - .3, G4, "zoom", "links") or P; e = t - G3; r = np.random.default_rng(17); vv = .30 + .5 * math.exp(-e * 1.6); weg_ = .30 * e + .5 / 1.6 * (1 - math.exp(-e * 1.6)); Q.nebel("nebel_rosa", 1150, 640, 620 + 60 * e, .35, .5); Q.nebel("nebel_blau", 0, 900, 600 + 60 * e, .35, .5); dim_ = 1 - .45 * ss(G3b - .1, G3b + .4, t); FARB = ((255, 236, 200), (190, 212, 255), (255, 170, 120), (255, 120, 90), (255, 250, 245))
            for i in range(330):
                x, y, z0, c = r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 1), FARB[r.integers(5)]; z = (z0 - weg_) % 1 + .04; X, Y = 540 + x * 520 / z, 780 + y * 330 / z
                if -500 < X < 1580 and 240 < Y < 1420: a_ = cl((1.04 - z) * 3) * cl((z - .04) * 14); q = 3.2 / z ** .8; Q.halo(X, Y, min(120, q * 4.2), c, a_ * dim_); q > 9 and Q.halo(X, Y, min(48, q * 1.5), (255, 255, 250), a_ * dim_)
            Q.word("HUNDERTE", 540, 540, 210, hu - .06, G3b - .12, "cream", .02, "pop", maxw=1300); Q.word("MILLIARDEN", 540, 770, 250, mil - .06, G3b - .10, "gold", .02, "pop", maxw=1450); t > mil and Q.burst(540, 800, mil, 40, "star", 900, .9, 2, g=0, size=.7)
            for i, (st, x, y, R, mo) in enumerate((("stern_rot", -190, 830, 46, [("exo_auge", 118, 17, .30, .1), ("exo_eis", 178, 22, -.17, .5)]), ("sun", 230, 560, 60, [("exo_ozean", 140, 20, .26, .7), ("exo_ringe", 215, 26, .15, .2)]), ("stern_blau", 660, 850, 66, [("exo_lava", 135, 18, .34, .3), ("exo_rosa", 215, 36, .16, .85)]), ("stern_orange", 1060, 540, 54, [("exo_wald", 128, 19, .28, .4), ("exo_gestreift", 200, 33, .18, .95)]), ("stern_weiss", 1330, 880, 40, [("exo_diamant", 110, 16, .33, .6)]))): q = G3b + .02 + i * .20; t > q and Q.umlauf(x, y, st, R * 1.3, [(n_, a_ * 1.3, b_ * 1.35, c_, d_) for n_, a_, b_, c_, d_ in mo], .40, q)
            Q.tag("Um die meisten kreisen Planeten", 540, 1075, 52, "gruen", kre - .02)
        # 4: Licht von der anderen Seite
        Q = P.teil(G4, G5, "rechts", "zoom")
        if Q:
            gx, gy, R = 560, 740, 660; Q.halo(gx, gy, 900, (120, 100, 255), .35); Q.galaxie("galaxie", gx, gy, R, 58, 0, 2); wx, wy = gx + R * .53, gy + 40; ax, ay = gx - R * .93, gy - 60; u = cl((t - flog + .25) / .9); f = lambda j: (lerp(ax, wx, j), lerp(ay, wy, j) - 150 * sn(pi * j)); Q.halo(ax, ay, 120, (255, 220, 130), .9); Q.halo(wx, wy, 90, (120, 200, 255), .9); Q.planet("earth", wx, wy, 34, lon=10); Q.tag("Wir", wx + 20, wy + 95, 46, "blau", G4 + .1); Q.tag("andere Seite", ax + 60, ay - 95, 46, "gold", seite - .1)
            u > 0 and spur(Q, [f(u * j / 24) for j in range(25)], (255, 214, 120), 16, .9); photon(Q, *f(u), 40, "joy")
        # 5: Mammuts in der Eiszeit
        Q = P.teil(G5, None, "zoom", None)
        if Q:
            e = t - G5; himmel(Q, [(0, (24, 20, 74)), (.35, (92, 50, 130)), (.6, (246, 140, 110)), (.7, (255, 196, 140))], 80, 12); u = cl(e / (G.z - G5)); f = lambda j: (-380 + 1750 * j, 560 - 190 * sn(pi * j * .9)); spur(Q, [f(max(0, .12 + .8 * u - .014 * j)) for j in range(24, -1, -1)], (255, 224, 140), 15, .9); photon(Q, *f(.12 + .8 * u), 30, "wow"); land(Q, "eissteppe", tint=(1., .93, .97))
            for x, y, s, ph in ((-60, 1010, .36, .2), (1160, 1075, .47, .6), (330, 1205, .80, 0), (790, 1200, .34, .9)): v = 92 * s / .8 * 1.05; Q.p("mammut", x + v * e, y, s, None, anchor="foot", sh=.22, phase=ph + .0)
            r = np.random.default_rng(2)
            for i in range(70): sx_ = (r.uniform(0, 2100) - t * 130 * r.uniform(.6, 1.4)) % 2100 - 510; sy_ = (r.uniform(0, 1100) + t * 150 * r.uniform(.6, 1.2)) % 1100 + 270; X, Y, z = Q.xy(sx_, sy_); cv2.circle(P.img, (int(X * 16), int(Y * 16)), int(r.uniform(2, 5.5) * 16), (255, 250, 246), -1, cv2.LINE_AA, 4)
            Q.tag("vor rund 75'000 Jahren", 590, 385, 58, "gold", mam - .15, V.S("galaxie")["end"] - .30)
        oxi()
    MR = -13
    def bahnp(k): w = math.radians(MR); d = lerp(-800, 800, k); return 540 + d * cs(w), 760 + d * sn(w)
    def fahrt(t): return ss(rand + .10, hund + .05, t)

    # ================================================= Andromeda
    VF = False
    def andromeda(P, t, oxi):
        nacht = 1 - ss(A6 + .5, ox2 + .6, t); schleier(P, (7, 7, 34), .80 * nacht)
        # 1: die Milchstrasse bleibt zurueck, Andromeda waechst
        Q = P.teil(-1, A2, None, "zoom")
        if Q:
            k = ss(A.a, andr + .05, t); kk = k ** 2.2; Q.halo(lerp(700, 800, k), 740, 1000 * k + 100, (150, 130, 255), .5); g = eout((t - A.a) / 1.6, 2); Q.galaxie("galaxie", lerp(300, -300, g), lerp(900, 590, g), lerp(620, 120, g), 60, -20, 5, 1 - .3 * g); x, y, R = lerp(1050, 760, k), lerp(520, 760, k), 14 + 800 * kk; Q.galaxie("galaxie_andromeda", x, y, R, 70, -28, 3); Q.halo(x, y, R * .5, (255, 226, 190), .4)
            for i in range(26): b = i * .2417 * 5 + .3; r0 = 200 + 1300 * ((t * .8 + i * .381) % 1) ** 1.5; leuchten(Q, [[(x + r0 * cs(b) * 1.3, y + r0 * sn(b)), (x + (r0 + 70) * cs(b) * 1.3, y + (r0 + 70) * sn(b))]], (190, 190, 255), 5, .30 * (1 - k)) if i % 3 == 0 and k < .95 else None
            Q.word("ANDROMEDA", 780, 425, 230, andr - .10, None, "cream", .03, "pop", maxw=1160); t > andr - .1 and Q.burst(760, 760, andr - .05, 20, "star", 1000, .8, 3, g=0, size=.5)
        # 2: 25 Milchstrassen hintereinander (echter Massstab)
        Q = P.teil(A2, A3, "zoom", "links")
        if Q:
            d = 250.; y = 840; n = 25 * ss(z25 - .05, weg + .02, t) ** 1.15; vx = lerp(330, 930, ss(0, 3, n)) - d * n; e = 1 - ss(weg - .25, weg + .1, t); Q.halo(540, y, 1100, (110, 110, 255), .30); leuchten(Q, [[(max(-480, vx), y), (vx + d * n, y)]], (255, 214, 120), 8, .8)      # Kamera faehrt mit
            for i in range(26):
                x = vx + d * i
                if not -640 < x < 1720: continue
                if i == 25: Q.halo(x, y, 420, (170, 150, 255), .6); Q.galaxie("galaxie_andromeda", x, y, 190, 66, -30, 4); continue
                k = back((n - i + 1.2) / .9, 1.6); k > .02 and Q.galaxie("galaxie", x, y, 124 * k, 60, -14, 10, 1. if i == 0 else .62 + .38 * math.exp(-abs(x - 930) / 260))
            Q.tag("Milchstrasse", vx + 10, y + 145, 44, "blau", A2 + .1); Q.tag("Andromeda", vx + d * 25, y + 185, 48, "lila", weg - .35); fx = vx + d * n; Q.halo(fx, y, 150, (255, 230, 150), .9 * e)
            Q.word("2,5 MILLIONEN", 800, 410, 180, z25 - .06, None, "gold", .02, "pop", maxw=1200); Q.word("LICHTJAHRE", 800, 580, 140, A("Lichtjahre") - .06, None, "cream", .02, "pop", maxw=1000); Q.tag("25 Milchstrassen hintereinander" if n > 24.9 else f"Milchstrasse Nr. {max(1, int(n + .02))}", 330, y + 250, 50, "dunkel", z25 + .42)
        # 3: Nacht auf der Alp: ein blasser Fleck
        Q = P.teil(A3, A4, "rechts", "oben")
        if Q:
            kz = ss(klein - .3, fleck + .2, t); fx, fy = 330, 500; c = Q.cam; Q.cam = (c[0] - 50 * kz, c[1] - 40 * kz, c[2] * (1 + .09 * kz), c[3], c[4]); himmel(Q, [(0, (6, 10, 40)), (.4, (18, 34, 92)), (.7, (52, 78, 150)), (1, (52, 78, 150))], 210, 21); Q.halo(-40, 380, 900, (90, 110, 210), .22); X, Y, z = Q.xy(fx, fy); m = np.zeros((160, 240, 3), np.float32); yy, xx = np.mgrid[0:160, 0:240]; b = math.radians(-32); u = ((xx - 120) * cs(b) + (yy - 80) * sn(b)) / 62; v = (-(xx - 120) * sn(b) + (yy - 80) * cs(b)) / 20; m[:] = (np.exp(-(u * u + v * v)) * 150 + np.exp(-(u * u * 9 + v * v * 3)) * 90)[..., None] * np.array([1., .95, .92]); blit(P.img, S3.Spr(np.dstack([m, np.zeros((160, 240))]).astype(np.float32), True), X, Y, z * (1.15 + .02 * sn(t * 2)), 0, .62 + .3 * kz, add=1.)
            for q, x, y, l in ((A3 + .15, 1150, 330, 700), (A3 + 1.15, 700, 300, 420), (klein + .9, 1380, 420, 520)):      # Sternschnuppen
                u = (t - q) / .75
                if 0 < u < 1: spur(Q, [(x - l * u + 26 * j, y + .42 * l * u - 11 * j) for j in range(9, -1, -1)], (235, 240, 255), 11, sn(pi * u)); Q.halo(x - l * u, y + .42 * l * u, 60, (230, 238, 255), sn(pi * u))
            land(Q, "almnacht", 0); wx, wy = 4.0 * 168 + 540, 1040; Q.halo(1100, 985, 260, (255, 200, 110), .45); [Q.halo(1235 + 12 * sn(t * .8 + i), 720 - ((t * 60 + i * 55) % 220), 60 + 22 * i, (190, 200, 235), .16) for i in range(4)]
            Q.p("maedchen_point", 130, 1135, .66, None, anchor="foot", sh=.35, flip=False); off = ein(cl((t - ohne - .25) / .5), 2); Q.p("telescope", 620 + 900 * off, 1050 - 260 * off, .62, None, rot=70 * off, sh=.3); t < ohne + .8 and Q.p("verbot", 620 + 900 * off, 1030 - 260 * off, .60, ohne - .08, None, rot=70 * off, sh=.2)
            kr = ss(klein - .15, klein + .35, t); kr > 0 and Q.bahn(fx, fy, 128 + 5 * sn(t * 5), .82, (255, 210, 120), .95, kr, 7); Q.tag("Andromeda, ohne Fernrohr", fx + 470, fy - 10, 48, "gold", klein + .15)
        # 4: das Licht fliegt los, auf der Erde lebt noch kein Mensch wie wir
        Q = P.teil(A4, A5, "unten", "links")
        if Q:
            himmel(Q, [(0, (16, 12, 56)), (.3, (66, 34, 104)), (.58, (214, 96, 84)), (.72, (255, 186, 110))], 110, 14); gx, gy = 260, 450; Q.halo(gx, gy, 300, (170, 150, 255), .7); Q.galaxie("galaxie_andromeda", gx, gy, 190, 68, -28, 5); land(Q, "savanne"); u = cl((t - fl2 + .1) / (A5 - fl2 + .1)); f = lambda j: (lerp(gx + 40, 1400, j), 450 - 70 * sn(pi * j) + 60 * j); t > fl2 - .1 and spur(Q, [f(u * j / 24) for j in range(25)], (255, 224, 140), 13, .85); t > fl2 - .12 and photon(Q, *f(u), 36, "happy")
            [Q.p("vogel", 1560 - 330 * (t - A4) + 80 * abs(i - 2), 540 + 44 * (i - 2) + 10 * sn(t * 4 + i), .27, None, sh=0, phase=i * .3, flip=VF) for i in range(5)]; Q.p("urmensch", 420, 1150, .78, None, anchor="foot", sh=.35); Q.tag("vor 2,5 Millionen Jahren", 310, 600, 46, "gold", A("dieses"))
            for i, (nm, x, q) in enumerate((("frau_wave", 890, dich - .22), ("junge_wave", 1120, dich + .12))):
                k = back((t - q) / .35, 1.7)
                if k > .02: X, Y, z = Q.xy(x, 1150); sp = prop(nm)["spr"]; sp = sp[int(t * 30) % len(sp)]; s = .96 * z * k; Q.halo(x, 930, 270, (255, 255, 255), .35); blit(P.img, sp, X, Y, s, 0, .78, None, sp.h * .985, tint=(.22, .12, .20))
            Q.stempel("NOCH NICHT DA", 1070, 640, A("mich") + .02, None, "rot", 72, -6)
        # 5: zwei Uhren
        Q = P.teil(A5, A6, "rechts", "zoom")
        if Q:
            g = ss(und3 - .25, und3 + .25, t); cx, cy, s = lerp(560, 60, g), 810, lerp(.67, .60, g); w = 90 * (t - A5) + 300 * max(0, t - A5 - .1) ** 1.8; Q.halo(cx, cy, 720, (90, 140, 255), .45); r = np.random.default_rng(8)
            for i in range(26):      # Jahre fliegen davon
                q = A5 + .1 + i * .155; u = (t - q) / 1.1; b = r.uniform(0, 6.283); rr = r.uniform(600, 1000)
                if 0 < u < 1 and (t < und3 + .6): Q.p("kalenderblatt_leer", cx + rr * eout(u, 1.6) * cs(b) * 1.3, cy + rr * eout(u, 1.6) * sn(b) * .8, .22 + .16 * u, None, rot=300 * u + 60 * i, sh=.2, a=min(1, 3 * (1 - u)))
            uhrwerk(Q, cx, cy, s, w, .85, lambda: Q.planet("earth", cx, cy, 128 * s, lon=t * 160, lat=15, glow=(90, 160, 255))); Q.tag("Uhr der Erde", cx, cy + 480 * s + 20, 46, "blau", A("Uhr") - .05); Q.count(f"{2.5 * ss(A5 + .1, m25 + .45, t):.1f}".replace(".", ",") + " Mio. Jahre", lerp(640, 90, g), 390, lerp(170, 104, g), A5 + .15, None, "gold", maxw=lerp(1150, 720, g)) if g < .02 or g > .98 else Q.count("2,5 Mio. Jahre", lerp(640, 90, g), 390, lerp(170, 104, g), A5 + .15, None, "gold", maxw=lerp(1150, 720, g))
            if t > und3 - .2:
                x = lerp(1900, 1060, eout((t - und3 + .2) / .5)); f = 0 if t < verr else min(39, int((t - verr) * 40)); ru = 6 * sn(t * 80) * math.exp(-max(0, t - verr - .55) * 8) if t > verr + .55 else 0; Q.halo(x, 760, 560, (255, 150, 80), .5); Q.p("tresor", x + ru + 60, 770, .80, None, sh=.4, frame=f); Q.tag("Deine eigene Uhr", x + 60, 1105, 46, "orange", deine - .05); t > verr + .5 and Q.burst(x + 130, 780, verr + .55, 26, "spark", 560, .6, 7)
                Q.stempel("GEHEIM bis zum Schluss", x - 20, 400, A("Schluss") - .15, None, "rot", 60, -5)
        # 6: Zoom hinaus: Milchstrasse und Andromeda sind nur Nachbarn
        Q = P.teil(A6, None, "zoom", None)
        if Q:
            k = ss(A6, nab + .55, t); q = 1 / (1 + 11 * k); cx, cy = 640, 730; fl = max(0, t - ox2 + .4); Q.halo(cx, cy, 1000, (255, 190, 110), .16 + .2 * k); galaxienfeld(Q, cx, cy, lerp(3.6, .36, k ** .6) * (1 + .10 * fl), ss(.05, .5, k))
            Q.galaxie("galaxie", cx - 430 * q - 26 * k, cy + 90 * q, 330 * q + 20 * k, 58, -20, 4); Q.galaxie("galaxie_andromeda", cx + 430 * q + 26 * k, cy - 90 * q, 420 * q + 24 * k, 68, -30, 4); Q.tag("Milchstrasse", cx - 430 * q - 26 * k, cy + 90 * q + 260 * q + 40, 44, "blau", A6 + .02, A6 + .5); Q.tag("Andromeda", cx + 430 * q + 26 * k, cy - 90 * q + 330 * q + 40, 44, "lila", A6 + .02, A6 + .5)
            if t > nab - .1: r_ = back((t - nab + .1) / .45, 1.6); Q.bahn(cx, cy, 120 * r_, .85, (255, 220, 120), 1 - ss(T - 1.2, T - .8, t), 1, 8); Q.tag("Unsere Nachbarschaft", cx, cy - 175, 50, "gold", nab, ox2 - .25)
            if t > bald - .5:
                Q.halo(1080, 540, 420, (255, 170, 80), .5 * ss(bald - .5, bald - .2, t) * (1 - ss(T - .7, T - .45, t))); Q.tag("Rand des Universums?", 1080, 480, 56, "orange", bald - .35, T - .62, 2 * sn(t * 3)); Q.tag("noch ??? Lichtjahre", 1080, 600, 52, "dunkel", bald - .10, T - .62, 2 * sn(t * 3))
        oxi()

    # ------------------------------------------------ Oxi und Uhr
    def tsd(n): return f"{n // 1000}'{n % 1000:03d}" if n >= 1000 else str(n)
    def uhr(t):
        if t < G1: return "4,2 Jahre"
        if t < G2: k = cl((t - weit) / (verschw - weit)); return "4,2 Jahre" if k <= 0 else f"{tsd(int(4 + 96 * k ** 1.6))} Jahre"
        if t < G3: k = fahrt(t); return f"{tsd(int(100 + 99900 * k) // 10 * 10 if k < 1 else 100000)} Jahre"
        if t < A.a: return "100'000 Jahre"
        if A5 - .1 < t < A6: return None
        k = ss(A.a, z25 + .55, t); return "2,5 Mio. Jahre" if k >= 1 else (f"{tsd(int(100000 + 2400000 * k) // 1000 * 1000)} Jahre" if k < .37 else f"{(100000 + 2400000 * k) / 1e6:.1f}".replace(".", ",") + " Mio. Jahre")
    plan = [(0, "links", "side", "happy", dict(zu=(600, 700))), (plan_ - .1, None, "point", "wow", dict(zu=(1100, 700))), (P1 - .1, (-275, 1165, .32), "think", "think", dict(zu=(560, 700))), (erde_ - .1, None, "shock", "wow", dict(zu=(300, 700))), (P2 + .05, (1230, 1150, .34), "pointL", "happy", dict(zu=(400, 700))), (nah + .1, None, "shock", "wow", dict(zu=(100, 880))), (P3 + .05, (560, 1172, .30), "side", "think", dict(zu=(900, 750))), (elf + .05, None, "up", "joy", dict(zu=(1000, 600), huepf=True)),
            (P4 + .05, "klein_links", "side", "think", dict(zu=(540, 760))), (zone, None, "point", "joy", dict(zu=(900, 700))), (P5 + .05, (-130, 1150, .40), "wave", "joy", dict(zu=(540, 640))), (doch + .15, None, "think", "sad", dict(zu=(540, 640))), (P6 + .1, (1290, 1160, .32), "shock", "wow", dict(zu=(0, 740))), (ausb + .2, (1390, 1190, .30), "hug", "sad", dict(zu=(700, 740))), (P7 + .05, "klein_links", "think", "think", dict(zu=(560, 640))), (weiss, None, "shrug", "meh", dict(zu=(560, 640))), (P8 + .1, (1350, 1170, .26), "side", "happy", dict(zu=(200, 750))), (naech, None, "thumbs", "joy", dict(zu=(300, 700))),
            (P9 + .02, (130, 1165, .66), "hips", "joy", dict(zu=(900, 640))), (hallo - .14, None, "point", "joy", dict(zu=(900, 600))), (jem - .05, None, "talk", "wow", dict(zu=(900, 640))), (H.ende(4) + .05, None, "shrug", "think", dict(zu=(900, 640))),
            (G.a + .05, "links", "up", "joy", dict(zu=(540, 640))), (G1 + .1, (1395, 1182, .22), "side", "think", dict(zu=(540, 640))), (weit, None, "shock", "wow", dict(zu=(540, 640))), (verschw - .8, None, "up", "wow", dict(zu=(540, 640))), (G2 + .1, (-260, 1080, .22), "side", "wow", dict(zu=(540, 700))), (rand - .25, (*unten(bahnp(0)), .13), "side", "happy", dict(zu=(1400, 700))),
            (G3 - .05, (540, 1180, .22), "up", "wow", dict(zu=(540, 640))), (G3b, (1390, 1180, .22), "point", "joy", dict(zu=(700, 700))), (G4 + .05, "klein_links", "point", "think", dict(zu=(100, 700))), (G5 + .05, (-285, 1175, .28), "side", "wow", dict(zu=(400, 1000))), (mam + .1, None, "wave", "joy", dict(zu=(600, 1000))),
            (A.a + .05, "links", "side", "wow", dict(zu=(900, 700))), (andr, None, "up", "joy", dict(zu=(760, 700))), (A2 - .05, (-280, 1185, .28), "fly", "happy", dict(zu=(1400, 800))), (A3 + .05, (-250, 1165, .32), "up", "happy", dict(zu=(330, 450))), (ohne, None, "thumbs", "joy", dict(zu=(600, 900))), (klein, None, "point", "think", dict(zu=(330, 450))), (A4 + .05, (-230, 1165, .34), "side", "happy", dict(zu=(420, 900))), (mensch, None, "think", "think", dict(zu=(900, 900))), (dich + .3, None, "shrug", "wow", dict(zu=(1000, 900))),
            (A5 + .05, (1230, 1160, .38), "shock", "wow", dict(zu=(560, 760))), (und3 - .25, (560, 1165, .30), "pointL", "happy", dict(zu=(60, 760))), (deine, None, "point", "think", dict(zu=(1060, 760))), (verr + .3, None, "shrug", "sad", dict(zu=(1060, 760))), (A6 + .1, "links", "side", "wow", dict(zu=(600, 700))),
            (ox2 - .26, (130, 1160, .74), "shock", "wow", dict(zu=(700, 640), huepf=True)), (A("Sind") - .1, None, "talk", "joy", dict(zu=(800, 640))), (T - .62, "links", "side", "happy", dict(zu=(700, 640)))]
    O = oxi_plan(V, plan, start="da", hops=[zone, naech])
    F0 = rand + .10; O["pos"] = [p for p in O["pos"] if not (F0 < p[0] < G3 - .3)]; i = next(i for i, p in enumerate(O["pos"]) if p[0] >= G3 - .3)
    O["pos"].insert(i, (F0, (*unten(bahnp(1)), .13), hund + .05 - F0))      # Kapsel faehrt genau auf der Lichtspur (gleiche Kurve wie fahrt)
    return dict(
        mood=[(0, G.a, "mysterious"), (G.a, A[3] - .1, "epic"), (A[3] - .1, T + 1, "mysterious")], counter=None, uhr=uhr, theme=dict(planet="rose", galaxie="deep", andromeda="gold"), trans=dict(galaxie="zoom", andromeda="zoom"),
        scenes=dict(planet=planet, galaxie=galaxie, andromeda=andromeda), kapsel=[(0, T + 1)],
        cam=[(0, (0, 0, 1.0)), (.3, (0, 0, 1.03), 3.5), (P2, (0, 0, 1.), .3), (P5, (0, 0, 1.03), 2.2), (P7, (0, 0, 1.), .3), (G1, (0, 0, 1.03), 3), (G2 + .3, (0, 0, 1.), .5), (G5 + .3, (0, 0, 1.04), 3), (A.a, (0, 0, 1.), .3), (A4 + .3, (0, 0, 1.03), 3.5), (A5, (0, 0, 1.), .3)],
        shake=[(erde_ - .04, 14), (elf, 8), (ausb, 26), (weiss + .1, 12), (nachb + .05, 5), (verschw - .3, 16), (hund, 12), (mil, 12), (andr, 10), (A("mich") + .06, 10), (verr + .56, 16), (schl, 8)], rumble=[(doch + .4, ausb, 3), (ausb, P7, 6), (weit, verschw, 3), (mam, G.z - .3, 1.6), (A5 + .2, und3, 2.4)],
        blur=[(verschw - .6, verschw)], warp=[(.05, .5), (G.a + .1, 1.6), (A.a + .1, 1.6), (ox2 - .3, max(1.2, T - ox2 - .6)), (T - .3, .5)], flash=[(ausb + .02, .40), (verschw - .28, .30), (hund + .02, .22), (andr, .25)],
        oxi=O, sfx=ton("lichtreise-k5", dazu=[(.02, "whoosh", .30), (erde_ - .04, "impact", .42), (ausb - .02, "impact", .5), (ausb, "rumble", .30, 1.2), (hallo - .10, "pop", .45), (hallo + .12, "pop", .45), (nachb + .05, "pop", .4), (jem, "pop", .4), (verschw - .35, "whoosh", .5), (hund, "ding", .3), (mam, "rumble", .18, 1.6), (verr + .55, "impact", .5), (A6, "whoosh", .4)]))
def unten(p, s=.13): return p[0], p[1] + 545 * s      # Fusspunkt, damit die Kapsel mit der Mitte auf p sitzt
