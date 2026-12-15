"""Caption word timings: split each line into clauses at punctuation, match clauses to the
pauses found in the audio, then spread words inside each clause by their spoken length."""
import json, re
import numpy as np, soundfile as sf
from num2words import num2words

import sys
NAME = sys.argv[1]
meta = json.load(open(f"/home/claude/fx/series/{NAME}/vo/meta_raw.json"))
EXTRA_BREAKS = {}

def spoken_len(w):
    w = re.sub(r"(\d+)", lambda m: num2words(int(m.group(1)), lang="de"), re.sub(r"\{\d+\}", "", w).lower().replace("-mal", "mal"))
    return max(2, len(re.sub(r"[^a-zäöüß]", "", w)))

for m in meta:
    toks = []
    for w in m["shown"].split():
        mm = re.match(r"^(.*)\{\d+\}(.*)$", w)
        toks.append(mm.group(1) + mm.group(2) if mm else w)
    breaks = [i for i, w in enumerate(toks[:-1]) if w[-1] in ",.:?!"] + sorted(EXTRA_BREAKS.get((m["key"], m["line"]), ()))
    breaks = sorted(set(breaks))
    wav, sr = sf.read(m["raw"])
    hop = int(0.01 * sr)
    e = np.array([np.sqrt(np.mean(wav[i:i + hop] ** 2)) for i in range(0, len(wav) - hop, hop)])
    thr = e.max() * 0.04
    sil = e < thr
    gaps, i = [], 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]: j += 1
            if i > 5 and j < len(sil) - 5 and j - i >= 6: gaps.append((j - i, i, j))
            i = j
        else: i += 1
    gaps = sorted(sorted(gaps, reverse=True)[:len(breaks)], key=lambda g: g[1])
    # clause time ranges
    bounds, start = [], 0.0
    speech_end = (np.where(~sil)[0][-1] + 1) * 0.01
    speech_start = np.where(~sil)[0][0] * 0.01
    start = speech_start
    for g in gaps:
        bounds.append((start, g[1] * 0.01)); start = g[2] * 0.01
    bounds.append((start, speech_end))
    if len(bounds) != len(breaks) + 1:   # not enough pauses found: one clause for the whole line
        print("pause mismatch", m["key"], m["line"], len(bounds), len(breaks) + 1)
        breaks = []; bounds = [(speech_start, speech_end)]
    clauses, cur = [], []
    for i, w in enumerate(toks):
        cur.append(w)
        if i in breaks: clauses.append(cur); cur = []
    clauses.append(cur)
    words = []
    for (a, b), cl in zip(bounds, clauses):
        L = [spoken_len(w) for w in cl]; tot = sum(L); t = a
        for w, l in zip(cl, L):
            d = (b - a) * l / tot; words.append([w, round(t, 3), round(t + d, 3)]); t += d
    m["words"] = words
    print(m["key"], m["line"], " ".join(f"{w}@{a:.2f}" for w, a, _ in words))
json.dump(meta, open(f"/home/claude/fx/series/{NAME}/vo/meta.json", "w"), indent=1, ensure_ascii=False)
