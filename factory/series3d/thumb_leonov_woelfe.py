"""Thumbnail (1080x1920): python3 thumb_leonov_woelfe.py <ziel.png>   (nach der Oxi-Animation)"""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "leonov-woelfe", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("leonov-woelfe"); st.load_oxi(); st.ui = lambda *a: None; t = 1.4; import leonov_woelfe as V
def bild(P, t, oxi):
    P.planet("earth", 900, 1900, 900, lon=30, lat=42, sun=(-36, 30), glow=(110, 170, 255)); P.halo(540, 900, 800, (120, 150, 255), .5)
    V.roehre(P, 570, 1430, .80, "leo_prall_zappelt", 545, 1215, 1.44, frame=8, rot=-52); P.burst(570, 1410, t - .22, 14, "star", 820, .9, 3, size=.8)
    P.word("PASST", 540, 330, 330, -3, None, "gold", 0, wave=0, shine=-9, maxw=960); P.word("NICHT!", 540, 590, 300, -3, None, "rot", 0, wave=0, shine=-9, maxw=880); oxi()
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (165, 1770, .62))]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
