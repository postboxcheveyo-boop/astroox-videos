"""Render + mux a factory short. python render_new.py <name> "<Datei-Titel>"  -> <name>/<Datei-Titel>.mp4"""
import sys, importlib, subprocess, os
sys.path.insert(0, "/home/claude/fx/series")
from common import run
name, title = sys.argv[1], sys.argv[2]
mod = importlib.import_module("vid_" + name.replace("-", "_"))
run(name, mod, "full")
base = f"/home/claude/fx/series/{name}"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{base}/video_only.mp4", "-i", f"{base}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", f"{base}/final.tmp.mp4"], check=True)
os.replace(f"{base}/final.tmp.mp4", f"{base}/{title}.mp4"); print("FINAL", f"{base}/{title}.mp4", flush=True)
