"""Baut skript.md aus long/mond-weg/script.py + Fakten (unten). Aufruf: python3 quellen.py"""
import importlib.util, os
H = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("s", H + "/../../long/mond-weg/script.py"); S = importlib.util.module_from_spec(s); s.loader.exec_module(S)
ch = {c[0]: c[2] for c in S.CHAPTERS}
out = ["# Was wäre, wenn der Mond heute Nacht verschwindet?", "", "Langes Video · Projekt `factory/long/mond-weg` · Prüfer-Score: Runde 1 **7.9**, Runde 2 **8.3**", ""]
last = None
for l in S.LINES:
    if l[0] in ch and l[0] != last: out += ["", f"## {ch[l[0]]}", "", "| Szene | Wer | Text |", "|---|---|---|"]
    last = l[0]; out.append(f"| {l[0]} | {'Oxi' if len(l) > 3 else 'Helmut'} | {S.shown(l[1], l[2])} |")
out += ["", open(H + "/fakten.md").read()]
open(H + "/skript.md", "w").write("\n".join(out))
