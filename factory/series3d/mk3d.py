"""Zeitplan eines 3D-Shorts: python3 mk3d.py <name>   (nach vo_split.py und word_times.py)
Kurze Pausen, Schluss 1.2 s, Laenge = Text + Pausen. Unter 61 s: Zusatzsaetze schreiben, nie Pausen strecken."""
import json, sys
d = f"/home/claude/fx/series/{sys.argv[1]}"; M = json.load(open(d + "/vo/meta.json")); P = [.25, .25, .20, .30]; END = 1.2; K = []
[K.append(m["key"]) for m in M if m["key"] not in K]
dur = round(sum(m["dur"] for m in M) + P[0] + P[1] * (len(K) - 1) + P[2] * (len(M) - len(K)) + P[3] * (len(K) - 1) + END, 1)
json.dump(P, open(d + "/pace.json", "w")); open(d + "/end.txt", "w").write(str(END)); open(d + "/dur7.txt", "w").write(str(dur)); print(sys.argv[1], "Laenge", dur, "s,", len(K), "Szenen")
print("ZU KURZ: mindestens 61 s noetig, Text ergaenzen" if dur < 61 else "ZU LANG: moeglichst unter 80 s" if dur > 80 else "Laenge ok")
sys.path.insert(0, __file__.rsplit("/", 1)[0]); import engine_time as E; V = E.Timeline(sys.argv[1])
for c in V.scenes:
    print(f"\n{c['key']}  {c['start']:.2f}-{c['end']:.2f}")
    for i, L in enumerate(c["lines"]): print(f"  [{i}] {L['speaker']:6} " + " ".join(f"{w[0]}@{L['t0'] + w[1]:.2f}" for w in L["words"]))
