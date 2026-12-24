"""Thumbnail (1080x1920): python3 thumb_dino_asteroid_3d.py"""
import sys; sys.argv = ["stage3d.py", "dino-asteroid-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("dino-asteroid-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 1.0; M = st.mod
def hook(P, t, oxi):
    M.himmel(P, (120, 40, 96), (255, 176, 96), 1250); M.feuerball(P, 640, 700, 330, -48); M.wiese(P, (.80, .84, .98), 1620)
    P.p("langhals", 300, 1390, .86, anchor="foot", sh=.3, phase=.4); P.p("trike", 800, 1440, .86, anchor="foot", sh=.3); P.p("dino", 540, 1500, .74, anchor="foot", sh=.3)
    P.word("DINO-ASTEROID", 540, 250, 128, -3, None, "cream", 0, wave=0, shine=-9); P.word("IM FRÜHLING?", 540, 420, 152, -3, None, "gold", 0, wave=0, shine=-9); oxi()
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["warp"] = []; st.D["rumble"] = []; st.D["oxi"]["pos"] = [(0, (215, 1800, .72))]
cv2.imwrite("/home/claude/astroox-videos/dino-asteroid-3d.png", st.frame(int(t * 30))); print("ok")
