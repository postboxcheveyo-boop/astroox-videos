"""Baut skript.md aus long/jupiter-fall/script.py + Fakten. Aufruf: python3 quellen.py [score-text]"""
import importlib.util, os, sys
H = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("s", H + "/../../long/jupiter-fall/script.py"); S = importlib.util.module_from_spec(s); s.loader.exec_module(S)
ch = {c[0]: c[2] for c in S.CHAPTERS}
score = sys.argv[1] if len(sys.argv) > 1 else "folgt"
out = ["# Was wäre, wenn du in Jupiter fällst?", "", f"Langes Video · Projekt `factory/long/jupiter-fall` · Prüfer-Score: {score}", ""]
last = None
for l in S.LINES:
    if l[0] in ch and l[0] != last: out += ["", f"## {ch[l[0]]}", "", "| Szene | Wer | Text |", "|---|---|---|"]
    last = l[0]; out.append(f"| {l[0]} | {'Oxi' if len(l) > 3 else 'Helmut'} | {S.shown(l[1], l[2])} |")
out += ["", open(H + "/fakten.md").read()]
open(H + "/skript.md", "w").write("\n".join(out))
