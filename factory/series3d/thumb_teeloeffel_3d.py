"""Thumbnail (1080x1920): python3 thumb_teeloeffel_3d.py"""
import sys; sys.argv = ["stage3d.py", "teeloeffel-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("teeloeffel-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 3.2; M = st.mod
def hook(P, t, oxi):
    M.boden(P, "earth", 1330, 1000, (90, 150, 255)); an = M.wippe(P, 540, 1150, -15, .92)
    x, y = an(-255, 40); P.strahlen(x, y - 120, 640, (130, 190, 255), 14, .5, 0); M.loeffel(P, x, y - 40, .74, rot=-15)
    for u, v, i in M.menge((7, 6, 5, 4), 64, 72): x, y = an(290 + u * .92, v); M.tp(P, M.SCHOCK[i], x, y + 8, .275, rot=-9, foot=True, phase=i * .23, sh=.25)
    P.word("1 TEELÖFFEL", 540, 240, 178, -3, None, "gold", 0, wave=0, shine=-9); P.word("SCHWERER ALS", 540, 415, 128, -3, None, "cream", 0, wave=0, shine=-9); P.word("ALLE MENSCHEN?", 540, 550, 120, -3, None, "cream", 0, wave=0, shine=-9)
    f = 96; st._oxi_bild(P.img, t, f, 880, 1500, .62, "wow", -9)
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["warp"] = []; st.D["rumble"] = []
cv2.imwrite("/home/claude/astroox-videos/teeloeffel-3d.png", st.frame(int(t * 30))); print("ok")
