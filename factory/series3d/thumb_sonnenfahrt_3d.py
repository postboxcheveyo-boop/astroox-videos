"""Thumbnail (1080x1920): python3 thumb_sonnenfahrt_3d.py"""
import sys; sys.argv = ["stage3d.py", "sonnenfahrt-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("sonnenfahrt-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 1.0; M = st.mod
def hook(P, t, oxi):
    w = M.Weg(540, 800, yb=1900, wb=640, kurve=170, ph=.4); P.sonne(540, 720, 300); P.eyes(540, 700, 255, "happy", t); M.strasse(P, w, 1.3)
    M.schild(P, 845, 1090, .44, ("SONNE", "150 Mio. km"), 118); P.halo(540, 1450, 520, (255, 120, 90), .35); M.heck(P, 500, 1420, .92, "frau_idle")
    P.word("MIT DEM AUTO", 540, 200, 140, -3, None, "cream", 0, wave=0, shine=-9); P.word("ZUR SONNE?", 540, 365, 170, -3, None, "gold", 0, wave=0, shine=-9)
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["warp"] = []; st.D["rumble"] = []
cv2.imwrite("/home/claude/astroox-videos/sonnenfahrt-3d.png", st.frame(int(t * 30))); print("ok")
