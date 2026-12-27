"""Thumbnail (1080x1920): python3 thumb_neptun_3d.py <ziel.png>   (nach der Oxi-Animation). Oxi haelt den leeren Eimer vor dem riesigen Neptun; wozu, bleibt offen."""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "neptun-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("neptun-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 5.75; M = st.mod
def bild(P, t, oxi):
    M.sterne(P, 1., 120, 1900); P.halo(540, 1160, 1000, (80, 140, 255), .5); M.nep(P, 540, 1130, 545, 0, lon=30, glow=(90, 150, 255)); P.halo(700, 1370, 620, (255, 190, 90), .45); oxi(); M.tp(P, "eimer_leer", 760, 1420, .80, rot=5, frame=4, sh=.6)
    P.word("WOZU DER", 540, 300, 190, -3, None, "cream", 0, wave=0, shine=-9, maxw=980); P.word("EIMER?", 540, 545, 270, -3, None, "gold", 0, wave=0, shine=-9, maxw=980)
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (330, 1800, 1.18))]; st.D["oxi"]["face"] = [(0, "wow")]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
