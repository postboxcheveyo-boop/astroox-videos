"""Thumbnail (1080x1920): python3 thumb_wasserspeicher_3d.py <ziel.png>   (nach der Oxi-Animation)"""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "wasserspeicher-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("wasserspeicher-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 7.4; import wasserspeicher_3d as V
def bild(P, t, oxi):
    V.wolke(P, 540, 760, 400, "happy", look=(0, .5)); V.glas(P, 690, 1400, 1.12, 0, (66, 9))
    P.word("140 BILLIONEN", 540, 290, 150, -3, None, "gold", 0, wave=0, shine=-9, maxw=980); P.word("OZEANE?!", 540, 430, 190, -3, None, "weiss", 0, wave=0, shine=-9, maxw=900); oxi()
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (260, 1780, .84))]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
