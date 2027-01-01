"""Thumbnail (1080x1920): python3 thumb_pluto_planet_3d.py <ziel.png>   (nach der Oxi-Animation). Pluto zittert auf der Anklagebank, der Richterhammer haengt noch in der Luft."""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "pluto-planet-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("pluto-planet-3d"); st.load_oxi(); st.ui = lambda *a: None; M = st.mod; t = 49.0
def bild(P, t, oxi):
    M.saal(P, (.50, .44, .54), False, y=980, s=.98, dunkel=.10); P.strahlen(600, 1080, 1300, (255, 214, 140), 16, .22, 0); P.halo(600, 1100, 700, (255, 190, 120), .5)
    M.pluto(P, 620, 1165, 315, "wow", (2, -7)); M.tp(P, "anklagebank", 600, 1620, 1.30, (.95, .92, .96), sh=.5); M.tp(P, "hammer_richter", 770, 635, 1.50, rot=34, frame=0, sh=.5)
    M.oxi_an(P, 210, 1860, .92); P.word("URTEIL!", 540, 320, 270, -3, None, "gold", 0, wave=0, shine=-9, maxw=980)
st.D["scenes"]["urteil"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["face"] = [(0, "wow")]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
