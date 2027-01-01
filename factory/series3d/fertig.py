"""Ein Befehl statt vieler Kontrollen: rendert, wartet still, prueft, und erneuert nach einer Korrektur nur die geaenderten Szenen.

  python3 fertig.py <name>                 Regie-Pruefung, Render (jede Szene eine Datei), Ton, Endkontrolle. Nach einer Korrektur derselbe Befehl:
                                           geaenderte Szenen werden von selbst erkannt und nur sie neu gerendert (Bild ohne Qualitaetsverlust, alles gleich kodiert).
  python3 fertig.py <name> --oxi           Oxis ganze Animation rendern und warten
  python3 fertig.py <name> --bilder 1,4,9  Vorschaubilder auf EINEM Bogen: /tmp/<name>_bilder.jpg (hoechstens 12 pro Bogen, gut lesbar)
  python3 fertig.py <name> --teil 12-18    diese Sekunden auf jeden Fall neu rendern (sehr kurze Aenderungen unter 0,2 s)
  python3 fertig.py <name> --alles         alles neu

Der Befehl laeuft im Hintergrund weiter und kommt spaetestens nach 9 Minuten zurueck (timeout 600000 angeben). Steht am Ende «LAEUFT NOCH», denselben Befehl einfach nochmals aufrufen: er haengt sich an.
Nicht dazwischen nachsehen, keine Logs lesen: am Ende stehen nur die Dinge da, die man ansehen muss."""
import sys, os, re, json, time, hashlib, subprocess as sp
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = "/home/claude/fx/series"; PY = sys.executable
def lebt(pid):
    try: return open(f"/proc/{pid}/stat").read().rsplit(")", 1)[1].split()[0] != "Z"
    except OSError: return False
def aussen(n, rest):
    D = f"{BASE}/{n}"; art = "oxi" if "--oxi" in rest else "video"; P, L = f"{D}/{art}.pid", f"{D}/{art}.log"; pid = int(open(P).read()) if os.path.exists(P) else 0
    if pid and lebt(pid): print("haengt sich an den laufenden Auftrag an")
    else:
        cmd = [PY, f"{HERE}/stage3d.py", n, "--oxi"] if art == "oxi" else [PY, os.path.abspath(__file__), n, "--innen"] + rest
        with open(L, "w") as f: q = sp.Popen(cmd, stdout=f, stderr=sp.STDOUT, stdin=sp.DEVNULL, start_new_session=True); pid = q.pid; open(P, "w").write(str(pid))
    t0 = time.time()
    while lebt(pid) and time.time() - t0 < 540: time.sleep(2)
    Z = open(L).read().strip().splitlines()
    if lebt(pid): print("LAEUFT NOCH:", Z[-1] if Z else "startet", "\n-> denselben Befehl nochmals aufrufen"); return 2
    os.path.exists(P) and os.remove(P)
    if art == "oxi": fehler = any("Traceback" in z for z in Z) or not any("OXIDONE" in z for z in Z)     # Blender warnt harmlos «Error opening the library» (keine Grafikkarte)
    if art == "oxi": print("\n".join(Z[-12:] if fehler else Z[-1:])); print("OXI", "FEHLER" if fehler else "FERTIG"); return int(fehler)
    i = next((i for i, z in enumerate(Z) if "Traceback" in z), None); print("\n".join(Z[i:][-14:] if i is not None else dict.fromkeys(z for z in Z if z.startswith(("ANSEHEN", "PROBLEM", "OK", "ERGEBNIS", "Kontaktbogen", "GERENDERT", "Bogen", "FERTIG")))))
    if i is None and not any(z.startswith("ERGEBNIS") for z in Z): print("PROBLEM Der Lauf brach ohne Ergebnis ab (meist Speicher voll).", f"Video ist fertig, nur die Kontrolle fehlt: python3 check3d.py {n}" if any(z.startswith("FERTIG") for z in Z) else "Denselben Befehl nochmals aufrufen, fertige Szenen bleiben."); return 1
    return int(i is not None)
def bogen(bilder, f, b=300, sp_=6):
    import cv2, numpy as np; M = []
    for t, im in bilder: q = cv2.resize(im, (b, b * 16 // 9) if im.shape[0] > im.shape[1] else (b * 8 // 5, b * 9 // 10), interpolation=cv2.INTER_AREA); cv2.rectangle(q, (0, 0), (74, 24), (0, 0, 0), -1); cv2.putText(q, f"{t:.1f}", (5, 18), 0, .55, (255, 255, 255), 1, cv2.LINE_AA); M.append(q)
    sp_ = min(sp_ if bilder[0][1].shape[0] > bilder[0][1].shape[1] else 4, len(M)); M += [np.zeros_like(M[0])] * (-len(M) % sp_); cv2.imwrite(f, np.vstack([np.hstack(M[i:i + sp_]) for i in range(0, len(M), sp_)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
def innen(n, rest):
    sys.path.insert(0, HERE); import stage3d as S3, cv2
    r = sp.run([PY, f"{HERE}/stage3d.py", n, "--pruef"], capture_output=True, text=True); print(r.stdout.strip()); assert r.returncode == 0, r.stderr[-1500:]
    st = S3.Stage(n); st.load_oxi()
    if st.D.get("three"): import three3d; three3d.pruef(st)
    if not S3.QUER and not os.path.exists(f"{HERE}/../storyboards/{n}.jpg"): print("ANSEHEN Storyboard fehlt (nur bei neuen Shorts Pflicht, nicht bei Umbau und Ueberarbeiten): python3 storyboard.py", n)
    for c in st.D.get("three", []):
        if "// Referenzen:" not in open(f"{HERE}/../three/szenen/{c['clip']}.js", encoding="utf-8").read(): print("ANSEHEN Referenzen fehlen im Kopf von", c["clip"] + ".js (docs/REFERENZEN.md)")
    FPS = S3.FPS; T = f"{st.dir}/teile"; os.makedirs(T, exist_ok=True); J = f"{T}/stand.json"; alt = json.load(open(J)) if os.path.exists(J) and "--alles" not in rest else {}
    zwang = [tuple(float(x) for x in q.split("-")) for q in rest[rest.index("--teil") + 1].split(",")] if "--teil" in rest else []
    G = [0] + [int(round(c["start"] * FPS)) for c in st.V.scenes[1:]] + [st.N]; SEG = [(a, b) for a, b in zip(G, G[1:]) if b > a]; stand, neu = {}, []
    for i, (a, b) in enumerate(SEG):      # Fingerabdruck: alle 0,2 s ein kleines Bild samt Untertitel
        h = hashlib.sha1(repr([(k, [q for q in st.D.get(k, []) if a / FPS - .6 < q[0] < b / FPS + .1]) for k in ("flash", "blur")]).encode())
        for f in range(a, b, 6): im = st.raw(f / FPS); st.ui(im, f / FPS); h.update(cv2.resize(im, (216, 384), interpolation=cv2.INTER_AREA).tobytes())
        k = f"{i:02d}_{a}_{b}"; stand[k] = h.hexdigest()
        if alt.get(k) != stand[k] or not os.path.exists(f"{T}/{k}.mp4") or any(x < b / FPS and y > a / FPS for x, y in zwang): neu.append((k, a, b))
        print("Vergleich", i + 1, "/", len(SEG), flush=True)
    fertig = {k: v for k, v in alt.items() if k in stand and k not in [q[0] for q in neu]}; json.dump(fertig, open(J, "w"))
    for j, (k, a, b) in enumerate(neu):
        tmp = f"{T}/{k}.neu.mp4"; p = sp.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{S3.W}x{S3.H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-video_track_timescale", "15360", tmp], stdin=sp.PIPE)
        for f in range(a, b): p.stdin.write(st.frame(f).tobytes()); (f - a) % 90 or print(f"Szene {j + 1} von {len(neu)}, Bild {f - a} / {b - a}", flush=True)
        p.stdin.close(); assert p.wait() == 0; os.replace(tmp, f"{T}/{k}.mp4"); fertig[k] = stand[k]; json.dump(fertig, open(J, "w"))
    st.audio(); open(f"{T}/liste.txt", "w").write("".join(f"file '{k}.mp4'\n" for k in stand)); aus = f"{st.dir}/{n}-3d.mp4"
    sp.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{T}/liste.txt", "-i", f"{st.dir}/mix3d.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-2:LRA=11,aresample=44100,alimiter=limit=.80:level=0:attack=2:release=60", "-ar", "44100", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", aus], check=True)
    if os.path.getsize(aus) > 88e6:      # GitHub nimmt hoechstens 100 MB, unsere Grenze ist 90: einmal in zwei Durchgaengen kleiner kodieren (die Teile bleiben gut)
        rate = int(84e6 * 8 / st.dur / 1000 - 260); gr = os.path.getsize(aus) / 1e6; tmp = f"{T}/klein.mp4"
        for ps in (["-pass", "1", "-an", "-f", "null", "/dev/null"], ["-pass", "2", "-c:a", "copy", "-movflags", "+faststart", tmp]): sp.run(["ffmpeg", "-y", "-v", "error", "-i", aus, "-c:v", "libx264", "-preset", "slow", "-b:v", f"{rate}k", "-pix_fmt", "yuv420p", "-passlogfile", f"{T}/pass"] + ps, check=True); print("verkleinern", flush=True)
        os.replace(tmp, aus); print(f"OK      Datei von {gr:.0f} auf {os.path.getsize(aus) / 1e6:.0f} MB gebracht (Grenze 90)")
    print(f"GERENDERT {len(neu)} von {len(SEG)} Szenen:", ", ".join(f"{a / FPS:.1f}-{b / FPS:.1f} s" for _, a, b in neu) or "nichts geaendert, nur Ton", flush=True)
    if neu and len(neu) < len(SEG):       # nach einer Korrektur reicht der Blick auf die neuen Szenen
        C = cv2.VideoCapture(aus); B = []; m = max(2, 12 // len(neu))
        for _, a, b in neu:
            for q in range(m): f = int(a + (q + .5) * (b - a) / m); C.set(cv2.CAP_PROP_POS_FRAMES, f); g, im = C.read(); g and B.append((f / FPS, im))
        bogen(B[:18], f"/tmp/{n}_neu.jpg"); print(f"Bogen nur mit den neuen Szenen: /tmp/{n}_neu.jpg")
    print("FERTIG", aus, flush=True); sys.stderr.flush(); os.execv(PY, [PY, "-u", f"{HERE}/check3d.py", n])      # Endkontrolle ERSETZT diesen Prozess: Der ganze Speicher vom Rendern ist vorher frei (brach sonst bei 4 Videos ab)
if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0].startswith("-"): sys.exit(__doc__)
    n, rest = a[0], a[1:]
    if "--innen" in rest: rest.remove("--innen"); innen(n, rest)
    elif "--bilder" in rest:
        for f in [f"/tmp/{n}_bilder.jpg"] + [f"/tmp/{n}_bilder{i}.jpg" for i in range(2, 20)]: os.path.exists(f) and os.remove(f)      # scheitert die Vorschau, liegt so kein alter Bogen mehr da
        sys.argv = [sys.argv[0], n, "--preview"]; sys.path.insert(0, HERE); import stage3d as S3; st = S3.Stage(n); st.load_oxi(); ts = [float(x) for x in rest[rest.index("--bilder") + 1].split(",")]
        for i in range(0, len(ts), 12): f = f"/tmp/{n}_bilder{'' if i == 0 else i // 12 + 1}.jpg"; bogen([(t, st.frame(int(round(t * S3.FPS)))) for t in ts[i:i + 12]], f); print(f)
    else: sys.exit(aussen(n, rest))
