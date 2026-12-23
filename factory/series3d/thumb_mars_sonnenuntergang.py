"""Thumbnail (1080x1920): python3 thumb_mars_sonnenuntergang.py <ziel.png>   (nach der Oxi-Animation)"""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "mars-sonnenuntergang", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("mars-sonnenuntergang"); st.load_oxi(); st.ui = lambda *a: None; t = 2.8; import mars_sonnenuntergang as V
def bild(P, t, oxi):
    V.abend(P, 1.3, 500, 1180, glow=1.25, gr=1.75); V.tp(P, "zuschauer", 740, 1800, 1.12, V.bt(1.3, .42), foot=True, frame=0)
    P.word("BLAU?!", 540, 430, 330, -3, None, "blau", 0, wave=0, shine=-9, maxw=960); oxi()
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (235, 1790, .74))]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
