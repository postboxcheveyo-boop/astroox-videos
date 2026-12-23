"""Hand over a finished long video: check it, shrink it below the upload limit and push it to its own branch.

    python3 deliver_long.py <name> <final.mp4> [--dry-run]

Expects in factory/lang/<name>/: youtube.md, untertitel.srt, thumb_A.png, thumb_B.png, skript.md
1. checks youtube.md (see parse() for the layout), thumbnails, length, loudness, subtitles -> stops on problems
2. writes youtube.json (exactly what the posting agent passes to YouTube)
3. video > 90 MB -> two-pass H.265 at 88 MB (YouTube upload over Windsor: at most 100 MB; GitHub: at most 100 MB per file)
4. 720p preview for the phone
5. pushes both files to the branch «lang-<name>» (not to main: every clone of main stays small)
6. prints the links. videoUrl contains the commit, so what the user approves is exactly what gets uploaded.
--dry-run: only the checks and youtube.json, no encoding, no push (1 min).
--test: accepts any length and packs the video, but uploads nothing (selftest.py).
Packing takes 5-8 min: run it in the background with nohup, like the render. Ends with «ABGABE FERTIG»."""
import sys, os, re, json, base64, subprocess
REPO = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", ".."))
GH = "postboxcheveyo-boop/astroox-videos"
MAX_MB, TARGET_MB = 90, 88

def sh(*c, **k): return subprocess.run(c, check=True, capture_output=True, text=True, **k).stdout.strip()
def parse(md):
    """youtube.md:  '# <Titel>' / '## Beschreibung' ... / '## Tags' one line, comma separated / '## Notizen' (ignored)"""
    s = open(md).read()
    sec = dict(re.findall(r"^## (\w+)[^\n]*\n(.*?)(?=^## |\Z)", s, re.S | re.M))
    t = re.search(r"^# (.+)$", s, re.M)
    return dict(title=t.group(1).strip() if t else "", description=sec.get("Beschreibung", "").strip(),
                tags=[x.strip().lstrip("#") for x in sec.get("Tags", "").replace("\n", " ").split(",") if x.strip()])
def secs(s): m, x = s.split(":"); return int(m) * 60 + int(x)
def problems(y, d, dur):
    e = []
    if not 5 <= len(y["title"]) <= 100: e.append(f"Titel {len(y['title'])} Zeichen (max. 100)")
    if len(y["description"].encode()) > 5000: e.append("Beschreibung über 5000 Bytes")
    if re.search("[<>]", y["title"] + y["description"]): e.append("< und > sind bei YouTube verboten")
    if sum(len(t) + (2 if " " in t else 0) + 1 for t in y["tags"]) > 480 or len(y["tags"]) < 5: e.append("Tags: mindestens 5, zusammen max. 480 Zeichen")
    ch = [secs(x) for x in re.findall(r"^(\d+:\d\d) \S", y["description"], re.M)]
    if len(ch) < 3 or ch[0] != 0 or any(b - a < 10 for a, b in zip(ch, ch[1:])) or ch[-1] > dur: e.append(f"Kapitel ungültig {ch} (erstes 0:00, mind. 3, je mind. 10 s)")
    if "Quellen" not in y["description"] or "https://" not in y["description"]: e.append("Quellen fehlen in der Beschreibung")
    if re.search(r"TODO|XXX|PLATZHALTER|https://…|Titel, höchstens|Zwei Sätze, die neugierig", y["title"] + y["description"]): e.append("Platzhalter im Text")
    for k in "AB":
        f = f"{d}/thumb_{k}.png"
        if not os.path.exists(f): e.append(f"{f} fehlt"); continue
        w, h = map(int, sh("ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0", f).split(",")[:2])
        if (w, h) != (1280, 720) or os.path.getsize(f) > 2e6: e.append(f"{f}: {w}x{h}, {os.path.getsize(f) / 1e6:.1f} MB (soll 1280x720, max. 2 MB)")
    for f in ("untertitel.srt", "skript.md"):
        if not os.path.exists(f"{d}/{f}"): e.append(f"{f} fehlt")
    return e

def push(branch, files, msg):
    """commit the files on their own branch without touching the working copy; an existing branch is continued (no force push)"""
    g = lambda *c, **k: sh("git", "-C", REPO, *c, **k)
    tree = g("mktree", input="".join(f"100644 blob {g('hash-object', '-w', f)}\t{n}\n" for n, f in sorted(files.items())))
    old = g("ls-remote", "origin", f"refs/heads/{branch}").split()
    if old: g("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", f"refs/heads/{branch}")
    c = g("commit-tree", tree, *(["-p", old[0]] if old else []), "-m", msg)
    g("push", "-q", "origin", f"{c}:refs/heads/{branch}")
    return c

def small(png):
    """tiny copy as data: URI; the Studio page cannot load pictures from other sites"""
    j = subprocess.run(["ffmpeg", "-v", "error", "-i", png, "-vf", "scale=320:180", "-q:v", "9", "-f", "mjpeg", "-"], check=True, capture_output=True).stdout
    return "data:image/jpeg;base64," + base64.b64encode(j).decode()
def main():
    name, mp4 = sys.argv[1:3]; dry = "--dry-run" in sys.argv; test = "--test" in sys.argv
    assert re.fullmatch(r"[a-z0-9-]+", name), "Name nur aus a-z, 0-9 und -"
    d = f"{REPO}/factory/lang/{name}"; out = os.path.dirname(os.path.abspath(mp4))
    dur = float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4))
    y = parse(f"{d}/youtube.md"); e = problems(y, d, 1e9 if test else dur)
    if not test and not 480 <= dur <= 660: e.append(f"Länge {dur / 60:.1f} min (soll 8–10, höchstens 11)")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp4, "-af", "ebur128", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
    if abs(lufs + 14) > 1.0: e.append(f"Lautheit {lufs} LUFS (soll -14 ± 1)")
    print(f"Länge {int(dur // 60)}:{int(dur % 60):02d}, {lufs} LUFS, {os.path.getsize(mp4) / 1e6:.1f} MB")
    if e: sys.exit("NICHT BEREIT:\n- " + "\n- ".join(e))
    json.dump(dict(y, category_id="27", made_for_kids=False, privacy_status="private"), open(f"{d}/youtube.json", "w"), indent=1, ensure_ascii=False)
    if dry and not test: print("PRÜFUNG OK (nichts hochgeladen)"); return
    final = f"{out}/{name}-upload.mp4"
    if os.path.getsize(mp4) <= MAX_MB * 1e6: subprocess.run(["cp", mp4, final], check=True)
    else:
        kb = int(TARGET_MB * 8000 / dur) - 165                       # 160 kbit/s sound + container
        x = ["ffmpeg", "-v", "error", "-y", "-i", mp4, "-map", "0:v", "-c:v", "libx265", "-preset", "medium", "-b:v", f"{kb}k", "-pix_fmt", "yuv420p", "-tag:v", "hvc1", "-fps_mode", "passthrough"]   # ohne passthrough verdoppelt ffmpeg im 2. Durchgang ein Bild, x265 bleibt dann am Schluss haengen. H.265: bei gleicher Groesse sichtbar sauberer (Test 23.12.2026); YouTube nimmt es
        n_ = lambda f: int(sh("ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f).strip().split(",")[0]); soll = n_(mp4)
        if "--weiter" not in sys.argv:     # --weiter: vorhandene Upload-Datei fertig machen statt neu kodieren
            subprocess.run(x + ["-x265-params", f"pass=1:stats={out}/2pass:log-level=error", "-an", "-f", "null", "-"], check=True)
            subprocess.run(x + ["-x265-params", f"pass=2:stats={out}/2pass:log-level=error", "-map", "0:a", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", final])
        ist = n_(final)
        if ist < soll:     # x265 bricht manchmal bei den letzten Bildern ab («Incomplete CU-tree»): Schlussbild etwas frueher weich ausblenden
            assert ist >= soll - 45, f"nur {ist} von {soll} Bildern kodiert"; v = ist / 30; os.replace(final, final + ".roh.mp4"); print(f"Ende um {soll - ist} Bilder gekuerzt")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", final + ".roh.mp4", "-i", mp4, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-tag:v", "hvc1", "-af", f"afade=t=out:st={v - 1.6:.2f}:d=1.6", "-t", f"{v:.3f}", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", final], check=True)
        print(f"neu komprimiert: {kb} kbit/s, {os.path.getsize(final) / 1e6:.1f} MB")
    assert os.path.getsize(final) <= 95e6, "Datei zu gross für YouTube-Upload und GitHub"
    prev = f"{out}/{name}-vorschau.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", "scale=-2:720", "-c:v", "libx264", "-preset", "superfast", "-crf", "28", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", prev], check=True)
    print(f"Vorschau {os.path.getsize(prev) / 1e6:.1f} MB")
    if dry or test: print("TEST: nichts hochgeladen"); return
    c = push(f"lang-{name}", {f"{name}.mp4": final, f"{name}-vorschau.mp4": prev}, f"Langes Video {name}")
    raw, main_ = f"https://raw.githubusercontent.com/{GH}/{c}", f"https://raw.githubusercontent.com/{GH}/main/factory/lang/{name}"
    links = dict(videoUrl=f"{raw}/{name}.mp4", previewUrl=f"{raw}/{name}-vorschau.mp4", thumbUrl=f"{main_}/thumb_A.png", thumbUrlB=f"{main_}/thumb_B.png",
                 scriptUrl=f"https://github.com/{GH}/blob/main/factory/lang/{name}/skript.md", ytTextUrl=f"https://github.com/{GH}/blob/main/factory/lang/{name}/youtube.md",
                 ytJsonUrl=f"{main_}/youtube.json", srtUrl=f"{main_}/untertitel.srt")
    job = dict(links, format="Langes Video", thumbDataA=small(f"{d}/thumb_A.png"), thumbDataB=small(f"{d}/thumb_B.png"))
    json.dump(job, open(f"{d}/studio.json", "w"), indent=1); print(json.dumps(links, indent=1))
    print(f"\nJetzt factory/lang/{name}/ auf main committen und pushen, dann factory/lang/{name}/studio.json in den Studio-Job schreiben (update).\nABGABE FERTIG")
if __name__ == "__main__": main()
