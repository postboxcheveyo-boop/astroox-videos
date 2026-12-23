"""Thumbnail (1080x1920): python3 thumb_apollo12_blitz.py <ziel.png>   (nach der Oxi-Animation)"""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "apollo12-blitz", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("apollo12-blitz"); st.load_oxi(); st.ui = lambda *a: None; t = 1.62; import apollo12_blitz as V
def bild(P, t, oxi):
    P.halo(600, 900, 1100, (150, 185, 255), .5); V.zugw(P, 0, 7, .9, (.62, .54, .50), 1.5, 3); V.rakete(P, 640, 1190, .72, 6, "wow", 1, 620); V.decke(P, 190, 8, 1.3, (.46, .38, .36))
    V.blitz(P, [(1000, 60), (760, 330), (716, 690), (700, 900), (735, 1190), (700, 1500), (640, 1900)], t - .02, 1., 14, 17, 9, wachs=.01); V.blitz(P, [(300, 160), (560, 420), (712, 695)], t - .02, 1., 23, 12, 5, wachs=.01); V.regen(P, .34); P.eyes(*V.lok(640, 1190, .72, 6, 0, 40), 148, "wow", t)
    P.word("2x", 300, 310, 430, -3, None, "gold", 0, wave=0, shine=-9); P.word("GETROFFEN!", 540, 590, 190, -3, None, "cream", 0, wave=0, shine=-9, maxw=1000); oxi()
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (230, 1770, .78))]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
