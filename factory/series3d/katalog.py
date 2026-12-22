"""Bild-Katalog des Lagers: python3 katalog.py bausteine|requisiten|figuren|planeten  -> scenes/katalog_<teil>*.jpg"""
import sys, os, math, json, numpy as np, cv2, ctypes; sys.argv, teil = [sys.argv[0], "--preview"], (sys.argv[1] if len(sys.argv) > 1 else "bausteine")
import stage3d as S, bausteine as B, planets as PL
from stage3d import Pen, ss, cl
HIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scenes")
def leer(th="space", t=0.):
    img = np.empty((S.H, S.W, 3), np.uint8); C = np.array(S.THEMES[th], np.float32)[:, ::-1].copy(); C *= np.float32([.8, .8, .36, .32, .42])[:, None]; S.FX.backdrop(S._p(img), S.W, S.H, S._p(C), S._p(S.N1), S._p(S.N2), S._N, S._N * 2, S._p(np.float32([300, 0, 0, 900, 540, 760, 760])), S._p(S.GR), 512, 1); return img
def bild(fn, t, th="space"): img = leer(th); P = Pen(None, img, t, (0, 0, 1, 0, 0)); P.fixed = P; fn(P); return img
# (Aufruf-Text, Zeit, Thema, Funktion)
DEMO = [("P.vergleich(t0, [('moon',3475,..),('earth',12742,..),('neptune',49528,..)])", 3, "space", lambda P: P.vergleich(0, [("moon", 3475, "Mond", "3475 km"), ("earth", 12742, "Erde", "12'742 km"), ("neptune", 49528, "Neptun", "49'528 km")])),
 ("P.balken(t0, [343,1700,11200], ['Schall',..], ['Jet',..])", 3, "cold", lambda P: P.balken(0, [900, 7600, 28000], ["900 km/h", "7600", "28'000"], ["Jet", "X-15", "ISS"])),
 ("P.zeitstrahl(t0, [(t,'1957','Sputnik','sputnik',.3),..])", 4, "dusk", lambda P: P.zeitstrahl(0, [(.5, "1957", "Sputnik", "sputnik", .42), (1.5, "1969", "Mondlandung", "lander", .55), (2.5, "2021", "Webb", "webb", .42)])),
 ("P.umlauf(x,y,'sun',90,[('earth',300,40,.2,.1),..])", 1.2, "deep", lambda P: P.umlauf(540, 760, "sun", 105, [("mercury", 190, 20, .3, .1), ("earth", 310, 40, .15, .6), ("mars", 430, 30, .1, .2)])),
 ("P.reise(t0,t1,(200,1000),(850,480),'rakete_flug')", 1.1, "space", lambda P: (P.planet("earth", 210, 1010, 150), P.planet("mars", 860, 470, 110), P.reise(0, 2, (210, 1000), (860, 470), "rakete_flug", .5))),
 ("P.fuellen(t0,x,y,R,90,'earth')  nach P.planet(...)", 3, "teal", lambda P: (P.planet("jupiter", 540, 740, 400, lon=20), P.fuellen(0, 540, 740, 370, 90, "earth"))),
 ("P.gegen(t0,('Klein','blau'),('Riesig','orange'))", 2, "rose", lambda P: (P.planet("exo_schwarz", 290, 760, 150), P.planet("exo_heiss", 790, 760, 220), P.gegen(0, ("TrES-2b", "blau"), ("KELT-9b", "orange")))),
 ("P.skala(t0,[(0,'-273 °C'),..], zeiger=.7)", 2, "cold", lambda P: (P.planet("venus", 400, 760, 270), P.skala(0, [(0, "0 °C"), (.33, "100 °C"), (.66, "327 °C"), (1, "464 °C")], .8, x=930))),
 ("P.countdown(t0,3,1.0,ende='START!')", 1.3, "gold", lambda P: P.countdown(0, 3, 1.)),
 ("P.figur('astronaut_wave',x,y,boden='boden_mond')  P.blase('Hallo!',x,y)", 1, "space", lambda P: (P.figur("astronaut_wave", 420, 1060, 1.0, boden="boden_mond"), P.blase("Hallo\nErde!", 760, 560, 62))),
 ("P.tag('Text',x,y,farbe='gruen')  in 9 Farben", 1, "deep", lambda P: [P.tag(f, 300 + 480 * (i % 2), 330 + 170 * (i // 2), 58, f) for i, f in enumerate(B.FARBE)]),
 ("P.stempel('GEHEIM',x,y,t0)", .4, "dusk", lambda P: (P.p("zeitung", 540, 740, 1.3), P.stempel("GEHEIM", 560, 760, 0))),
 ("P.bildschirm(t0,x,y,w,h,lambda P: ...)", 1, "cold", lambda P: P.bildschirm(0, 540, 720, 800, 560, lambda Q: (Q.planet("mars", 540, 760, 230), Q.label("LIVE", 230, 500, 44, (255, 90, 80))))),
 ("P.regen('muenze',t0,t1)", 1.6, "gold", lambda P: P.regen("muenze", 0, 2.4, 30, .32)),
 ("P.galaxie('galaxie',x,y,R)", 1, "deep", lambda P: P.galaxie("galaxie", 540, 740, 500)), ("P.nebel('nebel_rosa',x,y,R)", 1, "deep", lambda P: P.nebel("nebel_rosa", 540, 740, 480)),
 ("P.p('schwarzes_loch',x,y,1.1,sh=0)", 1, "space", lambda P: P.p("schwarzes_loch", 540, 740, 1.15, sh=0)), ("P.ablauf('nova',x,y,1.1,t0)", .6, "deep", lambda P: P.ablauf("nova", 540, 740, 1.15, 0)),
 ("P.sonne(x,y,R,'stern_blau')", 1, "deep", lambda P: (P.sonne(330, 620, 150, "stern_blau"), P.sonne(740, 930, 170, "sun"))), ("P.pulsar(x,y,R)", .35, "deep", lambda P: P.pulsar(540, 740, 70)),
 ("P.komet(x,y,R,wi)", 1, "space", lambda P: P.komet(330, 960, 95, -40)), ("P.eintritt(x,y,R,wi)", 1, "dusk", lambda P: (P.eintritt(520, 880, 120, -70), P.p("kapsel", 520, 880, .52, sh=0))),
 ("P.magnetfeld(x,y,R)", 1, "cold", lambda P: (P.magnetfeld(540, 740, 170), P.planet("earth", 540, 740, 170))), ("P.polarlicht(x,y,w,h)", 1, "deep", lambda P: P.polarlicht(540, 620, 1100, 760))]
def bogen(zellen, sp, w, h, datei):
    z = [np.zeros((h, w, 3), np.uint8)] * (-len(zellen) % sp); a = zellen + z; cv2.imwrite(datei, np.vstack([np.hstack(a[i:i + sp]) for i in range(0, len(a), sp)]), [cv2.IMWRITE_JPEG_QUALITY, 84]); print(datei, len(zellen))
def text(im, s, y=16, g=.42): cv2.rectangle(im, (0, 0), (im.shape[1], 6 + 15 * (1 + len(s) // 46)), (20, 14, 22), -1); [cv2.putText(im, s[i * 46:i * 46 + 46], (4, y + 15 * i), 0, g, (255, 255, 255), 1, cv2.LINE_AA) for i in range(1 + len(s) // 46)]
if __name__ == "__main__":
    if teil == "bausteine":
        Z = []
        for s, t, th, fn in DEMO: im = cv2.resize(bild(fn, t, th)[180:1290], (340, 349), interpolation=cv2.INTER_AREA); text(im, s); Z.append(im)
        bogen(Z, 6, 340, 349, f"{HIER}/katalog_bausteine.jpg")
    elif teil == "planeten":
        Z = []
        for n in PL.PLANETS: im = np.full((600, 600, 3), (60, 24, 24), np.uint8); big = np.full((S.H, S.W, 3), (60, 24, 24), np.uint8); S.planet(big, n, 540, 900, 230 if not PL.PLANETS[n].get("rings") else 125, lon=15); im = cv2.resize(big[600:1200, 240:840], (190, 190), interpolation=cv2.INTER_AREA); cv2.putText(im, n, (4, 15), 0, .45, (255, 255, 255), 1, cv2.LINE_AA); Z.append(im); PL._tex.pop(n, None)
        bogen(Z, 10, 190, 190, f"{HIER}/katalog_planeten.jpg")
    else:
        rollen = open(os.path.join(S.BL, "lager", "a_figuren.py")).read(); import re; RO = re.findall(r"^ ?'(\w+)': dict\(skin", rollen, re.M) + re.findall(r"\), '(\w+)': dict\(skin", rollen); da = sorted({f.rsplit(".", 1)[0] for f in os.listdir(S.PLIB) if f.endswith(".json")}); fig = lambda n: any(n.startswith(r + "_") for r in RO) or n.startswith("ap_"); Z = []; N_ = [n for n in da if fig(n) == (teil == "figuren") and not n.startswith(("pill_", "bar_", "gl_"))]
        for n in N_:
            m = S.prop(n); sp = m["spr"][min(6, m["n"] - 1)]; im = np.full((S.H, S.W, 3), (60, 24, 24), np.uint8); S.blit(im, sp, 100, 108, 176 / max(sp.w, sp.h)); im = im[0:200, 0:200].copy(); cv2.putText(im, n, (3, 12), 0, .38 if len(n) < 24 else .30, (255, 255, 255), 1, cv2.LINE_AA); Z.append(im); S._props.pop(n, None)
        for i in range(0, len(Z), 90): bogen(Z[i:i + 90], 10, 200, 200, f"{HIER}/katalog_{teil}{i // 90 + 1}.jpg")
