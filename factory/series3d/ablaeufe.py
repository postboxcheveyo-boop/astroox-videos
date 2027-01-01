"""Ablaeufe: alles, was in jeder Regie gleich ist, als EIN Aufruf (spart rund die Haelfte des Szenen-Codes).
In der Szenen-Datei:  import bausteine, ablaeufe;  from ablaeufe import worte, oxi_plan, ton
Bilder, Farben und Pointen bleiben in jedem Video eigen. Beispiel mit allen Teilen: python3 ablaeufe.py demo  (Bild: scenes/katalog_ablaeufe.jpg)

  worte(V)      Z = worte(V); h = Z["hook"]; h("Motor") = Zeit des Wortes, h("Motor", 2) = zweites Vorkommen, h[1] = Anfang von Zeile 1, h.a / h.z = Szenenanfang / -ende
  oxi_plan(V)   Oxis ganze Regie aus einer kurzen Liste (Posen, Plaetze, Blick, Gesicht, Huepfer)
  ton(name)     Geraeusche, automatisch aus dem Bild abgeleitet (python3 ablaeufe.py ton <name>)
  P.teil        Bild-Abschnitt: faehrt als Ganzes hinein und hinaus
  P.anzeige     laufende Anzeige oben (Temperatur, Tiefe, Zeit ...) mit Stufen       -> Extremtest
  P.extrem      die Umgebung wird immer schlimmer: kaelte, hitze, druck, dunkel, sturm -> Extremtest
  P.steckbrief  Globus dreht sich zum Ort, Stecknadel, Jahr                            -> wahre Geschichte
  P.spur        falsche Spur mit Stempel FALSCH oder STIMMT                            -> wahre Geschichte
  P.pfeil, P.wind, P.wolken, P.silhouette, ort(...)                                    -> ueberall
"""
import os, sys, json, math, re, numpy as np, cv2
import stage3d as S, bausteine
from stage3d import Pen, Spr, blit, prop, ss, cl, lerp, back, eout, ein, W, H
from bausteine import add, _tafel
sn, cs, pi = math.sin, math.cos, math.pi
HIER = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ Zeiten
class _Szene:
    def __init__(s, c): s.c, s.a, s.z, s.d = c, c["start"], c["end"], c["end"] - c["start"]
    def __getitem__(s, i): return s.c["lines"][i]["t0"]
    def ende(s, i=-1): return s.c["lines"][i]["t1"]
    def __call__(s, wort, n=None):
        q = re.sub(r"[^\w'äöüÄÖÜß]", "", str(wort)).lower(); s._warnen(wort, q, n); n = n or 1
        for L in s.c["lines"]:
            for x in L["words"]:
                if re.sub(r"[^\w'äöüÄÖÜß]", "", x[0]).lower().startswith(q):
                    n -= 1
                    if n == 0: return L["t0"] + x[1]
        raise KeyError(f"Wort «{wort}» nicht in Szene «{s.c['key']}»: " + " ".join(x[0] for L in s.c["lines"] for x in L["words"]))
_GEWARNT = set()
def _warnen(s, wort, q, n):
    """Sagt, wenn h("wie") auch «wiegst» trifft oder ein Wort mehrmals vorkommt. Aendert nichts am Treffer (immer noch Wortanfang, erstes Vorkommen)."""
    key = s.c["key"]; rein = lambda x: re.sub(r"[^\w'äöüÄÖÜß]", "", x).lower()
    if (key, q, n) in _GEWARNT: return
    _GEWARNT.add((key, q, n)); M = [(rein(x[0]), x[0], L["t0"] + x[1]) for L in s.c["lines"] for x in L["words"] if rein(x[0]).startswith(q)]; i = (n or 1) - 1
    if i >= len(M): return
    genau = [m for m in M if m[0] == q]; r = M[i]; alle = ", ".join(f"{k + 1}: «{m[1]}» {m[2]:.1f} s" for k, m in enumerate(M))
    if r[0] != q and (genau or (len(q) <= 3 and not q.isdigit())): print(f"ANSEHEN Wortsuche Szene «{key}»: h(\"{wort}\") nimmt «{r[1]}» bei {r[2]:.1f} s. Treffer: {alle}", flush=True)
    elif n is None and len(M) > 1: print(f"ANSEHEN Wortsuche Szene «{key}»: h(\"{wort}\") kommt {len(M)}-mal vor, genommen wird das erste. Nummer angeben: {alle}", flush=True)
_Szene._warnen = _warnen
def worte(V): return {c["key"]: _Szene(c) for c in V.scenes}

# ------------------------------------------------------------------ Oxi
PLATZ = dict(links=(150, 1165, .46), rechts=(930, 1165, .46), klein_links=(120, 1165, .37), klein_rechts=(960, 1165, .37), gross_links=(320, 1185, .82), gross_rechts=(760, 1185, .82), gross=(540, 1185, .90), mitte=(540, 1165, .56), oben_links=(170, 560, .42), oben_rechts=(910, 560, .42))
def oxi_plan(V, plan, hops=(), spins=(), props=(), start=None):
    """plan = [(zeit, platz, pose, gesicht[, extra]), ...]
    platz: Name aus PLATZ oder (x, y, groesse) oder None (bleibt); pose: down wave point pointL side sideL up talk hug shock sad think shrug thumbs fly salute hold hips;
    gesicht: happy joy wow talk think sad meh love oder None; extra: dict(zu=(x, y)) = schaut genau dorthin, sonst zur Bildmitte; huepf=True; weitere Werte (tilt, roll, legs, fl) gehen an die Figur.
    Bei seinen eigenen Saetzen kommt Oxi von selbst gross ins Bild, spricht und huepft; danach gilt wieder der letzte Platz. Zeile im Plan genau dort (+-0,4 s) = eigene Regie statt Automatik."""
    keys, pos, face, H_ = [], [], [], list(hops); plan = sorted([tuple(q) + ({},) * (5 - len(q)) for q in plan], key=lambda q: q[0]); ls = [(L["t0"], L["t1"]) for c in V.scenes for L in c["lines"] if L["speaker"] == "oxi"]; ev = []; letzt = "links"
    for t, pl, po, ge, ex in plan: ev.append((t, pl, po, ge, dict(ex), "ease"))
    for a, b in ls:
        if any(abs(q[0] - a) < .4 for q in plan): continue
        vor = [q for q in plan if q[0] <= a and q[1]]; L = vor[-1][1] if vor else "links"; x = (PLATZ[L] if isinstance(L, str) else L)[0]; ev.append((a - .28, "gross_links" if x < 540 else "gross_rechts", "talk", "joy", dict(huepf=True), "back"))
        if not any(b - .1 < q[0] < b + 1.2 for q in plan) and b + .5 < V.dur and L: ev.append((b + .12, L, None, None, {}, "ease"))
    ev.sort(key=lambda q: q[0]); cur = PLATZ["links"]; p0 = None
    for t, pl, po, ge, ex, art in ev:
        if pl is not None:
            neu = PLATZ[pl] if isinstance(pl, str) else tuple(pl)
            if not pos: pos.append((0, start or (-140 if neu[0] < 540 else 1220, 1330, neu[2])) if start != "da" else (0, neu)); start == "da" or pos.append((max(.001, t), neu, .9, "out"))
            else: pos.append((max(t, pos[-1][0] + .02), neu, .45, "back") if art == "back" else (max(t, pos[-1][0] + .02), neu, .5))
            cur = neu
        if po:
            ex = dict(ex); zu = ex.pop("zu", None) or (540, 640); huepf = ex.pop("huepf", False); kx, ky = cur[0], cur[1] - 620 * cur[2]; dx = cl((zu[0] - kx) / 420, -1, 1); dy = cl((ky - zu[1]) / 420, -1, 1)
            if po == "talk" and "yaw" not in ex and not ex.get("look"): dx *= .4; dy *= .3
            J = dict(yaw=round(16 * dx, 1), look=[round(22 * dx, 1), round(4 + 14 * dy, 1)]); J.update(ex); keys.append((max(0, t - .1) if art == "ease" else t + .12, po, J)); huepf and H_.append(t + .30 if art == "back" else t)
        if ge: face.append((max(0, t), ge))
    return dict(keys=keys, pos=pos, face=face, hops=sorted(H_), spins=list(spins), props=list(props))

# ------------------------------------------------------------------ Ton aus dem Bild
def ton(name, dazu=(), ohne=()):
    """liest scenes/<name>_ton.json; dazu = eigene Geraeusche [(zeit, art, lautstaerke)], ohne = Zeiten, bei denen das automatische weg soll"""
    f = f"{HIER}/scenes/{name.replace('-', '_')}_ton.json"; a = json.load(open(f)) if os.path.exists(f) else []
    return [tuple(q) for q in a if not any(abs(q[0] - o) < .12 for o in ohne) and not any(abs(q[0] - d[0]) < .10 for d in dazu)] + list(dazu)
def _ton_machen(name):
    st = S.Stage(name); st.ui = lambda *a: None; LOG = []; alt = {k: getattr(Pen, k) for k in ("word", "p", "burst", "stempel", "tag", "planet", "halo", "trail", "count", "eyes", "label", "extrem")}
    def merk(art, idx, g):
        def f(P, *a, **k): t0 = k.get("t0", a[idx] if len(a) > idx else None); t0 is not None and LOG.append((round(float(t0), 2), art, g, a[0] if a and isinstance(a[0], str) else "")); return None
        return f
    Pen.word = lambda P, txt, x, y, em, t0, t1=None, *a, **k: LOG.append((round(float(t0), 2), "zahl" if k.get("stag") == 0 else "wort", em, txt)); Pen.count = lambda P, val, x, y, em, t0, *a, **k: LOG.append((round(float(t0), 2), "zahl", em, "")); Pen.p = merk("ding", 4, 0); Pen.tag = merk("schild", 5, 0); Pen.stempel = merk("stempel", 3, 0)
    Pen.burst = lambda P, x, y, t0, n=26, kind="spark", *a, **k: LOG.append((round(float(t0), 2), "funken" if kind == "spark" else "glanz", n, kind))
    for k in ("planet", "halo", "trail", "eyes", "label", "extrem"): setattr(Pen, k, lambda P, *a, **k: None)
    st.draw_oxi = lambda *a, **k: None
    for t in np.arange(.05, st.dur - .05, .2): st.raw(float(t))
    for k, v in alt.items(): setattr(Pen, k, v)
    KL = dict(stempel=("impact", .46, 5), funken=("impact", .40, 4), glanz=("sparkle", .32, 3), zahl=("ding", .28, 3), wort=("hit", .30, 3), ding=("pop", .28, 2), schild=("pop", .22, 1)); C = {}
    for t, art, g, tx in LOG:
        if t < .02 or t > st.dur - .3 or any(abs(t - c["start"]) < .22 for c in st.V.scenes[1:]): continue
        a, v, w_ = KL[art]
        if art == "funken" and g < 30: a, v, w_ = "hit", .26, 3
        if art == "wort" and g > 170: v, w_ = .38, 4
        k = next((q for q in C if abs(q - t) < .14), t)
        if k not in C or C[k][2] < w_: C[k] = (a, v, w_)
    O = [];
    for t in sorted(C):       # hoechstens alle 0,28 s ein Geraeusch, das wichtigere gewinnt; nie dreimal dasselbe hintereinander
        a, v, w_ = C[t]
        if O and t - O[-1][0] < .28:
            if w_ <= O[-1][3]: continue
            O.pop()
        if len(O) > 1 and O[-1][1] == O[-2][1] == a and a in ("pop", "hit", "ding"): a = {"pop": "whoosh", "hit": "pop", "ding": "pop"}[a]; v = .22
        O.append((t, a, v, w_))
    for c in st.V.scenes:
        for L in c["lines"]: L["speaker"] == "oxi" and O.append((round(L["t0"] - .1, 2), "oxi_blip", .22, 9))
    O = [[t, a, v] for t, a, v, _ in sorted(O)]; f = f"{HIER}/scenes/{name.replace('-', '_')}_ton.json"; open(f, "w").write("[" + ",\n ".join(json.dumps(q) for q in O) + "]\n"); print(len(O), "Geraeusche:", f)

# ------------------------------------------------------------------ Bild-Abschnitte
RICHT = dict(links=(-2250 if S.QUER else -1300, 0), rechts=(2250 if S.QUER else 1300, 0), oben=(0, -1750), unten=(0, 1750))
@add
def teil(P, t0, t1=None, rein="rechts", raus="links"):
    """Abschnitt einer Szene: Q = P.teil(t0, t1, 'rechts', 'links'); if Q: Q.p(...) ...   Alles an Q faehrt gemeinsam hinein und hinaus.
    t0 = ab hier steht das Bild, t1 = ab hier ist es weg (= t0 des naechsten Abschnitts). rein/raus: links rechts oben unten zoom weich (kleiner Versatz) oder None (harter Anfang, z. B. Szenenanfang)"""
    t = P.t; a = (t - t0 + .30) / .42; b = 0. if t1 is None else (t - t1 + .32) / .32
    if rein and a <= 0 or not rein and t < t0 - .001 or b >= 1: return None
    dx = dy = 0.; z = 1.
    for r, q in ((rein, 1 - eout(a, 3) if rein else 0), (raus if t1 is not None else None, ein(b, 2) if b > 0 else 0)):
        if not r or q <= 0: continue
        if r == "zoom": z *= max(.02, 1 - q) if r is rein and q == 1 - eout(a, 3) else 1 + 2.2 * q
        elif r == "weich": dy += 60 * q
        else: dx += RICHT[r][0] * q; dy += RICHT[r][1] * q
    c = P.cam; Q = Pen(P.st, P.img, t, (c[0] - dx, c[1] - dy, c[2] * z, c[3], c[4])); Q.fixed = getattr(P, "fixed", P); Q.u = t - t0; return Q
@add
def nur(P, t0, t1): return t0 <= P.t < t1

# ------------------------------------------------------------------ Extremtest
_zahl = lambda v, n: (f"{abs(v):,.{n}f}".replace(",", "'").replace(".", ","))
_pl = {}
@add
def anzeige(P, stufen, einheit="", stellen=0, t1=None, farben=((70, 150, 255), (255, 70, 46)), y=172, vor=""):
    """laufende Anzeige oben (nur bei counter=None): stufen = [(zeit, wert), ...]; der Wert laeuft jeweils bis zur genannten Zeit hoch oder runter und bleibt dann stehen.
    Darunter ein Punkt pro Stufe (ab der zweiten), der aktuelle leuchtet. In JEDER Szene des Tests mit derselben Liste aufrufen."""
    t = P.t; Q = getattr(P, "fixed", P)
    if t < stufen[0][0] or (t1 and t > t1 + .3): return
    k = back((t - stufen[0][0]) / .4, 1.6) * (1 if not t1 or t < t1 else 1 - ein((t - t1) / .3)); v = stufen[0][1]; akt = 0
    for i in range(1, len(stufen)):
        ta, a = stufen[i - 1]; tb, b = stufen[i]; q = ss(max(ta, tb - 1.5), tb, t); v = lerp(v, b, q) if q > 0 else v
        if t >= max(ta, tb - 1.5) + .1: akt = i
    if k < .03: return
    f = akt / max(1, len(stufen) - 1); col = [int(lerp(farben[0][j], farben[1][j], f)) for j in range(3)]; key = (akt, len(stufen), tuple(col))
    if key not in _pl:
        w, h, s = 560, 150, 2; from PIL import Image, ImageDraw; im = Image.new("RGBA", (w * s, h * s)); d = ImageDraw.Draw(im); d.rounded_rectangle([14 * s, 16 * s, (w - 14) * s, 118 * s], 48 * s, fill=(10, 6, 24, 235)); d.rounded_rectangle([14 * s, 8 * s, (w - 14) * s, 110 * s], 48 * s, fill=(30, 22, 58, 245), outline=tuple(col) + (255,), width=5 * s); n = len(stufen) - 1
        for i in range(n):
            x = w / 2 + (i - (n - 1) / 2) * 58; r = 15 if i + 1 == akt else 10; d.ellipse([(x - r) * s, (110 - r) * s, (x + r) * s, (110 + r) * s], fill=(tuple(col) if i + 1 <= akt else (96, 88, 128)) + (255,), outline=(255, 255, 255, 255) if i + 1 == akt else (30, 22, 58, 255), width=4 * s)
        _pl[key] = Spr(np.array(im)[..., [2, 1, 0, 3]].copy())
    lauf = any(max(stufen[i - 1][0], stufen[i][0] - 1.5) < t < stufen[i][0] for i in range(1, len(stufen))); blit(P.img, _pl[key], 540 + S.OX, y + 14 + S.OY + (150 if S.QUER else 0), .5 * k * (1 + (.02 * sn(t * 40) if lauf else 0)))
    if k > .5: Q.word(vor + ("–" if v < -.5 * 10 ** -stellen else "") + _zahl(v, stellen) + (" " + einheit if einheit else ""), 540, y + (150 if S.QUER else 0), 74 * min(1, k), -9, None, "gold", 0, "pop", 1., True, 0., 480, shine=-9)
_fr = None
def _frost():
    global _fr
    if _fr is None:
        n = cv2.resize(S.N1, (270, 480), interpolation=cv2.INTER_CUBIC); m = cv2.resize(S.N2, (270, 480), interpolation=cv2.INTER_CUBIC); yy, xx = np.mgrid[0:480, 0:270].astype(np.float32); d = np.minimum(np.minimum(xx, 269 - xx) / 135, np.minimum(yy, 479 - yy) / 135); r = np.random.default_rng(4); a = np.zeros((480, 270), np.float32)
        for _ in range(240):      # Eisnadeln vom Rand nach innen
            s = r.integers(4); x, y = [(0, r.uniform(0, 480)), (270, r.uniform(0, 480)), (r.uniform(0, 270), 0), (r.uniform(0, 270), 480)][s]; b = math.atan2(240 - y, 135 - x) + r.normal(0, .55); L = r.uniform(20, 78); cv2.line(a, (int(x * 8), int(y * 8)), (int((x + L * cs(b)) * 8), int((y + L * sn(b)) * 8)), float(r.uniform(.25, .8)), 1, cv2.LINE_AA, 3)
        _fr = np.clip(1.15 - d * 2.2 + (n - .4) * .55 + (m - .4) * .35 + a * .55, 0, 2)
    return _fr
_vg = None
@add
def extrem(P, art, k, seed=1):
    """macht den Ort immer schlimmer (k = 0..1, z. B. mit ss() steigern). Nach dem Bild, vor oxi() aufrufen.
    kaelte: Bild wird blau, Reif waechst vom Rand, Schneetreiben · hitze: Luft flimmert, glueht, Funken steigen · druck: Wasser wird dunkel, Raender druecken herein, Blasen · dunkel: nur noch ein Lichtkreis · sturm: Staub rast quer"""
    global _vg
    if k < .02: return
    t, im = P.t, P.img; r = np.random.default_rng(seed); k = cl(k)
    if _vg is None: yy, xx = np.mgrid[0:480, 0:270].astype(np.float32); _vg = np.clip(np.hypot((xx - 135) / 150, (yy - 225) / 265), 0, 1.4)
    def ueber(farbe, m):      # Farbe mit Maske (270x480) darueberlegen
        m = cv2.resize(np.clip(m * 255, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR); m3 = cv2.merge([m] * 3); F_ = np.full_like(im, 0); F_[:] = farbe[::-1]; np.copyto(im, cv2.add(cv2.multiply(im, cv2.bitwise_not(m3), scale=1 / 255), cv2.multiply(F_, m3, scale=1 / 255)))
    def staub(n, v, w_, farbe, l, dick):
        for i in range(int(n)):
            q, y0, x0, z = r.uniform(.6, 1.5), r.uniform(0, H), r.uniform(0, W), r.uniform(.72, 1); x = (x0 + t * v[0] * q) % (W + 300) - 150; y = (y0 + t * v[1] * q + w_ * sn(t * 2 + i)) % (H + 200) - 100; d = math.hypot(*v) + 1; cv2.line(im, (int((x - v[0] / d * l * q) * 8), int((y - v[1] / d * l * q) * 8)), (int(x * 8), int(y * 8)), tuple(int(c * z) for c in farbe[::-1]), max(1, int(dick * z)), cv2.LINE_AA, 3)
    if art == "kaelte":
        ueber((70, 130, 210), np.full((480, 270), .26 * k, np.float32)); staub(30 + 130 * k, (-300 - 1500 * k, 260 + 300 * k), 14, (240, 248, 255), 6 + 44 * k, 7); ueber((226, 242, 255), np.clip(_frost() - 1.25 + 1.0 * k, 0, .92) * min(1, k * 2))
    elif art == "hitze":
        a = 3.5 * k; yy = np.arange(H, dtype=np.float32); X_ = np.repeat(np.arange(W, dtype=np.float32)[None], H, 0) + (a * np.sin(yy / 23 + t * 9) + a * .6 * np.sin(yy / 9.5 - t * 14))[:, None]; im[:] = cv2.remap(im, X_, np.repeat(yy[:, None], W, 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); ueber((255, 88, 20), .10 * k + .42 * k * np.clip(_vg - .45, 0, 1)); staub(12 + 60 * k, (60, -420 - 500 * k), 22, (255, 190, 90), 8 + 14 * k, 6)
    elif art == "druck":
        ueber((3, 12, 34), np.clip(.24 * k + (1.15 * k) * np.clip(_vg - (1.05 - .62 * k), 0, 1) * 1.6, 0, .94))
        for i in range(int(10 + 22 * k)): q = r.uniform(.5, 1.3); x = r.uniform(30, W - 30) + 16 * sn(t * 3 + i); y = H - (r.uniform(0, H) + t * 260 * q) % (H + 120) + 60; R_ = r.uniform(5, 17) * (1 - .45 * k); cv2.circle(im, (int(x * 16), int(y * 16)), int(R_ * 16), (238, 214, 176), 2, cv2.LINE_AA, 4); cv2.circle(im, (int((x - R_ * .35) * 16), int((y - R_ * .35) * 16)), int(R_ * .22 * 16), (255, 250, 240), -1, cv2.LINE_AA, 4)
    elif art == "dunkel": ueber((4, 3, 14), np.clip((_vg - (1.15 - .85 * k)) * 3.2, 0, 1) * min(.965, .5 + .5 * k) * min(1, k * 4))
    elif art == "sturm": ueber((196, 128, 74), .16 * k + .30 * k * np.clip(_vg - .3, 0, 1)); staub(40 + 190 * k, (1500 + 1900 * k, 90), 30, (246, 206, 160), 34 + 90 * k, 8)

# ------------------------------------------------------------------ Unglaublich, aber wahr
def ort(lo, la, X, Y, R, lon0, lat0, h=1.):
    """Laenge/Breite -> Bildpunkt auf P.planet('earth', X, Y, R, lon=lon0, lat=lat0); h > 1 = ueber dem Boden. Rueckseite: ort_sichtbar(...)"""
    a, b, c = math.radians(lo - lon0), math.radians(la), math.radians(lat0); x = cs(b) * sn(a) * h; y = (cs(c) * sn(b) - sn(c) * cs(b) * cs(a)) * h; z = (sn(c) * sn(b) + cs(c) * cs(b) * cs(a)) * h; k = R * math.sqrt(35) / (6 - z); return X + x * k, Y - y * k
def ort_sichtbar(lo, la, lon0, lat0): a, b, c = math.radians(lo - lon0), math.radians(la), math.radians(lat0); return sn(c) * sn(b) + cs(c) * cs(b) * cs(a) > .2
@add
def steckbrief(P, t0, name, jahr, lo, la, t_jahr=None, t1=None, x=540, y=770, R=330, farbe="orange", wx=300):
    """Wo und wann: Globus dreht sich zum Ort und kommt naeher, Stecknadel faellt, Name als Schild, Jahr als grosse 3D-Zahl. Personen danach selbst dazustellen (P.figur)."""
    t = P.t
    if t < t0 - .3 or (t1 and t > t1 + .3): return
    k = eout((t - t0 + .3) / 1.0, 3); rr = lerp(R * .72, R, k) * (1 + .012 * max(0, t - t0)); lon, lat = lo - 95 * (1 - k) + 1.2 * sn(t * .6), la * lerp(.4, .82, k); P.planet("earth", x, y, rr, lon=lon, lat=lat, sun=(-34, 22), glow=(110, 170, 255)); px, py = ort(lo, la, x, y, rr, lon, lat); e = t - t0 - .45
    if e > 0:
        for i in range(3): u = (e * .8 + i / 3) % 1; X, Y, z = P.xy(px, py); q = P.img.copy(); cv2.ellipse(q, (int(X * 16), int(Y * 16)), (int((14 + 74 * u) * z * 16), int((9 + 46 * u) * z * 16)), 0, 0, 360, (70, 170, 255), 6, cv2.LINE_AA, 4); cv2.addWeighted(q, (1 - u) * .8, P.img, 1 - (1 - u) * .8, 0, P.img)
        P.halo(px, py, 80, (255, 170, 80), .8); sp = prop("pin")["spr"][0]; P.p("pin", px, py, 150 / sp.h, t0 + .45, t1, anchor="foot", inn="drop"); P.burst(px, py, t0 + .77, 18, "spark", 240, .6, 5); P.tag(name, min(1080 - wx, max(wx, px)), py + 86, 56, farbe, t0 + .7, t1)
    if jahr: P.word(str(jahr), 540, 300, 210, (t0 + .3) if t_jahr is None else t_jahr, t1, "gold", .04)
@add
def spur(P, nr, titel, t0, t1, falsch=None, richtig=None, y=290, wort="SPUR", unten=1000, sx=690):
    """Verdacht oben: «SPUR 1» + Titel; falsch/richtig = Zeit, zu der der Stempel knallt. Das Bild der Spur selbst dazwischen (y 400-950) zeichnen und VOR diesem Aufruf."""
    t = P.t
    if t < t0 - .1 or t > t1 + .3: return
    P.tag(f"{wort} {nr}", 540, y - 74, 46, "dunkel", t0, t1); P.tag(titel, 540, y + 20, 66, "orange" if falsch else "blau", t0 + .12, t1, rot=1.4 * sn(t * 2))
    if falsch: P.stempel("FALSCH!", sx, unten - 70, falsch, t1, "rot", 86, -9)
    if richtig: P.stempel("STIMMT!", sx, unten - 70, richtig, t1, "gruen", 86, -7)

# ------------------------------------------------------------------ Kleinteile, die jedes Video braucht
@add
def pfeil(P, x, y, x2, y2, th=16, col=(110, 220, 255), a=1., t0=None):
    """leuchtender Pfeil (col BGR); t0 = waechst ab dann"""
    if t0 is not None: k = eout((P.t - t0) / .35) if P.t > t0 else 0; x2, y2 = lerp(x, x2, k), lerp(y, y2, k)
    d = math.hypot(x2 - x, y2 - y)
    if d < 12 or a < .03: return
    ux, uy = (x2 - x) / d, (y2 - y) / d; k = th * 2.6; P.trail([(lerp(x, x2 - ux * k * .5, i / 6), lerp(y, y2 - uy * k * .5, i / 6)) for i in range(7)], col, th, a); X, Y, z = P.xy(x2, y2); q = np.array([(X, Y), (X - ux * k * z - uy * k * .62 * z, Y - uy * k * z + ux * k * .62 * z), (X - ux * k * z + uy * k * .62 * z, Y - uy * k * z - ux * k * .62 * z)]); ov = P.img.copy() if a < .98 else P.img; cv2.fillPoly(ov, [np.int32(q * 16)], tuple(float(c) for c in col), cv2.LINE_AA, 4); a < .98 and cv2.addWeighted(ov, a, P.img, 1 - a, 0, P.img)
@add
def wind(P, y0=350, y1=1000, n=9, tempo=2100, a=.55, col=(200, 235, 255), richtung=1):
    """Fahrtwind-Striche; richtung 1 = nach rechts, -1 = nach links"""
    r = np.random.default_rng(6)
    for i in range(n): y, q, l = r.uniform(y0, y1), r.uniform(.7, 1.3), r.uniform(120, 300); x = (r.uniform(0, 1500) + P.t * tempo * q) % 1700 - 300; x = x if richtung > 0 else 1080 - x; P.trail([(x + richtung * l * j / 5, y) for j in range(6)], col, 8 * q, a)
@add
def wolken(P, tempo=60, y0=330, y1=640, n=5, a=.42, gr=1., seed=0, farbe=(1, 1, 1)):
    """Dunst zieht vorbei; farbe = BGR-Faktor"""
    r = np.random.default_rng(seed + 3); sp = prop("wolke")["spr"][0]
    for i in range(n): q, s_ = r.uniform(.6, 1.4), r.uniform(.55, 1.2) * gr; x = (r.uniform(0, 1700) + P.t * tempo * q) % 1700 - 310; X, Y, z = P.xy(x, r.uniform(y0, y1)); blit(P.img, sp, X, Y, s_ * z, 0, a, tint=farbe)
@add
def silhouette(P, name, x, y, sc, rot=0., licht=(150, 160, 255), a=1., t_auf=None, frame=None):
    """geheimnisvoller Schattenriss vor Lichtstrahlen; t_auf = ab dann erscheint das echte Ding (Enthuellung mit Funken)"""
    t = P.t; r = max(prop(name)["spr"][0].w, prop(name)["spr"][0].h) * sc; k = 0 if t_auf is None else ss(t_auf - .1, t_auf + .12, t); P.strahlen(x, y, r * 1.0, licht, 14, .5 * a, 14); P.halo(x, y, r * .85, licht, .8 * a); q = prop(name); sp = q["spr"][int(t * 30) % q["n"] if frame is None else frame]; X, Y, z = P.xy(x, y)
    if k < 1: blit(P.img, sp, X, Y, sc * z, rot, a, tint=(.10, .05, .06))
    if k > 0: P.p(name, x, y, sc * (1 + (.06 * math.exp(-(t - t_auf) * 5) if t > t_auf else 0)), None, rot=rot, a=k * a, frame=frame); P.burst(x, y, t_auf, 40, "spark", r, .9, 7)

# ------------------------------------------------------------------ Querformat (lange Videos)
if S.QUER: PLATZ.update(links=(-120, 1130, .42), rechts=(1200, 1130, .42), klein_links=(-190, 1130, .33), klein_rechts=(1270, 1130, .33), gross_links=(40, 1150, .66), gross_rechts=(1040, 1150, .66), gross=(540, 1150, .72), mitte=(540, 1130, .48), oben_links=(-190, 800, .34), oben_rechts=(1270, 800, .34), flug_links=(-80, 960, .42), flug_rechts=(1160, 960, .42))     # Masse fuer Oxi in der Lichtkapsel
@add
def boden(P, name, y=1347, sc=1.08, **k):
    """Boden, der das ganze Bild fuellt (moonfloor, titanboden ...); im Querformat gespiegelt nach links und rechts verlaengert"""
    w = prop(name)["spr"][0].w * sc
    if S.QUER: [P.p(name, 540 + q * (w - 6), y, sc, sh=0, flip=True, **k) for q in (-1, 1)]
    P.p(name, 540, y, sc, sh=0, **k)
@add
def kapitel(P, t0, text, d=2.3, unter=None, style="gold"):
    """Kapitel-Titel im langen Video: grosse 3D-Schrift mit Lichtstreifen, faehrt nach d Sekunden nach oben weg"""
    t = P.t
    if t < t0 or t > t0 + d + .4: return
    k = eout((t - t0) / .5) * (1 - ein((t - t0 - d) / .35)); P.halo(540, 640, 760, (255, 150, 70), .55 * k); [P.trail([(540 + q * 820 * k * i / 8, 640 + q * 135) for i in range(9)], (90, 180, 255), 9, k) for q in (-1, 1)]; P.word(text, 540, 640, 230, t0, t0 + d, style, .035, "pop", maxw=1500)
    if unter: P.tag(unter, 540, 850, 52, "dunkel", t0 + .35, t0 + d)

# Oxis Lichtkapsel: direct() gibt kapsel=[(von, bis), ...] zurueck, die Buehne zeichnet sie dann um Oxi herum
def kapsel_hinten(img, x, y, sc, t, a=1.):
    """Lichtschweif und Glasinneres hinter Oxi; (x, y) = Oxis Fusspunkt im Bild, sc = Oxis Groesse"""
    r = 445 * sc; cy = y - 545 * sc; halo_ = S.halo; halo_(img, x, cy, r * 2.1, (90, 170, 255), .42 * a); ov = img.copy(); cv2.circle(ov, (int(x * 16), int(cy * 16)), int(r * 16), (150, 92, 40), -1, cv2.LINE_AA, 4); cv2.addWeighted(ov, .26 * a, img, 1 - .26 * a, 0, img); sp = _lkapsel()["h"]; sp = sp[int(t * 20) % len(sp)]; blit(img, sp, x, cy + r * .84, r * 2.22 / (sp.w * 3.0 / 4.3), 0, a)
_lk = {}
def _lkapsel():
    """Kapsel in zwei Schichten: ganz (hinter Oxi) und nur alles vor der Oeffnung"""
    if not _lk:
        A = prop("lichtkapsel")["spr"]; _lk["h"] = A; _lk["v"] = []
        for q in A:
            m = q.m[0].copy(); h, w = m.shape[:2]; u = w / 4.3; X_ = (np.arange(w) - w / 2) / (u * 1.34); yk = h / 2 - .405 * u + .185 * u * np.sqrt(np.clip(1 - X_ ** 2, 0, 1)); k = np.clip(np.arange(h)[:, None] - np.where(np.abs(X_) < 1, yk, -9)[None], 0, 1)[..., None]; _lk["v"].append(Spr((m * k).astype(m.dtype), True))
    return _lk
def kapsel_vorn(img, x, y, sc, t, a=1.):
    r = 445 * sc; cy = y - 545 * sc; x0, y0, x1, y1 = max(0, int(x - r * 1.1)), max(0, int(cy - r * 1.1)), min(S.W, int(x + r * 1.1)), min(S.H, int(cy + r * 1.1))
    if x1 <= x0 or y1 <= y0: return
    L = np.zeros((y1 - y0, x1 - x0, 3), np.uint8); p = lambda q, w: (int((q - w) * 16)); c = (p(x, x0), p(cy, y0)); q = max(1, int(r * .02)); cv2.circle(L, c, int(r * 16), (255, 226, 176), q, cv2.LINE_AA, 4); cv2.circle(L, c, int(r * .97 * 16), (120, 76, 40), q * 2, cv2.LINE_AA, 4)
    cv2.ellipse(L, c, (int(r * .84 * 16), int(r * .84 * 16)), 0, 200, 248, (190, 176, 160), int(r * .075), cv2.LINE_AA, 4); cv2.ellipse(L, c, (int(r * .84 * 16), int(r * .84 * 16)), 0, 256, 264, (190, 176, 160), int(r * .075), cv2.LINE_AA, 4); cv2.ellipse(L, c, (int(r * .86 * 16), int(r * .86 * 16)), 0, 15, 50, (110, 84, 60), int(r * .04), cv2.LINE_AA, 4); L = cv2.GaussianBlur(L, (0, 0), max(.8, r * .008)); rr = img[y0:y1, x0:x1]; img[y0:y1, x0:x1] = cv2.add(rr, cv2.convertScaleAbs(L, alpha=a))
    sp = prop("lichtkapsel")["spr"]; sp = sp[int(t * 20) % len(sp)]; z = r * 2.22 / (sp.w * 3.0 / 4.3); u = .75 + .25 * sn(t * 31)
    for q in (-1, 1): S.halo(img, x + q * 1.72 * sp.w / 4.3 * z, cy + r * 1.08, r * .42 * u, (90, 200, 255), .9 * a)
    blit(img, _lkapsel()["v"][int(t * 20) % len(_lk["v"])], x, cy + r * .84, z, 0, a)

# ------------------------------------------------------------------ Aufruf
if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "ton": sys.modules["ablaeufe"] = sys.modules["__main__"]; _ton_machen(sys.argv[2])
    elif len(sys.argv) > 1 and sys.argv[1] == "demo":
        sys.argv = [sys.argv[0], "--preview"]; import katalog as K; cv2.setRNGSeed(1)
        def bild(fn, t, th="space"): im = K.leer(th, t); P = Pen(None, im, t, (0, 0, 1, 0, 0)); P.fixed = P; fn(P); return im
        ST_ = [(0, -20), (1.5, -40), (3, -63), (4.5, -89)]; eis = lambda P: (P.p("boden_eis", 540, 1080, 1.05, sh=.3), P.p("schneemann", 420, 1060, .7, anchor="foot"), P.p("thermometer", 760, 800, .8))
        D = [("P.anzeige(stufen, '°C')  + P.extrem('kaelte', .35)", 1.7, "schnee", lambda P: (eis(P), P.extrem("kaelte", .35), P.anzeige(ST_, "°C"))), ("P.extrem('kaelte', 1.)", 4.6, "schnee", lambda P: (eis(P), P.extrem("kaelte", 1.), P.anzeige(ST_, "°C"))),
             ("P.extrem('hitze', .9)", 1, "venus", lambda P: (P.p("boden_lava", 540, 1080, 1.05), P.p("vulkan", 560, 1060, .9, anchor="foot"), P.extrem("hitze", .9))), ("P.extrem('druck', .8)", 1, "cold", lambda P: (P.p("wal", 560, 700, 1.1), P.extrem("druck", .8), P.anzeige([(0, 0), (.9, 4200), (5, 10935)], "m"))),
             ("P.extrem('dunkel', .9)", 1, "deep", lambda P: (P.p("dino", 540, 1060, 1., anchor="foot"), P.extrem("dunkel", .9))), ("P.extrem('sturm', .8)", 1, "mars", lambda P: (P.p("boden_mars", 540, 1080, 1.05), P.p("marsrover", 540, 900, .8), P.extrem("sturm", .8))),
             ("P.steckbrief(t0,'Bern','1908',7.4,46.9)", 1.6, "cold", lambda P: P.steckbrief(.2, "Bern", "1908", 7.4, 46.9)), ("P.spur(1,'Ein Komet',t0,t1,falsch=..)", 1.5, "dusk", lambda P: (P.komet(540, 720, 90, -35), P.spur(1, "Ein Komet?", .1, 3, falsch=1.))),
             ("P.spur(3,..,richtig=..)", 1.5, "gold", lambda P: (P.p("filzstift", 540, 660, 1.), P.spur(3, "Ein Filzstift?", .1, 3, richtig=1.))), ("P.silhouette(name,..)", 1, "deep", lambda P: P.silhouette("parker", 540, 720, 1., -14)), ("P.silhouette(.., t_auf=..)", 1.3, "deep", lambda P: P.silhouette("parker", 540, 720, 1., -14, t_auf=1.1)),
             ("P.pfeil  P.wind  P.wolken", 1, "tag", lambda P: (P.wolken(60, 380, 900, 6, .8), P.wind(), P.p("flugzeug", 540, 700, .9), P.pfeil(300, 1000, 780, 1000, 20)))]
        Z = []
        for s, t, th, fn in D: im = cv2.resize(bild(fn, t, th)[60:1290], (340, 387), interpolation=cv2.INTER_AREA); K.text(im, s); Z.append(im)
        K.bogen(Z, 6, 340, 387, f"{HIER}/scenes/katalog_ablaeufe.jpg")
    else: print(__doc__)
