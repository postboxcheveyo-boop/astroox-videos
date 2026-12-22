"""Thumbnail (1080x1920): python3 thumb_schnellstes_objekt_3d.py"""
import sys; sys.argv = ["stage3d.py", "schnellstes-objekt-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("schnellstes-objekt-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 2.75; M = st.mod
def hook(P, t, oxi):
    G = (540, 1500, 820, -33, 34); P.planet("earth", *G[:3], lon=G[3], lat=G[4], sun=(-24, 24), glow=(110, 170, 255)); Z, N = M.ort(*M.ZH, *G), M.ort(*M.NY, *G); P.trail([M.route(i / 40, *G) for i in range(41)], (120, 220, 255), 34)
    P.p("grossmuenster", Z[0] - 25, Z[1] + 30, .74, None, anchor="foot"); P.p("freiheit", N[0] + 40, N[1] + 30, .84, None, anchor="foot")
    P.halo(570, 920, 520, (255, 220, 140), .9); P.p("parker", 570, 915, .90, None, rot=-62); P.burst(560, 880, t - .2, 60, "spark", 640, .9, 2)
    P.word("33", 540, 330, 400, -3, None, "gold", 0, wave=0, shine=-9); P.word("SEKUNDEN", 540, 545, 180, -3, None, "cream", 0, wave=0, shine=-9); P.word("Zürich – New York", 540, 1790, 112, -3, None, "gold", 0, wave=0, shine=-9); oxi()
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["oxi"]["pos"] = [(0, (540, 1700, .78))]
cv2.imwrite("/home/claude/astroox-videos/schnellstes-objekt-3d.png", st.frame(int(t * 30))); print("ok")
