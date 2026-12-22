"""Thumbnails (1280x720) fuer «Lichtreise»: python3 thumb_lichtreise.py   (A Andromeda, B Rand)"""
import sys, os, json, shutil
B = "/home/claude/fx/series"; Z = f"{B}/lichtreise-thumb"; Q = f"{B}/lichtreise-k1"; os.makedirs(Z, exist_ok=True); shutil.copytree(f"{Q}/vo", f"{Z}/vo", dirs_exist_ok=True); shutil.copy(f"{Q}/long3d.json", Z); H = os.path.dirname(os.path.abspath(__file__)); f = f"{H}/scenes/lichtreise_thumb.py"
if not os.path.exists(f):
    open(f, "w").write('import ablaeufe\ndef direct(V):\n    L = lambda P, t, oxi: oxi(); K = [c["key"] for c in V.scenes]; J = lambda y, l: dict(yaw=y, look=[l, 12], tilt=6)\n    return dict(mood="epic", theme={k: "deep" for k in K}, trans={}, scenes={k: L for k in K}, cam=[(0, (0, 0, 1.))], kapsel=[(0, 99)], oxi=dict(keys=[(0, "up", J(14, 14)), (3, "shock", J(18, 20)), (6, "point", J(16, 18))], pos=[(0, (40, 1150, .66))], face=[(0, "joy"), (2.8, "wow"), (5.8, "wow")]), sfx=[])\n')
sys.argv = ["stage3d.py", "lichtreise-thumb", "--preview", "1"]; import cv2, numpy as np, subprocess, stage3d as S, ablaeufe, bausteine
if not os.path.exists(f"{Z}/oxi3d/test.json"): subprocess.run([sys.executable, f"{H}/stage3d.py", "lichtreise-thumb", "--oxi", "--only", "60,130,210"], check=True)
st = S.Stage("lichtreise-thumb"); st.load_oxi(); st.ui = lambda *a: None; k0 = st.keys[0]
def los(name, t, fn, pos, th):
    st.D["scenes"][k0] = fn; st.D["theme"][k0] = th; st.D["oxi"]["pos"] = [(0, pos)]; im = st.frame(int(t * 30)); im = cv2.resize(im, (1280, 720), interpolation=cv2.INTER_AREA); d = f"{H}/../lang/lichtreise"; cv2.imwrite(f"{d}/{name}.png", im, [cv2.IMWRITE_PNG_COMPRESSION, 9])
    if os.path.getsize(f"{d}/{name}.png") > 1.95e6: subprocess.run(["pngquant", "--force", "--quality", "80-98", "-o", f"{d}/{name}.png", f"{d}/{name}.png"])
    print(name, os.path.getsize(f"{d}/{name}.png") // 1000, "KB")
def streif(P, x, y, x0, y0, th=70):      # Lichtspur hinter der Kapsel
    for q, c, w in ((0, (255, 170, 70), 1.), (-46, (90, 160, 255), .5), (46, (255, 90, 200), .5)): P.trail([(x0 + (x - x0) * i / 12, y0 + q + (y - y0) * i / 12) for i in range(13)], c, th * w)
def A(P, t, oxi):
    P.halo(1010, 700, 900, (120, 150, 255), .7); P.galaxie("galaxie", 1020, 690, 620); P.halo(1010, 690, 330, (255, 214, 150), .8); oxi(); P.word("WIE WEIT?", 1060, 1210, 260, -3, None, "gold", 0, wave=0, shine=-9, maxw=840)
def B_(P, t, oxi):
    r = np.random.default_rng(5); P.halo(1130, 720, 760, (255, 200, 110), .55)
    for i in range(26): a, d = r.uniform(0, 6.28), r.uniform(330, 640); P.galaxie("galaxie", 1080 + d * np.cos(a) * 1.0, 720 + d * np.sin(a) * .8, r.uniform(34, 78))
    P.strahlen(1080, 720, 520, (255, 190, 100), 16, .7, 10); P.p("frage", 1080, 730, 1.5) if os.path.exists(f"{S.PLIB}/frage.json") else P.word("?", 1080, 740, 620, -3, None, "gold", 0, wave=0, shine=-9); oxi(); P.word("DER RAND", 1075, 1225, 230, -3, None, "eis", 0, wave=0, shine=-9, maxw=780)
los("thumb_A", 2., A, (20, 1230, .84), "deep"); los("thumb_B", 4.34, B_, (20, 1230, .84), "teal")
