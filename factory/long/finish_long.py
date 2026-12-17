"""After render: join segments, mix sound, mux at -14 LUFS, write subtitles (.srt) and the chapter list.
Usage: finish_long.py <proj> <final mp4 path> <srt path> <youtube text md (chapters get replaced)> [--clip]
Takes the newest complete set of parts (seg_<n>_<part>.mp4, any n). --clip: use an incomplete set (short test only)."""
import sys, json, subprocess, re, os
proj, out_mp4, out_srt, md = sys.argv[1:5]; base = f"/home/claude/fx/long/{proj}"
sets = {}
for f in os.listdir(base):
    m = re.match(r"seg_(\d+)_(\d\d)\.mp4$", f)
    if m: sets.setdefault(int(m.group(1)), []).append(f)
full = {n: s for n, s in sets.items() if len(s) == n or "--clip" in sys.argv}
if not full: sys.exit(f"keine vollständigen Segmente: { {n: len(s) for n, s in sets.items()} }")
segs = sorted(max(full.values(), key=lambda s: max(os.path.getmtime(f"{base}/{f}") for f in s)))
open(f"{base}/concat_el.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{base}/concat_el.txt", "-c", "copy", f"{base}/video_only.mp4"], check=True)
subprocess.run(["python3", f"{base}/sound.py"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{base}/video_only.mp4", "-i", f"{base}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", *(["-shortest"] if "--clip" in sys.argv else []), "-movflags", "+faststart", out_mp4 + ".tmp.mp4"], check=True)
os.replace(out_mp4 + ".tmp.mp4", out_mp4)
tl = json.load(open(f"{base}/timeline.json"))
def ts(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
with open(out_srt, "w") as f:
    for k, l in enumerate(tl["lines"], 1):
        f.write(f"{k}\n{ts(l['t0'])} --> {ts(l['t1'] + 0.25)}\n{('Oxi: ' if l['speaker'] == 'oxi' else '') + l['shown']}\n\n")
ch = "\n".join(f"{int(c['start'] // 60)}:{int(c['start'] % 60):02d} {c['label']}" for c in tl["chapters"])
ch = re.sub(r"^0:\d\d ", "0:00 ", ch)
if os.path.exists(md):
    s = open(md).read()
    s = re.sub(r"(Kapitel:?\n)((?:\d+:\d\d [^\n]*\n?)+)", lambda m: m.group(1) + ch + "\n", s, count=1)
    open(md, "w").write(s)
print(ch)
