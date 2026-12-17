"""Checks the whole long-video chain in a fresh session WITHOUT ElevenLabs credits and without uploading anything:
python3 selftest.py [--quick]     (about 5 min; --quick skips the voice check and the black hole, about 2 min)
Uses copies of the finished projects «sonne» and «sl» in long/_selftest*, renders 39 s, mixes, finishes and
packs them (deliver_long.py --test), then removes the copies. The result stays in /tmp/long_selftest.mp4."""
import os, sys, shutil, subprocess, json, time
R = "/home/claude/fx/long"; LANG = os.path.realpath(f"{R}/../lang") if not os.path.islink(R) else os.path.join(os.path.dirname(os.path.realpath(R)), "lang")
P, B, Y = f"{R}/_selftest", f"{R}/_selftestbh", f"{LANG}/selftest"; quick = "--quick" in sys.argv
def run(*c): print("$", " ".join(os.path.basename(x) if x.startswith("/") else x for x in c), flush=True); subprocess.run(c, check=True, cwd=R)
def clone(src, dst, files):
    shutil.rmtree(dst, ignore_errors=True); os.makedirs(dst)
    for f in files:
        a = f"{R}/{src}/{f}"
        if os.path.isdir(a): shutil.copytree(a, f"{dst}/{f}"); continue
        s = open(a).read()
        open(f"{dst}/{f}", "w").write(s.replace(f"fx/long/{src}/", f"fx/long/{os.path.basename(dst)}/").replace(f'fx/long/{src}"', f'fx/long/{os.path.basename(dst)}"'))
t0 = time.time(); py = sys.executable
try:
    clone("sonne", P, ["el", "scenes.py", "script.py", "sound.py", "thumb.py", "thumbs2.py"]); shutil.rmtree(Y, ignore_errors=True); os.makedirs(Y)
    run(py, "prep_el.py", "_selftest")
    if quick:   # cut the voice but skip the Whisper check
        s = open(f"{R}/make_vo_el.py").read().replace("from asr import transcribe, cer", "transcribe, cer = (lambda *a: ''), (lambda *a: 0)")
        open(f"{P}/_vo.py", "w").write(s); run(py, f"{P}/_vo.py", "_selftest")
    else: run(py, "make_vo_el.py", "_selftest")
    run(py, "run.py", "_selftest", "timeline"); run(py, "run.py", "_selftest", "preview", "20", "300")
    run(py, "render_long.py", "_selftest", "--parts", "30", "--only", "0,1")
    run(py, f"{P}/thumb.py"); run(py, f"{P}/thumbs2.py")
    os.replace(f"{P}/Thumbnail Sonne weg.png", f"{Y}/thumb_A.png"); os.replace(f"{P}/Thumbnail Sonne weg B.png", f"{Y}/thumb_B.png")
    md = open(f"{LANG}/VORLAGE_youtube.md").read().replace("https://…", "https://www.esa.int").replace("(Titel, höchstens 100 Zeichen, am besten unter 60)", "").replace("Zwei Sätze, die neugierig machen", "Test"); open(f"{Y}/youtube.md", "w").write(md); open(f"{Y}/skript.md", "w").write("Test")
    run(py, "finish_long.py", "_selftest", "/tmp/long_selftest.mp4", f"{Y}/untertitel.srt", f"{Y}/youtube.md", "--clip")
    run(py, "deliver_long.py", "selftest", "/tmp/long_selftest.mp4", "--test")
    if not quick:   # the computed black hole: C program, lens maps and sky are built on first use
        clone("sl", B, ["scenes.py", "script.py", "timeline.json"]); run(py, "run.py", "_selftestbh", "preview", "6")
        assert os.path.getsize(f"{B}/prev/p_0006.00.jpg") > 20000; shutil.copy(f"{B}/prev/p_0006.00.jpg", "/tmp/long_selftest_bh.jpg")
    print(f"SELFTEST OK ({time.time() - t0:.0f} s) – /tmp/long_selftest.mp4")
finally:
    for d in (P, B, Y): shutil.rmtree(d, ignore_errors=True)
