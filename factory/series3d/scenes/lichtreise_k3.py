"""lichtreise-k3 «Funk», «1 Tag», «Lichttag»: Voyager 2 fliegt nah an der Kamera zu Neptun, das Funksignal reist durch einen Stundenplan, Dosentelefon mit Arbeitstag,
Sonnensystem im echten Massstab, Schnecke auf der Schnur, 24-Stunden-Ring um die Erde, Voyager 1 im Scheinwerfer, Start 1977, Kalender 18.11.2026, 49 Jahrbuecher gegen ein Blatt,
Zuerich-Genf in 13 s auf dem Relief, Chat mit zwei Tagen Wartezeit, Lichter gehen aus, Neuland, winkende Sonde."""
import math, json, os, re, numpy as np, cv2, bausteine, ablaeufe as AB, stage3d as S3
from PIL import Image, ImageDraw
from ablaeufe import worte, oxi_plan, ton
from stage3d import ss, back, eout, ein, lerp, track, cl, prop, blit, Spr, F
from lichtreise_k1 import leuchten, schleier, photon, zahl
sn, cs, pi = math.sin, math.cos, math.pi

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

# ------------------------------------------------ Werkzeuge
def sprite(P, name, x, y, sc, rot=0., hell=1., a=1., frame=None, tint=None, flip=False):
    q = prop(name); sp = q["spr"][int(P.t * 30) % q["n"] if frame is None else frame % q["n"]]; X, Y, z = P.xy(x, y); blit(P.img, sp, X, Y, sc * z, rot, a, tint=tint or (hell,) * 3, sx=-1 if flip else 1)
def welle(P, x, y, wi, r0, n=4, dr=34, auf=34, col=(120, 220, 255), th=9, a=1.):
    """Funkwelle: Boegen in Richtung wi (Grad), innerster Radius r0"""
    leuchten(P, [[(x + (r0 + dr * i) * cs(math.radians(wi + b)), y + (r0 + dr * i) * sn(math.radians(wi + b))) for b in np.linspace(-auf, auf, 14)] for i in range(n)], col, th, a)
def kegel(P, x, y, x2, y2, b, a, col=(255, 232, 170)):
    """Scheinwerfer der Kapsel"""
    if a < .02: return
    X, Y, z = P.xy(x, y); X2, Y2, _ = P.xy(x2, y2); d = math.hypot(X2 - X, Y2 - Y) + 1; ux, uy = (X2 - X) / d, (Y2 - Y) / d; L_ = d * 1.35; w = b * 1.35; M = np.zeros((S3.H // 4, S3.W // 4), np.uint8)
    pt = [(X - uy * 16, Y + ux * 16), (X + ux * L_ - uy * w, Y + uy * L_ + ux * w), (X + ux * L_ + uy * w, Y + uy * L_ - ux * w), (X + uy * 16, Y - ux * 16)]; cv2.fillPoly(M, [np.int32(np.array(pt) / 4 * 16)], 255, cv2.LINE_AA, 4); yy, xx = np.mgrid[0:S3.H // 4, 0:S3.W // 4].astype(np.float32); f = np.clip(1.05 - np.hypot(xx * 4 - X, yy * 4 - Y) / L_, 0, 1); M = cv2.GaussianBlur((M * f).astype(np.float32), (0, 0), 5) / 255 * a
    cv2.add(P.img, cv2.resize(np.clip(np.dstack([M * c for c in col[::-1]]), 0, 255).astype(np.uint8), (S3.W, S3.H), interpolation=cv2.INTER_LINEAR), P.img)
def schnur(P, pts, col=(236, 206, 150), th=7):
    q = np.int32([[(P.xy(*p)[0]) * 16, (P.xy(*p)[1]) * 16] for p in pts]); cv2.polylines(P.img, [q + [0, 60]], False, (20, 14, 26), th + 3, cv2.LINE_AA, 4); cv2.polylines(P.img, [q], False, col[::-1], th, cv2.LINE_AA, 4)
def turm(P, x, y, sc, k):
    """Turm aus 49 Jahrbuechern waechst von unten (k = Anteil)"""
    sp = prop("jahrbuecher")["spr"][0]; h0 = int(sp.h * .955 * (1 - k)) // 2 * 2; X, Y, z = P.xy(x, y)
    if k > .01: s = Spr(sp.m[0][h0:], True); blit(P.img, s, X, Y, sc * z, 0, 1., s.w / 2, s.h - sp.h * .02)
_sp = {}
def telefon():
    if "t" not in _sp:
        w, h, s = 620, 860, 2; im = Image.new("RGBA", ((w + 20) * s, (h + 20) * s)); d = ImageDraw.Draw(im); R = lambda a, b, c, e, r, f, **k: d.rounded_rectangle([a * s, b * s, c * s, e * s], r * s, fill=f, **k)
        R(8, 14, w + 12, h + 18, 74, (14, 9, 30, 255)); R(8, 4, w + 12, h + 8, 74, (74, 66, 118, 255)); R(14, 10, w + 6, h + 2, 68, (28, 22, 52, 255)); R(28, 26, w - 8, h - 14, 54, (226, 234, 250, 255)); R(28, 26, w - 8, 150, 54, (56, 120, 226, 255)); d.rectangle([28 * s, 100 * s, (w - 8) * s, 152 * s], fill=(56, 120, 226, 255)); R(250, 38, 390, 62, 12, (28, 22, 52, 255))
        d.ellipse([54 * s, 72 * s, 124 * s, 142 * s], fill=(20, 16, 44, 255)); d.text((144 * s, 92 * s), "Voyager 1", font=F(34 * s), anchor="lm", fill=(255, 255, 255)); d.text((144 * s, 127 * s), "zuletzt online: gestern", font=F(20 * s), anchor="lm", fill=(206, 226, 255)); _sp["t"] = Spr(np.array(im)[..., [2, 1, 0, 3]].copy())
    return _sp["t"]
def nachricht(P, txt, zeit, x, y, t0, ich=True):
    k = back((P.t - t0) / .32, 1.7) if P.t > t0 else 0
    if k < .02: return
    key = (txt, zeit, ich)
    if key not in _sp:
        Z = txt.split("\n"); f, g = F(72), F(40); w = int(max(max(f.getlength(z) for z in Z), g.getlength(zeit)) + 90); h = 92 * len(Z) + 84; im = Image.new("RGBA", (w, h + 10)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 8, w - 1, h + 8], 46, fill=(36, 120, 70, 255) if ich else (150, 156, 190, 255)); d.rounded_rectangle([0, 0, w - 1, h], 46, fill=(84, 206, 120, 255) if ich else (255, 255, 255, 255))
        for i, z in enumerate(Z): d.text((44, 58 + 92 * i), z, font=f, anchor="lm", fill=(16, 36, 30) if ich else (34, 24, 60))
        d.text((w - 40, h - 34), zeit, font=g, anchor="rm", fill=(24, 92, 56) if ich else (120, 118, 160)); _sp[key] = Spr(np.array(im)[..., [2, 1, 0, 3]].copy())
    s = _sp[key]; X, Y, z = P.xy(x, y); blit(P.img, s, X, Y, .60 * z * k, 0, 1., s.w if ich else 0, s.h / 2)
def chort(lo, la, x, y, s):
    """Ort auf dem Relief schweiz_relief (Mitte x, y, Groesse s)"""
    u = 1800 / 5.9 * s; q = math.radians(44); return x + (lo - 8.23) * 1.16365 * u, y - ((.18 - .10) * cs(q) + (la - 46.8) * 1.7 * sn(q)) * u

def direct(V):
    wortzeiten(V); Z = worte(V); T = V.dur; FU, VO, LT = Z["funk"], Z["voyager"], Z["lichttag"]

    # ================================================= Neptun, Funk
    F1, F2, F3, F4 = FU[1] - .12, FU[2] - .12, FU[3] - .12, FU[4] - .30
    n89, vorb, n12, jahr = FU("1989"), FU("vorbei"), FU("12"), FU("Jahren"); vier, untw, so, vorm = FU("4"), FU("unterwegs"), FU("So"), FU("Schulvormittag"); wa, wb = F1 + .35, vorm + .14
    frage, antw, zus, acht, std, ein1, arb, einz, hal = FU("Frage"), FU("Antwort"), FU("zusammen"), FU("8"), FU("Stunden", 2), FU("Ein", 2), FU("Arbeitstag"), FU("einziges"), FU("Hallo"); uhrw, aber, lange, weit, flie = FU("Uhr"), FU("Aber"), FU("lange", 2), FU("weit"), FU("fliegt")
    WX = lambda t: lerp(-70, 1080, ss(wa, wb, t))      # Funksignal auf dem Weg
    h1, h2, dau = FU("Hallo", 2), FU("Hallo", 3), FU("Dauert", 2); d0, d1, d2 = frage - .1, acht - .45, std + .45      # Frage hin, Antwort zurueck
    def funk(P, t, oxi):
        Q = P.teil(FU.a, F1, None, "links")
        if Q:      # Vorbeiflug an Neptun, nah an der Kamera
            k = ss(-.6, 5.4, t); Q.halo(1120, 980, 1150, (60, 130, 255), .55); Q.planet("neptune", 1130 - 40 * k, 990, 610, lon=20 + 7 * t, lat=10, sun=(-46, 20)); Q.planet("triton", 330 + 60 * k, 505, 50, lon=t * 5, lat=6, sun=(-46, 20), glow=(200, 200, 230))
            u = eout((t + .5) / 5.6, 2.1); x, y, s = lerp(-330, 1000, u), lerp(880, 610, u), lerp(1.75, .20, u); Q.lichtspur([(lerp(-900, x, i / 9), lerp(1010, y + 6, i / 9)) for i in range(10)], (110, 190, 255), 5 + 22 * s, .6); sprite(Q, "voyager_gross", x, y, s, -14 + 16 * u); Q.halo(x, y - 160 * s, 100 * s + 30, (255, 80, 60), max(0, sn(t * 6)) ** 6)
            Q.tag("Voyager 2", x + 20, y - 330 * s - 66, 46, "blau", FU("Voyager") + .15, F1 - .4); Q.word("1989", 420, 950, 235, n89 - .08, n12 - .25, "gold", .04, "pop")
            Q.count(str(int(12 * ss(n12 - .1, jahr + .1, t) + .02)), 250, 930, 280, n12 - .12, None, "gold", maxw=460); Q.word("JAHRE FLUG", 680, 945, 120, jahr - .1, None, "cream", .02, "pop", maxw=540)
        Q = P.teil(F1, F2, "rechts", "oben")
        if Q:      # der Weg des Signals ist ein Stundenplan
            y = 660; x = WX(t); q = ss(wa, wb, t); Q.halo(-290, y, 420, (60, 130, 255), .5); Q.planet("neptune", -300, y + 10, 150, lon=t * 9, lat=10, sun=(-30, 20)); sprite(Q, "voyager_gross", -150, y - 30, .25, 4)
            Q.p("boden_wiese", 1370, 1045, .84, sh=.3); Q.p("radioteleskop", 1365, 1010, .72, None, anchor="foot", flip=True, sh=.3)
            leuchten(Q, [[(-70, y), (1090, y)]], (110, 120, 190), 5, .8); leuchten(Q, [[(-70, y), (x, y)]], (120, 220, 255), 9, .9); welle(Q, x - 70, y, 0, 26, 4, 24, 42, (150, 235, 255), 10); Q.halo(x, y, 130, (120, 220, 255), .8)
            mi = 250 * q; Q.tag(f"{int(8 + mi // 60)}:{int(mi % 60):02d} Uhr", x - 20, y - 150, 44, "dunkel", wa - .05)
            Q.word("ÜBER 4 STUNDEN", 560, 400, 170, vier - .25, None, "gold", .02, "pop", maxw=1150)
            FA = [("Mathe", "orange"), ("Deutsch", "gruen"), (None, None), ("Turnen", "lila")]
            for i, (nm, fb) in enumerate(FA):
                xx = 10 + 250 * i; a0 = so - .55 + i * .26; an = x > xx + 60
                leuchten(Q, [[(xx, y + 24), (xx, y + 170)]], (150, 160, 230), 4, .7 * ss(a0, a0 + .2, t))
                if nm: Q.tag(nm, xx, y + 230 - (10 * abs(sn(t * 6)) if abs(x - xx) < 110 else 0), 48, fb if an or t < so else fb, a0); Q.label(f"{i + 1}. Stunde" if i < 2 else "3. Stunde", xx, y + 312, 32, (220, 230, 255), a0 + .1)
                else: Q.p("pausenbrot", xx, y + 235 - (14 * abs(sn(t * 8)) if abs(x - xx) < 130 else 0), .40, a0, None, rot=4 * sn(t * 3), sh=.3); Q.label("Pause", xx, y + 335, 32, (220, 230, 255), a0 + .1)
            kl = t > wb - .12; Q.p("schulglocke", 985, y + 385, .38, so + .55, None, sh=.35, frame=None if kl else 0)
            if kl: [welle(Q, 985, y + 400, w_, 118 + 60 * ((t * 3) % 1), 2, 30, 30, (255, 214, 110), 9, .8) for w_ in (0, 180)]; Q.burst(985, y + 400, wb - .1, 16, "star", 300, .8, 3, size=.6)
        Q = P.teil(F2, F3, "rechts", "links")
        if Q:      # Dosentelefon: ein Arbeitstag fuer ein Hallo
            nt = ss(ein1 - .2, hal, t); schleier(Q, (6, 6, 30), .42 * nt * (1 - ss(F3 - .3, F3, t))); Q.planet("moon", lerp(1100, 860, nt), lerp(1250, 930, nt), 56, lon=0, lat=4, sun=(-40, 10), glow=(200, 210, 255)) if nt > .02 else None;
            k = ss(d0, d2, t); tg = sn(pi * cl(.12 + .8 * k)); schleier(Q, (70, 140, 220), .34 * tg * ss(F2 - .2, F2 + .3, t) * (1 - ss(F3 - .3, F3, t))); b = pi * (1.02 - 1.04 * k); sx, sy = 540 + 700 * cs(b), 900 - 470 * sn(b) + 330 * nt; Q.halo(sx, sy, 250, (255, 200, 90), .8); Q.planet("sun", sx, sy, 62, lon=t * 9)
            Q.figur("forscherin_talk" if t < d0 + .9 else "forscherin_cheer" if t > d2 - .1 else "forscherin_think", -210, 1120, .92, None, boden="boden_wiese"); [Q.p("tasse", -112 + 48 * i, 1118 + 12 * (i % 2), .16, d0 + (d2 - d0) * (i + .6) / 4.6, None, anchor="foot", inn="drop", sh=.3) for i in range(4)]
            sprite(Q, "voyager_gross", 1230, 560 + 8 * sn(t * 1.6), .46, 5); zi = 7 * sn(t * 50) * (1 if d0 < t < d2 else .2); A_, B_ = (100, 780), (1010, 690); st = [(lerp(A_[0], B_[0], i / 30), lerp(A_[1], B_[1], i / 30) + 62 * 4 * (i / 30) * (1 - i / 30) + zi * sn(i * 1.3 + t * 30) * sn(pi * i / 30)) for i in range(31)]; schnur(Q, st); Q.p("dosentelefon", 20, 775, .40, None, rot=4, sh=.3); Q.p("dosentelefon", 1080, 690, .36, None, rot=-4, flip=True, sh=.3)
            u = cl((t - d0) / (d1 - d0)) if t < d1 else 1 - cl((t - d1) / (d2 - d1)); j = u * 30; i0 = min(29, int(j)); px, py = lerp(st[i0][0], st[i0 + 1][0], j - i0), lerp(st[i0][1], st[i0 + 1][1], j - i0)
            if d0 - .1 < t < d2 + .1: Q.halo(px, py, 190, (255, 210, 120) if t < d1 else (120, 255, 170), .8); Q.tag("Hallo?" if t < d1 else "Hallo!", px, py - 62, 54, "orange" if t < d1 else "gruen", d0 - .05 if t < d1 else d1 - .1)
            mi = 492 * k; Q.count(f"{int(mi // 60)} h {int(mi % 60):02d} min", 540, 420, 190, d0, None, "gold", maxw=900)
            Q.burst(-60, 760, d2, 36, "confetti", 520, 1.2, 4); Q.tag("1 Arbeitstag für 1 Hallo", 540, 580, 60, "rot", arb - .05, None, -2); Q.stempel("FEIERABEND!", 960, 905, hal - .05, None, "gold", 84, -6)
        Q = P.teil(F3, F4, "zoom", "links")
        if Q:      # echter Massstab: Neptun liegt noch ganz innen
            w = ss(aber - .2, lange + .35, t); f = 30 * (9.0 / 30) ** w; X0, Y0 = lerp(120, -290, w), 760; r = np.random.default_rng(3)
            for i in range(150):      # Kuiperguertel
                R_, b = r.uniform(33, 48) * f, r.uniform(0, 6.28) + t * .02; xx, yy = X0 + R_ * cs(b), Y0 + .36 * R_ * sn(b)
                if -430 < xx < 1510 and 280 < yy < 1200: X, Y, z = Q.xy(xx, yy); cv2.circle(P.img, (int(X), int(Y)), 2, (190, 170, 150), -1, cv2.LINE_AA)
            for R_ in (5.2, 9.5, 19.2, 30.1): Q.bahn(X0, Y0, R_ * f, .36, (110, 170, 255) if R_ > 30 else (150, 150, 220), .8 if R_ > 30 else .45, 1., 5 if R_ > 30 else 3)
            Q.halo(X0, Y0, 60 + 5 * f, (255, 210, 110), 1.); Q.planet("sun", X0, Y0, 10 + .7 * f, lon=t * 8)
            for nm, R_, b, rr in (("jupiter", 5.2, 2.2, 9), ("saturn", 9.5, 4.0, 9), ("uranus", 19.2, 1.1, 8)): Q.planet(nm, X0 + R_ * f * cs(b), Y0 + .36 * R_ * f * sn(b), rr * (.6 + f / 30), lon=t * 9, sun=(-30, 15))
            nx, ny = X0 + 30.1 * f, Y0; Q.halo(nx, ny, 110, (80, 150, 255), .8); Q.planet("neptune", nx, ny, lerp(46, 18, w), lon=t * 9, sun=(-40, 15)); Q.tag("Neptun: 4 Stunden", nx + lerp(0, 60, w), ny - lerp(105, 80, w), 40, "blau", uhrw - .1)
            vx = X0 + 173 * f
            if w > .6: q = eout((t - lange) / .8) if t > lange else 0; leuchten(Q, [[(xx, Y0), (xx + 22, Y0)] for xx in np.arange(nx + 40, lerp(nx + 40, vx - 30, q), 44)], (255, 200, 110), 7, .9)
            if w > .9: [Q.lichtspur([(lerp(nx + 30, vx - 40, max(0, u_ - .012 * j)), Y0) for j in range(9)][::-1], (255, 232, 160), 22, 1 - ss(.9, 1, u_)) for u_ in [((t - lange) * .55 + i / 3) % 1 for i in range(3)] if t - lange > u_ / .55 - .01]
            Q.word("FAST 6-MAL SO WEIT WIE NEPTUN", 560, 560, 110, lange + .15, None, "gold", .012, "pop", maxw=1080)
            if t > weit: bl = max(0, sn((t - weit) * 7.5)) ** 3; Q.halo(vx, Y0, 260, (255, 70, 50), .25 + .75 * bl); Q.halo(vx, Y0, 40, (255, 200, 190), .4 + .6 * bl); Q.p("fragezeichen", vx, Y0 - 205, .40, flie - .1, None, rot=8 * sn(t * 4), sh=.3); Q.tag("24 Stunden", vx - 10, Y0 - 82, 40, "rot", weit + .1); Q.label("echter Massstab", 620, 1010, 34, (190, 200, 240), uhrw + .3)
        if t > F4 - .1:      # Oxi am Dosentelefon, die Schnecke bringt das Hallo
            e = t - F4; Q = P.teil(F4, None, "rechts", None)
            if Q:
                yk = lambda x: 800 + 120 * sn(pi * cl((x - 440) / 1300)) - 230 * cl((x - 440) / 1300) + 2.5 * sn(t * 34 + x * .02); schnur(Q, [(x, yk(x)) for x in range(440, 1720, 32)], th=8); Q.halo(1400, yk(1400) - 40, 90, (255, 70, 50), max(0, sn(t * 6)) ** 4)
                sx = 760 + 34 * e; wi = math.degrees(math.atan2(yk(sx + 40) - yk(sx - 40), 80)); Q.p("schnecke", sx, yk(sx) - 116, .52, None, rot=wi, sh=.25)
                Q.tag("Hallo?", sx - 50, yk(sx) - 305, 52, "orange", h1 + .35, h2 + .1, -4); Q.tag("Hallo?!", sx - 50, yk(sx) - 305, 60, "rot", h2 + .35, None, 4)
                Q.p("clock", 1290, 585, .60, F4 + .5, None, frame=int(t * 34) % 48, rot=3 * sn(t * 9), sh=.35); Q.label("noch 4 Stunden …", 1290, 372, 46, (225, 232, 255), dau - .1)
        oxi()
        if t > F4 - .02: P.p("dosentelefon", 378 + 5 * sn(t * 30) * (h1 < t < dau), 812, .62, F4 + .42, None, rot=-3 + 2 * sn(t * 5), sh=.4)

    # ================================================= 1 Tag, Voyager 1
    V0 = VO("Stunden") + .50; V1 = VO[1] - .12; V2 = VO[2] - .12; V3 = VO("Am") - .10; V4 = VO[3] - .12; ganz, lge = VO("ganzer"), VO("Lichtgeschwindigkeit"); blinkt, voy, fern, mensch, geb = VO("blinkt"), VO("Voyager"), VO("fernste"), VO("Menschen"), VO("gebaut"); st77, start = VO("1977"), VO("startete"); t18, nov, t26, erst, ltag, entf = VO("18"), VO("November"), VO("2026"), VO("ersten"), VO("Lichttag"), VO("entfernt"); j49, jah9, du, tag1, gesch = VO("49"), VO("Jahre"), VO("Du"), VO("Tag", 2), VO("geschafft")
    def voyager(P, t, oxi):
        P.kapitel(VO.a + .22, "1 TAG", V0 - VO.a - .45, "24 Stunden unterwegs")
        Q = P.teil(V0, V1, "zoom", "zoom")
        if Q:      # 24-Stunden-Ring um die Erde
            k = ss(V0 - .1, lge + .25, t); cx, cy, R = 330, 725, 300; Q.halo(cx, cy, 640, (80, 140, 255), .4); Q.planet("earth", cx, cy, 190, lon=-10 - 360 * k, lat=14, sun=(10 + 0 * k, 12), glow=(110, 170, 255))
            for i in range(24):
                b = -pi / 2 + 2 * pi * i / 24; an = k * 24 >= i + .5; p = lambda r: (cx + r * cs(b), cy + r * sn(b)); leuchten(Q, [[p(R - (24 if i % 6 else 40)), p(R + 14)]], (255, 206, 110) if an else (92, 96, 170), 11 if i % 6 == 0 else 7, 1. if an else .7)
            n = max(2, int(70 * k)); leuchten(Q, [[(cx + (R + 36) * cs(-pi / 2 + 2 * pi * k * i / n), cy + (R + 36) * sn(-pi / 2 + 2 * pi * k * i / n)) for i in range(n + 1)]], (255, 190, 90), 12, .95); b = -pi / 2 + 2 * pi * k; photon(Q, cx + (R + 36) * cs(b), cy + (R + 36) * sn(b), 34)
            Q.count(zahl(25.9 * k), 1080, 560, 280, V0 + .05, None, "gold", maxw=640); Q.word("MILLIARDEN KILOMETER", 1080, 740, 100, ganz + .1, None, "cream", .012, "pop", maxw=720); Q.tag("in 1 Tag mit Lichtgeschwindigkeit", 1080, 870, 40, "orange", lge - .1)
        Q = P.teil(V1, V2, "weich", "rechts")
        if Q:      # im Dunkeln blinkt etwas, der Scheinwerfer findet Voyager 1
            li = ss(voy - .12, voy + .10, t); g = t - V1; s = .62 + .055 * g + .10 * eout((t - fern) / 3) * (t > fern); x, y = 690 - 10 * g, 720 + 8 * sn(t * 1.3); such = 1 - ss(voy - .55, voy - .05, t); bx, by = x + 330 * sn(t * 2.6) * such, y - 170 * cs(t * 1.9) * such; P.extrem("dunkel", .55 * (1 - li))
            kegel(Q, -60, 880, bx, by, 340 * lerp(.55, 1, li), .34 * lerp(1.3, .8, li)); Q.halo(x, y, 720, (130, 170, 255), .42 * li); sprite(Q, "voyager_gross", x, y, s, -4 + 1.2 * g, lerp(.035, 1., li)); bl = max(0, sn((t - blinkt + .1) * 6.6)) ** 4 if t > V1 + .1 else 0; Q.halo(x - 23 * s, y - 208 * s, 190, (255, 60, 44), bl); Q.halo(x - 23 * s, y - 208 * s, 42, (255, 220, 210), bl)
            Q.word("VOYAGER 1", 690, 400, 200, voy - .05, mensch - .45, "gold", .03, "pop", maxw=1100); Q.burst(x, y, voy + .02, 40, "spark", 760, .9, 5)
            if t > mensch - .35: gx, gy = 1250, 950; q = eout((t - mensch + .3) / .4); leuchten(Q, [[(x + 45 * s, y + 90 * s), (lerp(x + 45 * s, gx - 90, q), lerp(y + 90 * s, gy, q))]], (255, 206, 110), 6, .8); Q.halo(gx, gy, 330, (255, 190, 80), .6); Q.strahlen(gx, gy, 300, (255, 210, 120), 12, .35); Q.p("goldplatte", gx, gy, .36, mensch - .2, None, sh=.4); Q.tag("Grüsse von der Erde", gx - 30, gy + 190, 42, "gold", geb - .3)
        Q = P.teil(V2, V3, "links", "oben")
        if Q:      # Start 1977, am Morgen in Florida
            e = max(0, t - start); schleier(P, (92, 164, 236), .80 * ss(V2 - .25, V2 + .1, t) * (1 - ss(V3 - .25, V3, t))); y = 1175 - 110 * e - 215 * e * e; Q.wolken(50, 420, 720, 6, .55, 1., 4); r = np.random.default_rng(5); sp = prop("wolke")["spr"][0]
            Q.halo(840, y + 40, 520, (255, 180, 80), .55); Q.p("titanrakete", 840 + 2 * sn(t * 60), y, .78, None, anchor="foot", sh=.2)
            for i in range(26):      # Rauch
                a0 = start + .065 * i; u = (t - a0) / 1.9
                if 0 < u < 1: yy = min(1180, 1160 - 110 * max(0, a0 - start) - 215 * max(0, a0 - start) ** 2); X, Y, z = Q.xy(840 + r.uniform(-1, 1) * (70 + 460 * eout(u, 2)), yy + r.uniform(0, 80)); blit(P.img, sp, X, Y, r.uniform(.5, .9) * (.5 + 1.1 * u), 0, .85 * (1 - u) ** .7)
                else: r.uniform(), r.uniform(), r.uniform()
            for i in range(13): X, Y, z = Q.xy(-480 + i * 170, 1195 + 20 * sn(i * 2)); blit(P.img, sp, X, Y, 1.0, 0, .95)
            Q.word("1977", 190, 640, 380, st77 - .10, None, "gold", .05, "pop", maxw=900); Q.tag("Start von Voyager 1", 190, 850, 48, "blau", st77 + .5)
        Q = P.teil(V3, V4, "rechts", "links")
        if Q:      # Kalender und Lichttag
            kx, ky = -170, 725; jr = 1977 + 49 * ss(V3 - .1, t26 - .1, t)
            for i in range(11):
                e = t - (V3 - .15 + i * .085)
                if 0 < e < .9: Q.p("kalenderblatt_leer", kx + 700 * e, ky - 420 * e + 760 * e * e, .55, None, rot=170 * e * (-1) ** i, a=1 - ss(.6, .9, e), phase=i * .2, sh=.2)
            Q.p("abreisskalender_tag", kx, ky, .84, None, sh=.4); Q.count("18" if t > t18 - .06 else str(1 + int(t * 30) % 28), kx, ky + 50, 250, V3, None, "rot", maxw=360); Q.tag(f"November {int(jr)}", kx, ky + 300, 44, "blau", V3 + .05)
            xe, xv, y = 230, 1255, 740; q = ss(erst - .6, ltag + .15, t); x = lerp(xe + 90, xv - 150, q); Q.halo(xe, y, 220, (90, 160, 255), .7); Q.planet("earth", xe, y, 92, lon=t * 14, lat=16, sun=(-36, 20)); Q.halo(xv, y - 20, 330, (150, 170, 255), .4 + .5 * ss(ltag, ltag + .3, t)); sprite(Q, "voyager_gross", xv, y - 48 + 8 * sn(t * 1.7), .36, 4)
            [welle(Q, xv - 60, y - 60, 180, 90 + 420 * u_, 2, 26, 22, (120, 200, 255), 8, .75 * (1 - u_) * (t < erst - .3)) for u_ in [((t - V3) * .8 + i / 3) % 1 for i in range(3)]]
            leuchten(Q, [[(xe + 95, y), (xv - 150, y)]] + [[(lerp(xe + 90, xv - 150, i / 24), y - (22 if i % 6 == 0 else 12)), (lerp(xe + 90, xv - 150, i / 24), y + (22 if i % 6 == 0 else 12))] for i in range(25)], (104, 110, 190), 5, .8); Q.lichtspur([(lerp(xe + 90, x, i / 9), y) for i in range(10)], (255, 206, 110), 26, 1.) if t > erst - .6 else None; photon(Q, x, y - 4 - (34 * abs(sn(t * 5.5)) if t < erst - .6 else 0), 40, "happy" if q < 1 else "love")
            [Q.label(tx, lerp(xe + 90, xv - 150, i / 24), y + 62, 32, (214, 222, 255), nov + .1 + i * .02) for i, tx in ((6, "6 h"), (12, "12 h"), (18, "18 h"), (24, "24 h"))]
            Q.word("1 LICHTTAG", 780, 480, 210, ltag - .10, None, "gold", .025, "pop", maxw=950); Q.burst(xv - 140, y, ltag + .15, 54, "confetti", 760, 1.5, 6, g=260); Q.tag("zum ersten Mal!", 780, 930, 60, "rot", erst - .1, None, -3)
        Q = P.teil(V4, None, "rechts", None)
        if Q:      # 49 Jahrbuecher gegen ein Kalenderblatt
            k = eout((t - j49 + .1) / (jah9 + .35 - j49), 1.5) if t > j49 - .1 else 0; n = int(49 * k + .02); wk = 1.1 * sn(t * 2.2); Q.halo(150, 760, 640, (255, 150, 80), .30); turm(Q, 150 + wk, 1172, .55, k); Q.count(str(n), 545, 560, 330, j49 - .1, None, "cream", maxw=420); Q.word("JAHRE", 545, 760, 130, jah9 - .1, None, "cream", .02, "pop"); Q.label("49 Jahrbücher", 545, 880, 38, (220, 228, 255), jah9 + .2)
            if t > du - .1: Q.halo(1180, 640, 460, (255, 200, 90), .55); Q.strahlen(1180, 640, 420, (255, 214, 120), 14, .4); Q.p("kalenderblatt_leer", 1180, 630, 1.25, du - .05, None, inn="drop", sh=.4); Q.word("1 TAG", 1180, 640, 160, tag1 - .12, None, "rot", .03, "pop", maxw=330); Q.burst(1180, 640, gesch, 50, "confetti", 760, 1.3, 9, g=300)
        oxi()

    # ================================================= Tempo, Lichttag, Strom, Neuland
    L1 = LT("Damit") - .12; L2 = LT[1] - .12; L3 = LT("Wer") - .12; L4 = LT[2] - .12; L5 = LT[3] - .12; L6 = LT[4] - .30; nicht, lang, s17, km, sek = LT("nicht"), LT("langsam"), LT("17"), LT("Kilometer"), LT("Sekunde"); s13, zh, ge = LT("13"), LT("Zürich"), LT("Genf"); sig, tg, uns = LT("Funksignal"), LT("Tag"), LT("uns"); sagt, wart, zwei, tage, antw2 = LT("sagt"), LT("wartet"), LT("2"), LT("Tage"), LT("Antwort"); strom, jedes, jhr, knapp, irg, verst, immer = LT("Strom"), LT("jedes"), LT("Jahr"), LT("knapper"), LT("Irgendwann"), LT("verstummt"), LT("immer"); doch, geg, keine, sonde, err = LT("Doch"), LT("Gegend"), LT("keine"), LT("Sonde"), LT("erreicht"); wink = LT("Wink")
    STF = 1
    MX, MY, MS = 450, 765, .84; ZH, GE = chort(8.54, 47.38, MX, MY, MS), chort(6.15, 46.21, MX, MY, MS); f0, f1 = s13 - .1, ge + .12
    def lichttag(P, t, oxi):
        Q = P.teil(LT.a, L1, None, "links")
        if Q:      # Voyager rast, das Flugzeug faellt zurueck
            Q.wind(330, 1150, 20, 5200, .55, (255, 226, 190), -1); [Q.lichtspur([(300 - 90 * j - 40 * i, 620 + 60 * i) for j in range(7)][::-1], (120, 180, 255), 14, .5) for i in range(4)]
            ru = 5 * sn(t * 47); Q.halo(540, 760, 700, (110, 150, 255), .45); sprite(Q, "voyager_gross", 540 + ru, 780 + 10 * sn(t * 2), .74, 7 + sn(t * 3))
            u = (t - LT.a - .25) / (lang - LT.a + .35)
            if 0 < u < 1.05: xx = lerp(900, 1050, ss(0, .45, u)) - 2300 * ein(cl((u - .45) / .55), 1.8); Q.p("flugzeug", xx, 1010, .62, LT.a + .25, None, rot=-2, sh=.3); Q.tag("900 km/h", xx + 20, 900, 40, "blau", LT.a + .4)
            v = 17 * ss(s17 - .55, s17 + .25, t); Q.count(str(int(v + .02)), 1150, 440, 300, s17 - .5, None, "gold", maxw=420); Q.word("KM PRO SEKUNDE", 1150, 610, 92, km - .1, None, "cream", .012, "pop", maxw=640); Q.tag("rund 61'000 km/h", 1180, 730, 48, "orange", sek - .1)
        Q = P.teil(L1, L2, "unten", "links")
        if Q:      # Zuerich - Genf in 13 Sekunden
            schleier(P, (54, 140, 226), .55 * ss(L1 - .28, L1 + .1, t) * (1 - ss(L2 - .3, L2, t))); Q.wolken(70, 420, 1100, 6, .45, 1., 9); Q.halo(MX, MY + 40, 980, (150, 210, 255), .3); Q.p("schweiz_relief", MX, MY, MS, None, sh=.5); q = cl((t - f0) / (f1 - f0)); bg = lambda u: (lerp(ZH[0], GE[0], u), lerp(ZH[1] - 60, GE[1] - 60, u) - 190 * 4 * u * (1 - u))
            Q.p("grossmuenster", ZH[0] + 74, ZH[1] + 16, .22, L1 + .15, None, anchor="foot", inn="drop", sh=.3); Q.p("springbrunnen", GE[0] + 26, GE[1] + 8, .34, L1 + .3, None, anchor="foot", sh=.3)
            for (x, y), tx, a0, dx in ((ZH, "Zürich", zh, 40), (GE, "Genf", ge, -20)): Q.p("pin", x, y, 95 / prop("pin")["spr"][0].h, L1 + .35, None, anchor="foot", inn="drop"); Q.tag(tx, x + dx, y + 66, 48 + 8 * math.exp(-max(0, t - a0) * 5) * (t > a0), "orange", L1 + .5)
            leuchten(Q, [[bg(i / 40) for i in range(41)]], (255, 255, 255), 4, .35); q > 0 and Q.lichtspur([bg(q * i / 24) for i in range(25)], (255, 190, 90), 24, 1.); x, y = bg(q); Q.halo(x, y - 20, 170, (255, 200, 120), .7); sprite(Q, "voyager_gross", x, y - 24, .24, -10 + 16 * q, flip=True)
            Q.p("stoppuhr", 1310, 670, .46, L1 + .2, None, sh=.35, frame=int(13 * q) * STF); Q.count(f"{int(13 * q + .02)} s", 1200, 440, 230, f0 - .1, None, "gold", maxw=480); Q.burst(GE[0], GE[1] - 60, f1, 34, "spark", 420, .8, 5)
        Q = P.teil(L2, L3, "rechts", "oben")
        if Q:      # das Signal braucht einen Tag
            a, b = (1180, 520), (40, 850); q = ss(sig - .25, uns + .05, t); wi = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); x, y = lerp(a[0], b[0], q), lerp(a[1], b[1], q); tn = .5 + .5 * cs(2 * pi * q); schleier(Q, (90, 150, 230), .20 * tn * ss(L2 - .2, L2 + .2, t) * (1 - ss(L3 - .3, L3, t)))
            Q.p("boden_wiese", -110, 1130, 1.15, sh=.3); Q.p("radioteleskop", -110, 1095, .92, None, anchor="foot", sh=.3); sprite(Q, "voyager_gross", 1270, 480, .50, 4); leuchten(Q, [[a, b]], (104, 110, 190), 5, .7); Q.lichtspur([(lerp(a[0], x, i / 9), lerp(a[1], y, i / 9)) for i in range(10)], (120, 220, 255), 14, .8); welle(Q, x + 60, y - 18, wi, 20, 5, 30, 40, (150, 235, 255), 11); Q.halo(x, y, 170, (120, 220, 255), .7)
            sprite(Q, "clock", 640, 1000, .50, 0, frame=int(q * 3 * 47) % 48); Q.count(f"{int(24 * q + .02)} h", 560, 440, 250, sig - .3, None, "gold", maxw=600); Q.tag("Montag", 1270, 740, 50, "blau", L2 + .25); Q.tag("Dienstag", 260, 1010, 50, "orange", uns - .15); Q.burst(b[0] - 60, b[1] - 40, uns + .05, 30, "spark", 420, .8, 4)
        Q = P.teil(L3, L4, "rechts", "links")
        if Q:      # Chat mit Voyager
            schleier(P, (10, 110, 124), .45 * ss(L3 - .28, L3 + .1, t) * (1 - ss(L4 - .3, L4, t))); tx, ty = 980, 745; X, Y, z = Q.xy(tx, ty); S_ = telefon(); blit(P.img, S_.shadow(), X + 18, Y + 30, .5 * 4 * z, 3, .45); blit(P.img, S_, X, Y, .5 * z, 0, 1.); sprite(Q, "voyager_gross", tx - 231, ty - 328, .055, 0)
            nachricht(Q, "Hallo Voyager!\nAlles gut bei dir?", "Montag, 8:00", tx + 268, ty - 120, sagt - .35)
            if sagt + .3 < t < antw2 - .1: [Q.halo(tx - 220 + 34 * i, ty + 90 - 10 * max(0, sn(t * 8 - i * .8)), 26, (90, 90, 170), .0) for i in range(3)]; [cv2.circle(P.img, (int(X + (-220 + 34 * i) * z), int(Y + (90 - 14 * max(0, sn(t * 9 - i * .9))) * z)), int(11 * z), (176, 140, 120), -1, cv2.LINE_AA) for i in range(3)]
            nachricht(Q, "Ja, alles gut!", "Mittwoch, 8:00", tx - 268, ty + 110, antw2 - .1, False); Q.burst(tx - 60, ty + 290, antw2, 18, "heart", 420, 1.1, 5, size=.7)
            Q.figur("forscherin_wave" if t < wart else "forscherin_cheer" if t > antw2 - .05 else "forscherin_think", 420, 1130, .80, None, boden="platform"); q = ss(wart - .1, antw2 - .1, t); Q.word("2 TAGE", 260, 470, 200, zwei - .1, None, "gold", .03, "pop", maxw=720); Q.tag(["Montag", "Dienstag", "Mittwoch"][min(2, int(q * 2.05))], 260, 640, 60, ["blau", "lila", "gruen"][min(2, int(q * 2.05))], L3 + .25)
        Q = P.teil(L4, L5, "weich", "weich")
        if Q:      # der Strom geht aus: stiller Moment
            aus = [jedes, jhr, knapp, irg + .15, verst + .05]; n = sum(t < a for a in aus); tot = ss(verst - .05, verst + .55, t); x, y, s = 700, 740 + 9 * sn(t * .9), .98; hell = lerp(.45 + .11 * n, .16, tot); Q.halo(x, y, 800, (90, 130, 230), .36 * (1 - tot)); sprite(Q, "voyager_gross", x, y, s, 2 * sn(t * .5), hell, frame=0)
            for i, (dx, dy, c) in enumerate(((510, 18, (110, 220, 255)), (-449, 269, (255, 150, 70)), (396, -437, (255, 170, 80)), (17, 74, (255, 214, 120)), (-23, -208, (255, 70, 54)))):
                a = 1 - ss(aus[i], aus[i] + .22, t); fl = 1. if t < aus[i] - .4 else .45 + .55 * (sn(t * 46) > 0); w = math.radians(2 * sn(t * .5)); px, py = x + s * (dx * cs(w) - dy * sn(w)), y + s * (dx * sn(w) + dy * cs(w)); Q.halo(px, py, 150, c, a * fl); Q.halo(px, py, 46, (255, 255, 245), a * fl)
            sg = (1 - tot) * (.45 + .11 * n); sg > .03 and welle(Q, x - 30, y - 190, -112, 150 + 70 * ((t * .8) % 1), 3, 70, 26, (130, 220, 255), 8, sg)
            X, Y, z = Q.xy(-170, 780); im = P.img      # Batterie mit fuenf Feldern
            rr = lambda a, b, c, d_, f: cv2.rectangle(im, (int(X + a * z), int(Y + b * z)), (int(X + c * z), int(Y + d_ * z)), f, -1, cv2.LINE_AA)
            rr(-96, -262, 96, 262, (208, 196, 190)); rr(-40, -298, 40, -262, (208, 196, 190)); rr(-80, -246, 80, 246, (44, 26, 24))
            for i in range(5): an = i < n; fl = 1 if not (i == n - 1 and t > aus[5 - n] - .4) else (sn(t * 46) > 0); c = ((90, 210, 90), (70, 200, 255), (50, 60, 240))[0 if n > 3 else 1 if n > 1 else 2]; rr(-68, 234 - 94 * i - 84, 68, 234 - 94 * i, c if an and fl else (66, 44, 42))
            n and Q.halo(-170, 780, 330, ((90, 220, 100), (255, 200, 70), (255, 60, 50))[0 if n > 3 else 1 if n > 1 else 2], .4); Q.tag("jedes Jahr 4 Watt weniger", -85, 1105, 44, "dunkel", jedes - .05, verst - .3)
        if L5 - .4 < t < L6 + .2:
            Q = P.teil(L5, L6, "rechts", "links")
            if Q:      # alle Sonden im Massstab, danach Neuland
                y = 800; X_ = lambda au: -350 + au * 5.72; gr = X_(173) + 88; k = ss(geg - .4, geg + .3, t); Q.nebel("nebel_rosa", 1130, 720, 560, .55 * k); Q.halo(1150, 760, 700, (150, 90, 255), .5 * k); leuchten(Q, [[(X_(0), y), (gr, y)]], (120, 130, 210), 6, .9); leuchten(Q, [[(xx, y), (xx + 20, y)] for xx in np.arange(gr + 30, 1500, 44)], (200, 150, 255), 6, .8 * k); k > .02 and leuchten(Q, [[(gr, y - 330 * k), (gr, y + 230 * k)]], (255, 190, 90), 10, k)
                Q.halo(X_(0), y, 130, (255, 210, 110), 1.); Q.planet("sun", X_(0), y, 26, lon=t * 9); r = np.random.default_rng(8)
                for i, (nm, au, dy) in enumerate((("New Horizons", 66, -1), ("Pioneer 11", 121, -1), ("Pioneer 10", 143, 1), ("Voyager 2", 146, -1), ("Voyager 1", 173, 1))):
                    xx = X_(au); a0 = doch + .05 + i * .13; Q.halo(xx, y, 60, (120, 200, 255), .9 * ss(a0, a0 + .2, t)); hh = (70, 150, 90, 70, 180)[i]; leuchten(Q, [[(xx, y + dy * 10), (xx, y + dy * hh)]], (120, 170, 255), 4, .7 * ss(a0, a0 + .2, t)); Q.tag(nm, xx, y + dy * (hh + 34), 36, "blau" if au < 173 else "orange", a0)
                sprite(Q, "voyager_gross", X_(173) - 6, y - 60, .13, 5); [Q.p("fragezeichen", xx, yy + 14 * sn(t * 2 + i), .30, keine - .2 + i * .22, None, rot=12 * sn(t * 2 + i * 2), sh=.25, a=.95) for i, (xx, yy) in enumerate(((860, 990), (1435, 690), (985, 1095)))]
                Q.word("NEULAND", 1100, 430, 200, geg - .05, None, "gold", .03, "pop", maxw=760); Q.tag("Hier war noch nie eine Sonde", 1090, 575, 40, "lila", keine - .1)
        if t > L6 - .1:      # Tschuess, Voyager
            e = t - L6; k = ein(cl(e / (wink + .85 - L6)), 2.2); x, y, s = lerp(960, 1290, k), lerp(730, 480, k), lerp(1.12, .02, k) * back((e + .12) / .4, 1.2); P.halo(x, y, 700 * s + 60, (130, 170, 255), .5); sprite(P, "voyager_winkt", x, y, s, 3 * sn(t * 3)); P.halo(x - 16 * s, y - 145 * s, 110 * s + 24, (255, 70, 54), max(0, sn(t * 7)) ** 5)
            for i in range(14): b = i * .4488 + .2; r0 = 330 + 900 * ((t * 1.3 + i * .31) % 1); P.lichtspur([(1000 + (r0 - 26 * j) * cs(b) * 1.4, 640 + (r0 - 26 * j) * sn(b)) for j in range(6)], (190, 215, 255), 7, .5)
        oxi()

    def uhr(t):
        if t < VO.a + .1: return "4 h 10 min"
        a, b = VO.a + .1, VO("24")
        if t < b: m = 250 + 1190 * ss(a, b, t); return f"{int(m // 60)} h {int(m % 60):02d} min"
        a = wink + .5
        return "24 h" if t < a else f"{2 + int(28 * ((t - a) / (T - a)) ** 1.5)} Tage"
    vk = (WX(wa) - 175, 802, .19)
    plan = [(0, "links", "side", "happy", dict(zu=(600, 700))), (FU("Voyager") + .2, None, "up", "wow", dict(zu=(700, 600))), (vorb - .1, None, "wave", "joy", dict(zu=(900, 600))), (jahr, None, "shock", "wow", dict(zu=(400, 700))),
            (F1 - .40, (-640, 802, .19), None, None), (F1 + .05, vk, "fly", "happy", dict(zu=(900, 660))), (vier - .1, None, "point", "wow", dict(zu=(900, 500))), (vorm, None, "up", "joy", dict(zu=(1085, 800))),
            (F2 - .30, (540, 1700, .34), None, None), (F2 + .15, (540, 1168, .30), "pointL", "happy", dict(zu=(0, 780))), (d1 - .1, None, "side", "think", dict(zu=(1100, 700))), (acht + .1, None, "shrug", "wow", dict(zu=(540, 450))), (arb, None, "think", "meh", dict(zu=(300, 600))), (einz, None, "shrug", "sad", dict(zu=(540, 500))),
            (F3 - .1, (1010, 1130, .24), "side", "happy", dict(zu=(1400, 760))), (aber - .1, (-20, 1130, .24), "point", "happy", dict(zu=(900, 760))), (lange, None, "sad", "wow", dict(zu=(620, 600))), (weit - .1, None, "up", "think", dict(zu=(1270, 760))), (flie, None, "shock", "wow", dict(zu=(1270, 740))),
            (F4 - .08, "gross_links", "talk", "joy", dict(zu=(700, 780), huepf=True)), (h2 - .1, None, "talk", "sad", dict(zu=(700, 780), huepf=True)), (dau - .1, None, "shrug", "sad", dict(zu=(1200, 600))),
            (VO.a + .05, "links", "fly", "happy", dict(zu=(700, 640))), (VO("24"), None, "up", "wow", dict(zu=(540, 640))), (V0 + .1, (1300, 1165, .24), "side", "wow", dict(zu=(330, 740))), (lge, None, "thumbs", "joy", dict(zu=(900, 560))),
            (V1 - .05, "links", "side", "think", dict(zu=(700, 700))), (blinkt, None, "point", "wow", dict(zu=(690, 600))), (voy, None, "shock", "joy", dict(zu=(690, 700))), (fern, None, "wave", "joy", dict(zu=(690, 700))), (mensch + .1, None, "point", "love", dict(zu=(1270, 850))),
            (V2 - .05, (1300, 1150, .33), "up", "wow", dict(zu=(840, 500))), (st77 + .3, None, "salute", "joy", dict(zu=(840, 300))), (V3 + .05, (1300, 1165, .28), "pointL", "happy", dict(zu=(-100, 700))), (erst - .5, None, "side", "happy", dict(zu=(700, 740))), (ltag, None, "up", "joy", dict(zu=(1100, 600), huepf=True)),
            (V4 + .02, (860, 1165, .33), "shock", "wow", dict(zu=(150, 800))), (du, None, "hips", "happy", dict(zu=(1180, 700))), (gesch - .1, None, "thumbs", "joy", dict(zu=(1180, 700), huepf=True)),
            (LT.a + .02, "links", "side", "happy", dict(zu=(640, 700))), (lang, None, "wave", "joy", dict(zu=(-300, 1000))), (s17, None, "shock", "wow", dict(zu=(1000, 450))), (L1 + .05, (1290, 1160, .33), "pointL", "happy", dict(zu=(600, 700))), (s13, None, "side", "wow", dict(zu=(700, 600))), (ge, None, "thumbs", "joy", dict(zu=(400, 800))),
            (L2 + .05, (1260, 1172, .28), "up", "happy", dict(zu=(1200, 500))), (tg, None, "think", "think", dict(zu=(500, 700))), (L3 + .02, (-150, 1160, .38), "wave", "happy", dict(zu=(900, 700))), (wart, None, "think", "think", dict(zu=(900, 760))), (zwei, None, "sad", "meh", dict(zu=(500, 700))), (antw2, None, "up", "joy", dict(zu=(900, 760))),
            (L4 + .05, (1290, 1160, .30), "side", "think", dict(zu=(700, 740))), (knapp, None, "sad", "sad", dict(zu=(700, 740))), (verst, None, "hold", "sad", dict(zu=(700, 760))),
            (L5 + .05, (170, 1168, .24), "fly", "happy", dict(zu=(1100, 760))), (geg - .1, (1180, 1010, .30), "fly", "wow", dict(zu=(1300, 760))), (keine, None, "point", "joy", dict(zu=(1400, 700))),
            (L6 + .02, "gross_links", "wave", "joy", dict(zu=(1000, 600), huepf=True)), (wink - .05, None, "wave", "joy", dict(zu=(1150, 560), huepf=True)), (T - .55, "links", "side", "happy", dict(zu=(700, 640)))]
    O = oxi_plan(V, plan, start="da"); np_ = []
    for p in O["pos"]:      # der Funkwelle genau folgen, Spruenge ausserhalb ohne Fahrt
        p = (p[0], p[1], .002) if len(p) > 2 and p[1][0] < -600 else p; np_.append(p)
        if tuple(p[1]) == vk: np_.append((wa + .25, (WX(wb) - 175, 802, .19), wb - wa - .2))
    O["pos"] = np_
    for L in VO.c["lines"]:      # Untertitel nicht nach «18.» trennen
        w = L["words"]; j = next((i for i, x in enumerate(w) if x[0] == "18."), None)
        if j is not None: w[j:j + 2] = [["18. November", w[j][1], w[j + 1][2]]]
    return dict(
        mood="mysterious", counter=None, uhr=uhr, theme=dict(funk="cold", voyager="deep", lichttag="space"), trans=dict(voyager="zoom", lichttag="left"), scenes=dict(funk=funk, voyager=voyager, lichttag=lichttag), kapsel=[(0, T + 1)],
        cam=[(0, (0, 0, 1.0)), (.3, (0, 0, 1.03), 4.6), (F1 - .1, (0, 0, 1.), .3), (F2 + .2, (0, 0, 1.02), 5), (F3 - .1, (0, 0, 1.), .3), (V1 + .2, (0, 0, 1.03), 5), (V2 - .1, (0, 0, 1.), .3), (V3 + .3, (0, 0, 1.02), 6), (V4 - .1, (0, 0, 1.), .3), (L4 + .2, (0, 0, 1.05), 4.6), (L5 - .1, (0, 0, 1.), .3)],
        shake=[(wb - .1, 7), (d2, 8), (voy, 13), (gesch, 9), (ltag + .1, 9), (f1, 8), (geg, 8)], rumble=[(start - .1, V3, 5), (s17 - .4, L1, 2.5)], blur=[(-.1, .35)], flash=[(vorb - .05, .30), (voy, .40), (ltag + .12, .25), (f1, .22)],
        warp=[(.05, .5), (F3 - .2, .4), (VO.a - .1, max(1.2, V0 - VO.a)), (LT.a, max(1.2, L1 - LT.a)), (geg - .1, 1.2), (L6, max(1.2, T - L6)), (T - .3, .5)],
        oxi=O, sfx=ton("lichtreise-k3", ohne=[verst + .05, immer], dazu=[(.10, "whoosh", .35), (wb - .1, "ding", .42), (d1, "ding", .28), (voy - .02, "impact", .42), (blinkt, "ding", .16), (start, "rumble", .40, 2.4), (ltag + .1, "sparkle", .4), (f0, "whoosh", .4), (antw2 - .08, "pop", .42), (geg - .05, "impact", .36), (L6, "whoosh", .4)]))
