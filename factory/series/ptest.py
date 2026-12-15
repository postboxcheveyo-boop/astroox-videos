import sys
sys.argv = [sys.argv[0], "mars"] + sys.argv[1:]
src = open("/home/claude/fx/series/make_vo.py").read().split("ONLY = set")[0]
exec(src)
import json
tests = json.load(open(sys.argv[2]))
for ref, variants in tests:
    for v in variants:
        res = []
        for cfg in [(0.45, 0.6, 1.08), (0.55, 0.7, 1.08), (0.4, 0.5, 1.1)]:
            w, sr = synth(v, *cfg); w = trim(w); h = transcribe(ASR_S, w, sr); res.append((cer(ref, h), h))
        res.sort(); print(f"{[round(r[0]*100,1) for r in res]}  {v}  ->  {res[0][1]}", flush=True)
    print("ph:", "".join(sum(VOICE.phonemize(ref), [])), flush=True)
