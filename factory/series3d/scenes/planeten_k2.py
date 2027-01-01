"""planeten-k2: Regie im 3D-Look v2 (Geruest aus new3d.py). Bausteine: scenes/README.md, katalog_ablaeufe.jpg, katalog_bausteine.jpg"""
import math, bausteine, ablaeufe, planeten_teile as PT
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
sn, cs = math.sin, math.cos

def direct(V):
    Z = worte(V); T = V.dur     # Z["hook"]("Wort") = Zeit des Wortes, Z["hook"][1] = Anfang Zeile 1, .a/.z = Szene von/bis

    def mars(P, t, oxi):     # 0.00 - 16.86  (16.9 s)
        h = Z["mars"]
        # [0] helmut: Der@0.52 Mars@0.67 sieht@1.07 freundlicher@1.32 aus.@1.83 Rote@2.41 Wüste,@2.78 blauer@3.43 Sonnenuntergang.@3.80 Am@4.81 Äquator@5.00 wird@5.50 der@5.69 Boden@5.83 mittags@6.12 manchmal@6.56 20@7.00 Grad@7.43 warm.@7.87
        # [1] helmut: Hier@8.95 müsste@9.17 es@9.42 doch@9.53 länger@9.67 gehen.@10.04 Stoppuhr@10.62 an!@11.17
        # [2] helmut: 10@12.84 bis@13.13 15@13.35 Sekunden.@13.79 Genau@14.52 wie@14.95 auf@15.10 dem@15.24 Merkur.@15.35
        Q = P.teil(h.a, h[1] - .1, None, "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Sonnenuntergang"), inn="drop")
            Q.word("SONNENUNTERGANG", 540, 420, 150, h("Sonnenuntergang") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Stoppuhr"), inn="drop")
            Q.word("STOPPUHR", 540, 420, 150, h("Stoppuhr") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, None, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Sekunden"), inn="drop")
            Q.word("SEKUNDEN", 540, 420, 150, h("Sekunden") - .1, None, "cream", .03, "pop")
        oxi()

    def luft(P, t, oxi):     # 16.86 - 41.83  (25.0 s)
        h = Z["luft"]
        # [0] helmut: Denn@17.38 die@17.60 Luft@17.67 auf@17.96 dem@18.11 Mars@18.25 ist@18.69 ein@18.83 Betrug.@18.98 Sie@19.78 ist@19.96 da,@20.22 aber@20.65 ihr@20.80 Druck@20.94 ist@21.23 über@21.45 100-mal@21.74 kleiner@22.40 als@22.76 bei@22.91 uns.@23.05
        # [1] helmut: So@24.33 wenig@24.55 hast@24.87 du@25.02 auf@25.13 der@25.27 Erde@25.42 erst@25.71 in@25.93 etwa@26.07 35@26.37 Kilometern@27.09 Höhe.@27.64 3-mal@28.22 so@28.77 hoch,@28.91 wie@29.13 ein@29.27 Flugzeug@29.42 fliegt.@29.93
        # [2] helmut: Dein@31.21 grösstes@31.43 Problem@31.86 ist@32.30 also@32.48 gar@32.66 nicht@32.81 die@32.95 Temperatur.@33.10 Es@34.04 ist@34.26 der@34.41 Druck.@34.55 Zu@35.21 wenig@35.43 davon,@35.72 und@36.30 du@36.41 bist@36.52 verloren.@36.73 Und@37.53 zu@37.83 viel?@38.04
        # [3] oxi: Ich@39.49 dachte,@39.69 der@40.05 ist@40.25 nett!@40.45
        Q = P.teil(h.a, h[1] - .1, None, "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("kleiner"), inn="drop")
            Q.word("KLEINER", 540, 420, 150, h("kleiner") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "zoom", "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Kilometern"), inn="drop")
            Q.word("KILOMETERN", 540, 420, 150, h("Kilometern") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, None, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Temperatur"), inn="drop")
            Q.word("TEMPERATUR", 540, 420, 150, h("Temperatur") - .1, None, "cream", .03, "pop")
        oxi()

    def venus(P, t, oxi):     # 41.83 - 62.30  (20.5 s)
        h = Z["venus"]
        # [0] helmut: Die@42.35 Venus@42.50 ist@42.94 fast@43.15 so@43.44 gross@43.59 wie@43.88 die@43.99 Erde.@44.10 Und@44.68 an@44.86 ihrem@44.97 Boden@45.19 hast@45.55 du@45.77 Druck@45.92 im@46.21 Überfluss.@46.43
        # [1] helmut: Er@47.91 ist@48.16 über@48.38 90-mal@48.63 so@49.29 stark@49.43 wie@49.73 hier.@49.87 So@50.53 viel@50.74 spürst@51.03 du@51.33 sonst@51.51 nur@51.80 in@51.98 gut@52.09 900@52.34 Metern@52.85 Tiefe@53.22 im@53.51 Meer.@53.73
        # [2] helmut: Dazu@54.87 kommen@55.31 rund@55.56 465@55.89 Grad.@57.13 Viel@57.85 heisser@58.14 als@58.51 jeder@58.73 Backofen.@59.09 Blei@59.93 würde@60.40 hier@60.66 schmelzen.@60.83
        Q = P.teil(h.a, h[1] - .1, None, "zoom")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Überfluss"), inn="drop")
            Q.word("ÜBERFLUSS", 540, 420, 150, h("Überfluss") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "links", "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("spürst"), inn="drop")
            Q.word("SPÜRST", 540, 420, 150, h("spürst") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, None, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("schmelzen"), inn="drop")
            Q.word("SCHMELZEN", 540, 420, 150, h("schmelzen") - .1, None, "cream", .03, "pop")
        oxi()

    def sonde(P, t, oxi):     # 62.30 - 84.80  (22.5 s)
        h = Z["sonde"]
        # [0] helmut: Selbst@62.75 Maschinen@63.22 geben@63.69 hier@63.96 schnell@64.13 auf.@64.49 Am@65.15 längsten@65.34 hielt@65.73 die@65.95 Sonde@66.06 Venera@66.38 13@66.82 durch:@67.33 2@67.98 Stunden@68.27 und@68.71 7@68.93 Minuten.@69.15
        # [1] helmut: Und@70.54 du?@70.79 Ein@71.26 paar@71.48 Sekunden,@71.63 höchstens.@72.35 So@73.30 heiss@73.52 ist@73.88 es@74.03 auf@74.21 keinem@74.39 anderen@74.75 Planeten.@75.15
        # [2] helmut: Letzter@76.49 Platz@76.86 für@77.18 die@77.29 Venus.@77.44 Vorerst.@78.31 Behalte@79.18 sie@79.69 im@79.80 Auge!@79.91
        # [3] oxi: Autsch!@81.58 Heiss,@82.46 heiss,@82.98 heiss!@83.42
        Q = P.teil(h.a, h[1] - .1, None, "rechts")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Maschinen"), inn="drop")
            Q.word("MASCHINEN", 540, 420, 150, h("Maschinen") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[1] - .1, h[2] - .1, "rechts", "links")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("höchstens"), inn="drop")
            Q.word("HÖCHSTENS", 540, 420, 150, h("höchstens") - .1, None, "cream", .03, "pop")
        Q = P.teil(h[2] - .1, None, "unten", "oben")
        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("Letzter"), inn="drop")
            Q.word("LETZTER", 540, 420, 150, h("Letzter") - .1, None, "cream", .03, "pop")
        oxi()

    return dict(
        mood="mysterious_2", counter=None, theme=dict(mars="space", luft="dusk", venus="cold", sonde="rose"), trans=dict(luft="zoom", venus="left", sonde="up"),
        scenes=dict(mars=mars, luft=luft, venus=venus, sonde=sonde),
        cam=[(0, (0, 0, 1.0))], shake=[], blur=[], warp=[(.05, .5)], flash=[],
        # Oxi: (zeit, platz, pose, gesicht, dict(zu=(x, y), huepf=True)); seine eigenen Saetze kommen von selbst gross ins Bild
        oxi=oxi_plan(V, [(Z["mars"].a, "links", "side", "happy"),
                         (Z["mars"][1], None, "think", "think"),
                         (Z["mars"][2], None, "shock", "wow"),
                         (Z["luft"].a, "rechts", "shock", "think"),
                         (Z["luft"][1], None, "pointL", "wow"),
                         (Z["luft"][2], None, "up", "joy"),
                         (Z["venus"].a, "links", "up", "wow"),
                         (Z["venus"][1], None, "hold", "joy"),
                         (Z["venus"][2], None, "side", "happy"),
                         (Z["sonde"].a, "rechts", "sideL", "joy"),
                         (Z["sonde"][1], None, "think", "happy"),
                         (Z["sonde"][2], None, "shock", "think")],
                     hops=[], spins=[(T - 1.2, .8)]),
        sfx=ton("planeten-k2", dazu=[(.02, "whoosh", .30)]))     # nach der Regie: python3 ablaeufe.py ton planeten-k2
