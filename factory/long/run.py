"""Driver for long videos.  run.py <proj> timeline | preview t1 t2 ... | render <part> <nparts> | concat"""
import sys, os, json, importlib.util, subprocess
sys.path.insert(0, "/home/claude/fx/long")
import engine

proj, cmd = sys.argv[1], sys.argv[2]
base = f"{engine.ROOT}/{proj}"
sys.path.insert(0, base)
spec = importlib.util.spec_from_file_location("scenes", f"{base}/scenes.py"); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

PAUSES = {"Und du fällst. Langsam, aber unaufhaltsam.": 0.5, "Nicht einmal Licht.": 0.35, "Genug Theorie. Jetzt fällst du.": 0.5,
          "Und du merkst: nichts.": 1.7, "Kein Knall. Kein Ruck. Keine Warnung.": 0.4, "Bis du ganz verschwunden bist.": 0.8,
          "Zwei Wahrheiten. Und beide sind richtig.": 0.4, "Hier endet auch unser Wissen.": 1.4, "Mit dir?": 0.9,
          "Ganz am Ende verschwindet es wohl in einem letzten, hellen Blitz.": 0.5, "Schwarze Löcher verdampfen.": 0.3}

if cmd == "timeline":
    S = engine.load_script(proj)
    P = getattr(S, "PAUSES", PAUSES)
    extra = {i: P[S.shown(sp, sh)] for i, (_, sp, sh) in enumerate(S.LINES) if S.shown(sp, sh) in P}
    assert len(extra) == len(P), ("pause text mismatch", set(P) - {S.shown(sp, sh) for _, sp, sh in S.LINES})
    tl = engine.build_timeline(proj, extra=extra, gap=0.5, card=3.6)
    print("total", round(tl["total"], 1), "s =", f"{int(tl['total'] // 60)}:{int(tl['total'] % 60):02d}")
    for c in tl["chapters"]: print(f"{int(c['start'] // 60)}:{int(c['start'] % 60):02d} {c['label']}")
elif cmd == "preview":
    import cv2
    tl = json.load(open(f"{base}/timeline.json")); os.makedirs(f"{base}/prev", exist_ok=True)
    for a in sys.argv[3:]:
        t = float(a); img = engine.frame(mod, tl, t)
        cv2.imwrite(f"{base}/prev/p_{t:07.2f}.jpg", img[:, :, :3], [cv2.IMWRITE_JPEG_QUALITY, 88])
    print("ok")
elif cmd == "render":
    part, n = int(sys.argv[3]), int(sys.argv[4])
    tl = json.load(open(f"{base}/timeline.json")); N = int(tl["total"] * engine.FPS)
    f0, f1 = N * part // n, N * (part + 1) // n
    engine.render_range(proj, mod, f0, f1, f"{base}/seg_{n}_{part:02d}.mp4")
if engine.MISSING: print("MISSING WORD CUES:", sorted(engine.MISSING))
