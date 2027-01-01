"""Lange Videos im 3D-Look (1920x1080): ein Video = mehrere Teile, die verschiedene Agenten gleichzeitig bauen.

  python3 long3d.py teile <projekt>          aus long/<projekt>/ (script.py, el/) die Teile series/<projekt>-k1 ... anlegen: Stimmen, Wortzeiten, Zeitplan.
                                             Aufteilung in long/<projekt>/teile.json: [{"name": "k1", "szenen": ["hook", ...], "kapitel": [["hook", "Einstieg"], ...], "mood": "epic"}, ...]
                                             Fehlen die Oxi-Aufnahmen noch: stille Platzhalter (Regie geht schon, Oxis Animation und Render erst danach).
  python3 long3d.py fertig <projekt> <aus.mp4>   alle Teile verbinden, Ton mischen (Musik pro Teil, Effekte, Stimmen, -14 LUFS), Untertitel und Kapitel schreiben

  python3 long3d.py abgeben <projekt> k3     fertigen Teil (Video, Stimmen, Effekte, Zeiten) auf den Branch lang-<projekt>-k3 legen
  python3 long3d.py holen <projekt>          alle abgegebenen Teile herunterladen (vor «fertig»)

Regie, Vorschau und Render eines Teils wie beim Short: new3d.py, fertig.py <projekt>-k1 ... (das Querformat wird am Namen in long3d.json erkannt)."""
import sys, os, json, shutil, subprocess as sp, importlib.util, re
H = os.path.dirname(os.path.abspath(__file__)); LONG, SER = "/home/claude/fx/long", "/home/claude/fx/series"
def skript(p): s = importlib.util.spec_from_file_location("s", f"{LONG}/{p}/script.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def _wortzeiten(p, meta, S, ch):
    """Echte Wortzeiten aus long/<p>/el/*.words.json (Helmut Tempo 1.1) statt der geschaetzten, die in langen Zeilen bis 5 s danebenlagen (1.1.2027 fest eingebaut, vorher wortzeiten(V) in lichtreise_k3.py)."""
    bu = lambda s: len(re.sub(r"[^a-zäöüß]", "", s.lower())); sp = {}; E = f"{LONG}/{p}/el"
    for nm, idxs, te in [(f"helmut_{i + 1}", x, 1.1) for i, x in enumerate(ch["helmut"])] + [("oxi", ch["oxi"], 1.)]:
        if not os.path.exists(f"{E}/{nm}.words.json"): continue
        w = json.load(open(f"{E}/{nm}.words.json")); w = w if isinstance(w, list) else w["words"]; w = [x for x in w if x.get("type", "word") == "word" and x["text"].strip() and not x["text"].startswith("[")]; q = 0; ende = -9.
        for i in idxs:
            need, got, a = bu(S.LINES[i][1]), 0, q
            while q < len(w) and got < need: got += bu(w[q]["text"]); q += 1
            W = [x for x in w[a:q] if bu(x["text"])]
            if W: lo = max((ende + W[0]["start"]) / 2 if a else 0., W[0]["start"] - .08); sp[i] = [((x["start"] - lo) / te, (x["end"] - lo) / te) for x in W]; ende = W[-1]["end"]
    M = json.load(open(meta)); fehlt = []
    for m in M:
        s = sp.get(m["idx"]); k = [i for i, x in enumerate(m["words"]) if re.search(r"\w", x[0])]
        if s and len(s) != len(k) and "minus" in S.LINES[m["idx"]][1]:       # angezeigt «-110» = gesprochen «minus hundertzehn»
            g = S.LINES[m["idx"]][1].lower().split(); j = [i for i, x in enumerate(g) if x == "minus"]
            if len(g) == len(s): s = [(s[i][0], s[i + 1][1]) if i in j else s[i] for i in range(len(s)) if i - 1 not in j]
        if not s or len(s) != len(k) or s[-1][1] > m["dur"] + .6: fehlt.append(m["idx"]); continue
        for i, (a, b) in zip(k, s): m["words"][i] = [m["words"][i][0], round(a, 3), round(b, 3)]
        for i in range(1, len(m["words"])):
            if i not in k: m["words"][i] = [m["words"][i][0], m["words"][i - 1][2], m["words"][i - 1][2] + .05]
    json.dump(M, open(meta, "w"), ensure_ascii=False); print("  Wortzeiten aus den Aufnahmen:", len(M) - len(fehlt), "von", len(M), "Zeilen", f"(geschaetzt: {fehlt})" if fehlt else "")
def teile(p):
    S = skript(p); L = S.LINES; ch = json.load(open(f"{LONG}/{p}/el/chunks.json")); echt = os.path.exists(f"{LONG}/{p}/el/oxi.mp3"); w = p
    if not echt:       # Arbeitskopie mit Platzhaltern (long/_* wird nie committet)
        w = "_" + p; shutil.copytree(f"{LONG}/{p}", f"{LONG}/{w}", dirs_exist_ok=True, ignore=shutil.ignore_patterns("vo*")); json.dump(dict(ch, oxi=[]), open(f"{LONG}/{w}/el/chunks.json", "w"))
        for i in ch["oxi"]: d = .45 + .062 * len(L[i][1]); sp.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anoisesrc=a=0.02:d={d:.2f}", "-ar", "44100", f"{LONG}/{w}/el/line_{i}.mp3"], check=True)
        print("PLATZHALTER fuer Oxi (Aufnahme fehlt noch)")
    r = sp.run([sys.executable, f"{LONG}/make_vo_el.py", w], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-1500:]; print("\n".join(z for z in r.stdout.splitlines() if "lines" in z)); M = json.load(open(f"{LONG}/{w}/vo/meta_0.json")); PA = {k: v for k, v in S.PAUSES.items()}; tot = 0
    for T in json.load(open(f"{LONG}/{p}/teile.json")):
        n = f"{p}-{T['name']}"; D = f"{SER}/{n}"; os.makedirs(f"{D}/vo", exist_ok=True); aus = []; z = {}
        for m in M:
            if m["scene"] not in T["szenen"]: continue
            i = m["idx"]; f, raw = f"{D}/vo/{i}.wav", f"{D}/vo/raw_{i}.wav"; shutil.copy(m["file"], f); shutil.copy(m["raw"], raw); k = m["scene"]; aus.append(dict(idx=i, key=k, line=z.get(k, 0), file=f, raw=raw, dur=m["dur"], shown=m["shown"], speaker=m["speaker"], nach=PA.get(m["shown"], 0))); z[k] = z.get(k, 0) + 1
        json.dump(aus, open(f"{D}/vo/meta_raw.json", "w"), indent=1, ensure_ascii=False); sp.run([sys.executable, f"{SER}/word_times.py", n], check=True, stdout=sp.DEVNULL)
        E = json.load(open(f"{D}/vo/meta.json")); [e.setdefault("nach", a["nach"]) for e, a in zip(E, aus)]; json.dump(E, open(f"{D}/vo/meta.json", "w"), ensure_ascii=False)
        _wortzeiten(p, f"{D}/vo/meta.json", S, ch)
        json.dump(dict(projekt=p, **T), open(f"{D}/long3d.json", "w"), ensure_ascii=False); import engine_time as ET; V = ET.Timeline(n); tot += V.dur; print(f"{n}: {V.dur:.1f} s, Szenen " + " ".join(f"{c['key']} {c['end'] - c['start']:.0f}s" for c in V.scenes))
    print(f"zusammen {int(tot // 60)}:{tot % 60:04.1f}")
def fertig(p, aus):
    import numpy as np, soundfile as sf; sys.argv = [sys.argv[0], "--preview"]; sys.path.insert(0, H); SR = 44100; B = f"{LONG}/{p}"; TT = json.load(open(f"{B}/teile.json")); V_, X_, liste, plan, srt, kap, t0 = [], [], [], [], [], [], 0.
    sys.path.insert(0, f"{H}/../assets"); import soundlib as SL
    ts = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}"
    for T in TT:
        n = f"{p}-{T['name']}"; D = f"{SER}/{n}"; J = json.load(open(f"{D}/teil.json")); v, _ = sf.read(f"{D}/vo3d.wav", dtype="float32"); x, _ = sf.read(f"{D}/fx3d.wav", dtype="float32"); d = float(sp.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", f"{D}/{n}-3d.mp4"])) / 30
        q = int(round(d * SR)); fit = lambda a: np.pad(a[:q], ((0, max(0, q - len(a))), (0, 0))); V_.append(fit(v)); X_.append(fit(x)); liste.append(f"file '{D}/{n}-3d.mp4'\n"); plan += [(t0 + a, t0 + b, m) for a, b, m in (J.get("musik") or [(0, d, T.get("mood", "mysterious"))])]; srt += [(t0 + a, t0 + b, s) for a, b, s in J["zeilen"]]; kap += [(t0 + J["szenen"][k], name) for k, name in T.get("kapitel", [])]; t0 += d
    vo, fx = np.concatenate(V_), np.concatenate(X_); n = len(vo); mus = SL.music_plan(plan, n / SR)[:n]; mus = np.pad(mus, ((0, n - len(mus)), (0, 0))); mus *= .75 * SL.rms(vo) / max(1e-6, SL.rms(mus, active=False)); env = np.convolve(np.abs(vo.mean(1)), np.ones(9000) / 9000, "same"); env /= np.percentile(env, 99.5) + 1e-9
    dk, fd = (1 - .74 * np.clip(env * 5, 0, 1))[:, None], (1 - .40 * np.clip(env * 4, 0, 1))[:, None]; e = np.ones(n); k = int(2.5 * SR); e[-k:] = np.linspace(1, 0, k); sf.write(f"{B}/mix.wav", np.tanh(mus * dk * .95 * e[:, None] + fx * fd * .9 + vo * 1.15), SR, subtype="PCM_24"); open(f"{B}/liste3d.txt", "w").writelines(liste)
    sp.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{B}/liste3d.txt", "-i", f"{B}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=.80:level=0", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", aus], check=True)
    L = f"{H}/../lang/{p}"; os.makedirs(L, exist_ok=True); open(f"{L}/untertitel.srt", "w").write("".join(f"{i}\n{ts(a)} --> {ts(b)}\n{s}\n\n" for i, (a, b, s) in enumerate(srt, 1))); C = "\n".join(f"{int(t // 60)}:{int(t % 60):02d} {s}" for t, s in kap); C = re.sub(r"^0:\d\d ", "0:00 ", C); f = f"{L}/youtube.md"
    if os.path.exists(f): s = open(f).read(); open(f, "w").write(re.sub(r"(Kapitel:?\n)((?:\d+:\d\d [^\n]*\n?)+)", lambda m: m[1] + C + "\n", s, count=1))
    print(C); print("FERTIG", aus, f"{int(t0 // 60)}:{t0 % 60:04.1f}")
def abgeben(p, k):
    n = f"{p}-{k}"; D = f"{SER}/{n}"; a = sys.argv; sys.argv = ["x"]; sys.path.insert(0, LONG); import deliver_long as DL; sys.argv = a
    for f in ("vo3d", "fx3d"): sp.run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/{f}.wav", f"{D}/{f}.flac"], check=True)
    assert "dry" not in a; J = json.load(open(f"{D}/vo/meta.json")); echt = os.path.exists(f"{LONG}/{p}/el/oxi.mp3"); echt or sys.exit("NICHT abgegeben: Oxi ist noch ein Platzhalter")
    c = DL.push(f"lang-{n}", {f"{n}-3d.mp4": f"{D}/{n}-3d.mp4", "vo3d.flac": f"{D}/vo3d.flac", "fx3d.flac": f"{D}/fx3d.flac", "teil.json": f"{D}/teil.json"}, f"{n}: Teil fertig"); print("ABGEGEBEN", f"lang-{n}", c)
def holen(p):
    R = os.path.realpath(f"{H}/../.."); g = lambda *c: sp.run(["git", "-C", R, *c], check=True, capture_output=True)
    for T in json.load(open(f"{LONG}/{p}/teile.json")):
        n = f"{p}-{T['name']}"; D = f"{SER}/{n}"; os.makedirs(D, exist_ok=True)
        try: g("fetch", "-q", "--depth", "1", "origin", f"refs/heads/lang-{n}")
        except sp.CalledProcessError: print("fehlt noch:", n); continue
        for f in (f"{n}-3d.mp4", "vo3d.flac", "fx3d.flac", "teil.json"): open(f"{D}/{f}", "wb").write(g("show", f"FETCH_HEAD:{f}").stdout)
        for f in ("vo3d", "fx3d"): sp.run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/{f}.flac", "-c:a", "pcm_s24le", f"{D}/{f}.wav"], check=True)
        print("geholt:", n)
if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    a = sys.argv[1:]; dict(teile=teile, fertig=fertig, abgeben=abgeben, holen=holen)[a[0]](*a[1:])
