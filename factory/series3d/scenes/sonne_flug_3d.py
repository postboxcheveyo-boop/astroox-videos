"""sonne-flug-3d: Regie im 3D-Look v2 (Geruest aus new3d.py). Bausteine: scenes/README.md, katalog_ablaeufe.jpg, katalog_bausteine.jpg"""
import math, bausteine, ablaeufe
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
sn, cs = math.sin, math.cos

def direct(V):
    Z = worte(V); T = V.dur     # Z["hook"]("Wort") = Zeit des Wortes, Z["hook"][1] = Anfang Zeile 1, .a/.z = Szene von/bis

    def hook(P, t, oxi):     # 0.00 - 7.38  (7.4 s)
        h = Z["hook"]
        # [0] helmut: Die@0.25 Erde@0.47 rast@0.83 davon,@1.27 mit@1.92 dir@2.18 an@2.36 Bord.@2.47 Und@3.09 niemand@3.45 kann@3.81 bremsen.@3.96
        # [1] helmut: Die@4.97 Sonne@5.19 ist@5.48 weg.@5.62 Wo@6.20 kommen@6.35 wir@6.57 an?@6.71
        Q = P.teil(h.a, h[1] - .1, None, "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("niemand"), inn="drop")
            Q.word("NIEMAND", 540, 420, 150, h("niemand") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, None, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("kommen"), inn="drop")
            Q.word("KOMMEN", 540, 420, 150, h("kommen") - .1, None, "cream", .03, "pop")
        oxi()

    def los(P, t, oxi):     # 7.38 - 18.18  (10.8 s)
        h = Z["los"]
        # [0] helmut: Ohne@7.70 Sonne@8.06 würde@8.43 die@8.72 Erde@8.86 einfach@9.19 davonfliegen.@9.59 Mit@10.68 über@10.83 100'000@11.08 Kilometern@11.84 pro@12.43 Stunde.@12.57
        # [1] helmut: Wie@13.54 beim@13.73 Hammerwurf:@13.98 Lässt@14.89 der@15.14 Werfer@15.29 los,@15.69 fliegt@16.05 der@16.31 Hammer@16.45 geradeaus.@16.78
        Q = P.teil(h.a, h[1] - .1, None, "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("davonfliegen"), inn="drop")
            Q.word("DAVONFLIEGEN", 540, 420, 150, h("davonfliegen") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, None, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Hammerwurf"), inn="drop")
            Q.word("HAMMERWURF", 540, 420, 150, h("Hammerwurf") - .1, None, "cream", .03, "pop")
        oxi()

    def spueren(P, t, oxi):     # 18.18 - 26.41  (8.2 s)
        h = Z["spueren"]
        # [0] oxi: Hilfe!@18.43 Wo@19.31 ist@19.55 hier@19.67 die@19.83 Bremse?!@19.95
        # [1] helmut: Vom@21.01 Tempo@21.23 würdest@21.59 du@21.92 nichts@22.10 spüren.@22.39 So@23.30 schnell@23.48 sind@23.77 wir@23.99 schon@24.06 heute,@24.28 nur@24.94 im@25.23 Kreis.@25.37
        Q = P.teil(h.a, None, None, "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("würdest"), inn="drop")
            Q.word("WÜRDEST", 540, 420, 150, h("würdest") - .1, None, "cream", .03, "pop")
        oxi()

    def mond(P, t, oxi):     # 26.41 - 33.23  (6.8 s)
        h = Z["mond"]
        # [0] helmut: Der@26.74 Mond@26.88 aber@27.25 bleibt@27.61 bei@27.97 uns.@28.12 Er@28.68 fliegt@28.77 einfach@29.03 mit.@29.46
        # [1] oxi: He,@30.33 Mond!@30.89 Fahrkarte,@31.61 bitte!@32.25
        Q = P.teil(h.a, None, None, "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("einfach"), inn="drop")
            Q.word("EINFACH", 540, 420, 150, h("einfach") - .1, None, "cream", .03, "pop")
        oxi()

    def ziel(P, t, oxi):     # 33.23 - 43.86  (10.6 s)
        h = Z["ziel"]
        # [0] helmut: Nur:@33.56 Fängt@34.28 uns@34.61 irgendwo@34.79 ein@35.30 neuer@35.45 Stern@35.81 auf?@36.17
        # [1] helmut: Wohin@37.17 wir@37.42 fliegen,@37.60 bestimmt@38.15 das@38.48 Datum:@38.62 Ende@39.35 Januar@39.64 Richtung@40.15 Sternbild@40.51 Waage,@41.02 Ende@41.75 Juli@42.04 in@42.48 die@42.58 Gegenrichtung.@42.69
        Q = P.teil(h.a, h[1] - .1, None, "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("irgendwo"), inn="drop")
            Q.word("IRGENDWO", 540, 420, 150, h("irgendwo") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, None, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Gegenrichtung"), inn="drop")
            Q.word("GEGENRICHTUNG", 540, 420, 150, h("Gegenrichtung") - .1, None, "cream", .03, "pop")
        oxi()

    def voyager(P, t, oxi):     # 43.86 - 49.95  (6.1 s)
        h = Z["voyager"]
        # [0] helmut: Nach@44.19 gut@44.37 60@44.62 Jahren@45.06 sind@45.46 wir@45.64 weiter@45.79 draussen@46.15 als@46.59 Voyager@46.80 1,@47.31 die@47.79 fernste@47.97 Sonde@48.40 der@48.73 Menschheit.@48.84
        Q = P.teil(h.a, None, None, "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Menschheit"), inn="drop")
            Q.word("MENSCHHEIT", 540, 420, 150, h("Menschheit") - .1, None, "cream", .03, "pop")
        oxi()

    def proxima(P, t, oxi):     # 49.95 - 60.08  (10.1 s)
        h = Z["proxima"]
        # [0] helmut: Bis@50.28 zum@50.41 nächsten@50.66 Stern@51.03 wären@51.46 wir@51.73 etwa@51.90 40'000@52.30 Jahre@53.10 unterwegs.@53.50
        # [1] helmut: Und@54.69 wahrscheinlich@54.81 würden@55.34 wir@55.56 einfach@55.78 an@56.11 ihm@56.22 vorbeifliegen.@56.36
        # [2] oxi: Halt!@57.78 Ich@58.50 will@58.74 aussteigen!@58.90
        Q = P.teil(h.a, h[1] - .1, None, "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("unterwegs"), inn="drop")
            Q.word("UNTERWEGS", 540, 420, 150, h("unterwegs") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, None, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("wahrscheinlich"), inn="drop")
            Q.word("WAHRSCHEINLICH", 540, 420, 150, h("wahrscheinlich") - .1, None, "cream", .03, "pop")
        oxi()

    def rogue(P, t, oxi):     # 60.08 - 68.06  (8.0 s)
        h = Z["rogue"]
        # [0] helmut: Die@60.40 Erde@60.54 wäre@60.84 dann@61.13 ein@61.38 Einzelgänger-Planet.@61.56 Von@62.98 denen@63.16 gibt@63.45 es@63.64 vielleicht@63.71 Milliarden.@64.14
        # [1] helmut: Und@65.37 eine@65.55 Endstation?@65.81 Gibt@66.90 es@67.11 nicht.@67.22
        Q = P.teil(h.a, h[1] - .1, None, "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("EinzelgängerPlanet"), inn="drop")
            Q.word("EINZELGÄNGERPLANET", 540, 420, 150, h("EinzelgängerPlanet") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, None, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Endstation"), inn="drop")
            Q.word("ENDSTATION", 540, 420, 150, h("Endstation") - .1, None, "cream", .03, "pop")
        oxi()

    def ende(P, t, oxi):     # 68.06 - 74.90  (6.8 s)
        h = Z["ende"]
        # [0] helmut: Zum@68.38 Glück@68.60 ist@68.82 die@68.96 Sonne@69.11 noch@69.40 da.@69.62 Mit@70.13 ihr@70.34 heisst@70.60 das@70.85 Ziel:@71.07 wieder@71.73 hier,@72.02 in@72.60 einem@72.82 Jahr.@73.11
        Q = P.teil(h.a, None, None, "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("heisst"), inn="drop")
            Q.word("HEISST", 540, 420, 150, h("heisst") - .1, None, "cream", .03, "pop")
        oxi()

    return dict(
        mood="mysterious", counter=None, theme=dict(hook="space", los="dusk", spueren="cold", mond="rose", ziel="teal", voyager="deep", proxima="gold", rogue="space", ende="dusk"), trans=dict(los="zoom", spueren="left", mond="up", ziel="right", voyager="zoom", proxima="left", rogue="down", ende="zoom"),
        scenes=dict(hook=hook, los=los, spueren=spueren, mond=mond, ziel=ziel, voyager=voyager, proxima=proxima, rogue=rogue, ende=ende),
        cam=[(0, (0, 0, 1.0))], shake=[], blur=[], warp=[(.05, .5)], flash=[],
        # Oxi: (zeit, platz, pose, gesicht, dict(zu=(x, y), huepf=True)); seine eigenen Saetze kommen von selbst gross ins Bild
        oxi=oxi_plan(V, [(Z["hook"].a, "links", "side", "happy"),
                         (Z["hook"][1], None, "think", "think"),
                         (Z["los"].a, "rechts", "shock", "think"),
                         (Z["los"][1], None, "pointL", "wow"),
                         (Z["spueren"].a, "links", "up", "wow"),
                         (Z["mond"].a, "rechts", "sideL", "joy"),
                         (Z["ziel"].a, "links", "shock", "happy"),
                         (Z["ziel"][1], None, "point", "think"),
                         (Z["voyager"].a, "rechts", "up", "think"),
                         (Z["proxima"].a, "links", "side", "wow"),
                         (Z["proxima"][1], None, "think", "joy"),
                         (Z["rogue"].a, "rechts", "shock", "joy"),
                         (Z["rogue"][1], None, "pointL", "happy"),
                         (Z["ende"].a, "links", "up", "happy")],
                     hops=[], spins=[(T - 1.2, .8)]),
        sfx=ton("sonne-flug-3d", dazu=[(.02, "whoosh", .30)]))     # nach der Regie: python3 ablaeufe.py ton sonne-flug-3d
