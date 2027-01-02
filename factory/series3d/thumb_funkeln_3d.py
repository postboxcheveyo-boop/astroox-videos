"""Thumbnail (1080x1920): python3 thumb_funkeln_3d.py <ziel.png>   (nach der Oxi-Animation). Nachtgarten, links ein bunt zackig funkelnder Punkt, rechts ein ruhiger, Oxi ratlos dazwischen."""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "funkeln-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("funkeln-3d"); st.load_oxi(); st.ui = lambda *a: None; M = st.mod; t = 1.3
def bild(P, t, oxi):
    M.garten(P, 1420, 1.06, 540); M.fernrohr(P, 175, 1400, 118, -40); M.rak(P, 930, 1370, .50)
    for x, y, f in ((270, 830, 1.), (820, 830, 0.)): P.halo(x, y, 330, (255, 236, 200), .35); M.punkt(P, x, y, 74, f)
    M.oxi_an(P, 540, 1830, 1.06); P.word("LINKS ODER", 540, 300, 190, -3, None, "cream", 0, wave=0, shine=-9, maxw=980); P.word("RECHTS?", 540, 490, 230, -3, None, "gold", 0, wave=0, shine=-9, maxw=980)
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["face"] = [(0, "wow")]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
