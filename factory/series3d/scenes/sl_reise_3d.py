"""sl-reise-3d: Regie im 3D-Look v2 (Geruest aus new3d.py). Bausteine: scenes/README.md, katalog_ablaeufe.jpg, katalog_bausteine.jpg"""
import math, bausteine, ablaeufe
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
sn, cs = math.sin, math.cos

def direct(V):
    Z = worte(V); T = V.dur     # Z["hook"]("Wort") = Zeit des Wortes, Z["hook"][1] = Anfang Zeile 1, .a/.z = Szene von/bis

    def hook(P, t, oxi):     # 0.00 - 9.21  (9.2 s)
        h = Z["hook"]
        # [0] helmut: Du@0.29 fällst@0.51 in@0.88 ein@1.02 Schwarzes@1.17 Loch.@1.68 Was@2.48 passiert@2.69 jetzt@3.06 mit@3.28 dir?@3.42
        # [1] helmut: Das@4.25 kommt@4.48 auf@4.83 die@5.05 Grösse@5.28 an.@5.70 Und@6.10 ausgerechnet@6.33 das@7.13 kleine@7.36 ist@7.77 schlimmer!@8.00
        Q = P.teil(h.a, h[1] - .1, None, "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Schwarzes"), inn="drop")
            Q.word("SCHWARZES", 540, 420, 150, h("Schwarzes") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, None, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("ausgerechnet"), inn="drop")
            Q.word("AUSGERECHNET", 540, 420, 150, h("ausgerechnet") - .1, None, "cream", .03, "pop")
        oxi()

    def klein(P, t, oxi):     # 9.21 - 22.09  (12.9 s)
        h = Z["klein"]
        # [0] helmut: Ist@9.51 es@9.65 klein,@9.91 zerreisst@10.53 es@11.00 dich@11.11 lange@11.33 vor@11.62 dem@11.83 Horizont.@11.98
        # [1] helmut: So@13.10 heisst@13.26 der@13.68 Rand,@13.90 hinter@14.44 dem@14.86 es@15.08 kein@15.24 Zurück@15.53 gibt.@15.95
        # [2] helmut: So@16.78 ein@16.94 kleines@17.17 Loch@17.65 ist@17.94 10@18.16 Sonnen@18.45 schwer,@18.86 aber@19.53 nur@19.82 60@20.04 Kilometer@20.52 breit.@21.14
        Q = P.teil(h.a, h[1] - .1, None, "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("zerreisst"), inn="drop")
            Q.word("ZERREISST", 540, 420, 150, h("zerreisst") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("heisst"), inn="drop")
            Q.word("HEISST", 540, 420, 150, h("heisst") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, None, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Kilometer"), inn="drop")
            Q.word("KILOMETER", 540, 420, 150, h("Kilometer") - .1, None, "cream", .03, "pop")
        oxi()

    def nudel(P, t, oxi):     # 22.09 - 35.64  (13.5 s)
        h = Z["nudel"]
        # [0] helmut: An@22.39 deinen@22.55 Füssen@22.97 zieht@23.39 es@23.74 viel@23.90 stärker@24.19 als@24.67 an@24.89 deinem@25.05 Kopf.@25.47
        # [1] helmut: Du@26.30 wirst@26.41 in@26.66 die@26.77 Länge@26.95 gezogen.@27.28 Wie@28.12 eine@28.30 Nudel.@28.55
        # [2] helmut: Forscher@29.45 nennen@29.85 das@30.11 wirklich@30.25 so:@30.62 Spaghettifizierung.@31.13
        # [3] oxi: Spaghetti-Oxi?@32.94 Nein@34.22 danke!@34.58
        Q = P.teil(h.a, h[1] - .1, None, "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("stärker"), inn="drop")
            Q.word("STÄRKER", 540, 420, 150, h("stärker") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("gezogen"), inn="drop")
            Q.word("GEZOGEN", 540, 420, 150, h("gezogen") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, None, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Spaghettifizierung"), inn="drop")
            Q.word("SPAGHETTIFIZIERUNG", 540, 420, 150, h("Spaghettifizierung") - .1, None, "cream", .03, "pop")
        oxi()

    def riese(P, t, oxi):     # 35.64 - 45.97  (10.3 s)
        h = Z["riese"]
        # [0] helmut: Ist@35.93 es@36.15 riesig,@36.29 gleitest@37.09 du@37.42 einfach@37.53 hindurch.@37.93 Und@38.62 merkst:@38.88 nichts.@39.64
        # [1] helmut: So@40.65 eines@40.81 sitzt@41.17 mitten@41.52 in@41.93 unserer@42.09 Milchstrasse:@42.58 4@43.63 Millionen@43.92 Sonnen@44.53 schwer.@44.95
        Q = P.teil(h.a, h[1] - .1, None, "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("gleitest"), inn="drop")
            Q.word("GLEITEST", 540, 420, 150, h("gleitest") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, None, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Milchstrasse"), inn="drop")
            Q.word("MILCHSTRASSE", 540, 420, 150, h("Milchstrasse") - .1, None, "cream", .03, "pop")
        oxi()

    def zurueck(P, t, oxi):     # 45.97 - 52.76  (6.8 s)
        h = Z["zurueck"]
        # [0] helmut: Doch@46.26 zurück@46.41 kommst@46.92 du@47.21 nie@47.35 mehr.@47.57 Nicht@48.15 einmal@48.37 Licht@48.63 schafft@48.92 das.@49.32
        # [1] oxi: Nie@50.00 mehr@50.28 zurück?@50.65 Ohne@51.43 mich!@51.79
        Q = P.teil(h.a, None, None, "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("schafft"), inn="drop")
            Q.word("SCHAFFT", 540, 420, 150, h("schafft") - .1, None, "cream", .03, "pop")
        oxi()

    def freunde(P, t, oxi):     # 52.76 - 64.92  (12.2 s)
        h = Z["freunde"]
        # [0] helmut: Deine@53.05 Freunde@53.34 sehen@53.78 dich@54.00 dabei@54.24 nie@54.51 ankommen.@54.72
        # [1] helmut: Denn@55.74 dein@56.03 Licht@56.31 braucht@56.67 immer@57.15 länger@57.50 bis@57.92 zu@58.14 ihnen.@58.30
        # [2] helmut: Für@59.20 sie@59.42 frierst@59.71 du@60.11 am@60.22 Rand@60.36 ein@60.73 und@61.16 verblasst.@61.31
        # [3] oxi: Hallo?@62.36 Hört@63.06 mich@63.42 jemand?@63.78
        Q = P.teil(h.a, h[1] - .1, None, "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("ankommen"), inn="drop")
            Q.word("ANKOMMEN", 540, 420, 150, h("ankommen") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("braucht"), inn="drop")
            Q.word("BRAUCHT", 540, 420, 150, h("braucht") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, None, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("verblasst"), inn="drop")
            Q.word("VERBLASST", 540, 420, 150, h("verblasst") - .1, None, "cream", .03, "pop")
        oxi()

    def ende(P, t, oxi):     # 64.92 - 76.70  (11.8 s)
        h = Z["ende"]
        # [0] helmut: Dabei@65.21 bist@65.48 du@65.61 in@65.72 Wahrheit@65.87 längst@66.45 hindurchgefallen.@66.85
        # [1] helmut: Und@67.97 rund@68.20 13@68.48 Sekunden@69.03 hinter@69.58 dem@69.99 Rand@70.22 wirst@70.50 du@70.86 auch@71.02 hier@71.30 zur@71.59 Nudel.@71.82
        # [2] oxi: Na@72.72 toll.@72.91 Doch@73.53 wieder@73.89 Spaghetti!@74.42
        Q = P.teil(h.a, h[1] - .1, None, "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("hindurchgefallen"), inn="drop")
            Q.word("HINDURCHGEFALLEN", 540, 420, 150, h("hindurchgefallen") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, None, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Sekunden"), inn="drop")
            Q.word("SEKUNDEN", 540, 420, 150, h("Sekunden") - .1, None, "cream", .03, "pop")
        oxi()

    return dict(
        mood="mysterious", counter=None, theme=dict(hook="space", klein="dusk", nudel="cold", riese="rose", zurueck="teal", freunde="deep", ende="gold"), trans=dict(klein="zoom", nudel="left", riese="up", zurueck="right", freunde="zoom", ende="left"),
        scenes=dict(hook=hook, klein=klein, nudel=nudel, riese=riese, zurueck=zurueck, freunde=freunde, ende=ende),
        cam=[(0, (0, 0, 1.0))], shake=[], blur=[], warp=[(.05, .5)], flash=[],
        # Oxi: (zeit, platz, pose, gesicht, dict(zu=(x, y), huepf=True)); seine eigenen Saetze kommen von selbst gross ins Bild
        oxi=oxi_plan(V, [(Z["hook"].a, "links", "side", "happy"),
                         (Z["hook"][1], None, "think", "think"),
                         (Z["klein"].a, "rechts", "shock", "think"),
                         (Z["klein"][1], None, "pointL", "wow"),
                         (Z["klein"][2], None, "up", "joy"),
                         (Z["nudel"].a, "links", "up", "wow"),
                         (Z["nudel"][1], None, "hold", "joy"),
                         (Z["nudel"][2], None, "side", "happy"),
                         (Z["riese"].a, "rechts", "sideL", "joy"),
                         (Z["riese"][1], None, "think", "happy"),
                         (Z["zurueck"].a, "links", "shock", "happy"),
                         (Z["freunde"].a, "rechts", "up", "think"),
                         (Z["freunde"][1], None, "hold", "wow"),
                         (Z["freunde"][2], None, "sideL", "joy"),
                         (Z["ende"].a, "links", "side", "wow"),
                         (Z["ende"][1], None, "think", "joy")],
                     hops=[], spins=[(T - 1.2, .8)]),
        sfx=ton("sl-reise-3d", dazu=[(.02, "whoosh", .30)]))     # nach der Regie: python3 ablaeufe.py ton sl-reise-3d
