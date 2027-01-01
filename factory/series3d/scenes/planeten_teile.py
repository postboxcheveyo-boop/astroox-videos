"""Gemeinsame Bausteine des langen Videos «planeten» (gebaut von k2, 2.1.2027). In jeder Szene k1 bis k6:
    import planeten_teile as PT
  P.rangliste(t0, stand, hervor, t1=None, vorher=None, x=540, y=735, sc=1.)   Tafel mit allen Welten; oben = am laengsten
      stand   Reihenfolge von oben nach unten: ["Jupiter", "Merkur", "Mars", "Venus"] oder PT.STAND["k3"]; eigener Zeit-Text: ("Venus", "mit Ballon: Stunden")
      hervor  Name (oder Liste) der Welt, die golden leuchtet; die neue Welt faellt von selbst herein
      vorher  alte Reihenfolge: die Zeilen rutschen bei t0 + .75 (oder wechsel=Zeit) an ihren neuen Platz, Welten ohne alten Platz fallen dort herein
      letzter="Venus"  faerbt diese Zeile rot (Schlusslicht)
  PT.stoppuhr([(start, stopp, sekunden), ...])   fuer  uhr=...  : zaehlt ab jeder Landung 0:00 bis 0:<sekunden> und bleibt stehen;  dazu uhr_titel="STOPPUHR", uhr_rot=PT.rot([...gleiche Liste...])
  PT.ballon(P, seite=1, hoch=1., sc=1.)   Oxis roter Luftballon an der Schnur, folgt ihm ueberall hin. VOR oxi() aufrufen (Schnur kommt von seinem Ruecken, passt zu jeder Pose)
  PT.ballon_xy(P)   Ort des Ballons (x, y)"""
import math, numpy as np, cv2
import stage3d as S3
from stage3d import Spr, blit, halo, prop, ss, back, eout, ein, lerp, cl, track, F
from bausteine import add
from PIL import Image, ImageDraw
sn, cs = math.sin, math.cos
WELT = dict(Merkur=("mercury", "10–15 s"), Mars=("mars", "10–15 s"), Venus=("venus", "Sekunden"), Jupiter=("jupiter", "rund 1 min"), Saturn=("saturn", "rund 1 min"), Uranus=("uranus", "rund 1 min"), Neptun=("neptune", "rund 1 min"), Titan=("titan", "mit Maske und Heizung"))
STAND = dict(k1=["Merkur"], mars=["Merkur", "Mars"], k2=["Merkur", "Mars", "Venus"], jupiter=["Jupiter", "Merkur", "Mars", "Venus"], k3=["Jupiter", "Saturn", "Merkur", "Mars", "Venus"], k4=["Jupiter", "Saturn", "Uranus", "Neptun", "Merkur", "Mars", "Venus"])
STAND["k5"] = ["Titan"] + STAND["k4"]; STAND["k6"] = [("Venus", "mit Ballon: Stunden")] + STAND["k5"][:-1]
BR, KOPF, RAND = 1120, 128, 26      # Breite der Tafel, Hoehe des Titels, Rand
_c = {}
def _rr(d, b, r, q, **k): d.rounded_rectangle([v * q for v in b], r * q, **k)
def _tafel(h):
    """dunkle Tafel mit goldenem Rahmen und Titel"""
    if ("t", h) not in _c:
        q = 2; w = BR; im = Image.new("RGBA", ((w + 20) * q, (h + 40) * q)); d = ImageDraw.Draw(im)
        _rr(d, (10, 30, w + 10, h + 30), 44, q, fill=(84, 40, 8, 255)); _rr(d, (10, 10, w + 10, h + 10), 44, q, fill=(236, 150, 44, 255)); _rr(d, (14, 13, w + 6, h * .5), 40, q, fill=(255, 190, 84, 255)); _rr(d, (16, 40, w + 4, h + 4), 38, q, fill=(240, 156, 50, 255)); _rr(d, (26, 26, w - 6, h - 6), 32, q, fill=(24, 15, 48, 255)); _rr(d, (26, 26, w - 6, KOPF + 4), 32, q, fill=(52, 34, 96, 255)); d.rectangle([26 * q, 90 * q, (w - 6) * q, (KOPF + 4) * q], fill=(52, 34, 96, 255))
        d.text(((w / 2 + 10) * q, 82 * q), "RANGLISTE", font=F(62 * q), anchor="mm", fill=(20, 10, 40, 255)); d.text(((w / 2 + 10) * q, 77 * q), "RANGLISTE", font=F(62 * q), anchor="mm", fill=(255, 214, 120, 255))
        for x in (70, w - 50):
            for r, c in ((15, (110, 60, 14, 255)), (12, (255, 226, 150, 255))): d.ellipse([(x - r) * q, (77 - r) * q, (x + r) * q, (77 + r) * q], fill=c)
        a = np.array(im)[..., [2, 1, 0, 3]].copy(); _c["t", h] = Spr(a)
    return _c["t", h]
def _zeile(platz, name, zeit, art, rh):
    """eine Zeile ohne Planet; art: 0 normal, 1 golden, 2 rot"""
    k = ("z", platz, name, zeit, art, rh)
    if k not in _c:
        q = 2; w = BR - 2 * RAND - 20; h = rh - 12; im = Image.new("RGBA", ((w + 12) * q, (h + 16) * q)); d = ImageDraw.Draw(im); hell, mit, dk = (((74, 54, 128), (62, 44, 110), (34, 22, 66)), ((255, 206, 92), (248, 176, 48), (150, 84, 10)), ((240, 92, 78), (214, 56, 52), (116, 18, 26)))[art]; tx = (60, 24, 30) if art == 1 else (255, 255, 255); r = min(30, h / 2)
        _rr(d, (6, 13, w + 6, h + 13), r, q, fill=dk + (255,)); _rr(d, (6, 6, w + 6, h + 6), r, q, fill=mit + (255,)); _rr(d, (10, 9, w + 2, 6 + h * .52), r * .8, q, fill=hell + (255,)); m = 6 + h / 2; fs = int(min(54, h * .62))
        pr = h * .36; d.ellipse([(6 + h * .62 - pr) * q, (m - pr) * q, (6 + h * .62 + pr) * q, (m + pr) * q], fill=(255, 255, 255, 255) if art else (255, 200, 90, 255)); d.text(((6 + h * .62) * q, (m + 1) * q), str(platz), font=F(int(pr * 1.45 * q)), anchor="mm", fill=(60, 24, 50, 255))
        d.text(((6 + h * 2.62) * q, (m + 2) * q), name, font=F(fs * q), anchor="lm", fill=tx + (255,)); zs = fs
        while F(zs * q).getlength(zeit) / q > w * .50: zs -= 1
        d.text(((w - 22) * q, (m + 2) * q), zeit, font=F(zs * q), anchor="rm", fill=((90, 30, 20) if art == 1 else (255, 224, 150)) + (255,)); _c[k] = Spr(np.array(im)[..., [2, 1, 0, 3]].copy())
    return _c[k]
def _norm(st): return [(e, WELT[e][1]) if isinstance(e, str) else tuple(e) for e in (STAND[st] if isinstance(st, str) else st)]
def _plaetze(L):      # gleiche Zeit = gleicher Platz
    o = []
    for i, (n, z) in enumerate(L): o.append(o[-1] if i and z == L[i - 1][1] else i + 1)
    return o
@add
def rangliste(P, t0, stand, hervor=None, t1=None, vorher=None, x=540, y=735, sc=1., wechsel=None, letzter=None):
    t = P.t
    if t < t0 or (t1 is not None and t > t1 + .3): return
    L = _norm(stand); A = _norm(vorher) if vorher is not None else []; n = len(L); hv = [hervor] if isinstance(hervor, str) else list(hervor or []); rh = min(118, (850 - KOPF - 46) // n); h = KOPF + 50 + n * rh; tw = wechsel if wechsel is not None else t0 + .75; X, Y, z = P.xy(x, y)
    k = back((t - t0) / .45, 1.4) * (1 if t1 is None or t < t1 else 1 - ein((t - t1) / .28, 2)); s = z * sc * k
    if s < .02: return
    wk = 1.6 * sn((t - t0) * 9) * math.exp(-(t - t0) * 4); T_ = _tafel(h); halo(P.img, X, Y, 900 * s, (255, 170, 80), .30); blit(P.img, T_.shadow(), X + 14 * s, Y + 30 * s, s * 2, wk, .5); blit(P.img, T_, X, Y, s / 2, wk)
    za, zn = {e[0]: i for i, e in enumerate(A)}, {e[0]: i for i, e in enumerate(L)}; pa, pn = _plaetze(A), _plaetze(L); oben = -h / 2 - 10 + KOPF + 22 + rh / 2; M = []
    for nm, i in zn.items():
        neu = vorher is not None and nm not in za; u = (t - tw - .06 * (n - 1 - i)) / .55; q = ss(0, 1, u) if not neu else 1.; yy = lerp(za.get(nm, i), i, q); dy = 0.; a = 1.; g = 1.
        if neu:
            e = t - tw - .28
            if e <= 0: continue
            dy = -520 * (1 - eout(e / .3, 2)) if e < .3 else -16 * math.exp(-(e - .3) * 7) * abs(sn((e - .3) * 14)); a = cl(e / .1); g = 1.15 - .15 * cl(e / .35)
        elif vorher is None: e = t - t0 - .16 - .07 * i; a = cl(e / .12); dy = 60 * (1 - eout(e / .3)) if e > 0 else 60; a = a if e > 0 else 0.
        an = nm in hv; M.append((an, neu, abs(yy - i) > .01 and za.get(nm, i) > i, nm, i, yy, dy, a, g, pn[i] if neu or u > .5 or vorher is None else pa[za[nm]], L[i][1] if neu or u > .3 or vorher is None else A[za[nm]][1]))
    for an, neu, hoch, nm, i, yy, dy, a, g, pl, zt in sorted(M, key=lambda m: (m[0], m[1], m[2])):
        if a < .02: continue
        art = 1 if an and (neu or vorher is None or t > tw - .1) else 0; art = 2 if nm == letzter and (neu or vorher is None or t > tw + .3) else art; puls = 1 + (.018 * sn(t * 6) if art else 0); g *= (1 + .05 * sn(math.pi * cl((t - tw) / .55)) if hoch or an else 1) * puls; ly = oben + yy * rh + dy; Z_ = _zeile(pl, nm, zt, art, rh); cy = Y + ly * s; blit(P.img, Z_, X, cy + 4 * s, s * g / 2, wk, a)
        pr = (rh - 12) * .36 * (.62 if nm == "Saturn" else 1); px = X + (-(BR - 2 * RAND - 20) / 2 + (rh - 12) * 1.78) * s * g; a > .6 and S3.planet(P.img, WELT[nm][0] if WELT[nm][0] in S3.PL.PLANETS else "moon", px, cy, max(2, pr * s * g), lon=t * 24 + i * 50, lat=8, sun=(-38, 22))

# ------------------------------------------------ Stoppuhr oben links
def stoppuhr(L):
    """L = [(start, stopp, sekunden), ...]; vor der ersten Landung 0:00, zwischen zwei Landungen bleibt die letzte Zeit stehen (neue Landung: 0:00 ab start)"""
    def f(t):
        v = 0
        for a, b, n in L:
            if t >= a: v = n * cl((t - a) / (b - a))
        return f"{int(v + 1e-6) // 60}:{int(v + 1e-6) % 60:02d}"
    return f
def rot(L, ende=None): return [(b, L[i + 1][0] if i + 1 < len(L) else (ende or 1e9)) for i, (a, b, n) in enumerate(L)]

# ------------------------------------------------ Oxis Luftballon
def _oxi_ort(P):
    st = P.st; O = st.D["oxi"]; t = P.t; x, y, s = track(O["pos"], t); y += 9 * sn(t * 2.1) * (s / .5)
    for h in O.get("hops", []): u = (t - h - .06) / .36; y -= 4 * u * (1 - u) * 120 * s / .5 if 0 < u < 1 else 0
    return x, y, s
def _ballon_ort(P, seite, hoch, sc):
    x, y, s = _oxi_ort(P); x0, y0, s0 = track(P.st.D["oxi"]["pos"], max(0, P.t - .16)); t = P.t; zug = cl((x - x0) / 260, -1, 1); return x, y, s, x + seite * 285 * s + 26 * s * sn(t * 1.25) - 120 * zug, y - (1030 * hoch) * s + 14 * sn(t * 1.7) + 60 * abs(zug), .52 * sc * s / .46, zug
def ballon_xy(P, seite=1, hoch=1., sc=1.): return _ballon_ort(P, seite, hoch, sc)[3:5]
def ballon(P, seite=1, hoch=1., sc=1., a=1.):
    PO = P.fixed; x, y, s, bx, by, bs, zug = _ballon_ort(P, seite, hoch, sc); t = P.t; sp = prop("luftballon"); rot_ = seite * 5 + 4 * sn(t * 1.25 + .6) - 16 * zug; w = math.radians(rot_); L = sp["spr"][0].h * bs * .262; kx, ky = bx - sn(w) * L, by + cs(w) * L; ax, ay = x + seite * 40 * s, y - 430 * s; pts = []
    for i in range(25): u = i / 24; d = sn(math.pi * u) * 34 * s * (1 + .4 * sn(t * 2.1)); pts.append(PO.xy(lerp(kx, ax, u) + seite * d, lerp(ky, ay, u) + d * .4, .35)[:2])
    for c, th in (((70, 40, 60), 7), ((236, 232, 250), 4)): cv2.polylines(P.img, [np.int32(np.array(pts) * 16)], False, c, max(2, int(th * s / .46)), cv2.LINE_AA, 4)
    X, Y, z = PO.xy(bx, by, .35); q = sp["spr"][0]; blit(P.img, q.shadow(), X + 14, Y + 26, bs * z * 4, rot_, .34 * a); blit(P.img, q, X, Y, bs * z, rot_, a, tint=(1.05, 1.05, 1.18))
