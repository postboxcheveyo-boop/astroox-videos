"""Split a long script's narrator lines into ElevenLabs takes (<= ~2400 chars, cut at scene boundaries).
Usage: prep_el.py <proj>  -> writes <proj>/el/chunks.json and prints the texts to generate
(Helmut takes in order, then one Oxi take with all Oxi lines)."""
import sys, json, os, importlib.util
proj = sys.argv[1]; base = f"/home/claude/fx/long/{proj}"; os.makedirs(f"{base}/el", exist_ok=True)
spec = importlib.util.spec_from_file_location("s", f"{base}/script.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
L = S.LINES
hel = [i for i, l in enumerate(L) if not (len(l) > 3 and l[3] == "oxi")]
oxi = [i for i, l in enumerate(L) if len(l) > 3 and l[3] == "oxi"]
chunks, cur, n = [], [], 0
for k, i in enumerate(hel):
    new_scene = k > 0 and L[i][0] != L[hel[k - 1]][0]
    if cur and new_scene and n > 2000: chunks.append(cur); cur, n = [], 0
    cur.append(i); n += len(L[i][1]) + 2
chunks.append(cur)
json.dump(dict(helmut=chunks, oxi=oxi), open(f"{base}/el/chunks.json", "w"))
for c, idxs in enumerate(chunks):
    t = "\n\n".join(L[i][1] for i in idxs); open(f"{base}/el/helmut_{c + 1}.txt", "w").write(t); print(f"helmut_{c + 1}: {len(idxs)} lines, {len(t)} chars")
t = "\n\n".join(L[i][1] for i in oxi); open(f"{base}/el/oxi.txt", "w").write(t); print(f"oxi: {len(oxi)} lines, {len(t)} chars")
