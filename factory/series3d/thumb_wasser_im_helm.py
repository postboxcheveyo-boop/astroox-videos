"""Thumbnail (1080x1920): python3 thumb_wasser_im_helm.py   (nach der Oxi-Animation)"""
import sys; sys.argv = ["stage3d.py", "wasser-im-helm", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("wasser-im-helm"); st.load_oxi(); st.ui = lambda *a: None; t = 1.2
def bild(P, t, oxi):
    P.planet("earth", 540, 2360, 1000, lon=14, lat=30, sun=(-36, 30), glow=(110, 170, 255)); P.halo(540, 1010, 1000, (70, 150, 255), .55); P.p("helm_wasser", 540, 1090, 1.30, None, frame=43, rot=-3); [P.halo(540 + s * 385, 855, 260, (255, 240, 180), .8) for s in (-1, 1)]
    P.word("WASSER", 540, 285, 262, -3, None, "eis", 0, wave=0, shine=-9); P.word("IM HELM", 540, 500, 226, -3, None, "cream", 0, wave=0, shine=-9); oxi()
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["rumble"] = []; st.D["blur"] = []; st.D["warp"] = []; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (185, 1700, .66))]
cv2.imwrite("/home/claude/astroox-videos/wasser-im-helm.png", st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
