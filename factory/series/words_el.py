"""Exact caption word times from ElevenLabs' word timestamps (run after word_times.py).
    python words_el.py <name> <helmut.mp3> [--oxi oxi.mp3] [--tempo 1.1]
Uses the same cut rule as vo_split.split_by_words; lines whose shown text has another word count
than the spoken text, or that were replaced by a separate take (i=file), keep word_times' estimate."""
import sys, json, os, re
sys.path.insert(0, "/home/claude/fx/series")
from lines import VIDEOS
a = sys.argv[1:]; name, take = a[0], a[1]
opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
tempo = float(opt("--tempo", "1.0")); oxi = opt("--oxi"); skip = [int(x) for x in opt("--skip", "").split(",") if x]
let = lambda t: re.sub(r"[^0-9a-zäöü]", "", t.lower().replace("ß", "ss"))
P = f"/home/claude/fx/series/{name}/vo/meta.json"; meta = json.load(open(P)); lines = VIDEOS[name]
for path, who, tp in ((take, "helmut", tempo), (oxi, "oxi", 1.0)):
    if not path: continue
    words = [w for w in json.load(open(os.path.splitext(path)[0] + ".words.json")) if w.get("type", "word") == "word"]
    idxs = [i for i, L in enumerate(lines) if (L[3] if len(L) > 3 else "helmut") == who]; p = 0; prev_end = None
    for k in idxs:
        need, got, f = len(let(lines[k][1])), 0, p
        while p < len(words) and got < need: got += len(let(words[p]["text"])); p += 1
        ws = words[f:p]; a0 = max(0.0 if prev_end is None else (prev_end + ws[0]["start"]) / 2, ws[0]["start"] - 0.08); prev_end = ws[-1]["end"]
        toks = re.sub(r"\{\d+\}", "", lines[k][2]).split()
        if len(toks) != len(ws) or k in skip: print("kept estimate:", k, lines[k][2]); continue
        meta[k]["words"] = [[t, round((w["start"] - a0) / tp, 3), round((w["end"] - a0) / tp, 3)] for t, w in zip(toks, ws)]
json.dump(meta, open(P, "w"), indent=1, ensure_ascii=False); print("word times from ElevenLabs:", name)
