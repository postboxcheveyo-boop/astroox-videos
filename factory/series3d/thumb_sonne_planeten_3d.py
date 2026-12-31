"""Thumbnail (1080x1920): python3 thumb_sonne_planeten_3d.py <ziel.png>   (nach der Oxi-Animation). Nachtwaechter Oxi erschrickt, Jupiter ueber ihm ist halb erloschen."""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "sonne-planeten-3d", "--preview", "1"]
import cv2, numpy as np, stage3d as S
st = S.Stage("sonne-planeten-3d"); st.load_oxi(); st.ui = lambda *a: None; M = st.mod; t = 35.75
def bild(P, t, oxi):
    M.himmel(P, (6, 6, 30), (58, 40, 130), 1., -100, 1900); M.sterne(P, 1., 220, 1900); x, y, R = 650, 800, 340
    P.halo(x - 60, y, 760, (255, 200, 130), .75); M.pl(P, "jupiter", x, y, R, 1., None, lon=20); hell = P.img.copy(); M.pl(P, "jupiter", x, y, R, 0., None, lon=20, rest=1.8); X = P.xy(x + 40, 0)[0]
    k = np.clip((np.arange(S.W) - X - (np.arange(S.H)[:, None] - y) * .25) / 60 + .5, 0, 1)[..., None]; P.img[:] = (hell * (1 - k) + P.img * k).astype(np.uint8); P.eyes(x, y, R, "wow", 1.0, (-2, 1)); P.burst(x + 40, y - R - 10, t - .22, 26, "spark", 380, .9, 3)
    M.oxi_an(P, 290, 1830, 1.0); P.word("LICHT AUS!", 540, 330, 230, -3, None, "gold", 0, wave=0, shine=-9, maxw=980)
st.D["scenes"]["jupiter"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["face"] = [(0, "wow")]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
