"""Thumbnail (1080x1920): python3 thumb_bethlehem_3d.py"""
import sys; sys.argv = ["stage3d.py", "bethlehem-3d", "--preview", "1"]
import cv2, stage3d as S, bausteine
st = S.Stage("bethlehem-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 3.0
def hook(P, t, oxi):
    P.strahlen(540, 760, 760, (255, 205, 110), 14, .6, 6); P.halo(540, 760, 560, (255, 210, 120), .9); P.p("stern8", 540, 760, 1.05, None, frame=0, sh=0);
    P.p("bethlehem", 560, 1290, 1.02, None, sh=.3); P.p("kamel", 700, 1600, .62, None, anchor="foot", frame=6)
    P.word("Kein", 540, 300, 250, -3, None, "cream", 0, wave=0, shine=-9); P.word("Stern?!", 540, 520, 250, -3, None, "gold", 0, wave=0, shine=-9); oxi()
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["oxi"]["pos"] = [(0, (260, 1700, .98))]
cv2.imwrite("/home/claude/astroox-videos/bethlehem-3d.png", st.frame(int(t * 30))); print("ok")
