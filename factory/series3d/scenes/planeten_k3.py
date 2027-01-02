"""planeten-k3: Regie im 3D-Look v2 (Geruest aus new3d.py). Bausteine: scenes/README.md, katalog_ablaeufe.jpg, katalog_bausteine.jpg"""
import math, bausteine, ablaeufe
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
sn, cs = math.sin, math.cos

def direct(V):
    Z = worte(V); T = V.dur     # Z["hook"]("Wort") = Zeit des Wortes, Z["hook"][1] = Anfang Zeile 1, .a/.z = Szene von/bis

    def jupiter(P, t, oxi):     # 0.00 - 18.04  (18.0 s)
        h = Z["jupiter"]
        # [0] helmut: Weiter@0.52 zu@0.96 den@1.10 Riesen.@1.32 Jupiter@2.27 hat@2.81 keinen@3.00 Boden.@3.36 Du@4.01 fällst.@4.23
        # [1] helmut: Wir@5.62 starten@5.77 dort,@6.17 wo@6.52 der@6.60 Druck@6.71 genau@7.08 so@7.44 stark@7.58 ist@7.95 wie@8.09 bei@8.24 dir@8.38 zu@8.53 Hause.@8.80 Ja,@9.40 diese@9.91 Stelle@10.20 gibt@10.49 es.@10.71 Mitten@11.22 in@11.66 den@11.80 Wolken.@11.95
        # [2] helmut: Und@13.30 hier@13.52 dreht@13.81 sich@14.06 die@14.21 Regel@14.32 um.@14.68 Jetzt@15.26 musst@15.66 du@15.99 die@16.21 Luft@16.32 anhalten!@16.57
        Q = P.teil(h.a, h[1] - .1, None, "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Jupiter"), inn="drop")
            Q.word("JUPITER", 540, 420, 150, h("Jupiter") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("starten"), inn="drop")
            Q.word("STARTEN", 540, 420, 150, h("starten") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, None, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("anhalten"), inn="drop")
            Q.word("ANHALTEN", 540, 420, 150, h("anhalten") - .1, None, "cream", .03, "pop")
        oxi()

    def atem(P, t, oxi):     # 18.04 - 49.36  (31.3 s)
        h = Z["atem"]
        # [0] helmut: Denn@18.57 rundherum@18.75 ist@19.29 fast@19.44 nur@19.80 Wasserstoff@20.02 und@20.67 Helium.@20.82 Atmest@21.62 du@21.98 das@22.13 ein,@22.35 bekommt@22.78 dein@23.04 Gehirn@23.22 keinen@23.58 Sauerstoff@23.95 mehr.@24.46
        # [1] helmut: Nach@25.61 rund@25.82 12@26.04 Sekunden@26.33 bist@26.91 du@27.10 weg.@27.21 Mit@27.86 angehaltener@28.15 Luft@28.66 schaffst@28.95 du@29.24 höchstens@29.34 etwa@29.75 eine@30.11 Minute.@30.33 Wenn@31.13 die@31.39 Kälte@31.57 dich@31.86 lässt.@32.04
        # [2] helmut: Denn@33.30 es@33.49 sind@33.60 -110@33.89 Grad.@35.05 Und@35.70 du@35.89 rast@36.00 mit@36.36 über@36.50 600@36.80 Kilometern@37.30 pro@37.89 Stunde@38.03 in@38.40 die@38.47 Tiefe.@38.61
        # [3] helmut: Trotzdem:@39.96 Der@40.76 grösste@40.98 Planet@41.41 schlägt@41.92 den@42.29 Mars.@42.51 Hättest@43.23 du@43.52 darauf@43.60 gewettet?@43.89
        # [4] oxi: Mmmh!@45.42 Mmmh!@46.42 Mmmmmh!@47.38
        Q = P.teil(h.a, h[1] - .1, None, "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Wasserstoff"), inn="drop")
            Q.word("WASSERSTOFF", 540, 420, 150, h("Wasserstoff") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("angehaltener"), inn="drop")
            Q.word("ANGEHALTENER", 540, 420, 150, h("angehaltener") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, h[3] - .1, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Kilometern"), inn="drop")
            Q.word("KILOMETERN", 540, 420, 150, h("Kilometern") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[3] - .1, None, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Trotzdem"), inn="drop")
            Q.word("TROTZDEM", 540, 420, 150, h("Trotzdem") - .1, None, "cream", .03, "pop")
        oxi()

    def saturn(P, t, oxi):     # 49.36 - 72.93  (23.6 s)
        h = Z["saturn"]
        # [0] helmut: Auf@49.88 Saturn@50.02 hast@50.58 du@50.72 die@50.82 schönste@51.01 Aussicht@51.48 im@51.92 Sonnensystem.@52.06 Die@53.01 Ringe@53.22 spannen@53.52 sich@53.84 quer@54.10 über@54.50 den@54.68 ganzen@54.82 Himmel.@55.26
        # [1] helmut: Auch@56.43 hier@56.61 fällst@56.87 du.@57.23 Auch@57.60 hier@57.85 hilft@58.10 nur@58.40 Luft@58.83 anhalten.@59.12 Aber@59.92 es@60.10 sind@60.21 schon@60.40 -140@60.65 Grad.@61.89
        # [2] helmut: Und@63.18 es@63.55 wird@63.73 noch@63.98 kälter.@64.20 Wie@65.07 kalt@65.29 muss@65.63 es@65.80 sein,@65.98 bis@66.24 sogar@66.36 Luft@66.67 flüssig@67.04 wird?@67.44
        # [3] oxi: Wow!@68.74 Wenn@69.70 du@69.90 noch@70.02 lebst:@70.26 Daumen@70.98 hoch!@71.38
        Q = P.teil(h.a, h[1] - .1, None, "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Sonnensystem"), inn="drop")
            Q.word("SONNENSYSTEM", 540, 420, 150, h("Sonnensystem") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("anhalten"), inn="drop")
            Q.word("ANHALTEN", 540, 420, 150, h("anhalten") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, None, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("flüssig"), inn="drop")
            Q.word("FLÜSSIG", 540, 420, 150, h("flüssig") - .1, None, "cream", .03, "pop")
        oxi()

    return dict(
        mood="mysterious", counter=None, theme=dict(jupiter="space", atem="dusk", saturn="cold"), trans=dict(atem="zoom", saturn="left"),
        scenes=dict(jupiter=jupiter, atem=atem, saturn=saturn),
        cam=[(0, (0, 0, 1.0))], shake=[], blur=[], warp=[(.05, .5)], flash=[],
        # Oxi: (zeit, platz, pose, gesicht, dict(zu=(x, y), huepf=True)); seine eigenen Saetze kommen von selbst gross ins Bild
        oxi=oxi_plan(V, [(Z["jupiter"].a, "links", "side", "happy"),
                         (Z["jupiter"][1], None, "think", "think"),
                         (Z["jupiter"][2], None, "shock", "wow"),
                         (Z["atem"].a, "rechts", "shock", "think"),
                         (Z["atem"][1], None, "pointL", "wow"),
                         (Z["atem"][2], None, "up", "joy"),
                         (Z["atem"][3], None, "hold", "happy"),
                         (Z["saturn"].a, "links", "up", "wow"),
                         (Z["saturn"][1], None, "hold", "joy"),
                         (Z["saturn"][2], None, "side", "happy")],
                     hops=[], spins=[(T - 1.2, .8)]),
        sfx=ton("planeten-k3", dazu=[(.02, "whoosh", .30)]))     # nach der Regie: python3 ablaeufe.py ton planeten-k3
