"""Thumbnail (1080x1920): python3 thumb_sl_reise_3d.py"""
import sys; sys.argv = ["stage3d.py", "sl-reise-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("sl-reise-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 1.0; M = st.mod
def hook(P, t, oxi):
    P.word("ZUR NUDEL?!", 540, 300, 168, -3, None, "gold", 0, wave=0, shine=-9)
    P.halo(560, 1330, 900, (255, 120, 40), .55); M.LO.loch(P, 560, 1400, 265, 80)
    for i in range(8): x = 560 + (-1) ** i * (150 + 48 * i); P.trail([(x + (560 - x) * .5 * (v / 12) ** 2, 640 + 34 * i % 90 + 46 * v) for v in range(12)], (255, 200, 140), 9, .5)
    M.dehn(P, "astronaut_shock", 560, 640, 1.35, 1.95, .42, 26, 0, frame=12); oxi()
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["rumble"] = []; st.D["flash"] = []; st.D["warp"] = []; st.D["oxi"]["pos"] = [(0, (190, 1790, .74))]
cv2.imwrite("/home/claude/astroox-videos/sl-reise-3d.png", st.frame(int(t * 30))); print("ok")
