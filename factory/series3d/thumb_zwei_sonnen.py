"""Thumbnail (1080x1920): python3 thumb_zwei_sonnen.py <ziel.png>   (nach der Oxi-Animation)"""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "zwei-sonnen", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("zwei-sonnen"); st.load_oxi(); st.ui = lambda *a: None; t = 53.8; import zwei_sonnen as K
def bild(P, t, oxi):
    K.himmel(P, (10, 14, 50), (70, 74, 140), 1., -60, 1250); K.stern2(P, 330, 800, 225, "g"); K.stern2(P, 830, 700, 84, "k"); K.tp(P, "moonfloor", 540, 1690, 1.30, (1.12, .92, .72)); P.halo(540, 1500, 700, (120, 190, 255), .25)
    P.extrem("kaelte", .62); K.tp(P, "creme_eis", 800, 1400, 1.02, frame=4, sh=.45); oxi()
    P.word("–85", 540, 300, 430, -3, None, "eis", 0, wave=0, shine=-9, maxw=980); P.word("GRAD", 540, 540, 190, -3, None, "cream", 0, wave=0, shine=-9, maxw=960)
st.D["scenes"]["abend"] = bild; K._z["brille"] = []; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (330, 1790, 1.08))]; st.D["oxi"]["face"] = [(0, "sad")]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
