"""Regie-Geruest: python3 new3d.py <name> [--fakten] [--neu]   (nach mk3d.py)
Schreibt scenes/<name>.py: Szenen in Abschnitte geteilt (P.teil), Wortzeiten als Kommentar, Oxi-Regie, Uebergaenge, Farben, Ton aus dem Bild. Laeuft sofort; danach nur noch die Bildideen einsetzen (TODO).
Die Szenen-Schluessel im Text bestimmen, was vorbereitet ist (STRATEGIE.md, Formate):
  Extremtest              hook, da, stufe1, stufe2, stufe3, stufe4, wende, ende     -> laufende Anzeige + Umgebung wird schlimmer
  Unglaublich, aber wahr  hook, ort, spur1, spur2, loesung, ende                    -> Steckbrief, falsche Spuren mit Stempel, Enthuellung
  alles andere / Umbau    eigene Schluessel                                         -> leere Abschnitte"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import engine_time as ET
n = sys.argv[1]; V = ET.Timeline(n); f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scenes", n.replace("-", "_") + ".py"); TH = ["space", "dusk", "cold", "rose", "teal", "deep", "gold"]; TR = ["zoom", "left", "up", "right", "zoom", "left", "down"]
if os.path.exists(f) and "--neu" not in sys.argv: sys.exit(f"{f} gibt es schon (--neu ueberschreibt)")
K = [c["key"] for c in V.scenes]; id_ = lambda k: re.sub(r"\W", "_", k) + ("_" if k in ("ort", "ton", "worte") else ""); q = '"'; clean = lambda x: re.sub(r"[^\w'äöüÄÖÜß]", "", x); fakten = "--fakten" in sys.argv
stf = [k for k in K if k.startswith("stufe")]; body, plan = [], []; RE = ["rechts", "unten", "zoom", "links"]; RA = ["links", "oben", "zoom", "rechts"]; POSE = [("sideL", "side"), ("think", "think"), ("shock", "shock"), ("pointL", "point"), ("up", "up"), ("hold", "hold")]; GES = ["happy", "think", "wow", "joy"]
if stf: body.append("    STUFEN = [(Z[%s].a + .3, 0)%s]     # TODO: echte Werte je Stufe (Zeit = Wort mit der Zahl), z. B. (Z[\"stufe1\"](\"40\"), -40)" % (q + (K[1] if len(K) > 1 else K[0]) + q, "".join(f", (Z[{q}{k}{q}].a + 1.6, {(i + 1) * 100})" for i, k in enumerate(stf))) + "\n    test = lambda P: P.anzeige(STUFEN, \"°C\")     # TODO: Einheit; Art der Umgebung unten: kaelte hitze druck dunkel sturm\n")
for i, c in enumerate(V.scenes):
    k = c["key"]; h = f'Z["{k}"]'; body.append(f'    def {id_(k)}(P, t, oxi):     # {c["start"]:.2f} - {c["end"]:.2f}  ({c["end"] - c["start"]:.1f} s)\n        h = {h}'); L = [(j, l) for j, l in enumerate(c["lines"]) if l["speaker"] != "oxi"] or [(0, c["lines"][0])]
    for j, l in enumerate(c["lines"]): body.append(f'        # [{j}] {l["speaker"]}: ' + " ".join(f"{w[0]}@{l['t0'] + w[1]:.2f}" for w in l["words"]))
    if k == "ort": body.append('        P.steckbrief(h.a + .3, "Ortsname", "Jahr", 8.5, 47.4, t1=None)     # TODO: Laenge, Breite, t_jahr=h("1983"); danach die Person: P.figur(...)')
    elif k.startswith("loesung"): body.append('        P.silhouette("raumhelm", 540, 700, 1., t_auf=h[0] + 1.2)     # TODO: das Ding, das alles erklaert; t_auf = das Wort')
    else:
        for m, (j, l) in enumerate(L):
            a = "h.a" if m == 0 else f"h[{j}] - .1"; b = f"h[{L[m + 1][0]}] - .1" if m + 1 < len(L) else "None"; rein = "None" if m == 0 else f'"{RE[(i + m) % 4]}"'; wort = max((clean(w[0]) for w in l["words"]), key=len)
            body.append(f'        Q = P.teil({a}, {b}, {rein}, "{RA[(i + m) % 4]}")\n        if Q:     # TODO: 1-3 Bildideen genau auf den Woertern, z. B. Q.p("requisite", 540, 760, 1., h("{wort}"), inn="drop")\n            ' + ("pass     # Schrift erst NACH P.extrem zeichnen, sonst liegt Schnee darueber" if k in stf or k == "wende" and stf else f'Q.word("{wort.upper()}", 540, 420, 150, h("{wort}") - .1, None, "cream", .03, "pop")'))
    if k.startswith("spur"): body.append(f'        P.spur({re.sub(chr(92) + "D", "", k) or 1}, "Verdacht?", h.a + .3, h.z - .35, falsch=h.z - 1.4)     # TODO: Titel, Zeit des Stempels')
    if stf and (k in stf or k in ("da", "wende")): s = 0 if k == "da" else (stf.index(k) + 1) / len(stf) if k in stf else 1.; v = max(0, s - 1 / len(stf)); body.append(f'        P.extrem("kaelte", {v:.2f} + {s - v:.2f} * ss(h.a, h.a + 1.5, t)); test(P)')
    body.append("        oxi()\n"); links = i % 2 == 0
    for m, (j, l) in enumerate(L): po = POSE[(i * 2 + m) % 6][0 if not links else 1]; plan.append(f'(Z["{k}"]{".a" if m == 0 else f"[{j}]"}, {(q + ("links" if links else "rechts") + q) if m == 0 else "None"}, "{po}", "{GES[(i + m) % 4]}")')
def musik(st):     # Stuecke einer Stimmung der Reihe nach (suspense, suspense_2, suspense_3 ...), damit nicht jeden Tag dasselbe laeuft
    import json, glob; H = os.path.dirname(os.path.abspath(__file__)); M = json.load(open(os.path.join(H, "..", "assets", "library.json")))["music"]; v = sorted(m for m in M if re.fullmatch(st + r"(_\d+)?", m)); z = sum(bool(re.search(r'\bmood="' + st + r'(_\d+)?"', open(g, encoding="utf-8").read())) for g in glob.glob(os.path.join(H, "scenes", "*.py")) if g != f); return v[z % len(v)]
MU = musik("playful" if fakten else "suspense" if stf else "mysterious")
out = f'''"""{n}: Regie im 3D-Look v2 (Geruest aus new3d.py). Bausteine: scenes/README.md, katalog_ablaeufe.jpg, katalog_bausteine.jpg"""
import math, bausteine, ablaeufe
from ablaeufe import worte, oxi_plan, ton, ort
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
sn, cs = math.sin, math.cos

def direct(V):
    Z = worte(V); T = V.dur     # Z["hook"]("Wort") = Zeit des Wortes, Z["hook"][1] = Anfang Zeile 1, .a/.z = Szene von/bis

{chr(10).join(body)}
    return dict(
        mood="{MU}", counter={'"FAKT"' if fakten else None}, theme=dict({", ".join(f"{id_(k)}={q}{TH[i % 7]}{q}" for i, k in enumerate(K))}), trans=dict({", ".join(f"{id_(k)}={q}{TR[(i - 1) % 7]}{q}" for i, k in enumerate(K) if i)}),
        scenes=dict({", ".join(f"{id_(k)}={id_(k)}" for k in K)}),
        cam=[(0, (0, 0, 1.0))], shake=[], blur=[], warp=[(.05, .5)], flash=[],
        # Oxi: (zeit, platz, pose, gesicht, dict(zu=(x, y), huepf=True)); seine eigenen Saetze kommen von selbst gross ins Bild
        oxi=oxi_plan(V, [{(","+chr(10)+" "*25).join(plan)}],
                     hops=[], spins=[(T - 1.2, .8)]),
        sfx=ton("{n}", dazu=[(.02, "whoosh", .30)]))     # nach der Regie: python3 ablaeufe.py ton {n}
'''
for k in K:
    if id_(k) != k: out = re.sub(r'(theme|trans|scenes)=dict\((.*?)\)(?=,)', lambda m: m[0].replace(f"{id_(k)}=", f"{k}="), out)
open(f, "w").write(out); print("geschrieben:", f, len(out), "Zeichen"); print("Test: python3 stage3d.py", n, "--preview", ",".join(f"{(c['start'] + c['end']) / 2:.1f}" for c in V.scenes))
