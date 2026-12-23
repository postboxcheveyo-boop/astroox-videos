"""Thumbnail (1080x1920): python3 thumb_heissester_planet.py <ziel.png>   (nach der Oxi-Animation)"""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "heissester-planet", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("heissester-planet"); st.load_oxi(); st.ui = lambda *a: None; t = 1.7; import heissester_planet as K
def bild(P, t, oxi):
    K.kelt(P, 540, 1980, 900, 8, schein=1.); K.glutregen(P, 1., 70, y1=1500); P.halo(520, 1010, 760, (255, 120, 40), .75); K.dampf(P, 280, 960, t - .75, 14, gr=.9, breit=150, hoch=300, seed=3)
    K.tp(P, "pfanne_rest", 590, 1060, 1.22, rot=-5, frame=14, sh=.4); P.halo(270, 1010, 300, (255, 170, 60), .4)
    P.word("4300 °C", 540, 330, 330, -3, None, "gold", 0, wave=0, shine=-9, maxw=990); P.word("ALLES SCHMILZT", 540, 560, 200, -3, None, "cream", 0, wave=0, shine=-9, maxw=960); oxi()
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (830, 1800, .74))]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
