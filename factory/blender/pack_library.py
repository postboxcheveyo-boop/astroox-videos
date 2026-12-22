"""Gerenderte Bausteine (PNG mit Alpha) als WebM VP9 mit Alpha in factory/assets/3d/ ablegen.
    python3 pack_library.py oxi /home/claude/olib            -> assets/3d/oxi/<clip>.webm + <clip>.json + <clip>.png (Vorschau)
    python3 pack_library.py objects /home/claude/cache3d/obj -> assets/3d/objects/<name>.webm + <name>.png
"""
import sys, os, subprocess, shutil, json
kind, src = sys.argv[1], sys.argv[2]
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "3d", kind); os.makedirs(DST, exist_ok=True)
for name in sorted(os.listdir(src)):
    d = os.path.join(src, name)
    if not os.path.isdir(d): continue
    pngs = sorted(f for f in os.listdir(d) if f.endswith(".png"))
    if kind == "oxi" and not os.path.exists(os.path.join(d, "visor.json")): print("skip (unfertig)", name); continue
    out = os.path.join(DST, f"{name}.webm")
    fps = "24" if kind == "oxi" else "24"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", fps, "-start_number", "0", "-i", os.path.join(d, "%04d.png"), "-c:v", "libvpx-vp9",
                    "-pix_fmt", "yuva420p", "-crf", "26", "-b:v", "0", "-auto-alt-ref", "0", "-row-mt", "1", out], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(d, pngs[len(pngs) // 2]), "-vf", "scale=240:-1", os.path.join(DST, f"{name}.png")], check=True)
    if kind == "oxi": shutil.copy(os.path.join(d, "visor.json"), os.path.join(DST, f"{name}.json"))
    print(name, len(pngs), "Bilder", round(os.path.getsize(out) / 1e6, 2), "MB", flush=True)
