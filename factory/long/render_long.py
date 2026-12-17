"""Render a long video in N parts, J at a time (2 cores -> 2 jobs). Finished parts are skipped, so a stopped render
can simply be started again. Usage (a full render takes 6-45 min, so always run it in the background):
    nohup python3 render_long.py <proj> [--parts 8] [--jobs 2] > <proj>/render.log 2>&1 &
    tail -3 <proj>/render.log        -> «ALLE TEILE FERTIG» when done
--only 0,1  renders just these parts (tests)."""
import sys, os, glob, subprocess, time
def opt(k, d): return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
ROOT = "/home/claude/fx/long"; proj = sys.argv[1]; base = f"{ROOT}/{proj}"
n, jobs = int(opt("--parts", 8)), int(opt("--jobs", 2))
todo = [int(x) for x in opt("--only", ",".join(map(str, range(n)))).split(",")]
src = max(os.path.getmtime(f) for f in [f"{base}/timeline.json", f"{base}/scenes.py"] + [f"{ROOT}/{m}.py" for m in ("engine", "art", "mascot")])
def seg(p): return f"{base}/seg_{n}_{p:02d}.mp4"
fresh = [p for p in todo if os.path.exists(seg(p)) and os.path.getmtime(seg(p)) > src]
if fresh: print("schon fertig:", fresh, flush=True)
queue, run, bad = [p for p in todo if p not in fresh], {}, []
t0 = time.time()
while queue or run:
    while queue and len(run) < jobs:
        p = queue.pop(0); log = open(f"{base}/render_{p:02d}.log", "w")
        run[p] = subprocess.Popen([sys.executable, f"{ROOT}/run.py", proj, "render", str(p), str(n)], stdout=log, stderr=subprocess.STDOUT)
        print(f"{time.time() - t0:6.0f}s  Teil {p} gestartet", flush=True)
    time.sleep(1)
    for p, pr in list(run.items()):
        if pr.poll() is None: continue
        del run[p]; ok = pr.returncode == 0 and os.path.exists(seg(p)) and os.path.getmtime(seg(p)) > src
        print(f"{time.time() - t0:6.0f}s  Teil {p} {'fertig' if ok else 'FEHLER, siehe render_%02d.log' % p}", flush=True)
        if not ok: bad.append(p)
if bad: sys.exit(f"FEHLER in Teilen {bad}")
print("ALLE TEILE FERTIG", flush=True)
