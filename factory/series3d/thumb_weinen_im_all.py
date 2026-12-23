"""Thumbnail (1080x1920): python3 thumb_weinen_im_all.py   (nach der Oxi-Animation)"""
import sys; sys.argv = ["stage3d.py", "weinen-im-all", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("weinen-im-all"); st.load_oxi(); st.ui = lambda *a: None; t = 3.0; R = st.mod
def bild(P, t, oxi):
    P.halo(540, 1080, 1100, (60, 160, 255), .6); R.kopf(P, "wein_maedchen", 610, 1130, 1.95, 20, -4); P.halo(430, 1130, 420, (120, 210, 255), .25)
    for x, y, s, r in ((150, 760, .30, 60), (905, 720, .22, -50), (960, 1420, .26, -120), (420, 1560, .20, 160)): P.p("tropfen", x, y, s, None, frame=0, rot=r, sh=.3)
    P.word("NICHT", 540, 270, 270, -3, None, "rot", 0, wave=0, shine=-9); P.word("WEINEN!", 540, 500, 236, -3, None, "cream", 0, wave=0, shine=-9); oxi()
st.D["scenes"]["hook"] = bild; st.D["theme"]["hook"] = "cold"; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["rumble"] = []; st.D["blur"] = []; st.D["warp"] = []; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (200, 1740, .62))]
cv2.imwrite(f"{S.REPO}/weinen-im-all-3d.png", st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
