"""Regie-Geruest: python3 new3d.py <name> [--fakten]   (nach mk3d.py)
Schreibt scenes/<name>.py: alle Szenen, alle Wortzeiten als Kommentar, Oxi-Grundregie (Posen, Plaetze, Gesichter passend zu seinen Zeilen), Uebergaenge, Farben und Geraeusche.
Das Geruest laeuft sofort. Danach nur noch die Bildideen in die Szenen schreiben (Stellen mit TODO)."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import engine_time as ET
n = sys.argv[1]; V = ET.Timeline(n); f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scenes", n.replace("-", "_") + ".py"); TH = ["space", "dusk", "cold", "rose", "teal", "deep", "gold"]; TR = ["zoom", "left", "up", "right", "zoom", "left", "down"]
if os.path.exists(f) and "--neu" not in sys.argv: sys.exit(f"{f} gibt es schon (--neu ueberschreibt)")
K = [c["key"] for c in V.scenes]; id_ = lambda k: re.sub(r"\W", "_", k); w = lambda x: re.sub(r"[^\w'äöüÄÖÜß]", "", x)
keys, pos, face, hops, sfx, cam, body = [], [], [], [], [], [], []; pos.append('(0, (-140, 1330, .50))'); links = True
for i, c in enumerate(V.scenes):
    k = c["key"]; s = f's0["{k}"]' if i else "0"; links = not links; x = 185 if links else 895; d = 1 if links else -1
    pos.append(f'({s}{" - .15" if i else ""}, ({x}, 1165, .54), {".95, \"out\"" if not i else ".55"})'); keys.append(f'({s}{" - .1" if i else ""}, "{["fly", "point", "think", "side", "wave", "shock"][i % 6] if d > 0 or i % 6 not in (1, 3) else ["pointL", "sideL"][i % 6 // 2]}", J(yaw={18 * d}, look=[{20 * d}, 6]{", roll=20, legs=\"fly\", fl=1.6" if not i else ""}))'); face.append(f'({s}, "{["joy", "think", "wow", "happy"][i % 4]}")')
    B = [f'    def {id_(k)}(P, t, oxi):     # {c["start"]:.2f} - {c["end"]:.2f}  ({c["end"] - c["start"]:.1f} s)']
    for j, L in enumerate(c["lines"]):
        B.append(f'        # [{j}] {L["speaker"]}: ' + " ".join(f"{q[0]}@{L['t0'] + q[1]:.2f}" for q in L["words"]))
        if L["speaker"] == "oxi":
            t = f'V.lt("{k}", {j})'; keys.append(f'({t} - .15, "talk", J(yaw={8 * d}, look=[{6 * d}, 4]))'); pos.append(f'({t} - .30, ({330 if links else 760}, 1190, .80), .45, "back")'); face.append(f'({t} - .1, "joy")'); hops.append(f'{t} + .05'); sfx.append(f'({t} - .1, "oxi_blip", .22)')
        elif j: keys.append(f'(V.lt("{k}", {j}) - .1, "{["shock", "side" if d > 0 else "sideL", "think", "up"][(i + j) % 4]}", J(yaw={16 * d}, look=[{22 * d}, 8]))'); face.append(f'(V.lt("{k}", {j}), "{["wow", "happy", "think", "joy"][(i + j) % 4]}")')
    if i and any(L["speaker"] == "oxi" for L in c["lines"][:-1]): pass
    B.append('        # TODO: 2-4 Bildideen, genau auf den Woertern: w("%s", zeile, "Wort"). Bausteine und Requisiten: scenes/README.md' % k); B.append(f'        P.word("{(w(c["lines"][0]["words"][-1][0]) or k).upper()}", 540, 420, 150, {("s0[" + chr(34) + k + chr(34) + "]") if i else "-.2"} + .3, None, "cream", .03, "pop")'); B.append('        oxi()\n'); body += B
fakten = "--fakten" in sys.argv; q = chr(34)
out = f'''"""{n}: Regie im 3D-Look v2. Vorlagen: pluto3d.py (Fakten), filzstift.py (Geschichte). Anleitung: README.md"""
import math
from stage3d import ss, back, eout, ein, spring, lerp, track, cl, halo, prop
import bausteine     # P.vergleich, P.balken, P.zeitstrahl, P.umlauf, P.reise, P.figur, P.blase, P.tag, P.galaxie ...
sn = math.sin

def direct(V):
    w = V.wt; s0 = {{c["key"]: c["start"] for c in V.scenes}}; s1 = {{c["key"]: c["end"] for c in V.scenes}}; T = V.dur; J = lambda **k: k

{chr(10).join(body)}
    return dict(
        mood="{"playful" if fakten else "mysterious"}", counter={"%sFAKT%s" % (q, q) if fakten else None}, theme=dict({", ".join(f"{id_(k)}={q}{TH[i % 7]}{q}" for i, k in enumerate(K))}), trans=dict({", ".join(f"{id_(k)}={q}{TR[(i - 1) % 7]}{q}" for i, k in enumerate(K) if i)}),
        scenes=dict({", ".join(f"{id_(k)}={id_(k)}" for k in K)}),
        cam=[(0, (0, 0, 1.0))], shake=[], blur=[], warp=[(.05, .5)], flash=[],
        oxi=dict(
            keys=[{(","+chr(10)+" "*18).join(keys)}],
            pos=[{(","+chr(10)+" "*17).join(pos)}],
            face=[{", ".join(face)}],
            hops=[{", ".join(hops)}], spins=[(T - 1.2, .8)], props=[]),
        sfx=[(.02, "whoosh", .30), {", ".join(sfx)}])
'''
open(f, "w").write(out); print("geschrieben:", f); print("Test: python3 stage3d.py", n, "--preview", ",".join(f"{(c['start'] + c['end']) / 2:.1f}" for c in V.scenes))
