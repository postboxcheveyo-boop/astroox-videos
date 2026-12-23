"""Thumbnail (1080x1920): python3 thumb_mars_einheiten_3d.py <ziel.png>   (nach der Oxi-Animation)"""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "mars-einheiten-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("mars-einheiten-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 5.6; import mars_einheiten_3d as V
def bild(P, t, oxi):
    P.planet("mars", 760, 1700, 620, lon=300, lat=-8, glow=(255, 120, 60)); P.halo(420, 960, 700, (255, 130, 60), .55); P.komet(395, 985, 210, 214, .9, False, None, 5.); P.halo(420, 1010, 380, (255, 170, 80), .6)
    V.sonde(P, 390, 1000, .98, 13, 1, (.78, .92, 1.35), still=True); P.burst(390, 1060, t - .22, 40, "spark", 620, .9, 5)
    P.word("125 MIO. $" if False else "125 MIO.", 540, 270, 270, -3, None, "gold", 0, wave=0, shine=-9, maxw=980); P.word("VERRECHNET!", 540, 490, 230, -3, None, "cream", 0, wave=0, shine=-9, maxw=990); oxi()
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (190, 1720, .70))]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
