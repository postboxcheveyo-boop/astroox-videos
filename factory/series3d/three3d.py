"""Echte 3D-Hoehepunkte mit Three.js (1-2 pro Video). Anleitung: factory/three/README.md
  python3 three3d.py <name> --bilder 3.2,4.1     Probebilder (klein) auf einem Bogen: /tmp/<name>_three.jpg
  python3 three3d.py <name>                      alle Bilder rendern (macht beim naechsten Aufruf weiter; 9 Minuten pro Aufruf, «LAEUFT NOCH» = nochmals aufrufen)
  python3 three3d.py <name> --paket              Auftraege fuer die Render-Station (Laptop des Nutzers): schreibt pro Hoehepunkt ein Paket und druckt den Auftrag
  python3 three3d.py <name> --holen <clip> t1.mp4 t2.mp4   fertige Teile vom Laptop einsetzen (Reihenfolge wie im Auftrag)
In der Regie (direct): three=[dict(clip="datei_in_szenen", t0=3.2, t1=8.0, worte={"klebt": ["KLEBT!", "rot"]}, teile=["hantel"])]
Untertitel, Balken, Blitz und Ton kommen wie immer von stage3d.py dazu."""
import sys, os, json, hashlib, time, base64, shutil, threading, subprocess as sp, http.server, functools
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(HERE, ".."); TR = os.path.join(F, "three"); ARB = "/home/claude/three"; N_, W, H = 6, 1080, 1920
def daten(st, c): return dict(t0=c["t0"], t1=c["t1"], fps=30, worte=[[w[0], round(L["t0"] + w[1], 3)] for s in st.V.scenes for L in s["lines"] for w in L["words"]], mund=[round(float(st.mouth[min(st.N - 1, f)]), 3) for f in range(int(c["t0"] * 30), int(c["t1"] * 30) + 2)] if getattr(st, "mouth", None) is not None else [0])
def spanne(c): return range(int(round(c["t0"] * 30)), int(round(c["t1"] * 30)))
def ordner(st, c): return f"{st.dir}/three/{c['clip']}"
def stempel(st, c): return hashlib.sha1((open(f"{TR}/buehne.js").read() + open(f"{TR}/szenen/{c['clip']}.js").read() + json.dumps([c, daten(st, c)], sort_keys=True)).encode()).hexdigest()
def finde(st, t):      # Hoehepunkt zur Zeit t oder None
    f = int(t * 30 + .01)
    return next(((c, f) for c in st.D.get("three", []) if f in spanne(c)), None)
def bild(st, c, f):
    p = f"{ordner(st, c)}/{f:05d}.jpg"; im = cv2.imread(p) if os.path.exists(p) else None
    if im is None: im = np.full((H, W, 3), 60, np.uint8); cv2.putText(im, "three3d.py noch nicht gerendert", (60, 700), 0, 1.6, (255, 255, 255), 3)
    return np.ascontiguousarray(im)
def pruef(st):       # vor dem Endrender: ist alles da und aktuell?
    for c in st.D.get("three", []):
        D = ordner(st, c); S = f"{D}/stand.txt"; fehlt = [f for f in spanne(c) if not os.path.exists(f"{D}/{f:05d}.jpg")]
        assert not fehlt and os.path.exists(S) and open(S).read() == stempel(st, c), f"Hoehepunkt {c['clip']} fehlt oder ist veraltet: zuerst python3 three3d.py {st.name}"
def bau(c):
    for d in ("teile", "bilder"): os.makedirs(f"{ARB}/{d}", exist_ok=True)
    if not os.path.exists(f"{ARB}/node_modules/three"): sp.run("npm init -y >/dev/null && npm i --silent three@0.188.0 esbuild", shell=True, cwd=ARB, check=True)
    for g in os.listdir(f"{F}/assets/3d/three"): shutil.copy(f"{F}/assets/3d/three/{g}", f"{ARB}/teile/{g}")
    for g in os.listdir(f"{F}/assets/3d/planets"):
        if g.endswith(".jpg") and not os.path.exists(f"{ARB}/bilder/{g}"): shutil.copy(f"{F}/assets/3d/planets/{g}", f"{ARB}/bilder/{g}")
    M = f"{ARB}/teile/worte.json"; da = json.load(open(M)) if os.path.exists(M) else {}; w = {k: v for k, v in c.get("worte", {}).items() if da.get(k) != list(v)}; t = [x for x in c.get("teile", []) if not os.path.exists(f"{ARB}/teile/{x}.glb")]
    if w or t: r = sp.run([sys.executable, f"{TR}/teile.py", f"{ARB}/teile", json.dumps(dict(teile=t, worte=w))], capture_output=True, text=True); assert "TEILE FERTIG" in r.stdout, (r.stdout + r.stderr)[-1500:]; da.update({k: list(v) for k, v in w.items()}); json.dump(da, open(M, "w"))
    sp.run([f"{ARB}/node_modules/.bin/esbuild", f"{TR}/szenen/{c['clip']}.js", "--bundle", "--minify", f"--outfile={ARB}/{c['clip']}.js", "--log-level=error"], check=True, env=dict(os.environ, NODE_PATH=f"{ARB}/node_modules"))
    open(f"{ARB}/{c['clip']}.html", "w").write(f"<!doctype html><meta charset=utf8><body><script src={c['clip']}.js></script>")
def paket(st, c):      # alles in einer JS-Datei: Teile, Bilder, Zeiten, Szene
    import re; bau(c); q = open(f"{TR}/szenen/{c['clip']}.js").read() + open(f"{TR}/buehne.js").read(); b = lambda p: base64.b64encode(open(p, "rb").read()).decode(); P = {}
    for g in sorted(os.listdir(f"{ARB}/teile")):
        n = g[:-4]
        if g.endswith(".glb") and re.search(rf"""['"]{re.escape(n)}['"]""", q): P[f"teile/{g}"] = b(f"{ARB}/teile/{g}")
    for g in sorted(os.listdir(f"{ARB}/bilder")):
        if re.search(rf"""['"]{re.escape(g[:-4])}['"]""", q): P[f"bilder/{g}"] = b(f"{ARB}/bilder/{g}")
    z = f"{ARB}/paket_{st.name}_{c['clip']}.js"; open(z, "w").write(f"window.PAKET={json.dumps(P)};window.DATEN={json.dumps(daten(st, c))};\n" + open(f"{ARB}/{c['clip']}.js").read())
    assert os.path.getsize(z) < 31e6, "Paket ueber 31 MB: weniger Teile verwenden"; r = spanne(c)
    print("PAKET", z, round(os.path.getsize(z) / 1e6, 1), "MB"); print("AUFTRAG", json.dumps(dict(status="wartet", video=st.name, clip=c["clip"], von=r[0], bis=r[-1] + 1, n=N_, stempel=stempel(st, c), erstellt=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())), ensure_ascii=False))
def holen(st, c, dateien):
    D = ordner(st, c); os.makedirs(D, exist_ok=True); R_ = spanne(c); i = 0
    for g in os.listdir(D): os.remove(f"{D}/{g}")
    for p in dateien:
        m = json.loads(sp.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=color_space,color_range,width,height", "-of", "json", p], capture_output=True, text=True, check=True).stdout)["streams"][0]; assert (m["width"], m["height"]) == (W, H), m
        x = sp.Popen(["ffmpeg", "-v", "error", "-i", p, "-fps_mode", "passthrough", "-vf", f"scale=in_color_matrix={'bt709' if m.get('color_space') == 'bt709' else 'bt601'}:in_range={'pc' if m.get('color_range') == 'pc' else 'tv'}:out_range=pc:flags=accurate_rnd+full_chroma_int,format=bgr24", "-f", "rawvideo", "-"], stdout=sp.PIPE)
        while len(b := x.stdout.read(W * H * 3)) == W * H * 3: assert i < len(R_), "mehr Bilder als erwartet"; cv2.imwrite(f"{D}/{R_[i]:05d}.jpg", np.frombuffer(b, np.uint8).reshape(H, W, 3), [cv2.IMWRITE_JPEG_QUALITY, 97]); i += 1
        assert x.wait() == 0
    assert i == len(R_), f"{i} statt {len(R_)} Bilder: Teile fehlen oder falsche Reihenfolge"; open(f"{D}/stand.txt", "w").write(stempel(st, c)); print("FERTIG", c["clip"], i, "Bilder vom Laptop eingesetzt")
class Seite:
    def __init__(s, c, D, w=W, h=H):
        from playwright.sync_api import sync_playwright
        class Q(http.server.SimpleHTTPRequestHandler):
            def log_message(s, *a): pass
        s.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=ARB)); threading.Thread(target=s.srv.serve_forever, daemon=True).start(); s.p = sync_playwright().start(); s.b = s.p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); s.pg = s.b.new_page(); s.pg.set_default_timeout(600000); s.f = []
        s.pg.on("pageerror", lambda e: s.f.append(str(e))); s.pg.on("console", lambda m: s.f.append(m.text[:500]) if m.type == "error" and "favicon" not in m.text and "404" not in m.text else None); s.pg.goto(f"http://127.0.0.1:{s.srv.server_port}/{c['clip']}.html"); s.pg.evaluate("([w,h,D])=>init(w,h,D)", [w, h, D]); assert not s.f, s.f[:3]
    def bild(s, t, n=N_): d = s.pg.evaluate("([t,n])=>frame(t,n)", [t, n]); assert not s.f, s.f[:3]; return base64.b64decode(d.split(",")[1])
    def zu(s): s.b.close(); s.p.stop(); s.srv.shutdown()
def rendern(st, c, grenze=530):
    bau(c); D = ordner(st, c); os.makedirs(D, exist_ok=True); S = f"{D}/stand.txt"; neu = stempel(st, c); t0 = time.time(); alt = open(S).read() if os.path.exists(S) else ""
    if alt != neu:
        for g in os.listdir(D): os.remove(f"{D}/{g}")
        open(S, "w").write(neu)
    offen = [f for f in spanne(c) if not os.path.exists(f"{D}/{f:05d}.jpg")]
    if not offen: print("FERTIG", c["clip"], len(spanne(c)), "Bilder"); return True
    pg = Seite(c, daten(st, c)); k = 0
    for f in offen:
        if time.time() - t0 > grenze: break
        b = pg.bild(f / 30); q = f"{D}/{f:05d}.jpg"; open(q + ".t", "wb").write(b); os.replace(q + ".t", q); k += 1
    pg.zu(); print(f"{c['clip']}: {k} Bilder in {(time.time() - t0) / 60:.1f} Min., noch offen {len(offen) - k}"); return k == len(offen)
if __name__ == "__main__":
    sys.path.insert(0, HERE); import stage3d as S3; a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    st = S3.Stage(a[0]); st.load_oxi(); T = st.D.get("three", []); assert T, "In direct() fehlt three=[...]"
    if "--paket" in a: [paket(st, c) for c in T if not (os.path.exists(f"{ordner(st, c)}/stand.txt") and open(f"{ordner(st, c)}/stand.txt").read() == stempel(st, c) and all(os.path.exists(f"{ordner(st, c)}/{f:05d}.jpg") for f in spanne(c)))]
    elif "--holen" in a: i = a.index("--holen"); holen(st, next(c for c in T if c["clip"] == a[i + 1]), a[i + 2:])
    elif "--bilder" in a:
        import fertig; ts = [float(x) for x in a[a.index("--bilder") + 1].split(",")]; B = []
        for c in T:
            m = [t for t in ts if c["t0"] <= t < c["t1"]]
            if m: bau(c); pg = Seite(c, daten(st, c), 540, 960); B += [(t, cv2.imdecode(np.frombuffer(pg.bild(t, 4), np.uint8), 1)) for t in m]; pg.zu()
        fertig.bogen(B, f"/tmp/{a[0]}_three.jpg", 360); print(f"/tmp/{a[0]}_three.jpg")
    else:
        t0 = time.time(); ok = all([rendern(st, c, 530 - (time.time() - t0)) for c in T]); print("HOEHEPUNKTE FERTIG" if ok else "LAEUFT NOCH -> denselben Befehl nochmals aufrufen")
