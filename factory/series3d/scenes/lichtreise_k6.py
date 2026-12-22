"""lichtreise-k6: Regie im 3D-Look v2 (Geruest aus new3d.py). Bausteine: scenes/README.md, katalog_ablaeufe.jpg, katalog_bausteine.jpg"""
import math, bausteine, ablaeufe
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
sn, cs = math.sin, math.cos

def direct(V):
    Z = worte(V); T = V.dur     # Z["hook"]("Wort") = Zeit des Wortes, Z["hook"][1] = Anfang Zeile 1, .a/.z = Szene von/bis

    def fazit(P, t, oxi):     # 0.00 - 21.86  (21.9 s)
        h = Z["fazit"]
        # [0] helmut: Also:@0.52 Erreichst@1.16 du@1.69 mit@1.81 Lichtgeschwindigkeit@1.99 jemals@3.17 den@3.52 Rand@3.70 des@3.93 Universums?@4.11
        # [1] helmut: Nein.@6.03 Und@6.74 das@6.82 liegt@6.89 nicht@7.02 nur@7.15 daran,@7.23 dass@7.43 der@7.79 Weg@8.05 so@8.32 lang@8.50 ist.@8.86
        # [2] helmut: Das@9.87 Universum@10.19 wird@11.15 grösser,@11.58 während@12.64 du@13.73 fliegst.@14.04 Der@15.36 Raum@15.38 zwischen@15.42 den@15.49 Galaxien@15.52 dehnt@15.59 sich@15.63 aus.@15.67 Und@15.80 zwar@15.89 immer@16.01 schneller.@16.16
        # [3] helmut: Wie@17.12 auf@17.50 einer@17.88 Rolltreppe,@18.51 die@19.88 dir@19.96 entgegenläuft@20.04 und@20.37 dabei@20.44 immer@20.57 mehr@20.70 Tempo@20.80 macht.@20.93
        Q = P.teil(h.a, h[1] - .1, None, "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Lichtgeschwindigkeit"), inn="drop")
            Q.word("LICHTGESCHWINDIGKEIT", 540, 420, 150, h("Lichtgeschwindigkeit") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("liegt"), inn="drop")
            Q.word("LIEGT", 540, 420, 150, h("liegt") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, h[3] - .1, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Universum"), inn="drop")
            Q.word("UNIVERSUM", 540, 420, 150, h("Universum") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[3] - .1, None, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("entgegenläuft"), inn="drop")
            Q.word("ENTGEGENLÄUFT", 540, 420, 150, h("entgegenläuft") - .1, None, "cream", .03, "pop")
        oxi()

    def rand(P, t, oxi):     # 21.86 - 63.90  (42.0 s)
        h = Z["rand"]
        # [0] helmut: Galaxien,@22.42 die@26.49 heute@26.53 weiter@26.60 als@26.68 rund@26.72 18@26.78 Milliarden@26.89 Lichtjahre@27.02 entfernt@27.16 sind,@27.27 erreichst@27.64 du@28.23 nie.@28.37 Nicht@28.66 einmal@28.76 mit@28.89 Lichtgeschwindigkeit.@28.95
        # [1] helmut: Das@30.14 sind@30.31 rund@30.54 94@30.76 Prozent@31.54 aller@31.94 Galaxien,@32.22 die@32.66 wir@32.83 heute@33.00 sehen@33.28 können.@33.56
        # [2] helmut: Und@34.98 den@35.03 Rand?@35.07 Den@35.20 gibt@35.26 es@35.34 vermutlich@35.38 gar@35.58 nicht.@35.64 Soweit@36.15 Forscher@36.25 wissen,@36.38 hat@36.55 das@36.68 Universum@36.81 keine@37.19 Kante,@37.40 an@37.95 die@38.34 du@38.92 klopfen@39.31 kannst.@40.68
        # [3] helmut: Und@42.61 noch@42.78 etwas@43.01 Verrücktes:@43.29 Je@44.20 näher@44.30 du@44.55 der@44.66 Lichtgeschwindigkeit@44.81 kommst,@45.83 desto@46.34 langsamer@46.67 tickt@47.27 deine@47.60 eigene@47.94 Uhr.@48.34 Bei@48.93 genau@49.10 Lichtgeschwindigkeit@49.38 bliebe@50.53 sie@50.87 sogar@51.04 ganz@51.33 stehen.@51.55
        # [4] helmut: Fast@52.56 so@52.79 schnell@52.91 wie@53.31 Licht@53.48 könntest@53.77 du@54.23 Andromeda@54.35 in@54.87 einem@54.98 Menschenleben@55.27 erreichen.@56.02 Doch@56.88 auf@57.13 der@57.32 Erde@57.51 wären@57.77 dann@58.08 2,5@58.33 Millionen@58.84 Jahre@59.41 vergangen.@59.72
        # [5] oxi: Dann@61.02 komm@61.29 ich@61.57 ja@61.77 viel@61.91 zu@62.18 spät@62.32 zum@62.59 Znacht!@62.79
        Q = P.teil(h.a, h[1] - .1, None, "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Lichtgeschwindigkeit"), inn="drop")
            Q.word("LICHTGESCHWINDIGKEIT", 540, 420, 150, h("Lichtgeschwindigkeit") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Galaxien"), inn="drop")
            Q.word("GALAXIEN", 540, 420, 150, h("Galaxien") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, h[3] - .1, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("vermutlich"), inn="drop")
            Q.word("VERMUTLICH", 540, 420, 150, h("vermutlich") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[3] - .1, h[4] - .1, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Lichtgeschwindigkeit"), inn="drop")
            Q.word("LICHTGESCHWINDIGKEIT", 540, 420, 150, h("Lichtgeschwindigkeit") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[4] - .1, None, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Menschenleben"), inn="drop")
            Q.word("MENSCHENLEBEN", 540, 420, 150, h("Menschenleben") - .1, None, "cream", .03, "pop")
        oxi()

    def ende(P, t, oxi):     # 63.90 - 88.53  (24.6 s)
        h = Z["ende"]
        # [0] helmut: Und@64.44 was@64.50 passiert,@64.56 wenn@64.81 du@65.19 in@65.38 Jupiter@65.57 fällst?@66.23 Das@67.12 Video@67.31 dazu@67.63 findest@67.89 du@68.34 hier.@68.47 Abonniere,@69.12 damit@69.77 du@70.02 nichts@70.12 verpasst.@70.42
        Q = P.teil(h.a, None, None, "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Abonniere"), inn="drop")
            Q.word("ABONNIERE", 540, 420, 150, h("Abonniere") - .1, None, "cream", .03, "pop")
        oxi()

    return dict(
        mood="mysterious", counter=None, theme=dict(fazit="space", rand="dusk", ende="cold"), trans=dict(rand="zoom", ende="left"),
        scenes=dict(fazit=fazit, rand=rand, ende=ende),
        cam=[(0, (0, 0, 1.0))], shake=[], blur=[], warp=[(.05, .5)], flash=[],
        # Oxi: (zeit, platz, pose, gesicht, dict(zu=(x, y), huepf=True)); seine eigenen Saetze kommen von selbst gross ins Bild
        oxi=oxi_plan(V, [(Z["fazit"].a, "links", "side", "happy"),
                         (Z["fazit"][1], None, "think", "think"),
                         (Z["fazit"][2], None, "shock", "wow"),
                         (Z["fazit"][3], None, "point", "joy"),
                         (Z["rand"].a, "rechts", "shock", "think"),
                         (Z["rand"][1], None, "pointL", "wow"),
                         (Z["rand"][2], None, "up", "joy"),
                         (Z["rand"][3], None, "hold", "happy"),
                         (Z["rand"][4], None, "sideL", "think"),
                         (Z["ende"].a, "links", "up", "wow")],
                     hops=[], spins=[(T - 1.2, .8)]),
        sfx=ton("lichtreise-k6", dazu=[(.02, "whoosh", .30)]))     # nach der Regie: python3 ablaeufe.py ton lichtreise-k6
