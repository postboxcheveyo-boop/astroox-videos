"""planeten-k5: Regie im 3D-Look v2 (Geruest aus new3d.py). Bausteine: scenes/README.md, katalog_ablaeufe.jpg, katalog_bausteine.jpg"""
import math, bausteine, ablaeufe
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
sn, cs = math.sin, math.cos

def direct(V):
    Z = worte(V); T = V.dur     # Z["hook"]("Wort") = Zeit des Wortes, Z["hook"][1] = Anfang Zeile 1, .a/.z = Szene von/bis

    def titan(P, t, oxi):     # 0.00 - 20.36  (20.4 s)
        h = Z["titan"]
        # [0] helmut: Titan@0.45 kreist@0.89 um@1.32 den@1.40 Saturn.@1.54 Und@2.20 er@2.71 hat@2.85 etwas,@3.00 das@3.43 kein@3.58 anderer@3.94 Mond@4.27 hat:@4.63 eine@5.11 dicke@5.47 Lufthülle.@5.83
        # [1] helmut: Der@7.45 Druck@7.60 am@7.82 Boden@7.96 ist@8.32 nur@8.47 anderthalbmal@8.80 so@9.42 stark@9.56 wie@9.85 bei@10.00 uns.@10.14 Das@10.72 spürst@10.94 du@11.23 auch@11.38 in@11.60 5@11.74 Metern@12.03 Wassertiefe.@12.36
        # [2] helmut: Zum@14.03 ersten@14.32 Mal@14.68 stehst@14.97 du@15.26 auf@15.41 festem@15.55 Boden,@15.99 und@16.68 der@17.01 Druck@17.15 stimmt.@17.44 Ganz@18.10 ohne@18.46 Druckanzug.@18.68
        Q = P.teil(h.a, h[1] - .1, None, "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Lufthülle"), inn="drop")
            Q.word("LUFTHÜLLE", 540, 420, 150, h("Lufthülle") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("anderthalbmal"), inn="drop")
            Q.word("ANDERTHALBMAL", 540, 420, 150, h("anderthalbmal") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, None, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Druckanzug"), inn="drop")
            Q.word("DRUCKANZUG", 540, 420, 150, h("Druckanzug") - .1, None, "cream", .03, "pop")
        oxi()

    def flug(P, t, oxi):     # 20.36 - 51.80  (31.4 s)
        h = Z["flug"]
        # [0] helmut: Und@20.88 du@21.03 bist@21.18 so@21.39 leicht,@21.61 dass@22.12 du@22.27 mit@22.41 Flügeln@22.56 an@22.99 den@23.10 Armen@23.28 losfliegen@23.58 könntest.@24.16 Mit@24.88 deiner@25.07 eigenen@25.39 Kraft.@25.83
        # [1] helmut: Zwei@27.36 Dinge@27.65 fehlen:@27.94 Sauerstoff@28.67 und@29.54 eine@29.76 Heizung.@29.98 Draussen@30.74 sind@31.21 es@31.43 -179@31.65 Grad.@33.03
        # [2] helmut: Mit@34.40 Atemmaske@34.62 und@35.35 einem@35.46 dicken,@35.81 geheizten@36.10 Anzug@36.59 könntest@37.10 du@37.39 hier@37.51 spazieren@37.64 gehen.@38.19 Aber@38.77 Oxi@39.06 hat@39.50 nur@39.75 seinen@39.93 Ballon.@40.22
        # [3] helmut: Gibt@41.62 es@41.84 einen@41.99 Ort,@42.21 an@42.53 dem@42.64 du@42.79 nicht@42.93 einmal@43.22 eine@43.52 Heizung@43.73 brauchst?@44.17 Ja.@44.97 Und@45.55 wir@45.84 waren@46.10 schon@46.32 dort.@46.53
        # [4] oxi: Ich@47.84 bin@48.08 ein@48.24 Vogel!@48.48 Ein@49.36 kalter@49.68 Vogel!@50.16
        Q = P.teil(h.a, h[1] - .1, None, "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("losfliegen"), inn="drop")
            Q.word("LOSFLIEGEN", 540, 420, 150, h("losfliegen") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Sauerstoff"), inn="drop")
            Q.word("SAUERSTOFF", 540, 420, 150, h("Sauerstoff") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, h[3] - .1, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Atemmaske"), inn="drop")
            Q.word("ATEMMASKE", 540, 420, 150, h("Atemmaske") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[3] - .1, None, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("brauchst"), inn="drop")
            Q.word("BRAUCHST", 540, 420, 150, h("brauchst") - .1, None, "cream", .03, "pop")
        oxi()

    def wolken(P, t, oxi):     # 51.80 - 72.13  (20.3 s)
        h = Z["wolken"]
        # [0] helmut: Zurück@52.32 zur@52.68 Venus.@52.90 Zum@53.63 Ofen.@53.85 Zum@54.50 letzten@54.79 Platz.@55.23
        # [1] helmut: Nur@56.54 landen@56.91 wir@57.22 diesmal@57.34 nicht.@57.71 Wir@58.22 bleiben@58.36 oben.@58.65 Rund@59.24 55@59.53 Kilometer@60.25 über@60.84 dem@61.05 Boden.@61.27
        # [2] helmut: Die@62.50 Temperatur@62.64 hier:@63.19 27@63.74 Grad.@64.54 Der@65.19 Druck:@65.34 etwa@65.84 wie@66.14 auf@66.28 einem@66.43 sehr@66.72 hohen@66.94 Berg.@67.30 T-Shirt-Wetter,@67.95 über@68.97 der@69.12 heissesten@69.34 Hölle@69.92 im@70.21 Sonnensystem.@70.43
        Q = P.teil(h.a, h[1] - .1, None, "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("letzten"), inn="drop")
            Q.word("LETZTEN", 540, 420, 150, h("letzten") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Kilometer"), inn="drop")
            Q.word("KILOMETER", 540, 420, 150, h("Kilometer") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, None, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("TShirtWetter"), inn="drop")
            Q.word("TSHIRTWETTER", 540, 420, 150, h("TShirtWetter") - .1, None, "cream", .03, "pop")
        oxi()

    def ballon(P, t, oxi):     # 72.13 - 106.00  (33.9 s)
        h = Z["ballon"]
        # [0] helmut: Zwei@72.65 Probleme@72.95 gibt@73.38 es@73.60 noch.@73.82 Du@74.25 fällst.@74.47 Und@75.20 du@75.56 kannst@75.71 nicht@75.98 atmen.@76.15
        # [1] helmut: Und@77.55 jetzt@77.76 holt@78.05 Oxi@78.27 seinen@78.64 Luftballon@78.93 hervor.@79.44
        # [2] helmut: Die@81.27 Luft@81.41 der@81.63 Venus@81.78 ist@82.21 fast@82.43 nur@82.72 Kohlendioxid.@82.94 Das@84.10 ist@84.32 rund@84.47 anderthalbmal@84.76 so@85.41 schwer@85.56 wie@85.85 unsere@85.99 Atemluft.@86.36 Ganz@87.23 normale@87.52 Luft@87.96 steigt@88.32 hier@88.61 also@88.83 nach@89.08 oben.@89.34 Wie@89.92 bei@90.07 uns@90.21 Helium.@90.54
        # [3] helmut: Ein@91.93 Ballon@92.15 voller@92.51 Atemluft@92.88 würde@93.46 dich@93.72 tragen.@93.89 Er@94.55 müsste@94.69 nur@94.98 gut@95.20 8@95.49 Meter@95.71 gross@96.08 sein.@96.44 So@96.88 hoch@97.02 wie@97.24 ein@97.38 Haus.@97.49
        # [4] helmut: Und@98.75 aus@98.90 demselben@99.08 Ballon@99.48 könntest@99.91 du@100.24 atmen.@100.35 Ein@101.08 Ding@101.37 löst@101.62 beide@102.02 Probleme.@102.31
        # [5] oxi: Von@103.75 wegen@104.15 dumm!@104.63
        Q = P.teil(h.a, h[1] - .1, None, "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Probleme"), inn="drop")
            Q.word("PROBLEME", 540, 420, 150, h("Probleme") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Luftballon"), inn="drop")
            Q.word("LUFTBALLON", 540, 420, 150, h("Luftballon") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, h[3] - .1, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("anderthalbmal"), inn="drop")
            Q.word("ANDERTHALBMAL", 540, 420, 150, h("anderthalbmal") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[3] - .1, h[4] - .1, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Atemluft"), inn="drop")
            Q.word("ATEMLUFT", 540, 420, 150, h("Atemluft") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[4] - .1, None, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("demselben"), inn="drop")
            Q.word("DEMSELBEN", 540, 420, 150, h("demselben") - .1, None, "cream", .03, "pop")
        oxi()

    return dict(
        mood="mysterious_2", counter=None, theme=dict(titan="space", flug="dusk", wolken="cold", ballon="rose"), trans=dict(flug="zoom", wolken="left", ballon="up"),
        scenes=dict(titan=titan, flug=flug, wolken=wolken, ballon=ballon),
        cam=[(0, (0, 0, 1.0))], shake=[], blur=[], warp=[(.05, .5)], flash=[],
        # Oxi: (zeit, platz, pose, gesicht, dict(zu=(x, y), huepf=True)); seine eigenen Saetze kommen von selbst gross ins Bild
        oxi=oxi_plan(V, [(Z["titan"].a, "links", "side", "happy"),
                         (Z["titan"][1], None, "think", "think"),
                         (Z["titan"][2], None, "shock", "wow"),
                         (Z["flug"].a, "rechts", "shock", "think"),
                         (Z["flug"][1], None, "pointL", "wow"),
                         (Z["flug"][2], None, "up", "joy"),
                         (Z["flug"][3], None, "hold", "happy"),
                         (Z["wolken"].a, "links", "up", "wow"),
                         (Z["wolken"][1], None, "hold", "joy"),
                         (Z["wolken"][2], None, "side", "happy"),
                         (Z["ballon"].a, "rechts", "sideL", "joy"),
                         (Z["ballon"][1], None, "think", "happy"),
                         (Z["ballon"][2], None, "shock", "think"),
                         (Z["ballon"][3], None, "pointL", "wow"),
                         (Z["ballon"][4], None, "up", "joy")],
                     hops=[], spins=[(T - 1.2, .8)]),
        sfx=ton("planeten-k5", dazu=[(.02, "whoosh", .30)]))     # nach der Regie: python3 ablaeufe.py ton planeten-k5
