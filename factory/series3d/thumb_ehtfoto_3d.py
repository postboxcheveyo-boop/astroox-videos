"""Thumbnail (1080x1920): python3 thumb_ehtfoto_3d.py"""
import sys; sys.argv = ["stage3d.py", "ehtfoto-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("ehtfoto-3d"); st.load_oxi(); st.ui = lambda *a: None; M = st.mod; t = st.V.wt("hook", 1, "Donut") + .15
def hook(P, t, oxi):
    P.strahlen(540, 1000, 1250, (255, 150, 70), 16, .5, 12); P.word("DAS ERSTE FOTO", 540, 330, 124, -3, None, "cream", 0, wave=0, shine=-9, maxw=960); P.word("SCHWARZES LOCH", 540, 480, 124, -3, None, "gold", 0, wave=0, shine=-9, maxw=960)
    M.foto(P, 540, 1010, 1.02, -5, 1.); P.halo(170, 1590, 420, (255, 120, 180), .7); P.p("donut", 235, 1500, .50, None, rot=-12); oxi()
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["rumble"] = []; st.D["flash"] = []; st.D["oxi"]["pos"] = [(0, (770, 1840, .86))]
cv2.imwrite("/home/claude/astroox-videos/ehtfoto-3d.png", st.frame(int(round(t * 30)))); print("ok", t)
