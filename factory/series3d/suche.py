"""Lager durchsuchen, ohne Bilder zu laden: python3 suche.py eis hoehle taucher   (Wortteile, auch mehrere)
Zeigt fertige Requisiten und Figuren mit diesem Namen, die Beschreibungen dazu aus scenes/README.md und scenes/LAGER.md und die Szenen, die sie schon benutzen.
Bild eines Fundes: python3 suche.py --bild name1 name2 ...  -> /tmp/lager.jpg"""
import sys, os, re, glob
H = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1:]; g = lambda s: s.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
N = sorted({os.path.splitext(os.path.basename(f))[0] for f in glob.glob(f"{H}/../assets/3d/props/*")})
if not a: sys.exit(__doc__)
if a[0] == "--bild":
    N_ = a[1:]; sys.argv = [sys.argv[0], "--preview"]; sys.path.insert(0, H); import cv2, numpy as np, stage3d as S
    B = []
    for n in N_:
        im = np.full((330, 300, 3), (74, 48, 40), np.uint8); sp = S.prop(n)["spr"][0]; w, h = S.W, S.H; S.W, S.H = 300, 330; S.blit(im, sp, 150, 150, 270 / max(sp.w, sp.h), 0, 1.); S.W, S.H = w, h; cv2.putText(im, n[:26], (6, 320), 0, .5, (255, 255, 255), 1, cv2.LINE_AA); B.append(im)
    B += [np.zeros_like(B[0])] * (-len(B) % min(6, len(B))); k = min(6, len(N_)); cv2.imwrite("/tmp/lager.jpg", np.vstack([np.hstack(B[i:i + k]) for i in range(0, len(B), k)])); sys.exit("/tmp/lager.jpg")
LG = f"{H}/scenes/LAGER.md"; T = [z.strip() for z in open(LG) if z.startswith(("- ", "**"))] if os.path.exists(LG) else []; SZ = {os.path.basename(f): set(re.findall(r'["\']([a-z0-9_]+)["\']', open(f).read())) for f in glob.glob(f"{H}/scenes/*.py")}
for w in map(g, a):
    F = [n for n in N if re.search(rf"(^|_){re.escape(w)}", n)] or [n for n in N if w in n]; B = [z for z in T if re.search(rf"\b{re.escape(w)}", g(z))]
    print(f"== {w}: {len(F)} Teile:", ", ".join(F[:60]) or "keine"); [print("  ·", z[:420]) for z in B[:5]]
    if F: print("  schon gezeigt in:", ", ".join(k for k, v in SZ.items() if v & set(F)) or "noch keinem 3D-Video")
