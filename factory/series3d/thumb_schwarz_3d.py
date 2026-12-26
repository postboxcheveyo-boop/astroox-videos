"""Thumbnail (1080x1920): python3 thumb_schwarz_3d.py   Titel fragt «Warum schwarz?», das Bild zeigt den Steckbrief: LICHT VERMISST!"""
import sys; sys.argv = ["stage3d.py", "schwarz-3d", "--preview", "1"]
import cv2, math, stage3d as S
st = S.Stage("schwarz-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 3.2; M = st.mod
def hook(P, t, oxi):
    M.nachthimmel(P); M.sterne(P); M.sonnenwand(P, 1.); b = P.img.copy(); M.nachthimmel(P); M.sterne(P, 1.)      # rechts gleissend, links schwarz
    k = 0
    import numpy as np; yy, xx = np.mgrid[0:S.H, 0:S.W]; m = cv2.GaussianBlur((xx > 640 - (yy - 900) * .22).astype(np.float32), (0, 0), 3)[..., None]; P.img[:] = (P.img * (1 - m) + b * m).astype(np.uint8)
    a_, e_ = (640 + 900 * .22, 0), (640 - 1020 * .22, 1920); M.linie(P, a_, e_, 14, (255, 250, 235)); M.alp(P, (1.2, 1.3, 1.45))
    P.word("LICHT", 540, 300, 270, -3, None, "cream", 0, wave=0, shine=-9); P.word("VERMISST!", 540, 520, 200, -3, None, "rot", 0, wave=0, shine=-9)
    M._z["t"] = 61.4; f = 1842; st._oxi_bild(P.img, t, f, 540, 1640, 1.18, "wow", -9)
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["warp"] = []; st.D["rumble"] = []
cv2.imwrite("/home/claude/astroox-videos/schwarz-3d.png", st.frame(int(t * 30))); print("ok")
