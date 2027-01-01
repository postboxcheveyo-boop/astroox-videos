"""Storyboard vor dem Bauen: sechs Schluesselbilder auf EINEM Bogen, mit dem Satz, der dort laeuft. Regel: FACTORY.md, «Storyboard vor dem Bauen».
  python3 storyboard.py <name>                         sechs Zeiten von selbst: Anfang (2), Einsatz, neuer Haken, Pointe, Schluss
  python3 storyboard.py <name> --zeiten 0.5,2.4,7,33,61,70   eigene Zeiten (genau sechs)
Braucht nur Skript, Stimmen, mk3d.py und eine grobe Regie. 3D-Teile, die es noch nicht gibt, erscheinen als Platzhalter.
Oxi wird nur fuer diese sechs Bilder gerendert. Ergebnis: /tmp/<name>_storyboard.jpg und factory/storyboards/<name>.jpg"""
import sys, os, subprocess as sp
HERE = os.path.dirname(os.path.abspath(__file__))
ROLLE = ["Bild 1", "Einstieg", "Einsatz", "Neuer Haken", "Pointe", "Schluss"]
def zeiten(V):     # dort, wo Zuschauer entscheiden; am Ende eines gesprochenen Satzes (alles steht schon), nie im Szenenwechsel, ohne Doppel
    E = [round(l["t1"] - .4, 2) for c in V.scenes for l in c["lines"] if l["t1"] - .4 > c["start"] + .8]; Z = [.5]
    for ziel in (2.6, 7.5, 35., V.dur - 8., V.dur - 1.3):
        frei = [q for q in E if q > Z[-1] + 1.] or [V.dur - .6]
        Z.append(ziel if ziel == 2.6 else min(frei, key=lambda q: abs(q - ziel)))
    return Z
class Lager(dict):     # fehlende 3D-Teile als gut sichtbarer Kasten mit Namen statt unsichtbar
    def __init__(s, alt, S3): super().__init__(alt); s.S3 = S3; s.fehlt = []
    def __setitem__(s, name, P):
        if not P["meta"]:
            import cv2, numpy as np; b = np.zeros((520, 520, 4), np.uint8); cv2.rectangle(b, (20, 20), (500, 500), (200, 60, 200, 235), -1); cv2.rectangle(b, (20, 20), (500, 500), (255, 255, 255, 255), 10)
            for i, z in enumerate(["NEU:"] + [name[j:j + 14] for j in range(0, len(name), 14)]): cv2.putText(b, z, (45, 180 + i * 80), 0, 1.7, (255, 255, 255, 255), 5, cv2.LINE_AA)
            P = dict(meta=dict(P["meta"]), spr=[s.S3.Spr(b)], n=1); s.fehlt.append(name)
        super().__setitem__(name, P)
def umbruch(d, text, f, breite):
    Z = [""]
    for w in text.split(): Z = Z[:-1] + [(Z[-1] + " " + w).strip()] if d.textlength(Z[-1] + " " + w, font=f) < breite else Z + [w]
    return Z
def main(n, rest):
    sys.argv = [sys.argv[0], n, "--preview"]; sys.path.insert(0, HERE); import stage3d as S3, cv2; from PIL import Image, ImageDraw, ImageFont
    st = S3.Stage(n); ts = [float(x) for x in rest[rest.index("--zeiten") + 1].split(",")] if "--zeiten" in rest else zeiten(st.V)
    assert len(ts) == 6 and ts == sorted(ts) and 0 <= ts[0] and ts[-1] < st.dur, f"sechs aufsteigende Zeiten zwischen 0 und {st.dur:.1f} angeben, nicht {ts}"
    S3._props = Lager(S3._props, S3); F = [min(st.N - 1, int(round(t * S3.FPS))) for t in ts]
    F = [next(g for g in range(f, f - 9, -1) if int(g / S3.FPS * S3.FPS) == g) for f in F]     # stage3d rundet ab: nur Bilder nehmen, bei denen Oxi dasselbe Bild sucht
    if not os.path.exists(f"{st.dir}/oxi3d/index.json"):
        r = sp.run([sys.executable, f"{HERE}/stage3d.py", n, "--oxi", "--only", ",".join(map(str, F))], capture_output=True, text=True); assert r.returncode == 0 and "Traceback" not in r.stderr, (r.stdout + r.stderr)[-1500:]
    st.load_oxi(); B, H, R = 420, 747, 150; bild = Image.new("RGB", (B * 3 + 40, (H + R) * 2 + 30), (18, 20, 32)); d = ImageDraw.Draw(bild); ft = lambda g, b="Bold": ImageFont.truetype(f"{HERE}/../fonts/Poppins-{b}.ttf", g)
    for i, (t, f) in enumerate(zip(ts, F)):
        im = Image.fromarray(cv2.cvtColor(st.frame(f), cv2.COLOR_BGR2RGB)).resize((B, H), Image.LANCZOS); x, y = 10 + i % 3 * (B + 10), 10 + i // 3 * (H + R + 10); bild.paste(im, (x, y))
        satz = next((l for c in st.V.scenes for l in c["lines"] if l["t0"] - .3 <= t < l["t1"] + .3), None); text = " ".join(w[0] for w in satz["words"]) if satz else "(kein Text)"
        d.text((x + 4, y + H + 4), f"{i + 1}  {ROLLE[i]}  {t:.1f} s", font=ft(24), fill=(255, 150, 50))
        for j, z in enumerate(umbruch(d, ("Oxi: " if satz and satz["speaker"] == "oxi" else "") + text, ft(20), B - 8)[:3]): d.text((x + 4, y + H + 38 + j * 28), z, font=ft(20), fill=(235, 235, 240))
    os.makedirs(f"{HERE}/../storyboards", exist_ok=True)
    for z in (f"/tmp/{n}_storyboard.jpg", os.path.abspath(f"{HERE}/../storyboards/{n}.jpg")): bild.save(z, quality=82); print("STORYBOARD", z)
    if S3._props.fehlt: print("NOCH ZU BAUEN (violette Kaesten):", ", ".join(S3._props.fehlt))
    print("Zeiten", ",".join(f"{t:g}" for t in ts))
if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0].startswith("-"): sys.exit(__doc__)
    main(a[0], a[1:])
