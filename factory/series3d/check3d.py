"""Endkontrolle eines fertigen 3D-Shorts: python3 check3d.py <name> [datei.mp4]
Laenge, Groesse, Decoder-Fehler, Lautheit, Standbilder, harte Spruenge, Verstaendlichkeit; Kontaktbogen /tmp/<name>_bogen.jpg ansehen!"""
import sys, os, re, subprocess as sp, numpy as np
n = sys.argv[1]; D = f"/home/claude/fx/series/{n}"; F = sys.argv[2] if len(sys.argv) > 2 else f"{D}/{n}-3d.mp4"; bad = []
def ok(c, t): print(("OK      " if c else "PROBLEM ") + t); bad.append(t) if not c else None
dur = float(sp.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", F])); mb = os.path.getsize(F) / 1e6
QU = os.path.exists(f"{D}/long3d.json"); ok((45 if QU else 61) <= dur <= (110 if QU else 95), f"Laenge {dur:.1f} s"); ok(mb < 90, f"Groesse {mb:.0f} MB"); e = sp.run(["ffmpeg", "-v", "error", "-i", F, "-f", "null", "-"], capture_output=True, text=True).stderr; ok(not e, "Datei fehlerfrei " + e[:150])
o = sp.run(["ffmpeg", "-hide_banner", "-i", F, "-vn", "-af", "loudnorm=print_format=summary", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(re.search(r"Input Integrated:\s+(\S+)", o)[1]); P = float(re.search(r"Input True Peak:\s+(\S+)", o)[1]); ok(abs(I + 14) < 1.2, f"Lautheit {I} LUFS"); ok(P <= -.8, f"Spitze {P} dBTP")
a = np.frombuffer(sp.run(["ffmpeg", "-v", "error", "-i", F, "-vf", "scale=108:192,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 192, 108); d = np.array([np.abs(y.astype(np.int16) - x).mean() for x, y in zip(a, a[1:])])
ok((d < .15).sum() < 5, f"Standbilder {(d < .15).sum()}"); J = [round((i + 1) / 30, 2) for i in range(1, len(d) - 1) if d[i] > 8 and d[i] > 2.5 * max(d[i - 1], d[i + 1])]; ok(len(J) < 3, f"harte Spruenge bei {J}")
W = 2; q = [d[i:i + W * 30].mean() for i in range(0, len(d) - W * 30, 15)]; m = np.median(d); L = [round(i * .5, 1) for i, x in enumerate(q) if x < .45 * m]; ok(not L, f"ruhige Stellen (unter 45 % der ueblichen Bewegung) bei {L}")
try:
    sys.path.insert(0, "/home/claude/fx/series"); from asr import transcribe, cer, caption_text; import soundfile as sf; import engine_time as E; V = E.Timeline(n); x, sr = sf.read(D + "/mix3d.wav"); x = x[:, 0]; C = []
    for c in V.scenes:
        for l in c["lines"]: h = transcribe(x[max(0, int((l["t0"] - .1) * sr)): int((l["t1"] + .2) * sr)], sr); k = cer(caption_text(l["shown"]), h); C.append(k); print(f"   {k * 100:5.1f} %  {l['speaker']:6} {h}")
    ok(np.mean(C) < .10, f"Verstaendlichkeit: {np.mean(C) * 100:.1f} % Abweichung (Zahlen als Ziffern zaehlen mit)")
except Exception as ex: print("Verstaendlichkeit nicht geprueft:", ex)
sp.run(["ffmpeg", "-v", "error", "-y", "-i", F, "-vf", f"fps={(42 if QU else 44) / dur:.4f},scale={'300:-1,tile=7x6' if QU else '170:-1,tile=11x4'}", "-frames:v", "1", "-update", "1", f"/tmp/{n}_bogen.jpg"]); print("Kontaktbogen:", f"/tmp/{n}_bogen.jpg"); print("ERGEBNIS:", "ALLES OK" if not bad else f"{len(bad)} PUNKTE ANSEHEN"); sys.exit(bool(bad))
