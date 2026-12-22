"""Thumbnail (1080x1920): python3 thumb_urknall_3d.py"""
import sys; sys.argv = ["stage3d.py", "urknall-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("urknall-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 3.2; M = st.mod
def hook(P, t, oxi):
    P.word("URKNALL", 540, 330, 220, -3, None, "gold", 0, wave=0, shine=-9); P.word("IM FERNSEHER?!", 540, 520, 128, -3, None, "cream", 0, wave=0, shine=-9)
    P.halo(540, 1090, 900, (255, 150, 60), .9); P.strahlen(440, 1160, 1000, (255, 180, 80), 14, .5, 22); P.p("kommode", 560, 1640, .92, None, sh=0); M.tv(P, 560, 1070, .94, ur=1.)
    P.burst(447, 1157, t - .28, 80, "spark", 820, 1., 3); P.burst(447, 1157, t - .30, 14, "star", 620, 1., 4, size=1.1); oxi()
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["rumble"] = []; st.D["flash"] = []; st.D["oxi"]["pos"] = [(0, (215, 1800, .80))]
cv2.imwrite("/home/claude/astroox-videos/urknall-3d.png", st.frame(int(t * 30))); print("ok")
