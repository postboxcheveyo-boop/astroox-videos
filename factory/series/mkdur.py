import json, sys
name = sys.argv[1]
meta = json.load(open(f"/home/claude/fx/series/{name}/vo/meta.json"))
keys = []
for m in meta:
    if m["key"] not in keys: keys.append(m["key"])
LEAD0, LEAD, GAP, TAIL = 0.35, 0.60, 0.50, 0.95
need = sum(m["dur"] for m in meta) + LEAD0 + LEAD * (len(keys) - 1) + GAP * (len(meta) - len(keys)) + TAIL * (len(keys) - 1)
dur = round(need + 3.0 + 0.35 * (len(keys) - 1), 1)
open(f"/home/claude/fx/series/{name}/dur.txt", "w").write(str(dur)); print(name, "DUR", dur)
