"""Thumbnail (1080x1920) aus den 3D-Bausteinen: python3 thumb_filzstift.py  -> verraet die Loesung nicht"""
import sys; sys.argv = ["stage3d.py", "filzstift", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("filzstift"); st.load_oxi(); st.ui = lambda *a: None; t = 1.72
def hook(P, t, oxi):
    P.planet("earth", 930, 640, 90, lon=20, lat=12, sun=(-38, 24), glow=(120, 180, 255)); P.p("moonfloor", 540, 1560, 1.12, None, sh=0); P.halo(540, 960, 640, (120, 140, 255), .5)
    P.p("panel_apollo", 540, 990, .90, None); P.halo(526, 974, 200, (255, 60, 40), 1.); P.p("knob", 760, 800, 1.05, None, frame=4, rot=24); P.burst(526, 974, t - .22, 60, "spark", 620, .9, 2)
    P.word("Schalter", 540, 330, 200, -3, None, "cream", 0, wave=0, shine=-9); P.word("kaputt!", 540, 520, 230, -3, None, "gold", 0, wave=0, shine=-9); P.word("auf dem Mond", 700, 1560, 92, -3, None, "cream", 0, wave=0, shine=-9); oxi()
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["oxi"]["pos"] = [(0, (250, 1700, 1.02))]
cv2.imwrite("/home/claude/astroox-videos/filzstift.png", st.frame(int(t * 30))); print("ok")
