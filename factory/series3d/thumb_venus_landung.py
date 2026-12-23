"""Thumbnail (1080x1920): python3 thumb_venus_landung.py <ziel.png>   (nach der Oxi-Animation)"""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "venus-landung", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("venus-landung"); st.load_oxi(); st.ui = lambda *a: None; t = 1.6; import venus_landung as V
def bild(P, t, oxi):
    P.boden("venusboden", 1560, 1.12); P.halo(540, 1050, 900, (255, 190, 90), .75); P.halo(600, 1150, 620, (255, 120, 40), .6); P.p("mann_shock", 600, 1560, 1.75, None, anchor="foot", frame=12); [V.flamme(P, x, y, s, i) for i, (x, y, s) in enumerate(((330, 1600, .5), (880, 1610, .6), (980, 1560, .42)))]
    P.word("460 °C", 540, 330, 330, -3, None, "gold", 0, wave=0, shine=-9, maxw=980); P.word("AUTSCH!", 540, 590, 215, -3, None, "cream", 0, wave=0, shine=-9, maxw=900); oxi()
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (190, 1720, .66))]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
