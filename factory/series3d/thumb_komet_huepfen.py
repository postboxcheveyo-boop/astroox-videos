"""Thumbnail (1080x1920): python3 thumb_komet_huepfen.py <ziel.png>   (nach der Oxi-Animation)"""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "komet-huepfen", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("komet-huepfen"); st.load_oxi(); st.ui = lambda *a: None; t = 1.6; import komet_huepfen as V
def bild(P, t, oxi):
    V.tschuri(P, 660, 1720, .88, 0, frame=0, licht=.9); [P.trail([(x, y + 34 * k) for k in range(6, -1, -1)], (150, 220, 255), 16, .8) for x, y in ((470, 1290), (560, 1330), (650, 1300))]; P.halo(600, 900, 620, (130, 120, 255), .5); P.p("astronaut_huepft", 600, 955, 1.02, None, frame=24, rot=10)
    P.word("NIE MEHR", 540, 300, 240, -3, None, "cream", 0, wave=0, shine=-9, maxw=980); P.word("RUNTER!", 540, 510, 270, -3, None, "gold", 0, wave=0, shine=-9, maxw=980); oxi()
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (170, 1760, .60))]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
