"""setzt helmut.mp3 (+ Wortzeiten) aus alten und neuen Aufnahmen in Skript-Reihenfolge zusammen: python3 mischen.py helmut | oxi"""
import json, re, subprocess, sys, os, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "../../series"); from lines import VIDEOS
WER = sys.argv[1]; SR = 44100; X = {}
for k in ("alt", "neu"): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WER}_{k}.mp3", "-ac", "1", "-ar", str(SR), "/tmp/_m.wav"], check=True); X[k] = (sf.read("/tmp/_m.wav")[0], [w for w in json.load(open(f"{WER}_{k}.words.json")) if w["type"] == "word"])
z = lambda s: re.sub(r"[^0-9a-zäöü]", "", s.lower().replace("ß", "ss")); A, W, t = [], [], 0.
for L in VIDEOS["mond-golf-3d"]:
    if (len(L) > 3) != (WER == "oxi"): continue
    ziel = z(L[1]); ok = False
    for k in ("neu", "alt"):
        x, ws = X[k]
        for i in range(len(ws)):
            if z(ws[i]["text"]) in ("erstens","zweitens","drittens","viertens","fünftens","sechstens"): continue
            s = ""; j = i
            while j < len(ws) and len(s) < len(ziel): s += z(ws[j]["text"]); j += 1
            if s == ziel: ok = True; break
        if ok: break
    assert ok, L[1]
    lo = (ws[i - 1]["end"] + ws[i]["start"]) / 2 if i else 0; hi = (ws[j - 1]["end"] + ws[j]["start"]) / 2 if j < len(ws) else len(x) / SR; a, b = max(lo, ws[i]["start"] - .15), min(hi, ws[j - 1]["end"] + .25); seg = x[int(a * SR):int(b * SR)].copy(); n = 300; seg[:n] *= np.linspace(0, 1, n); seg[-n:] *= np.linspace(1, 0, n)
    print(k, round(np.sqrt(np.mean(seg[np.abs(seg) > .02] ** 2)), 3), L[1]); W += [dict(q, start=q["start"] - a + t, end=q["end"] - a + t) for q in ws[i:j]]; A += [seg, np.zeros(int(.3 * SR))]; t = sum(map(len, A)) / SR
sf.write("/tmp/_m.wav", np.concatenate(A), SR); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_m.wav", "-b:a", "192k", f"{WER}.mp3"], check=True); json.dump(W, open(f"{WER}.words.json", "w"), ensure_ascii=False)
