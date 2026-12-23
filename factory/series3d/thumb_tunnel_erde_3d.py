"""Thumbnail (1080x1920): python3 thumb_tunnel_erde_3d.py <ziel.png>   (nach der Oxi-Animation)"""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "tunnel-erde-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("tunnel-erde-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 3.75; import tunnel_erde_3d as K
def bild(P, t, oxi):
    K.welt(P, "es", 900); P.halo(540, 1720, 620, (255, 120, 30), 1.); P.halo(540, 1800, 420, (255, 210, 110), 1.)
    P.p("sp_faellt", 540, 1200, .84, None, rot=-14, frame=8, sh=.3); K.strich.__doc__; [K.linie(P, [(400 + i * 70, 960 + (i * 97) % 160), (400 + i * 70, 1060 + (i * 97) % 160)], 8, (255, 236, 200), .45) for i in range(5) if i != 2]
    P.word("38 MIN", 540, 290, 330, -3, None, "gold", 0, wave=0, shine=-9, maxw=960); P.word("BIS NEUSEELAND", 540, 500, 200, -3, None, "cream", 0, wave=0, shine=-9, maxw=960); oxi()
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (880, 1830, .66))]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
