"""Thumbnail (1080x1920): python3 thumb_mond_golf_3d.py <ziel.png>   (nach der Oxi-Animation). Astronaut im Ausschwung, Ball mit Schweif gross vorn, Oxi staunt."""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "mond-golf-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("mond-golf-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 2.2; M = st.mod
def bild(P, t, oxi):
    M.himmel(P, (4, 5, 22), (44, 36, 104), 1., -100, 1300); M.sterne(P, 1., 160, 1100, 7); P.halo(900, 960, 260, (110, 170, 255), .6); P.planet("earth", 900, 960, 118, lon=20, sun=(-50, 14)); M.tp(P, "moonfloor", 540, 1660, 1.16); M.tp(P, "moonfloor", 540, 2050, 1.3)
    M.tp(P, "golfer_mond", 390, 1150, 1.62, frame=40, sh=.4); P.trail([(800 - 26 * i, 800 + 48 * i) for i in range(16)], (120, 214, 255), 90, .9); M.gball(P, 800, 760, 168, "wow", (3, -5), glut=.6); oxi()
    P.word("MEILENWEIT?", 540, 350, 260, -3, None, "gold", 0, wave=0, shine=-9, maxw=960)
st.D["scenes"]["hook"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (850, 1800, .95))]; st.D["oxi"]["face"] = [(0, "wow")]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
