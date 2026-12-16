"""Save ElevenLabs takes + word timestamps from a creative_get_flow_run_status result.
    python fetch_takes.py <status_result.json> <outdir> gen_id=name [gen_id=name ...]
Writes <outdir>/<name>.mp3 and <outdir>/<name>.words.json (the words list vo_split.py uses)."""
import sys, json, os, subprocess
res, out = sys.argv[1], sys.argv[2]; names = dict(a.split("=", 1) for a in sys.argv[3:])
os.makedirs(out, exist_ok=True)
d = json.load(open(res))
if isinstance(d, list): d = json.loads(d[0]["text"])
for m in d.get("media", []):
    n = names.get(m["generation_id"])
    if not n: continue
    for u in (m.get("master_url"), m.get("url")):
        if u and subprocess.run(["curl", "-sSfL", "-o", f"{out}/{n}.mp3", u]).returncode == 0: break
    json.dump(m.get("words", []), open(f"{out}/{n}.words.json", "w"), ensure_ascii=False)
    print(n, len(m.get("words", [])), "words", m.get("duration_secs"), "s")
