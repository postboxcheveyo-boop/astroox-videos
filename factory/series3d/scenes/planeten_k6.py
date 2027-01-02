"""planeten-k6: Regie im 3D-Look v2 (Geruest aus new3d.py). Bausteine: scenes/README.md, katalog_ablaeufe.jpg, katalog_bausteine.jpg"""
import math, bausteine, ablaeufe
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
sn, cs = math.sin, math.cos

def direct(V):
    Z = worte(V); T = V.dur     # Z["hook"]("Wort") = Zeit des Wortes, Z["hook"][1] = Anfang Zeile 1, .a/.z = Szene von/bis

    def beweis(P, t, oxi):     # 0.00 - 19.73  (19.7 s)
        h = Z["beweis"]
        # [0] helmut: Ballone@0.52 sind@1.00 dort@1.14 wirklich@1.40 schon@1.72 geflogen.@1.91 1985,@2.71 aus@4.23 zwei@4.45 sowjetischen@4.74 Sonden.@5.40 Gefüllt@6.05 mit@6.63 Helium.@6.78
        # [1] helmut: 46@8.26 Stunden@8.99 lang@9.46 funkten@9.64 sie@10.08 aus@10.23 den@10.37 Wolken@10.52 der@10.88 Venus.@11.03 Mit@11.75 Atemluft@11.97 und@12.63 einem@12.74 Menschen@12.99 hat@13.50 es@13.64 noch@13.79 niemand@13.94 versucht.@14.23 Und@14.95 die@15.24 Sache@15.46 hat@15.75 einen@15.86 Haken:@16.12 Diese@16.77 Wolken@17.06 sind@17.50 nicht@17.79 aus@18.12 Wasser.@18.26
        Q = P.teil(h.a, h[1] - .1, None, "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("sowjetischen"), inn="drop")
            Q.word("SOWJETISCHEN", 540, 420, 150, h("sowjetischen") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, None, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Atemluft"), inn="drop")
            Q.word("ATEMLUFT", 540, 420, 150, h("Atemluft") - .1, None, "cream", .03, "pop")
        oxi()

    def fazit(P, t, oxi):     # 19.73 - 56.42  (36.7 s)
        h = Z["fazit"]
        # [0] helmut: Also:@20.26 Wo@21.06 überlebst@21.27 du@21.78 ohne@22.00 Raumanzug@22.29 am@22.95 längsten?@23.09
        # [1] helmut: Ganz@25.18 ohne@25.48 Hilfe@25.69 bleibt@26.13 dir@26.35 überall@26.64 höchstens@27.00 etwa@27.51 eine@27.88 Minute.@28.09
        # [2] helmut: Aber@29.46 mit@29.75 einem@29.87 Ballon@30.04 voll@30.41 Luft@30.62 werden@30.99 daraus@31.25 Stunden.@31.57 Vielleicht@32.30 sogar@32.70 Tage.@33.02 Und@33.75 zwar@33.93 ausgerechnet@34.26 auf@34.99 der@35.13 Venus.@35.28
        # [3] helmut: Nur@36.76 das@36.90 T-Shirt@37.12 reicht@37.63 doch@37.92 nicht.@38.03 Die@38.58 Wolken@38.72 bestehen@39.08 aus@39.52 Schwefelsäure.@39.63 Du@40.68 brauchst@40.83 eine@41.17 Maske@41.34 und@41.78 Kleidung,@41.99 die@42.50 Säure@42.65 aushält.@42.98 Aber@43.81 keinen@44.18 Druckanzug.@44.54
        # [4] helmut: Der@46.19 beste@46.48 Ort@46.70 da@46.91 draussen@47.06 ist@47.60 also@47.79 eine@48.15 Säurewolke.@48.44 Der@49.46 beste@49.60 von@50.00 allen@50.22 ist@50.40 der,@50.70 an@51.13 dem@51.28 du@51.42 gerade@51.60 atmest.@51.93
        # [5] oxi: Zu@53.54 Hause@53.82 ist@54.26 es@54.50 am@54.70 schönsten!@54.86
        Q = P.teil(h.a, h[1] - .1, None, "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("überlebst"), inn="drop")
            Q.word("ÜBERLEBST", 540, 420, 150, h("überlebst") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("höchstens"), inn="drop")
            Q.word("HÖCHSTENS", 540, 420, 150, h("höchstens") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, h[3] - .1, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("ausgerechnet"), inn="drop")
            Q.word("AUSGERECHNET", 540, 420, 150, h("ausgerechnet") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[3] - .1, h[4] - .1, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Schwefelsäure"), inn="drop")
            Q.word("SCHWEFELSÄURE", 540, 420, 150, h("Schwefelsäure") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[4] - .1, None, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Säurewolke"), inn="drop")
            Q.word("SÄUREWOLKE", 540, 420, 150, h("Säurewolke") - .1, None, "cream", .03, "pop")
        oxi()

    def ende(P, t, oxi):     # 56.42 - 82.50  (26.1 s)
        h = Z["ende"]
        # [0] helmut: Sind@56.94 dir@57.16 Planeten@57.30 zu@57.81 harmlos?@58.03 Hier@58.83 fällst@59.12 du@59.41 in@59.52 ein@59.63 Schwarzes@59.78 Loch.@60.36
        # [1] helmut: Und@61.51 mit@61.73 einem@61.87 Abo@62.09 bist@62.45 du@62.63 bei@62.74 Oxis@62.89 nächster@63.40 Reise@63.83 dabei.@64.13
        Q = P.teil(h.a, h[1] - .1, None, "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Schwarzes"), inn="drop")
            Q.word("SCHWARZES", 540, 420, 150, h("Schwarzes") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, None, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("nächster"), inn="drop")
            Q.word("NÄCHSTER", 540, 420, 150, h("nächster") - .1, None, "cream", .03, "pop")
        oxi()

    return dict(
        mood="mysterious", counter=None, theme=dict(beweis="space", fazit="dusk", ende="cold"), trans=dict(fazit="zoom", ende="left"),
        scenes=dict(beweis=beweis, fazit=fazit, ende=ende),
        cam=[(0, (0, 0, 1.0))], shake=[], blur=[], warp=[(.05, .5)], flash=[],
        # Oxi: (zeit, platz, pose, gesicht, dict(zu=(x, y), huepf=True)); seine eigenen Saetze kommen von selbst gross ins Bild
        oxi=oxi_plan(V, [(Z["beweis"].a, "links", "side", "happy"),
                         (Z["beweis"][1], None, "think", "think"),
                         (Z["fazit"].a, "rechts", "shock", "think"),
                         (Z["fazit"][1], None, "pointL", "wow"),
                         (Z["fazit"][2], None, "up", "joy"),
                         (Z["fazit"][3], None, "hold", "happy"),
                         (Z["fazit"][4], None, "sideL", "think"),
                         (Z["ende"].a, "links", "up", "wow"),
                         (Z["ende"][1], None, "hold", "joy")],
                     hops=[], spins=[(T - 1.2, .8)]),
        sfx=ton("planeten-k6", dazu=[(.02, "whoosh", .30)]))     # nach der Regie: python3 ablaeufe.py ton planeten-k6
