"""Zeitachse ohne neue Aufnahmen: alte Zeilen mit echten Wortzeiten, neue geschaetzt (stumm). Nur fuer die Vorschau! python3 platzhalter.py"""
import json, os, re, sys, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "../../series"); from lines import VIDEOS
N = "eismonde-3d"; O = f"/home/claude/fx/series/{N}/vo"; os.makedirs(O, exist_ok=True); W = [w for w in json.load(open("helmut_alt.words.json")) if w["type"] == "word"]; z = lambda s: re.sub(r"[^0-9a-zäöü]", "", s.lower().replace("ß", "ss")); M, c = [], {}
for i, L in enumerate(VIDEOS[N]):
    ziel = z(L[1]); X = None; sh = L[2].split()
    for a in range(len(W)):
        s = ""; b = a
        while b < len(W) and len(s) < len(ziel): s += z(W[b]["text"]); b += 1
        if s == ziel: X = W[a:b]; break
    if X and len(L) < 4: t0 = X[0]["start"] - .08; wd = [[w, (x["start"] - t0) / 1.1, (x["end"] - t0) / 1.1] for w, x in zip(sh, X)]
    else:
        t = .05; wd = []
        for w in sh: d = .056 * len(z(w)) + .05; wd.append([w, t, t + d]); t += d + (.04 if w[-1] not in ".,:?!" else .28)
    k = c.get(L[0], 0); c[L[0]] = k + 1; dur = wd[-1][2] + .12; f = f"{O}/{i}.wav"; sf.write(f, .05 * np.sin(np.arange(int(dur * 44100)) * .02), 44100); M.append(dict(idx=i, key=L[0], line=k, file=f, raw=f, dur=dur, shown=L[2], score=0, hyp="", speaker=L[3] if len(L) > 3 else "helmut", words=[[a, round(b, 3), round(e, 3)] for a, b, e in wd]))
json.dump(M, open(O + "/meta.json", "w"), indent=1, ensure_ascii=False)
