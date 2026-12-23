"""Thumbnail (1080x1920): python3 thumb_apollo13_filter.py   (nach der Oxi-Animation)"""
import sys, os; sys.argv = ["stage3d.py", "apollo13-filter", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("apollo13-filter"); st.load_oxi(); st.ui = lambda *a: None; t = 4.9
def bild(P, t, oxi):
    P.planet("earth", 1010, 1830, 520, lon=-60, lat=20, sun=(-40, 30), glow=(110, 170, 255)); P.halo(540, 1010, 900, (255, 170, 90), .55); P.strahlen(540, 1010, 900, (255, 190, 110), 14, .5, 0)
    P.p("a13_stapel_defekt", 600, 1440, 1.0, None, rot=-14, sh=.4, frame=0); P.p("socke_gross", 560, 1000, 1.0, None, rot=8, sh=.45, frame=5)
    P.word("APOLLO 13", 540, 250, 205, -3, None, "cream", 0, wave=0, shine=-9); P.word("SOCKE?!", 540, 465, 262, -3, None, "gold", 0, wave=0, shine=-9); oxi()
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]
for k in ("shake", "flash", "rumble", "blur", "warp"): st.D[k] = []
st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (190, 1700, .70))]
cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "apollo13-filter-3d.png"), st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
