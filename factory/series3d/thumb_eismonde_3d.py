"""Thumbnail (1080x1920): python3 thumb_eismonde_3d.py"""
import sys; sys.argv = ["stage3d.py", "eismonde-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("eismonde-3d"); st.load_oxi(); st.ui = lambda *a: None; t = .8; M = st.mod
def hook(P, t, oxi):
    x, y, R = 560, 1060, 400; px, py = M.enc(P, x, y, R, 205, 1., 800, 10, "wow", (.6, -1))
    [M.bogen(P, px, py, i, (.18 + i * .083) % .8, 1.) for i in range(9)]
    P.p("pflaster", 905, 1500, 1.05, None, rot=-24, sh=.3)
    P.word("DIESER MOND IST", 540, 270, 112, -3, None, "cream", 0, wave=0, shine=-9); P.word("UNDICHT!", 540, 440, 205, -3, None, "blau", 0, wave=0, shine=-9); oxi()
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["warp"] = []; st.D["oxi"]["pos"] = [(0, (285, 1700, 1.0))]
cv2.imwrite("/home/claude/astroox-videos/eismonde-3d.png", st.frame(int(t * 30))); print("ok")
