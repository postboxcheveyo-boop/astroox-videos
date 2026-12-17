"""Wortzeiten aus creative_transcribe_audio (Scribe) auf den Sprechtext übertragen, damit make_vo_el.py exakt schneidet.
Scribe schreibt Zahlen als Ziffern («1,3»), das verschiebt sonst alle folgenden Schnitte.
Aufruf: scribe_words.py <proj> <status_result.json>=helmut_1 [...]"""
import sys, json, re, difflib
from num2words import num2words
def norm(t): return re.sub(r"[^a-zäöü]", "", re.sub(r"\d+", lambda m: num2words(int(m.group()), lang="de"), t.lower().replace("ß", "ss")))
el = f"/home/claude/fx/long/{sys.argv[1]}/el"
for a in sys.argv[2:]:
    f, name = a.rsplit("=", 1); d = json.load(open(f))
    if isinstance(d, list): d = json.loads(d[0]["text"])
    sw = [w for w in d["transcripts"][0]["words"] if w.get("type", "word") == "word" and norm(w["text"])]
    tok = [w for w in open(f"{el}/{name}.txt").read().split() if norm(w)]
    A, B = [norm(w) for w in tok], [norm(w["text"]) for w in sw]; T = [None] * len(tok)
    for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op == "equal":
            for k in range(i1 - i0): T[i0 + k] = (sw[j0 + k]["start"], sw[j0 + k]["end"])
        elif i1 > i0:                      # verteilt die Zeit nach Wortlänge
            s = sw[j0]["start"] if j1 > j0 else T[i0 - 1][1]; e = sw[j1 - 1]["end"] if j1 > j0 else s + 0.05
            n = sum(len(x) for x in A[i0:i1]); t = s
            for k in range(i0, i1): dt = (e - s) * len(A[k]) / n; T[k] = (t, t + dt); t += dt
            print(name, " ".join(tok[i0:i1]), "<-", " ".join(w["text"] for w in sw[j0:j1]))
    json.dump([dict(text=w, type="word", start=round(s, 3), end=round(e, 3)) for w, (s, e) in zip(tok, T)], open(f"{el}/{name}.words.json", "w"), ensure_ascii=False)
