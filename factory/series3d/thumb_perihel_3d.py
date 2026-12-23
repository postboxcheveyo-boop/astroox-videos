"""Thumbnail (1080x1920): python3 thumb_perihel_3d.py"""
import sys; sys.argv = ["stage3d.py", "perihel-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("perihel-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 6.9; M = st.mod
def hook(P, t, oxi):
    M.sonne(P, 540, 900, 440, "love", (-.2, .3)); P.boden("schneefeld", 1690, 1.12); P.p("schneemann", 830, 1590, 1.15, None, anchor="foot"); P.extrem("kaelte", .75); M.flocken(P, 1., 60, 1900)
    P.word("SO NAH", 540, 290, 235, -3, None, "gold", 0, wave=0, shine=-9); P.word("UND KALT?!", 540, 490, 165, -3, None, "eis", 0, wave=0, shine=-9); oxi()
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["warp"] = []; st.D["oxi"]["pos"] = [(0, (330, 1700, 1.12))]
cv2.imwrite("/home/claude/astroox-videos/perihel-3d.png", st.frame(int(t * 30))); print("ok")
