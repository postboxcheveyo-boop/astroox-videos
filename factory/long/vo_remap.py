"""vo_remap.py <proj>: after lines were inserted/removed in script.py, move existing VO files to their new line
numbers (matched by spoken text) and print the indices that still need recording."""
import json, os, shutil, sys, glob, importlib.util as u
proj = sys.argv[1]; base = f"/home/claude/fx/long/{proj}"
s = u.spec_from_file_location("s", f"{base}/script.py"); S = u.module_from_spec(s); s.loader.exec_module(S)
meta = {}
for f in sorted(glob.glob(f"{base}/vo/meta_*.json")):
    for m in json.load(open(f)): meta[m["idx"]] = m          # *_re overwrite (sorted after)
by = {m["spoken"]: m for m in meta.values()}
old = f"{base}/vo_old"
if os.path.exists(old): shutil.rmtree(old)
shutil.move(f"{base}/vo", old); os.makedirs(f"{base}/vo")
new, missing = [], []
for i, (sc, sp, sh) in enumerate(S.LINES):
    m = by.get(sp)
    if m is None: missing.append(i); continue
    oi = m["idx"]
    for p in ("", "raw_"):
        if os.path.exists(f"{old}/{p}{oi}.wav"): shutil.copy(f"{old}/{p}{oi}.wav", f"{base}/vo/{p}{i}.wav")
    m = dict(m); m.update(idx=i, scene=sc, shown=S.shown(sp, sh), file=f"{base}/vo/{i}.wav", raw=f"{base}/vo/raw_{i}.wav")
    new.append(m)
json.dump(new, open(f"{base}/vo/meta_0.json", "w"), ensure_ascii=False, indent=1)
print(" ".join(map(str, missing)))
