import json, sys
name = sys.argv[1]
meta = json.load(open(f"/home/claude/fx/series/{name}/vo/meta.json"))
keys = []
for m in meta:
    if m["key"] not in keys: keys.append(m["key"])
LEAD0, LEAD, GAP, TAIL = 0.35, 0.60, 0.50, 0.95
TIGHT = "--tight" in sys.argv            # fast pacing for scripts with many scenes (aim: 30-45 s)
FAKT = "--fakt" in sys.argv              # 7-Fakten format: keep fact counter + outro, medium pacing, at least 60 s
if TIGHT:
    LEAD0, LEAD, GAP, TAIL = 0.25, 0.25, 0.22, 0.35
    json.dump([LEAD0, LEAD, GAP, TAIL], open(f"/home/claude/fx/series/{name}/pace.json", "w"))
if FAKT:
    LEAD0, LEAD, GAP, TAIL = 0.3, 0.45, 0.35, 0.55
    json.dump([LEAD0, LEAD, GAP, TAIL], open(f"/home/claude/fx/series/{name}/pace.json", "w"))
END = 1.2   # closing card after the last word (user decision 17.12.2026: short end, no long silent card); written to end.txt for common.py
open(f"/home/claude/fx/series/{name}/end.txt", "w").write(str(END))
open(f"/home/claude/fx/series/{name}/pro.txt", "w").write("ElevenLabs sound library (17.12.2026)")
open(f"/home/claude/fx/series/{name}/look2.txt", "w").write("Look 2.0 (21.12.2026)")   # common.py: 3D content plane, nebula, 3D stars, 3D titles   # audio.py: real SFX + music beds
need = sum(m["dur"] for m in meta) + LEAD0 + LEAD * (len(keys) - 1) + GAP * (len(meta) - len(keys)) + TAIL * (len(keys) - 1)
dur = round(need + END + (0 if TIGHT else 0.35 * (len(keys) - 1)), 1)
if FAKT:
    dur = max(60.0, round(need + END, 1))
    open(f"/home/claude/fx/series/{name}/dur7.txt", "w").write(str(dur)); print(name, "DUR (7 Fakten)", dur)
else:
    if "--min60" in sys.argv: dur = max(60.0, dur)      # every short at least one minute (user's wish 16.12.2026)
    open(f"/home/claude/fx/series/{name}/dur.txt", "w").write(str(dur)); print(name, "DUR", dur)
spare = dur - END - need
if spare > 1.6 * (len(keys) - 1) + 0.5:
    print(f"WARNUNG: {spare:.1f} s Leerlauf, mehr als in den Szenen verteilt werden kann. Text zu kurz: Oxi-Zeile oder Szene ergänzen, sonst entsteht wieder ein stummer Schluss.")
